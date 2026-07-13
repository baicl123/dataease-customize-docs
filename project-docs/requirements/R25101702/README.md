---
需求编号: R25101702
任务名称: 文件夹描述在右侧与重命名时应正确显示
任务状态: 已投产
系统: BI
功能模块: 仪表板
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/17 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-SHARE-PANEL
  - CHG-FE-004
---
# 文件夹描述在右侧与重命名时应正确显示
## 任务描述
新建文件夹时填写了文件夹描述，但右侧信息没有显示；且重命名文件夹时，描述填写框也没有显示新建时填写的文件夹描述。
## 背景
文件夹描述（`description`）在"新建"与"信息展示/重命名"两侧未打通：右侧信息面板未回填 `findById` 返回的 `description`；`DeResourceGroupOpt` 重命名/编辑弹窗也未预填已存描述，导致用户看不到、也改不到原描述。
## 目标
新建填写的文件夹描述，在右侧信息面板正确展示；重命名/编辑时描述框预填原描述，可继续编辑。
## 设计方案
- 右侧信息：文件夹点击 `findById` 后取 `res.data?.description` 回填到 `nodeInfo.description`（约 363 行，已存在回填逻辑，需确保仪表板场景正确生效）。
- 重命名/编辑弹窗：在 `DeResourceGroupOpt.vue` 的 `optInit` 中接收并预填 `description` 字段（与数据集 `DeResourceGroupOpt` 同构，CHG-FE-004）。
## 数据库设计
无（依赖文件夹 `description` 字段持久化）。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue`（约 350–383 行）：`findById(curCanvasType, id)` 后 `description: res.data?.description || '暂无描述'` 回填到信息面板。
- `core/core-frontend/src/views/common/DeResourceGroupOpt.vue`（CHG-FE-004）：`optInit` 预填 `description`，重命名/编辑时展示并可修改。
## 后端设计
- 文件夹信息/更新接口（`findById` / 更新）正确读写 `description`。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与 `DeResourceTree` 文件夹信息回填（约 363 行）及 `DeResourceGroupOpt` 描述字段核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：仪表板树 → CHG-SHARE-PANEL；文件夹操作弹窗 → CHG-FE-004。
## 测试与验收
- 新建文件夹填写描述；右侧信息面板显示该描述。
- 对该文件夹重命名，弹窗描述框预填原描述，修改后保存生效。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（folderClick / nodeInfo）
- 源码：`core/core-frontend/src/views/common/DeResourceGroupOpt.vue`（CHG-FE-004）
