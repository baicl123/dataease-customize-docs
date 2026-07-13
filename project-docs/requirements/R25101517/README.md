---
需求编号: R25101517
任务名称: 子文件夹数据集可更新
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/11/3 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年1月8日
updated: 2026-07-13
关联Change:
  - CHG-018
  - CHG-FE-005
---
# 子文件夹数据集可更新
## 任务描述
位于子文件夹下的数据集，执行"更新/同步数据"操作无效或报错。
## 背景
原更新逻辑在解析数据集所处目录（父文件夹链路）时，对"子文件夹内数据集"处理异常，导致无法定位或无法触发数据同步。
## 目标
无论数据集位于根目录还是任意层级子文件夹，均可正常更新/同步数据。
## 设计方案
数据集更新（`DatasetDataServer`/`DatasetTreeServer` 的同步接口）在解析资源位置时，统一通过 `isFatherFolder`/`getDatasetGroupInfoDTO` 获取完整父级链路，不再因层级深度而失败。前端更新按钮（`v-hasPerm` 控制）对子文件夹数据集同样可用，点击后走与根目录一致的更新流程。
## 数据库设计
无。
## API设计
无新增或变更接口。复用数据集同步/更新接口。
## 前端设计
- `dataset/index.vue`：更新入口对子文件夹数据集可用，调用既有更新方法。
## 后端设计
- `DatasetTreeServer`/`DatasetDataServer`：更新时按 `pid` 递归定位父级，支持任意层级子文件夹。
## 实现记录
- 无 commit 可 `git show`。据 CSV 描述与现有更新链路（`getDatasetGroupInfoDTO`/`isFatherFolder` 已支持父级解析）核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：DatasetTreeServer→CHG-018、dataset/index.vue→CHG-FE-005。
## 测试与验收
- 在子文件夹下的数据集点"更新" → 正常同步，不报错。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../dataset/server/DatasetTreeServer.java`、`DatasetDataServer.java`
