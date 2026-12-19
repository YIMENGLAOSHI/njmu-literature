"""OA 全文非 PDF 通道：JATS/XML → 出版社 HTML → 正文 HTML。

顺序：Europe PMC fullTextXML（仅 PMC 收录）→ ft_urls 里的 html/doi 入口 → DOI 落地页。
落盘：
  papers/oa-xml/<pid>.xml    原始字节，不转码不改写
  papers/oa-html/<pid>.html  仅正文主体（去导航/脚本/广告），保留结构与引文
  papers/oa-text/<pid>.txt   批判用纯文本，首行标明来自 pdf / html / xml
登记：.work/oa_nonpdf_index.json（path → content_type/http_status/final_url/sha256/bytes/batch）

用法：python scripts/harvest_oa_nonpdf.py --limit 100 [--only-failures]
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time

import requests
from bs4 import BeautifulSoup

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import UA  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XML = os.path.join(ROOT, "papers", "oa-xml")
HTML = os.path.join(ROOT, "papers", "oa-html")
TEXT = os.path.join(ROOT, "papers", "oa-text")
IDX = os.path.join(ROOT, ".work", "oa_nonpdf_index.json")
DROP = ["script", "style", "nav", "header", "footer", "aside", "form", "noscript", "iframe"]


def sess():
    s = requests.Session()
    s.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
    return s


def sha(b):
    return hashlib.sha256(b).hexdigest()


def body_text(markup, kind):
    soup = BeautifulSoup(markup, "lxml")
    for t in soup(DROP):
        t.decompose()
    node = soup.find("article") or soup.find("main") or soup.body or soup
    return node


def save(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)


def try_xml(s, p):
    pmcid = p.get("pmcid")
    if not pmcid:
        return None
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
    try:
        r = s.get(url, timeout=20)
    except Exception:
        return None
    if r.status_code != 200 or len(r.content) < 2048 or b"<article" not in r.content[:5000]:
        return {"http_status": r.status_code, "final_url": url, "content_type": "xml", "ok": False}
    return {"bytes": r.content, "http_status": 200, "final_url": r.url,
            "content_type": "application/xml", "ok": True, "url": url}


def try_html(s, p):
    urls = []
    try:
        for u in json.loads(p.get("ft_urls") or "[]"):
            if u.get("style") in ("html", "doi") and u.get("url"):
                urls.append(u["url"])
    except Exception:
        pass
    urls.append(p.get("source_url") or "")
    seen = set()
    last = None
    for u in urls:
        if not u or u in seen:
            continue
        seen.add(u)
        try:
            r = s.get(u, timeout=20)
        except Exception:
            continue
        last = {"http_status": getattr(r, "status_code", 0), "final_url": getattr(r, "url", u),
                "content_type": r.headers.get("Content-Type", "") if r.ok else "html", "ok": False}
        if r.status_code != 200:
            continue
        if "pdf" in (r.headers.get("Content-Type") or "").lower():
            continue
        txt = r.text or ""
        if len(txt.encode("utf-8", "ignore")) < 2048:
            continue
        node = body_text(txt, "html")
        plain = re.sub(r"\s+", " ", node.get_text(" ", strip=True))
        title = (p.get("title") or "")[:30]
        if len(plain) < 1500:
            continue
        if title and title.split(":")[0][:18].lower() not in plain.lower():
            continue
        return {"bytes": str(node).encode("utf-8"), "http_status": 200, "final_url": r.url,
                "content_type": r.headers.get("Content-Type", "text/html"), "ok": True, "url": u}
    return last


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=100)
    ap.add_argument("--only-failures", action="store_true")
    ap.add_argument("--batch", default="nonpdf-01")
    args = ap.parse_args()
    fails = set()
    fp = os.path.join(ROOT, "metadata", "oa_failures.csv")
    if os.path.exists(fp):
        for line in open(fp, encoding="utf-8-sig").read().splitlines()[1:]:
            if "," in line:
                fails.add(line.split(",")[0])
    idx = {}
    if os.path.exists(IDX):
        idx = json.load(open(IDX, encoding="utf-8"))
    todo = []
    for line in open(os.path.join(ROOT, "metadata", "papers.jsonl"), encoding="utf-8"):
        p = json.loads(line)
        if p.get("access") != "oa" or p.get("pdf_path"):
            continue
        pid = p.get("pid") or (p.get("doi") or "").replace("/", "_")
        if not pid:
            continue
        if os.path.exists(os.path.join(XML, pid + ".xml")) or os.path.exists(os.path.join(HTML, pid + ".html")):
            continue
        if args.only_failures and p.get("doi") not in fails:
            continue
        todo.append((pid, p))
    todo = todo[: args.limit]
    s = sess()
    ok = 0
    for pid, p in todo:
        got = try_xml(s, p)
        kind = "xml"
        if not got or not got.get("ok"):
            time.sleep(0.3)
            got = try_html(s, p)
            kind = "html"
        rec = {"pid": pid, "doi": p.get("doi"), "pmcid": p.get("pmcid"),
               "content_type": (got or {}).get("content_type", ""),
               "http_status": (got or {}).get("http_status", 0),
               "final_url": (got or {}).get("final_url", ""),
               "batch": args.batch, "ok": bool(got and got.get("ok"))}
        if rec["ok"]:
            ext = "xml" if kind == "xml" else "html"
            path = os.path.join(XML if kind == "xml" else HTML, f"{pid}.{ext}")
            data = got["bytes"]
            if not re.search(rb"%PDF", data[:8]):
                save(path, data)
                node = body_text(data.decode("utf-8", "ignore"), ext)
                plain = node.get_text("\n", strip=True) if hasattr(node, "get_text") else ""
                os.makedirs(TEXT, exist_ok=True)
                with open(os.path.join(TEXT, pid + ".txt"), "w", encoding="utf-8") as f:
                    f.write(f"# SOURCE: {ext}\n# DOI: {p.get('doi')}\n"
                            f"# TITLE: {p.get('title')}\n# URL: {rec['final_url']}\n\n{plain}")
                rec.update({"path": os.path.relpath(path, ROOT),
                            "bytes": os.path.getsize(path), "sha256": sha(data),
                            "text_chars": len(plain),
                            "redaction": "source-unmodified"})
                ok += 1
        idx[pid] = rec
        print(f"{pid[:44]:44} {rec['content_type'][:24]:24} {rec['http_status']:3} "
              f"{'OK' if rec['ok'] else 'FAIL'} {rec['bytes'] if rec['ok'] else ''}")
        if True:
            json.dump(idx, open(IDX, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        time.sleep(0.4)
    os.makedirs(os.path.dirname(IDX), exist_ok=True)
    json.dump(idx, open(IDX, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"\n本轮 {len(todo)} 篇，成功 {ok} 篇；索引 {IDX}")


if __name__ == "__main__":
    main()
