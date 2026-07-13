---
需求编号: R25102804
任务名称: 模板导入有问题
任务状态: 已投产
系统: BI
功能模块: 数据大屏,仪表板
任务分类: bug
优先级: 5
登记人: 陈泽林
登记日期: 2025/10/28 19:21
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-FE-009
  - CHG-SHARE-PANEL
---
# 模板导入有问题
## 任务描述
仪表板/数据大屏从模板导入时存在问题（导入异常或导入后资源不正确）。
## 背景
"使用模板新建"（界面 `newFromTemplate` → `resourceCreateOpt.optInit({templateType:'PANEL'/'SCREEN'})`）在导入模板资源时存在缺陷：可能模板解析、资源归属（pid/顶层）、或权限初始化不正确，导致导入失败或导入后的仪表板/大屏异常。
## 目标
模板导入仪表板/数据大屏流程正常，导入后资源正确归属并可正常使用。
## 设计方案
核对模板导入链路：模板数据写入（`wsCache.set('de-template-data')` → 编辑器 `createType='template'`）、资源创建（`DataVisualizationServer` 模板落库）、顶层 pid 与权限初始化。修复导入时的解析/归属/权限问题。
## 数据库设计
无（资源归属字段修正）。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `resourceCreateFinish`（约 827–855 行）与 `addOperation('newFromTemplate')`（约 753–759 行）：模板类型 `PANEL`/`SCREEN` 正确传递，`templateCreatePid` 正确设置（CHG-SHARE-PANEL）。
- 面板主入口 `pages/panel/main.ts`（CHG-FE-009）模板创建流程。
## 后端设计
- 模板导入服务（`DataVisualizationServer`）正确落库并初始化顶层/权限（CHG-009）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与模板导入链路（`resourceCreateFinish`/`newFromTemplate`/面板主入口）核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：面板主入口 → CHG-FE-009；前端树/模板 → CHG-SHARE-PANEL。
## 测试与验收
- 用模板新建仪表板/数据大屏，导入成功且资源正确显示在目标目录，可正常编辑/预览。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（resourceCreateFinish / newFromTemplate）
- 源码：`core/core-frontend/src/pages/panel/main.ts`（CHG-FE-009）
