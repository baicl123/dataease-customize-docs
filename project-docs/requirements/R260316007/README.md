---
需求编号: R260316007
任务名称: 去除数据集字段描述长度限制（100字符）
任务状态: 已投产
系统: BI
功能模块:
  - 数据集
任务分类: bug
优先级: 5
登记人: 刘兴娟
登记日期: 2026/3/16 15:06
开发跟进人: 刘兴娟
测试跟进人: 罗春
commit-id:
  - 5be67628a
投产日期: 2026年4月9日
updated: 2026-07-10
关联Change:
  - CHG-017
---
# R260316007 - 去除数据集字段描述长度限制（100字符）
## 任务描述
创建数据集、保存数据集时，数据集字段描述超过 100 字符会报错。需求：放开该长度限制，允许字段描述超过 100 字符。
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
字段描述长度限制由 `DatasetTableFieldManage.checkNameLength` 中的硬编码 `if (name != null && name.length() > 100)` 触发，超限时抛出 `i18n_name_limit_100` 异常。将该校验整体注释掉，字段描述不再受 100 字符限制。
涉及原版文件（侵入数据集字段管理核心类）：
- `core/core-backend/src/main/java/io/dataease/dataset/manage/DatasetTableFieldManage.java`
---
## 数据库设计
无数据库变更（仅去掉长度校验，字段描述列本身长度不变；若需支持超长描述需另行评估字段类型）。
---
## API设计
无新增/变更接口，仅内部长度校验逻辑移除。详见 [api.md](api.md)。
---
## 前端设计
无前端代码变更。
---
## 后端设计
- `DatasetTableFieldManage.checkNameLength(String name)`：原 100 字符长度校验 `if (name != null && name.length() > 100) { DEException.throwException(...) }` 整体注释掉，方法变为空实现（不再拦截）。
---
## 实现记录
commit `5be67628a`（主题：去除长度限制，作者 czl，2026-03-17）：
- `DatasetTableFieldManage.java`：`checkNameLength` 内长度校验三行注释掉。
关键代码（改动后）：
```java
private void checkNameLength(String name) {
//        if (name != null && name.length() > 100) {
//            DEException.throwException(Translator.get("i18n_name_limit_100"));
//        }
}
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 罗春，测试状态 已完成，测试完成日期 2026/3/18 15:29。
- UAT（L6）：测试状态 已完成。
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-017
---
