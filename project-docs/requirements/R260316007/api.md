# R260316007 API 设计

> 去除数据集字段描述长度限制（100字符）（commit `5be67628a`）

## 接口变更说明

本需求**未新增或变更**任何接口。仅在后端 `DatasetTableFieldManage.checkNameLength` 中注释掉 100 字符长度校验，字段描述不再被拦截。

### 受影响链路（无接口变化）

创建 / 保存数据集时，后端对字段名、字段描述调用 `checkNameLength` 做长度校验。本次将该方法内的 `if (name != null && name.length() > 100) { DEException.throwException(Translator.get("i18n_name_limit_100")); }` 整体注释掉，字段描述可超过 100 字符而不再报错。

> 注意：若字段描述列数据库类型长度仍受限，超长写入仍可能受底层字段类型约束（本提交未调整表结构）。

