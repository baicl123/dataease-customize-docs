# R25092510 API 设计

> 修复复制数据源被识别为文件夹（任务分类：bug，已投产）

## 接口变更说明

本需求**未新增或变更**任何接口。纯前端复制类型判断修复，无后端/接口改动。

### 受影响链路（无接口变化）

- `datasource/index.vue`（CHG-FE-006）：`handleCopy`（约 1124 行）设置 `datasource.copy = true`（约 1171 行）并打开数据源编辑器。
- `DeResourceGroupOpt.vue`（CHG-FE-004）：`copy` 命令下 `resourceForm.name = data.name + '_copy'`（约 194 行），`nodeType`/`optSource`（约 41/146/147 行）决定节点类型语义。
- 修复后复制数据源保持数据源（叶子）类型，不被识别为文件夹。

详见 [README.md](README.md)。
