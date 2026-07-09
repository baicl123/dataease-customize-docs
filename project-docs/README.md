# project-docs

DataEase 二次开发（定制开发）的工程文档库。需求驱动开发，清单自动生成，分析与决策可追溯。

本目录是专用代码仓 `dataease-customize-docs` 的主体，独立于 DataEase 源码仓库维护，便于随二开全生命周期演进。

## 目录结构

```
project-docs/
├── README.md                    # 本文件
├── CHANGE_LOG.md                # [自动生成] 已完成变更清单
├── TODO_LIST.md                 # [自动生成] 计划/进行中任务清单
├── requirements/                # 所有需求，每需求一个目录
│   └── R24102301/
│       ├── README.md            # 需求主文档（frontmatter + 背景/设计/实现/测试）
│       ├── api.md               # [可选] 接口设计
│       ├── db.sql               # [可选] 数据库 DDL/DML
│       ├── review.md            # [可选] 评审记录
│       └── images/              # [可选] 截图
├── architecture/                # 架构设计文档
├── adr/                         # 架构决策记录（ADR）
├── upgrade/                     # 版本升级记录
├── guides/                      # 开发/维护指南
└── scripts/
    └── gen_index.py             # 清单生成脚本
```

## 编号规则

需求ID 复用腾讯文档《数据查询系统-事项跟踪》`todo_20260709` sheet 的 A列需求ID，格式 `R + 8位数字`（如 `R24102301` = R + 24年10月23日 + 01序号）。目录名直接用此ID，不加额外前缀。

> 历史分析报告 `architecture/permission-analysis.md` 中的 `CHG-XXX` 为分析编号，保留作历史引用，对应映射见该报告附录。

## 需求文档规范

每个需求一个目录 `requirements/<ID>/`，至少包含 `README.md`。简单需求可只放 README.md；复杂需求按需补充 api.md / db.sql / review.md / images/。

### frontmatter（必填）

README.md 顶部 YAML frontmatter，字段如下：

| 字段 | 必填 | 说明 |
|------|------|------|
| `id` | 是 | 需求ID，如 `R24102301`，与目录名一致 |
| `title` | 是 | 简短标题（从任务描述提炼） |
| `status` | 是 | `已投产` / `计划中` / `开发中` / `SIT测试` / `UAT测试` / `忽略` |
| `system` | 是 | `BI` / `admin` / `历史数据查询` / `门户` / 空 |
| `module` | 是 | 功能模块（腾讯文档 C列），如 `DataEase` / `数据源` / `数据集` |
| `category` | 是 | 任务分类（腾讯文档 E列），如 `页面优化` / `bug` / `功能拓展与增强` |
| `priority` | 是 | 优先级 0-5（0最高） |
| `commits` | 否 | commit-id 列表（腾讯文档 R列），已完成需求填写 |
| `created` | 是 | 创建日期，从 id 推断（YYYY-MM-DD） |
| `updated` | 是 | 最后更新日期（YYYY-MM-DD） |

### 正文结构

```
# <ID> - <标题>
## 需求背景
## 设计方案
## 实现记录
## 测试与验收
## 参考资料
```

详见 `requirements/_template/README.md`。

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
