# 交叉核对报告：腾讯文档需求 × study-docs 代码盘点

> 自动生成：2026-07-10 ｜ 数据源：腾讯文档 `数据查询系统-事项跟踪`(sheet `todo`) × `study-docs`（`inventory.tsv` + `changes.tsv`）

## 一、方法

两份记录描述同一批二次开发工作，但各自独立维护：
- **腾讯文档**：需求/变更台账（需求ID、功能模块、状态、commit id 等）
- **study-docs**：代码级盘点（487 文件 → 89 个 Change `CHG-NNN`，由 `inventory.tsv` 的 `commits`/`change_ids` 关联）

交叉核对采用**两层匹配**（源码是唯一真理）：

1. **硬匹配（commit 实证）**：文档 `commit id` → `git diff-tree` 取实际改动文件 → `inventory.tsv`（`path → change_ids`）映射到 `CHG-NNN`。
2. **软匹配（module 推断）**：文档 `功能模块` → study-docs `module` 启发式映射（`数据源→datasource`、`数据集→dataset/-permission`、`仪表板/数据大屏→visualization`、`工作台/门户→frontend-views/menu`、`模板→backend-official-other/frontend-chart`、`若依→sys-user-role-menu/backend-*`、`AI→backend-modify-other`；`DataEase`/`v1` 过于宽泛不参与，避免噪声）。软匹配**非 commit 实证**，仅供追溯。

## 二、统计摘要

- 去重需求数：**399**（其中 2 个需求ID在文档中存在多行，已合并）
- 文档含 commit 记录的行：108 ／ 无 commit 记录：291
- 硬匹配（commit 实证）关联到代码 Change：**96** 个需求
- 软匹配（module 推断）有推断 Change：**303** 个需求
- 状态分布：
  - 已投产：270
  - 计划中：109
  - 忽略：12
  - (空)：5
  - 待投产：2
  - SIT测试：2
  - 开发中：1

### 清单落点（gen_index 分流）

- 已投产 → `CHANGE_LOG.md`：**268** 项
- 未投产（计划中/开发中/SIT测试/待投产/空状态归一为计划中）→ `TODO_LIST.md`：**119** 项
- 忽略 → 跳过：**12** 项
- 合计：268 + 119 + 12 = **399** ✓

## 三、数据质量发现（需人工核实）

1. **重复需求ID（已合并）**：R25110604, R260116009 —— 同一需求ID在文档中被拆成多条子任务记录，目录已合并，功能模块与 commit 取并集。
2. **非标准状态（已规范化）**：`待投产`(2) 保留字面并路由至 TODO_LIST；空状态(5) 归一为 `计划中`。
3. **文档 commit 在代码仓对象库中不存在（18 个 token）**：经 `git cat-file` 全量核查，这些哈希在本地克隆中均无对应对象，疑为记录有误或来自未拉取分支。涉及需求见下方「文档侧未匹配-数据质量」类。

## 四、代码侧未匹配清单（无需求可追溯的 Change）

共 **18** 个代码 Change 未被任何需求的 commit 或功能模块追溯到。多为**基础/基础设施类变更**（认证骨架、分享前后端、SDK DSL、构建/DB 迁移等），说明需求台账对这些底层改动覆盖不足。建议逐项补充需求记录或确认是否应归入「忽略」。

| Change | 标题 | module | disposition |
| --- | --- | --- | --- |
| CHG-001 | 搭建 Spring Security 无状态 JWT 认证骨架 | auth | MIGRATE-TO-AUTH |
| CHG-002-DEL | 删除已失效的 FilterConfig | auth | DELETE |
| CHG-003 | 基于 SpEL 的资源级权限校验切面 (@RequireAuth) | auth | 混合 |
| CHG-030 | 外链分享后端 | share | 混合 |
| CHG-CFG-BUILD | 构建/日志配置 | infra-config | KEEP |
| CHG-DB-BASELINE | Flyway 基线 schema | db-migration | KEEP |
| CHG-DB-COCKPIT | cockpit_dashboard 驾驶舱仪表板表 | db-migration | KEEP |
| CHG-DEAD-DST-DEL | 删除 sdk-common/constant/DataSourceType 死代码 | sdk-common | DELETE |
| CHG-FE-009 | 品牌/标题/版本检测/启动注入 | frontend-other | KEEP |
| CHG-FE-014 | 构建配置与可移植性 | frontend-build | KEEP |
| CHG-FE-PAGINATION | 通用分页组件独立 fork | frontend-modify | KEEP |
| CHG-SDK-GRIDDSL | SDK 通用查询 DSL | sdk-common | KEEP |
| CHG-SDK-INVPWD | 密码失效检查 VO | sdk-api | MIGRATE-TO-AUTH |
| CHG-SDK-META | SDK-api 元数据字段扩展 (description/deptName) | sdk-api | KEEP |
| CHG-SDK-MISC | SDK common 零散扩展 | sdk-common | 混合 |
| CHG-SDK-PERMDTO | SDK-api 权限对象签名调整 (breaking) | sdk-api | KEEP |
| CHG-SHARE-LINK | 外链分享渲染侧（观众入口 fork） | frontend-modify | 混合 |
| CHG-SHARE-PANEL | 分享面板管理侧（生产者入口 fork） | frontend-modify | 混合 |

## 五、文档侧未匹配清单

共 **86** 个需求无法关联到具体代码 Change，分两类：

### 5.1 数据质量类：commit 仓中不存在（13 个）

