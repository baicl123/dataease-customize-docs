# AGENTS.md

> 本文档定义了 `project-docs` 的工作规范，适用于所有 AI Agent 以及开发人员。
>
> 本目录用于管理项目需求、设计文档、开发记录和架构资料，是整个项目文档的统一入口。

---

# 一、工作原则

## 1. README 是唯一事实来源（Single Source of Truth）

每个工作项（或称为任务、需求）必须拥有独立目录：

```text
requirements/
└── R260401012/
    ├── README.md
    ├── api.md
    ├── db.sql
    ├── review.md
    └── images/
```

其中：

- `README.md` 是该工作项的唯一事实来源（Single Source of Truth）。
- 所有需求背景、设计方案、开发过程、测试情况、发布记录、升级影响等均维护在 README.md 中。
- 不应将相同信息维护在多个地方。

---

## 2. 一个工作项一个目录

所有工作项统一放置于：

```text
requirements/
```

目录名称使用`需求ID`：

---

## 3. 不通过目录表示状态

工作项目录创建后不得移动。

状态应记录在 README.md 中，例如：

```yaml
任务状态: 计划中
```


---

# 二、文档规范

## README.md

README.md 模板见：`requirements/_template/README.md`

---

## API 文档

接口设计统一维护：

```text
api.md
```

至少包括：

- URL
- Method
- Request
- Response
- 权限要求
- 兼容性说明

---

## 数据库

数据库脚本统一放置：

```text
db.sql
```

要求：

- 保持可执行
- 包含必要注释
- 与 README 保持一致

---

## Review

Code Review 内容统一维护：

```text
review.md
```

包括：

- Review 时间
- Review 人
- Review 意见
- 修改记录

---

# 三、CHANGE_LOG 与 TODO_LIST

## CHANGE_LOG.md

CHANGE_LOG.md 仅维护：

- 需求ID
- 任务名称
- 任务状态
- 投产日期

详细内容应引用对应 README。

禁止在 CHANGE_LOG 中重复维护设计内容。

---

## TODO_LIST.md

TODO_LIST.md 仅维护：

- 需求ID
- 任务名称
- 任务状态
- 优先级
- 登记人
- 登记日期

详细信息来自对应 README。

---

# 六、DataEase 二次开发原则

本项目属于 DataEase 长期二次开发。

所有开发应遵循以下原则：

1. 优先扩展官方能力，而不是覆盖官方实现。
2. 优先新增，而不是删除官方逻辑。
3. 尽量降低官方升级冲突。
4. 保持代码风格与官方一致。
5. 优先最小修改原则（Minimal Change）。

如果必须修改官方源码，应在 README 中记录：

- 修改原因
- 修改位置
- 修改方式
- 升级风险
- 后续升级建议

---

# 七、Git 提交建议

提交信息建议包含工作项编号。

例如：

```text
chore：构建过程或辅助工具变动
ci：持续基础配置
feat：新功能
fix：bug修复
perf：性能优化
refactor：重构
style：代码格式调整
upgrade：版本升级
```

尽量保持：

一个工作项对应一组相关提交。

---

# 八、Agent 工作流程

## 准则

Interview me relentlessly about every aspect of this plan until we reach a shared understanding. Walk down each branch of the design tree, resolving dependencies between decisions one-by-one. For each question, provide your recommended answer.

Ask the questions one at a time, waiting for feedback on each question before continuing. Asking multiple questions at once is bewildering.

If a *fact* can be found by exploring the codebase, look it up rather than asking me. The *decisions*, though, are mine — put each one to me and wait for my answer.

Do not enact the plan until I confirm we have reached a shared understanding.

## 流程

开始开发前：

1. 阅读对应 README.md。
2. 理解需求背景。
3. 阅读已有设计文档（如存在）。
4. 检查当前状态。
5. 检查 Checklist。

开发过程中：

- 持续更新 README。
- 持续更新 Checklist。
- 保持进度准确。

开发完成：

- 更新 README。
- 更新相关文档。
- 更新 CHANGE_LOG（如已完成）。
- 更新 TODO_LIST（如状态发生变化）。

---

# 十、总体原则

Agent 在任何情况下都应遵循以下原则：

1. README 是唯一事实来源。
2. 一个工作项一个目录。
3. 不移动工作项目录。
4. 文档与代码同步更新。
5. 保持最小修改原则。
6. 优先保证官方升级兼容性。
7. 所有工作均应可追溯。
8. 不重复维护相同信息。
9. 优先保持项目结构一致性。