---
需求编号: R25101519
任务名称: 编辑根目录间移动不应误报无权限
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
# 编辑根目录间移动不应误报无权限
## 任务描述
将"编辑权限根目录"下的仪表板移动到"编辑权限的根目录"下时，错误显示"没有权限"（实则应允许）。
## 背景
同 R25101518 的对称场景：两个根目录用户均有编辑权限，移动应被允许。若移动校验未正确按"目标根目录顶层"判定编辑权限，会误报无权限，阻断正常维护。
## 目标
在两个均具备编辑权限的根目录之间移动仪表板时，操作成功、不误报无权限。
## 设计方案
移动服务以目标父节点的顶层 `getTopLevelResourceId` 做编辑权限（authType=3）判定；目标具备编辑权限即放行，避免误报。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `operation(cmd==='move')` 正常提交并在成功时刷新树。
## 后端设计
- `SysAuthShareService.isManager/getTopLevelResourceId`（约 327–348 行）对目标顶层做 `selectAuth(..., 3)` 判定；具备则放行（CHG-009）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与移动目标编辑权限判定逻辑核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：前端移动 → CHG-SHARE-PANEL；后端目标权限判定 → CHG-009。
## 测试与验收
- 将编辑根目录 A 下的仪表板移动到另一编辑根目录 B；操作成功，树刷新且位置正确。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（isManager / getTopLevelResourceId）
