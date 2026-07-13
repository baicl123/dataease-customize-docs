# R260317002 API 设计

> 重命名数据集添加日志记录（commit `6dd27f12f`）

## 接口变更说明

本需求**未新增**接口，仅给既有「重命名数据集」接口补充操作日志。

### 变更接口（行为增强）

#### POST /datasetTree/rename

前端封装（`core/core-frontend/src/api/dataset.ts`）：

```ts
export const renameDatasetTree = async (data: DatasetOrFolder): Promise<IResponse> => {
  return request.post({ url: '/datasetTree/rename', data })
}
```

后端：`DatasetTreeServer.rename` 方法新增 `@Log(title = "数据集", description = "重命名数据集", businessType = BusinessType.UPDATE, isSaveRequestData = false, isSaveResponseData = true, responseIncludeParamNames = {"id"})`。

- 重命名成功后写入操作日志，日志标题「数据集」、动作「重命名数据集」、业务类型 UPDATE，响应仅回写 `id` 字段，不保存请求体。
- 与原有 `@DeLog(id = "#p0.id", ot = LogOT.MODIFY, st = LogST.DATASET)` 并存，分别写入操作日志与数据血缘/审计日志。

