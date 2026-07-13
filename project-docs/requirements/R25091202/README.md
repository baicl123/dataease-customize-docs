---
需求编号: R25091202
任务名称: 登录的用户密码信息不能记录到日志中
任务状态: 已投产
系统: BI
功能模块: DataEase
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2025/9/12 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: []
投产日期: 2025/10/29
updated: 2026-07-13
关联Change: []
---
## 任务描述
登录相关的操作日志/接口日志中，不能记录用户密码（明文或密文）等敏感信息，需做脱敏或排除。
## 背景
登录接口入参含密码，若被 `@Log` 切面原样记录到 `oper_param`，存在密码泄露风险，属安全合规问题。
## 目标
登录日志不记录密码字段。
## 设计方案
在日志切面或登录接口入参处理处，对 `password` 字段做脱敏/剔除后再记录。
## 数据库设计
未识别结构变更（操作日志表 `sys_oper_log` 的 `oper_param` 内容变化）。
## API设计
数据质量待核实：未见新增接口证据，为日志脱敏增强，非独立端点。
## 前端设计
数据质量待核实：若前端上报日志，推测不在请求体携带明文密码或做前端脱敏。
## 后端设计
- 源码线索：检索 `core/core-backend/.../aspect/LogAspect.java` 未直接匹配 `password` 关键字，表明脱敏逻辑可能在 `LogAspect` 的参数过滤、或登录服务（`SubstituleLoginServer`/`SysLoginService`）入参处理、或自定义注解排除字段处。
- 推测方案：`@Log` 在序列化 `operParam` 前剔除/脱敏 `password`、`password2` 等敏感字段；或登录接口用 DTO 不含密码字段。
## 实现记录
- 无 commit id（CSV 未登记），依据 CSV 描述 + 日志切面机制推断，标注「数据质量待核实」。
- 关联 Change（推断）：CHG-RUOYI（LogAspect 日志切面）/ 登录服务脱敏。
## 测试与验收
- 执行登录操作，查看操作日志 `oper_param`，不含密码明文/密文。
- 其他敏感字段（如 token）亦不被记录。
## Review记录
## 参考资料
- 源码线索：`core/core-backend/src/main/java/io/dataease/aspect/LogAspect.java`（日志脱敏逻辑待定位）
