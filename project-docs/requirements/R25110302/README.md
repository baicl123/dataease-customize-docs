---
需求编号: R25110302
任务名称: 登录日志操作系统字段区分前台/后台
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2025/11/3 14:45
开发跟进人: 董婉晴
测试跟进人: ""
投产日期: 2026年1月8日
commit-id:
  - 5ef4a300
updated: 2026-07-13
关联Change:
  - CHG-RUOYI
---
# R25110302 - 登录日志操作系统字段区分前台/后台
## 任务描述
登录日志表中有个字段为"操作系统"，需更改该字段的内容为 `v2`（或 `admin`），以区分用户登录的是前台（v2 BI）还是后台（admin 管理端）。
## 背景
原登录日志记录的操作系统信息取自 UserAgent 解析的真实 OS 名称，无法直接区分用户是从 v2 前台还是 admin 后台登录，不利于审计与问题定位。
## 目标
将登录日志的"操作系统"字段统一标记为登录端标识（`v2` / `admin`），便于区分前台/后台登录来源。
## 设计方案
在登录日志异步写入工厂 `AsyncFactory` 中，将解析出的 `os` 直接赋值为固定标识 `v2`（表示 v2 前台登录）。后台 admin 端对应逻辑应同样处理（本 commit 仅覆盖当前登录入口）。
## 数据库设计
无数据库结构变更（仅写入值的语义变更，字段 `os` 已存在）。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
无前端逻辑变更。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/modify/manager/factory/AsyncFactory.java`（CHG-RUOYI）
- `recordLoginInfo` 构建登录日志对象处：`String os = userAgent.getOperatingSystem().getName();` 之后新增 `os = "v2";`，使登录日志操作系统字段固定为 `v2`。
## 实现记录
> 以下基于 `git show 5ef4a300`（commit message：`auto`，作者 dwq，2025-11-03）的真实改动：
- `AsyncFactory.java`：在获取客户端操作系统 `os` 后强制 `os="v2"`，覆盖 UserAgent 解析结果。
## 测试与验收
- 前台（v2）登录后查看登录日志：操作系统字段显示为 `v2`。
- 审计：可据此区分 v2 前台与 admin 后台登录来源（后台端若需区分应另行统一标记）。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-backend/src/main/java/io/dataease/modify/manager/factory/AsyncFactory.java`
