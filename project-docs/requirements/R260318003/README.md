---
需求编号: R260318003
任务名称: 文件夹下数据源授权后岗位/角色不显示
任务状态: 已投产
系统: BI
功能模块: 若依,DataEase
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2026/3/18 10:12
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年3月19日
updated: 2026-07-13
关联Change:
  - CHG-009
---
# 文件夹下数据源授权后岗位/角色不显示
## 任务描述
文件夹下的数据源，在授权界面给数据源设置完表/列权限后，该用户的"岗位"不显示，"角色"一直不显示。
## 背景
授权/权限清单查询（`SysAuthShareMapper.xml`）在展示授权对象时，对"岗位（post）/角色（role）"的字段回填（如 `post_id`/`post_name`、角色关联 `sp1`）存在问题，设置表/列权限后岗位不显示、角色持续不显示。与 R260401006（创建人岗位不显示，SysAuthShareMapper `post_id`/`post_name` CASE + `sp1` 关联）同源。
## 目标
文件夹下数据源授权后，授权清单中正确显示该用户的岗位与角色。
## 设计方案
`SysAuthShareMapper.xml` 授权/权限清单查询（`selectAllPermListByQuery` 等）修正岗位/角色字段回填：以 `CASE` 处理 `post_id`/`post_name`，并通过 `sys_user_post sp1` 关联补齐岗位/角色信息（CHG-009，与 R260401006 同构）。
## 数据库设计
无（查询字段/关联修正）。
## API设计
无新增或变更接口。
## 前端设计
- 授权清单按后端返回的岗位/角色字段渲染（CHG-FE-001/CHG-SHARE-PANEL 体系）。
## 后端设计
- `SysAuthShareMapper.xml` 岗位/角色字段回填修正（`sp1` 关联 + CASE），CHG-009。
## 实现记录
- CSV 记录的 commit `d8cfc8e3` 在当前仓库不存在（`git cat-file` 返回 unknown revision）→ 无法 `git show` 验证，据 CSV 描述与 `SysAuthShareMapper` 岗位/角色回填逻辑（关联 R260401006）核对 → 标注"数据质量待核实"。
- CHG 关联：后端授权查询 → CHG-009。
## 测试与验收
- 对文件夹下数据源设置表/列权限后，授权清单正确显示对应用户的岗位与角色。
## Review记录
（无）
## 参考资料
- 后端：`core/core-backend/.../modify/.../SysAuthShareMapper.xml`（CHG-009，关联 R260401006）
