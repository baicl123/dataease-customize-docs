---
需求编号: R260320019
任务名称: 修复未打开sheet没有默认长度问题
任务状态: 已投产
系统: BI
功能模块:
  - 数据集
任务分类: bug
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/25 10:58
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id:
  - b9de531b
投产日期: 2026年4月9日
updated: 2026-07-10
关联Change:
  - CHG-FE-007
---
# R260320019 - 修复未打开sheet没有默认长度问题
## 任务描述
Excel 数据源的部分 sheet 用户未点开查看时，其字段缺少默认长度/精度配置，导致保存时报错（缺省长度）。需求：未打开过的 sheet 字段也应自动补齐默认配置。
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
在 `ExcelDetail.vue` 中抽出字段默认配置逻辑，并统一在「解析 sheet 字段」环节应用，保证未点开的 sheet 也带默认值：
- 新增 `normalizeFieldDefaults(field)`：文本类型（`deExtractType===0`）缺长度补 `4000`；整数（`===2`）缺精度补 `19`、小数位 `0`；浮点（`===3`）精度补 `27`、小数位补 `8`。
- 新增 `normalizeSheetFieldDefaults(sheet)`：遍历 `sheet.fields` 调用 `normalizeFieldDefaults`。
- 新增 `mergeSheetFields(currentFields, nextFields)`：按字段名（originName/name 小写去空格）合并，保留用户已配置项，并对合并结果 `normalizeFieldDefaults`。
- `handleNodeClick` 中原内联的默认配置改为调用 `normalizeSheetFieldDefaults(data)`。
涉及原版文件：
- `core/core-frontend/src/views/visualized/data/datasource/form/ExcelDetail.vue`
---
## 数据库设计
无数据库变更（仅前端字段默认值补齐）。
---
## API设计
无新增/变更接口，纯前端字段默认化。详见 [api.md](api.md)。
---
## 前端设计
`ExcelDetail.vue`：
- 新增 `normalizeFieldDefaults` / `normalizeSheetFieldDefaults` / `mergeSheetFields` 三个工具函数。
- `handleNodeClick` 在 `ensureSheetHeaderRange` 之后改用 `normalizeSheetFieldDefaults(data)` 替代原内联默认配置。
---
## 后端设计
无后端代码变更。
---
## 实现记录
commit `b9de531b`（主题：修复未打开sheet没有默认长度问题，作者 czl，2026-03-25）：
- `ExcelDetail.vue`：抽出并应用字段默认配置（63 行新增 / 23 行删除）。
关键代码：
```ts
const normalizeFieldDefaults = field => {
  if (!field) return
  if (field.deExtractType === 0 && !field.length) field.length = 4000
  if (field.deExtractType === 2 && !field.precision) { field.precision = 19; field.scale = 0 }
  if (field.deExtractType === 3) {
    if (!field.precision) field.precision = 27
    if (isEmptyScale(field.scale)) field.scale = 8
  }
}
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 董婉晴，测试状态 已完成。
- UAT（L6）：测试状态 已完成。
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-FE-007
---
