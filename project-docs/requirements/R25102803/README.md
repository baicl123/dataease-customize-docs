---
需求编号: R25102803
任务名称: 批量设置根目录权限取消行列权限选项
任务状态: 已投产
系统: BI
功能模块:
  - 数据集
任务分类: 可用性优化
优先级: 3
登记人: 罗春
登记日期: 2025-10-28
开发跟进人: 刘兴娟
测试跟进人: 罗春
commit-id:
  - a32ba286
投产日期: 2026-01-08
updated: 2026-07-10
关联Change:
  - CHG-FE-001
---
# R25102803 - 批量设置根目录权限取消行列权限选项
## 任务描述
批量设置根目录权限时，只可能是批量更改基础权限，所以不需要有保留原有基础权限的选项，可参考数据源。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25102803；登记人 罗春，登记日期 2025-10-28，投产日期 2026-01-08。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 5 星（CSV 原始为 ☆☆☆☆☆，按模板归一为 3）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：批量设置数据集根目录权限的弹窗中，行/列权限配置区此前用 `props.resourceType === 'dataset'` 判断显示，但批量场景应参考数据源只在 `nodeType === 'dataset'` 时显示，避免在非预期场景误显行列权限选项。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：批量权限弹窗的行/列权限配置仅当 `nodeType === 'dataset'` 时展示。）
---
## 设计方案
总体设计：在权限分享弹窗 `shareComponent.vue` 的批量设置表单中，将行权限配置与列权限配置的 `v-if` 条件由 `props.resourceType === 'dataset'` 改为 `nodeType === 'dataset'`，使批量设置根目录权限时仅当节点类型为数据集才显示行列权限配置（与数据源参考行为一致）。
涉及模块：权限分享弹窗（`shareComponent.vue`）。
为什么这样设计：批量根目录权限场景只更改基础权限，行列权限应仅在数据集节点类型下展示。
- 接口设计：无新增或变更接口。
- 涉及原版文件：`shareComponent.vue`（前端公共权限组件）
---
## 数据库设计
无数据库变更。
---
## API设计
无新增接口；仅前端 `v-if` 条件调整。。
---
## 前端设计
页面变化：批量设置权限弹窗中，行权限配置 / 列权限配置区显示条件 `props.resourceType === 'dataset'` → `nodeType === 'dataset'`。
权限控制：无新增。
---
## 后端设计
无后端代码改动。
---
## 实现记录
commit `a32ba286`（Author: lxj(liuxingjuan)，2025-11-25，说明「批量设置数据集根目录权限取消行列权限设置」）**已验证存在于代码仓**。
改动文件（1 个，+2/-2）：
- `core/core-frontend/src/components/modify/shareComponent.vue`：
  - 行权限配置 `<el-form-item v-if="props.resourceType === 'dataset'">` → `v-if="nodeType === 'dataset'"`。
  - 列权限配置 `<el-form-item v-if="props.resourceType === 'dataset'">` → `v-if="nodeType === 'dataset'"`。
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
