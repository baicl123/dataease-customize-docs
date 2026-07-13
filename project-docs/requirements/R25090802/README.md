---
需求编号: R25090802
任务名称: 权限设置：部门搜索应可以考虑支持动态筛选，提升体验
任务状态: 已投产
系统: BI
功能模块: DataEase
任务分类: 功能拓展与增强
优先级: 5
登记人: 白春礼
登记日期: 2025/9/8 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: []
投产日期: 2025/10/29
updated: 2026-07-13
关联Change: []
---
## 任务描述
在权限设置（授权弹窗）选择部门/用户时，部门搜索框支持动态（防抖）筛选，提升大量数据下选型体验。
## 背景
部门/用户列表数据量大时，静态搜索响应慢、体验差，需支持输入即筛选且防抖避免频繁请求。
## 目标
授权弹窗部门搜索框支持防抖动态筛选。
## 设计方案
在 `shareComponent.vue` 授权弹窗的部门搜索输入增加防抖（debounce）逻辑，输入时动态过滤部门树/列表。
## 数据库设计
无数据库变更。
## API设计
数据质量待核实：未见新增接口证据，推测复用现有部门查询接口 + 前端防抖过滤，非独立端点。
## 前端设计
- 源码线索（已核实）：`core/core-frontend/src/components/modify/shareComponent.vue` 第 12 行注释明确「部门职位输入框：支持防抖自动搜索 @author czl」；第 125 行搜索框 `:placeholder="t('modify.search_user_name_dept_post')"`；第 210-222 行部门树 `el-tree` + `filter-node-method` + `filterText` 过滤。
- 已实现部门树的本地过滤（`filterNode` + `filterText`），并对部门职位输入框做防抖自动搜索。
## 后端设计
数据质量待核实：若需服务端动态筛选，推测在 `SysAuthShareService.selectDeptList` 支持 `deptName` 模糊查询条件。
## 实现记录
- 无 commit id（CSV 未登记），依据 CSV 描述 + 源码线索（`shareComponent.vue` 防抖搜索注释与树过滤）推断，标注「数据质量待核实」。
- 关联 Change（推断）：CHG-FE-001（shareComponent 授权弹窗）。
## 测试与验收
- 授权弹窗输入部门关键字，列表/树实时过滤且请求防抖。
- 大数据量下筛选流畅无卡顿。
## Review记录
## 参考资料
- 源码：`core/core-frontend/src/components/modify/shareComponent.vue`（防抖搜索注释、部门树过滤）
