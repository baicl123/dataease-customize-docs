---
需求编号: R260106005
任务名称: 授权批量删除按钮报错
任务状态: 已投产
系统: BI
功能模块: 若依,DataEase
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2026/1/6 15:31
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年1月22日
updated: 2026-07-13
关联Change:
  - CHG-FE-001
  - CHG-009
---
# 授权批量删除按钮报错
## 任务描述
授权界面的"批量删除"按钮点击后报错（功能异常）。
## 背景
授权弹窗（`shareComponent.vue` / `authShare.js`，CHG-FE-001）的批量删除入口在调用删除接口时异常（参数/接口不匹配或后端批量删除未实现），点击即报错。
## 目标
授权批量删除按钮可正常执行，不再报错。
## 设计方案
核对批量删除前端调用（`authShare.js` 请求体）与后端接口（`SysAuthShareService`/批量删除端点，CHG-009）的参数契约；修复不匹配（如对象集合字段名、资源类型传参），使批量删除正常。
## 数据库设计
无（删除 `sys_auth_share` 记录）。
## API设计
无新增或变更接口（修复既有批量删除调用）。
## 前端设计
- `core/core-frontend/src/components/modify/shareComponent.vue`（CHG-FE-001）批量删除按钮逻辑与 `authShare.js` 请求修正。
## 后端设计
- `SysAuthShareService` 批量删除实现（CHG-009）与前端契约对齐。
## 实现记录
- CSV 记录的 commit `a0555f56`/`cec2c085` 在当前仓库不存在（`git cat-file` 返回 unknown revision）→ 无法 `git show` 验证，据 CSV 描述与授权批量删除链路核对 → 标注"数据质量待核实"。
- CHG 关联：前端批量删除 → CHG-FE-001；后端 → CHG-009。
## 测试与验收
- 在授权弹窗勾选多个对象执行批量删除，操作成功且无报错。
## Review记录
（无）
## 参考资料
- 前端：`core/core-frontend/src/components/modify/shareComponent.vue`（CHG-FE-001）
- 后端：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（CHG-009）
