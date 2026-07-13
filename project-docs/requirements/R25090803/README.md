---
需求编号: R25090803
任务名称: 权限设置：岗位权限，应支持选择某个部门下的岗位
任务状态: 已投产
系统: BI
功能模块: DataEase
任务分类: 功能拓展与增强
优先级: 5
登记人: 白春礼
登记日期: 2025/9/8 0:00
开发跟进人: 陈泽林
测试跟进人: 
commit-id: []
投产日期: 2025/10/29
updated: 2026-07-13
关联Change: []
---
## 任务描述
权限设置（授权弹窗）配置岗位权限时，支持先选择某个部门，再在该部门下选择岗位，缩小岗位选择范围、提升体验。
## 背景
岗位权限选择时若直接列出全部岗位，数据量大且难以定位目标岗位，需按部门下钻。
## 目标
岗位权限选择支持「部门 → 部门下岗位」二级联动。
## 设计方案
授权弹窗岗位选择区改为：先选部门（部门树），再加载该部门下的岗位列表供勾选。
## 数据库设计
无数据库变更（岗位/部门关系沿用 `sys_post`/`sys_dept` 既有结构）。
## API设计
数据质量待核实：推测复用现有「按部门查岗位」接口，非独立新增端点。
## 前端设计
- 源码线索（已核实）：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthShareService.java` 含 `selectDeptList`(96)、`selectDeptTreeList`(109，`buildDeptTreeSelect`）、`buildDeptTree`(114) 等完整部门树能力；岗位查询 `selectPostList` 类方法在若依体系内存在。
- 推测前端 `shareComponent.vue` 岗位选择区基于部门树联动：选中部门后请求该部门岗位。
## 后端设计
- 源码线索（已核实）：`SysAuthShareService.selectDeptTreeList` 已实现部门树构建（`buildDeptTreeSelect`/`buildDeptTree`），为岗位按部门过滤提供基础。
- 推测后端岗位查询支持按 `deptId` 过滤返回部门下岗位。
## 实现记录
- CSV 备注明确「已有该功能」，表明能力在现有代码中已具备，本次为确认/微调。
- 无 commit id（CSV 未登记），依据 CSV 描述 + 源码线索（`SysAuthShareService` 部门树能力）推断，标注「数据质量待核实」。
- 关联 Change（推断）：CHG-FE-001（shareComponent 授权弹窗）/ CHG-009（SysAuthShareService 部门树）。
## 测试与验收
- 授权弹窗选择岗位时，可先选部门再选该部门下岗位。
- 岗位列表随部门选择正确过滤。
## Review记录
## 参考资料
- 源码：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthShareService.java`（selectDeptTreeList/buildDeptTree 等）
