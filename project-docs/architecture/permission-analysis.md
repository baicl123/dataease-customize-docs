# DataEase v2.10.7 二开版本权限改动分析报告(全量)

> 分析范围:35 个权限相关 Change(P0 14 + P1 12 + P2 9)+ 5 项跨组安全审计
> 原版基线:社区版(OSS),de-xpack 未纳入
> 评判维度:① 低侵入/升级兼容 ② 架构设计合理性 ③ 安全性 ④ 与原版机制兼容性
> 核心约束:源码是唯一真理,所有结论回溯至源码(文件:行号)

---

## 0. 执行摘要

### 一句话结论

35 个权限 Change 全量分析后,**20 个🔴高风险、15 个🟡需关注、1 个🟢合理**。二开版本在权限模型设计上有一定完整度(四维授权、ACL 五元组、行列权限),但存在**多个致命安全漏洞**(JWT 密钥硬编码、checkAuth 桩残留 fail-open、@DePermit 60+ API 无鉴权、缓存空桩失效、getConfig 越权信息泄露)和**高危升级冲突点**(CHG-017 侵入 5 核心类 2255 行 + 前端侵入 18+ 原版文件 + SDK DTO 签名 breaking 变更)。

### Top-7 风险点

| 排名 | 风险 | 等级 | 影响 |
|---|---|---|---|
| 1 | **JWT 密钥硬编码**(3 处) | 🔴 | 攻击者可伪造任意用户 token |
| 2 | **checkAuth 桩残留 + @DePermit 60+ API 无鉴权** | 🔴 | 5 个数据访问入口 + 60+ CRUD API 完全裸奔 |
| 3 | **缓存空桩**(clearUserTableCache 等 return;) + userInfo 缓存 8h 不失效 | 🔴 | 权限撤销后 8h 内仍有效 |
| 4 | **CHG-017 侵入 5 个核心类 2255 行** | 🔴 | v2.10.25 升级最高冲突点 |
| 5 | **sysParams 变量替换丢失**(CHG-014) + **mergeAuthDetails BUG**(CHG-010) | 🔴 | 行权限功能不完整 + 权限合并语义错误 |
| 6 | **ProxyInfoController.getConfig 越权**(CHG-PROXY) | 🔴 | 无鉴权可读任意 sys_config 键值(含密钥) |
| 7 | **前端 token 存 cookie 非 HttpOnly**(CHG-FE-008) + **inIframe 硬编码 false**(CHG-SHARE-LINK) | 🔴 | XSS 可读 token + 点击劫持防护失效 |

---

## 1. 跨组安全审计(系统性问题)

### 审计1:checkAuth 桩残留(fail-open)— 🔴高风险

**发现**:`CorePermissionManage.checkAuth()` 是原版 @XpackInteract(replace=true) 桩方法,恒返回 `true`。**二开未修改此类**,5 个调用点全部失效:

| 调用点 | 行号 | 校验内容 |
|---|---|---|
| `ChartDataManage.java` | :122 | 图表取数前校验数据集读权 |
| `DatasetDataManage.java` | :1292 | 数据集数据预览 |
| `DatasetDataManage.java` | :1459 | 数据集数据查询 |
| `DatasetSQLManage.java` | :766 | 数据集 SQL 执行 |
| `ResourceService.java` | :23 | 资源树访问 |

每个调用点形态:`boolean checked = corePermissionManage.checkAuth(dto); if (!checked) { DEException.throwException(...) }`。由于桩恒 true,`if (!checked)` 永不进入。

**结论**:5 个核心数据访问入口的资源级读权限校验完全失效,任何登录用户可访问任意资源的数据。

### 审计2:超管旁路不一致 — 🟡需关注

**发现**:原版 `PermissionManage` 的 `isSysAdmin → return 空列表` 旁路(行 163 列权限、行 231 行权限)被**注释掉**。二开各鉴权入口旁路分布:

| 鉴权入口 | 原版旁路 | 二开状态 |
|---|---|---|
| PermissionManage 列权限 | isSysAdmin→空列表 | **已注释,无替代** |
| PermissionManage 行权限 | isSysAdmin→空列表 | **已注释,无替代** |
| AuthAspect.performAuthCheck | (原版无) | **无旁路** |
| SysUserServiceImpl.selectAuth | (原版无) | **无旁路** |
| CorePermissionManage.checkAuth | 桩恒 true(等价全旁路) | **未修改,仍恒 true** |

**结论**:超管(userId=1)若未在 sys_auth 表显式授权,会被 @RequireAuth 拒绝,但 checkAuth 桩又放行取数——形成"超管能取数但不能操作"的诡异分裂。

### 审计3:ThreadLocal 三源不一致 — 🟡需关注

**发现**:三处 ThreadLocal 存储不同对象类型,写入/清理策略不一致:

| ThreadLocal | 对象类型 | 写入者 | 清理 |
|---|---|---|---|
| AuthUtils.USER_INFO | TokenUserBO | TokenFilter | finally ✓ |
| UserThreadLocal | LoginUser | CommunityTokenFilter | finally ✓ |
| SecurityContextHolder | Authentication(LoginUser) | CommunityTokenFilter | **finally 未清** ✗ |

**关键问题**:
- CommunityTokenFilter 依赖 TokenFilter 先写入 USER_INFO,若 TokenFilter 未运行则 CommunityTokenFilter 直接放行且不设任何上下文
- SecurityContextHolder 未在 finally 清除,线程池复用可能串用户
- `SubstituteUserServer.personInfo()`(行 55-65)硬编码返回 admin 信息

### 审计4:@DePermit/@RequireAuth 双轨 — 🔴高风险

**发现**:
- `@DePermit` 共 60+ 处使用,全部在 SDK **接口**上,实现类无继承(Java 注解不继承),**无 AOP 处理器** → 完全空转
- `@RequireAuth` 仅标注 **3 个方法**(ChartDataServer:219 innerExportDetails、DatasetTreeServer:312/330 exportDataset)
- 60+ 个原版标注 @DePermit 的 API(用户/角色/组织/数据源/仪表板/数据集/数据填报 CRUD)**完全无鉴权**

**结论**:SecurityConfig `anyRequest().permitAll()` + @DePermit 空转 + @RequireAuth 覆盖率 3/60+ = 攻击面全开。

### 审计5:原版桩残留全貌 — 🔴高风险

