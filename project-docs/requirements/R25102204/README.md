---
需求编号: R25102204
任务名称: 移动/授权操作日志类型统一为"授权"
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2025/10/22 0:00
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-13
关联Change:
  - CHG-009
  - CHG-018
  - CHG-021
---
# R25102204 - 移动/授权操作日志类型统一为"授权"
## 任务描述
移动和授权的操作类型都是 2（修改），需更改；检查发现其余操作类型也有问题，所有和授权相关操作类型都为授权-4。
## 背景
操作日志中移动/授权等操作类型被错误记为"修改(2)"，审计无法区分。需将所有授权相关操作归为"授权(4)"类型，移动等操作对应正确类型。
> ⚠️ **数据质量待核实**：CSV 未登记 commit id，无法 `git show` 核对；以下基于各资源 Server 的 `@Log` 注解推断。
## 设计方案
统一授权相关操作的 `@Log` 操作类型为"授权(4)"：`SysAuthShareService`/`SysAuthDrShareServiceImpl` 的增删改授权；移动操作记为对应"移动"类型（非"修改"）。
## 数据库设计
无数据库结构变更（操作日志类型枚举调整）。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
无前端逻辑变更（操作类型由后端 `@Log` 写入）。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthShareService.java`（CHG-009）、`SysAuthDrShareServiceImpl.java`、`DatasetTreeServer.java`（CHG-018）、`DatasourceServer.java`（CHG-021）
- 授权操作 `@Log` 的 `operatorType` 改为"授权(4)"；移动操作对应"移动"类型。
## 实现记录
> 无 commit 可核对，以下基于各资源 Server `@Log` 注解推断（待核实）：
- 授权相关操作 `operatorType` 统一为"授权(4)"；移动操作类型修正（与 R25101714/R25102209 同源）。
## 测试与验收
- 授权/取消授权：操作日志类型显示"授权(4)"。
- 移动资源：操作日志类型显示"移动"。
- 回归：其他操作日志类型正确。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 关联需求：R25101714、R25102209
- 源码：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthShareService.java`
