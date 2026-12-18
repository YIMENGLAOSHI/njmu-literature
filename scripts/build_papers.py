"""汇总 metadata/papers.jsonl：把 Europe PMC 记录、名册匹配证据合并为交付元数据。

字段（对齐交付口径）：doi、pmid、title、journal、year、authors、affiliations、
oa_status、license、source_url、pdf_path、sha256；附加 pmcid、matched_persons、
access、redistributable。
"""
import json, os, sqlite3, sys, collections

sys.path.insert(0, "/workspace/scrape/lit")
import common

DB = os.path.join(common.WORK, "epmc.db")
OUT = common.ROOT
CONF_OK = {"high", "medium", "low"}

CC_OK = ("cc by", "cc-by", "cc0", "cc by-nc", "cc-by-nc", "cc by-nc-nd", "cc-by-nc-nd",
         "cc by-nc-sa", "cc-by-nc-sa", "cc by-sa", "cc-by-sa")


def load_matches():
    persons = []
    with open(os.path.join(OUT, "metadata", "author_matches.jsonl"), encoding="utf-8") as f:
        for l in f:
            persons.append(json.loads(l))
    return persons


def split_authors(s):
    if not s:
        return []
    parts = [x.strip() for x in s.split(",")]
    return [p for p in parts if p]


def main():
    persons = load_matches()
    conf = {(p["name"], p["unit"]): p for p in persons}
    # 以 (name, unit) 为键索引，避免同名不同单位混淆
    pp = collections.defaultdict(list)  # eid -> [match]
    with open(os.path.join(OUT, "metadata", "person_papers.jsonl"), encoding="utf-8") as f:
        for l in f:
            r = json.loads(l)
            # 只保留高/中置信人 + 强证据链路
            p = conf.get((r["name"], r["unit"])) or {}
            if p.get("match_confidence") not in ("high", "medium"):
                continue
            if not r.get("strong"):
                continue
            pp[r["eid"]].append(r)

    con = sqlite3.connect(DB)
    rows = con.execute("""SELECT eid,pmid,doi,pmcid,title,journal,year,oa,in_pmc,has_pdf,
                          pub_date,ft_urls,author_count,author_string,license FROM papers""").fetchall()
    meta = {r[0]: r for r in rows}

    out = []
    n_oa = 0
    for eid, links in pp.items():
        m = meta.get(eid)
        if not m:
            continue
        oa_flag = (m[7] or "").upper() == "Y"
        lic = (m[14] or "").strip()
        affs = []
        for l in links:
            a = (l.get("affiliation") or "").strip()
            if a and a not in affs:
                affs.append(a)
        mp = []
        seen = set()
        for l in links:
            key = (l["name"], l["unit"])
            if key in seen:
                continue
            seen.add(key)
            p = conf.get(key)
            mp.append({
                "name": l["name"], "unit": l["unit"], "department": l.get("department", ""),
                "unit_hit": l["unit_hit"], "dept_hit": l["dept_hit"],
                "full_name": l["full_name"],
                "confidence": (p or {}).get("match_confidence", ""),
                "method": (p or {}).get("match_method", ""),
            })
        pr, pr_note = common.peer_reviewed((m[2] or "").lower(), m[1], m[3], m[5])
        rec = {
            "doi": (m[2] or "").lower() or None,
            "pmid": m[1] or None,
            "pmcid": m[3] or None,
            "title": m[4],
            "journal": m[5],
            "year": m[6],
            "authors": split_authors(m[13]),
            "affiliations": affs[:8],
            "oa_status": "oa" if oa_flag else "closed",
            "license": lic or None,
            "source_url": (f"https://doi.org/{m[2]}" if m[2] else
                           (f"https://europepmc.org/article/MED/{m[1]}" if m[1] else "")),
            "pdf_path": None,
            "sha256": None,
            "access": "oa" if oa_flag else "paywalled",
            "redistributable": "yes" if (oa_flag and lic.lower().startswith(CC_OK)) else "no",
            "peer_reviewed": "unknown" if pr is None else ("true" if pr else "false"),
            "peer_reviewed_basis": pr_note,
            "matched_persons": mp,
            "ft_urls": m[11] or "[]",
        }
        out.append(rec)
        if oa_flag:
            n_oa += 1
    out.sort(key=lambda x: (x["year"] or 0), reverse=True)
    os.makedirs(os.path.join(OUT, "metadata"), exist_ok=True)
    with open(os.path.join(OUT, "metadata", "papers.jsonl"), "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("总论文", len(rows), "命中名册论文", len(out), "其中 OA", n_oa, flush=True)
    print("付费墙", len(out) - n_oa, flush=True)


if __name__ == "__main__":
    main()
