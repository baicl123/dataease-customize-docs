# R25101520 - API 明细

> 本需求为纯后端 `@Log` 注解修正，**接口本身未新增/变更**，仅修正操作日志落库的 title/description 取值。

## 受影响接口（日志标题修正）

### POST DatasourceApi.createFolder（数据源创建文件夹）
- 实现：`DatasourceServer.createFolder`
- 修正：新增 `@Log(title="数据源", description="创建文件夹", businessType=INSERT)`，操作日志标题记为「数据源 / 创建文件夹」。

### POST DataVisualizationApi.updateBase（仪表板/大屏 重命名）
- 实现：`DataVisualizationServer.updateBase(DataVisualizationBaseRequest)`
- 修正：新增 `@Log(title="#request.type", description="重命名仪表板(数据大屏)", businessType=UPDATE)`，`#request.type` 取实际资源类型。

### POST DataVisualizationApi.move（仪表板/大屏 移动）
- 实现：`DataVisualizationServer.move(DataVisualizationBaseRequest)`
- 修正：新增 `@Log(title="#request.type", description="移动仪表板(数据大屏)", businessType=UPDATE)`。

> 注：`DataVisualizationApi` 接口定义于 `io.dataease.visualization.api`，具体 `@PostMapping` 路径见接口源码。本需求未改动路径与签名。
