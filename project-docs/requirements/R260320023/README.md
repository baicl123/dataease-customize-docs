---
需求编号: R260320023
任务名称: 保存失败的时候不清空显示的excel数据
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/30 15:28
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id:
  - a9ae695e
投产日期: 2026年4月9日
updated: 2026-07-10
关联Change:
  - CHG-FE-007
---
# R260320023 - 保存失败的时候不清空显示的excel数据
## 任务描述
Excel 数据源保存（新建/替换）失败时，界面上已填写/展示的 Excel 数据被清空，用户需重新上传。需求：保存失败不应清空界面已显示的 Excel 数据。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
在 `ExcelDetail.vue` 的 `saveExcelData` 中，用 `cloneDeep(table)` 得到独立的请求体 `requestTable`，仅清空 `requestTable` 的 `sheets[].data` / `jsonArray` 与 `configuration` 后发送给后端；原 `table`（页面展示用）保持不动。这样保存失败时界面仍保留用户已填的 Excel 数据。
涉及原版文件：
- `core/core-frontend/src/views/visualized/data/datasource/form/ExcelDetail.vue`
---
## 数据库设计
无数据库变更。
---
## API设计
无新增/变更接口，纯前端请求体/展示体分离。详见 [api.md](api.md)。
---
## 前端设计
`ExcelDetail.vue` 的 `saveExcelData`：
- 原直接清空并发送 `table`；改为 `const requestTable = cloneDeep(table)`，清空与发送均作用于 `requestTable`；`table` 保持原数据用于界面展示。
---
## 后端设计
无后端代码变更。
---
## 实现记录
commit `a9ae695e`（主题：保存失败的时候不清空显示的excel数据，作者 czl，2026-03-27）：
- `ExcelDetail.vue`：`saveExcelData` 改用 `cloneDeep(table)` 分离请求体与展示体（9 行新增 / 8 行删除）。
关键代码：
```ts
const requestTable = cloneDeep(table)
for (let i = 0; i < requestTable.sheets.length; i++) {
  requestTable.sheets[i].data = []
  requestTable.sheets[i].jsonArray = []
}
requestTable.configuration = Base64.encode(JSON.stringify(requestTable.sheets))
// ... method(requestTable) 发送副本，原 table 保留展示
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 董婉晴。
- UAT（L6）：（待补充）
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-FE-007
---
