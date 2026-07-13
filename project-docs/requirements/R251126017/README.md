---
需求编号: R251126017
任务名称: 修复仪表板查看权限下查询组件下拉无数据
任务状态: 已投产
系统: BI
功能模块:
  - 仪表板
任务分类: bug
优先级: 5
登记人: 白春礼
登记日期: 2025/12/4 14:36
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id:
  - b5038729
投产日期: 2026年1月8日
updated: 2026-07-10
关联Change:
  - CHG-017
---
# R251126017 - 修复仪表板查看权限下查询组件下拉无数据
## 任务描述
（分支类型：fix bug 修复）仪表板授权给业务【查看】后，可以看到图表中的数据，但是查询组件中的下拉选择没有数据。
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
获取字段枚举（FieldEnum，用于查询组件下拉等）时放开权限校验：将原带权限校验的 SQL 构建替换为不带权限校验的版本，使仅拥有"查看"权限的业务用户也能正常加载查询组件下拉选项；图表数据本身仍受查看权限约束。
涉及模块：
- 后端：数据集管理 `DatasetDataManage`、SQL 构建 `DatasetSQLManage`
涉及原版文件：`core/core-backend/src/main/java/io/dataease/dataset/manage/DatasetDataManage.java`、`core/core-backend/src/main/java/io/dataease/dataset/manage/DatasetSQLManage.java`
---
## 数据库设计
无数据库结构变更。
---
## API设计
字段枚举获取接口（DatasetDataManage 内部字段枚举逻辑）放开权限校验，未新增路由。
详细接口见 [api.md](api.md)
---
## 前端设计
无前端变更（修复的是后端枚举获取权限问题，前端查询组件下拉即可正常加载）。
---
## 后端设计
- `DatasetDataManage.java`：获取字段枚举时，由 `datasetSQLManage.getUnionSQLForEdit(...)`（带权限校验）改为 `getUnionSQLForEditNoPermission(...)`（跳过权限校验）。
- `DatasetSQLManage.java`：新增 `getUnionSQLForEditNoPermission(...)` 方法（第 385 行），其内部权限校验段被注释/置空（`// 校验权限`），仅用于字段枚举等只读场景。
---
## 实现记录
commit `b5038729`（"修改获取FieldEnum不需要校验权限"）：
- `core/core-backend/src/main/java/io/dataease/dataset/manage/DatasetDataManage.java`（CHG-017）：
  - 第 1292 行附近：`sqlMap = datasetSQLManage.getUnionSQLForEdit(datasetGroupInfoDTO, new ChartExtRequest());` 改为 `getUnionSQLForEditNoPermission(...)`。
源码核实：`DatasetSQLManage.getUnionSQLForEditNoPermission` 存在于第 385 行，方法体内权限校验段被置空（`// 校验权限`），确认该路径跳过权限。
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
