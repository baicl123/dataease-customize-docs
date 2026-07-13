---
需求编号: R25110403
任务名称: 图表编辑器数据集创建权限校验（安全修复）
任务状态: 已投产
系统: BI
功能模块:
  - 仪表板
任务分类: bug
优先级: 3
登记人: 董婉晴
登记日期: 2025-11-04
开发跟进人: 刘兴娟
测试跟进人: 罗春
commit-id:
  - beecfc8
投产日期: 2026-01-08
updated: 2026-07-10
关联Change:
  - CHG-FE-012
---
# R25110403 - 图表编辑器数据集创建权限校验（安全修复）
## 任务描述
所有的授权按钮：当鼠标经过时在上方弹出提示信息"授权管理"。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25110403；登记人 董婉晴，登记日期 2025-11-04，投产日期 2026-01-08。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 5 星（CSV 原始为 ☆☆☆☆☆，按模板归一为 3）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：需求登记描述为"授权按钮 hover 提示授权管理"，但 commit 实际修复的是一处安全漏洞——见下方实现记录，二者存在偏差，需核实。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
总体设计（基于 commit 实证）：在图表编辑器组件 `chart/components/editor/index.vue` 的 `addDsWindow`（点击新建数据集）中新增 `vertifyAuth('datasetCreate')` 权限校验，无权限时提示并阻止打开数据集创建页，修复可绕过菜单权限创建数据集的安全漏洞。
涉及模块：图表编辑器（`chart/components/editor/index.vue`）。
为什么这样设计：与数据集管理页既有 `vertifyAuth('datasetCreate')` + `v-hasPerm` 校验保持一致，堵住编辑器侧的越权入口。
- 接口设计：无新增或变更接口。
- 涉及原版文件：`chart/components/editor/index.vue`（前端图表编辑器）
---
## 数据库设计
无数据库变更。
---
## API设计
无新增接口；复用前端权限指令 `vertifyAuth`。。
---
## 前端设计
页面变化：`addDsWindow` 函数入口新增权限校验，无 `datasetCreate` 权限时 `ElMessage.warning('没有数据集创建权限')` 并 return。
权限控制：新增 `vertifyAuth('datasetCreate')` 校验（与数据集管理页一致）。
---
## 后端设计
无后端代码改动（前端权限指令校验）。
---
## 实现记录
commit `beecfc8`（Author: lxj(刘兴娟)，2025-11-12，说明「修复仪表板编辑器中可以绕过菜单权限限制创建数据集的安全漏洞」）**已验证存在于代码仓**。
改动文件（2 个，含说明文档）：
- `core/core-frontend/src/views/chart/components/editor/index.vue`（+7）：
  - 导入 `vertifyAuth`：`import { vertifyAuth } from '@/modify/directive/Permission/index'`。
  - `addDsWindow` 函数首部新增：
    ```ts
    if (!vertifyAuth('datasetCreate')) {
      ElMessage.warning('没有数据集创建权限')
      return
    }
    ```
- `docs/lxj.md`：提交说明文档（非运行代码），记录漏洞根因与修复步骤。
> ⚠️ **需求描述与 commit 偏差（源码即真理）**：CSV 需求描述为"授权按钮 hover 提示'授权管理'"，但本 commit 实际内容为"新增数据集创建权限校验（安全修复）"，二者不一致。真实改动以 commit 为准；hover 提示"授权管理"的部分可能由其他 commit 实现或未落地，待核实。
关联变更（已投产）：
- `chart/components/editor/index.vue` → **CHG-FE-012**（`frontend-chart` · 图表编辑器）→ **硬匹配（commit 实证）**。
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