| 桩/空转机制 | 二开状态 | 风险 |
|---|---|---|
| @DeApiPath(17处) | 无处理器,空转 | 🟢 正常(原设计如此) |
| CorePermissionManage.checkAuth | **桩未修改,5 调用点失效** | 🔴 见审计1 |
| RowPermissionsApi/ColumnPermissionsApi | 主路径已替换为自研,但 DatasetDataManage:845/DatasetSQLManage:882 仍有 null 判断死代码 | 🟡 死代码 |
| SubstituleLoginServer | CHG-006 侵入修改,**JWT 密钥硬编码** | 🔴 见 CHG-006 |
| SubstituteUserServer | personInfo/ipInfo 硬编码 admin,switchLanguage key 恒"de" | 🟡 信息泄露 |
| @XpackInteract(40+处) | 全部空转,未补处理器 | 🟡 桩方法返回默认值 |

---

## 2. P0 Change 逐个分析

### A 组:认证与 RBAC 基础

---

#### CHG-001 · Spring Security 认证骨架

- **改动性质**:新增 + 替换 | **侵入度**:🔴(侵入 sdk/common)
- **原版状态**:❌ 无 Spring Security

| 维度 | 评级 | 理由 |
|---|---|---|
| d1 低侵入 | 🔴 | `sdk/common/pom.xml:138-141` 加 spring-security-core;`sdk/common/.../FilterConfig.java:7` 注释 @Configuration |
| d2 架构 | 🟡 | `anyRequest().permitAll()` + `LoginUser.getAuthorities()=null`(LoginUser.java:264-267)→ Spring Security 原生鉴权失效 |
| d3 安全 | 🟡 | permitAll 使 URL 层全开放,靠 Filter+AOP 兜底,但有遗漏(60+ API) |
| d4 兼容 | 🔴 | 禁用原版 FilterConfig,原版 TokenFilter/CommunityTokenFilter 不再注册,Bean 冲突风险 |

- **源码锚点**:`SecurityConfig.java:114` anyRequest().permitAll(); `SecurityConfig.java:28` @EnableMethodSecurity; `FilterConfig.java:7` //@Configuration
- **综合**:🔴 — sdk/common 侵入 + permitAll + authorities=null 三重问题。建议:Spring Security 配置移入 modify 包,不修改 sdk/common

---

#### CHG-002 · 双过滤器(TokenFilter + CommunityTokenFilter)

- **改动性质**:替换 | **侵入度**:🟡(侵入 AuthUtils)
- **原版状态**:✅ 自研双过滤器

| 维度 | 评级 | 理由 |
|---|---|---|
| d1 低侵入 | 🟡 | AuthUtils.java:17-19 新增 clearUserInfo(),改动小;但 TokenFilter 是原版简化重写,bugfix 不同步 |
| d2 架构 | 🟡 | 三源 ThreadLocal 冗余;`!LicenseUtil.licenseValid()` 条件导致 License 有效时 JWT 验签被跳过 |
| d3 安全 | 🔴 | **HMAC256 密钥硬编码**(CommunityTokenFilter.java:77);SecurityContextHolder finally 未清;License valid 时认证链断裂 |
| d4 兼容 | 🟡 | TokenFilter catch 分支返回 401 无 body,破坏前端错误处理契约 |

- **源码锚点**:`CommunityTokenFilter.java:77` 密钥硬编码;`:62` licenseValid 条件;`:91-96` userInfo 缓存 8h;`:111-115` SecurityContextHolder 未清
- **综合**:🔴 — 密钥硬编码是致命漏洞。建议:密钥移入配置;finally 清 SecurityContextHolder;移除 licenseValid 条件

---

#### CHG-003 · @RequireAuth + AuthAspect

- **改动性质**:新增 | **侵入度**:🟢(modify 包)+ 🟡(3 调用点侵入 Server 类)
- **原版状态**:❌ @DePermit 无处理器空转

| 维度 | 评级 | 理由 |
|---|---|---|
| d1 低侵入 | 🟢 | 注解+切面在 modify 包;3 调用点仅添加注解 |
| d2 架构 | 🟡 | checkCreator 字段定义但分支注释(AuthAspect:122-138);selectAuth 用 AuthUtils.getUser() 而非传入参数(SysUserServiceImpl:105) |
| d3 安全 | 🟡 | fail-closed ✓(catch→false);但覆盖率极低(3/60+);无超管旁路 |
| d4 兼容 | 🟡 | 另起炉灶,未利用 @DePermit 扩展点;原版 @DePermit 仍空转 |

- **源码锚点**:`AuthAspect.java:69` AuthUtils.getUser();`:122-138` checkCreator 注释;`SysUserServiceImpl.java:105` 忽略传入参数;`SysUser.xml:150-170` selectAuth SQL(四维 + auth_details>=)
- **综合**:🟡 — fail-closed 正确,但覆盖面极低。建议:删除 checkCreator 或恢复逻辑;selectAuth 用传入参数;扩展 @RequireAuth 覆盖面

---

#### CHG-006 · UASS/AD 登录(侵入 substitute)

- **改动性质**:替换 | **侵入度**:🔴(直接改 substitute 包原版类)
- **原版状态**:✅ SubstituleLoginServer 仅 admin

| 维度 | 评级 | 理由 |
|---|---|---|
| d1 低侵入 | 🔴 | SubstituleLoginServer 在 substitute 包(原版核心类),v2.10.25 必冲突 |
| d2 架构 | 🟡 | loginType 用 int 默认 0 走 AD;auto-create-user 用 Long.valueOf(name) 作 userId;requireUserRoles 与 auto-create 矛盾(新用户无角色) |
| d3 安全 | 🔴 | **密钥硬编码 3 处**(行 138/202 + CommunityTokenFilter:77);**默认密码 123456**(行 120);uassEnabled/adEnabled 默认 true |
| d4 兼容 | 🟡 | @ConditionalOnMissingBean 保留 ✓;但原版仅 admin 限制被移除 |

- **源码锚点**:`SubstituleLoginServer.java:138,202` 密钥;`:117-121` userId=Long.valueOf(name);`:120` 默认密码 123456;`:130` defaultOid=2L 硬编码
- **综合**:🔴 — 密钥+默认密码+substitute 侵入。建议:密钥移配置;默认密码随机生成;UASS/AD 逻辑移入 modify 包新类

---

### B 组:菜单功能权限

---

#### CHG-007a · 若依 RBAC 4 表

- **改动性质**:新增 + 侵入 | **侵入度**:🟡(侵入 CoreUserManage)
- **原版状态**:❌ 无 RBAC 表(原版 core_user/core_role)

| 维度 | 评级 | 理由 |
|---|---|---|
| d1 低侵入 | 🟡 | 四表在 modify 包 ✓;但 CoreUserManage 被侵入(nickName 改写) |
| d2 架构 | 🟡 | selectMenuPermsByUserId 三路 UNION 完整(user/dept/post);但 `m.remark="codrpt"` 硬编码过滤;insertRole 硬编码 role_id=2;selectDSAdmin 硬编码 role_id in (1,6) |
| d3 安全 | 🟡 | selectAuth 用 #{} 无注入 ✓;dvAuth 端点可枚举他人权限 |
| d4 兼容 | 🔴 | 原版 core_user 与若依 sys_user 双表并存,用户数据双轨 |

