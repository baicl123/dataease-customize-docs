---
需求编号: R25252001
任务名称: 资源/数据源信息的创建人信息加上user_id和部门
任务状态: 已投产
系统: BI
功能模块: DataEase
任务分类: 可用性优化
优先级: 5
登记人: 罗春
登记日期: 2025/5/20 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: []
投产日期: 2025/10/29
updated: 2026-07-13
关联Change: []
---
## 任务描述
在资源/数据源等信息的创建人展示处，除展示创建人姓名外，增加 `user_id` 与所属部门信息，便于精确识别与排查。
## 背景
创建人仅显示姓名时，重名或需关联账号时难以定位，补充 user_id 与部门可提升可维护性。
## 目标
资源/数据源信息展示中创建人附带 user_id 与部门。
## 设计方案
在资源详情/列表的创建人字段拼接或并列展示 user_id、部门；后端返回创建人信息时携带对应字段。
## 数据库设计
未识别结构变更（创建人 user_id、部门信息在 `sys_user`/`sys_dept` 既有表中，属展示层补充）。
## API设计
数据质量待核实：推测在资源信息返回 DTO 中补充 user_id/部门字段，复用现有详情接口，非独立新端点。
## 前端设计
- 源码线索（已核实）：`core/core-frontend/src/locales/zh-CN.ts`、`en.ts`、`tw.ts`、`en-US.ts` 含 creator 相关文案；`core/core-frontend/src/utils/canvasUtils.ts` 涉及 creator 处理。
- 推测前端在资源信息展示处（详情面板/列表）将 creator 与 user_id、deptName 一并展示。
## 后端设计
数据质量待核实：推测资源查询（`DatasourceServer`/`DatasetTreeServer` 等）在组装创建人信息时关联 `sys_user` 的 user_id 与部门名返回。
## 实现记录
- 无 commit id（CSV 未登记），依据 CSV 描述 + 源码线索（creator 文案/canvasUtils）推断，标注「数据质量待核实」。
- 关联 Change（推断）：CHG-FE-006（datasource 前端）/ CHG-018（DatasetTreeServer 创建人信息）。
## 测试与验收
- 资源/数据源详情与列表显示创建人姓名 + user_id + 部门。
- 信息准确，重名用户可通过 user_id 区分。
## Review记录
## 参考资料
- 源码线索：`core/core-frontend/src/utils/canvasUtils.ts`、`locales/*`（creator 文案）
