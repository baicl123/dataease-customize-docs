---
需求编号: R25101502
任务名称: 区分仪表板新建日志描述
任务状态: 已投产
系统: BI
功能模块: 仪表板
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2025/10/29 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-SHARE-PANEL
---
# 区分仪表板新建日志描述
## 任务描述
"空白新建""使用模板新建""新建文件夹"三种操作在日志中的描述都是"新建仪表板"，无法区分来源。
## 背景
原仪表板创建 `@Log` 的 `description` 固定为"新建仪表板"，不区分创建途径，审计时无法判断是空白/模板/文件夹。
## 目标
新建仪表板/文件夹的日志 `description` 区分创建途径（空白、模板、文件夹）。
## 设计方案
仪表板创建入口（`views/dashboard/index.vue` 的 `opt==='create'` 分支，及 `createType==='template'` 判定；`dvMainStore.createInit('dashboard', null, pid, ...)`）在记录 `@Log` 时按来源设置不同的 `description`（空白新建 / 模板新建 / 新建文件夹），使操作日志可区分。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `views/dashboard/index.vue`：创建分支区分 `createType`（blank/template）与"新建文件夹"，`@Log` description 随来源变化。
## 后端设计
- 仪表板创建接口 `@Log(title="仪表板", description=随来源)`。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与现有仪表板创建/@Log 体系核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：仪表板分享/创建 → CHG-SHARE-PANEL。
## 测试与验收
- 分别空白新建/模板新建/新建文件夹 → 操作日志 description 各不相同。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/dashboard/index.vue`（创建分支）、仪表板创建 `@Log`
