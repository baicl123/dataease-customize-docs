---
需求编号: R25102415
任务名称: 文件夹禁止拖入数据源下
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/24
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-FE-006
---
## 任务描述
拖动文件夹时，文件夹被移动到了数据源（叶子节点）下面：前台不显示这个文件夹，但后台显示了。需检查并修复同类问题（数据集、仪表板、数据大屏是否也存在）。
## 背景
资源树支持拖拽调整层级。早期 `allowDrop` 未限制"拖入叶子节点"，导致文件夹可被拖入数据源（叶子）之下，形成非法层级：前台因叶子下不再渲染子节点而隐藏该文件夹，后台树数据却保留了该关系。
## 目标
禁止将节点拖入叶子（数据源）节点之下，保证前后台树层级一致。
## 设计方案
在拖拽的 `allowDrop` 钩子中，仅允许落到非叶子节点（文件夹），落到叶子（`leaf`）时禁止。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
文件：`core/core-frontend/src/utils/treeDraggble.ts`
- `allowDrop`（约 74-75 行）：
  ```ts
  const allowDrop = (_, dropNode) => {
    return !dropNode.data?.leaf
  }
  ```
  当目标节点为叶子（数据源）时返回 `false`，禁止拖入。
- `handleDrop`（约 78 行起）：根据 `dropType`（`inner`/`prev`/`next`）与 `leaf` 决定 `nodeType`（`leaf ? type : 'folder'`），并重排树。
文件：`core/core-frontend/src/views/visualized/data/datasource/index.vue`
- 引入 `treeDraggble` 的 `handleDrop`/`allowDrop`（约 1094 行），树节点 `@node-drop="handleDrop"`（约 1982 行）。
## 后端设计
无后端逻辑变更（层级约束由前端拖拽限制保证；同类修复应作用于数据集/仪表板/数据大屏的树组件，复用同一 `treeDraggble`）。
## 实现记录
> 数据质量待核实：CSV 无 commit id，无法 `git show` 核对；以下基于当前 `treeDraggble.ts` 与 `datasource/index.vue` 源码现状推断。
- 当前 `allowDrop` 已通过 `!dropNode.data?.leaf` 禁止拖入叶子节点，文件夹被拖入数据源下的问题应已修复。
## 测试与验收
- 将一个文件夹拖到数据源（叶子）上/内：不允许放置（前端禁止）。
- 拖到文件夹上/内：允许，前后台层级一致。
- 回归：数据集/仪表板/数据大屏树拖拽同类约束生效。
## Review记录:
## 参考资料
- 源码：`core/core-frontend/src/utils/treeDraggble.ts`
- 源码：`core/core-frontend/src/views/visualized/data/datasource/index.vue`
