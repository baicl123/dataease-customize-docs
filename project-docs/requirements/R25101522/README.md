---
需求编号: R25101522
任务名称: 删除时管理员数量校验
任务状态: 已投产
系统: BI
功能模块:
  - 仪表板
任务分类: bug
优先级: 3
登记人: 罗春
登记日期: 2025-10-15
开发跟进人: 刘兴娟
测试跟进人: 罗春
commit-id:
  - 84c80fbb
投产日期: 2025-10-29
updated: 2026-07-10
关联Change:
  - CHG-009
---
# R25101522 - 删除时管理员数量校验
## 任务描述
删除时没有进行管理员数量的校验。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25101522；登记人 罗春，登记日期 2025-10-15，投产日期 2025-10-29。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 5 星（CSV 原始为 ☆☆☆☆☆，按模板归一为 3）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：删除资源分享/权限时未校验剩余管理员数量，可能误删全部管理员导致资源无管理员可用。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：删除权限分享前，若删除后该资源管理员数量将为 0，则拒绝删除并提示。）
---
## 设计方案
总体设计：在权限分享删除逻辑 `SysAuthShareService.remove` 中新增删除前管理员数量校验 `checkAdminCountBeforeDelete`，若删除后该资源管理员数量 ≤ 0 则抛出 `RuntimeException("不能删除所有管理员，至少需要保留一个管理员")`，阻断删除。
涉及模块：权限分享模块（`modify/service/impl/SysAuthShareService.java`）。
为什么这样设计：在数据库删除操作前做业务校验，防止资源因误删全部管理员而"无人管理"。
- 接口设计：见 [api.md](api.md)
- 涉及原版文件：`SysAuthShareService.java`（Service 实现层）
---
## 数据库设计
无表结构变更。复用既有权限表与 Mapper：
- `sysAuthShareMapper.countAdminsByResourceId(resourceId)`：统计资源当前管理员数量。
- `sysAuthShareMapper.deleteUserAuth(sysAuthShareRequest)`：执行删除。
- 权限详情判定 `getCurrentAuthDetails`（authDetails == 4 表示管理员）。
---
## API设计
- `POST /deleteUserAuth`（`SysAuthShareController.remove(@RequestBody SysAuthShareRequest)` → `sysAuthShareService.remove`）：权限分享删除接口。本需求在该接口内部新增删除前管理员数量校验。
详细接口见 [api.md](api.md)。
---
## 前端设计
页面变化：无前端代码改动（纯后端校验；删除被拒时由后端异常经全局异常处理返回提示）。
权限控制：无新增。
---
## 后端设计
修改：
- `SysAuthShareService.remove`：在 `deleteUserAuth` 前调用新增的 `checkAdminCountBeforeDelete(sysAuthShareRequest)`。
- 新增私有方法 `checkAdminCountBeforeDelete`：
  - 查询 `currentAdminCount = sysAuthShareMapper.countAdminsByResourceId(resourceId)`；为 0 直接返回（初始化态）。
  - 遍历待删除权限记录，按 `authObjType`（user/post/dept/role）构造查询，取 `getCurrentAuthDetails`，`==4`（管理员）则 `adminToDeleteCount++`。
  - 若 `currentAdminCount - adminToDeleteCount <= 0` 抛出 `RuntimeException("不能删除所有管理员，至少需要保留一个管理员")`。
> (3.4) 源码核实附记：相较改动前，`remove` 方法**移除了**对 `datasetRowPermissionsService.deleteRowPermissions(...)` 与 `datasetColumnPermissionsService.deleteColumnPermissions(...)` 的调用——即分享删除时不再联动清理行列权限（行为变更，需关注是否有意）。
权限校验：无新增；沿用既有鉴权。
事件：无新增。
---
## 实现记录
commit `84c80fbb`（Author: liuxingjuan，日期 2025-10-16，说明「仪表板删除添加管理员数量的检验」）**已验证存在于代码仓**。
改动文件（1 个，+58/-2）：
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthShareService.java`：
  - `remove` 方法体首行新增 `checkAdminCountBeforeDelete(sysAuthShareRequest);` 再执行 `deleteUserAuth`。
  - 新增 `private void checkAdminCountBeforeDelete(...)`：管理员数量校验逻辑（见后端设计）。
关键代码：
```java
public int remove(SysAuthShareRequest sysAuthShareRequest) {
    checkAdminCountBeforeDelete(sysAuthShareRequest);   // 新增
    int rows = sysAuthShareMapper.deleteUserAuth(sysAuthShareRequest);
    return rows;
}
```
关联变更（已投产）：
- `SysAuthShareService.java` → **CHG-009**（`sys-user-role-menu` · BI 资源分享 ACL）→ **硬匹配（commit 实证）**。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充；测试跟进人 罗春）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
