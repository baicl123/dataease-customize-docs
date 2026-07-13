---
需求编号: R25091001
任务名称: 用户表部门表等批量导入
任务状态: 已投产
系统: BI
功能模块: DataEase
任务分类: 定时任务
优先级: 5
登记人: 罗春
登记日期: 2025/9/10 0:00
开发跟进人: 
测试跟进人: 
commit-id: []
投产日期: 
updated: 2026-07-13
关联Change: []
---
## 任务描述
支持用户表、部门表等基础数据的批量导入（Excel 导入），便于大规模初始化/同步组织机构与用户。
## 背景
手动逐条录入用户/部门效率低，需批量导入能力。
## 目标
提供用户、部门等基础数据的 Excel 批量导入。
## 设计方案
沿用若依体系的标准 Excel 导入流程：下载模板 → 填写 → 上传解析 → 入库（含数据校验、去重、部门归属）。
## 数据库设计
未识别结构变更（数据写入 `sys_user`/`sys_dept` 等既有表）。
## API设计
数据质量待核实：推测复用若依用户/部门导入接口（`/system/user/importData` 等），非 DataEase 新增端点。
## 前端设计
数据质量待核实：在用户管理/部门管理页提供「导入」按钮，调用若依导入组件上传 Excel。
## 后端设计
- 源码线索（已核实）：`core/core-backend/src/main/java/io/dataease/datasource/manage/DatasourceSyncManage.java` 含 `import` 相关能力（注：该类偏数据源同步，用户/部门导入更可能在若依 `SysUser`/`SysDept` 服务，需进一步核实具体实现位置）。
- 推测后端提供 Excel 解析与批量入库逻辑，带字段校验。
## 实现记录
- 无 commit id（CSV 未登记），依据 CSV 描述推断，标注「数据质量待核实」。
- 关联 Change（推断）：CHG-RUOYI（用户/部门管理导入）。
- 注：CSV 投产日期为空，状态却为「已投产」，数据质量需核实。
## 测试与验收
- 下载模板、填写用户/部门数据后导入成功。
- 校验失败行有清晰提示，成功数据入库且部门归属正确。
## Review记录
## 参考资料
- 源码线索：`core/core-backend/src/main/java/io/dataease/datasource/manage/DatasourceSyncManage.java`（用户/部门导入具体实现待进一步定位）