- **源码锚点**:`SysUser.xml:88-103` selectMenuPermsByUserId + remark="codrpt";`:281-284` insertRole role_id=2;`:292-296` selectDSAdmin role_id in (1,6);CoreUserManage.java diff nickName 改写
- **综合**:🟡 — 四维授权完整但硬编码泛滥。建议:remark/role_id 改配置;CoreUserManage 改 @Primary Bean 替换

---

#### CHG-016 · PermissionService(@ss) + v-hasPerm 指令

- **改动性质**:新增 + 侵入 | **侵入度**:🟡(sdk/common/pom.xml)
- **原版状态**:✅ 前端有 v-permission 指令

| 维度 | 评级 | 理由 |
|---|---|---|
| d1 低侵入 | 🟡 | PermissionService 在 modify ✓;但 sdk/common/pom.xml 加 spring-security-core |
| d2 架构 | 🟡 | hasPermi 从 SecurityUtils.getLoginUser() 取权限,fail-closed ✓;SUPER_ADMIN roleKey 旁路;前端 v-hasPerm 与原版 v-permission 双轨并存 |
| d3 安全 | 🟡 | 后端 fail-closed ✓;前端 v-hasPerm 仅 display:none(可绕过);GlobalExceptionHandler 未处理 AccessDeniedException |
| d4 兼容 | 🟡 | v-permission(BI资源权限) vs v-hasPerm(菜单权限)语义不同但名称相似,易混淆 |

- **源码锚点**:`PermissionService.java:28-34` hasPermi fail-closed;`:97` SUPER_ADMIN 旁路;`sdk/common/pom.xml:138-141` spring-security-core;`GlobalExceptionHandler.java` diff 为空(未处理 AccessDeniedException)
- **综合**:🟡 — fail-closed 正确但双轨混淆。建议:GlobalExceptionHandler 加 AccessDeniedException 处理;评估统一 v-hasPerm

---

### C 组:资源权限 + 资源操作权限

---

#### CHG-008 · sys_auth 五元组 ACL 底座

- **改动性质**:新增 | **侵入度**:🟢(modify 包)
- **原版状态**:❌ 社区版无 sys_auth 表/ACL 模型

| 维度 | 评级 | 理由 |
|---|---|---|
| d1 低侵入 | 🟢 | 全部在 modify/domain、modify/mapper |
| d2 架构 | 🟡 | 五元组定义清晰;但 SysAuthMapper.selectAuthDetails 仅 UNION user/dept 两维,**缺 role/post** |
| d3 安全 | 🟡 | auth_details 权重比较(>=)语义未显式落地;SysAuthParent 顶层继承在 Service 层实现 |
| d4 兼容 | 🟢 | 独立表+Mapper,零冲突 |

- **源码锚点**:`SysAuth.java:12-23` 五元组字段;`SysAuthMapper.java:21-30` UNION 缺 role/post;`SysAuthShareService:342` getTopLevelResourceId
- **综合**:🟡 — 模型清晰但 Mapper 查询不完整。建议:补全 role/post 维度 UNION

---

#### CHG-009 · BI 资源分享 ACL(SysAuthShare)

- **改动性质**:新增 | **侵入度**:🟢(modify 包)
- **原版状态**:❌ 社区版无资源分享 ACL

| 维度 | 评级 | 理由 |
|---|---|---|
| d1 低侵入 | 🟢 | 全在 modify 包 |
| d2 架构 | 🟡 | isManager 走顶层继承;但 selectDSAuth/selectParentVAuth 旁路全注释,仅剩单条路径 |
| d3 安全 | 🔴 | **removeOne(行253-281)越权**:isManager 校验失败后 throw,但 if(!isManager)之后 return true **未执行删除**;remove/removeOne/checkAdminCountBeforeDelete **均无 @Transactional** |
| d4 兼容 | 🟢 | 独立服务 |

- **源码锚点**:`SysAuthShareService.java:253-281` removeOne 越权;`:327-340` isManager 旁路注释残留;`:192-245` checkAdmin 无事务
- **综合**:🔴 — removeOne 逻辑缺陷 + 无事务。建议:修复 removeOne 返回值语义;补 @Transactional

---

### D 组:数据集行列权限

---

#### CHG-013 · 数据集列权限

- **改动性质**:替换 | **侵入度**:🟢(modify 包,被 CHG-017 反向侵入)
- **原版状态**:⚠️(ColumnPermissionsApi=null 空转)

| 维度 | 评级 | 理由 |
|---|---|---|
| d1 低侵入 | 🟢 | modify 包内 |
| d2 架构 | 🟡 | authTargetType 仅 user/dept/post,**不支持 role**(与原版 role 维度丢失);permissions JSON 沿用原版结构 |
| d3 安全 | 🟡 | batchSaveColumnPermissions(行144-181)**无 @Transactional**,单条失败仅 stderr 继续 |
| d4 兼容 | 🟡 | 被 PermissionManage(CHG-017)注入调用,双向耦合 |

- **源码锚点**:`DatasetColumnPermissionsService.java:51` 不支持 role;`:144-181` batchSave 无事务
- **综合**:🟡 — 补 role 维度 + batchSave 加 @Transactional

---

#### CHG-014 · 数据集行权限

- **改动性质**:替换 | **侵入度**:🟢(modify 包,被 CHG-017 侵入)
- **原版状态**:⚠️(RowPermissionsApi=null 空转)

| 维度 | 评级 | 理由 |
|---|---|---|
| d1 低侵入 | 🟢 | modify 包内 |
| d2 架构 | 🟡 | expressionTree JSON 结构完整;authTargetType 支持 user/dept/post,**不支持 role/sysParams** |
| d3 安全 | 🔴 | **sysParams 变量替换丢失**:PermissionManage diff 行205-230 直接 selectByUserId 后 parseObject,**完全删除原版 ${sysParams.userId/userEmail/userName} 替换逻辑**;saveRowPermissions 无 @Transactional |
| d4 兼容 | 🟡 | 被 PermissionManage 注入 |

- **源码锚点**:`DatasetRowPermissionsService.java:84-91` expressionTree 结构;PermissionManage diff 行205-230 sysParams 丢失;原版 diff 行143-200 全注释
- **综合**:🔴 — sysParams 替换丢失是功能缺陷。建议:恢复 sysParams 变量替换链路 + 补事务

---

#### CHG-017 · 行列权限 SQL 注入求值链路(最高冲突点)

