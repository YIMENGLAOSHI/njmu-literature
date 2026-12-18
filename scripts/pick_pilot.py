"""挑选 20 篇试点论文（覆盖不同医院/科室，OA 全文与付费墙各若干），并抽取可读文本。

- OA 且有 pdf：pdftotext 抽正文 → critiques/_texts/<pid>.txt（标注 source=fulltext）
- 付费墙：只从 Europe PMC 取摘要 + 元数据 → critiques/_texts/<pid>.txt（标注 source=abstract）
"""
import json, os, re, subprocess, sys, collections, random
import requests

sys.path.insert(0, "/workspace/scrape/lit")
import common

ROOT = common.ROOT
PAPERS = os.path.join(ROOT, "metadata", "papers.jsonl")
CRIT = os.path.join(ROOT, "critiques")
TXT = os.path.join(CRIT, "_texts")
os.makedirs(TXT, exist_ok=True)


def slug(doi):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", doi or "")[:120]


def pick():
    papers = [json.loads(l) for l in open(PAPERS, encoding="utf-8")]
    for p in papers:
        p["pid"] = slug(p["doi"] or p["pmid"] or "")
    cands = [p for p in papers if p["pid"]]
    random.seed(20261219)

    def dept_of(p):
        ps = [m for m in p["matched_persons"] if m.get("confidence") == "high"] or p["matched_persons"]
        return (ps[0]["unit"], ps[0].get("department") or "", ps[0]["name"]) if ps else ("", "", "")

    oa = [p for p in cands if p["pdf_path"]]
    pw = [p for p in cands if p["access"] == "paywalled"]
    random.shuffle(oa)
    random.shuffle(pw)
    chosen, seen = [], set()

    def take(pool, n):
        picked = 0
        for p in pool:
            if picked >= n:
                break
            u, d, _ = dept_of(p)
            key = (u, d)
            if key in seen:
                continue
            seen.add(key)
            chosen.append(p)
            picked += 1
        # 覆盖不足时放宽
        for p in pool:
            if picked >= n:
                break
            if p in chosen:
                continue
            chosen.append(p)
            picked += 1

    take(oa, 12)
    take(pw, 8)
    return chosen


def get_abstract(p):
    q = f'EXT_ID:{p["pmid"]}' if p.get("pmid") else f'DOI:"{p["doi"]}"'
    try:
        r = requests.get("https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                         params={"query": q, "format": "json", "resultType": "core", "pageSize": 1},
                         timeout=60)
        rec = r.json()["resultList"]["result"][0]
        return rec.get("abstractText") or ""
    except Exception:
        return ""


def main():
    pilot = pick()
    out = []
    for p in pilot:
        pid = p["pid"]
        src = "abstract"
        body = ""
        if p.get("pdf_path"):
            pdf = os.path.join(ROOT, p["pdf_path"])
            try:
                r = subprocess.run(["pdftotext", "-q", pdf, "-"], capture_output=True, timeout=120)
                body = r.stdout.decode("utf-8", "ignore")
            except Exception as e:  # noqa
                body = ""
            if len(body.strip()) > 1500:
                src = "fulltext"
            else:
                body = ""
        if not body:
            body = get_abstract(p)
            src = "abstract"
        body = re.sub(r"\n{3,}", "\n\n", body)[:120000]
        with open(os.path.join(TXT, f"{pid}.txt"), "w", encoding="utf-8") as f:
            f.write(f"# SOURCE: {src}\n# TITLE: {p['title']}\n# JOURNAL: {p['journal']} ({p['year']})\n")
            f.write(f"# DOI: {p['doi']}\n# AFFILIATIONS: {' | '.join(p['affiliations'][:4])}\n")
            f.write("# MATCHED: " + "; ".join(f"{m['name']}({m['unit']}/{m.get('department','')},{m['confidence']})" for m in p["matched_persons"]) + "\n\n")
            f.write(body)
        out.append({"pid": pid, "doi": p["doi"], "title": p["title"], "journal": p["journal"],
                    "year": p["year"], "access": p["access"], "source": src,
                    "license": p["license"], "unit": p["matched_persons"][0]["unit"] if p["matched_persons"] else "",
                    "department": (p["matched_persons"][0].get("department") or "") if p["matched_persons"] else "",
                    "persons": [m["name"] for m in p["matched_persons"]], "chars": len(body)})
    json.dump(out, open(os.path.join(CRIT, "pilot_manifest.json"), "w"), ensure_ascii=False, indent=1)
    for i, o in enumerate(out, 1):
        print(f"{i:2d} {o['pid'][:42]:42s} {o['source']:8s} {o['chars']:7d} {o['unit'][:16]:16s} {o['department'][:10]:10s} {o['title'][:40]}")
    print("fulltext", sum(1 for o in out if o["source"] == "fulltext"), "abstract", sum(1 for o in out if o["source"] == "abstract"))


if __name__ == "__main__":
    main()
