#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""阶段7：校验交付物一致性与完整性。"""
import csv, os, sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
PD = Path("/Users/white/workspace/notes/dataease-customize/project-docs")
sys.path.insert(0, str(PD / "scripts"))
import gen_index as gi

REQ = PD / "requirements"
ALLOWED = gi.DONE_STATUS | gi.TODO_STATUS | gi.SKIP_STATUS

errs = []
warns = []

# 1) 目录数与 frontmatter 解析
dirs = [d for d in sorted(REQ.iterdir()) if d.is_dir() and not d.name.startswith(("_", "."))]
print(f"[1] 需求目录数（不含 _/. 前缀）: {len(dirs)}  （期望 399）")
if len(dirs) != 399:
    errs.append(f"目录数 {len(dirs)} != 399")

status_count = {}
parsed_ok = 0
for d in dirs:
    readme = d / "README.md"
    if not readme.exists():
        errs.append(f"{d.name}: 无 README.md")
        continue
    fm = gi.parse_frontmatter(readme.read_text(encoding="utf-8"))
    if fm is None:
        errs.append(f"{d.name}: frontmatter 解析失败")
        continue
    parsed_ok += 1
    rid = fm.get("id")
    if rid != d.name:
        warns.append(f"{d.name}: 需求编号 '{rid}' 与目录名不一致")
    st = fm.get("status", "")
    if st not in ALLOWED:
        errs.append(f"{d.name}: 非法状态 '{st}'")
    status_count[st] = status_count.get(st, 0) + 1
print(f"    frontmatter 解析成功: {parsed_ok}/{len(dirs)}")
print(f"    状态分布(解析自 frontmatter): {status_count}")

# 2) 每个去重需求ID都有目录
with open(os.path.join(HERE, "crosscheck.csv"), newline="", encoding="utf-8") as f:
    xc_ids = [r["需求ID"] for r in csv.DictReader(f)]
missing_dir = [i for i in xc_ids if not (REQ / i).is_dir()]
print(f"[2] crosscheck 去重需求数: {len(xc_ids)}；缺目录: {len(missing_dir)}")
if missing_dir:
    errs.append(f"缺目录: {missing_dir[:10]}")

# 3) 重跑 gen_index，校验幂等（计数不变）
import subprocess
r = subprocess.run([sys.executable, str(PD / "scripts" / "gen_index.py")],
                   capture_output=True, text=True)
print(f"[3] gen_index 重跑: {r.stdout.strip().splitlines()}")
if r.returncode != 0:
    errs.append(f"gen_index 返回非0: {r.stderr[:200]}")

# 4) CHANGE_LOG / TODO_LIST 行数 vs frontmatter 状态分布
def count_table_rows(md):
    n = 0
    for line in md.read_text(encoding="utf-8").splitlines():
        if line.startswith("|") and not line.startswith("| ---") and "](requirements/" in line:
            n += 1
    return n

cl = count_table_rows(PD / "CHANGE_LOG.md")
tl = count_table_rows(PD / "TODO_LIST.md")
skip = status_count.get("忽略", 0)
print(f"[4] CHANGE_LOG 表行数: {cl} (期望 {status_count.get('已投产',0)})")
print(f"    TODO_LIST 表行数: {tl} (期望 {sum(status_count.get(s,0) for s in gi.TODO_STATUS)})")
print(f"    忽略数: {skip}")
if cl != status_count.get("已投产", 0):
    errs.append(f"CHANGE_LOG 行数 {cl} != 已投产 {status_count.get('已投产',0)}")
if tl != sum(status_count.get(s, 0) for s in gi.TODO_STATUS):
    errs.append(f"TODO_LIST 行数 {tl} != TODO状态合计")

# 5) 结论
print("\n=== 校验结论 ===")
if errs:
    print(f"❌ 发现 {len(errs)} 个问题:")
    for e in errs:
        print(f"  - {e}")
else:
    print("✅ 校验通过：目录数、frontmatter 解析、状态分布、清单计数、目录覆盖 全部一致。")
if warns:
    print(f"⚠️ {len(warns)} 个告警:")
    for w in warns[:10]:
        print(f"  - {w}")
sys.exit(1 if errs else 0)
