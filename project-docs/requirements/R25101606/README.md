---
需求编号: R25101606
任务名称: 根目录编辑权限下文件夹可删除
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
# 根目录编辑权限下文件夹可删除
## 任务描述
用户对根目录有编辑权限，但在此目录下新建的文件夹无法删除。
## 背景
根目录（pid=0）的编辑权限未被正确识别为"可删除其子文件夹"的凭据，导致删除被拦截。
## 目标
对根目录有编辑权限的用户，可删除在根目录下新建的文件夹。
## 设计方案
与 R25101604 同理：删除经 `handleDatasetTree` `isCreator("dataset", data.id)` 校验，该方法对根目录（pid=0）节点同样从 `sys_auth` 读取"根目录管理/编辑"权限；通过后走文件夹删除确认（含子项/授权统计）并 `delDatasetTree`。修复将"根目录编辑权限"纳入文件夹删除判定。
## 数据库设计
`core_dataset_group`：逻辑删除根目录下文件夹节点；`sys_auth` 同步清理。
## API设计
无新增或变更接口。复用 `delDatasetTree` / `getDatasetAuthStats`。
## 前端设计
- `dataset/index.vue`：`handleDatasetTree` `isCreator` 门控（含根目录场景）；文件夹删除分支（约 939）含 `getDatasetAuthStats` 统计确认。
## 后端设计
- `isCreator` 对 pid=0 节点按根目录权限判定；`DatasetTreeServer` `delDatasetTree` 逻辑删除。
## 实现记录
- 无 commit 可 `git show`。现有 `isCreator` 门控已综合根目录编辑权限，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：dataset/index.vue→CHG-FE-005、DatasetTreeServer→CHG-018。
## 测试与验收
- 对根目录有编辑权限 → 可删除根目录下自建文件夹。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`、`core/core-backend/.../dataset/server/DatasetTreeServer.java`
