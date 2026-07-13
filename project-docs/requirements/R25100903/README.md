---
需求编号: R25100903
任务名称: 数据源权限管理列表分页修复
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/9 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-001
---
# R25100903 - 数据源权限管理列表分页修复
## 任务描述
来自腾讯文档：数据源权限管理页面列表显示没有分页，将全部记录都显示出来了，点击第二页的时候依旧显示的是当前页面。
> ⚠️ **数据质量待核实**：本需求 CSV 未登记 commit id，无法走 `git show` 核对真实改动。以下内容基于源码关键词检索 + `` 文件→CHG 匹配推断，需人工复核。
- 腾讯文档行：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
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
修复数据源权限管理弹窗的列表分页：使权限列表及各授权对象标签页（用户/部门/岗位/角色）支持真正的服务端分页，点击页码/页大小可正确翻页，而非一次性展示全部记录或翻页无效。
相关实现位于 `authDrShare.vue`（CHG-FE-001）：
- 主权限列表 `permList` 下方 `<pagination v-show="permTotal > 0" :total="permTotal" v-model:page="queryParams.pageNum" v-model:limit="queryParams.pageSize" @pagination="getList" />`（约 124–125 行）；`getList` 调用 `listPerm` 后用 `response.data.total` 回填 `permTotal`（约 2971、3006 行），实现服务端分页。
- 各标签页列表分页：`userTotal`/`postTotal`/`deptTotal`/`roleTotal` 绑定 `<pagination :total=... v-model:page="queryAllParams.pageNum" v-model:limit="queryAllParams.pageSize" @pagination="getAllUserList/getAllPostList/getAllDeptList/getAllRoleList" />`（约 335、377、419 行等），翻页触发对应列表重新拉取。
实现方向：为权限列表及各标签页补齐 `total` 总数绑定与 `@pagination` 翻页回调，确保分页组件与服务端查询参数联动。
涉及模块：数据源权限管理列表分页（前端）。
接口设计：见 [api.md](api.md)（沿用 `listPerm` / `listAll*` 既有接口，仅前端分页参数联动）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001；主列表分页约 124–125 行 + `permTotal` 回填约 2971/3006 行；标签页分页约 335/377/419 行）
---
## 数据库设计
无数据库结构变更（待核实，纯前端分页联动）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `authDrShare.vue`：主权限列表及用户/部门/岗位/角色标签页均接入服务端分页（`total` + `queryParams`/`queryAllParams` 的 `pageNum`/`pageSize` + `@pagination` 翻页回调）。
---
## 后端设计
无后端改动（待核实；`listPerm`/`listAll*` 接口本身支持分页参数，仅前端补齐分页联动）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `authDrShare.vue`（CHG-FE-001）：补齐权限列表及各标签页分页总数绑定与翻页回调，修复“无分页/翻页无效”问题。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充）
- UAT（L6）：（待补充）
---
## Review 记录
（待补充，本需求不单独生成 review.md）
---
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
