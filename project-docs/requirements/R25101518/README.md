---
需求编号: R25101518
任务名称: 移动时权限不足提示应指向目标目录
任务状态: 已投产
系统: BI
功能模块: 仪表板
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/15 0:00
开发跟进人: 刘兴娟
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-SHARE-PANEL
  - CHG-009
---
# 移动时权限不足提示应指向目标目录
## 任务描述
将"编辑权限根目录"下的仪表板移动到"查看权限的根目录"下时，应提示"目标目录没有权限"，而不是提示"当前目录没有权限"。
## 背景
移动操作的权限校验与提示需准确指向"目标目录"：当用户对目标根目录仅有查看权限（不足以下挂子资源）时，应明确告知"目标目录没有权限"，而非笼统的"当前目录没有权限"，避免误导排查。
## 目标
移动目标目录权限不足时，提示准确指向目标目录。
## 设计方案
移动服务在落库前对"目标父节点"做权限校验（目标顶层 `getTopLevelResourceId` 的授权判定）；若目标不足，抛出/提示"目标目录没有权限"。前端展示该精确提示。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `operation(cmd==='move')` 捕获后端返回的精确错误信息并展示（区分"当前目录"与"目标目录"无权限）。
## 后端设计
- `SysAuthShareService.getTopLevelResourceId/isManager`（约 327–348 行）对目标父节点做顶层权限判定；移动校验失败时返回指向目标目录的提示（CHG-009）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与移动目标权限校验/提示逻辑核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：前端移动 → CHG-SHARE-PANEL；后端目标权限判定 → CHG-009。
## 测试与验收
- 将编辑根目录下的仪表板移动到仅"查看权限"的根目录；提示为"目标目录没有权限"，而非"当前目录没有权限"。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（operation: move）
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（getTopLevelResourceId / isManager）