- **改动性质**:混合(补桩+替换) | **侵入度**:🔴(侵入 5 个核心类)
- **原版状态**:⚠️(checkAuth 桩、@DePermit 空转、API null)

| 维度 | 评级 | 理由 |
|---|---|---|
| d1 低侵入 | 🔴 | 5 文件 diff 合计 **2255 行**(PermissionManage:390 / DatasetDataManage:1034 / DatasetSQLManage:693 / DatasetTableFieldManage:62 / DatasetDataServer:76) |
| d2 架构 | 🔴 | PermissionManage 注入自研 Service,原版 API 旁路注释;diff 中大量注释代码块(行111-200、205-300),噪声极高 |
| d3 安全 | 🟡 | fail-close 确认(异常抛出非放行);但 isSysAdmin 旁路被注释→超管受行/列权限限制,语义变更 |
| d4 兼容 | 🔴 | DatasetDataManage 1034 行 diff 几乎重写,升级冲突极重 |

- **源码锚点**:PermissionManage diff 行51-58 注入自研 Service;行111-200 columnPermissions 重写;行205-300 rowPermissionsTree 重写;行125/209 isSysAdmin 旁路注释
- **综合**:🔴 — v2.10.25 升级最高冲突点。建议:拆分为独立 PermissionEvaluator + 清理注释 + 回归测试

---

#### CHG-005 · 表/列权限缓存失效切面

- **改动性质**:新增 | **侵入度**:🟢(modify 包)
- **原版状态**:❌ 无表级权限缓存

| 维度 | 评级 | 理由 |
|---|---|---|
| d1 低侵入 | 🟢 | 全在 modify 包 |
| d2 架构 | 🟡 | 6 个 @AfterReturning 切入点覆盖授权 CRUD;精确清 vs 全量清策略合理 |
| d3 安全 | 🔴 | **clearUserTableCache/clearAllUserTableCaches 全是空桩**(return;)!切面触发后日志打印"已清空"但实际什么都没做;**userInfo 缓存 8h 从未被任何切面清除** |
| d4 兼容 | 🟢 | 只拦截 modify 包内 Service |

- **源码锚点**:`SysUserServiceImpl.java:1184-1191` clearUserTableCache return;`:1197-1202` clearUserTableCaches return;`:1239-1252` clearAllUserTableCaches return;`:180-185,235` selectTablesAuthByUserId 缓存读写全注释;`CommunityTokenFilter.java:91-96` userInfo 缓存 8h 无清除
- **综合**:🔴 — 空桩完全架空切面 + userInfo 缓存不失效。建议:实现 Redis 删除逻辑或删除空桩;新增 sys_user_role/sys_role_menu 变更监听清 userInfo 缓存

---

#### CHG-007b · BI 表/列权限计算

- **改动性质**:新增 | **侵入度**:🟢(modify 包)
- **原版状态**:❌ 社区版无表/列权限计算

| 维度 | 评级 | 理由 |
|---|---|---|
| d1 低侵入 | 🟢 | modify 包内 |
| d2 架构 | 🟡 | 四维并集聚合(merge+unionSets)完整;vertifyPermission 支持 schema.table 规范化 |
| d3 安全 | 🟡 | **缓存全注释**(读写都注释),每次查 DB;exclude 优先(命中即拒)✓;includePatterns.isEmpty()→return false(fail-close)✓ |
| d4 兼容 | 🟢 | 独立服务 |

- **源码锚点**:`SysUserServiceImpl.java:179-237` selectTablesAuthByUserId 四维聚合;`:180-185` 读缓存注释;`:235` 写缓存注释;`:407-467` vertifyPermission;`:454-459` exclude 优先
- **综合**:🟡 — 聚合逻辑正确,但缓存未启用。建议:评估是否启用缓存或移除桩代码

---

### E 组:数据源权限

---

#### CHG-010 · 数据源 ACL(sys_auth_datasource_tables)

- **改动性质**:新增 | **侵入度**:🟢(modify 包)
- **原版状态**:❌ **原版完全没有此能力**

| 维度 | 评级 | 理由 |
|---|---|---|
| d1 低侵入 | 🟢 | modify 包内 |
| d2 架构 | 🟡 | 自研表+Excel/Oracle 镜像同步逻辑(行879-1530),复杂度高 |
| d3 安全 | 🔴 | **mergeAuthDetails BUG**(行747-755):注释写"取更高权限值"但实际 Math.min(old,new)——权限值越小越高(1=管理员),语义反直觉;upsertPermAuth/deleteDrAuth/deleteAllDrAuth **均无 @Transactional**;跨表删除+Oracle 镜像非原子 |
| d4 兼容 | 🟢 | 独立表,原版无此能力 |

- **源码锚点**:`SysAuthDrShareServiceImpl.java:747-755` mergeAuthDetails BUG;`:500-557` upsertPermAuth 无事务;`:669-681` exclude 优先;`:879-1530` Excel/Oracle 同步
- **综合**:🔴 — mergeAuthDetails BUG + 无事务。建议:修复 min/max 语义 + 补 @Transactional + Oracle 镜像容错

---

## 3. 总结矩阵

| Change | 组 | d1 低侵入 | d2 架构 | d3 安全 | d4 兼容 | 综合 |
|---|---|---|---|---|---|---|
| CHG-001 SecurityConfig | A | 🔴 | 🟡 | 🟡 | 🔴 | **🔴** |
| CHG-002 双过滤器 | A | 🟡 | 🟡 | 🔴 | 🟡 | **🔴** |
| CHG-003 @RequireAuth | A | 🟢 | 🟡 | 🟡 | 🟡 | **🟡** |
| CHG-006 UASS/AD登录 | A | 🔴 | 🟡 | 🔴 | 🟡 | **🔴** |
| CHG-007a 若依RBAC | B | 🟡 | 🟡 | 🟡 | 🔴 | **🟡** |
| CHG-016 @ss+v-hasPerm | B | 🟡 | 🟡 | 🟡 | 🟡 | **🟡** |
| CHG-008 sys_auth底座 | C | 🟢 | 🟡 | 🟡 | 🟢 | **🟡** |
| CHG-009 BI分享ACL | C | 🟢 | 🟡 | 🔴 | 🟢 | **🔴** |
| CHG-013 数据集列权限 | D | 🟢 | 🟡 | 🟡 | 🟡 | **🟡** |
| CHG-014 数据集行权限 | D | 🟢 | 🟡 | 🔴 | 🟡 | **🔴** |
| CHG-017 SQL注入链路 | D | 🔴 | 🔴 | 🟡 | 🔴 | **🔴** |
| CHG-005 缓存切面 | D | 🟢 | 🟡 | 🔴 | 🟢 | **🔴** |
| CHG-007b BI权限计算 | D | 🟢 | 🟡 | 🟡 | 🟢 | **🟡** |
| CHG-010 数据源ACL | E | 🟢 | 🟡 | 🔴 | 🟢 | **🔴** |

