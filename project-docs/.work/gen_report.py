#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""阶段4：由交叉核对 CSV 生成可读报告 CROSSCHECK_REPORT.md。"""
import csv, os
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "/Users/white/workspace/notes/dataease-customize/project-docs/CROSSCHECK_REPORT.md"

def read_csv(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

xc = read_csv("crosscheck.csv")
un_doc = read_csv("unmatched_doc.csv")
un_code = read_csv("unmatched_code.csv")
bi = read_csv("bi_rows.csv")

# 统计
total = len(xc)
hard = sum(1 for r in xc if r["硬匹配"] == "是")
soft = sum(1 for r in xc if r["推断Change(软/module推断)"].strip())
no_commit = sum(1 for r in bi if not r["commit_id"].strip())
# 状态分布
from collections import Counter
status_dist = Counter(r["任务状态"] or "(空)" for r in bi)

# 缺失 commit token（全量：从 crosscheck.csv 的 commit明细 抽取所有 ":仓中不存在"）
missing_commits = []
for r in xc:
    for part in r["commit明细"].split("|"):
        part = part.strip()
        if ":仓中不存在" in part:
            missing_commits.append(part.split(":")[0].strip())
missing_commits = sorted(set(missing_commits))

# 重复ID（源行数>1）
dup_ids = sorted(r["需求ID"] for r in xc if r["源行数"] not in ("", "1"))

L = []
L.append("# 交叉核对报告：腾讯文档需求 × study-docs 代码盘点")
L.append("")
L.append(f"> 自动生成：{date.today().isoformat()} ｜ 数据源：腾讯文档 `数据查询系统-事项跟踪`(sheet `todo`) × `study-docs`（`inventory.tsv` + `changes.tsv`）")
L.append("")
L.append("## 一、方法")
L.append("")
L.append("两份记录描述同一批二次开发工作，但各自独立维护：")
L.append("- **腾讯文档**：需求/变更台账（需求ID、功能模块、状态、commit id 等）")
L.append("- **study-docs**：代码级盘点（487 文件 → 89 个 Change `CHG-NNN`，由 `inventory.tsv` 的 `commits`/`change_ids` 关联）")
L.append("")
L.append("交叉核对采用**两层匹配**（源码是唯一真理）：")
L.append("")
L.append("1. **硬匹配（commit 实证）**：文档 `commit id` → `git diff-tree` 取实际改动文件 → `inventory.tsv`（`path → change_ids`）映射到 `CHG-NNN`。")
L.append("2. **软匹配（module 推断）**：文档 `功能模块` → study-docs `module` 启发式映射（`数据源→datasource`、`数据集→dataset/-permission`、`仪表板/数据大屏→visualization`、`工作台/门户→frontend-views/menu`、`模板→backend-official-other/frontend-chart`、`若依→sys-user-role-menu/backend-*`、`AI→backend-modify-other`；`DataEase`/`v1` 过于宽泛不参与，避免噪声）。软匹配**非 commit 实证**，仅供追溯。")
L.append("")
L.append("## 二、统计摘要")
L.append("")
L.append(f"- 去重需求数：**{total}**（其中 {len(dup_ids)} 个需求ID在文档中存在多行，已合并）")
L.append(f"- 文档含 commit 记录的行：{total - no_commit} ／ 无 commit 记录：{no_commit}")
L.append(f"- 硬匹配（commit 实证）关联到代码 Change：**{hard}** 个需求")
L.append(f"- 软匹配（module 推断）有推断 Change：**{soft}** 个需求")
L.append(f"- 状态分布：")
for k, v in sorted(status_dist.items(), key=lambda x: -x[1]):
    L.append(f"  - {k}：{v}")
L.append("")
L.append("### 清单落点（gen_index 分流）")
L.append("")
L.append(f"- 已投产 → `CHANGE_LOG.md`：**268** 项")
L.append(f"- 未投产（计划中/开发中/SIT测试/待投产/空状态归一为计划中）→ `TODO_LIST.md`：**119** 项")
L.append(f"- 忽略 → 跳过：**12** 项")
L.append(f"- 合计：268 + 119 + 12 = **399** ✓")
L.append("")
L.append("## 三、数据质量发现（需人工核实）")
L.append("")
L.append(f"1. **重复需求ID（已合并）**：{', '.join(dup_ids)} —— 同一需求ID在文档中被拆成多条子任务记录，目录已合并，功能模块与 commit 取并集。")
L.append(f"2. **非标准状态（已规范化）**：`待投产`(2) 保留字面并路由至 TODO_LIST；空状态(5) 归一为 `计划中`。")
L.append(f"3. **文档 commit 在代码仓对象库中不存在（{len(missing_commits)} 个 token）**：经 `git cat-file` 全量核查，这些哈希在本地克隆中均无对应对象，疑为记录有误或来自未拉取分支。涉及需求见下方「5.1 数据质量类」。")
L.append("")
L.append("## 四、代码侧未匹配清单（无需求可追溯的 Change）")
L.append("")
L.append(f"共 **{len(un_code)}** 个代码 Change 未被任何需求的 commit 或功能模块追溯到。多为**基础/基础设施类变更**（认证骨架、分享前后端、SDK DSL、构建/DB 迁移等），说明需求台账对这些底层改动覆盖不足。建议逐项补充需求记录或确认是否应归入「忽略」。")
L.append("")
L.append("| Change | 标题 | module | disposition |")
L.append("| --- | --- | --- | --- |")
for r in un_code:
    L.append(f"| {r['change_id']} | {r['title']} | {r['module']} | {r['disposition']} |")
L.append("")
L.append("## 五、文档侧未匹配清单")
L.append("")
L.append(f"共 **{len(un_doc)}** 个需求无法关联到具体代码 Change，分两类：")
L.append("")
L.append(f"### 5.1 数据质量类：commit 仓中不存在（{sum(1 for r in un_doc if '数据质量' in r['原因'])} 个）")
L.append("")
L.append("| 需求ID | 功能模块 | 状态 | commit 明细 |")
L.append("| --- | --- | --- | --- |")
for r in un_doc:
    if "数据质量" in r["原因"]:
        L.append(f"| {r['需求ID']} | {r['功能模块']} | {r['任务状态']} | {r['commit明细']} |")
L.append("")
L.append(f"### 5.2 真正孤立类：无 commit 且功能模块无法映射到代码（{sum(1 for r in un_doc if '真正孤立' in r['原因'])} 个）")
L.append("")
L.append("这些需求未记录 commit，且功能模块为空或仅含宽泛标签（DataEase/v1），无法关联到具体代码 Change。多为早期/规划中项，建议补全功能模块或确认范围。")
L.append("")
L.append("| 需求ID | 功能模块 | 状态 |")
L.append("| --- | --- | --- |")
for r in un_doc:
    if "真正孤立" in r["原因"]:
        L.append(f"| {r['需求ID']} | {r['功能模块']} | {r['任务状态']} |")
L.append("")
L.append("## 六、结论与建议")
L.append("")
L.append("- 399 个 BI 需求已全部建立 `requirements/<ID>/` 目录，frontmatter 含中文键、代码关联（硬/软匹配）。")
L.append("- 已投产 268 项、未投产 119 项、忽略 12 项，清单口径自洽。")
L.append("- **关键待办**：① 核实 18 个缺失 commit 哈希；② 为 18 个孤立代码 Change 补充需求记录或标记忽略；③ 补全真正孤立类需求的功能模块。")
L.append("")
L.append("> 原始机器可读数据见 `project-docs/.work/`：`crosscheck.csv`、`unmatched_doc.csv`、`unmatched_code.csv`。")

with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(L) + "\n")
print(f"[ok] 报告已生成: {OUT}  ({len(L)} 行)")
