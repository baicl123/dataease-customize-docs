#!/usr/bin/env python3
"""
gen_index.py - 扫描 requirements/*/README.md 的 YAML frontmatter，
按 status 分流自动生成 CHANGE_LOG.md 和 TODO_LIST.md。

用法:
    python3 project-docs/scripts/gen_index.py

状态分流（严格互斥）:
    已投产                              -> CHANGE_LOG.md
    计划中 / 开发中 / SIT测试 / UAT测试 / 待投产 -> TODO_LIST.md
    忽略                                -> 跳过
    其它未知状态                        -> 归入 TODO_LIST 并告警

自包含，无第三方依赖（内置轻量 frontmatter 解析器）。
支持：中文键 / 英文键、标量、行内列表 [a, b]、多行块列表（- item）。
"""
import re
import sys
from datetime import datetime
from pathlib import Path

DONE_STATUS = {"已投产"}
TODO_STATUS = {"计划中", "开发中", "SIT测试", "UAT测试", "待投产"}
SKIP_STATUS = {"忽略"}

FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", re.DOTALL)

# 中文键 -> 规范英文键（同时兼容英文键本身）
KEY_MAP = {
    "需求编号": "id", "id": "id",
    "任务名称": "title", "title": "title",
    "任务状态": "status", "status": "status",
    "系统": "system", "system": "system",
    "功能模块": "module", "module": "module",
    "任务分类": "category", "category": "category",
    "优先级": "priority", "priority": "priority",
    "登记人": "registrant", "registrant": "registrant",
    "登记日期": "register_date", "register_date": "register_date",
    "开发跟进人": "dev_owner", "dev_owner": "dev_owner",
    "测试跟进人": "test_owner", "test_owner": "test_owner",
    "commit-id": "commits", "commits": "commits",
    "关联Change": "related_changes", "related_changes": "related_changes",
    "推断Change": "inferred_changes", "inferred_changes": "inferred_changes",
    "投产日期": "done_date", "done_date": "done_date",
    "updated": "updated",
}


def parse_frontmatter(text):
    """轻量解析 YAML frontmatter。

    支持：
      - 标量：key: value
      - 行内列表：key: [a, b]
      - 多行块列表：
          key:
            - a
            - b
    键按 KEY_MAP 归一化为规范英文键。
    """
    m = FM_RE.match(text)
    if not m:
        return None
    data = {}
    lines = m.group(1).splitlines()
    i = 0
    n = len(lines)
    current_key = None  # 当前块列表所属规范键
    while i < n:
        raw = lines[i]
        stripped = raw.strip()
        i += 1
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in stripped:
            # 可能是块列表项（归属 current_key）
            if current_key is not None and re.match(r"^-\s+", stripped):
                item = stripped[1:].strip().strip("'\"")
                if item:
                    if not isinstance(data.get(current_key), list):
                        data[current_key] = []
                    data[current_key].append(item)
            continue
        key, _, val = stripped.partition(":")
        key = key.strip()
        canon = KEY_MAP.get(key, key)
        val = val.strip()
        if val == "":
            # 可能开启块列表，或空值
            # 预读：下一行是否以 "- " 开头
            if i < n and re.match(r"^\s*-\s+", lines[i]):
                data[canon] = []
                current_key = canon
            else:
                data[canon] = ""
                current_key = None
        elif val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            data[canon] = (
                [x.strip().strip("'\"") for x in inner.split(",")] if inner else []
            )
            current_key = None
        else:
            data[canon] = val.strip("'\"")
            current_key = None
    return data


def collect_requirements(req_dir):
    """收集所有需求元数据，跳过 _ 开头和 . 开头的目录。"""
    reqs = []
    if not req_dir.exists():
        return reqs
    for sub in sorted(req_dir.iterdir()):
        if not sub.is_dir() or sub.name.startswith(("_", ".")):
            continue
        readme = sub / "README.md"
        if not readme.exists():
            print(f"[warn] {sub.name}: 无 README.md，跳过", file=sys.stderr)
            continue
        fm = parse_frontmatter(readme.read_text(encoding="utf-8"))
        if fm is None:
            print(f"[warn] {sub.name}: 无 frontmatter，跳过", file=sys.stderr)
            continue
        fm.setdefault("id", sub.name)
        fm.setdefault("title", "")
        fm.setdefault("status", "")
        fm.setdefault("module", "")
        fm.setdefault("priority", "9")
        fm.setdefault("commits", [])
        fm.setdefault("updated", "")
        fm["dir"] = sub.name
        reqs.append(fm)
    return reqs


