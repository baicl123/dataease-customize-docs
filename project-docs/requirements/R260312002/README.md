---
需求编号: R260312002
任务名称: Excel 替换强校验且不再改表结构
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 业务需求变更
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/12 16:37
开发跟进人: 陈泽林
测试跟进人: 董婉晴
投产日期: 2026年4月9日
commit-id:
  - 57640f6d
updated: 2026-07-13
关联Change:
  - CHG-021
---
# R260312002 - Excel 替换强校验且不再改表结构
## 任务描述
Excel 替换功能不允许修改字段，走强校验逻辑，要求表单名、列名、表单数量、列字段数完全一致；替换现在不会进行修改表结构（不再 drop/create Excel 表）。
## 背景
原 Excel 替换（`replace`）逻辑在保存时对比源/目标表清单并 drop 旧表、create 新表，存在改表结构风险且对字段变化不敏感。需改为强校验 + 仅抽取数据（`extractExcelData`），预览与保存共用同一套校验。
## 目标
替换模式走强校验（表名/字段名/数量一致），预览与保存共用校验，保存不再改表结构。
## 设计方案
- `ChunkUploadServer.preview` 新增可选 `editType` 参数，解析后调用 `datasourceServer.normalizeExcelFileDataByEditType(datasourceId, previewData, editType)` 做预览期校验。
- `DatasourceServer`：`replace` 分支移除 drop/create Excel 表逻辑，改为 `datasourceSyncManage.extractExcelData(requestDatasource, "all_scope")` + `innerEdit`；新增 `normalizeExcelFileDataByEditType`（复用 `handleExcelFileDataByEditType`）统一预览/保存校验。
## 数据库设计
无数据库结构变更。
## API设计
`ChunkUploadServer.preview` 接口新增可选请求参数 `editType`（`Integer`，非必填），接口路径与契约不变。
## 前端设计
无前端逻辑变更（前端按既有 `editType` 传参）。
## 后端设计
- `core/core-backend/src/main/java/io/dataease/datasource/server/ChunkUploadServer.java`（CHG-021）：注入 `DatasourceServer`；`preview` 增加 `@RequestParam(required=false) Integer editType`；解析后 `normalizeExcelFileDataByEditType` 校验预览数据。
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021）：`replace` 分支删除 drop/create Excel 表循环，改为 `extractExcelData(..., "all_scope")` + `innerEdit`；新增 `normalizeExcelFileDataByEditType` 委托 `handleExcelFileDataByEditType`。
## 实现记录
> 以下基于 `git show 57640f6d`（commit message：替换必须表名字段名数量一致且不改表结构，作者 czl，2026-03-12）的真实改动：
- `ChunkUploadServer.preview`：新增 `editType` 参数，预览返回前做 `normalizeExcelFileDataByEditType` 校验。
- `DatasourceServer`：移除 `replace` 的 `dropExcelTable`/`createExcelTable`，改为抽取数据 + 内部编辑；新增 `normalizeExcelFileDataByEditType` 共用校验。
## 测试与验收
- Excel 替换：表单名/列名/数量不一致时被强校验拦截。
- 替换保存：不再 drop/create 表，仅抽取数据，表结构不变。
- 预览与保存校验一致。
- 回归：Excel 新增/追加模式正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`
