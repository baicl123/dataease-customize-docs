---
需求编号: R25101704
任务名称: 仪表板复制失败后可重新选择目标文件夹
任务状态: 已投产
系统: BI
功能模块:
  - 仪表板
任务分类: bug
优先级: 3
登记人: 罗春
登记日期: 2025-10-17
开发跟进人: 刘兴娟
测试跟进人: 董婉晴
commit-id:
  - 5e122c46
投产日期: 2025-10-29
updated: 2026-07-10
关联Change:
  - CHG-FE-011
---
# R25101704 - 仪表板复制失败后可重新选择目标文件夹
## 任务描述
第一次点击保存，选择复制到只有查看权限的文件夹，提示报错没有权限（正常）；出现上述提示后，再点击保存，没有出现选择文件夹的弹窗，直接提示报错，就有问题。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25101704；登记人 罗春，登记日期 2025-10-17，投产日期 2025-10-29。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 5 星（CSV 原始为 ☆☆☆☆☆，按模板归一为 3）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：仪表板复制到无权限目标文件夹失败后，画布状态被置为 `ready`，导致再次保存时不再弹出文件夹选择框，用户被卡死在报错态。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：复制/保存失败时，画布状态应回退到可重新选择目标文件夹的状态，允许用户重新操作。）
---
## 设计方案
总体设计：修复仪表板保存（复制）流程中的状态机。原逻辑在 `updateDvInfoCall` 中无条件将 `dvInfo.dataState` 置为 `ready`，导致失败后状态不可恢复；改为仅当 `newId` 存在（即真正创建成功）时才置 `ready`。同时在 `canvasSave` 的异常分支中将 `dataState` 重置为 `prepare`，使再次保存能重新触发文件夹选择。
涉及模块：仪表板状态管理（`dvMain.ts`）与画布保存工具（`canvasUtils.ts`）。
为什么这样设计：最小化改动，仅在成功/失败两个关键节点修正状态，不引入新状态枚举。
- 接口设计：无新增或变更接口。
- 涉及原版文件：`dvMain.ts`（Pinia store）、`canvasUtils.ts`（工具函数）
---
## 数据库设计
无数据库变更。
---
## API设计
无新增接口；复用既有保存/复制接口。。
---
## 前端设计
页面变化：无可见 UI 变化；修复交互状态流转。
权限控制：无新增；目标文件夹权限校验仍由后端/现有逻辑拦截。
逻辑修复：
- 复制失败 → 再次保存应重新弹出选择目标文件夹弹窗（不再直接报错）。
---
## 后端设计
无后端代码改动（纯前端状态机修复）。
---
## 实现记录
commit `5e122c46`（Author: liuxingjuan，日期 2025-10-24，说明「仪表板复制失败点击保存能够重新选择目标文件夹」）**已验证存在于代码仓**。
改动文件（2 个，+8/-1）：
- `core/core-frontend/src/store/modules/data-visualization/dvMain.ts`：
  - `updateDvInfoCall(status, newId?, contentId?)`：将 `this.dvInfo.dataState = 'ready'` 改为仅在 `if (newId)` 内执行，非新建成功不改变状态。
- `core/core-frontend/src/utils/canvasUtils.ts`：
  - `canvasSave(callBack)`：在 `.then(...).catch(error => {...})` 异常分支中，`dvMainStore.dvInfo.dataState = 'prepare'`，使失败后状态可恢复。
关键代码：
```ts
// dvMain.ts
updateDvInfoCall(status = 1, newId?, contentId?) {
  if (this.dvInfo) {
    if (newId) {
      this.dvInfo.dataState = 'ready'
    }
    this.dvInfo.optType = null
    if (newId) { this.dvInfo.id = newId; ... }
  }
}
```
```ts
// canvasUtils.ts
}).catch(error => {
  console.error('保存失败:', error)
  if (dvMainStore.dvInfo) {
    dvMainStore.dvInfo.dataState = 'prepare'
  }
})
```
关联变更（已投产）：
- `dvMain.ts` → **CHG-FE-011**（`frontend-store` · 仪表板状态管理）→ **硬匹配（commit 实证）**。
- `canvasUtils.ts` → **CHG-FE-011**（`frontend-utils` · 画布工具）→ **硬匹配（commit 实证）**。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充；测试跟进人 董婉晴）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