def esc(s):
    """转义 markdown 表格单元格中的特殊字符。"""
    return str(s).replace("|", "\\|").replace("\n", " ")


def fmt_commits(commits):
    if not commits:
        return "-"
    return ", ".join(str(c)[:7] for c in commits)


def mod_str(r):
    """模块字段可能是字符串或多行列表，统一为可读串。"""
    m = r.get("module", "")
    if isinstance(m, list):
        return "、".join(str(x) for x in m) if m else "-"
    return m or "-"


def priority_key(r):
    try:
        return int(r.get("priority", "9"))
    except (ValueError, TypeError):
        return 9


def gen_table(rows, columns):
    """生成 markdown 表格。columns: list of (header, render_fn)。"""
    lines = [
        "| " + " | ".join(c[0] for c in columns) + " |",
        "| " + " | ".join("---" for _ in columns) + " |",
    ]
    for r in rows:
        lines.append("| " + " | ".join(esc(c[1](r)) for c in columns) + " |")
    return "\n".join(lines)


def main():
    project_docs = Path(__file__).resolve().parent.parent
    req_dir = project_docs / "requirements"

    reqs = collect_requirements(req_dir)

    done = [r for r in reqs if r.get("status") in DONE_STATUS]
    todo = [r for r in reqs if r.get("status") in TODO_STATUS]
    skipped = [r for r in reqs if r.get("status") in SKIP_STATUS]
    unknown = [
        r for r in reqs if r.get("status") not in DONE_STATUS | TODO_STATUS | SKIP_STATUS
    ]
    for r in unknown:
        print(
            f"[warn] {r['dir']}: 未知 status='{r.get('status')}'，归入 TODO_LIST",
            file=sys.stderr,
        )
    todo.extend(unknown)

    done.sort(key=lambda r: (priority_key(r), r["id"]))
    todo.sort(key=lambda r: (priority_key(r), r["id"]))

    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    # CHANGE_LOG.md
    cl_lines = [
        "# CHANGE LOG",
        "",
        "> 本文件由 `scripts/gen_index.py` 自动生成，请勿手动编辑。",
        f"> 最后生成：{now}",
        "",
        f"共 {len(done)} 项已完成变更。",
        "",
    ]
    if done:
        cl_cols = [
            ("ID", lambda r: f"[{r['id']}](requirements/{r['dir']}/README.md)"),
            ("标题", lambda r: r.get("title", "")),
            ("模块", lambda r: mod_str(r)),
            ("优先级", lambda r: r.get("priority", "")),
            ("完成日期", lambda r: r.get("done_date") or r.get("updated", "")),
            ("Commits", lambda r: fmt_commits(r.get("commits", []))),
        ]
        cl_lines.append(gen_table(done, cl_cols))
    else:
        cl_lines.append("*暂无已完成变更。*")
    (project_docs / "CHANGE_LOG.md").write_text(
        "\n".join(cl_lines) + "\n", encoding="utf-8"
    )
    print(f"[ok] CHANGE_LOG.md: {len(done)} 项")

    # TODO_LIST.md
    tl_lines = [
        "# TODO LIST",
        "",
        "> 本文件由 `scripts/gen_index.py` 自动生成，请勿手动编辑。",
        f"> 最后生成：{now}",
        "",
        f"共 {len(todo)} 项计划/进行中任务。",
        "",
    ]
    if todo:
        tl_cols = [
            ("ID", lambda r: f"[{r['id']}](requirements/{r['dir']}/README.md)"),
            ("标题", lambda r: r.get("title", "")),
            ("状态", lambda r: r.get("status", "")),
            ("模块", lambda r: mod_str(r)),
            ("优先级", lambda r: r.get("priority", "")),
        ]
        tl_lines.append(gen_table(todo, tl_cols))
    else:
        tl_lines.append("*暂无计划中任务。*")
    (project_docs / "TODO_LIST.md").write_text(
        "\n".join(tl_lines) + "\n", encoding="utf-8"
    )
    print(f"[ok] TODO_LIST.md: {len(todo)} 项")

    if skipped:
        print(
            f"[info] 跳过 {len(skipped)} 项忽略状态: {[r['id'] for r in skipped]}"
        )


if __name__ == "__main__":
    main()