| 需求ID | 功能模块 | 状态 | commit 明细 |
| --- | --- | --- | --- |
| R25102402 | 数据源 | 已投产 | 056a2786:仓中不存在 |
| R25102407 | 数据源 | 已投产 | 32111d4e:仓中不存在 |
| R260109008 | DataEase、若依、门户 | 已投产 | cff6c469:仓中不存在 |
| R260112001 | 仪表板、数据大屏 | 已投产 | fe0d5178:仓中不存在 |
| R260117001 | DataEase | 已投产 | 07881aeb:仓中不存在 | 7d6c7b60:仓中不存在 | e5839ab8:仓中不存在 |
| R260206004 | DataEase、若依 | 已投产 | 6d4f4a3e:仓中不存在 |
| R260310001 | 数据源 | 已投产 | b4237886:仓中不存在 |
| R260309002 | DataEase | 已投产 | 46ae4ee0:仓中不存在 |
| R260309003 | DataEase | 已投产 | 1c21595e:仓中不存在 |
| R260309004 | DataEase | 已投产 | 6f56b772:仓中不存在 |
| R260318001 | 数据源、若依 | 已投产 | 282f2153:仓中不存在 |
| R260318003 | DataEase、若依 | 已投产 | d8cfc8e3:仓中不存在 |
| R260320028 | 数据源 | 已投产 | 708c3d66:仓中不存在 | fd5fdbbb:仓中不存在 |

### 5.2 真正孤立类：无 commit 且功能模块无法映射到代码（73 个）

这些需求未记录 commit，且功能模块为空或仅含宽泛标签（DataEase/v1），无法关联到具体代码 Change。多为早期/规划中项，建议补全功能模块或确认范围。

| 需求ID | 功能模块 | 状态 |
| --- | --- | --- |
| R25042102 | DataEase | 已投产 |
| R25251501 | DataEase | 开发中 |
| R25251901 | DataEase | 忽略 |
| R25252001 | DataEase | 已投产 |
| R25060301 | DataEase | 计划中 |
| R25061601 | DataEase | 计划中 |
| R25061101 | DataEase | 已投产 |
| R25061604 | DataEase | 计划中 |
| R25061606 | DataEase | 计划中 |
| R25070101 | DataEase | 计划中 |
| R25070801 | DataEase | 计划中 |
| R25071401 | DataEase | 已投产 |
| R25072101 | DataEase | 已投产 |
| R25072801 | DataEase | 计划中 |
| R25080802 | DataEase | 已投产 |
| R25082904 | DataEase | 已投产 |
| R25090201 | DataEase | 忽略 |
| R25090501 | DataEase | 计划中 |
| R25090802 | DataEase | 已投产 |
| R25090803 | DataEase | 已投产 |
| R25091001 | DataEase | 已投产 |
| R25091002 | DataEase | 已投产 |
| R25091003 | DataEase | 计划中 |
| R25091004 | DataEase | 计划中 |
| R25091006 | DataEase | 已投产 |
| R25091202 | DataEase | 已投产 |
| R25091203 | DataEase | 计划中 |
| R25091207 | DataEase | 已投产 |
| R25091208 |  | 计划中 |
| R25091509 | DataEase | 已投产 |
| R25091603 | DataEase | 已投产 |
| R25091604 | DataEase | 已投产 |
| R25091701 | DataEase | 已投产 |
| R25091702 | DataEase | 已投产 |
| R25091703 | DataEase | 计划中 |
| R25091804 | DataEase | 已投产 |
| R25091902 | DataEase | 已投产 |
| R25092301 | DataEase | 已投产 |
| R25092516 | DataEase | 计划中 |
| R25092517 | DataEase | 计划中 |
| R25093001 | DataEase | 计划中 |
| R25093003 | DataEase | 计划中 |
| R25093007 | DataEase | 计划中 |
| R25093011 | DataEase | 忽略 |
| R25101714 | DataEase | 已投产 |
| R25102204 | DataEase | 已投产 |
| R25102209 | DataEase | 已投产 |
| R25102404 | DataEase | 已投产 |
| R25102409 | DataEase | 已投产 |
| R25102411 | DataEase | 已投产 |
| R25102703 | DataEase | 计划中 |
| R25103103 | DataEase | 忽略 |
| R251121002 | DataEase | 已投产 |
| R251126004 | DataEase | 已投产 |
| R260115001 | DataEase | 忽略 |
| R260116002 | DataEase | 计划中 |
| R260116006 | DataEase | 计划中 |
| R260117002 | DataEase | 忽略 |
| R260121001 | DataEase | 计划中 |
| R260123009 | DataEase | 计划中 |
| R260209001 | DataEase、v1 | 计划中 |
| R260302002 | DataEase | 计划中 |
| R260302003 | DataEase | 计划中 |
| R260316001 | DataEase | 已投产 |
| R260317004 | DataEase | 已投产 |
| R260428004 |  | (空) |
| R260512001 |  | 计划中 |
| R260513002 |  | 计划中 |
| R260709014_1 |  | 计划中 |
| R260710001_1 |  | 计划中 |
| R260710002 |  | 计划中 |
| R260710003 |  | 计划中 |
| R260710004 |  | 计划中 |

## 六、结论与建议

- 399 个 BI 需求已全部建立 `requirements/<ID>/` 目录，frontmatter 含中文键、代码关联（硬/软匹配）。
- 已投产 268 项、未投产 119 项、忽略 12 项，清单口径自洽。
- **关键待办**：① 核实 18 个缺失 commit 哈希；② 为 18 个孤立代码 Change 补充需求记录或标记忽略；③ 补全真正孤立类需求的功能模块。

> 原始机器可读数据见 `project-docs/.work/`：`crosscheck.csv`、`unmatched_doc.csv`、`unmatched_code.csv`。
