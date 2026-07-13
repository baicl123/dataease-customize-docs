---
需求编号: R25101501
任务名称: 数据集访问失败提示准确
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/11/3 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年1月8日
updated: 2026-07-13
关联Change:
  - CHG-018
  - CHG-FE-005
---
# 数据集访问失败提示准确
## 任务描述
访问数据集失败时，提示信息与实际原因/操作不匹配（如权限问题提示成其它错误），误导排查。
## 背景
原访问失败统一抛出笼统错误，未区分"无权限""数据集不存在""数据源异常"等场景，提示与实际不符。
## 目标
访问失败时给出与真实原因一致的提示（权限不足 / 资源不存在 / 数据源异常等）。
## 设计方案
数据集访问（`getDatasetGroupInfoDTO` / 预览）在捕获异常时按类型区分：`@RequireAuth` 拦截抛出"没有查看/导出权限"（`message` 由注解声明，如 DatasetTreeServer 导出 `message="没有导出权限"`）；资源不存在返回明确提示；数据源异常透出原始信息。前端 `try/catch` 按异常类型展示对应提示，不再一刀切。
## 数据库设计
无。
## API设计
无新增或变更接口。（`@RequireAuth` 的 `message` 属声明式校验提示。）
## 前端设计
- `dataset/index.vue`：访问/预览异常按类型展示提示（`getAuth`/`share` 等已有"没有管理/编辑权限"分支）。
## 后端设计
- `DatasetTreeServer` 等方法 `@RequireAuth(message=...)` 声明权限提示；访问逻辑区分异常类型。
## 实现记录
- 无 commit 可 `git show`。据 CSV 描述与现有 `@RequireAuth`/`getAuth` 提示体系核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：DatasetTreeServer→CHG-018、dataset/index.vue→CHG-FE-005。
## 测试与验收
- 无权限访问 → 提示"没有查看/导出权限"；资源不存在 → 对应提示；数据源异常 → 透出原始错误。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../dataset/server/DatasetTreeServer.java`（`@RequireAuth`）、`dataset/index.vue`
