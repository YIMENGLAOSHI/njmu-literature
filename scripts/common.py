import time, random, os, re, json, hashlib
import requests

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

SNAP = "/workspace/njmu-faculty/snapshots"
os.makedirs(SNAP, exist_ok=True)

_s = requests.Session()
_s.headers.update({
    "User-Agent": UA,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
})

_last = [0.0]

def get(url, delay=(1.0, 1.8), timeout=25, allow_redirects=True):
    dt = time.time() - _last[0]
    wait = random.uniform(*delay) - dt
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()
    r = _s.get(url, timeout=timeout, allow_redirects=allow_redirects)
    return r

def text(url, encoding=None, **kw):
    r = get(url, **kw)
    if encoding:
        r.encoding = encoding
    elif r.encoding in (None, "ISO-8859-1"):
        r.encoding = r.apparent_encoding
    return r.status_code, r.text

def snapshot(url, html):
    h = hashlib.md5(url.encode()).hexdigest()[:10]
    fn = os.path.join(SNAP, f"{h}.html")
    with open(fn, "w", encoding="utf-8") as f:
        f.write(f"<!-- source: {url} -->\n" + html)
    return fn

def clean(t):
    if not t:
        return ""
    t = re.sub(r"<script.*?</script>", "", t, flags=re.S | re.I)
    t = re.sub(r"<style.*?</style>", "", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", "", t)
    t = t.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    return re.sub(r"\s+", " ", t).strip()
