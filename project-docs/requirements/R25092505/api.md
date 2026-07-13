# R25092505 API 设计

> 文件夹节点顶部名称左侧加文件夹图标（任务分类：页面优化，已投产）

## 接口变更说明

本需求**未新增或变更**任何接口。纯前端图标展示调整，无后端/接口改动。

### 受影响链路（无接口变化）

- 数据源详情区 `datasource/index.vue`（CHG-FE-006）：顶部 `.info-method` 区域（约 2085–2094 行）名称 `nodeInfo.name` 左侧已通过 `Icon :static-content="getDsIconType(nodeInfo.type)"` 按节点类型展示图标；文件夹节点（`nodeInfo.type === 'folder'`）显示文件夹图标。
- 不涉及任何 API 调用变化，仅前端图标渲染。

详见 [README.md](README.md)。
