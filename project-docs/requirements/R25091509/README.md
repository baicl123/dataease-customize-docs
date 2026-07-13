---
需求编号: R25091509
任务名称: 创作者和管理员同级别
任务状态: 已投产
系统: BI
功能模块: DataEase
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2025/9/15 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: []
投产日期: 2025/10/29
updated: 2026-07-13
关联Change: []
---
## 任务描述
权限模型中，资源的「创建者（创作者）」与「管理员」应处于同等级别，即创建者享有与管理员一致的资源管控能力（如编辑、授权、删除等）。
## 背景
原逻辑中创建者权限可能低于管理员，导致创建者对自己创建的资源无法执行某些管理操作，体验不一致。
## 目标
创建者权限等同管理员，统一资源管控级别。
## 设计方案
在权限判断基础设施中，将 `isCreator` 与 `isManager` 视为同等级别（创建者自动具备管理员级操作权限），或在管理类校验处对创建者放行。
## 数据库设计
未识别结构变更（属权限判定逻辑调整）。
## API设计
数据质量待核实：未见新增接口证据，为权限判定逻辑调整，非独立端点。
## 前端设计
数据质量待核实：授权/管理操作按钮的显隐可基于「创建者或管理员」统一判定，无需区分。
## 后端设计
- 源码线索（已核实）：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthShareService.java` 中 `isManager(resourceType, resourceId, 4)`(261) 与 `isCreator(long resourceId)`(283) 为两个独立判定；`deleteAllAuth` 等清理逻辑亦依赖创建者/管理员识别。
- 推测在管理类校验（如 `getAuth(...,4)` 管理权限、授权入口）处，将 `isCreator || isManager` 合并等同处理，使创建者获得与管理员同级管控权。
## 实现记录
- 无 commit id（CSV 未登记），依据 CSV 描述 + 源码线索（`isCreator`/`isManager`）推断，标注「数据质量待核实」。
- 关联 Change（推断）：CHG-009（SysAuthShareService 权限判定）。
- 关联需求：R25101515（编辑权限可重命名，放宽创建者判定）、R25102105（创作者被撤权仍可查看，以授权为准）为同体系权限调整。
## 测试与验收
- 创建者对自己的资源可执行编辑/授权/删除等管理操作（与管理员一致）。
- 非创建者且无管理权限的用户被拦截。
## Review记录
## 参考资料
- 源码：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthShareService.java`（isCreator/isManager）
