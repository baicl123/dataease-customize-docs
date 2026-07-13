---
需求编号: R251226003
任务名称: 授权提示文案改为"表列授权"/"行列授权"
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
  - 数据集
任务分类: 页面优化
优先级: 5
登记人: 罗春
登记日期: 2025/12/26 18:03
开发跟进人: 刘兴娟
测试跟进人: 罗春
commit-id:
  - 57e5648e7
投产日期: 2026年1月22日
updated: 2026-07-10
关联Change:
  - CHG-FE-005
  - CHG-FE-006
---
# R251226003 - 授权提示文案改为"表列授权"/"行列授权"
## 任务描述
（分支类型：style 代码格式调整）数据源（不是文件夹）的授权提示改为"表列授权"，数据集的授权按钮提示改为"行列授权"。
补充（CSV 备注）：没有文件夹的数据集和数据源依旧显示为"授权管理"。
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
调整数据源/数据集列表的授权按钮 tooltip 文案：叶子节点（实际数据源/数据集）显示更精确的权限类型提示，文件夹与无明确类型时仍显示"授权管理"。属前端文案/交互优化。
涉及模块：
- 前端：`dataset/index.vue`、`datasource/index.vue` 授权按钮 tooltip。
涉及原版文件：`core/core-frontend/src/views/visualized/data/dataset/index.vue`、`core/core-frontend/src/views/visualized/data/datasource/index.vue`
---
## 数据库设计
无数据库结构变更。
---
## API设计
无新增/修改后端 API。
。
---
## 前端设计
- `dataset/index.vue`：授权按钮 `el-tooltip :content` 由 `'授权管理'` 改为 `data.leaf ? '行列权限' : '授权管理'`。
- `datasource/index.vue`：授权按钮 `el-tooltip :content` 由 `'授权管理'` 改为 `data.leaf ? '表列授权' : '授权管理'`。
---
## 后端设计
无后端逻辑变更。
---
## 实现记录
commit `57e5648e7`（"数据源数据集的授权提示改为表列授权"）：
- `core/core-frontend/src/views/visualized/data/dataset/index.vue`（CHG-FE-005）：授权 tooltip 内容改为 `data.leaf ? '行列权限' : '授权管理'`。
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006）：授权 tooltip 内容改为 `data.leaf ? '表列授权' : '授权管理'`。
源码核实：当前两文件授权按钮 tooltip 已按 leaf 区分文案；非叶子（文件夹）仍显示"授权管理"，与 CSV 备注一致。
---
## 测试与验收
- 单元测试：结果
- SIT（L2）：已完成（同步L2日期 20260112）
- UAT（L6）：已完成（2026/1/6 10:01）
---
## Review 记录
（Agent 无法生成评审记录，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
