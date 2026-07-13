---
需求编号: R25110601
任务名称: 授权按钮悬停提示"授权管理"
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 可用性优化
优先级: 5
登记人: 罗春
登记日期: 2025/11/6 11:40
开发跟进人: 刘兴娟
测试跟进人: 罗春
投产日期: 2026年1月8日
commit-id:
  - d8d7aa63f
updated: 2026-07-13
关联Change:
  - CHG-FE-004
  - CHG-FE-005
  - CHG-FE-006
---
# R25110601 - 授权按钮悬停提示"授权管理"
## 任务描述
为数据集、数据源、仪表板和数据大屏的授权按钮添加鼠标悬停提示信息"授权管理"，提升用户体验、明确按钮功能。
## 背景
资源树上的授权（User 图标）按钮无文字说明，用户难以直观判断该按钮用途；加上 `el-tooltip` 悬停提示可明确其为"授权管理"。
## 目标
在四类资源（数据集、数据源、仪表板、数据大屏）树的授权图标上统一增加 `content="授权管理"` 的 `el-tooltip`。
## 设计方案
在共享树 `DeResourceTree.vue` 与数据集/数据源树的授权 `<el-icon>` 外层包裹 `<el-tooltip effect="dark" :content="'授权管理'" placement="top">`。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue`（CHG-FE-004）：顶层文件夹（`data.pid==0` 且 `v-hasPerm="['boardAuth']"`）的授权 `<el-icon>` 外包 `el-tooltip content="授权管理"`。
- `core/core-frontend/src/views/visualized/data/dataset/index.vue`（CHG-FE-005）：数据集树授权图标外包同款 `el-tooltip`。
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006）：数据源树授权图标外包同款 `el-tooltip`。
- （另含 `docs/lxj.md` 提交说明文档，非运行时代码。）
## 后端设计
无后端逻辑变更。
## 实现记录
> 以下基于 `git show d8d7aa63f`（commit message：为四类资源授权按钮添加悬停提示，作者 lxj，2025-11-10）的真实改动：
- 三处授权 `<el-icon>` 均改为 `<el-tooltip effect="dark" :content="'授权管理'" placement="top"><el-icon … @click="share(…)"><User /></el-icon></el-tooltip>`。
- 显示条件保持原样（数据源 leaf 或顶层文件夹；数据集 leaf 或 level=1 文件夹；共享树 `data.pid==0`）。
## 测试与验收
- 鼠标悬停数据集/数据源/仪表板/数据大屏的授权图标：显示"授权管理"提示。
- 回归：授权按钮点击行为、显隐权限（`v-hasPerm`）不变。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`
