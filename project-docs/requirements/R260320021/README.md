---
需求编号: R260320021
任务名称: 关闭远程excel
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 业务需求变更
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/30 15:26
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id:
  - 2f24bfe3
投产日期: 2026年4月9日
updated: 2026-07-10
关联Change:
  - CHG-FE-007
---
# R260320021 - 关闭远程excel
## 任务描述
关闭「远程 Excel（ExcelRemote）」数据源类型，前端不再提供该数据源类型的创建入口。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
在数据源类型列表 `dsTypes`（`option.ts`）中移除 `ExcelRemote` 一项（原 `type: 'ExcelRemote', name: t('common.remote_excel'), catalog: 'LOCAL'`），使前端新建数据源时不再出现「远程 Excel」选项。
涉及原版文件：
- `core/core-frontend/src/views/visualized/data/datasource/form/option.ts`
---
## 数据库设计
无数据库变更（仅前端类型选项移除；既有 ExcelRemote 数据源记录仍可被后端识别，但新建入口关闭）。
---
## API设计
无新增/变更接口，仅前端类型枚举缩减。详见 [api.md](api.md)。
---
## 前端设计
`option.ts`：删除 `dsTypes` 中 `{ type: 'ExcelRemote', name: t('common.remote_excel'), catalog: 'LOCAL', extraParams: '' }` 一项。
---
## 后端设计
无后端代码变更。
---
## 实现记录
commit `2f24bfe3`（主题：关闭远程excel，作者 czl，2026-03-30）：
- `option.ts`：移除 ExcelRemote 数据源类型条目。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 董婉晴，测试状态 已完成。
- UAT（L6）：测试状态 已完成。
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-FE-007
---
