---
需求编号: R25101507
任务名称: 新建仪表板保存时被识别为文件夹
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
  - CHG-FE-009
  - CHG-SHARE-PANEL
---
# 新建仪表板保存时被识别为文件夹
## 任务描述
新建仪表板并保存时，系统将仪表板错误识别为文件夹。
## 背景
仪表板/数据大屏资源在创建时由前端携带的 `nodeType`（`leaf`/`folder`）与后端落库类型（`dashboard`/`dataV` 或 `folder`）共同决定。若前端创建流程未正确传递"叶子/面板"类型，或后端按父节点类型误判，新建的仪表板会被存成文件夹节点，导致树形展示与权限异常。
## 目标
新建仪表板保存后正确识别为仪表板（叶子/面板）资源，而非文件夹。
## 设计方案
统一创建入口对资源类型的判定与传递：前端 `createNewObject` 明确以 `leaf` 创建仪表板；`share()` 等场景以 `data.leaf` 判断 `resourceNodeType`（`data.leaf ? 'dataV' : 'folder'`，约 779 行），后端据传入类型落库为面板资源而非文件夹。
## 数据库设计
无（仅资源类型字段语义修正）。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue`：
  - `createNewObject()`（约 765–767 行）以 `addOperation('newLeaf', null, 'leaf', true)` 创建仪表板，确保 `nodeType='leaf'`。
  - `share()`（约 773–797 行）以 `data.leaf` 判定节点类型，避免将叶子误当文件夹。
- 仪表板编辑器入口 `views/dashboard/index.vue` 与 `pages/panel/main.ts`（CHG-FE-009）的创建流程保证 `createType`/`opt` 正确。
## 后端设计
- `DataVisualizationServer` / 资源创建服务据前端传入类型正确落库为 `dashboard`/`dataV` 面板资源（非 `folder`）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与 `DeResourceTree.createNewObject` / `share()` 的 `nodeType`/`leaf` 判定核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：面板主入口 → CHG-FE-009；仪表板树 → CHG-SHARE-PANEL。
## 测试与验收
- 新建仪表板并保存，确认树中显示为仪表板（叶子）而非文件夹；可正常编辑/预览。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（createNewObject / share）
- 源码：`core/core-frontend/src/pages/panel/main.ts`（CHG-FE-009）
