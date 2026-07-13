# R260305004 API 设计

> 修复权限管理弹窗按岗位搜索为空（commit `b0da1ec36`）

## 接口变更说明

本需求不新增或变更接口，仅修改权限管理弹窗「按岗位/部门名称搜索」的后端 SQL 条件。

## 受影响接口（既有）

权限管理弹窗的已授权列表查询（数据源权限 `SysAuthShare` 与数据行权限 `SysAuthDrShare` 两类），其 `dpName` 搜索条件在以下 Mapper 中补充了 `sp1.post_name` 匹配：

- `SysAuthDrShareMapper.xml`
- `SysAuthShareMapper.xml`

变更后 `dpName` 条件：

```sql
AND (sd.dept_name   like concat('%', #{query.dpName},'%')
  OR sp.post_name   like concat('%', #{query.dpName},'%')
  OR sp1.post_name  like concat('%', #{query.dpName},'%')   -- 新增：覆盖用户按岗位授权场景
  OR sdd.dept_name  like concat('%', #{query.dpName},'%')
  OR sddd.dept_name like concat('%', #{query.dpName},'%'))
```

`sp1` 为授权用户所关联岗位表别名，与部门岗位别名 `sp` 区分，使「已授权维度为用户、且用户按岗位授权」时也能被岗位名搜出。