**P0 阶段统计**:🔴 高风险 8 个 | 🟡 需关注 6 个 | 🟢 合理 0 个（全量 35 个 Change 统计见第 7 节）

---

## 4. 整改建议(按优先级)

### P0-紧急(安全漏洞,需立即修复)

1. **JWT 密钥硬编码**(CHG-002/006):3 处密钥移入配置文件或环境变量
2. **checkAuth 桩残留**(审计1):5 个调用点改为调用 `sysUserService.selectAuth` 或类似二开鉴权方法
3. **@DePermit 60+ API 无鉴权**(审计4):为实现类补 @RequireAuth 或实现 @DePermit AOP 处理器
4. **缓存空桩**(CHG-005):实现 clearUserTableCache 的 Redis 删除逻辑;新增 userInfo 缓存失效机制
5. **默认密码 123456**(CHG-006):改为随机生成 + 强制首次登录修改

### P1-重要(功能缺陷/数据一致性)

6. **sysParams 变量替换丢失**(CHG-014):恢复 ${sysParams.userId/userEmail/userName} 替换链路
7. **mergeAuthDetails BUG**(CHG-010):修复 Math.min 语义(应为 Math.max 或明确权限值越小越高)
8. **无事务**(CHG-009/010/013/014):所有批量操作补 @Transactional
9. **removeOne 越权**(CHG-009):修复返回值语义,确保校验失败时不返回 true

### P2-改进(架构/升级兼容)

10. **CHG-017 侵入 5 核心类 2255 行**:拆分为独立 PermissionEvaluator,减少侵入
11. **CHG-006 substitute 包侵入**:UASS/AD 逻辑移入 modify 包新类,通过 @ConditionalOnMissingBean 替换
12. **CHG-001 sdk/common 侵入**:Spring Security 配置移入 modify 包
13. **硬编码清理**(CHG-007a):remark="codrpt"、role_id=2、role_id in (1,6) 改为配置
14. **超管旁路统一**(审计2):基于角色(admin/SUPER_ADMIN)而非硬编码 userId=1
15. **ThreadLocal 清理**(审计3):CommunityTokenFilter finally 清 SecurityContextHolder

---

## 5. P1 阶段分析(12 个 Change 抽样验证)

### P1-A · 认证上下文与批量操作

#### CHG-AUTHCTX · 认证上下文工具
- **性质/侵入**:新增 | 🟢modify包 | 原版:❌
- d1 🟢 d2 🔴 d3 🟡 d4 🟡 | **综合 🔴**
- UserThreadLocal 与 SecurityContextHolder 双 ThreadLocal 并存,一致性风险高;SecurityUtils.isAdmin 硬编码 `1L == userId`(SecurityUtils:128)
- 建议:统一为单一上下文源(优先 SecurityContextHolder)

#### CHG-012 · 批量权限联动入口
- **性质/侵入**:新增 | 🟢modify包 | 原版:❌
- d1 🟢 d2 🟡 d3 🟡 d4 🟢 | **综合 🟡**
- 三表联动已加 @Transactional(BatchPermissionController:114);但 `request.getXxx().equals("")` 未判 null→NPE 风险(行121/127/158);无方法级权限注解
- 建议:补 null 判断 + @PreAuthorize

#### CHG-BIPERM-DTO · BI 表/列权限数据载体
- **性质/侵入**:新增 | 🟢modify包 | 原版:❌
- d1 🟢 d2 🟡 d3 🟢 d4 🟢 | **综合 🟢**
- TablesPermission 用 Map<Long,Set<String>> 聚合,并集语义靠 Set 去重;included/excluded 双 Map 无互斥校验(TablesPermission:11-12)
- 建议:补构造期互斥断言

#### CHG-SDK-PERMDTO · SDK 权限对象签名变更
- **性质/侵入**:修改 | 🔴侵入SDK | 原版:⚠️
- d1 🔴 d2 🔴 d3 🟡 d4 🔴 | **综合 🔴**
- `authTargetId Long→String`(DTO:30)是 breaking 变更,全量 grep 显示 mapper/service 多处适配;二进制不兼容,原版插件全量失效
- 建议:SDK DTO 不应改签名,应新增字段或用 Adapter

### P1-B · 数据源列权限与分享扩展

#### CHG-015 · 数据源列权限
- **性质/侵入**:新增 | 🟢modify包 | 原版:❌
- d1 🟢 d2 🟡 d3 🔴 d4 🟡 | **综合 🔴**
- saveColumnPermissions 无 @Transactional,Excel 源写与 Oracle 镜像写跨数据源非原子;resolveOracleDatasourceIdOrThrow 校验被注释(ColumnPermissionService:282-288);用户来源 UserThreadLocal(行56)
- 建议:补 @Transactional + 恢复数据源类型校验

#### CHG-030 · 外链分享后端扩展
- **性质/侵入**:修改 | 🔴侵入share包 | 原版:⚠️
- d1 🔴 d2 🟡 d3 🟡 d4 🟡 | **综合 🟡**
- LinkInterceptor 仅改 import;XpackShareManage 新增 proxyInfo2(:254-283)复制 proxyInfo 逻辑,代码重复易漂移
- 建议:通过 @XpackInteract 扩展点而非复制方法

#### CHG-PROXY · 分享代理白名单
- **性质/侵入**:新增 | 🟢modify包 | 原版:❌
- d1 🟢 d2 🟡 d3 🔴 d4 🟢 | **综合 🔴**
- **`getConfig(key)` 无任何权限校验**(ProxyInfoController:24-28),可读取任意 sys_config 键值(含密码/密钥);/modify/proxyInfo 无 token 校验
- 建议:getConfig 必须加白名单 key 校验 + 权限注解

### P1-C · 菜单/UASS/基础设施

#### CHG-031 · 菜单字段与查询扩展
- **性质/侵入**:修改 | 🔴侵入menu包 | 原版:⚠️
- d1 🔴 d2 🔴 d3 🟡 d4 🔴 | **综合 🔴**
- ROOTID 0→2016 硬编码(MenuManage:30);查询从 selectList 改为 getMenu(userId)(:48),基于 UserThreadLocal;原版全量菜单查询被破坏
- 建议:通过策略模式或扩展点,非硬改常量

