---
需求编号: R260317002
任务名称: 重命名数据集添加日志记录
任务状态: 已投产
系统: BI
功能模块:
  - 数据集
任务分类: 日志优化
优先级: 5
登记人: 董婉晴
登记日期: 2026/3/17 16:40
开发跟进人: 刘兴娟
测试跟进人: 董婉晴
commit-id:
  - 6dd27f12f
投产日期: 2026年4月9日
updated: 2026-07-10
关联Change:
  - CHG-018
---
# R260317002 - 重命名数据集添加日志记录
## 任务描述
数据集重命名操作没有产生操作日志，无法在审计日志中追溯「谁在何时重命名了哪个数据集」。需求：为重命名数据集补充操作日志记录。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
在 `DatasetTreeServer.rename` 方法上新增 `@Log` 注解（与既有 `@DeLog` 并列），将「重命名数据集」纳入操作日志。`@Log` 采用 `businessType = BusinessType.UPDATE`，标题「数据集」、描述「重命名数据集」，并配置响应数据回写（`isSaveResponseData=true`）与仅回写 `id` 字段（`responseIncludeParamNames={"id"}`），不保存请求体（`isSaveRequestData=false`）。
涉及原版文件：
- `core/core-backend/src/main/java/io/dataease/dataset/server/DatasetTreeServer.java`
---
## 数据库设计
无数据库表结构变更（复用既有操作日志表，仅新增一条日志写入）。
---
## API设计
无新增接口；既有「重命名数据集」接口（`POST /datasetTree/rename`）在成功后写入操作日志。详见 [api.md](api.md)。
---
## 前端设计
无前端代码变更。
---
## 后端设计
- `DatasetTreeServer.rename(DatasetGroupInfoDTO dto)`：方法上新增 `@Log(title = "数据集", description = "重命名数据集", businessType = BusinessType.UPDATE, isSaveRequestData = false, isSaveResponseData = true, responseIncludeParamNames = {"id"})`，与原有 `@DeLog(id = "#p0.id", ot = LogOT.MODIFY, st = LogST.DATASET)` 共同生效。
---
## 实现记录
commit `6dd27f12f`（主题：重命名数据集添加日志记录，作者 lxj，2026-03-19）：
- `DatasetTreeServer.java`：`rename` 方法新增 `@Log` 注解。
关键代码：
```java
@Log(title = "数据集", description = "重命名数据集", businessType = BusinessType.UPDATE,
     isSaveRequestData = false, isSaveResponseData = true, responseIncludeParamNames ={"id"})
@DeLog(id = "#p0.id", ot = LogOT.MODIFY, st = LogST.DATASET)
@Override
public DatasetNodeDTO rename(DatasetGroupInfoDTO dto) throws Exception {
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 董婉晴，测试状态 已完成，测试完成日期 2026/3/25 14:55。
- UAT（L6）：测试状态 已完成。
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-018
---
