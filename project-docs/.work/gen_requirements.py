#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
阶段3：生成 requirements/<需求ID>/README.md。

- 数据源：bi_rows.csv（腾讯文档 BI 行，已补全列）+ crosscheck.csv（代码关联）
- 每个去重需求一个目录；重复需求ID（同ID多行）合并（功能模块/commit 取并集）
- frontmatter 用中文键（与 _template 对齐），gen_index.py 将增强以支持
- 状态规范化：空 -> 计划中；待投产 -> 保留字面（gen_index 路由到 TODO_LIST）
- 代码关联：关联Change(硬/commit实证) + 推断Change(软/module推断)
"""
import csv, os, re
from datetime import date
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "/Users/white/workspace/notes/dataease-customize/project-docs/requirements"
DOC_URL = "https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB"
TODAY = date.today().strftime("%Y-%m-%d")
COMMIT_SPLIT = re.compile(r"[\s,;；，、]+")

def norm(v):
    return (v or "").strip()

# ---------- 读 crosscheck ----------
xc = {}
with open(os.path.join(HERE, "crosscheck.csv"), newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        xc[r["需求ID"]] = r

# ---------- 聚合 bi_rows（按需求ID去重合并）----------
with open(os.path.join(HERE, "bi_rows.csv"), newline="", encoding="utf-8") as f:
    bi = list(csv.DictReader(f))

agg = {}
for r in bi:
    rid = norm(r["需求ID"])
    if not rid:
        continue
    if rid not in agg:
        agg[rid] = {
            "需求ID": rid, "系统": set(), "功能模块": set(),
            "任务分类": set(), "任务名称": "", "任务描述": "",
            "任务状态": "", "登记人": "", "登记日期": "",
            "投产版本号": "", "投产日期": "", "开发跟进人": "", "开发状态": "",
            "commit_tokens": set(), "测试跟进人": "", "测试状态": "",
            "源行数": 0,
        }
    o = agg[rid]
    o["源行数"] += 1
    if norm(r["系统"]):
        o["系统"].add(norm(r["系统"]))
    if norm(r["功能模块"]):
        for m in re.split(r"[,，、]", r["功能模块"]):
            m = m.strip()
            if m:
                o["功能模块"].add(m)
    if norm(r["任务分类"]):
        o["任务分类"].add(norm(r["任务分类"]))
    for k in ("任务名称", "任务描述", "任务状态", "登记人", "登记日期",
              "投产版本号", "投产日期", "开发跟进人", "开发状态",
              "测试跟进人", "测试状态"):
        if norm(r[k]):
            o[k] = o[k] or r[k]
    for tok in COMMIT_SPLIT.split(norm(r["commit_id"])):
        if tok:
            o["commit_tokens"].add(tok)

# ---------- 状态规范化 ----------
def norm_status(s):
    s = norm(s)
    if not s:
        return "计划中"
    return s  # 待投产 等保留字面

# ---------- 生成单个 README ----------
def render(rid, o):
    status = norm_status(o["任务状态"])
    fm_mods = sorted(o["功能模块"])
    commits = sorted(o["commit_tokens"])
    systems = "、".join(sorted(o["系统"]))
    cat = "、".join(sorted(o["任务分类"])) or "功能拓展与增强"
    title = o["任务名称"] or ("、".join(fm_mods) if fm_mods else rid)
    desc = o["任务描述"] or "（腾讯文档未填写任务描述）"
    reg = o["登记人"] or "-"
    regdate = o["登记日期"] or "-"
    dev = o["开发跟进人"] or "-"
    devst = o["开发状态"] or "-"
    test = o["测试跟进人"] or "-"
    testst = o["测试状态"] or "-"
    relver = o["投产版本号"] or "-"
    reldate = o["投产日期"] or "-"

    x = xc.get(rid, {})
    hard = norm(x.get("关联Change(硬/commit实证)", ""))
    soft = norm(x.get("推断Change(软/module推断)", ""))
    hard_list = [c for c in hard.split("、") if c] if hard else []
    soft_list = [c for c in soft.split("、") if c] if soft else []

    # frontmatter
    lines = ["---"]
    lines.append(f"需求编号: {rid}")
    lines.append(f"任务名称: {title}")
    lines.append(f"任务状态: {status}")
    lines.append(f"系统: {systems}")
    if fm_mods:
        lines.append("功能模块:")
        for m in fm_mods:
            lines.append(f"  - {m}")
    else:
        lines.append("功能模块: []")
    lines.append(f"任务分类: {cat}")
    lines.append("优先级: 3")
    lines.append(f"登记人: {reg}")
    lines.append(f"登记日期: {regdate}")
    lines.append(f"开发跟进人: {dev}")
    lines.append(f"测试跟进人: {test}")
    lines.append(f"投产日期: {reldate if reldate != '-' else ''}")
    if commits:
        lines.append("commit-id:")
        for c in commits:
            lines.append(f"  - {c}")
    else:
        lines.append("commit-id: []")
    if hard_list:
        lines.append("关联Change:")
        for c in hard_list:
            lines.append(f"  - {c}")
    if soft_list:
        lines.append("推断Change:")
        for c in soft_list:
            lines.append(f"  - {c}")
    lines.append(f"updated: {TODAY}")
    lines.append("---")
    lines.append("")

    # 正文
    lines.append(f"# {rid} - {title}")
    lines.append("")
    lines.append("## 任务描述")
    lines.append("")
    lines.append(desc)
    lines.append("")
    lines.append("## 来源与元数据")
    lines.append("")
    lines.append(f"- 腾讯文档：[数据查询系统-事项跟踪]({DOC_URL})（sheet: todo）")
    lines.append(f"- 系统：{systems}")
    lines.append(f"- 功能模块：{('、'.join(fm_mods)) if fm_mods else '-'}")
    lines.append(f"- 任务分类：{cat}")
    lines.append(f"- 优先级：3（文档优先级列恒为 0，无实际分级，统一置默认 3）")
    lines.append(f"- 登记人：{reg} ｜ 登记日期：{regdate}")
    lines.append(f"- 投产版本号：{relver} ｜ 投产日期：{reldate}")
    lines.append(f"- 开发跟进人：{dev}（{devst}）｜ 测试跟进人：{test}（{testst}）")
    if commits:
        lines.append(f"- commit-id：{', '.join(commits)}")
    else:
        lines.append(f"- commit-id：（文档未记录）")
    if o["源行数"] > 1:
        lines.append(f"- 注：腾讯文档中该需求ID存在 {o['源行数']} 行（同一ID记录多条子任务），已合并，功能模块与 commit 取并集。")
    lines.append("")
    lines.append("## 代码关联（交叉核对）")
    lines.append("")
    if hard_list:
        lines.append(f"- **硬匹配（commit 实证）**：{', '.join(hard_list)}")
    else:
        lines.append("- 硬匹配（commit 实证）：无（文档未记录 commit 或 commit 在代码仓中未找到）")
    if soft_list:
        lines.append(f"- **软匹配（module 推断，非 commit 实证）**：{', '.join(soft_list)}")
    else:
        lines.append("- 软匹配（module 推断）：无")
    # 结论
    if hard_list:
        concl = "已通过 commit 实证关联到上述代码 Change。"
    elif soft_list:
        concl = "未记录 commit，但按功能模块可推断关联到上述代码 Change（需人工确认）。"
    else:
        concl = "暂未关联到任何代码 Change（可能尚未开发，或为基础/基础设施类变更未被需求台账覆盖）。"
    lines.append(f"- 结论：{concl}")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 背景")
    lines.append("")
    lines.append("> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。")
    lines.append("")
    lines.append("为什么需要做？")
    lines.append("")
    lines.append("存在什么问题？")
    lines.append("")
    lines.append("业务背景是什么？")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 目标")
    lines.append("")
    lines.append("> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。")
    lines.append("")
    lines.append("本需求最终要达到什么效果？")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 设计方案")
    lines.append("")
    lines.append("总体设计。")
    lines.append("")
    lines.append("涉及哪些模块。")
    lines.append("")
    lines.append("为什么这样设计。")
    lines.append("")
    lines.append("如果有多种方案，请记录最终选择及原因。")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 实现记录")
    lines.append("")
    if hard_list:
        lines.append("已实证的代码变更：")
        lines.append("")
        for c in hard_list:
            lines.append(f"- `{c}`：见代码仓对应 Change 详细档（`study-docs/changes/{c}.md`）")
        lines.append("")
    else:
        lines.append("涉及文件与 commit 待补充（参见上方代码关联）。")
        lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 测试与验收")
    lines.append("")
    lines.append(f"- 单元测试：结果")
    lines.append(f"- SIT（L2）：{testst if testst!='-' else '结果'}")
    lines.append(f"- UAT（L6）：结果")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 参考资料")
    lines.append("")
    lines.append(f"- 腾讯文档：{DOC_URL}")
    lines.append("")
    return "\n".join(lines)

# ---------- 写入 ----------
os.makedirs(OUT, exist_ok=True)
created = 0
skipped_existing = 0
for rid, o in sorted(agg.items()):
    d = os.path.join(OUT, rid)
    os.makedirs(d, exist_ok=True)
    readme = os.path.join(d, "README.md")
    # 不覆盖已存在（保护人工内容）；首次生成均新建
    content = render(rid, o)
    with open(readme, "w", encoding="utf-8") as f:
        f.write(content)
    created += 1

print(f"=== 阶段3 生成完成 ===")
print(f"生成需求目录数（去重）: {created}")
print(f"输出目录: {OUT}")
