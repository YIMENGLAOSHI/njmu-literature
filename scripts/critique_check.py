"""批判批次自检：文件齐全、三遍不重复（3-gram 相似度）、末尾 DeepSeek、仅摘要必标注。

批次合同（2026-12 起正式口径，与 other-med-literature 同源）追加三项：
  - `peer_reviewed` 非 true 的篇目，pass3 必须含「版本与同行评审状态」小节；
  - `attribution_level` 非 department 的篇目，verdict 必须写明「归属仅到院系/医院级」
    （本仓 metadata 无该字段时自动跳过；字段值不参与个人评价）；
  - verdict 必须含「无法核实」清单。

用法：python scripts/critique_check.py [--pids a,b,c] [--sim-threshold 0.32]
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CRIT = os.path.join(ROOT, "critiques")
TXT = os.path.join(CRIT, "_texts")
FILES = ("pass1.md", "pass2.md", "pass3.md", "verdict.md")


def slug(s):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s or "")[:120]


def grams(t, n=3):
    t = re.sub(r"[\s\W]+", "", t)
    return {t[i:i + n] for i in range(max(0, len(t) - n + 1))}


def sim(a, b):
    A, B = grams(a), grams(b)
    if not A or not B:
        return 0.0
    return len(A & B) / len(A | B)


def load_meta():
    fp = os.path.join(ROOT, "metadata", "papers.jsonl")
    out = {}
    if not os.path.exists(fp):
        return out
    for l in open(fp, encoding="utf-8"):
        if not l.strip():
            continue
        d = json.loads(l)
        k = slug(d.get("doi") or d.get("pmid"))
        if k:
            out[k] = d
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pids", default="")
    ap.add_argument("--sim-threshold", type=float, default=0.32)
    args = ap.parse_args()

    if args.pids:
        pids = [x.strip() for x in args.pids.split(",") if x.strip()]
    else:
        pids = [d for d in sorted(os.listdir(CRIT))
                if os.path.isdir(os.path.join(CRIT, d)) and not d.startswith("_")]

    meta = load_meta()
    problems, rows = [], []
    for pid in pids:
        d = os.path.join(CRIT, pid)
        miss = [f for f in FILES if not os.path.exists(os.path.join(d, f))]
        if miss:
            problems.append(f"{pid}: 缺文件 {miss}")
            continue
        txt = {f: open(os.path.join(d, f), encoding="utf-8").read() for f in FILES}
        empty = [f for f, t in txt.items() if len(re.sub(r"\s", "", t)) < 200]
        if empty:
            problems.append(f"{pid}: 内容过短 {empty}")
        bad_tail = [f for f, t in txt.items() if not t.rstrip().endswith("DeepSeek")]
        if bad_tail:
            problems.append(f"{pid}: 末尾缺 DeepSeek {bad_tail}")
        # 仅摘要标注
        src = "unknown"
        tf = os.path.join(TXT, f"{pid}.txt")
        if os.path.exists(tf):
            head = open(tf, encoding="utf-8").read(400)
            src = "abstract" if re.search(r"SOURCE:\s*abstract", head) else "fulltext"
        if src == "abstract":
            unmarked = [f for f in FILES if "非全文批判" not in txt[f]]
            if unmarked:
                problems.append(f"{pid}: 仅摘要但未标注非全文批判 {unmarked}")
        # 批次合同：同行评审状态
        p = meta.get(pid) or {}
        if p.get("peer_reviewed") is False or p.get("peer_reviewed") == "false" or \
                p.get("peer_reviewed") == "unknown":
            if "版本与同行评审状态" not in txt["pass3.md"]:
                problems.append(f"{pid}: peer_reviewed 非 true，pass3 缺「版本与同行评审状态」")
        # 批次合同：归属级别（字段缺失则跳过）
        if p.get("attribution_level") and p.get("attribution_level") != "department" \
                and "归属仅到院系/医院级" not in txt["verdict.md"]:
            problems.append(f"{pid}: 归属非 department，verdict 缺「归属仅到院系/医院级」")
        # 批次合同：无法核实清单
        if "无法核实" not in txt["verdict.md"]:
            problems.append(f"{pid}: verdict 缺「无法核实」清单")
        # 三遍重复度
        s12 = sim(txt["pass1.md"], txt["pass2.md"])
        s13 = sim(txt["pass1.md"], txt["pass3.md"])
        s23 = sim(txt["pass2.md"], txt["pass3.md"])
        dup = max(s12, s13, s23)
        if dup > args.sim_threshold:
            problems.append(f"{pid}: 三遍相似度过高 {dup:.2f}")
        chars = {f: len(re.findall(r"[\u4e00-\u9fff]", t)) for f, t in txt.items()}
        rows.append({"pid": pid, "source": src, "chars": chars,
                     "sim": [round(s12, 3), round(s13, 3), round(s23, 3)],
                     "max_sim": round(dup, 3)})

    print(json.dumps({"checked": len(rows), "problems": problems}, ensure_ascii=False, indent=1))
    avg = sum(sum(r["chars"].values()) for r in rows) / max(1, len(rows))
    print(f"平均字数 {avg:.0f}；最高相似度 {max([r['max_sim'] for r in rows] or [0]):.2f}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