#### CHG-UASS-AD · UASS/AD 认证对接
- **性质/侵入**:混合 | 🔴侵入CoreApplication | 原版:❌
- d1 🔴 d2 🔴 d3 🟡 d4 🟡 | **综合 🔴**
- CoreApplication.main()被改,插入 FakeClassLoader(:20-29)拦截 getResourceAsStream 返回伪造 uass-config;MyUassUtil 用 MD5(username+password)(:32)弱哈希;ADConfig 静态字段非线程安全
- 建议:用 @ConfigurationProperties 替代静态 ADConfig;移除 main() 侵入

#### CHG-INFRA · Redis+线程池基础设施
- **性质/侵入**:混合 | 🟡侵入ehcache.xml | 原版:⚠️
- d1 🟡 d2 🟡 d3 🟡 d4 🔴 | **综合 🟡**
- FastJson2 autoType 白名单含 `com.ruoyi` 过宽(Constants:162),潜在反序列化 Gadget 链;ehcache login_ttl 从变量 `${dataease.login_timeout}` 改为硬编码 8h(ehcache:117)
- 建议:收窄 autoType 白名单;恢复 ehcache 变量化

#### CHG-004 · 操作日志切面
- **性质/侵入**:新增 | 🟢modify包 | 原版:❌
- d1 🟢 d2 🟡 d3 🟢 d4 🟡 | **综合 🟡**
- EXCLUDE_PROPERTIES 含 password/oldPassword(LogAspect:53)✓;但无 @Order,AOP 交织顺序未定义;高耗时 status=2 在 AsyncManager.execute 之后设置(:152→155),该状态永不落库
- 建议:补 @Order;status 计算移到 async 提交前

#### CHG-CFG-UASS · UASS/AD 认证配置
- **性质/侵入**:新增 | 🟢配置文件 | 原版:❌
- d1 🟢 d2 🟢 d3 🔴 d4 🟢 | **综合 🔴**
- uass-config.properties 硬编码 authkey 明文 `643a12b48d404e34b62fcb27426fbf5a`(行18);UAT 内网 IP `10.50.0.70` 暴露(行3);UassConfigTrickster 同样硬编码(:30,80)
- 建议:authkey/服务器地址移至环境变量或 Vault

---

## 6. P2 阶段分析(10 个 Change 盘点复核)

### P2-A · 后端工具与配置

#### CHG-002-DEL · 删除失效 FilterConfig
- **性质/侵入**:删除(未完成) | 🟢 | 原版:⚠️
- d1 🟢 d2 🟢 d3 🟢 d4 🟢 | **综合 🟡**
- 类文件仍在,仅 @Configuration 被注释,未物理删除。建议彻底删除文件

#### CHG-LOGIN · 登录入参 DTO
- **性质/侵入**:新增 | 🟢 | 原版:✅
- d1 🟢 d2 🟢 d3 🟡 d4 🟢 | **综合 🟡**
- `int loginType` 基本类型默认 0,若 0 是有效类型则有歧义。建议改 Integer + 显式校验

#### CHG-SDK-INVPWD · 密码策略 VO
- **性质/侵入**:新增 | 🟡(与原版同名VO并存) | 原版:⚠️
- d1 🟡 d2 🟢 d3 🟢 d4 🟡 | **综合 🟡**
- 两份同名 VO 并存易引用混淆。建议合并或明确区分

#### CHG-RUOYI · 若依通用工具集
- **性质/侵入**:新增 | 🟢 | 原版:⚠️
- d1 🟢 d2 🔴 d3 🔴 d4 🟡 | **综合 🔴**
- SqlUtil.java:16 SQL_REGEX 黑名单可绕过(注释/编码/嵌套);StringUtils 无 XSS 过滤;与原版 apache commons 重复造轮子,类名冲突风险
- 建议:SqlUtil 黑名单不可依赖,务必后端参数化查询;工具集去重

#### CHG-SYSCONF · sys_config 键值参数表
- **性质/侵入**:新增 | 🟢 | 原版:⚠️
- d1 🟢 d2 🔴 d3 🔴 d4 🟢 | **综合 🔴**
- 双缓存过渡态半成品;**ProxyInfoController.getConfig 无权限校验可读任意配置**(与 CHG-PROXY 呼应)
- 建议:立即给 /modify/getConfig 加权限注解 + key 白名单

### P2-B · 前端分享与门控

#### CHG-SHARE-LINK · 前端 fork 官方 share/link
- **性质/侵入**:修改 | 🔴侵入原版views | 原版:⚠️
- d1 🔴 d2 🟡 d3 🔴 d4 🟡 | **综合 🔴**
- **ShareProxy.ts:73 inIframe 硬编码 false**,index.vue:70 iframeError 检查被注释 → **点击劫持防护失效**;原版 views 被直接改,modify 版是冗余副本
- 建议:恢复 inIframe=isInIframe();统一一份实现

#### CHG-SHARE-PANEL · 前端 fork 官方 share/share
- **性质/侵入**:修改 | 🔴侵入原版views | 原版:⚠️
- d1 🔴 d2 🟡 d3 🟡 d4 🟡 | **综合 🟡**
- ShareHandler.vue:3 weight>=7 前端 UI 隐藏 + vertifyAuth 双重;原版加了 getDBVAuth 异步校验,modify 版反而不带;两份副本逻辑不一致
- 建议:确认后端有 weight>=7 校验;统一副本

#### CHG-FE-001 · 授权分享组件族
- **性质/侵入**:新增 | 🟢components/modify/ | 原版:✅
- d1 🟢 d2 🟡 d3 🟢 d4 🟢 | **综合 🟡**
- authDrShare.vue 4120 行 + shareComponent.vue 3124 行 = 7244 行,单文件过大;无硬编码权限判断,API 对应后端
- 建议:拆分大文件提升可维护性

#### CHG-FE-002~006,008,010,011 · 前端门控改造(合并评估)
- **性质/侵入**:修改 | 🔴侵入18+原版文件 | 原版:⚠️
- d1 🔴 d2 🟡 d3 🟡 d4 🟡 | **综合 🔴**
- 18+ 原版 views/layout 文件被直接改(import @/modify);双轨指令(v-permission + v-hasPerm)并存;vertifyAuth 和 v-hasPerm 都 **fail-closed**(permissions 为 null/空返回 false,姿态正确);getDeResourceAuthStats/getDBVAuth 有异步校验
- 建议:改用"包装覆盖"模式降低升级冲突

#### CHG-FE-008 · 会话/Token/缓存跨域改造
- **性质/侵入**:修改 | 🔴侵入原版config/axios | 原版:⚠️
- d1 🔴 d2 🟢 d3 🔴 d4 🟡 | **综合 🔴**
- 主动刷新(2分钟检查)+重试(2次指数退避)逻辑完整;**但 useCache 改 js-cookie 跨子域,token 存 cookie 非 HttpOnly,XSS 可读**;clear() 删除 cookie 未指定 domain,跨子域 cookie 删不掉,登出残留风险
- 建议:token 改 HttpOnly+Secure+SameSite;修复 clear 的 domain 参数

