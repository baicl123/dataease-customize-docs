---
需求编号: R25091902
任务名称: 数据源、数据集、看板默认按名称排序
任务状态: 已投产
系统: BI
功能模块: DataEase
任务分类: 可用性优化
优先级: 5
登记人: 罗春
登记日期: 2025/9/19 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: []
投产日期: 2025/10/29
updated: 2026-07-13
关联Change: []
---
## 任务描述
数据源列表、数据集列表、看板（仪表板）列表默认按名称排序，提升查找与一致性体验。
## 背景
列表默认排序不一致或无序，用户查找资源困难，需统一按名称排序。
## 目标
数据源、数据集、看板三类资源列表默认按名称（升序）排序。
## 设计方案
在各资源树/列表查询处增加默认按名称排序（后端 order by 或前端排序），三类保持一致。
## 数据库设计
未识别结构变更（排序为查询层面）。
## API设计
数据质量待核实：未见新增接口证据，为查询排序参数调整，非独立端点。
## 前端设计
数据质量待核实：若前端持有列表，推测前端排序兜底按名称；或树组件 `sort` 配置按名称。
## 后端设计
- 源码线索（已核实）：`core/core-backend/src/main/java/io/dataease/commons/utils/CoreTreeUtils.java`、`CalciteProvider.java`、`dataset/manage/DatasetDataManage.java` 均涉及 `order by name`/名称排序相关逻辑。
- 推测在 `DatasourceServer`/`DatasetTreeServer`/`可视化资源服务` 的列表查询中默认 `ORDER BY name`（或展示名）升序；`CoreTreeUtils` 提供树节点按名称排序能力。
## 实现记录
- 无 commit id（CSV 未登记），依据 CSV 描述 + 源码线索（名称排序相关类）推断，标注「数据质量待核实」。
- 关联 Change（推断）：CHG-018（DatasetTreeServer 数据集树）/ CHG-020（CalciteProvider 数据源）/ 可视化资源服务。
## 测试与验收
- 数据源、数据集、看板列表默认按名称升序排列。
- 同名或其他字符集排序符合预期，三类一致。
## Review记录
## 参考资料
- 源码：`core/core-backend/src/main/java/io/dataease/commons/utils/CoreTreeUtils.java`、`dataset/manage/DatasetDataManage.java`、`datasource/provider/CalciteProvider.java`
