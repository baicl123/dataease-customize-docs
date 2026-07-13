---
需求编号: R25102801
任务名称: 权限分享弹窗国际化补充完善
任务状态: 已投产
系统: BI
功能模块:
  - 数据大屏
  - 数据集
  - 数据源
  - 仪表板
任务分类: 页面优化
优先级: 3
登记人: 陈泽林
登记日期: 2025-10-28
开发跟进人: 刘兴娟
测试跟进人: 罗春
commit-id:
  - 522ed294
投产日期: 2025-10-29
updated: 2026-07-10
关联Change:
  - CHG-FE-001
---
# R25102801 - 权限分享弹窗国际化补充完善
## 任务描述
国际化部分补充完整。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25102801；登记人 陈泽林，登记日期 2025-10-28，投产日期 2025-10-29。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 5 星（CSV 原始为 ☆☆☆☆☆，按模板归一为 3）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：权限分享弹窗中存在未国际化的中文硬编码文案，需补充英文/繁体映射。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：补全权限分享弹窗相关文案的 i18n 映射，使中/英/繁体一致。）
---
## 设计方案
总体设计：在权限分享弹窗 `shareComponent.vue`（474 行改动，主要为 i18n key 迁移/补全）与三份语言包 `locales/{en,tw,zh-CN}.ts` 中补齐国际化文案。涉及四种资源类型（数据大屏/数据集/数据源/仪表板）的权限分享界面。
涉及模块：权限分享弹窗（`shareComponent.vue`）、国际化语言包。
为什么这样设计：集中补齐 i18n，复用既有翻译 key 体系。
- 接口设计：无新增或变更接口。
- 涉及原版文件：`shareComponent.vue`（前端公共权限组件）、`locales/*.ts`
---
## 数据库设计
无数据库变更。
---
## API设计
无新增接口；仅前端文案 i18n 调整。。
---
## 前端设计
页面变化：权限分享弹窗内此前硬编码/缺失翻译的文案改为 i18n key，新增 `column_permissions`/`row_permissions` 等 key 的语言包映射。
权限控制：无新增。
---
## 后端设计
无后端代码改动（纯前端 i18n）。
---
## 实现记录
commit `522ed294`（Author: liuxingjuan，2025-10-28，说明「修复国际化问题」）**已验证存在于代码仓**。
改动文件（4 个，+239/-240，绝大多数为 i18n 迁移整理）：
- `core/core-frontend/src/components/modify/shareComponent.vue`（+474 行级改动，主要为 `t('...')` key 迁移与补全）。
- `core/core-frontend/src/locales/en.ts`：新增 `column_permissions:'Column permissions'`、`row_permissions:'Row permissions'` 等。
- `core/core-frontend/src/locales/tw.ts`：新增 `row_permissions:'行權限'` 等。
- `core/core-frontend/src/locales/zh-CN.ts`：新增 `row_permissions:'行权限'` 等。
> 注：该 commit 以 shareComponent.vue 的 i18n 整理为主（474 行），功能行为不变，属国际化一致性修复。
关联变更（已投产）：
- `shareComponent.vue` → **CHG-FE-001**（`frontend-components` · 权限分享弹窗）→ **硬匹配（commit 实证）**。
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