---

## 7. 全量总结矩阵(35 个评估条目)

### P0 阶段(14 个)

| Change | 组 | d1 | d2 | d3 | d4 | 综合 |
|---|---|---|---|---|---|---|
| CHG-001 SecurityConfig | A | 🔴 | 🟡 | 🟡 | 🔴 | **🔴** |
| CHG-002 双过滤器 | A | 🟡 | 🟡 | 🔴 | 🟡 | **🔴** |
| CHG-003 @RequireAuth | A | 🟢 | 🟡 | 🟡 | 🟡 | **🟡** |
| CHG-006 UASS/AD登录 | A | 🔴 | 🟡 | 🔴 | 🟡 | **🔴** |
| CHG-007a 若依RBAC | B | 🟡 | 🟡 | 🟡 | 🔴 | **🟡** |
| CHG-016 @ss+v-hasPerm | B | 🟡 | 🟡 | 🟡 | 🟡 | **🟡** |
| CHG-008 sys_auth底座 | C | 🟢 | 🟡 | 🟡 | 🟢 | **🟡** |
| CHG-009 BI分享ACL | C | 🟢 | 🟡 | 🔴 | 🟢 | **🔴** |
| CHG-013 数据集列权限 | D | 🟢 | 🟡 | 🟡 | 🟡 | **🟡** |
| CHG-014 数据集行权限 | D | 🟢 | 🟡 | 🔴 | 🟡 | **🔴** |
| CHG-017 SQL注入链路 | D | 🔴 | 🔴 | 🟡 | 🔴 | **🔴** |
| CHG-005 缓存切面 | D | 🟢 | 🟡 | 🔴 | 🟢 | **🔴** |
| CHG-007b BI权限计算 | D | 🟢 | 🟡 | 🟡 | 🟢 | **🟡** |
| CHG-010 数据源ACL | E | 🟢 | 🟡 | 🔴 | 🟢 | **🔴** |

### P1 阶段(12 个)

| Change | 组 | d1 | d2 | d3 | d4 | 综合 |
|---|---|---|---|---|---|---|
| CHG-AUTHCTX 上下文工具 | A | 🟢 | 🔴 | 🟡 | 🟡 | **🔴** |
| CHG-012 批量联动 | C | 🟢 | 🟡 | 🟡 | 🟢 | **🟡** |
| CHG-BIPERM-DTO 数据载体 | C | 🟢 | 🟡 | 🟢 | 🟢 | **🟢** |
| CHG-SDK-PERMDTO 签名变更 | D | 🔴 | 🔴 | 🟡 | 🔴 | **🔴** |
| CHG-015 数据源列权限 | E | 🟢 | 🟡 | 🔴 | 🟡 | **🔴** |
| CHG-030 分享后端扩展 | F | 🔴 | 🟡 | 🟡 | 🟡 | **🟡** |
| CHG-PROXY 分享代理 | F | 🟢 | 🟡 | 🔴 | 🟢 | **🔴** |
| CHG-031 菜单扩展 | B | 🔴 | 🔴 | 🟡 | 🔴 | **🔴** |
| CHG-UASS-AD UASS对接 | A | 🔴 | 🔴 | 🟡 | 🟡 | **🔴** |
| CHG-INFRA Redis/线程池 | G | 🟡 | 🟡 | 🟡 | 🔴 | **🟡** |
| CHG-004 操作日志切面 | G | 🟢 | 🟡 | 🟢 | 🟡 | **🟡** |
| CHG-CFG-UASS 认证配置 | A | 🟢 | 🟢 | 🔴 | 🟢 | **🔴** |

### P2 阶段(10 个)

| Change | 组 | d1 | d2 | d3 | d4 | 综合 |
|---|---|---|---|---|---|---|
| CHG-002-DEL 删除FilterConfig | A | 🟢 | 🟢 | 🟢 | 🟢 | **🟡** |
| CHG-LOGIN 登录DTO | A | 🟢 | 🟢 | 🟡 | 🟢 | **🟡** |
| CHG-SDK-INVPWD 密码VO | A | 🟡 | 🟢 | 🟢 | 🟡 | **🟡** |
| CHG-RUOYI 若依工具集 | G | 🟢 | 🔴 | 🔴 | 🟡 | **🔴** |
| CHG-SYSCONF 配置表 | G | 🟢 | 🔴 | 🔴 | 🟢 | **🔴** |
| CHG-SHARE-LINK 前端分享链接 | F | 🔴 | 🟡 | 🔴 | 🟡 | **🔴** |
| CHG-SHARE-PANEL 前端分享面板 | F | 🔴 | 🟡 | 🟡 | 🟡 | **🟡** |
| CHG-FE-001 分享组件族 | F | 🟢 | 🟡 | 🟢 | 🟢 | **🟡** |
| CHG-FE-002~011 前端门控 | F | 🔴 | 🟡 | 🟡 | 🟡 | **🔴** |
| CHG-FE-008 会话/Token跨域 | F | 🔴 | 🟢 | 🔴 | 🟡 | **🔴** |

### 全量统计

| 阶段 | 🔴 高风险 | 🟡 需关注 | 🟢 合理 | 小计 |
|---|---|---|---|---|
| P0 | 8 | 6 | 0 | 14 |
| P1 | 7 | 4 | 1 | 12 |
| P2 | 5 | 5 | 0 | 10 |
| **合计** | **20** | **15** | **1** | **36** |

### 按权限类别统计

| 权限类别 | 🔴 | 🟡 | 🟢 | 主要问题 |
|---|---|---|---|---|
| A 认证与RBAC | 7 | 3 | 0 | JWT密钥硬编码、FakeClassLoader、双ThreadLocal、authkey明文 |
| B 菜单功能权限 | 1 | 2 | 0 | ROOTID硬编码、双轨指令 |
| C 资源权限+操作 | 2 | 2 | 1 | removeOne越权、SDK breaking变更、getConfig越权 |
| D 数据集行列权限 | 4 | 2 | 0 | sysParams丢失、缓存空桩、侵入5核心类2255行 |
| E 数据源权限 | 2 | 0 | 0 | mergeAuthDetails BUG、无事务 |
| F 分享权限 | 3 | 2 | 0 | 点击劫持防护失效、token非HttpOnly、侵入18+原版文件 |
| G 支撑设施 | 1 | 3 | 0 | SqlUtil黑名单可绕过、getConfig越权、autoType白名单过宽 |

---

## 8. 补充整改建议(P1/P2 新增)

### P0-紧急补充

