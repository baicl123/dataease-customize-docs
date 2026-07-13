#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""可行性探针：文档 BI 行的 commit 与 inventory.tsv 的 commits 交集。"""
import csv, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = "/Users/white/workspace/code/projects/v2/study-docs"

# 1) 文档 BI 行的 commit 集合
with open(os.path.join(HERE, "bi_rows.csv"), newline="", encoding="utf-8") as f:
    bi = list(csv.DictReader(f))

doc_commits = {}  # token -> [需求ID,...]
for r in bi:
    raw = r.get("commit_id", "") or ""
    for tok in re.split(r"[\s,;]+", raw.strip()):
        tok = tok.strip()
        if tok:
            doc_commits.setdefault(tok, []).append(r["需求ID"])

print(f"文档 BI 行数: {len(bi)}")
print(f"文档抽取到的 commit token 数(去重): {len(doc_commits)}")

# 2) inventory.tsv 的 commits 字段，建立 token -> change_ids
inv_commits = {}  # token(全集) -> set(change_ids)
with open(os.path.join(STUDY, "inventory.tsv"), newline="", encoding="utf-8") as f:
    inv = list(csv.DictReader(f))
print(f"inventory 文件行数: {len(inv)}")
for row in inv:
    cfield = row.get("commits", "") or ""
    cids = set((row.get("change_ids", "") or "").split(";"))
    cids.discard("")
    for tok in re.split(r"[\s,;]+", cfield.strip()):
        tok = tok.strip()
        if tok and ".." not in tok:  # 跳过 range，仅取单 hash
            inv_commits.setdefault(tok, set()).update(cids)
        elif ".." in tok:
            # range: 拆成首尾
            a, b = tok.split("..")
            for t in (a, b):
                t = t.strip()
                if t:
                    inv_commits.setdefault(t, set()).update(cids)

# 3) 交集（文档 commit 能精确命 inventory 单 hash）
matched = {t: inv_commits[t] for t in doc_commits if t in inv_commits}
print(f"\n文档 commit 能精确命中 inventory 单 hash 的 token 数: {len(matched)}")
print(f"命中覆盖的文档需求行数: {len(set(sum((doc_commits[t] for t in matched), [])))}")

# 4) 前缀匹配（文档短 hash 可能是 inventory 更长 hash 的前缀）
prefix_hit = {}
no_hit = []
for t in doc_commits:
    if t in inv_commits:
        continue
    found = [k for k in inv_commits if k.startswith(t)]
    if found:
        prefix_hit[t] = found
    else:
        no_hit.append(t)

print(f"前缀匹配额外命中 token 数: {len(prefix_hit)}")
print(f"完全无命中 token 数: {len(no_hit)}")

# 5) 统计文档行中 commit 情况
rows_with_commit = sum(1 for r in bi if (r.get('commit_id','') or '').strip())
rows_no_commit = len(bi) - rows_with_commit
print(f"\n文档 BI 行含 commit 的行数: {rows_with_commit}")
print(f"文档 BI 行无 commit 的行数: {rows_no_commit}")

# 需求级匹配：一个需求只要有一个 commit 命中 inventory 即视为代码侧可追溯
req_matched = set()
for t in doc_commits:
    if t in inv_commits or t in prefix_hit:
        req_matched.update(doc_commits[t])
print(f"\n需求级（只要一个 commit 命中）可追溯需求数: {len(req_matched)} / {len(set(r['需求ID'] for r in bi))}")
print(f"需求级完全无代码可追溯需求数: {len(set(r['需求ID'] for r in bi)) - len(req_matched)}")

print("\n--- 样例：无命中的前 15 个 commit token ---")
for t in no_hit[:15]:
    print(f"  {t}  <- 需求 {doc_commits[t]}")
