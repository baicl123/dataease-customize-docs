---
需求编号: R251126011
任务名称: 修复导出空数据集文件无法打开
任务状态: 已投产
系统: BI
功能模块:
  - 数据集
任务分类: bug
优先级: 5
登记人: 陈泽林
登记日期: 2025/11/26 15:00
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id:
  - 5a300c9d
投产日期: 2026年1月8日
updated: 2026-07-10
关联Change:
  - CHG-028
---
# R251126011 - 修复导出空数据集文件无法打开
## 任务描述
（分支类型：fix bug 修复）导出数据集为空时，文件无法打开。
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
导出 Excel 组装环节增加兜底：当数据集无数据行（`sheetCount == 0`）时，主动创建一个默认 Sheet 并写入表头，确保生成的 `.xlsx` 为合法、可打开的文件，避免 0 行导出生成损坏/打不开的文件。
涉及模块：
- 后端：导出中心 `ExportCenterManage`
涉及原版文件：`core/core-backend/src/main/java/io/dataease/exportCenter/manage/ExportCenterManage.java`
---
## 数据库设计
无数据库结构变更。
---
## API设计
导出接口（ExportCenterManage 导出逻辑）增强：空数据集导出兜底默认 Sheet。未新增路由。
详细接口见 [api.md](api.md)
---
## 前端设计
无前端变更。
---
## 后端设计
- `ExportCenterManage.java`：在导出 Excel 组装逻辑中，对 `sheetCount == 0`（数据集无数据行）的情况，创建默认 Sheet 并写入表头；涉及的两条导出路径（数据集导出及明细导出）均补充此兜底。
---
## 实现记录
commit `5a300c9d`（"修复导出数据集为空时文件无法打开"）：
- `core/core-backend/src/main/java/io/dataease/exportCenter/manage/ExportCenterManage.java`（CHG-028）：
  - 两处 `if (sheetCount == 0)` 分支：当数据集无数据行时创建默认 Sheet + 表头，保证导出 Excel 合法可打开。
源码核实：当前 `ExportCenterManage.java` 已包含 `sheetCount == 0` 的默认 Sheet 兜底逻辑。
---
## 测试与验收
- 单元测试：结果
- SIT（L2）：已完成（同步L2日期 20251204）
- UAT（L6）：结果
---
## Review 记录
（Agent 无法生成评审记录，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
