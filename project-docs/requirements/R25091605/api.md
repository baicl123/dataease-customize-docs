# R25091605 API 设计

> 子目录授权页面展示上级目录所拥有人选（任务分类：功能拓展与增强，已投产）

## 接口变更说明

本需求**未新增或变更**任何接口。仅在数据源授权对话框中增加“上级目录所拥有人选”的展示：进入子目录授权时，回显其顶层目录/上级目录已授权的用户名单。

### 受影响链路（无接口变化）

- 授权对话框 `authDrShare.vue`（CHG-FE-001）：`topLevelResourceId`（约 2602 行）、`dataResourceId`（约 2600 行）用于定位当前节点的顶层/上级目录；`listAllUser`（约 1234 行）拉取授权用户名单并展示上级目录所拥有人选。
- 后端 `SysAuthDrShareServiceImpl`（CHG-010）：`selectAllPermList` 查询目录/数据源的完整授权清单，供前端回显上级目录人选。
- 授权接口 `authDrShare.js`（CHG-FE-002）未变更签名。

详见 [README.md](README.md)。
