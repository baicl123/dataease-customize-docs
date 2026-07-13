---
需求编号: R260117001
任务名称: 导出超过1万行改为100万行阈值
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 功能拓展与增强
优先级: 5
登记人: 罗春
登记日期: 2026/1/17 13:40
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2026年1月22日
commit-id:
  - e5839ab8
  - 07881aeb
  - 7d6c7b60
updated: 2026-07-13
关联Change:
  - CHG-028
---
# R260117001 - 导出超过1万行改为100万行阈值
## 任务描述
现在的设置是当行数超过 1 万条时，则导出为 CSV 文件，暂时写死为设置为一百万行（即导出 CSV 的阈值从 1 万行提升到 100 万行）。
## 背景
导出中心在行数超过阈值时切换为 CSV 导出。原阈值 1 万行偏小，大数据量导出易被截断为 CSV；需求将阈值提升（写死）至 100 万行。
## 目标
将"超过阈值导出 CSV"的判定阈值由 1 万行提升至 100 万行。
## 设计方案
在导出逻辑（导出中心 `ExportCenterServer` / `ChartDataServer` 的 `sheetLimit` 或导出行数判定）中将阈值常量由 10000 调整为 1000000。
> ⚠️ **数据质量待核实**：CSV 登记的 commit `e5839ab8` / `07881aeb` / `7d6c7b60` 在代码仓库中均不存在（`git cat-file` 返回 Not a valid object name），无法 `git show` 核实真实改动文件与行号，以下内容基于源码现状与需求描述推断。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
（待核实）导出中心前端按后端返回的导出类型/提示展示，无独立阈值逻辑。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/visualization/server/DataVisualizationServer.java` 或导出中心服务（`ExportCenterServer`）中导出行数阈值常量（原 `10000` → `1000000`）。`ChartDataServer` 已有 `private final Long sheetLimit = 1000000L;`（导出分页上限），可作为同源阈值。
## 实现记录
> 无 commit 可核对，以下基于源码现状推断（待核实）：
- 导出 CSV 阈值常量由 1 万行调整为 100 万行（具体常量位置需以 `ExportCenterServer`/`DatasourceServer` 导出逻辑为准）。
- `ChartDataServer.sheetLimit = 1000000L` 表明导出分页上限已为 100 万级。
## 测试与验收
- 导出数据量在 1 万~100 万行之间：按原格式（非 CSV）导出。
- 超过 100 万行：切换为 CSV 导出。
- 回归：导出中心创建/下载/状态流转正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-backend/src/main/java/io/dataease/chart/server/ChartDataServer.java`（sheetLimit）
