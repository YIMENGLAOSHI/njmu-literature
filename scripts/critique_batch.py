"""批判批次管理：从未完成的论文中取下一批，抽取文本并输出批次清单（支持断点续跑）。

用法：python critique_batch.py --size 20 [--kind fulltext|abstract|any]
完成状态记录在 critiques/.state.json（review 阶段由 critique_index.py 汇总写入）。
"""
import argparse, json, os, re, subprocess, sys
import requests

sys.path.insert(0, "/workspace/scrape/lit")
import common

ROOT = common.ROOT
PAPERS = os.path.join(ROOT, "metadata", "papers.jsonl")
CRIT = os.path.join(ROOT, "critiques")
TXT = os.path.join(CRIT, "_texts")
BATCH = os.path.join(CRIT, "_batches")
os.makedirs(TXT, exist_ok=True)
os.makedirs(BATCH, exist_ok=True)


def slug(s):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s or "")[:120]


def get_abstract(p):
    q = f'EXT_ID:{p["pmid"]}' if p.get("pmid") else f'DOI:"{p["doi"]}"'
    try:
        r = requests.get("https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                         params={"query": q, "format": "json", "resultType": "core", "pageSize": 1},
                         timeout=60)
        return r.json()["resultList"]["result"][0].get("abstractText") or ""
    except Exception:
        return ""


def ensure_text(p, pid):
    fn = os.path.join(TXT, f"{pid}.txt")
    if os.path.exists(fn):
        head = open(fn, encoding="utf-8").read(120)
        if "SOURCE:" in head:
            return "fulltext" if "SOURCE: fulltext" in head else "abstract"
    src, body = "abstract", ""
    if p.get("pdf_path"):
        pdf = os.path.join(ROOT, p["pdf_path"])
        try:
            r = subprocess.run(["pdftotext", "-q", pdf, "-"], capture_output=True, timeout=120)
            body = r.stdout.decode("utf-8", "ignore")
        except Exception:
            body = ""
        if len(body.strip()) > 1500:
            src = "fulltext"
        else:
            body = ""
    if not body:
        body = get_abstract(p)
        src = "abstract"
    body = re.sub(r"\n{3,}", "\n\n", body)[:120000]
    with open(fn, "w", encoding="utf-8") as f:
        f.write(f"# SOURCE: {src}\n# TITLE: {p['title']}\n# JOURNAL: {p['journal']} ({p['year']})\n")
        f.write(f"# DOI: {p['doi']}\n# AFFILIATIONS: {' | '.join(p['affiliations'][:4])}\n")
        f.write("# MATCHED: " + "; ".join(
            f"{m['name']}({m['unit']}/{m.get('department','')},{m['confidence']})" for m in p["matched_persons"]) + "\n\n")
        f.write(body)
    return src


