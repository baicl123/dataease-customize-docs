# R25110305 API 设计

本需求为后端逻辑删除能力，涉及数据集/数据源/可视化三类资源。

## 新增/变更接口
| 接口 | 说明 |
| --- | --- |
| `POST deleteLogic/{id}`（DatasetTreeServer） | 数据集逻辑删除端点（替代原物理删除） |
| `DataVisualizationServer.deleteLogic(dvId, busiFlag)` | 可视化（仪表板/大屏）逻辑删除入口 |

## 统一逻辑删除服务
- `LogicalDeleteService.addLogicalDeleteRecord(id, type, desc)` / `batchAddLogicalDeleteRecord(ids, type, desc)`：登记墓碑
- `LogicalDeleteService.isLogicalDeleted(id, type)`：判断是否已逻辑删除

## Mapper
- `ExtDataVisualizationMapper.logicalDeleteDvBatch(ids, deleteTime, deleteBy)`：批量置删除标志与审计

> 注：查询/详情接口（`getForCount`/`getDetail`/`getDatasetGroupInfoDTO` 等）增加对 `isLogicalDeleted` 的拦截。
