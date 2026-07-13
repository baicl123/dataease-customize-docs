---
需求编号: R251113001
任务名称: 授权列表显示岗位信息修复
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 可用性优化
优先级: 5
登记人: 罗春
登记日期: 2025/11/13 9:18
开发跟进人: 刘兴娟
测试跟进人: 罗春
投产日期: 2026年1月8日
commit-id:
  - e8da9b9da
updated: 2026-07-13
关联Change:
  - CHG-010
  - CHG-009
---
# R251113001 - 授权列表显示岗位信息修复
## 任务描述
用户岗位表数据变更后，给用户授权时需取到对应岗位；个人中心现在只有用户名和部门信息，也得显示岗位信息。即授权列表中按"用户"维度授权时，未正确带出该用户的岗位名称。
## 背景
授权查询 SQL（`SysAuthDrShareMapper.xml` / `SysAuthShareMapper.xml`）在拼接用户岗位名称时，使用 `sp.post_name`（`sys_auth_*` 表自身关联的 `sys_post`），而非用户真实所属岗位（`sys_user_post → sys_post`）。当用户岗位变更后，授权列表展示的岗位信息与实际不一致/为空。
## 目标
授权列表按用户维度查询时，岗位名称取自用户真实所属岗位（`sys_user_post sup1 → sys_post sp1`）。
## 设计方案
在两处 Mapper XML 中增加 `sys_user_post sup1` 与 `sys_post sp1` 的左连接，并将 `sp.post_name` 改为 `sp1.post_name`（同时移除原 `sp.post_name` 误用）。
## 数据库设计
无数据库结构变更（仅查询 SQL 关联调整）。
## API设计
无新增或变更的 HTTP 接口（查询 SQL 调整，接口契约不变）。
## 前端设计
无前端逻辑变更（列表渲染字段名保持 `post_name`）。
## 后端设计
- `core/core-backend/src/main/resources/mybatis/SysAuthDrShareMapper.xml`（CHG-010）：
  - 移除 `,sp.post_name`，新增 `,sp1.post_name`。
  - 增加 `left join sys_user_post sup1 ON sup1.user_id=su.user_id` 与 `left join sys_post sp1 ON sp1.post_id=sup1.post_id`。
- `core/core-backend/src/main/resources/mybatis/SysAuthShareMapper.xml`（CHG-009）：
  - `selectList` 的 `sp.post_name` 改为 `sp1.post_name`。
  - 增加同样的 `sup1` / `sp1` 左连接。
## 实现记录
> 以下基于 `git show e8da9b9da`（commit message：`修复用户维度授权不显示岗位信息问题`，作者 lxj，2025-11-25）的真实改动：
- `SysAuthDrShareMapper.xml`：select 列去掉 `sp.post_name`，新增 `sp1.post_name`；FROM 后追加 `sys_user_post sup1` / `sys_post sp1` 左连接。
- `SysAuthShareMapper.xml`：`selectList` 列 `sp.post_name` → `sp1.post_name`，并追加 `sup1` / `sp1` 左连接。
## 测试与验收
- 给用户授权后查看授权列表：岗位名称显示为该用户真实所属岗位（随 `sys_user_post` 变更）。
- 个人中心/授权弹窗：岗位信息与实际一致。
- 回归：按部门/岗位维度授权不受影响。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-backend/src/main/resources/mybatis/SysAuthShareMapper.xml`
