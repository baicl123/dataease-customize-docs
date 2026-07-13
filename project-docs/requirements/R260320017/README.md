---
需求编号: R260320017
任务名称: 修复保存时候权限树显示为文件夹的问题
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/26 15:45
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
commit-id:
  - 12acfdab
投产日期: 2026年4月9日
updated: 2026-07-10
关联Change:
  - CHG-FE-012
  - CHG-FE-004
  - CHG-FE-META
  - CHG-FE-006
---
# R260320017 - 修复保存时候权限树显示为文件夹的问题
## 任务描述
在保存/移动资源（如剪切到、移动到）选择目标权限树时，树中错误地把叶子资源（数据集/数据源/数据大屏）也显示成可选文件夹节点。需求：权限树只展示文件夹节点。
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
新增通用工具 `filterFolderTreeNodes`，递归过滤树节点，**仅保留文件夹类节点**（`id === '0'` 或 `type === 'folder'`/`'superFolder'` 或 `nodeType === 'folder'`），其余叶子资源节点过滤掉。各页面在加载「目标资源树」后包一层 `filterFolderTreeNodes(res)`，使保存/移动时弹出的权限/目标树只显示文件夹。
涉及原版文件：
- `core/core-frontend/src/utils/utils.ts`（新增工具）
- `core/core-frontend/src/views/common/DeAppApply.vue`（应用/分享到数据大屏的目标树）
- `core/core-frontend/src/views/common/DeResourceGroupOpt.vue`（剪切/移动目标树）
- `core/core-frontend/src/views/visualized/data/dataset/form/CreatDsGroup.vue`（数据集建组目标树）
- `core/core-frontend/src/views/visualized/data/datasource/form/CreatDsGroup.vue`（数据源建组目标树）
---
## 数据库设计
无数据库变更。
---
## API设计
无新增/变更接口，纯前端树过滤。详见 [api.md](api.md)。
---
## 前端设计
- `utils.ts`：新增 `filterFolderTreeNodes(nodes = [])`，递归 map + 过滤，仅返回文件夹节点（保留其 children）。
- `DeAppApply.vue` / `DeResourceGroupOpt.vue` / 两个 `CreatDsGroup.vue`：`queryTreeApi`/`getDatasetTree`/`listDatasources` 返回后，`const resultTree = filterFolderTreeNodes(res || [])` 再 `dfs` 与赋值。
---
## 后端设计
无后端代码变更。
---
## 实现记录
commit `12acfdab`（主题：修复保存时候权限树的问题，作者 czl，2026-03-26）：
- `utils.ts`：新增 `filterFolderTreeNodes`。
- `DeAppApply.vue` / `DeResourceGroupOpt.vue` / `dataset/form/CreatDsGroup.vue` / `datasource/form/CreatDsGroup.vue`：导入并应用 `filterFolderTreeNodes`。
关键代码：
```ts
export const filterFolderTreeNodes = (nodes = []) => {
  return nodes
    .map(node => {
      const children = filterFolderTreeNodes(node?.children || [])
      const isFolderNode =
        node?.id === '0' ||
        node?.type === 'folder' ||
        node?.type === 'superFolder' ||
        node?.nodeType === 'folder'
      if (!isFolderNode) return null
      return { ...node, children }
    })
    .filter(Boolean)
}
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 刘兴娟，测试状态 已完成。
- UAT（L6）：测试状态 已完成。
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-FE-012 / CHG-FE-004 / CHG-FE-META / CHG-FE-006（DeAppApply.vue 在 inventory 中无显式 CHG 匹配，属同一改动）
---
