---
需求编号: R25101720
任务名称: 删除仪表板成功提示英文修复
任务状态: 已投产
系统: BI
功能模块:
  - 仪表板
任务分类: 页面优化
优先级: 3
登记人: 罗春
登记日期: 2025-10-17
开发跟进人: 刘兴娟
测试跟进人: 
commit-id:
  - 09044855
投产日期: 2025-10-29
updated: 2026-07-10
关联Change:
  - CHG-FE-004
---
# R25101720 - 删除仪表板成功提示英文修复
## 任务描述
成功删除仪表板的时候为啥显示的提示是英文。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25101720；登记人 罗春，登记日期 2025-10-17，投产日期 2025-10-29。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 5 星（CSV 原始为 ☆☆☆☆☆，按模板归一为 3）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：删除仪表板成功后，提示文案 `delete_success` 在 i18n 中缺失中文映射，回退为英文 key，用户体验异常。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：删除成功后提示使用已存在的中文 i18n key `common.delete_success`，避免显示英文。）
---
## 设计方案
总体设计：在资源树 `DeResourceTree.vue` 的两处删除成功提示中，将 `t('delete_success')` 改为 `t('common.delete_success')`，复用全局已存在的中文"删除成功"文案，修复英文回退问题。
涉及模块：资源树公共组件（`DeResourceTree.vue`）。
为什么这样设计：仅替换 i18n key，零业务逻辑改动，依赖既有 `common.delete_success` 中文映射。
- 接口设计：无新增或变更接口。
- 涉及原版文件：`DeResourceTree.vue`（前端公共视图）
---
## 数据库设计
无数据库变更。
---
## API设计
无新增接口；改动仅影响前端 `ElMessage.success` 的 i18n key。
---
## 前端设计
页面变化：`DeResourceTree.vue` 删除成功提示文案 key 由 `delete_success` 修正为 `common.delete_success`（两处：仪表板/数据大屏删除分支）。
权限控制：无新增。
---
## 后端设计
无后端代码改动。
---
## 实现记录
commit `09044855`（Author: liuxingjuan，日期 2025-10-17，说明「修改成功删除仪表板提示」）**已验证存在于代码仓**。
改动文件（1 个，+2/-2）：
- `core/core-frontend/src/views/common/DeResourceTree.vue`：
  - `operation` 中两处删除成功回调：`ElMessage.success(t('delete_success'))` → `ElMessage.success(t('common.delete_success'))`。
关键代码：
```ts
deleteLogic(data.id, curCanvasType.value).then(() => {
  getTree()
  ElMessage.success(t('common.delete_success'))  // 原为 t('delete_success')
})
```
关联变更（已投产）：
- `DeResourceTree.vue` → **CHG-FE-004**（`frontend-views` · 资源树公共视图）→ **硬匹配（commit 实证）**。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
