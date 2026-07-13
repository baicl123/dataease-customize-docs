# R25042901 API 设计

> 删除/保存数据源补充操作日志（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**未新增或变更**任何接口。仅通过 DataEase 的 `@Log` AOP 操作日志框架，为数据源“保存/删除”等关键操作补齐操作日志（并补充 `log.info/error` 分支日志）。

### 受影响链路（无接口变化）

- `DatasourceServer`（`@Log` 注解，CHG-021a~e）：
  - 保存数据源：`@Log(title="数据源", description="保存数据源", businessType=CREATE)` 约 504 行
  - 删除数据源：`@Log(..., description="删除数据源", businessType=DELETE)` 约 1028 行
  - 另有 更新(743)、移动(327)、重命名(424)、创建文件夹(447) 等操作日志
  - 关键分支 `log.info/error`：文件夹权限插入(495/498)、数据源权限插入(694/697)、Excel 文件删除(722/735/740)

### 关键文件

- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
