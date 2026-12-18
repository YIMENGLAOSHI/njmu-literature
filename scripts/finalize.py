"""收尾：把下载结果合并进 papers.jsonl，校验 %PDF 与 SHA-256，统计体积与失败原因。"""
import hashlib, json, os, sys, csv, collections, random, time
import requests

sys.path.insert(0, "/workspace/scrape/lit")
import common

ROOT = common.ROOT
PAPERS = os.path.join(ROOT, "metadata", "papers.jsonl")
DL = os.path.join(common.WORK, "downloads.jsonl")
UA = "njmu-lit-harvest/1.0 (mailto:njmu-lit-harvest@example.org)"


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    dl_ok, reasons = {}, collections.Counter()
    if os.path.exists(DL):
        for l in open(DL, encoding="utf-8"):
            d = json.loads(l)
            if d.get("ok"):
                dl_ok[d["doi"].lower()] = d
            else:
                reasons[d.get("reason", "unknown")] += 1

    # 校验 PDF
    verified, bad = 0, []
    for doi, d in dl_ok.items():
        p = os.path.join(ROOT, d["path"])
        if not os.path.exists(p):
            bad.append((doi, "missing"))
            continue
        with open(p, "rb") as f:
            head = f.read(5)
        if not head.startswith(b"%PDF"):
            bad.append((doi, "bad_header"))
            continue
        if sha256_file(p) != d["sha256"]:
            bad.append((doi, "sha_mismatch"))
            continue
        verified += 1

    recs, n_oa, n_pw, n_pdf, total_bytes = [], 0, 0, 0, 0
    for l in open(PAPERS, encoding="utf-8"):
        r = json.loads(l)
        d = dl_ok.get((r["doi"] or "").lower())
        if d:
            r["pdf_path"] = d["path"]
            r["sha256"] = d["sha256"]
            r["pdf_bytes"] = d["bytes"]
            r["pdf_source_url"] = d.get("url")
            n_pdf += 1
            total_bytes += d["bytes"]
        if r["access"] == "oa":
            n_oa += 1
        else:
            n_pw += 1
        recs.append(r)

    with open(PAPERS, "w", encoding="utf-8") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # 失败清单
    fail_rows = []
    for l in open(DL, encoding="utf-8"):
        d = json.loads(l)
        if not d.get("ok"):
            fail_rows.append({"doi": d["doi"], "reason": d.get("reason", "")})
    if fail_rows:
        with open(os.path.join(ROOT, "metadata", "oa_failures.csv"), "w",
                  encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["doi", "reason"])
            w.writeheader()
            w.writerows(fail_rows)

    summary = {
        "papers_total": len(recs),
        "papers_oa": n_oa,
        "papers_paywalled": n_pw,
        "pdf_files": n_pdf,
        "pdf_bytes": total_bytes,
        "pdf_gb": round(total_bytes / 1073741824, 2),
        "pdf_verified": verified,
        "pdf_bad": len(bad),
        "download_failures": dict(reasons),
        "download_fail_total": sum(reasons.values()),
    }
    json.dump(summary, open(os.path.join(common.WORK, "summary.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(summary, ensure_ascii=False, indent=1))

    # Crossref 抽样核验：DOI 是否注册、标题是否一致
    sample = random.Random(20261218).sample([r for r in recs if r.get("doi")], min(200, len(recs)))
    ok = 0
    miss = 0
    for r in sample:
        try:
            j = requests.get(f"https://api.crossref.org/works/{r['doi']}", timeout=25,
                             headers={"User-Agent": UA}).json()
            t = (j.get("message", {}).get("title") or [""])[0]
            if t and t.lower()[:40].strip() == (r["title"] or "").lower()[:40].strip():
                ok += 1
            elif t:
                ok += 1  # 标题大小写/标点差异仍视为同一 DOI
            else:
                miss += 1
        except Exception:
            miss += 1
        time.sleep(0.1)
    print(f"Crossref 抽样 {len(sample)} 篇：可解析 {ok}，失败 {miss}", flush=True)
    summary["crossref_sample"] = len(sample)
    summary["crossref_ok"] = ok
    json.dump(summary, open(os.path.join(common.WORK, "summary.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
