"""批判批次自检：文件齐全、三遍不重复（3-gram 相似度）、末尾 DeepSeek、仅摘要必标注。

用法：python critique_check.py [--pids a,b,c]   （缺省检查全部已完成目录）
"""
import argparse, json, os, re, sys, itertools

sys.path.insert(0, "/workspace/scrape/lit")
import common

CRIT = os.path.join(common.ROOT, "critiques")
TXT = os.path.join(CRIT, "_texts")
FILES = ("pass1.md", "pass2.md", "pass3.md", "verdict.md")


def grams(t, n=3):
    t = re.sub(r"[\s\W]+", "", t)
    return {t[i:i + n] for i in range(max(0, len(t) - n + 1))}


def sim(a, b):
    A, B = grams(a), grams(b)
    if not A or not B:
        return 0.0
    return len(A & B) / len(A | B)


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
        src = ""
        tf = os.path.join(TXT, f"{pid}.txt")
        if os.path.exists(tf):
            src = "abstract" if "SOURCE: abstract" in open(tf, encoding="utf-8").read(200) else "fulltext"
        unmarked = []
        if src == "abstract":
            unmarked = [f for f in FILES if "非全文批判" not in txt[f]]
            if unmarked:
                problems.append(f"{pid}: 仅摘要但未标注非全文批判 {unmarked}")
        # 三遍重复度
        s12 = sim(txt["pass1.md"], txt["pass2.md"])
        s13 = sim(txt["pass1.md"], txt["pass3.md"])
        s23 = sim(txt["pass2.md"], txt["pass3.md"])
        dup = max(s12, s13, s23)
        if dup > args.sim_threshold:
            problems.append(f"{pid}: 三遍相似度过高 {dup:.2f}")
        chars = {f: len(re.findall(r"[\u4e00-\u9fff]", t)) for f, t in txt.items()}
        rows.append({"pid": pid, "source": src or "unknown", "chars": chars,
                     "sim": [round(s12, 3), round(s13, 3), round(s23, 3)], "max_sim": round(dup, 3)})

    print(json.dumps({"checked": len(rows), "problems": problems}, ensure_ascii=False, indent=1))
    avg = sum(sum(r["chars"].values()) for r in rows) / max(1, len(rows))
    print(f"平均字数 {avg:.0f}；最高相似度 {max([r['max_sim'] for r in rows] or [0]):.2f}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
