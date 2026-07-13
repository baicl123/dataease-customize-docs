---
需求编号: R260104002
任务名称: 迁移数据集时，默认数据集没有父级
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: 功能拓展与增强
优先级: 5
登记人: 罗春
登记日期: 2026/1/4 17:26
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: [60d3b60f]
投产日期: 2026/1/22
updated: 2026-07-13
关联Change: []
---
## 任务描述
数据集迁移（通过授权/分享迁移机制，将数据集复制到目标环境或目标分组）时，若被迁移的数据集分组（`core_dataset_group`）原本带有父级 `pid`，迁移后未重置父级，导致目标侧出现「默认数据集没有父级」的归属异常，数据集树结构错乱。
## 背景
数据集迁移机制在 `SysAuthShareService.selectDataset` 中按表生成 INSERT 语句，原样复制所有列值（含 `pid`）。当源数据集分组有父级时，`pid` 被一并复制，但目标环境中该父级可能不存在，造成孤儿节点/父级缺失。
## 目标
迁移数据集分组（`core_dataset_group`）时，强制将 `pid` 置为 `0`（根级），保证迁移后在目标环境中归属正确。
## 设计方案
在 `selectDataset` 生成 INSERT 值部分时，识别当前表是否为 `core_dataset_group`；若是且当前列为 `pid`，则写入 `0` 而非源值。
## 数据库设计
无数据库结构变更（仅迁移时字段值改写）。
## API设计
无新增或变更接口。
## 前端设计
无前端改动（迁移入口不变，仅后端迁移 SQL 生成逻辑变化）。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthShareService.java`
方法 `selectDataset(Connection connection, String table, String idColumn, long id)` 改造：
```java
boolean isCoreDatasetGroup = "core_dataset_group".equalsIgnoreCase(table);
// ... 遍历列构造值 ...
String currentColumnName = metaData.getColumnName(i);
Object value = rs.getObject(i);
if (isCoreDatasetGroup && "pid".equalsIgnoreCase(currentColumnName)) {
    insertSql.append(0); // 强制设置 pid 为 0（根级）
} else {
    // 常规值格式化（字符串转义、Timestamp/Date 格式化、NULL 处理等）
}
```
同时对方法增加注释说明该特殊处理。
## 实现记录
- 关联 commit：`60d3b60f`（已 `git show` 验证完整 diff）。
- 关联 Change（源码核实推断）：CHG-009（SysAuthShareService 数据集迁移逻辑）。
## 测试与验收
- 将带父级分组的数据集迁移到目标环境后，目标侧数据集分组 `pid=0`，正常挂在根级。
- 非分组表（如 `core_dataset`）迁移不受影响，原有字段值保持。
## Review记录
## 参考资料
- 源码：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthShareService.java`
