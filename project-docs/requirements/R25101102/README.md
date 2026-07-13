---
需求编号: R25101102
任务名称: 点击文件夹显示文件夹信息
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: 可用性优化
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
# 点击文件夹显示文件夹信息
## 任务描述
点击左侧树中的文件夹节点时，右侧应展示该文件夹的信息面板（名称、描述、创建人等），原先未正确显示。
## 背景
原实现选中文件夹后右侧信息区为空或不刷新，用户无法查看文件夹元信息。需保证选中 folder 节点时 `info-method` 面板正确渲染。
## 目标
选中数据集文件夹 → 右侧信息面板展示文件夹名称/描述等元信息。
## 设计方案
右侧 `info-method` 面板（约 1866 行）绑定 `nodeInfo`；选中节点时回填 `nodeInfo.nodeType`、`nodeInfo.description` 等字段，信息面板据此渲染。描述项 `BaseInfoItem :label="t('common.description')">{{ nodeInfo.description || t('data_set.no_description') }}`（约 2089 行）对文件夹同样生效。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `dataset/index.vue`：`info-method` 面板展示 `nodeInfo` 字段；文件夹节点选中后回填 `nodeType='folder'`、`description` 等，`2089` 行统一展示描述。
## 后端设计
无源码改动。
## 实现记录
- 无 commit 可 `git show`。现有代码 `info-method` 面板 + `nodeInfo.description` 展示已覆盖文件夹场景，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：dataset/index.vue → CHG-FE-005。
## 测试与验收
- 点击文件夹节点 → 右侧展示名称、描述等元信息；无描述时显示"暂无描述"。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`（`info-method` 面板 / `nodeInfo.description`）
