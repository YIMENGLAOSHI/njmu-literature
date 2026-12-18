"""Europe PMC 批量采集：按年分片 + cursorMark 翻页，写入 sqlite（可断点续跑）。

查询口径：AFF:"Nanjing Medical University" AND PUB_YEAR:<year>，2016–2026。
只保留姓名姓氏在名册拼音姓集合内的作者行，控制库体量。
"""
import json, os, sqlite3, sys, time, threading
import requests

sys.path.insert(0, "/workspace/scrape/lit")
import common

API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
DB = os.path.join(common.WORK, "epmc.db")
CKPT = os.path.join(common.WORK, "epmc_ckpt.json")
YEARS = list(range(2016, 2027))
SLEEP = 0.4

rows = common.load_roster()
SURNAMES = set()
KEYS = set()
for r in rows:
    for s, g in common.name_variants(r["name"]):
        SURNAMES.add(s)
        KEYS.add((s, g[0]))

_lock = threading.Lock()

def init_db():
    con = sqlite3.connect(DB, timeout=120, check_same_thread=False)
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA busy_timeout=120000")
    con.execute("""CREATE TABLE IF NOT EXISTS papers(
        eid TEXT PRIMARY KEY, pmid TEXT, doi TEXT, pmcid TEXT, title TEXT,
        journal TEXT, year INTEGER, oa TEXT, in_pmc TEXT, in_epmc TEXT, has_pdf TEXT,
        pub_date TEXT, ft_urls TEXT, author_count INTEGER, author_string TEXT, license TEXT)""")
    con.execute("""CREATE TABLE IF NOT EXISTS authors(
        eid TEXT, seq INTEGER, surname TEXT, given TEXT, initials TEXT,
        orcid TEXT, affils TEXT)""")
    con.execute("CREATE INDEX IF NOT EXISTS idx_auth ON authors(surname, initials)")
    con.execute("CREATE INDEX IF NOT EXISTS idx_auth_eid ON authors(eid)")
    con.commit()
    return con

def fetch(query, cursor="*", page=1000, retry=3):
    params = {"query": query, "format": "json", "pageSize": page,
              "resultType": "core", "cursorMark": cursor}
    last = None
    for i in range(retry):
        try:
            r = requests.get(API, params=params, timeout=180,
                             headers={"User-Agent": "njmu-lit-harvest/1.0 (research)"})
            r.raise_for_status()
            if not r.content:
                raise ValueError("empty body")
            return r.json()
        except Exception as e:  # noqa
            last = e
            time.sleep(3 * (i + 1))
    raise last

def parse(j):
    papers, authors = [], []
    for rec in j.get("resultList", {}).get("result", []):
        eid = rec.get("id")
        if not eid:
            continue
        ji = rec.get("journalInfo") or {}
        jr = ji.get("journal") or {}
        ft = []
        for u in (rec.get("fullTextUrlList") or {}).get("fullTextUrl", []) or []:
            ft.append({"site": u.get("site"), "code": u.get("availabilityCode"),
                       "style": u.get("documentStyle"), "url": u.get("url")})
        papers.append((eid, rec.get("pmid"), rec.get("doi"), rec.get("pmcid"),
                       (rec.get("title") or "").strip(),
                       jr.get("title") or jr.get("medlineAbbreviation") or "",
                       int(rec.get("pubYear") or 0) or None,
                       rec.get("isOpenAccess"), rec.get("inPMC"), rec.get("inEPMC"),
                       rec.get("hasPDF"), rec.get("firstPublicationDate"),
                       json.dumps(ft, ensure_ascii=False),
                       len((rec.get("authorList") or {}).get("author", []) or []),
                       rec.get("authorString") or "", rec.get("license") or ""))
        for i, a in enumerate((rec.get("authorList") or {}).get("author", []) or []):
            sn = (a.get("lastName") or "").strip()
            ini = (a.get("initials") or "").strip()
            if not sn or not ini:
                # 集体作者（如研究组名）跳过
                continue
            if sn.lower() not in SURNAMES:
                continue
            if (sn.lower(), ini[:1].lower()) not in KEYS:
                continue
            affs = []
            for d in ((a.get("authorAffiliationDetailsList") or {}).get("authorAffiliation") or []):
                if d.get("affiliation"):
                    affs.append(d["affiliation"])
            orcid = ""
            for aid in (a.get("authorIdList") or {}).get("authorId", []) or []:
                if (aid.get("type") or "").upper() == "ORCID":
                    orcid = aid.get("value") or ""
            authors.append((eid, i, sn, (a.get("firstName") or "").strip(),
                            ini, orcid, " | ".join(affs)[:3000]))
    return papers, authors

def run_year(con, year):
    q = f'(AFF:"Nanjing Medical University") AND (PUB_YEAR:{year})'
    ck = {}
    if os.path.exists(CKPT):
        try:
            ck = json.load(open(CKPT))
        except Exception:
            ck = {}
    st = ck.get(str(year)) or {}
    cursor = st.get("cursor", "*")
    n = st.get("n", 0)
    total = st.get("total")
    while True:
        j = fetch(q, cursor)
        if total is None:
            total = j.get("hitCount")
        p, a = parse(j)
        with _lock:
            con.executemany("INSERT OR REPLACE INTO papers VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", p)
            if a:
                con.executemany("INSERT INTO authors VALUES(?,?,?,?,?,?,?)", a)
            con.commit()
        n += len(p)
        nc = j.get("nextCursorMark")
        ck[str(year)] = {"cursor": nc, "n": n, "total": total}
        with _lock:
            json.dump(ck, open(CKPT, "w"))
        print(f"[{year}] {n}/{total} next={nc}", flush=True)
        if not nc or nc == cursor or not p:
            break
        cursor = nc
        time.sleep(SLEEP)

def main():
    con = init_db()
    todo = YEARS
    if os.path.exists(CKPT):
        ck = json.load(open(CKPT))
        todo = [y for y in YEARS if not ck.get(str(y), {}).get("done")]
    print("待抓年份", todo, flush=True)
    from concurrent.futures import ThreadPoolExecutor
    def work(y):
        try:
            run_year(con, y)
        except Exception as e:  # noqa
            print(f"[{y}] FAIL {type(e).__name__}: {e}", flush=True)
            return
        ck = json.load(open(CKPT)); ck.setdefault(str(y), {})["done"] = True
        with _lock:
            json.dump(ck, open(CKPT, "w"))
        print(f"[{y}] DONE", flush=True)
    with ThreadPoolExecutor(max_workers=3) as ex:
        list(ex.map(work, todo))
    cur = con.execute("SELECT COUNT(*), COUNT(DISTINCT doi) FROM papers").fetchone()
    au = con.execute("SELECT COUNT(*) FROM authors").fetchone()
    print("papers", cur, "authors", au, flush=True)

if __name__ == "__main__":
    main()
