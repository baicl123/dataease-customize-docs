---
需求编号: R25102704
任务名称: 文件夹信息样式优化与数据集文件夹信息显示
任务状态: 已投产
系统: BI
功能模块:
  - 仪表板
  - 数据大屏
  - 数据集
任务分类: 页面优化
优先级: 3
登记人: 罗春
登记日期: 2025-10-27
开发跟进人: 董婉晴
测试跟进人: 罗春
commit-id:
  - 14411b6d
  - 4d50ea08
投产日期: 2025-10-29
updated: 2026-07-10
关联Change:
  - CHG-FE-011
  - CHG-FE-005
---
# R25102704 - 文件夹信息样式优化与数据集文件夹信息显示
## 任务描述
仪表板、数据大屏、数据集的文件夹信息样式参考数据源的文件夹样式进行修改。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25102704；登记人 罗春，登记日期 2025-10-27，投产日期 2025-10-29。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 5 星（CSV 原始为 ☆☆☆☆☆，按模板归一为 3）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：仪表板/数据大屏/数据集的文件夹信息区样式与数据源不一致，且数据集文件夹信息此前未正确展示。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：统一文件夹信息区样式，并补全数据集文件夹信息的 i18n 与展示逻辑。）
---
## 设计方案
总体设计：分两个 commit 完成。
1. `14411b6d`（文件夹样式优化）：在仪表板/数据大屏预览页将 `folder-info-container` 外层 div 注释掉（隐藏冗余容器）并补充灰底背景；在数据集视图把表格信息区用 `v-if="!nodeInfo.isFolder"` 控制、并把文件夹信息区从 `template` 改为 `div` 包裹，统一与数据源样式对齐。
2. `4d50ea08`（数据集文件描述显示）：为数据集文件夹信息补充 i18n 文案（folder_info/folder_name 等），并将 `barInfoApi` 解构改为带 `= null` 默认值 + 去掉 `.catch` 错误处理。
涉及模块：仪表板预览（DashboardPreviewShow.vue）、数据大屏预览（PreviewShow.vue）、数据集视图（dataset/index.vue）、国际化（locales）。
为什么这样设计：仅做样式与展示对齐，复用既有文件夹信息组件 BaseInfoContent。
- 接口设计：无新增或变更接口。
- 涉及原版文件：`DashboardPreviewShow.vue`、`PreviewShow.vue`、`dataset/index.vue`（前端视图）
---
## 数据库设计
无数据库变更。
---
## API设计
无新增接口；`barInfoApi(id)` 仍由既有接口提供文件夹信息，仅前端解构方式调整。。
---
## 前端设计
页面变化：
- 仪表板/数据大屏预览页：隐藏 `folder-info-container` 容器，预览区补充灰底 `background-color: rgba(245,246,247,1)`。
- 数据集视图：表格信息区仅对非文件夹节点显示（`v-if="!nodeInfo.isFolder"`）；文件夹信息区重构为 `div` 包裹并与数据源样式对齐。
- 国际化：新增数据集文件夹信息相关 i18n key（见 API 设计）。
权限控制：无新增。
---
## 后端设计
无后端代码改动（纯前端样式/展示 + i18n）。
---
## 实现记录
commit `14411b6d`（Author: 董婉晴，2025-10-28，说明「文件夹样式优化」）**已验证存在**：
- `DashboardPreviewShow.vue` / `PreviewShow.vue`：注释 `folder-info-container` 外层 div；预览区加灰底背景。
- `dataset/index.vue`：`dataset-table-info` 加 `v-if="!nodeInfo.isFolder"`；文件夹信息 `template` → `div`。
commit `4d50ea08`（Author: 董婉晴，2025-10-15，说明「数据集文件描述显示」）**已验证存在**：
- `locales/{en,tw,zh-CN}.ts`：新增 `folder_info/folder_name/folder_type/child_folders_count/datasets_count/folder` 等 i18n key。
- `dataset/index.vue`：`barInfoApi` 解构字段加 `= null` 默认值，移除 `.catch` 错误提示。
关联变更（已投产）：
- `DashboardPreviewShow.vue` → **CHG-FE-011** → **硬匹配（commit 实证）**。
- `PreviewShow.vue` → **CHG-FE-011** → **硬匹配（commit 实证）**。
- `dataset/index.vue` → **CHG-FE-005** → **硬匹配（commit 实证）**。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充；测试跟进人 罗春）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
