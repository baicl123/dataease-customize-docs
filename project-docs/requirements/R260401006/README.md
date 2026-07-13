---
需求编号: R260401006
任务名称: 数据集文件夹下新增数据集创建人岗位不显示
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2026/4/1 11:04
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
commit-id: ['2329d738']
投产日期: 2026年4月9日
updated: 2026-07-13
关联Change:
  - CHG-009
---
# 数据集文件夹下新增数据集创建人岗位不显示
## 任务描述
在数据集文件夹下新增数据集后，权限列表中该数据集创建人的"岗位"信息不显示。
## 背景
权限列表查询 `selectAllPermListByQuery` 在 user 分支原来只取 `sp.post_id`/`sp.post_name`（即"该权限对象本身为 post 类型"时关联的岗位）。当权限对象为 user、而该 user 自身有岗位时，未关联 `sys_user_post`/`sys_post`，导致 `post_id`/`post_name` 为空，前端"创建人岗位"列空白。
## 目标
user 类型权限对象也能正确带出其岗位信息。
## 设计方案
把 `post_id`/`post_name` 由单一取值改为 `CASE`：
- `auth_obj_type='post'` → 取 `sp.post_id`/`sp.post_name`（原逻辑）；
- `auth_obj_type='user'` → 取 `sp1.post_id`/`sp1.post_name`（新增 `sys_user_post sup1` + `sys_post sp1` 关联）；
- 其它 → `NULL`。
同时 `dpName` 模糊过滤条件补充 `sp1.post_name`，使按岗位名检索 user 对象也生效。
## 数据库设计
无新增表/字段。仅调整 `selectAllPermListByQuery` 的 SELECT 列与 JOIN。
## API设计
无新增或变更接口。查询结果集 `post_id`/`post_name` 列取值逻辑变更，接口签名不变。
## 前端设计
无（前端读取既有 `postName` 字段即可正确显示）。
## 后端设计
- `SysAuthShareMapper.xml#selectAllPermListByQuery`：
  - `post_id`/`post_name` 改为 `CASE sa.auth_obj_type WHEN 'post' THEN sp.post_id WHEN 'user' THEN sp1.post_id ELSE NULL END` / 同名 `post_name`。
  - 新增 `left join sys_user_post sup1 ON sup1.user_id=su.user_id` 与 `left join sys_post sp1 ON sp1.post_id=sup1.post_id`。
  - `dpName` 过滤 `or sp1.post_name like ...`。
## 实现记录
- 验证 commit：`2329d738`（"修复selectAllPermListByQuery少了岗位名称问题"，SysAuthShareMapper.xml +14/-2）。
- CHG 关联：`SysAuthShareMapper.xml` → CHG-009。
## 测试与验收
- 文件夹下新增数据集 → 权限列表该创建人行的"岗位"列正确显示其岗位名称。
- 按岗位名检索 user 对象生效。
## Review记录
（无）
## 参考资料
- commit `2329d738`：修复selectAllPermListByQuery少了岗位名称问题
- 源码：`core/core-backend/src/main/resources/mybatis/SysAuthShareMapper.xml`
