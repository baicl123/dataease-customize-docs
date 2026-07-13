---
需求编号: R25101601
任务名称: 仪表板文件夹信息不应显示为数据大屏
任务状态: 已投产
系统: BI
功能模块: 仪表板
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/16 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-SHARE-PANEL
  - CHG-FE-009
---
# 仪表板文件夹信息不应显示为数据大屏
## 任务描述
仪表板文件夹处显示的信息是"数据大屏"（类型标识/文案错误），应显示为仪表板相关。
## 背景
仪表板（`dashboard`）与数据大屏（`dataV`）共用 `DeResourceTree.vue` 与文件夹信息面板。文件夹信息展示时依据 `curCanvasType`/资源类型选择文案与图标；若仪表板场景下误用了 `dataV` 文案（"数据大屏"），会造成误导。
## 目标
仪表板模块的文件夹信息正确显示为仪表板相关文案/图标，而非"数据大屏"。
## 设计方案
在 `DeResourceTree.vue` 文件夹信息构建（`findById` 后的 `nodeInfo`，约 357–380 行）与信息面板渲染中，依据 `curCanvasType==='dashboard'` 选择"仪表板"文案；修复误用 `dataV` 分支导致的"数据大屏"显示。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue`：文件夹信息对象 `type:'folder'` 与展示文案按 `curCanvasType` 区分；`resourceLabel`/`folderClick` 面板以"仪表板文件夹"呈现。
- 面板主入口 `pages/panel/main.ts`（CHG-FE-009）确保 `curCanvasType` 正确初始化为 `dashboard`。
## 后端设计
- 文件夹信息接口 `findById(curCanvasType, id)` 返回 `description`/元信息，前端据类型展示。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与 `DeResourceTree` 文件夹信息（`nodeInfo`，约 357–380 行）的 `curCanvasType` 文案区分核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：仪表板树信息 → CHG-SHARE-PANEL；面板主入口 → CHG-FE-009。
## 测试与验收
- 在仪表板模块点击一个文件夹，右侧信息面板显示"仪表板文件夹"相关文案/图标，而非"数据大屏"。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（folderClick / nodeInfo）
- 源码：`core/core-frontend/src/pages/panel/main.ts`（CHG-FE-009）
