---
需求编号: R25102104
任务名称: 移动数据集修复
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
  - CHG-018
  - CHG-009
---
# 移动数据集修复
## 任务描述
移动数据集时抛出异常/报错，移动失败。
## 背景
原 `moveDatasetTree` 在更新 `pid` 与同步 `sys_auth.resource_id` 时存在异常（如未处理逻辑删除标记、或授权记录更新 SQL 报错），导致移动数据集失败。
## 目标
移动数据集（含跨文件夹、移到顶层）稳定成功，不报错。
## 设计方案
`moveDatasetTree` 统一更新 `core_dataset_group.pid`，并同步维护 `sys_auth`（resource_id 跟随、resource_type 保持 dataset）。修复移动中的异常分支（如空校验、逻辑删除过滤、授权记录更新），移动成功后前端 `getData()` 刷新树。
## 数据库设计
`core_dataset_group`：`pid` 更新；`sys_auth`：`resource_id` 同步（resource_type 保持 dataset）。
## API设计
无新增或变更接口。复用 `moveDatasetTree`。
## 前端设计
- `dataset/index.vue`：移动成功 `getData()` 刷新。
## 后端设计
- `DatasetTreeServer` `moveDatasetTree`：健壮处理 pid/授权同步；`SysAuthShareService` 维护授权记录。
## 实现记录
- 无 commit 可 `git show`。据 CSV 描述与现有 `moveDatasetTree` 实现核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：DatasetTreeServer→CHG-018、SysAuthShare*→CHG-009。
## 测试与验收
- 移动数据集到其它文件夹/顶层 → 成功，树刷新，权限正常。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../dataset/server/DatasetTreeServer.java`（`moveDatasetTree`）
