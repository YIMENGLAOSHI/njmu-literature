"""追溯标注 peer_reviewed（true/false/unknown），并给已批判论文的 pass3.md 补"版本与同行评审状态"小节。

可重复运行（幂等）。不改三遍结构，只在 pass3 末尾追加标注小节。
"""
import json, os, re, sys, collections

sys.path.insert(0, "/workspace/scrape/lit")
import common

ROOT = common.ROOT
PAPERS = os.path.join(ROOT, "metadata", "papers.jsonl")
CRIT = os.path.join(ROOT, "critiques")
TEXTS = os.path.join(CRIT, "_texts")
MARK = "## 版本与同行评审状态（补充标注）"

# 全文页眉/首页常见的预印本声明
HDR = re.compile(r"(not peer[- ]reviewed|not been peer[- ]reviewed|preprint doi|posted on|"
                 r"未经同行评审|预印本|this article is a preprint)", re.I)


def text_preprint_note(pid):
    f = os.path.join(TEXTS, pid + ".txt")
    if not os.path.isfile(f):
        return None
    head = open(f, encoding="utf-8", errors="ignore").read(3000)
    m = HDR.search(head)
    return m.group(0) if m else None


def main():
    rows = [json.loads(l) for l in open(PAPERS, encoding="utf-8")]
    stat = collections.Counter()
    changed = 0
    for r in rows:
        pr, note = common.peer_reviewed(r.get("doi"), r.get("pmid"), r.get("pmcid"), r.get("journal"))
        pid = re.sub(r"[^A-Za-z0-9._-]+", "_", (r.get("doi") or r.get("pmid") or ""))[:120]
        hdr = text_preprint_note(pid)
        if hdr and pr is not False:
            pr, note = False, f"全文页眉出现预印本声明（{hdr}）"
        v = "unknown" if pr is None else ("true" if pr else "false")
        if r.get("peer_reviewed") != v:
            changed += 1
        r["peer_reviewed"] = v
        r["peer_reviewed_basis"] = note
        stat[v] += 1
    tmp = PAPERS + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    os.replace(tmp, PAPERS)
    print("论文", len(rows), "标注变化", changed, dict(stat), flush=True)

    # 已批判论文：pass3 追加版本小节
    by_pid = {}
    for r in rows:
        pid = re.sub(r"[^A-Za-z0-9._-]+", "_", (r.get("doi") or r.get("pmid") or ""))[:120]
        by_pid[pid] = r
    n_add = 0
    for pid in sorted(os.listdir(CRIT)):
        f = os.path.join(CRIT, pid, "pass3.md")
        if not os.path.isfile(f) or pid == "_texts" or pid == "_batches":
            continue
        r = by_pid.get(pid)
        if not r or r.get("peer_reviewed") == "true":
            continue
        t = open(f, encoding="utf-8").read()
        if MARK in t:
            continue
        v = r["peer_reviewed"]
        if v == "false":
            body = ("- **peer_reviewed：false**（预印本／未经同行评审）\n"
                    f"- 依据：{r.get('peer_reviewed_basis')}\n"
                    "- 对解读的影响：本文未经期刊同行评审，结论应视为作者自述证据；"
                    "引用时须标注预印本属性与版本日期，不能与同主题期刊定稿等量齐观。")
        else:
            body = ("- **peer_reviewed：unknown**（版本状态无法核实）\n"
                    f"- 依据：{r.get('peer_reviewed_basis')}\n"
                    "- 对解读的影响：无法确认是否经过同行评审，也无法确认所据文本是定稿还是校样/接收稿；"
                    "引用前需回查期刊页面与版本记录。")
        # 插在原有结尾标注之前，保持"最后一行 DeepSeek"的约定
        t = t.rstrip()
        if t.endswith("DeepSeek"):
            t = t[: -len("DeepSeek")].rstrip()
        open(f, "w", encoding="utf-8").write(f"{t}\n\n{MARK}\n\n{body}\n\nDeepSeek\n")
        n_add += 1
    print("已补版本小节", n_add, "篇", flush=True)


if __name__ == "__main__":
    main()
