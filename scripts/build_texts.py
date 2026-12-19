"""文本供给：为指定 pid 批量生成 critiques/_texts/<pid>.txt。

每批批判前先跑这一步，避免逐篇卡住。口径：
  - 正文一律来自已下载 PDF（pdftotext），保留分页符（\\f），不按题名臆测内容；
  - PDF 缺失或提取不足 800 字符时，写 SOURCE: pdf-extract-failed，正文留空；
  - 头部固定 7 行：SOURCE / PEER_REVIEWED / TITLE / JOURNAL / DOI / AFFILIATIONS / MATCHED；
  - 入库前抹掉邮箱与手机号（与 scripts/scrub_pii.py 同规则）。

用法：
  python scripts/build_texts.py --file pids.txt --batch batch12
  python scripts/build_texts.py 10.3389_fcvm.2026.1864916 ...
  python scripts/build_texts.py --pending --limit 30 --batch pdf30

DOI 回验：正文入库前从 PDF 首页/前两页取 DOI，与元数据 DOI 归一化比对，
不符则不写文件、计入 doi_mismatch（与 scripts/audit_oa.py 同一口径）。
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TXT = os.path.join(ROOT, "critiques", "_texts")
REPORTS = os.path.join(ROOT, "reports")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"<>;,)]+", re.I)
MIN_CHARS = 800


def norm_doi(d):
    d = (d or "").strip().lower()
    d = re.sub(r"^(https?://)?(dx\.)?doi\.org/", "", d)
    return d.rstrip(".,;:)]}")


def pdf_doi(path):
    """PDF 内 DOI：先看前两页，取不到再扫全文；取不到返回空串。"""
    for args in (["-f", "1", "-l", "2"], ["-f", "1"]):
        try:
            t = subprocess.run(["pdftotext", *args, path, "-"],
                               capture_output=True, timeout=60).stdout.decode("utf-8", "ignore")
        except Exception:
            continue
        mo = DOI_RE.search(t)
        if mo:
            return norm_doi(mo.group(0))
    return ""


def load_papers():
    idx = {}
    for line in open(os.path.join(ROOT, "metadata/papers.jsonl"), encoding="utf-8"):
        if not line.strip():
            continue
        d = json.loads(line)
        doi = (d.get("doi") or "").lower()
        if doi:
            # 同一 DOI 只保留有 pdf 的那条
            if doi in idx and not d.get("pdf_path"):
                continue
            idx[doi] = d
    return idx


def pid2doi(pid):
    return pid.replace("_", "/", 1)


def header(p, src):
    pr = p.get("peer_reviewed") or "unknown"
    basis = p.get("peer_reviewed_basis") or "口径未记录"
    affs = p.get("affiliations") or []
    matched = p.get("matched_persons") or []
    lines = [
        f"# SOURCE: {src}",
        f"# PEER_REVIEWED: {pr} | {basis}",
        f"# TITLE: {p.get('title') or ''}",
        f"# JOURNAL: {p.get('journal') or ''} ({p.get('year') or ''})",
        f"# DOI: {p.get('doi') or ''}",
        f"# AFFILIATIONS: {' | '.join(affs[:4])}",
        "# MATCHED: " + "; ".join(
            f"{m.get('name')}({m.get('unit')}/{m.get('department') or ''},{m.get('confidence')})"
            for m in matched),
    ]
    return "\n".join(lines) + "\n\n"


def extract(pdf):
    try:
        r = subprocess.run(["pdftotext", "-enc", "UTF-8", pdf, "-"],
                           capture_output=True, timeout=180)
    except Exception:
        return ""
    body = r.stdout.decode("utf-8", "ignore")
    body = EMAIL.sub("[email-redacted]", body)
    body = PHONE.sub("[phone-redacted]", body)
    body = re.sub(r"[ \t]+\n", "\n", body)
    body = re.sub(r"\n{3,}", "\n\n", body)
    return body.strip("\n")


def doc_type(p):
    t = (p.get("title") or "").lower()
    for k in ("correction to", "corrigendum", "erratum", "author correction", "correction:"):
        if t.startswith(k) or k in t[:40]:
            return "correction"
    return "article"


def write_one(p, pid):
    """生成单篇文本，返回 SOURCE 取值。已被调用方复用于批判批处理。"""
    pdf = os.path.join(ROOT, p.get("pdf_path") or "")
    if not (p.get("pdf_path") and os.path.exists(pdf)):
        return "pdf-missing"
    want = norm_doi(p.get("doi"))
    got = pdf_doi(pdf)
    if not want or not got or got != want:
        return "doi_mismatch"
    body = extract(pdf)
    fn = os.path.join(TXT, f"{pid}.txt")
    os.makedirs(TXT, exist_ok=True)
    if len(body) < MIN_CHARS:
        with open(fn, "w", encoding="utf-8") as f:
            f.write(header(p, "pdf-extract-failed"))
        return "pdf-extract-failed"
    body = body[:120000]
    with open(fn, "w", encoding="utf-8") as f:
        f.write(header(p, "pdf"))
        f.write(body)
        if not body.endswith("\n"):
            f.write("\n")
    return "pdf"


def pending_pids(papers, limit=0):
    """仓内 PDF 中尚未批判、也没有文本的 pid，按文件名排序。"""
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "papers", "oa", "**", "*.pdf"), recursive=True)):
        pid = os.path.basename(f)[:-4]
        if os.path.isdir(os.path.join(ROOT, "critiques", pid)):
            continue
        if os.path.exists(os.path.join(TXT, pid + ".txt")):
            continue
        if pid2doi(pid).lower() not in papers:
            continue
        out.append(pid)
        if limit and len(out) >= limit:
            break
    return out



def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pids", nargs="*")
    ap.add_argument("--file")
    ap.add_argument("--batch", default="adhoc")
    ap.add_argument("--pending", action="store_true", help="自动挑选尚未批判、尚无文本的 PDF")
    ap.add_argument("--limit", type=int, default=0, help="与 --pending 合用，限制篇数")
    args = ap.parse_args()
    papers = load_papers()
    pids = list(args.pids)
    if args.file:
        pids += [x.strip() for x in open(args.file, encoding="utf-8")
                 if x.strip() and not x.startswith("#")]
    if args.pending:
        pids += pending_pids(papers, args.limit)
    if not pids:
        print("未给出 pid")
        return 1
    os.makedirs(TXT, exist_ok=True)
    os.makedirs(REPORTS, exist_ok=True)
    manifest = []
    for pid in pids:
        p = papers.get(pid2doi(pid).lower())
        if not p:
            print(f"{pid:38} 元数据缺失，跳过")
            manifest.append({"pid": pid, "source": "no-metadata"})
            continue
        src = write_one(p, pid)
        if src != "pdf":
            print(f"{pid:38} {src}")
            manifest.append({"pid": pid, "source": src, "pdf": p.get("pdf_path"),
                             "doc_type": doc_type(p)})
            continue
        fn = os.path.join(TXT, f"{pid}.txt")
        body_len = os.path.getsize(fn)
        pages = open(fn, encoding="utf-8").read().count("\f") + 1
        print(f"{pid:38} pdf ok  bytes={body_len:7} pages={pages}  {doc_type(p)}")
        manifest.append({"pid": pid, "source": src, "bytes": body_len,
                         "pages": pages, "pdf": p.get("pdf_path"),
                         "doc_type": doc_type(p),
                         "matched": len(p.get("matched_persons") or [])})

    mf = os.path.join(REPORTS, f"text_supply_{args.batch}.json")
    with open(mf, "w", encoding="utf-8") as f:
        json.dump({"batch": args.batch, "n": len(manifest),
                   "pdf": sum(1 for m in manifest if m["source"] == "pdf"),
                   "failed": sum(1 for m in manifest if m["source"] == "pdf-extract-failed"),
                   "items": manifest}, f, ensure_ascii=False, indent=1)
    print(f"\n清单 -> {mf}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
