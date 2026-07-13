# R25092501 API 设计

> 目录授权去掉标题旁的提示信息（任务分类：页面优化，已投产）

## 接口变更说明

本需求**未新增或变更**任何接口。纯前端对话框提示显隐调整，无后端/接口改动。

### 受影响链路（无接口变化）

- 授权对话框 `authDrShare.vue`（CHG-FE-001）：标题区提示图标 `el-tooltip`（约 7–14 行，展示 `t('modify.html')` 的 include/exclude 表规则说明）增加 `v-if="isDatasource"`，目录授权（`isDatasource === false`）时隐藏该标题提示。
- 不涉及任何 API 调用变化，仅前端标题提示显隐条件调整。

详见 [README.md](README.md)。
