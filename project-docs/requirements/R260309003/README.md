---
需求编号: R260309003
任务名称: Excel 替换强校验且无法改名
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 业务需求变更
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/10 14:47
开发跟进人: 陈泽林
测试跟进人: 董婉晴
投产日期: 2026年4月9日
commit-id:
  - 1c21595e
updated: 2026-07-13
关联Change:
  - CHG-021
  - CHG-020
---
# R260309003 - Excel 替换强校验且无法改名
## 任务描述
替换 Excel 数据源时候会进行强校验，且无法改名称，必须要 sheet 与字段名一致（表单名、列名、表单数量、列字段数完全一致）。
## 背景
Excel 替换场景需要对表结构做强一致性校验，避免替换后字段错位；同时替换不允许改名（保持数据源名称稳定）。与 R260312002（commit `57640f6d`，已投产）同源实现：替换走强校验、不再改表结构、预览与保存共用校验（`normalizeExcelFileDataByEditType`）。
## 目标
替换模式：表名/字段名/数量强一致校验，且名称不可修改。
> ⚠️ **数据质量待核实**：CSV 登记的 commit `1c21595e` 在代码仓库中不存在（`git cat-file` 返回 Not a valid object name），无法 `git show` 核实；以下基于与 R260312002 同源实现及源码现状推断。
## 数据库设计
无数据库结构变更。
## API设计
与 R260312002 一致：`ChunkUploadServer.preview` 增加可选 `editType` 参数；`DatasourceServer` 增加 `normalizeExcelFileDataByEditType`。
## 前端设计
替换（`replace`）模式下表单名/列名输入框置为只读或强校验，名称不可编辑。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021）、`ChunkUploadServer.java`（CHG-021）
- `replace` 分支：`validateExcelTableNames` 强校验表名/字段名/数量；`extractExcelData(..., "all_scope")` 抽取数据；名称沿用原数据源、不可改。
- `normalizeExcelFileDataByEditType` 统一预览/保存校验（详见 R260312002）。
## 实现记录
> 无 commit 可核对，以下基于与 R260312002 同源实现推断（待核实）：
- 替换模式以 `editType=replace` 进入强校验路径，校验表名/字段名/数量一致，名称保持不变。
## 测试与验收
- 替换时 sheet/字段名不一致：校验拦截。
- 替换时尝试改名：不可改（沿用原名称）。
- 详见 R260312002 的验收项。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 关联需求：R260312002（同批替换强校验实现）
- 源码：`core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`