16. **ProxyInfoController.getConfig 越权**(CHG-PROXY/SYSCONF):加白名单 key 校验 + @RequireAuth,禁止读取任意 sys_config
17. **uass-config authkey 明文**(CHG-CFG-UASS):authkey/服务器地址移至环境变量或 Vault
18. **前端 token 存 cookie 非 HttpOnly**(CHG-FE-008):改 HttpOnly+Secure+SameSite;修复 clear 的 domain 参数
19. **inIframe 硬编码 false**(CHG-SHARE-LINK):恢复 inIframe=isInIframe(),恢复点击劫持防护

### P1-重要补充

20. **CHG-015 无事务**:saveColumnPermissions 补 @Transactional(跨数据源非原子)
21. **CHG-SDK-PERMDTO breaking 变更**:回滚 authTargetId Long→String,改用 Adapter 模式
22. **CHG-031 ROOTID 硬编码**:改为策略模式或扩展点,非硬改常量
23. **CHG-UASS-AD FakeClassLoader**:用 @ConfigurationProperties 替代,移除 main() 侵入
24. **CHG-RUOYI SqlUtil 黑名单**:不可依赖,务必后端参数化查询 + 白名单

### P2-改进补充

25. **前端侵入 18+ 原版文件**(CHG-FE-002~011):改用"包装覆盖"模式,降低升级冲突
26. **CHG-030 代码复制**:proxyInfo2 应通过 @XpackInteract 扩展点而非复制方法
27. **CHG-INFRA autoType 白名单**:收窄 `com.ruoyi` 范围;恢复 ehcache 变量化
28. **CHG-004 AOP 交织**:补 @Order;status 计算移到 async 提交前

---

## 附录:源码验证锚点索引

| 关键发现 | 文件:行号 |
|---|---|
| checkAuth 桩恒 true | `CorePermissionManage.java:8-14` |
| 5 个失效调用点 | ChartDataManage:122, DatasetDataManage:1292/1459, DatasetSQLManage:766, ResourceService:23 |
| JWT 密钥硬编码 | `CommunityTokenFilter.java:77`, `SubstituleLoginServer.java:138,202` |
| @RequireAuth 仅 3 处 | ChartDataServer:219, DatasetTreeServer:312/330 |
| SecurityContextHolder 未清 | `CommunityTokenFilter.java:111-115` |
| 超管旁路注释 | `PermissionManage.java:163(列)`, `:231(行)` |
| selectAuth 忽略参数 | `SysUserServiceImpl.java:105` |
| checkCreator 注释 | `AuthAspect.java:122-138` |
| 缓存空桩 | `SysUserServiceImpl.java:1184-1191, 1197-1202, 1239-1252` |
| userInfo 缓存 8h | `CommunityTokenFilter.java:91-96` |
| mergeAuthDetails BUG | `SysAuthDrShareServiceImpl.java:747-755` |
| removeOne 越权 | `SysAuthShareService.java:253-281` |
| sysParams 丢失 | PermissionManage diff 行205-230 |
| CHG-017 侵入规模 | PermissionManage:390 + DatasetDataManage:1034 + DatasetSQLManage:693 + DatasetTableFieldManage:62 + DatasetDataServer:76 = 2255 行 |
| insertRole 硬编码 | `SysUser.xml:281-284` role_id=2 |
| 默认密码 123456 | `SubstituleLoginServer.java:120` |
| personInfo 硬编码 admin | `SubstituteUserServer.java:55-65` |
| getConfig 越权(无鉴权读任意配置) | `ProxyInfoController.java:24-28` |
| SDK DTO breaking 变更(authTargetId Long→String) | `DataSetColumnPermissionsDTO.java:30`, `DataSetRowPermissionsTreeDTO.java:35` |
| ROOTID 0→2016 硬编码 | `MenuManage.java:30` |
| FakeClassLoader 注入 | `CoreApplication.java:20-29` |
| authkey 明文硬编码 | `uass-config.properties:18` |
| autoType 白名单含 com.ruoyi | `Constants:162` |
| ehcache ttl 硬编码 8h | `ehcache.xml:117` |
| inIframe 硬编码 false | `ShareProxy.ts:73` |
| token 存 cookie 非 HttpOnly | `useCache.ts`(js-cookie 跨子域) |
| SqlUtil 黑名单可绕过 | `SqlUtil.java:16` |
| saveColumnPermissions 无事务 | `ColumnPermissionService.java:50` |
| LogAspect status=2 永不落库 | `LogAspect.java:152→155` |
| SecurityUtils.isAdmin 硬编码 1L | `SecurityUtils.java:128` |
| 前端侵入 18+ 原版文件 | `views/` + `layout/` 下 18+ 文件 import @/modify |

---

## 附录：CHG-XXX 与 RXXXXXX 映射表

> **说明**：CHG-XXX 为本报告的分析编号（按权限改动分析顺序编排），对应 develop 分支的 git 改动；RXXXXXX 为腾讯文档《数据查询系统-事项跟踪》`todo_20260709` sheet 的需求ID。两者分属不同编号体系，本表用于建立对应关系，待逐步补充完整。
>
> 建立映射的方法：以 CHG 的改动摘要（文件:行号）回溯 develop 分支 git log，匹配腾讯文档 R 列的 commit-id，或对照 H 列需求描述。

### CHG → R 映射（待补充）

| CHG 编号 | 改动摘要 | 对应 RXXXXXX | 说明 |
|----------|----------|--------------|------|
| CHG-010 | mergeAuthDetails 权限合并语义错误 | 待确认 | |
| CHG-014 | sysParams 变量替换丢失 | 待确认 | |
| CHG-017 | 侵入 5 核心类 2255 行 + 前端 18+ 文件 | 待确认 | 升级最高冲突点 |
| CHG-PROXY | ProxyInfoController.getConfig 越权 | 待确认 | |
| CHG-FE-008 | 前端 token 存 cookie 非 HttpOnly | 待确认 | |
| CHG-SHARE-LINK | inIframe 硬编码 false | 待确认 | |
| CHG-001 ~ CHG-035 | （其余条目） | 待补充 | 完整清单见报告正文 |

### 已知权限相关需求（腾讯文档 todo_20260709）

以下为腾讯文档中与权限管理相关的需求，预期与部分 CHG 存在对应关系：

| RXXXXXX | 描述 | 状态 | 可能对应 CHG |
|---------|------|------|--------------|
| R25061101 | 角色控制（RBAC） | 已投产 | 待确认 |
| R25061603 | 行列权限 | 已投产 | 待确认 |
| R25082501 | 升级权限校验机制，与 V2 对齐 | 计划中 | 待确认 |
| R25251601 | 仪表板/数据大屏权限与数据集/数据源权限分开 | 已投产 | 待确认 |
