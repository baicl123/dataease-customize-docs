---
需求编号: R260204001
任务名称: Excel 数据源新增权限默认放开
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 罗春
登记日期: 2026/2/4 15:33
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id:
  - ded45905
投产日期: 2026年2月5日
updated: 2026-07-10
关联Change:
  - CHG-FE-001
---
# R260204001 - Excel 数据源新增权限默认放开
## 任务描述
Excel 数据源新增权限，直接设置为 `.*`（即不限制表）。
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
在数据源「行列权限 / 表权限」配置的提交逻辑（`authDrShare.vue` 的 `submitForm`）中，针对每个权限标签（`dynamicTags`）：判断当前数据源类型是否包含 `Excel`，若是则将 `includeTables` 直接置为 `.*`（匹配所有表），否则沿用用户填写的 `includeTables`。
这样 Excel 类型数据源在新增权限时无需手动填写表规则，默认对所有表生效，避免 Excel 数据源因表名规则不匹配而导致授权后无法访问。
涉及原版文件（侵入前端核心组件）：
- `core/core-frontend/src/components/modify/authDrShare.vue`
---
## 数据库设计
无数据库变更。
---
## API设计
无新增/变更接口，仅前端提交参数构造逻辑变化。详见 [api.md](api.md)。
---
## 前端设计
`authDrShare.vue` 的 `submitForm` 方法：构造 `sysAuthDrShares` 时，由原先直接取 `tag.value.includeTables`，改为：
```js
const includeTablesValue = currentDsType.value.includes('Excel') ? '.*' : tag.value.includeTables
```
其余字段（`excludeTables`、`authObjType`、`isPerm`、`authDetails`）保持原样。
---
## 后端设计
无后端代码变更。提交后端的权限数据结构中 `includeTables` 字段值因前端处理而变化（Excel 场景固定为 `.*`）。
---
## 实现记录
commit `ded45905`（主题：如果是 Excel 数据源新增权限，直接设置为 `.*`，作者 czl，2026-02-04）：
- `authDrShare.vue`：`submitForm` 中 `sysAuthDrShares` 映射函数改为对 Excel 类型 `includeTables` 强制设为 `.*`。
关键代码：
```js
const sysAuthDrShares = dynamicTags.value.map(tag => {
  const includeTablesValue = currentDsType.value.includes('Excel') ? '.*' : tag.value.includeTables
  return {
    [tag.type + 'Id']: tag.id,
    includeTables: includeTablesValue,
    excludeTables: tag.value.excludeTables,
    authObjType: tag.type,
    isPerm: tag.value.isPerm,
    authDetails: tag.value.authDetails
  }
});
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 罗春，测试状态 已完成，测试完成日期 2026/2/5 15:37。
- UAT（L6）：（待补充）
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-FE-001
---
