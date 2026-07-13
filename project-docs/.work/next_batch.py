#!/usr/bin/env python3
# 辅助脚本：筛选「已投产 + 有 commit」且尚未按新模板完成的需求，并核对 commit 真实性。
import csv, os, subprocess, sys

CSV = "/Users/white/workspace/notes/dataease-customize/来自腾讯文档.csv"
REQ = "/Users/white/workspace/notes/dataease-customize/project-docs/requirements"
GIT = "/Users/white/workspace/code/projects/v2"

# CSV 列（按前文确认）：0=需求ID,1=系统,3=功能模块,5=任务分类,7=优先级,9=任务描述,11=任务状态,12=登记人,13=登记日期,16=投产日期,17=开发跟进人,19=commit id,24=测试跟进人
def norm(s):
    return (s or "").strip()

rows = []
with open(CSV, encoding="utf-8") as f:
    r = csv.reader(f)
    header = next(r)
    for cols in r:
        if len(cols) < 25:
            continue
        rid = norm(cols[0])
        status = norm(cols[11])
        commit = norm(cols[19])
        if status == "已投产" and commit:
            rows.append({
                "id": rid, "status": status, "commit": commit,
                "module": norm(cols[3]), "category": norm(cols[5]),
                "desc": norm(cols[9]), "registrant": norm(cols[12]),
                "reg_date": norm(cols[13]), "deploy": norm(cols[16]),
                "dev": norm(cols[17]), "tester": norm(cols[24]),
            })

# 去重（同一 ID 可能多行）
seen = {}
for x in rows:
    seen.setdefault(x["id"], x)
rows = list(seen.values())

# 检查目录是否已按新模板完成（存在 api.md 视为已完成）
def is_done(rid):
    d = os.path.join(REQ, rid)
    return os.path.isfile(os.path.join(d, "api.md"))

# 检查 commit 真实性
def commit_exists(c):
    try:
        out = subprocess.run(["git", "-C", GIT, "cat-file", "-t", c],
                             capture_output=True, text=True, timeout=20)
        return out.returncode == 0 and "commit" in out.stdout
    except Exception:
        return False

pending = []
missing_commit = []
for x in rows:
    if is_done(x["id"]):
        continue
    if commit_exists(x["commit"]):
        pending.append(x)
    else:
        missing_commit.append(x)

print(f"已投产+commit 总数(去重): {len(rows)}")
print(f"已完成(有新模板 api.md): {sum(1 for x in rows if is_done(x['id']))}")
print(f"待处理(commit存在): {len(pending)}")
print(f"待处理(commit缺失,数据质量待核): {len(missing_commit)}")
print("\n=== 待处理 commit 存在（候选，取前若干）===")
for x in pending:
    print(f"{x['id']}\t{x['commit']}\t{x['module']}\t{x['category']}\t{x['dev']}")
print("\n=== 待处理 commit 缺失 ===")
for x in missing_commit:
    print(f"{x['id']}\t{x['commit']}\t{x['module']}\t{x['tester']}")
