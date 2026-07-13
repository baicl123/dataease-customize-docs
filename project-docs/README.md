# project-docs

DataEase 二次开发（定制开发）的工程文档库。需求驱动开发，清单自动生成，分析与决策可追溯。


## 目录结构

```
project-docs/
├── README.md                    # 本文件
├── CHANGE_LOG.md                # [Agent自动生成和维护] 已完成变更清单
├── TODO_LIST.md                 # [Agent自动生成和维护] 计划/进行中任务清单
├── requirements/                # 所有需求，每需求一个目录
│   └── R24102301/               # 需求目录
│       ├── README.md            # 需求主文档（frontmatter + 背景/设计/实现/测试）
│       ├── api.md               # [可选] 接口设计
│       ├── db.sql               # [可选] 数据库 DDL/DML
│       ├── review.md            # [可选] 评审记录
│       └── images/              # [可选] 截图
├── architecture/                # 架构设计文档
├── upgrade/                     # 版本升级记录
├── guides/                      # 开发/维护指南
└── scripts/                     # [Agent自动生成和维护]
    └── gen_index.py             # 清单生成脚本
```

## 编号规则

需求ID 复用腾讯文档《数据查询系统-事项跟踪》`todo` sheet 的 A列需求ID，目录名直接用此ID，不加额外前缀。


## 需求文档规范

每个需求一个目录 `requirements/<需求ID>/`，至少包含 `README.md`。简单需求可只放 README.md；复杂需求按需补充 api.md / db.sql / review.md / images/。

文档格式详见 `requirements/_template/README.md`。

## 状态流转

清单由 `scripts/gen_index.py` 扫描 frontmatter 的 `status` 自动生成，严格互斥：

| status | 归属清单 |
|--------|----------|
| `已投产` | CHANGE_LOG.md |
| `计划中` / `开发中` / `SIT测试` / `UAT测试` | TODO_LIST.md |
| `忽略` | 不入清单 |

需求目录始终留在 `requirements/` 下，状态变更只需改 frontmatter 的 `status` 并重跑脚本，无需移动目录。

## 清单生成

```bash
python3 project-docs/scripts/gen_index.py
```

扫描 `requirements/*/README.md` 的 frontmatter，按 status 分流生成 `CHANGE_LOG.md` 和 `TODO_LIST.md`。两个清单文件由脚本自动生成，请勿手动编辑。

## 与腾讯文档的关系

腾讯文档《数据查询系统-事项跟踪》是任务跟踪的**只读权威源**，由专人维护。project-docs 从其读取导入需求（frontmatter + 任务描述），不回写。project-docs 侧的详细设计、实现记录、评审等内容由开发过程补充。

## 相关文档

- [新增需求文档指南](guides/add-requirement.md)
- [二开规范](guides/coding-conventions.md)
- [低侵入原则](guides/low-invasion.md)
- [权限改动分析](architecture/permission-analysis.md)
