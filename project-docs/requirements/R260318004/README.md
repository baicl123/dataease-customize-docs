---
需求编号: R260318004
任务名称: 数据集下新增刷新缓存按钮
任务状态: 已投产
系统: BI
功能模块:
  - 数据集
任务分类: 功能拓展与增强
优先级: 5
登记人: 白春礼
登记日期: 2026/3/18 12:52
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
投产日期: 2026年4月9日
commit-id:
  - d8869882
updated: 2026-07-10
关联Change:
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
  - CHG-FE-002
  - CHG-FE-005
  - CHG-FE-007
---
# R260318004 - 数据集下新增刷新缓存按钮
## 任务描述
来自腾讯文档：上传完成后看不到表，可以考虑在此增加刷新按钮。
- 腾讯文档行：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 需求背景：用户通过 SQL 数据集选择 Excel 数据源后，上传新文件并替换数据源内容，但左侧表列表未刷新，需要手动刷新整页才能看到新表结构；为提升体验，在数据集编辑的表选择区增加“刷新缓存”按钮，仅刷新当前数据源的 schema 缓存。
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
在数据集编辑页（SQL 数据集 / 直连数据集）的“数据源表”选择区，针对已选中的数据源增加刷新按钮：
- 若该数据源支持 schema（如 Oracle / MySQL 等关系型库），调用新增的 `POST /datasource/refreshSchemaCache` 按 `datasourceId + schema` 精确删除缓存键；
- 若不支持 schema（如 Excel / 文件类），复用既有 `GET /datasource/refreshCache/{id}` 整库刷新；
- 刷新后重新拉取表列表并提示成功。
涉及模块：数据源后端（`DatasourceServer`）、数据源前端 API（`datasource.ts`）、数据集表单前端（`AddSql.vue`、`dataset/form/index.vue`）。
接口设计：见 [api.md](api.md)。
涉及原版文件（均侵入核心类）：
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（新增接口）
- `core/core-frontend/src/api/datasource.ts`（新增 `refreshSchemaCache`）
- `core/core-frontend/src/views/visualized/data/dataset/form/AddSql.vue`（按钮 + 逻辑）
- `core/core-frontend/src/views/visualized/data/dataset/form/index.vue`（按钮 + 逻辑）
---
## 数据库设计
无数据库结构变更。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- **按钮控制**：在数据源表数量旁新增圆形文本按钮（icon `icon_refresh_outlined`），仅当已选择 `datasourceId`（SQL 数据集）或 `dataSource`（直连数据集）时显示。
- **交互**：点击后根据是否选中 schema 决定调用 `refreshSchemaCache`（带 schema）还是 `refreshCache`（整库）；刷新中按钮显示 loading；成功后 `ElMessage.success(t('datasource.refreshSuccess'))` 并重新拉取表列表（`refreshTablesBySchema` / `dsChange`）。
- **样式**：新增 `.refresh-cache-btn` 小型圆形按钮（min 20px，灰色 #646a73），与表数量之间 `gap: 4px`。
---
## 后端设计
- 新增 `DatasourceServer.refreshSchemaCache(@RequestBody Map<String,Object> request)`：`@PostMapping("/refreshSchemaCache")`，从请求取 `datasourceId`、`schema`，委托既有 `refreshSchemaCache(Long, String)` 删除对应缓存键（`CACHE_PREFIX + datasourceId`）。
- 既有 `refreshCache` 接口保持不变，作为无 schema 场景的兜底。
---
## 实现记录
commit `d8869882`：
- `DatasourceServer.java`：新增 `POST /datasource/refreshSchemaCache` 接口及实现（按 datasourceId + schema 删除缓存）。
- `core/core-frontend/src/api/datasource.ts`：新增 `refreshSchemaCache(data)`（`POST /datasource/refreshSchemaCache`）。
- `core/core-frontend/src/views/visualized/data/dataset/form/AddSql.vue`：新增 `refreshDatasourceCache`、`refreshCacheLoading`，在表数量旁渲染刷新按钮与 tooltip。
- `core/core-frontend/src/views/visualized/data/dataset/form/index.vue`：同上，直连数据集场景的刷新按钮与逻辑。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：已完成（测试跟进人 刘兴娟，测试完成日期 2026/3/31 15:58）
- UAT（L6）：已完成
---
## Review 记录
（待补充，本需求不单独生成 review.md）
---
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
