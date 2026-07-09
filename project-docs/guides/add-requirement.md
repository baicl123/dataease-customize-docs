# 新增需求文档指南

## 何时新建

当腾讯文档 `todo_20260709` 出现新的二开任务（BI/DataEase 相关），或开发过程中产生新的设计决策需要落档时，新建需求文档。

## 步骤

1. **确认需求ID**：从腾讯文档 A列获取（格式 `R + 8位数字`）。
2. **创建目录**：`project-docs/requirements/<ID>/`。
3. **复制模板**：从 `requirements/_template/README.md` 复制为 `requirements/<ID>/README.md`。
4. **填写 frontmatter**：参照 [project-docs/README.md](../README.md#frontmatter必填) 的字段说明。
5. **填写正文**：需求背景（腾讯文档任务描述 + 补充）、设计方案、实现记录、测试与验收、参考资料。
6. **可选补充**：按需新建 `api.md`（接口设计）、`db.sql`（数据库脚本）、`review.md`（评审记录）、`images/`（截图）。
7. **更新清单**：运行 `python3 project-docs/scripts/gen_index.py` 重新生成 CHANGE_LOG.md / TODO_LIST.md。
8. **提交**：git commit。

## 状态变更

需求进展时，只改 frontmatter 的 `status` 字段（如 `计划中` → `开发中` → `SIT测试` → `已投产`），然后重跑脚本。无需移动目录。

状态取值：`已投产` / `计划中` / `开发中` / `SIT测试` / `UAT测试` / `忽略`。

## 实现记录规范

- **源码是唯一真理**：实现记录须回溯到源码（文件:行号），不基于既有文档猜测。
- 标注侵入的核心类与行数，便于升级时评估冲突。
- commits 字段填写腾讯文档 R列的 commit-id。
