"""OA 全文下载：Unpaywall / Europe PMC 给出的 OA 定位 → 下载 PDF → 校验 %PDF 与 SHA-256。

只处理 access=oa 的记录；付费墙记录一律不下载。分批执行，可累积计数。
用法：python download_oa.py --limit-files 300 --limit-mb 800
"""
import argparse, hashlib, json, os, re, sys, threading, time
from urllib.parse import urlparse
import requests

sys.path.insert(0, "/workspace/scrape/lit")
import common

ROOT = common.ROOT
PAPERS = os.path.join(ROOT, "metadata", "papers.jsonl")
DL = os.path.join(common.WORK, "downloads.jsonl")
BLOCK = os.path.join(common.WORK, "hosts_blocked.json")
UPCACHE = os.path.join(common.WORK, "unpaywall")
os.makedirs(UPCACHE, exist_ok=True)
os.makedirs(os.path.join(ROOT, "papers", "oa"), exist_ok=True)
os.makedirs(os.path.join(ROOT, "papers", "other"), exist_ok=True)

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
EMAIL = "njmu-lit-harvest@example.org"
# 在当前数据中心网络下被 Cloudflare/Bot 校验拦截或稳定 403 的主机
DENY_HOSTS = (
    "pmc.ncbi.nlm.nih.gov", "www.ncbi.nlm.nih.gov", "europepmc.org",
    "onlinelibrary.wiley.com", "downloads.hindawi.com", "www.sciencedirect.com",
    "www.tandfonline.com",
)
_lock = threading.Lock()


def up(doi):
    fn = os.path.join(UPCACHE, doi.replace("/", "_") + ".json")
    if os.path.exists(fn):
        try:
            return json.load(open(fn))
        except Exception:
            pass
    for i in range(2):
        try:
            r = requests.get(f"https://api.unpaywall.org/v2/{doi}",
                             params={"email": EMAIL}, timeout=40,
                             headers={"User-Agent": UA})
            if r.status_code == 404:
                d = {"is_oa": False}
            else:
                r.raise_for_status()
                d = r.json()
            json.dump(d, open(fn, "w"))
            time.sleep(0.15)
            return d
        except Exception:
            time.sleep(2)
    return None


def candidates(rec, u):
    urls = []
    if u and u.get("oa_locations"):
        locs = sorted(u["oa_locations"], key=lambda x: 0 if x.get("host_type") == "publisher" else 1)
        for l in locs:
            for k in ("url_for_pdf", "url"):
                v = l.get(k)
                if v and v not in urls:
                    urls.append(v)
    for f in rec.get("_ft") or []:
        if f.get("style") == "pdf" and f.get("code") in ("OA", "F") and f.get("url") not in urls:
            urls.append(f["url"])
    if rec.get("doi"):
        urls.append("https://doi.org/" + rec["doi"])
    # 已知在数据中心 IP 下必返 HTML/403 的主机直接跳过，节省时间
    urls = [x for x in urls if not any(h in x for h in DENY_HOSTS)]
    return urls[:5]


def dl(url, dest_tmp):
    try:
        r = requests.get(url, timeout=(10, 40), stream=True, allow_redirects=True,
                         headers={"User-Agent": UA, "Accept": "application/pdf,text/html;q=0.8,*/*;q=0.5"})
    except requests.exceptions.Timeout:
        return None, "timeout"
    except Exception as e:  # noqa
        return None, "conn_error:" + type(e).__name__
    if r.status_code == 403:
        return None, "http_403"
    if r.status_code == 404:
        return None, "http_404"
    if r.status_code >= 400:
        return None, f"http_{r.status_code}"
    ct = (r.headers.get("Content-Type") or "").lower()
    h = hashlib.sha256()
    n = 0
    first = b""
    with open(dest_tmp, "wb") as f:
        for chunk in r.iter_content(65536):
            if not chunk:
                continue
            if n == 0:
                first = chunk[:8]
            n += len(chunk)
            h.update(chunk)
            f.write(chunk)
            if n > 80 * 1024 * 1024:
                break
    if not first.startswith(b"%PDF"):
        try:
            os.remove(dest_tmp)
        except OSError:
            pass
        if "html" in ct:
            return None, "not_pdf_html"
        return None, "not_pdf"
    if n < 20000:
        try:
            os.remove(dest_tmp)
        except OSError:
            pass
        return None, "too_small"
    return (h.hexdigest(), n, dest_tmp), None


