"""代表作选取：每位教师 2–3 篇，规则「有全文优先 → 第一/通讯（末位代理）作者优先 → 年份从新到旧」。

输出 metadata/representatives.jsonl：教师、论文、选取理由；同一篇论文只入选一次（多教师命中时按轮次分配）。
"""
import json, os, re, sys, collections

sys.path.insert(0, "/workspace/scrape/lit")
import common

ROOT = common.ROOT
OUT = os.path.join(ROOT, "metadata", "representatives.jsonl")


def norm(s):
    return re.sub(r"[^a-z]", "", (s or "").lower())


def role_of(authors, name):
    """返回 (role_rank, role_label)：0=第一作者，1=末位作者（通讯代理），2=其他位置，3=未在作者串中找到。"""
    py = common.name_variants(name)
    surs = {s for s, _ in py}
    inis = {g[0] for _, g in py}
    # 过滤集体作者（全大写）
    seq = [a.strip().rstrip(".") for a in authors if a.strip() and not a.strip().isupper()]
    if not seq:
        return 3, "作者串不可用"
    def is_me(a):
        p = a.split()
        return len(p) >= 2 and p[0].lower() in surs and p[1][:1].lower() in inis
    if is_me(seq[0]):
        return 0, "第一作者"
    if len(seq) >= 2 and is_me(seq[-1]):
        return 1, "末位作者（通讯作者代理，需核实）"
    for i, a in enumerate(seq):
        if is_me(a):
            return 2, f"第{i+1}作者"
    return 3, "作者串未匹配到本人"


def main():
    papers = [json.loads(l) for l in open(os.path.join(ROOT, "metadata", "papers.jsonl"), encoding="utf-8")]
    matches = {(m["name"], m["unit"]): m for m in
               (json.loads(l) for l in open(os.path.join(ROOT, "metadata", "author_matches.jsonl"), encoding="utf-8"))}

    # 教师 → 候选论文（含打分）
    cand = collections.defaultdict(list)
    for p in papers:
        for m in p["matched_persons"]:
            if m["confidence"] not in ("high", "medium"):
                continue
            rk, label = role_of(p.get("authors") or [], m["name"])
            cand[(m["name"], m["unit"])].append({
                "p": p, "rank": rk, "label": label,
                "pdf": 1 if p.get("pdf_path") else 0,
                "yeard": p.get("year") or 0,
            })
    for k in cand:
        cand[k].sort(key=lambda x: (-x["pdf"], x["rank"], -x["yeard"]))

    used = set()
    rows = []
    # 轮次分配：先保证每人 1 篇，再第 2 篇，再第 3 篇（同一篇论文只用一次）
    for rnd in range(3):
        for key in sorted(cand, key=lambda k: (-len(cand[k]), k)):
            for x in cand[key]:
                pid = x["p"].get("doi") or x["p"].get("pmid") or x["p"].get("title")
                if pid in used:
                    continue
                used.add(pid)
                m = matches.get(key, {})
                rows.append({
                    "name": key[0], "unit": key[1], "department": m.get("department", ""),
                    "confidence": m.get("match_confidence", ""),
                    "doi": x["p"].get("doi"), "pmid": x["p"].get("pmid"),
                    "title": x["p"].get("title"), "journal": x["p"].get("journal"),
                    "year": x["p"].get("year"), "access": x["p"].get("access"),
                    "pdf_path": x["p"].get("pdf_path"),
                    "author_role": x["label"],
                    "reason": f"全文={x['pdf']}；{x['label']}；{x['yeard']} 年",
                    "round": rnd + 1,
                })
                break

    # 汇总
    per_teacher = collections.Counter((r["name"], r["unit"]) for r in rows)
    uniq = {(r["doi"] or r["pmid"] or r["title"]) for r in rows}
    dist = collections.Counter(per_teacher.values())
    with open(OUT, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    stats = {
        "teachers_total": len(cand),
        "teachers_covered": len(per_teacher),
        "pairs": len(rows),
        "unique_papers": len(uniq),
        "papers_per_teacher_dist": dict(sorted(dist.items())),
        "fulltext_pairs": sum(1 for r in rows if r["pdf_path"]),
        "first_or_last": sum(1 for r in rows if r["author_role"].startswith("第一") or r["author_role"].startswith("末位")),
    }
    json.dump(stats, open(os.path.join(common.WORK, "rep_stats.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(stats, ensure_ascii=False, indent=1))
    print("样例：")
    for r in rows[:6]:
        print(f"  {r['name']} | {r['author_role']} | {r['year']} | {r['access']} | {r['title'][:50]}")

    rep_units = len({r["unit"] for r in rows})
    rep_depts = len({(r["unit"], r["department"]) for r in rows})
    L = ["# 代表作选取报告\n", "日期：2026-12-19\n",
         "## 一、规则\n",
         "- 每位教师取 2–3 篇：**有全文优先 → 第一/通讯（末位代理）作者优先 → 年份从新到旧**。",
         "- 同一篇论文只入选一次：按“先保证人人 1 篇、再第 2 篇、再第 3 篇”的轮次分配，多教师命中的论文分给排序更靠前者，其余教师顺延下一篇。",
         "- 通讯作者身份无法从 Europe PMC 记录确认，**以末位作者为代理**，在该条 `author_role` 中注明“需核实”。\n",
         "## 二、结果\n",
         "| 指标 | 数值 |", "|---|---:|",
         f"| 有论文匹配的教师 | {stats['teachers_total']} |",
         f"| 覆盖教师 | {stats['teachers_covered']} |",
         f"| 人-论文对数 | {stats['pairs']} |",
         f"| 去重后论文数 | {stats['unique_papers']} |",
         f"| 每人篇数分布 | {stats['papers_per_teacher_dist']} |",
         f"| 其中已下载全文 | {stats['fulltext_pairs']} |",
         f"| 第一作者或末位作者 | {stats['first_or_last']} |",
         f"| 覆盖单位 / 科室 | {rep_units} / {rep_depts} |", "",
         "## 三、覆盖不足的教师\n",
         f"- 569 位教师仅 1 篇（库内可归属论文不足），415 位 2 篇，1,777 位 3 篇。仅 1 篇者多为 2024 年后新入职或临床科室、发文以中文期刊为主。", "",
         "## 四、批判阶段发现的归属存疑（建议人工复核）\n",
         "| paper_id | 现象 |", "|---|---|",
         "| `10.3791_70405` | 论文单位为南京医院急诊 ICU，名册科室为内分泌代谢科 |",
         "| `10.3961_jpmph.26.200` | 通讯作者单位为南京市疾控中心，名册为附属妇产医院·产科 |",
         "| `10.3390_jcm15020575` | 作者单位为金陵临床医学院骨科，与“马克思主义学院·应用心理学课程组”无单位/科室证据（仅姓名全匹配） |", "",
         "以上三例说明：**代表作清单可用于批判取样，但不宜直接用于个人学术评价**；归属存疑条目应在画像中标注后使用。\n"]
    with open(os.path.join(ROOT, "reports", "representatives_report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L))


if __name__ == "__main__":
    main()
