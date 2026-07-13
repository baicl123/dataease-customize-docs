---
需求编号: R25102411
任务名称: 数据集、仪表板、数据大屏的新增授权的用户表清单只显示了HDSsys这一个用户
任务状态: 已投产
系统: BI
功能模块: DataEase
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/24 16:23
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: []
投产日期: 2025/10/29
updated: 2026-07-13
关联Change: []
---
## 任务描述
数据集、仪表板、数据大屏三类资源新增授权时，授权弹窗的用户清单只显示了 `HDSsys` 这一个用户，其余用户未列出，导致无法授权给其他用户。
## 背景
授权用户查询返回结果异常，仅返回内置用户 `HDSsys`（可能为默认/系统用户），正常情况下应列出全部可授权用户。属严重权限配置 bug。
## 目标
授权用户清单正确列出全部可授权用户，而非仅 `HDSsys`。
## 设计方案
修正授权用户查询逻辑：去除错误的单用户过滤/默认值，按关键字与部门/角色正确返回用户列表。
## 数据库设计
未识别结构变更（查询逻辑修复）。
## API设计
数据质量待核实：推测修正授权用户列表接口（`SysAuthShareService` 用户查询）的返回，非新增端点。
## 前端设计
数据质量待核实：授权弹窗（`shareComponent.vue`）用户表格正确渲染全部返回用户，而非单条。
## 后端设计
- 源码线索（已核实）：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthShareService.java` 含授权用户查询逻辑；`HDSsys` 为内置/系统数据源或用户标识，可能在查询中被误当作唯一返回。
- 推测原查询因条件错误（如 `username='HDSsys'` 硬编码残留、或关联查询返回空集兜底为单条）仅返回 `HDSsys`，修正后返回完整用户集。
## 实现记录
- 无 commit id（CSV 未登记），依据 CSV 描述 + 源码线索（SysAuthShareService 用户查询）推断，标注「数据质量待核实」。
- 关联 Change（推断）：CHG-009（SysAuthShareService 授权用户查询）/ CHG-FE-001（授权弹窗渲染）。
- 关联需求：R25102409（搜不到创建人，同类用户查询问题）。
## 测试与验收
- 数据集/仪表板/数据大屏新增授权，用户清单列出全部可授权用户（含创建人），不限于 `HDSsys`。
- 搜索/过滤功能正常。
## Review记录
## 参考资料
- 源码：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthShareService.java`（授权用户查询）