def select_balanced(pool, size):
    """单位/科室均衡：单位间轮转，单位内科室轮转，同科室按年份倒序。"""
    by_unit = {}
    for p in pool:
        m = (p["matched_persons"] or [{}])[0]
        u = m.get("unit") or "未标注单位"
        d = m.get("department") or "未标注科室"
        by_unit.setdefault(u, {}).setdefault(d, []).append(p)
    for u in by_unit:
        for d in by_unit[u]:
            by_unit[u][d].sort(key=lambda x: -(x["year"] or 0))
    units = sorted(by_unit, key=lambda u: -sum(len(v) for v in by_unit[u].values()))
    # 单位内科室按“论文数多的优先”排一轮，之后轮转
    dept_order = {u: sorted(by_unit[u], key=lambda d: -len(by_unit[u][d])) for u in units}
    ptr = {u: {d: 0 for d in dept_order[u]} for u in units}
    cursor = {u: 0 for u in units}
    chosen, used = [], set()
    while len(chosen) < size:
        progressed = False
        for u in units:
            if len(chosen) >= size:
                break
            ds = dept_order[u]
            tries = 0
            while tries < len(ds):
                d = ds[cursor[u] % len(ds)]
                cursor[u] += 1
                tries += 1
                lst = by_unit[u][d]
                while ptr[u][d] < len(lst) and lst[ptr[u][d]]["pid"] in used:
                    ptr[u][d] += 1
                if ptr[u][d] < len(lst):
                    p = lst[ptr[u][d]]
                    ptr[u][d] += 1
                    used.add(p["pid"])
                    chosen.append(p)
                    progressed = True
                    break
        if not progressed:
            break
    return chosen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", type=int, default=20)
    ap.add_argument("--kind", default="any")
    ap.add_argument("--strategy", default="balanced", choices=["balanced", "recent"])
    ap.add_argument("--queue", default="all", choices=["all", "reps", "rest"],
                    help="reps=只取代表作清单；rest=代表作之外的论文")
    args = ap.parse_args()

    st = json.load(open(os.path.join(CRIT, ".state.json"))) if os.path.exists(os.path.join(CRIT, ".state.json")) else {"done": []}
    done = set(st.get("done", []))
    papers = [json.loads(l) for l in open(PAPERS, encoding="utf-8")]
    for p in papers:
        p["pid"] = slug(p.get("doi") or p.get("pmid") or "")
    # 排除已完成、已建目录、已进入历史批次的论文
    used_before = set(done)
    for f in os.listdir(BATCH) if os.path.isdir(BATCH) else []:
        if f.startswith("batch_"):
            try:
                used_before.update(x["pid"] for x in json.load(open(os.path.join(BATCH, f))))
            except Exception:
                pass
    pool = [p for p in papers if p["pid"] and p["pid"] not in used_before
            and not os.path.isdir(os.path.join(CRIT, p["pid"]))]
    if args.queue != "all":
        rep_path = os.path.join(ROOT, "metadata", "representatives.jsonl")
        rep_pids = set()
        if os.path.exists(rep_path):
            for l in open(rep_path, encoding="utf-8"):
                r = json.loads(l)
                rep_pids.add(slug(r.get("doi") or r.get("pmid") or ""))
        pool = [p for p in pool if (p["pid"] in rep_pids) == (args.queue == "reps")]
        if args.queue == "reps" and len(pool) < args.size:
            rest = [p for p in papers if p["pid"] and p["pid"] not in used_before
                    and not os.path.isdir(os.path.join(CRIT, p["pid"])) and p["pid"] not in rep_pids]
            print(f"代表作队列剩 {len(pool)} 篇，不足则用其余论文补齐")
            pool = pool + rest
    if args.kind == "fulltext":
        pool = [p for p in pool if p.get("pdf_path")]
    elif args.kind == "abstract":
        pool = [p for p in pool if p["access"] == "paywalled"]

    if args.strategy == "balanced":
        chosen = select_balanced(pool, args.size)
    else:
        pool.sort(key=lambda p: -(p["year"] or 0))
        chosen = pool[: args.size]
    out = []
    for p in chosen:
        src = ensure_text(p, p["pid"])
        out.append({"pid": p["pid"], "source": src, "title": p["title"], "journal": p["journal"],
                    "year": p["year"], "access": p["access"],
                    "unit": (p["matched_persons"] or [{}])[0].get("unit", ""),
                    "dept": (p["matched_persons"] or [{}])[0].get("department", "")})
    n = len([f for f in os.listdir(BATCH) if f.startswith("batch_")]) + 1
    json.dump(out, open(os.path.join(BATCH, f"batch_{n:02d}.json"), "w"), ensure_ascii=False, indent=1)
    # 给本批文本补 PEER_REVIEWED 头行，供批判时直接引用版本状态
    pmap = {p["pid"]: p for p in papers}
    for it in out:
        f = os.path.join(CRIT, "_texts", it["pid"] + ".txt")
        if not os.path.isfile(f):
            continue
        t = open(f, encoding="utf-8").read()
        if "# PEER_REVIEWED:" in t:
            continue
        p = pmap.get(it["pid"], {})
        lines = t.split("\n")
        lines.insert(1, f"# PEER_REVIEWED: {p.get('peer_reviewed', 'unknown')} | {p.get('peer_reviewed_basis', '')}")
        open(f, "w", encoding="utf-8").write("\n".join(lines))
    print(json.dumps({"batch": n, "n": len(out), "manifest": os.path.join(BATCH, f"batch_{n:02d}.json")}, ensure_ascii=False))
    for i, o in enumerate(out, 1):
        print(f"{i:2d} {o['pid'][:44]:44s} {o['source']:8s} {o['unit'][:14]:14s} {o['dept'][:8]:8s} {o['title'][:44]}")


if __name__ == "__main__":
    main()
