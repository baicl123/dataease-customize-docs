---
需求编号: R260206004
任务名称: 批量删除资源权限时误删其它资源权限
任务状态: 已投产
系统: BI
功能模块: 若依,DataEase
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2026/2/6 17:29
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年3月19日
updated: 2026-07-13
关联Change:
  - CHG-009
---
# 批量删除资源权限时误删其它资源权限
## 任务描述
批量删除资源权限时，导致其它（不相关）资源的权限也被删除了（越权/误删）。
## 背景
批量删除授权时，删除范围未按"资源 ID"精确限定，误以较宽条件（如用户维度、或递归到无关资源）删除了其它资源的 `sys_auth_share` 记录。
## 目标
批量删除某资源的权限时，仅删除该资源（及明确归属）的授权，不影响其它资源。
## 设计方案
`SysAuthShareService` 批量删除（`deleteAllAuth`/批量删除路径，CHG-009）增加资源 ID 精确限定：以目标 `resourceId` 为作用域，避免跨资源误删；核对 `getTopLevelResourceId` 与子集边界。
## 数据库设计
无（修正 `sys_auth_share` 删除作用域）。
## API设计
无新增或变更接口（修复删除作用域）。
## 前端设计
- 授权批量删除调用传入正确 `resourceId`/作用域（CHG-FE-001 体系）。
## 后端设计
- `SysAuthShareService` 批量删除以 `resourceId` 精确限定作用域，杜绝误删其它资源（CHG-009）。
## 实现记录
- CSV 记录的 commit `6d4f4a3e` 在当前仓库不存在（`git cat-file` 返回 unknown revision）→ 无法 `git show` 验证，据 CSV 描述与批量删除作用域逻辑核对 → 标注"数据质量待核实"。
- CHG 关联：后端授权删除 → CHG-009。
## 测试与验收
- 批量删除资源 A 的某批权限后，资源 B/C 的授权不受影响、保持完整。
## Review记录
（无）
## 参考资料
- 后端：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（deleteAllAuth / getTopLevelResourceId，CHG-009）
