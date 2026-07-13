---
需求编号: R260109004
任务名称: 授权弹窗已授权清单按授权时间倒序
任务状态: 已投产
系统: BI
功能模块: 若依,DataEase
任务分类: 可用性优化
优先级: 5
登记人: 罗春
登记日期: 2026/1/9 16:35
开发跟进人: 刘兴娟
commit-id:
  - dfb565875
投产日期: 2026年1月22日
updated: 2026-07-13
关联Change:
  - CHG-009
---
# 授权弹窗已授权清单按授权时间倒序
## 任务描述
检查所有授权弹窗的"已授权清单"，显示时需按授权时间倒序（最新授权在前）。
## 背景
授权弹窗的已授权用户/对象清单原按 `dept_id` 排序，顺序无意义。需改为按授权创建时间（`sa.create_ts`）倒序，便于查看最近授权。
## 目标
所有授权弹窗的已授权清单默认按授权时间倒序显示。
## 设计方案
`SysAuthShareMapper.xml` 已授权清单查询（`selectAllPermListByQuery` 等）的 `order by dept_id` 改为 `order by sa.create_ts desc`（两处统一）。
## 数据库设计
无（排序字段 `sa.create_ts` 为既有列）。
## API设计
无新增或变更接口（仅 SQL 排序调整）。
## 前端设计
- 授权弹窗（`shareComponent.vue` 等，CHG-SHARE-PANEL）已授权清单读取后端排序结果。
## 后端设计
- `core/core-backend/.../modify/.../SysAuthShareMapper.xml`（commit `dfb565875`，约 248/275 行）：两处 `order by dept_id` → `order by sa.create_ts desc`（CHG-009）。
## 实现记录
- commit `dfb565875`（数据集仪表板数据大屏已授权清单按倒序时间排序）：`SysAuthShareMapper.xml` +2/-2（两处排序字段修改）。
## 测试与验收
- 打开任一资源授权弹窗，已授权清单按授权时间倒序（最新在前）。
## Review记录
（无）
## 参考资料
- 后端：`core/core-backend/.../modify/.../SysAuthShareMapper.xml`（CHG-009）
