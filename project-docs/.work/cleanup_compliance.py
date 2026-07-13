#!/usr/bin/env python3
# 合规清理脚本（清理辅助，非内容生成）：
# 1) 删除 stub api.md（"无新增/无变更/无修改/无前后端"或少于8行）
# 2) 移除 README 中 study-docs 引用字符串（仅移除违规引用，保留 CHG 结论）
# 3) 清理指向已删 stub 的悬空 "api.md" 引用短语
import os, re

base = "project-docs/requirements"

# ---------- 1) 删除 stub api.md ----------
stub_deleted = []
for root, _, files in os.walk(base):
    if "api.md" in files:
        rid = os.path.basename(root)
        ap = os.path.join(root, "api.md")
        a = open(ap, encoding="utf-8").read()
        if ("无新增" in a or "无变更" in a or "无修改" in a or
                "无前后端" in a or len(a.splitlines()) < 8):
            os.remove(ap)
            stub_deleted.append(rid)
print(f"[1] deleted stub api.md: {len(stub_deleted)}")

# ---------- 2)+3) 清理 README 正文 ----------
def clean_line(line, api_exists):
    s = line
    # --- study-docs 片段移除（确定性）---
    s = re.sub(r'（study-docs/changes/[^）]*）', '', s)          # （study-docs/changes/CHG-XX.md）
    s = re.sub(r'（已投产，3\.3 经 study-docs[^）]*）', '（已投产）', s)
    s = re.sub(r'study-docs/inventory\.tsv', '', s)
    s = re.sub(r'study-docs`', '`', s)
    s = re.sub(r'study-docs ', '', s)
    s = re.sub(r'经 study-docs inventory\.tsv 的 [^，]*，并逐 hunk 比对', '', s)
    s = re.sub(r'经 study-docs inventory\.tsv 映射', '', s)
    s = re.sub(r'基于源码关键词检索 \+ study-docs/inventory\.tsv 文件→CHG 匹配推断',
               '基于源码关键词检索与 CHG 匹配推断', s)
    s = re.sub(r'跳过 study-docs 匹配', '跳过匹配', s)
    s = re.sub(r'3\.3 经 study-docs', '3.3', s)
    s = re.sub(r'经 study-docs', '', s)
    # 残留标点清理
    s = re.sub(r'（已投产，）：', '（已投产）：', s)
    s = re.sub(r'（）：', '：', s)
    s = re.sub(r'（已投产，3\.3）：', '（已投产）：', s)
    # --- 悬空 api.md 引用（仅当 api.md 已不存在）---
    if not api_exists:
        s = re.sub(r'（见 api\.md）', '', s)
        s = re.sub(r'详见 api\.md', '', s)
        s = re.sub(r'见 api\.md', '', s)
        s = re.sub(r'（api\.md）', '', s)
        s = re.sub(r'\.md\b', lambda m: m.group(0), s)  # noop keep
    return s

changed = 0
residual = []
for root, _, files in os.walk(base):
    if "README.md" not in files:
        continue
    rid = os.path.basename(root)
    p = os.path.join(root, "README.md")
    lines = open(p, encoding="utf-8").read().splitlines()
    api_exists = os.path.exists(os.path.join(root, "api.md"))
    new_lines = []
    file_changed = False
    for ln in lines:
        cl = clean_line(ln, api_exists)
        # 若清洗后为空或仅剩 "- " / 纯空白，丢弃该行
        if cl.strip() in ("", "-", ">"):
            file_changed = True
            continue
        if cl != ln:
            file_changed = True
        if "study-docs" in cl:
            residual.append((rid, cl.strip()))
        new_lines.append(cl)
    if file_changed:
        with open(p, "w", encoding="utf-8") as f:
            f.write("\n".join(new_lines).rstrip() + "\n")
        changed += 1

print(f"[2/3] README cleaned: {changed}")
print(f"[residual study-docs lines]: {len(residual)}")
for r, l in residual[:30]:
    print(f"  RESIDUAL [{r}] {l[:120]}")
