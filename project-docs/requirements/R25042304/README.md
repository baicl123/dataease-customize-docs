---
需求编号: R25042304
任务名称: 导入本地数据源上传失败补充操作日志
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 日志优化
优先级: 5
登记人: 陈泽林
登记日期: 2025/4/23 0:00
开发跟进人: 陈泽林
测试跟进人: ""
投产日期: ""
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-024
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
  - CHG-FE-007
---
# R25042304 - 导入本地数据源上传失败补充操作日志
## 任务描述
来自腾讯文档：导入本地数据源时，上传文件失败，操作日志中无上传失败操作记录，需增加。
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
在“导入本地数据源/上传文件”链路的失败分支补充操作日志，使上传失败可被审计与排障。
涉及模块：上传服务（`ChunkUploadServer`）、数据源后端（`DatasourceServer`）、Excel 前端（`ExcelDetail.vue`）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-backend/src/main/java/io/dataease/datasource/server/ChunkUploadServer.java`（CHG-024，上传失败路径）
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e）
- `core/core-frontend/src/views/visualized/data/datasource/form/ExcelDetail.vue`（CHG-FE-007，上传交互）
---
## 数据库设计
无数据库结构变更（待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `ExcelDetail.vue`：上传失败时在交互层与日志侧给出反馈。
---
## 后端设计
- `ChunkUploadServer` / `DatasourceServer`：上传/导入失败分支补充 `log.error` 操作日志。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `ChunkUploadServer.java`：上传失败日志（CHG-024）。
- `DatasourceServer.java`：导入链路日志（CHG-021a~e）。
- `ExcelDetail.vue`：上传交互（CHG-FE-007）。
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
