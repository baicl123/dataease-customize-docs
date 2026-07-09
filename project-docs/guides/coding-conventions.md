# 二开规范

## 核心原则

- **源码是唯一真理**。可查阅知识库，但禁止基于既有文档猜测源码行为。知识库只是源码的结构化映射，永远以源码为准。发现不一致时，以源码为准并记录。
- **低侵入**。详见 [low-invasion.md](low-invasion.md)。目的是能不定期同步官方新版（如 v2.10.25）而不产生大冲突。

## 文档规范

- 每个需求一个目录，至少含 README.md（frontmatter + 正文）。
- frontmatter 字段必填项不得留空（system 为空时填空字符串）。
- 实现记录回溯到源码（文件:行号）。
- commits 与腾讯文档 R列保持一致。

## 提交规范

- 文档变更与代码变更可分开提交，commit message 清晰描述。
- 清单文件（CHANGE_LOG.md / TODO_LIST.md）由脚本生成，不要手动改后提交。

## 参考路径

- 原版代码（只读）：`~/workspace/code/references/dataease`
- 二开代码（只读）：`~/workspace/code/projects/v2`
  - `develop`：二开主分支
  - `baseline/v2.10.7`：原版基线
  - `dev-vs-v2.10.7`：develop + study-docs/study-tmp-docs
- 源码知识库（只读）：`~/workspace/notes/dataease-source-knowledge-base`
