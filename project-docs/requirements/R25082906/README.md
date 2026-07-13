---
需求编号: R25082906
任务名称: 创建数据源防止保存按钮重复点击
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 可用性优化
优先级: 5
登记人: 白春礼
登记日期: 2025/8/29 0:00
开发跟进人: 陈泽林
测试跟进人: ""
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-006
---
# R25082906 - 创建数据源防止保存按钮重复点击
## 任务描述
来自腾讯文档：创建数据源时，保存按钮可以点多次（需防止重复提交）。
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
在创建/保存数据源时，用加载态 `dsLoading` 拦截保存按钮的重复点击，避免双提交：进入 `saveDS` 时置 `dsLoading=true`，无论成功/失败在 finally 中置 `false`；保存按钮的点击处理在 `dsLoading===true` 时不再重复触发保存。
涉及模块：数据源前端表单（`datasource/form/index.vue`）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/visualized/data/datasource/form/index.vue`（CHG-FE-006；`dsLoading` 状态约 65 行声明，`saveDS` 内 453 行置 `true`、462/472/476/504 行置 `false`；保存按钮点击处理 639/656 行 `if (dsLoading.value === true)` 守卫）
---
## 数据库设计
无数据库结构变更（待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `form/index.vue`：`dsLoading` 守卫保存按钮——保存中禁用重复提交；`saveDS` 起始置 `true`、结束（含异常）置 `false`。
---
## 后端设计
无后端改动（待核实，纯前端交互防护）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `form/index.vue`：`dsLoading` 重复点击守卫（CHG-FE-006）。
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
