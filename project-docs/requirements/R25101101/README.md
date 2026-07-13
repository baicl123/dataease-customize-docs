---
需求编号: R25101101
任务名称: 无权限文件夹中新建提示优化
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
---
# 无权限文件夹中新建提示优化
## 任务描述
在没有权限的文件夹中新建数据集/子文件夹时，提示信息不准确或不符合实际操作。
## 背景
原逻辑对"无权限目录"下的新建操作提示不友好（如误报其它错误或无提示）。需统一为明确的"没有管理或编辑权限"拦截提示。
## 目标
在无权限文件夹中执行新建（数据集/文件夹）时，给出准确、统一的权限拦截提示。
## 设计方案
数据集树操作统一收口到 `handleDatasetTree(cmd, data)`。进入即调用 `isCreator("dataset", data.id)` 校验当前用户对该目录是否有管理/编辑权限；无权限时 `ElMessage.error('没有管理或编辑权限')` 并 `return`，阻断后续新建流程。新建入口（`datasetCreate` 权限）与目录权限校验解耦：有按钮权限但无目录权限时，以目录权限为准拦截。
## 数据库设计
无。
## API设计
无新增或变更接口。依赖既有 `isCreator` / `getAuth` 鉴权接口。
## 前端设计
- `core/core-frontend/src/views/visualized/data/dataset/index.vue`：`handleDatasetTree`（约 1010 行）先 `isCreator("dataset", data.id)`，非创建者 → 报错返回；新建走 `createDataset` / `creatDsFolder.createInit`。
## 后端设计
无源码改动（权限判定复用 `isCreator`/`getAuth` 既有实现）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与现有代码核对：当前 `handleDatasetTree` 已含 `isCreator` 拦截与"没有管理或编辑权限"提示，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：dataset/index.vue → CHG-FE-005。
## 测试与验收
- 在无权限文件夹内点"新建数据集/文件夹" → 弹出"没有管理或编辑权限"，不进入表单。
- 有权限目录正常新建。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`（`handleDatasetTree`）
