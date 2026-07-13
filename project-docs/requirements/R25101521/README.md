---
需求编号: R25101521
任务名称: 创作者被撤销权限后不应仍可查看
任务状态: 已投产
系统: BI
功能模块: 仪表板
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/15 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-009
  - CHG-SHARE-PANEL
---
# 创作者被撤销权限后不应仍可查看
## 任务描述
创作者（创建者）本身已无权限了，但是还能查看该资源（权限回收未生效）。
## 背景
"创建者默认可见"是常见默认策略，但当管理员显式回收创建者对该资源的授权后，列表/可见性仍按"创建者"放行，导致越权可见。需让可见性严格以 `sys_auth_share` 授权记录为准（创建者被显式回收后即不可见）。
## 目标
创建者被撤销授权后，不再能查看该资源；可见性以授权记录为准。
## 设计方案
可见性/列表查询统一以 `SysAuthShareService` 的授权判定（含顶层 `getTopLevelResourceId` 回溯）为准；移除"创建者无条件可见"的硬编码放行，或对创建者可见性也走授权校验，被回收即不可见。
## 数据库设计
无（依赖 `sys_auth_share` 授权记录）。
## API设计
无新增或变更接口。
## 前端设计
- 列表/树以 `interactiveStore.getPanel/getScreen` 返回的可见节点为准（受后端授权过滤）。
## 后端设计
- `core/core-backend/.../modify/service/impl/SysAuthShareService.java`：可见性判定 `getAuth/isCreator` 结合 `sys_auth_share` 授权；创建者被回收授权后，顶层 `getTopLevelResourceId` 回溯判定返回无权限，列表不再返回该资源（CHG-009）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与 `SysAuthShareService` 可见性/顶层判定核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：后端授权可见性 → CHG-009；前端展示 → CHG-SHARE-PANEL。
## 测试与验收
- 管理员回收某创建者对其仪表板的授权；该创建者刷新后列表不再显示该资源，且直接访问被拦截。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（getAuth / getTopLevelResourceId）
