---
需求编号: R25100909
任务名称: 批量授权基础权限未选择也可确认
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 页面优化
优先级: 5
登记人: 罗春
登记日期: 2025/10/9
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-FE-001
---
## 任务描述
批量授权基础权限时，没有选择权限也能点"确认应用"，应增加必填校验。
## 背景
批量授权对话框的"确认应用"按钮未对基础权限做必填校验，用户不配置权限直接确认也能提交，导致产生"无实际权限"的授权记录。
## 目标
在批量授权确认时校验基础权限已配置（或明确"不设置"），未配置则拦截并提示。
## 设计方案
在 `confirmBatchConfig` 中增加前置校验：若当前场景下需要基础权限且未选择，则 `ElMessage.warning` 拦截并 return。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
文件：`core/core-frontend/src/components/modify/authDrShare.vue`
- 批量确认入口（约 222 行）：`<el-button type="primary" @click="confirmBatchConfig">确认应用</el-button>`。
- 确认逻辑 `confirmBatchConfig`（约 3859 行起）：在该函数开头对 `batchConfig` 的基础权限/列权限类型做校验；源码中同文件大量使用 `ElMessage.warning(...)`（如 1979、1988、3789、3817、3951 等）做拦截提示，本需求的校验应按相同模式实现。
## 后端设计
无后端逻辑变更（前端校验即可拦截）。
## 实现记录
> 数据质量待核实：CSV 无 commit id，无法 `git show` 核对；以下基于当前 `authDrShare.vue` 源码现状推断。
- 当前 `confirmBatchConfig` 已具备 `ElMessage.warning` 拦截式提示体系，未选择权限即确认的问题应在该函数前置校验中修复。
## 测试与验收
- 打开批量授权，基础权限保持未选状态 → 点"确认应用"应被拦截并提示。
- 选择"不设置列权限"/明确权限后再确认可成功。
## Review记录
## 参考资料
- 源码：`core/core-frontend/src/components/modify/authDrShare.vue`
