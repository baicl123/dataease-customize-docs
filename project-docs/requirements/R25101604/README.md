---
需求编号: R25101604
任务名称: 编辑权限文件夹下数据集可删除
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/11/3 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年1月8日
updated: 2026-07-13
关联Change:
  - CHG-FE-005
  - CHG-018
---
# 编辑权限文件夹下数据集可删除
## 任务描述
用户对某文件夹（如 1016）有编辑权限，其下新建的数据集却无法删除。
## 背景
原删除权限判断只认"管理权限"或"创建者"，未把"父文件夹编辑权限"纳入，导致有编辑权限的用户无法删除该文件夹下的数据集。
## 目标
对父文件夹有编辑权限的用户，可删除其下的数据集。
## 设计方案
删除入口统一经 `handleDatasetTree` 的 `isCreator("dataset", data.id)` 校验（该方法已综合"创建者 / 父级管理 / 父级编辑"判定）。通过后走数据集删除确认（`perDelete` + `getDatasetAuthStats` 统计），`delDatasetTree` 执行。修复把"父文件夹编辑权限"纳入删除判定。
## 数据库设计
`sys_auth`：删除数据集时清理其授权记录。
## API设计
无新增或变更接口。复用 `delDatasetTree` / `getDatasetAuthStats` / `perDelete`。
## 前端设计
- `dataset/index.vue`：`handleDatasetTree` `isCreator` 门控（约 1013 行）；数据集删除分支（约 822）含 `perDelete` 与统计确认。
## 后端设计
- 权限判定 `isCreator` 综合父级编辑权限；`DatasetTreeServer` `delDatasetTree` 逻辑删除。
## 实现记录
- 无 commit 可 `git show`。现有 `isCreator` 门控已综合父级编辑权限，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：dataset/index.vue→CHG-FE-005、DatasetTreeServer→CHG-018。
## 测试与验收
- 对文件夹有编辑权限 → 可删除其下数据集，确认框正常弹出。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`、`core/core-backend/.../dataset/server/DatasetTreeServer.java`
