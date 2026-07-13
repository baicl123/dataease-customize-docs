---
需求编号: R251215005
任务名称: 连接池连接挂掉重连（Kerberos 异步拦截）
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 性能优化
优先级: 5
登记人: 陈泽林
登记日期: 2025/12/23 17:32
开发跟进人: 陈泽林
测试跟进人: ""
投产日期: 2026年1月22日
commit-id:
  - 7ecb1bf0
updated: 2026-07-13
关联Change:
  - CHG-020
---
# R251215005 - 连接池连接挂掉重连（Kerberos 异步拦截）
## 任务描述
从连接池获取连接的时候进行判断，如果连接挂掉了会进行重连。Kerberos 认证改为短暂阻塞等待以提升认证成功率，并在 `getConnectionFromPool` 中增加连接有效性判断与重建逻辑。
## 背景
Kerberos 数据源认证原为纯异步、不等待，Schema 构建时可能认证尚未就绪；且从 Calcite 连接池取连接时若子 Schema 不存在（连接失效）直接抛异常。需增加短等待与连接重建/重连兜底。
## 目标
Kerberos 认证增加短阻塞等待；`getConnectionFromPool` 在子 Schema 缺失时按 DB 记录动态重建连接，提升连接可用性。
## 设计方案
- `CalciteProvider` 的 Kerberos 分支：保留 `authenticateAsync` 但改为短暂阻塞 `authFuture.get(waitMs)`（1~3 秒，读取 `calcite.time` 配置，兜底 3 秒）。
- `getConnectionFromPool`：子 Schema 缺失时按 `CoreDatasource` 记录动态重建连接，重建失败抛连接校验异常（详细注释化实现）。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
无前端逻辑变更。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/datasource/provider/CalciteProvider.java`（CHG-020）
- Kerberos 分支：`authenticateAsync` 返回 `CompletableFuture<Boolean>`，未就绪时 `authFuture.get(waitMs, MILLISECONDS)` 短等待（waitMs = clamp(calcite.time*1000, 1000, 3000)）。
- `getConnectionFromPool(Long dsId)`：取 Calcite 连接 → 解包 RootSchema → 子 Schema 别名缺失时按 DB 记录重建（含内置 H2 特判），重建失败抛 `DEException`。
## 实现记录
> 以下基于 `git show 7ecb1bf0`（commit message：Kerberos 异步拦截 + 连接池重连判断，作者 czl，2026-01-05）的真实改动：
- Kerberos 认证：`CompletableFuture<Boolean> authFuture = authenticateAsync(...)`；`isKerberosAuthenticated()` 不成立时 `authFuture.get(waitMs, MILLISECONDS)` 短阻塞等待。
- `getConnectionFromPool`：补充完整 `Connection` 获取与子 Schema 重建逻辑（含 `take()`、`unwrap(CalciteConnection)`、`rootSchema.getSubSchema(alias)` 判断与重建分支）。
## 测试与验收
- Kerberos 数据源：Schema 构建时认证就绪率提升，连接可正常建立。
- 连接失效场景：子 Schema 缺失时按 DB 重建，不再直接失败。
- 回归：非 Kerberos 数据源连接获取不受影响。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-backend/src/main/java/io/dataease/datasource/provider/CalciteProvider.java`
