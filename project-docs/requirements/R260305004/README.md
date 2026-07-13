---
需求编号: R260305004
任务名称: 权限管理弹窗按岗位搜索为空修复
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2026/3/5 16:10
开发跟进人: 刘兴娟
测试跟进人: 董婉晴
投产日期: 2026年4月9日
commit-id:
  - b0da1ec36
updated: 2026-07-13
关联Change:
  - CHG-010
  - CHG-009
---
# R260305004 - 权限管理弹窗按岗位搜索为空修复
## 任务描述
权限管理弹窗用岗位去搜索，搜索结果为空，实际上这个岗位是被授权存在的。
## 背景
授权查询 SQL 的 `dpName`（部门/岗位名）模糊条件只匹配 `sp.post_name`（授权记录自身关联的岗位名），未匹配用户真实所属岗位 `sp1.post_name`（`sys_user_post → sys_post`）。当用户通过"用户"维度授权、其岗位来自 `sys_user_post` 时，按岗位名搜索无法命中。
## 目标
授权弹窗按岗位名搜索时同时匹配用户真实所属岗位（`sp1.post_name`）。
## 设计方案
在 `SysAuthDrShareMapper.xml` 与 `SysAuthShareMapper.xml` 的 `dpName` 模糊条件中追加 `or sp1.post_name like concat('%', #{query.dpName}, '%')`。
## 数据库设计
无数据库结构变更（查询条件扩展）。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
无前端逻辑变更。
## 后端设计
- `core/core-backend/src/main/resources/mybatis/SysAuthDrShareMapper.xml`（CHG-010）：`dpName` 条件增加 `or sp1.post_name like concat('%', #{query.dpName},'%')`。
- `core/core-backend/src/main/resources/mybatis/SysAuthShareMapper.xml`（CHG-009）：`dpName` 条件同样增加 `sp1.post_name` 匹配。
## 实现记录
> 以下基于 `git show b0da1ec36`（commit message：修复权限管理弹窗岗位搜索为空，作者 lxj，2026-03-06）的真实改动：
- 两处 Mapper 的 `dpName` 模糊条件均追加 `or sp1.post_name like concat('%', #{query.dpName},'%')`，使按用户真实所属岗位名可搜索命中。
## 测试与验收
- 授权弹窗按岗位名搜索：能正确返回该岗位被授权的用户记录。
- 回归：按部门名、用户名搜索正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-backend/src/main/resources/mybatis/SysAuthShareMapper.xml`
