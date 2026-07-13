#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
阶段2：交叉核对腾讯文档需求 与 study-docs 代码盘点。

两层匹配（源码是唯一真理）：
  [硬匹配] 文档 commit id -> git diff-tree 取实际改动文件 -> inventory.tsv(path->change_ids) -> CHG-NNN
  [软匹配] 文档 功能模块 -> study-docs module 启发式映射（明确标注为"推断"，非 commit 实证）

产出：
  crosscheck.csv            需求级交叉核对
  unmatched_doc.csv         文档侧未匹配清单（真正无法关联代码的，或 commit 数据质量问题）
  unmatched_code.csv        代码侧未匹配清单（无需求可追溯的 Change）
  stdout                    统计
"""
import csv, os, re, subprocess
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = "/Users/white/workspace/code/projects/v2/study-docs"
REPO = "/Users/white/workspace/code/projects/v2"  # 实际代码仓（含 .git）

# 文档 功能模块 -> study-docs module 启发式映射（保守；DataEase/v1 太宽泛不参与软匹配）
FUNC_MODULE_MAP = {
    "数据源": ["datasource"],
    "数据集": ["dataset", "dataset-permission"],
    "仪表板": ["visualization", "frontend-visualization"],
    "数据大屏": ["visualization", "frontend-visualization"],
    "工作台": ["frontend-views", "menu"],
    "门户": ["frontend-views", "menu"],
    "模板": ["backend-official-other", "frontend-chart"],
    "若依": ["sys-user-role-menu", "backend-modify-other", "backend-utils"],
    "AI": ["backend-modify-other"],
}
COMMIT_SPLIT = re.compile(r"[\s,;；，、]+")

def norm(v):
    return (v or "").strip()

# ---------- 1. 读取文档 BI 行，去重合并 ----------
with open(os.path.join(HERE, "bi_rows.csv"), newline="", encoding="utf-8") as f:
    bi = list(csv.DictReader(f))

req = {}
for r in bi:
    rid = norm(r["需求ID"])
    if not rid:
        continue
    if rid not in req:
        req[rid] = {
            "需求ID": rid, "系统": norm(r["系统"]), "功能模块": set(),
            "任务名称": norm(r["任务名称"]), "任务状态": norm(r["任务状态"]),
            "投产日期": norm(r["投产日期"]), "commit_tokens": set(),
            "登记人": norm(r["登记人"]), "测试状态": norm(r["测试状态"]),
            "开发跟进人": norm(r["开发跟进人"]), "源行数": 0,
        }
    o = req[rid]
    o["源行数"] += 1
    if norm(r["功能模块"]):
        for m in re.split(r"[,，、]", r["功能模块"]):
            m = m.strip()
            if m:
                o["功能模块"].add(m)
    for k in ("任务名称", "任务状态", "投产日期", "登记人", "测试状态", "开发跟进人"):
        if norm(r[k]):
            o[k] = o[k] or r[k]
    raw = norm(r["commit_id"])
    for tok in COMMIT_SPLIT.split(raw):
        if tok:
            o["commit_tokens"].add(tok)

# ---------- 2. inventory.tsv: path -> change_ids ----------
inv_path_cids = {}
all_change_ids = set()
with open(os.path.join(STUDY, "inventory.tsv"), newline="", encoding="utf-8") as f:
    inv = list(csv.DictReader(f, delimiter="\t"))
for row in inv:
    p = norm(row.get("path", ""))
    cids = set(x for x in (row.get("change_ids", "") or "").split(";") if x)
    if p:
        inv_path_cids.setdefault(p, set()).update(cids)
    all_change_ids.update(cids)

# changes.tsv 元数据
chg_meta = {}
with open(os.path.join(STUDY, "changes.tsv"), newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        chg_meta[r["change_id"]] = (r["title"], r["module"], r["disposition"])

# ---------- 3. 硬匹配：每个文档 commit -> git 取文件 -> change_ids ----------
def git(*args):
    try:
        out = subprocess.run(["git"] + list(args), cwd=REPO,
                             capture_output=True, text=True, timeout=30)
        return out.returncode == 0, out.stdout
    except Exception as e:
        return False, str(e)

commit_to_cids = {}
commit_to_files = {}
commit_missing = []
for tok in sorted({t for o in req.values() for t in o["commit_tokens"]}):
    ok, out = git("rev-parse", "--verify", f"{tok}^{{commit}}")
    if not ok:
        commit_missing.append(tok)
        continue
    full = out.strip()
    ok2, files_out = git("diff-tree", "--no-commit-id", "--name-only", "-r", full)
    files = [ln.strip() for ln in files_out.splitlines() if ln.strip()] if ok2 else []
    commit_to_files[tok] = files
    cids = set()
    for p in files:
        cids.update(inv_path_cids.get(p, set()))
    commit_to_cids[tok] = cids

# ---------- 4. 软匹配：module 索引 ----------
module_to_cids = defaultdict(set)
for cid, (_, mod, _) in chg_meta.items():
    module_to_cids[mod].add(cid)

def inferred_modules(func_set):
    mods = set()
    for fm in func_set:
        for m in FUNC_MODULE_MAP.get(fm, []):
            mods.add(m)
    return mods

# 每个需求的推断 module 集合
req_inferred = {rid: inferred_modules(o["功能模块"]) for rid, o in req.items()}
# 被任一需求推断覆盖的 Change（软匹配）
soft_reached = set()
for mods in req_inferred.values():
    for m in mods:
        soft_reached.update(module_to_cids.get(m, set()))

# ---------- 5. 需求级交叉核对 ----------
cross_rows = []
doc_unmatched = []
reached_cids = set()
for rid, o in req.items():
    toks = sorted(o["commit_tokens"])
    cids_here = set()
    tok_detail = []
    for t in toks:
        if t in commit_missing:
            tok_detail.append(f"{t}:仓中不存在")
            continue
        c = commit_to_cids.get(t, set())
        tok_detail.append(f"{t}:{','.join(sorted(c)) if c else '无Change'}")
        cids_here.update(c)
    reached_cids.update(cids_here)
    hard_matched = len(cids_here) > 0
    inf_mod = sorted(o["功能模块"])
    inf_cids = sorted({c for m in req_inferred[rid] for c in module_to_cids.get(m, set())})
    cross_rows.append({
        "需求ID": rid, "系统": o["系统"],
        "功能模块": "、".join(sorted(o["功能模块"])),
        "任务状态": o["任务状态"] or "(空)", "投产日期": o["投产日期"],
        "commit数": len(toks),
        "关联Change(硬/commit实证)": "、".join(sorted(cids_here)),
        "推断Change(软/module推断)": "、".join(inf_cids),
        "硬匹配": "是" if hard_matched else "否",
        "commit明细": " | ".join(tok_detail),
        "源行数": o["源行数"],
    })
    # 文档侧未匹配判定：
    #  - 有 commit 但仓中不存在（数据质量）
    #  - 无 commit 且无法推断到任何 Change（真正孤立）
    if toks and all(t in commit_missing for t in toks):
        reason = "commit仓中不存在(数据质量)"
        doc_unmatched.append({"需求ID": rid, "系统": o["系统"],
            "功能模块": "、".join(sorted(o["功能模块"])),
            "任务状态": o["任务状态"] or "(空)", "投产日期": o["投产日期"],
            "commit数": len(toks), "commit明细": " | ".join(tok_detail),
            "原因": reason})
    elif not hard_matched and not inf_cids:
        reason = "无commit且无功能模块映射(真正孤立)"
        doc_unmatched.append({"需求ID": rid, "系统": o["系统"],
            "功能模块": "、".join(sorted(o["功能模块"])),
            "任务状态": o["任务状态"] or "(空)", "投产日期": o["投产日期"],
            "commit数": len(toks), "commit明细": " | ".join(tok_detail),
            "原因": reason})

# ---------- 6. 代码侧未匹配：未被硬匹配 且 未被软匹配 ----------
code_unmatched = sorted(all_change_ids - reached_cids - soft_reached)

# ---------- 7. 写出 ----------
with open(os.path.join(HERE, "crosscheck.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["需求ID","系统","功能模块","任务状态","投产日期",
        "commit数","关联Change(硬/commit实证)","推断Change(软/module推断)","硬匹配","commit明细","源行数"])
    w.writeheader()
    for r in cross_rows:
        w.writerow(r)

with open(os.path.join(HERE, "unmatched_doc.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["需求ID","系统","功能模块","任务状态","投产日期","commit数","commit明细","原因"])
    w.writeheader()
    for r in doc_unmatched:
        w.writerow(r)

with open(os.path.join(HERE, "unmatched_code.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["change_id", "title", "module", "disposition", "说明"])
    for cid in code_unmatched:
        t, m, d = chg_meta.get(cid, ("", "", ""))
        note = "硬匹配未覆盖且软匹配(module)也未覆盖" if cid not in soft_reached else ""
        w.writerow([cid, t, m, d, note])

# ---------- 8. 统计 ----------
total = len(req)
hard_n = sum(1 for r in cross_rows if r["硬匹配"] == "是")
print(f"=== 阶段2 交叉核对统计 ===")
print(f"去重需求数: {total}（含 {sum(1 for r in req.values() if r['源行数']>1)} 个源文档重复ID已合并）")
print(f"文档 commit token 总数: {len(commit_to_cids)+len(commit_missing)}")
print(f"  仓中不存在的 commit token: {len(commit_missing)}")
print(f"需求级 [硬匹配/commit实证] 数: {hard_n}")
print(f"需求级 [软匹配/module推断] 有推断Change 数: {sum(1 for r in cross_rows if r['推断Change(软/module推断)'])}")
print(f"文档侧未匹配数: {len(doc_unmatched)}")
print(f"   - commit仓中不存在: {sum(1 for r in doc_unmatched if '数据质量' in r['原因'])}")
print(f"   - 无commit且无功能模块映射: {sum(1 for r in doc_unmatched if '真正孤立' in r['原因'])}")
print(f"\n代码 Change 总数: {len(all_change_ids)}")
print(f"  硬匹配覆盖: {len(reached_cids)}")
print(f"  软匹配额外覆盖: {len(soft_reached - reached_cids)}")
print(f"  合计覆盖: {len(reached_cids | soft_reached)}")
print(f"代码侧未匹配 Change（真正孤立）: {len(code_unmatched)}")
if commit_missing:
    print(f"\n⚠️ 仓中不存在的 commit token（共{len(commit_missing)}）: {commit_missing}")
print(f"\n输出: crosscheck.csv, unmatched_doc.csv ({len(doc_unmatched)}行), unmatched_code.csv ({len(code_unmatched)}行)")
