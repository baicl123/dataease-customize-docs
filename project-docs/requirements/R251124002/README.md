---
需求编号: R251124002
任务名称: 数据集预览参数配置
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2025/11/24 17:00
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: ['d9acc488']
投产日期: 2026年1月8日
投产版本号: V2.10.1.3
updated: 2026-07-13
关联Change:
  - CHG-017
  - CHG-018
  - CHG-FE-002
  - CHG-FE-005
---
# 数据集预览参数配置
## 任务描述
将原本写在 SQL 里的参数配置挪出来，进行动态的参数配置，且只"当前页面生效和导出生效"，不保存该参数配置。即用户在数据集预览/导出时临时传入 SQL 变量取值，不影响已保存的数据集定义。
## 背景
原自定义 SQL 数据集的变量（`${var}`）取值固化在数据集保存的 `sqlVariableDetails` 中。用户每次想换参数预览都要改数据集定义并保存，易误改正式配置。需要一套"临时参数面板"，仅在预览与导出时生效。
## 目标
- 提供参数配置抽屉，自动解析 SQL 中的 `${var}` 变量。
- 预览、统计总数、导出均以临时传入的参数生效，不落库、不改原数据集。
- 复用原有预览/统计/导出链路，保证非参数场景行为不变。
## 设计方案
前端在数据集详情页新增"参数设置"抽屉（`sql-dataset-drawer`），从数据集 union 结构中解析出 SQL 变量名，用户逐个填写后组装成 `sqlVariableDetails` JSON，仅在该次预览/总数/导出请求中携带。后端新增两个"带参数"接口，把变量注入到 union 各节点的 `currentDs.sqlVariableDetails` 后再执行预览/COUNT，原 `previewData` / `getDatasetTotal` 接口完全不动。
## 数据库设计
无新增表/字段。参数仅作为请求体内临时变量传递，不持久化。
## API设计
详见 `api.md`（新增 `getWithParams`、`getDatasetTotalWithParams` 两个接口）。
## 前端设计
- `core/core-frontend/src/api/dataset.ts`：新增 `getDatasetPreviewWithParams`（→ `POST /datasetTree/getWithParams`）、`getDatasetTotalWithParams`（→ `POST /datasetData/getDatasetTotalWithParams`）。
- `core/core-frontend/src/views/visualized/data/dataset/index.vue`：
  - 新增 `showVariableMgm`、`drawState`、`dialogTitle` 等状态；`referenceSetting()` 打开参数抽屉并调用 `parseVariable()`。
  - `parseVariable()`：递归遍历 union（含 `childrenDs`），从每个 `currentDs.sqlVariableDetails` 收集已保存变量到 `savedVarMap`，再从 Base64 解码后的 SQL 中用正则 `\${(.*?)}` 提取变量名，合并为 `variablesTmp`（默认 `defaultValueScope: 'ALLSCOPE'` 即仅当前页/导出生效）。
  - `queryByParm()`：关闭抽屉、提示"参数设置成功"，调用 `getDatasetPreviewWithParams` 刷新预览、调用 `getDatasetTotalWithParams` 刷新总数 `total`。
  - 模板新增 `<el-drawer>` 参数配置面板（变量名/类型级联/默认值等），并受 `v-hasPerm="['datasetParameterSettings']"` 控制。
## 后端设计
- `io.dataease.dataset.manage.DatasetDataManage#getDatasetCountWithWhere`：新增方法，基于 `getUnionSQLForEditNoPermission` 生成 union SQL（应用变量），依次构建字段名、校验数据源状态、获取行权限树、按跨源/单源选择 Provider，最终执行 COUNT 查询；异常返回 `null`。
- `io.dataease.dataset.server.DatasetDataServer#getDatasetTotalWithParams`（`@PostMapping("getDatasetTotalWithParams")`）：解析请求体 `id` 与 `sqlVariableDetails`，注入到 `DatasetGroupManage.getForCount(id)` 得到的 union 各 `currentDs`，再调用 `getDatasetCountWithWhere`。
- `io.dataease.dataset.server.DatasetTreeServer#getWithParams`（`@PostMapping("getWithParams")`）：解析请求体，注入变量到 `getDatasetGroupInfoDTO(id,null)` 的 union，调用 `previewDataWithLimit(false, dto, 0, 100, true, false)` 写回 `data/sql/total`。
## 实现记录
- 验证 commit：`d9acc488`（"新增参数配置"，5 文件 +491/-3）。CSV 还记录了 `6f5831fe`，但该对象在仓库中不存在，无法验证，标注"数据质量待核实"；实际功能由 `d9acc488` 承载。
- CHG 关联：DatasetDataManage/DatasetDataServer→CHG-017、DatasetTreeServer→CHG-018、api/dataset.ts→CHG-FE-002、dataset/index.vue→CHG-FE-005。
## 测试与验收
- 打开数据集 → 参数设置抽屉 → 自动列出 SQL 变量 → 填写后预览/总数随之变化。
- 关闭/刷新页面后参数不残留（不保存）。
- 原无参预览、导出、COUNT 接口行为不变。
## Review记录
（无）
## 参考资料
- commit `d9acc488`：新增参数配置
- 源码：`core/core-frontend/src/api/dataset.ts`、`core/core-frontend/src/views/visualized/data/dataset/index.vue`、`core/core-backend/.../dataset/manage/DatasetDataManage.java`、`.../dataset/server/DatasetDataServer.java`、`.../dataset/server/DatasetTreeServer.java`
