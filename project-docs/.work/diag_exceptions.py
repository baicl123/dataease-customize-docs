#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""诊断 BI 行中的异常：重复ID、非标准状态、空状态。"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))

STD = {"已投产", "计划中", "开发中", "SIT测试", "UAT测试", "忽略"}

with open(os.path.join(HERE, "bi_rows.csv"), newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

def show(r):
    return (f"  需求ID={r['需求ID']} | 系统={r['系统']} | 功能模块={r['功能模块']} | "
            f"任务名称={r['任务名称']} | 状态={r['任务状态']} | 投产日期={r['投产日期']} | "
            f"commit={r['commit_id']} | 登记人={r['登记人']} | 测试状态={r['测试状态']}")

print(f"BI 行总数: {len(rows)}")

# 重复需求ID
from collections import Counter, defaultdict
cnt = Counter(r["需求ID"] for r in rows)
dups = {k: v for k, v in cnt.items() if v > 1}
print(f"\n=== 重复需求ID ({len(dups)} 个) ===")
for rid, c in dups.items():
    print(f"\n[{rid}] 出现 {c} 次:")
    for r in rows:
        if r["需求ID"] == rid:
            print(show(r))

# 非标准状态
nonstd = defaultdict(list)
for r in rows:
    st = r["任务状态"]
    if st not in STD:
        nonstd[st if st else "(空)"].append(r)
print(f"\n=== 非标准/空 状态值 ===")
for st, rs in nonstd.items():
    print(f"\n状态='{st}' : {len(rs)} 行")
    for r in rs:
        print(show(r))
