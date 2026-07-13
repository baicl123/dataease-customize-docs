---
需求编号: R25071401
任务名称: 统计最大在线人数和当前在线人数
任务状态: 已投产
系统: BI
功能模块: DataEase
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2025/7/14 0:00
开发跟进人: 陈泽林
测试跟进人: 
commit-id: []
投产日期: 2025/10/29
updated: 2026-07-13
关联Change: []
---
## 任务描述
统计并展示系统「当前在线人数」与「历史最大在线人数」，用于运维监控与容量规划。
## 背景
缺少在线用户规模的量化指标，难以评估系统并发与使用情况。
## 目标
- 实时统计当前在线人数。
- 记录并展示历史最大在线人数。
## 设计方案
基于 WebSocket 会话/用户心跳，在用户登录上线、活跃、下线时更新在线状态；通过 Redis Lua 原子操作维护「当前在线集合」与「最大在线人数」计数，并持久化到数据库供展示。
## 数据库设计
- 源码线索（已核实）：`core/core-backend/src/main/resources/db/migration/V2.10.1.0.20251030_ddl.sql` 含在线统计相关 DDL。
- 推测新增/使用在线统计表（记录最大在线人数等），配合 Redis 计数器。
## API设计
数据质量待核实：未见明确新增接口证据，推测复用在线用户查询接口；若有展示接口则为现有在线用户列表的聚合。非独立端点确认待核。
## 前端设计
数据质量待核实：推测在管理/监控页展示「当前在线 / 最大在线」指标（可能为在线用户管理页新增统计卡片）。
## 后端设计
- 源码线索（已核实）：
  - `core/core-backend/src/main/resources/lua/user_online.lua`（用户上线脚本）
  - `core/core-backend/src/main/resources/lua/update_active_time.lua`（活跃时间更新）
  - `core/core-backend/src/main/resources/lua/user_offline.lua`（用户下线脚本）
  - `core/core-backend/src/main/java/io/dataease/websocket/util/UserSessionInfo.java`（会话信息工具）
- 实现：用户建立 WebSocket 连接/登录时调用 `user_online.lua` 加入在线集合并更新最大在线；心跳触发 `update_active_time.lua`；断开时 `user_offline.lua` 移除，实时维护当前在线数。
## 实现记录
- 无 commit id（CSV 未登记），依据 CSV 描述 + 源码线索（lua 脚本与 ddl）推断，标注「数据质量待核实」（代码实体存在，但无 commit 实证归属）。
- 关联 Change（推断）：CHG-RUOYI（WebSocket/在线用户基础设施）。
## 测试与验收
- 多用户登录，当前在线人数实时增加。
- 峰值过后最大在线人数保留历史最大值。
- 用户下线后当前在线人数正确减少。
## Review记录
## 参考资料
- 源码：`core/core-backend/src/main/resources/lua/user_online.lua`、`update_active_time.lua`、`user_offline.lua`、`core/core-backend/src/main/java/io/dataease/websocket/util/UserSessionInfo.java`、`db/migration/V2.10.1.0.20251030_ddl.sql`
