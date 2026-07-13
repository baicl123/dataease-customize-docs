---
需求编号: R25091705
任务名称: 修复数据源重命名弹窗出现“文件夹备注”
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/9/17 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-004
---
# R25091705 - 修复数据源重命名弹窗出现“文件夹备注”
## 任务描述
来自腾讯文档：点击数据源 → 重命名，弹窗出现“文件夹备注”。
> ⚠️ **数据质量待核实**：本需求 CSV 未登记 commit id，无法走 `git show` 核对真实改动。以下内容基于源码关键词检索 + `` 文件→CHG 匹配推断，需人工复核。
- 腾讯文档行：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
重命名弹窗为资源树通用对话框 `DeResourceGroupOpt.vue`（文件夹 / 数据集 / 仪表板 / 数据源共用）。当 `cmd === 'rename'` 时，弹窗会渲染“描述”输入区（`el-form-item`，约 386 行），其标签来自 `t('deDataset.description')`，中文为“描述”。
问题现象：对数据源（叶子节点）点击重命名时，描述区标签错误显示为“文件夹备注”（文件夹语义），而非数据源语义。修复方向是让重命名对话框的描述区标签按节点类型正确取值——数据源重命名展示通用“描述”语义，不再套用文件夹的“文件夹备注”文案。当前代码中该描述区标签已统一为 `t('deDataset.description')`（=“描述”），且 `optSource` 在 `data.leaf` 时取数据源标签（`sourceLabel`），故数据源重命名不再出现“文件夹备注”。
涉及模块：资源树通用重命名/新建对话框（前端）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/common/DeResourceGroupOpt.vue`（CHG-FE-004；重命名描述区 `el-form-item` 约 386 行、标签 `t('deDataset.description')`；`optSource` 在 `data.leaf`/`type==='leaf'` 时取 `sourceLabel.value` 约 147 行；`dialogTitle`/`resourceFormNameLabel` 组装约 156–157 行）
---
## 数据库设计
无数据库结构变更（待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `DeResourceGroupOpt.vue`：重命名（`cmd === 'rename'`）时描述区标签统一为 `t('deDataset.description')`（“描述”），按节点类型正确取值；数据源（叶子节点）重命名不再显示“文件夹备注”。
---
## 后端设计
无后端改动（待核实，纯前端对话框标签修复）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `DeResourceGroupOpt.vue`：重命名描述区标签修正为数据源语义（CHG-FE-004）。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充）
- UAT（L6）：（待补充）
---
## Review 记录
（待补充，本需求不单独生成 review.md）
---
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
