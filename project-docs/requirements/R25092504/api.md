# R25092504 API 设计

> 去掉文件夹信息中的“文件夹路径”（任务分类：页面优化，已投产）

## 接口变更说明

本需求**未新增或变更**任何接口。纯前端信息项移除，无后端/接口改动。

### 受影响链路（无接口变化）

- 数据源详情区 `datasource/index.vue`（CHG-FE-006）：文件夹信息面板（约 2339–2344 行）中“文件夹路径”展示段（`BaseInfoItem :label="t('datasource.folder_path')"` 绑定 `nodeInfo.path`）整段注释移除，不再渲染。
- 不涉及任何 API 调用变化，仅前端详情面板信息项调整。

详见 [README.md](README.md)。