def slug(doi):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", doi)[:120]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit-files", type=int, default=300)
    ap.add_argument("--limit-mb", type=float, default=800.0)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--min-year", type=int, default=0)
    args = ap.parse_args()

    done = set()
    if os.path.exists(DL):
        for l in open(DL, encoding="utf-8"):
            try:
                d = json.loads(l)
                if d.get("ok"):
                    done.add(d["doi"])
            except Exception:
                pass

    recs = []
    for l in open(PAPERS, encoding="utf-8"):
        r = json.loads(l)
        if r["access"] != "oa" or not r["doi"]:
            continue
        if (r["year"] or 0) < args.min_year:
            continue
        if r["doi"] in done:
            continue
        try:
            r["_ft"] = json.loads(r.get("ft_urls") or "[]")
        except Exception:
            r["_ft"] = []
        recs.append(r)
    # 优先近期论文
    recs.sort(key=lambda x: -(x["year"] or 0))
    # 每个 DOI 只需一次；按期刊分散避免单站压力
    todo, seen = [], set()
    for r in recs:
        if r["doi"] in seen:
            continue
        seen.add(r["doi"])
        todo.append(r)
    print("待下载候选", len(todo), flush=True)

    state = {"files": 0, "mb": 0.0, "stop": False, "ok": 0, "fail": 0}
    reasons = {}
    blocked = {}
    if os.path.exists(BLOCK):
        try:
            blocked = json.load(open(BLOCK))
        except Exception:
            blocked = {}
    out_f = open(DL, "a", encoding="utf-8")

    def host(u):
        try:
            return urlparse(u).netloc.lower()
        except Exception:
            return ""

    def mark_fail(u, err):
        h = host(u)
        # 仅对确定性拒绝（403）累计封禁，且阈值高，避免误伤可用站点
        if not h or err != "http_403":
            return
        blocked[h] = blocked.get(h, 0) + 1

    def work(rec):
        if state["stop"]:
            return
        doi = rec["doi"]
        u = up(doi)
        urls = [x for x in candidates(rec, u) if blocked.get(host(x), 0) < 8]
        if not urls:
            with _lock:
                state["fail"] += 1
                rs = "host_blocked" if candidates(rec, u) else "no_oa_url"
                reasons[rs] = reasons.get(rs, 0) + 1
                out_f.write(json.dumps({"doi": doi, "ok": False, "reason": rs,
                                        "oa_status": (u or {}).get("oa_status")}, ensure_ascii=False) + "\n")
                out_f.flush()
            return
        last = "no_success"
        for url in urls:
            tmp = os.path.join(common.WORK, "tmp_" + slug(doi) + ".pdf")
            got, err = dl(url, tmp)
            if got:
                sha, n, _ = got
                y = rec["year"] or 0
                d = os.path.join(ROOT, "papers", "oa", str(y))
                os.makedirs(d, exist_ok=True)
                dest = os.path.join(d, slug(doi) + ".pdf")
                os.replace(tmp, dest)
                rel = os.path.relpath(dest, ROOT)
                with _lock:
                    state["files"] += 1
                    state["mb"] += n / 1048576
                    state["ok"] += 1
                    out_f.write(json.dumps({"doi": doi, "ok": True, "path": rel, "sha256": sha,
                                            "bytes": n, "url": url, "license": rec.get("license")},
                                           ensure_ascii=False) + "\n")
                    out_f.flush()
                    if state["files"] >= args.limit_files or state["mb"] >= args.limit_mb:
                        state["stop"] = True
                return
            last = err or "no_success"
            with _lock:
                mark_fail(url, err)
            if err in ("not_pdf_html", "http_404"):
                continue
        with _lock:
            state["fail"] += 1
            reasons[last] = reasons.get(last, 0) + 1
            out_f.write(json.dumps({"doi": doi, "ok": False, "reason": last}, ensure_ascii=False) + "\n")
            out_f.flush()

    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        list(ex.map(work, todo[: args.limit_files * 4]))
    try:
        json.dump(blocked, open(BLOCK, "w"))
    except Exception:
        pass
    print(json.dumps({"files": state["files"], "mb": round(state["mb"], 1),
                      "ok": state["ok"], "fail": state["fail"], "reasons": reasons}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
