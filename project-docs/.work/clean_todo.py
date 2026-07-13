#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
阶段0 第2步：合并腾讯文档 todo 三段 CSV，按 B列（系统）过滤含 BI 的行。

输入（已落盘）：
  .work/todo_block1.csv  (含表头行, 行 0-231)
  .work/todo_block2.csv  (无表头, 行 232-461)
  .work/todo_block3.csv  (无表头, 行 462-687)

输出：
  .work/todo_all.csv    全量数据行（去表头，统一列）
  .work/bi_rows.csv     B列含 BI token 的行
  stdout                统计信息
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# 列索引（基于表头）：
# 0 需求ID, 1 系统, 2 (空), 3 功能模块, 4 分支类型, 5 任务分类, 6 环境,
# 7 优先级, 8 任务名称, 9 任务描述, 10 参考图片/附件, 11 任务状态,
# 12 登记人, 13 登记日期, 14 计划完成日期, 15 投产版本号, 16 投产日期,
# 17 开发跟进人, 18 开发状态, 19 commit id, 20 开发完成日期, 21 165审核状态,
# 22 版本号, 23 同步l2日期, 24 测试跟进人, 25 测试状态, 26 测试完成日期,
# 27 L6验证状态, 28 备注, 29 (空)
COL = {
    "需求ID": 0,
    "系统": 1,
    "功能模块": 3,
    "任务分类": 5,
    "优先级": 7,
    "任务名称": 8,
    "任务描述": 9,
    "任务状态": 11,
    "登记人": 12,
    "登记日期": 13,
    "投产版本号": 15,
    "投产日期": 16,
    "开发跟进人": 17,
    "开发状态": 18,
    "commit_id": 19,
    "测试跟进人": 24,
    "测试状态": 25,
}

HEADER = ["需求ID", "系统", "功能模块", "任务分类", "优先级", "任务名称", "任务描述",
          "任务状态", "登记人", "登记日期", "投产版本号", "投产日期", "开发跟进人",
          "开发状态", "commit_id", "测试跟进人", "测试状态"]

TARGET = "bi"  # 系统 token


def normalize_cell(v):
    return (v or "").strip()


def getcol(r, idx):
    """安全取列，越界返回空串。"""
    if len(r) > idx:
        return normalize_cell(r[idx])
    return ""


def row_has_bi(sys_field):
    """B列按逗号切分，任一 token 去空格后等于 BI（大小写不敏感）即命中。"""
    if not sys_field:
        return False
    for token in sys_field.split(","):
        if normalize_cell(token).lower() == TARGET:
            return True
    return False


def main():
    blocks = ["todo_block1.csv", "todo_block2.csv", "todo_block3.csv"]
    all_rows = []
    for i, fn in enumerate(blocks):
        path = os.path.join(HERE, fn)
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            rows = list(reader)
        if i == 0:
            # block1 首行是表头，丢弃
            data = rows[1:]
        else:
            data = rows
        # 补齐到 30 列，避免短行越界
        padded = [r + [""] * (30 - len(r)) if len(r) < 30 else r for r in data]
        all_rows.extend(padded)

    # 过滤掉完全空行（无需求ID）
    def has_id(r):
        return len(r) > 0 and normalize_cell(r[0]) != ""

    clean_all = [r for r in all_rows if has_id(r)]

    # 写全量
    with open(os.path.join(HERE, "todo_all.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        for r in clean_all:
            w.writerow([r[COL[k]] if len(r) > COL[k] else "" for k in HEADER])

    # 过滤 BI 行
    bi_rows = [r for r in clean_all if row_has_bi(r[1] if len(r) > 1 else "")]

    with open(os.path.join(HERE, "bi_rows.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        for r in bi_rows:
            w.writerow([r[COL[k]] if len(r) > COL[k] else "" for k in HEADER])

    # 统计
    print(f"=== 阶段0 清洗统计 ===")
    print(f"原始三段数据总行数（含空行）: {len(all_rows)}")
    print(f"有效数据行（含需求ID）: {len(clean_all)}")
    print(f"BI 行数: {len(bi_rows)}")

    bi_ids = []
    status_dist = {}
    sys_dist = {}
    dup_ids = {}
    for r in bi_rows:
        rid = normalize_cell(r[COL["需求ID"]])
        bi_ids.append(rid)
        st = normalize_cell(r[COL["任务状态"]]) or "(空)"
        status_dist[st] = status_dist.get(st, 0) + 1
        sf = normalize_cell(r[COL["系统"]])
        sys_dist[sf] = sys_dist.get(sf, 0) + 1
        dup_ids[rid] = dup_ids.get(rid, 0) + 1

    print(f"\nBI 去重需求ID数: {len(set(bi_ids))}")
    dups = {k: v for k, v in dup_ids.items() if v > 1}
    if dups:
        print(f"⚠️ BI 行内重复需求ID: {dups}")
    else:
        print("BI 行内需求ID 无重复（每行唯一）")

    print(f"\n--- BI 行 任务状态(L列)分布 ---")
    for k, v in sorted(status_dist.items(), key=lambda x: -x[1]):
        print(f"  {k}: {v}")

    print(f"\n--- BI 行 系统(B列)原始值分布（前20） ---")
    for k, v in sorted(sys_dist.items(), key=lambda x: -x[1])[:20]:
        print(f"  [{k}]: {v}")

    # 全量系统分布（用于反查非BI是否可能漏）
    all_sys = {}
    for r in clean_all:
        sf = normalize_cell(r[1]) if len(r) > 1 else ""
        all_sys[sf] = all_sys.get(sf, 0) + 1
    print(f"\n--- 全量 系统(B列)分布（去重值数={len(all_sys)}） ---")
    for k, v in sorted(all_sys.items(), key=lambda x: -x[1])[:30]:
        flag = "  <-含BI" if row_has_bi(k) else ""
        print(f"  [{k}]: {v}{flag}")

    # 输出 BI 需求ID 清单到文件便于后续核对
    with open(os.path.join(HERE, "bi_ids.txt"), "w", encoding="utf-8") as f:
        for rid in bi_ids:
            f.write(rid + "\n")

    print(f"\n输出文件: todo_all.csv ({len(clean_all)}行), bi_rows.csv ({len(bi_rows)}行), bi_ids.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
