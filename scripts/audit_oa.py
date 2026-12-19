"""OA 全文完整性审计：逐篇比对元数据 DOI 与全文内 DOI。

用法：python scripts/audit_oa.py <repo_root> <papers_glob> <manifest_prefix>
不符者移入 papers/_quarantine/，输出 reports/oa_integrity_audit.md
"""
import glob
import json
import os
import re
import subprocess
import sys

DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"<>;,)]+", re.I)


def norm(d):
    d = (d or "").strip().lower()
    d = re.sub(r"^(https?://)?(dx\.)?doi\.org/", "", d)
    return d.rstrip(".,;")


def load_meta(path):
    m = {}
    for l in open(path, encoding="utf-8"):
        if not l.strip():
            continue
        r = json.loads(l)
        pid = str(r.get("pid") or r.get("pmid") or "")
        if not pid:
            continue
        if r.get("pdf_path"):
            f = os.path.basename(r["pdf_path"]).split(".")[0]
            m[f] = norm(r.get("doi"))
        else:
            m[pid] = norm(r.get("doi"))
    return m


def doi_from_xml(p):
    txt = open(p, "rb").read().decode("utf-8", "ignore")[:200000]
    mo = re.search(r'pub-id-type="doi"[^>]*>\s*([^<\s]+)', txt)
    if mo:
        return norm(mo.group(1))
    mo = DOI_RE.search(txt)
    return norm(mo.group(0)) if mo else ""


def doi_from_pdf(p):
    try:
        t = subprocess.run(["pdftotext", "-f", "1", "-l", "2", p, "-"],
                           capture_output=True, text=True, timeout=30).stdout
    except Exception:
        return ""
    mo = DOI_RE.search(t)
    return norm(mo.group(0)) if mo else ""


def main():
    root, meta_path = sys.argv[1], sys.argv[2]
    meta = load_meta(os.path.join(root, meta_path))
    files = sorted(glob.glob(os.path.join(root, "papers", "oa", "*.*")))
    files = [f for f in files if f.endswith((".pdf", ".xml"))]
    qdir = os.path.join(root, "papers", "_quarantine")
    os.makedirs(qdir, exist_ok=True)
    ok, mism, unk, moved = 0, [], [], []
    for f in files:
        pid = os.path.basename(f).split(".")[0]
        want = meta.get(pid, "")
        got = doi_from_xml(f) if f.endswith(".xml") else doi_from_pdf(f)
        if not want:
            unk.append((pid, "no_meta_doi", got))
            continue
        if not got:
            unk.append((pid, "no_doi_in_file", ""))
            continue
        if got == want:
            ok += 1
        else:
            mism.append((pid, want, got))
            dst = os.path.join(qdir, os.path.basename(f))
            os.rename(f, dst)
            moved.append(os.path.basename(f))
    rep = os.path.join(root, "reports", "oa_integrity_audit.md")
    with open(rep, "w", encoding="utf-8") as fh:
        fh.write(f"# OA 全文完整性审计\n\n| 指标 | 值 |\n|---|---:|\n")
        fh.write(f"| 总数 | {len(files)} |\n| DOI 一致 | {ok} |\n| DOI 不符（已隔离） | {len(mism)} |\n"
                 f"| 无法判定 | {len(unk)} |\n")
        fh.write("\n## DOI 不符明细\n\n| pid | 元数据 DOI | 文件内 DOI |\n|---|---|---|\n")
        for pid, want, got in mism[:80]:
            fh.write(f"| {pid} | {want} | {got} |\n")
        fh.write("\n## 无法判定\n\n| pid | 原因 | 文件内 DOI |\n|---|---|---|\n")
        for pid, why, got in unk[:80]:
            fh.write(f"| {pid} | {why} | {got} |\n")
    print(json.dumps({"total": len(files), "ok": ok, "mismatch": len(mism), "unknown": len(unk),
                      "quarantined": len(moved)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
