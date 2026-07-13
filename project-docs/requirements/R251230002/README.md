---
需求编号: R251230002
任务名称: 数据集自定义SQL运行无响应
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/12/30 17:37
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: []
投产日期: 2026年1月22日
updated: 2026-07-13
关联Change: []
---
# 数据集自定义SQL运行无响应
## 任务描述
数据集自定义 SQL 点击"运行"，没有反应也不报错（静默无响应）。
## 背景
数据集预览/自定义 SQL 执行的超时时间由系统参数 `basic.frontTimeOut` 控制，默认 60 秒。部分自定义 SQL（如大表全量、复杂关联）执行超过 60 秒时被前端超时中断，但前端未给出明确错误，表现为"点击运行没反应"。
## 目标
放宽前端 SQL 执行超时，使长耗时自定义 SQL 能正常跑出结果，避免静默失败。
## 设计方案
将系统参数 `basic.frontTimeOut`（对应 `XpackSettingConstants.Front_Time_Out`）的取值由默认的 60 秒调整为 600 秒。该参数经 `SysParameterServer.RequestTimeOut()` 读取后用于前端 SQL 执行超时控制。本修复为**配置/数据调整**（更新 `core_sys_setting` 表中 `pkey='basic.frontTimeOut'` 的 `pval` 为 600），无源码逻辑改动。
## 数据库设计
更新 `core_sys_setting` 配置行：
- `pkey = 'basic.frontTimeOut'`，`pval = '600'`（单位：秒）。
涉及表：`bi.core_sys_setting`（系统基础参数表）。
## API设计
无新增或变更接口。
## 前端设计
无源码改动。前端 SQL 执行超时读取后端 `RequestTimeOut()` 返回值（调整后由 60 变为 600），长查询不再被提前中断。
## 后端设计
- `io.dataease.system.server.SysParameterServer#RequestTimeOut()`：默认 `frontTimeOut = 60`，遍历 `queryBasicSetting()`，当 `pkey` 等于 `XpackSettingConstants.Front_Time_Out` 且 `pval` 非空时取 `Integer.parseInt(pval)`。调整 `core_sys_setting` 中该参数值即生效。
- 该参数在 `DataSourceInitStartListener` 启动时被 `sysParameterManage.groupList("basic.")` 加载并用于数据源相关定时任务/超时配置。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录 commit id）。据 CSV 备注："将 core_sys_setting 表的 basic.frontTimeOut 的参数值改为 600"。源码侧确认默认值为 60（`SysParameterServer.java:63`），并存在读取该参数的逻辑，与备注一致 → 标注"数据质量：配置调整，已与源码逻辑核对"。
- 关联 Change：无（纯配置/数据变更，无源码文件级改动）。
## 测试与验收
- 数据集自定义 SQL（长耗时）点击"运行"可在 600 秒内跑出结果，不再静默无响应。
- 系统参数 `basic.frontTimeOut` 值为 600。
## Review记录
（无）
## 参考资料
- CSV 备注：将 core_sys_setting 表的 basic.frontTimeOut 的参数值改为 600
- 源码：`core/core-backend/src/main/java/io/dataease/system/server/SysParameterServer.java`（`RequestTimeOut()`，默认 60）
- 配置表：`bi.core_sys_setting`
