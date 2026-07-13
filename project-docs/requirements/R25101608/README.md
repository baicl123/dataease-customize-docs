---
需求编号: R25101608
任务名称: 点击复制时验证权限
任务状态: 已投产
系统: BI
功能模块:
  - 数据集
任务分类: 可用性优化
优先级: 3
登记人: 董婉晴
登记日期: 2025-10-16
开发跟进人: 董婉晴
测试跟进人: 刘兴娟
commit-id:
  - b7fc1318f
投产日期: 2026-01-22
updated: 2026-07-10
关联Change:
  - CHG-FE-005
---
# R25101608 - 点击复制时验证权限
## 任务描述
对数据集有查看权限，复制时先跳转页面，再提示不能复制，需要改为点击复制按钮的时候就提示没有权限。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25101608；登记人 董婉晴，登记日期 2025-10-16，投产日期 2026-01-22。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：数据集复制权限校验滞后——点击复制先进入页面再提示无权限，体验差，需前置到点击时。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：点击"复制"按钮即校验权限，无权限直接提示，不进入复制流程。）
---
## 设计方案
总体设计：前端在 `dataset/index.vue` 的 `operation('copy', ...)` 中增加**前置权限校验**，与 R25101106 的 rename 门控同源思路。校验不通过则提示并 `return`，不再进入复制/跳转流程。
涉及改动：
- `vertifyAuth('datasetCreate')` 校验创建权限，失败提示"没有复制权限"并 `return`。
- 增加 `barInfoApi(data.id, 'dataset')` 调用，若返回无 `id`（无管理/编辑权限）则提示"该目录没有管理或编辑权限不能复制"并 `return`（try/catch 异常也 `return`）。
涉及模块：数据集前端（`frontend-visualization`，`dataset/index.vue`）。
- 接口设计：无新增或变更接口。
- 涉及原版文件：`dataset/index.vue`
---
## 数据库设计
无数据库修改（纯前端权限门控）。
---
## API设计
复用既有接口（无新增）：
- `vertifyAuth('datasetCreate')`：前端权限判断（数据集创建权限）。
- `barInfoApi(id, 'dataset')`：查询目录/资源信息，用于判断是否有管理或编辑权限。
。 。
---
## 前端设计
页面变化：数据集列表"复制"按钮点击即做权限校验，无权限直接提示，不再先跳转再提示。
- `operation('copy', ...)`：先 `vertifyAuth('datasetCreate')`，再 `barInfoApi(data.id,'dataset')` 判权限，均不通过则 `ElMessage.error` 并 `return`。
权限控制：前置门控，复用既有 `vertifyAuth` 与 `barInfoApi`。
---
## 后端设计
无后端代码改动（复用既有权限/目录信息接口）。
---
## 实现记录
commit `b7fc1318f`（Author: dwq <2750792203@qq.com>，日期 2026-01-05，说明「点击复制时验证权限」）**已验证存在于代码仓**。
改动文件（1 个，+14/-4）：
- `core/core-frontend/src/views/visualized/data/dataset/index.vue`：`operation('copy', ...)` 增加前置权限校验。
关键代码：
```ts
if (cmd === 'copy') {
  const createFlag = vertifyAuth('datasetCreate')
  if (!createFlag) {
    ElMessage.error('没有复制权限')
    return
  }
  try {
    const barInfoResult = await barInfoApi(data.id, 'dataset')
    if (!barInfoResult || !barInfoResult['id']) {
      ElMessage.error('该目录没有管理或编辑权限不能复制')
      return
    }
  } catch (error) {
    return
  }
  // ... 后续复制流程
}
```
关联变更（已投产）：
- `dataset/index.vue` → **CHG-FE-005**（frontend-visualization · 数据集授权分享集成）→ 硬匹配（commit 实证）。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充；测试跟进人 刘兴娟）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
