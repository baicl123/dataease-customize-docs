---
需求编号: R25091603
任务名称: 在线用户心跳机制（30分钟清除未退出用户）
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2025/9/16 0:00
开发跟进人: 陈泽林
测试跟进人: ""
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-13
关联Change:
  - CHG-023
---
# R25091603 - 在线用户心跳机制（30分钟清除未退出用户）
## 任务描述
对在线用户新增心跳机制，30 分钟清除未正常退出用户（避免僵尸在线会话长期占用）。
## 背景
在线用户列表依赖会话维护，用户直接关闭浏览器等非正常退出时不会主动注销，导致在线用户数虚高。需通过心跳续期 + 超时清理解决。
> ⚠️ **数据质量待核实**：CSV 未登记 commit id，无法 `git show` 核对；以下基于源码心跳相关文件推断。
## 设计方案
通过 WebSocket 心跳（`HeartbeatController` / `HeartbeatMessage`）+ 会话信息维护（`UserSessionInfo` / `WsUtil` / `WsRedisUtil`）记录最后活跃时间，定时任务/清理逻辑对超过 30 分钟无心跳的会话做清除。
## 数据库设计
无数据库结构变更（在线状态存 Redis/会话）。
## API设计
无新增或变更的 HTTP 接口（WebSocket 心跳消息通道）。
## 前端设计
（待核实）前端建立 WebSocket 心跳，定时发送 `HeartbeatMessage` 维持在线状态。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/websocket/`
- `HeartbeatController.java` / `HeartbeatMessage.java`：处理心跳消息。
- `util/UserSessionInfo.java` / `WsUtil.java` / `WsRedisUtil.java`：维护会话最后活跃时间；超时（30 分钟）清除逻辑。
## 实现记录
> 无 commit 可核对，以下基于源码心跳相关文件推断（待核实）：
- 心跳相关类存在（`HeartbeatController`/`HeartbeatMessage`/`UserSessionInfo`/`WsUtil`/`WsRedisUtil`），用于在线用户活跃维护与超时清理。
## 测试与验收
- 正常在线用户持续心跳：保持在在线列表。
- 非正常退出（无心跳）超过 30 分钟：自动从在线列表清除。
- 回归：WebSocket 连接、在线用户统计正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-backend/src/main/java/io/dataease/websocket/`
