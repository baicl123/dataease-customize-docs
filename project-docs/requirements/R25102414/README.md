---
需求编号: R25102414
任务名称: 单管理员时基础权限与删除只读
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 可用性优化
优先级: 5
登记人: 罗春
登记日期: 2025/10/24 17:03
开发跟进人: 刘兴娟
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id:
  - ec13b151
updated: 2026-07-13
关联Change:
  - CHG-FE-001
---
# R25102414 - 单管理员时基础权限与删除只读
## 任务描述
当资源只有一个管理员时，该管理员的基础权限和删除处只读（不可被自己降级或移除），避免出现"把自己权限删掉导致无人管理"的死锁。
## 背景
授权弹窗（`shareComponent.vue`）的权限下拉与删除按钮对所有管理员行都可用。若某资源仅 1 个管理员，该管理员可把自己的权限改为"查看"或删除自己，导致资源失去管理员、无法再管理授权。
## 目标
仅当管理员数量 `adminCount > 1` 时，才允许修改/删除管理员行的权限；单管理员场景禁用其权限下拉与删除按钮。
## 设计方案
在 `shareComponent.vue` 中新增 `adminCount` 响应式变量，`getList()` 计算管理员行数；权限下拉 `<el-select>` 与删除 `<el-button>` 绑定 `:disabled="scope.row.authDetails === '管理' && adminCount === 1"`。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
文件：`core/core-frontend/src/components/modify/shareComponent.vue`（CHG-FE-001）
- 第 58 行附近：权限列 `<el-select>` 增加 `:disabled="scope.row.authDetails === '管理' && adminCount === 1"`。
- 第 90 行附近：删除按钮 `<el-button>` 增加相同 `:disabled` 绑定。
- 第 787 行附近：新增 `const adminCount = ref(0)`。
- `getList()` 两处分支（顶层资源 / 覆盖合并后）`nextTick` 内计算 `adminCount = rows.filter(item => item.authDetails === '管理').length`。
## 后端设计
无后端逻辑变更。
## 实现记录
> 以下基于 `git show ec13b151`（commit message：`数据集仪表板数据大屏当资源只有一个管理员时，该管理员的基础权限和删除处只读`，作者 liuxingjuan，2025-10-28）的真实改动：
- `shareComponent.vue`：
  - 权限下拉新增 `:disabled`：`@change="changeAuth(scope.row)" :disabled="scope.row.authDetails === '管理' && adminCount === 1"`。
  - 删除按钮新增 `:disabled="scope.row.authDetails === '管理' && adminCount === 1"`。
  - 新增 `adminCount` 变量并在 `getList()` 两个分支中统计管理员数量。
## 测试与验收
- 资源仅 1 个管理员：该管理员行的权限下拉与删除按钮为禁用态，无法自我降级/移除。
- 资源有 ≥2 个管理员：任一管理员行的权限修改/删除均可用。
- 回归：数据集/仪表板/数据大屏授权弹窗交互不受影响。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-frontend/src/components/modify/shareComponent.vue`
