---
需求编号: R260109005
任务名称: 文件夹重命名描述显示及"备注"改"描述"
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2026/1/9 16:35
开发跟进人: 刘兴娟
测试跟进人: 董婉晴
投产日期: 2026年1月22日
commit-id:
  - 3344d9522
updated: 2026-07-13
关联Change:
  - CHG-FE-004
  - CHG-FE-005
  - CHG-FE-006
---
# R260109005 - 文件夹重命名描述显示及"备注"改"描述"
## 任务描述
1. 在文件夹有描述信息时，点击重命名，重命名的备注框没有内容（应回填描述）。
2. 将重命名和创建文件夹窗口中的"备注"改为"描述"。
## 背景
文件夹表单的"描述"字段在重命名时未回填，且界面用词为"备注"与后端字段 `description` 语义不一致，用户体验与一致性差。
## 目标
重命名/新建文件夹时回填并统一展示"描述"字段（文案由"备注"改为"描述"）。
## 设计方案
- 国际化：`zh-CN.ts` 的 `description` 由 `'备注'` 改为 `'描述'`。
- `DeResourceGroupOpt.vue`：引入 `findById`，新增 `loadTreeData` 逻辑；`rename` 时加载节点信息回填 `resourceForm.description`；新建/复制时重置描述为 `''`。
- 数据集/数据源的 `CreatDsGroup.vue` 同步支持描述回填与文案。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口（复用 `findById` / `queryTreeApi`）。
## 前端设计
- `core/core-frontend/src/locales/zh-CN.ts`（CHG-FE-004）：`description: '备注'` → `description: '描述'`。
- `core/core-frontend/src/views/common/DeResourceGroupOpt.vue`（CHG-FE-004）：import `findById`；新增 `loadTreeData(request, exec, data)`；`optInit` 中 `rename` 时 `pid.value = data.pid` 并回填 `resourceForm.description`；`newFolder`/`copy` 重置描述为 `''`。
- `core/core-frontend/src/views/visualized/data/dataset/form/CreatDsGroup.vue`（CHG-FE-005）、`.../datasource/form/CreatDsGroup.vue`（CHG-FE-006）：同步描述字段回填与文案。
## 后端设计
无后端逻辑变更（仅前端复用既有 `findById` 接口）。
## 实现记录
> 以下基于 `git show 3344d9522`（commit message：`文件夹重命名时描述信息显示`，作者 lxj，2026-01-09）的真实改动：
- `zh-CN.ts`：`description` 文案改为 `'描述'`。
- `DeResourceGroupOpt.vue`：引入 `findById`，新增 `loadTreeData`；`rename` 分支回填 `resourceForm.description`，`newFolder`/`copy` 重置为空。
- 数据集/数据源 `CreatDsGroup.vue`：描述字段处理同步。
## 测试与验收
- 文件夹有描述 → 点重命名：描述框回填原描述。
- 新建/复制文件夹：描述框为空（文案显示"描述"）。
- 回归：文件夹新建/移动/重命名流程正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-frontend/src/views/common/DeResourceGroupOpt.vue`
