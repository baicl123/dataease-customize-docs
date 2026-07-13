---
需求编号: R25101611
任务名称: 文件夹不显示数据集导出按钮
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/11/3 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年1月8日
updated: 2026-07-13
关联Change:
  - CHG-FE-005
---
# 文件夹不显示数据集导出按钮
## 任务描述
数据集的"导出数据集"按钮不应在文件夹节点上出现（文件夹无单数据集导出概念）。
## 背景
原右侧操作区对文件夹节点也渲染了"导出数据集"按钮，点击无意义或报错。
## 目标
文件夹节点不显示"导出数据集"按钮；仅数据集节点显示。
## 设计方案
右侧按钮区以 `v-if="nodeInfo.nodeType!='folder'"` 控制数据集专属按钮（导出数据集、参数设置、编辑、新建看板/大屏等），文件夹节点仅保留"迁移文件夹"等适用操作。修复将"导出数据集"对 folder 隐藏。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `dataset/index.vue` 右侧 `right-btn` 区：导出数据集 `v-if="nodeInfo.nodeType!='folder' && exportPermissions[0]"`（约 1913）；其它数据集按钮同样加 `nodeInfo.nodeType!='folder'` 守卫。
## 后端设计
无源码改动。
## 实现记录
- 无 commit 可 `git show`。现有 `right-btn` 区对 folder 节点隐藏数据集导出等按钮，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：dataset/index.vue → CHG-FE-005。
## 测试与验收
- 选中文件夹 → 不显示"导出数据集"；选中数据集 → 正常显示。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`（`right-btn` 按钮区）
