---
需求编号: R25101515
任务名称: 编辑权限也可重命名并修正提示
任务状态: 已投产
系统: BI
功能模块: 仪表板
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/15 0:00
开发跟进人: 刘兴娟
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-SHARE-PANEL
  - CHG-009
---
# 编辑权限也可重命名并修正提示
## 任务描述
重命名的提示信息需要修改；并且拥有编辑权限也应可以重命名（原仅管理/创建者）。
## 背景
重命名是常见维护操作。原 `DeResourceTree.operation('rename')` 仅以 `isCreator` 校验，编辑权限用户无法重命名，且提示文案不准确。
## 目标
编辑权限用户可执行重命名；重命名提示信息准确（区分无权限原因）。
## 设计方案
重命名校验由仅"创建者"放宽到"管理或编辑权限"：以 `isManager(resourceType, id, 3)`（编辑权限）或 `isCreator` 判定；提示文案据真实缺失权限调整。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `operation(cmd==='rename')`（约 458–464 行）：原 `isCreator` 校验失败提示"没有管理或编辑权限不能重命名！"；修正为编辑权限（authType=3）亦可，并准确提示。
## 后端设计
- `SysAuthShareService.isManager/isCreator` 提供编辑/管理/创建者判定（CHG-009）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与 `DeResourceTree.operation('rename')` 的 `isCreator` 校验及提示文案核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：仪表板树 → CHG-SHARE-PANEL；后端权限 → CHG-009。
## 测试与验收
- 用仅编辑权限账号对仪表板/文件夹重命名，操作成功且提示准确。
- 无编辑/管理/创建者权限账号重命名，被正确拦截并准确提示。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（operation: rename）
