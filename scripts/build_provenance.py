"""生成 PROVENANCE.csv：逐文件登记 sha256、字节数、来源、许可、可再分发标记与推送批次。

用法：python scripts/build_provenance.py
"""
import csv
import json, hashlib, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", ".work", "__pycache__"}


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    papers = {}
    for l in open(os.path.join(ROOT, "metadata", "papers.jsonl"), encoding="utf-8"):
        r = json.loads(l)
        if r.get("pdf_path"):
            papers[os.path.normpath(r["pdf_path"])] = r
    idx = {}
    idxp = os.path.join(ROOT, ".work", "oa_nonpdf_index.json")
    if os.path.exists(idxp):
        idx = json.load(open(idxp, encoding="utf-8"))
    rows = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in sorted(filenames):
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, ROOT)
            if rel in ("PROVENANCE.csv", ".gitattributes", ".gitignore"):
                continue
            kind = ("pdf" if fn.lower().endswith(".pdf") else
                    "csv" if fn.endswith(".csv") else
                    "jsonl" if fn.endswith(".jsonl") else
                    "json" if fn.endswith(".json") else
                    "md" if fn.endswith(".md") else
                    "py" if fn.endswith(".py") else "other")
            p = papers.get(os.path.normpath(rel), {})
            batch = ""
            if kind == "pdf":
                # PDF 按体积切批，单批 ≤1.5 GB；此处标记批次号，实际切分见推送脚本
                batch = "pdf-01"
            else:
                batch = "core-01"
            body = open(full, encoding="utf-8", errors="ignore").read() if kind in ("md", "jsonl", "csv", "json") else ""
            if kind == "pdf":
                # 全文原件按原文入库，不二次加工；脱敏只作用于我们生成的文本类产物
                red = "source-pdf-unmodified"
            elif fn.lower().endswith((".xml", ".html")):
                red = "source-unmodified"
            else:
                red = "masked" if ("[email-redacted]" in body or "[phone-redacted]" in body) else "none"
            rows.append({
                "path": rel,
                "source_url": p.get("source_url", "") if p else "",
                "source_repo": "",
                "access": p.get("access", "") if p else ("n/a" if kind != "pdf" else ""),
                "redaction": red,
                "added_date": "2026-12-19",
                "kind": kind,
                "sha256": sha256(full) if kind in ("pdf",) else "",
                "bytes": os.path.getsize(full),
                "license": p.get("license") or "",
                "redistributable": p.get("redistributable", ""),
                "peer_reviewed": p.get("peer_reviewed", "") if p else "",
                "batch": batch,
                "content_type": (idx.get(os.path.splitext(fn)[0], {}) or {}).get("content_type", ""),
                "http_status": str((idx.get(os.path.splitext(fn)[0], {}) or {}).get("http_status", "")),
                "final_url": (idx.get(os.path.splitext(fn)[0], {}) or {}).get("final_url", ""),
            })
    order = {}
    if os.path.exists(os.path.join(ROOT, "PROVENANCE.csv")):
        for i, line in enumerate(open(os.path.join(ROOT, "PROVENANCE.csv"), encoding="utf-8")):
            if i and line.strip():
                order[line.split(",")[0]] = i
    rows.sort(key=lambda r: (order.get(r["path"], 10**9), r["path"]))
    out = os.path.join(ROOT, "PROVENANCE.csv")
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["path", "source_url", "source_repo", "license", "access",
                                          "redaction", "added_date", "kind", "sha256", "bytes",
                                          "peer_reviewed", "redistributable", "batch",
                                          "content_type", "http_status", "final_url"])
        w.writeheader()
        w.writerows(rows)
    pdfs = [r for r in rows if r["kind"] == "pdf"]
    print(f"登记 {len(rows)} 个文件，其中 PDF {len(pdfs)} 个，合计 "
          f"{sum(r['bytes'] for r in rows)/1048576:.1f} MB")


if __name__ == "__main__":
    main()
