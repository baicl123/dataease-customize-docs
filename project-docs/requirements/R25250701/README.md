---
需求编号: R25250701
任务名称: 限制仅创建者/管理权限可取消发布
任务状态: 已投产
系统: BI
功能模块: 仪表板,数据大屏
任务分类: bug
优先级: 5
登记人: 唐柏蔚
登记日期: 2025/5/7 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-SHARE-PANEL
  - CHG-009
---
# 限制仅创建者/管理权限可取消发布
## 任务描述
被授权人（拥有"管理权限"）在编辑仪表板时点击"取消发布"，可以取消该仪表板的发布，需进行限制：只有创建者/管理权限（针对该资源）才可取消发布。
## 背景
取消发布是高敏操作，应仅允许资源创建者或对**该资源**具备管理权限者执行。若仅凭"拥有某管理权限"即放行，被授权人可能取消他人（创建者）已发布资源，越权。
> 注：与 R25101510（编辑权限即可取消发布）场景不同——R25101510 侧重"编辑权限用户对其自身资源的取消发布"；本需求强调"被授权人不得取消非自身/非其管理范围的发布"。两者共同约束为：取消发布需 `isCreator` 或对该资源 `isManager(...,4)`。
## 目标
取消发布前校验：仅当操作人是创建者，或对该资源具备管理权限（authType=4）时才放行；否则拦截。
## 设计方案
`DeResourceTree.operation('cancelPublish')` 以 `getAuth(curCanvasType, id, 4)`（管理权限）结合 `isCreator` 判定；被授权但不满足"该资源管理权限/创建者"条件时拦截并提示。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `operation(cmd==='cancelPublish')`（约 679–701 行）：`getAuth(curCanvasType.value, data.id, 3)` 收紧为"创建者或管理权限(4)"校验，拒绝越权取消发布。
## 后端设计
- `SysAuthShareService.isCreator/isManager`（CHG-009）提供创建者与该资源管理权限判定。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与 `DeResourceTree.cancelPublish` 权限校验核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：前端取消发布 → CHG-SHARE-PANEL；后端权限 → CHG-009。
## 测试与验收
- 用"被授权管理权限"的普通账号尝试取消创建者已发布的仪表板 → 被拦截。
- 用创建者本人或对该资源有管理权限者取消发布 → 成功。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（operation: cancelPublish）
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（isCreator / isManager）
