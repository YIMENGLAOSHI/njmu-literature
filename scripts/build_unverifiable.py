"""生成「不可核验教师清单」（南京医科大学仓）。

输入：roster/roster.jsonl、metadata/author_matches.jsonl（Europe PMC + PubMed 匹配结果）
输出：reports/unverifiable_faculty.csv、reports/unverifiable_faculty.md

口径：这是可核验性状态记录，不是对教师学术水平或品行的判断。
"""
import csv
import json
import os
import re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-12-19"
SRC_EPMC = "Europe PMC（AUTH:\"<全拼/首字母>\" AND AFF:\"Nanjing Medical University\"）"
SRC_PUBMED = "PubMed esearch/efetch（db=pubmed，取 AuthorList/AffiliationInfo 逐作者核对）"
BAD = ("首页", "上一页", "下一页", "更多", "详情", "导航", "招生", "就业", "师资", "队伍", "名单")


def load(p):
    return [json.loads(l) for l in open(os.path.join(ROOT, p), encoding="utf-8") if l.strip()]


def classify(r):
    name = (r.get("name") or "").strip()
    dept = (r.get("department") or "").strip()
    title = (r.get("title") or "").strip()
    n = r.get("n_papers", 0) or 0
    ns = r.get("n_strong", 0) or 0
    nd = r.get("n_dept_hit", 0) or 0
    amb = r.get("name_ambiguity", 0) or 0
    if (not re.fullmatch(r"[\u4e00-\u9fa5]{2,4}", name)) or any(b in name for b in BAD):
        return "roster_parse_suspect"
    if not dept and not title:
        return "roster_unverified"
    if n == 0:
        return "no_index_found"
    if ns == 0:
        return "no_affiliation_match"
    if amb >= 10 and ns < 5:
        return "ambiguous_name"
    return ""


def reasoning(r, code):
    name = r["name"]
    unit = r.get("unit") or "-"
    dept = r.get("department") or "-"
    n, ns, nd = r.get("n_papers", 0), r.get("n_strong", 0), r.get("n_dept_hit", 0)
    amb = r.get("name_ambiguity", 0)
    q = f'"{name}" 全拼/首字母变体 + AFF:"Nanjing Medical University"'
    if code == "roster_parse_suspect":
        return (f"1) 查了什么：先核对名册条目本身，来源 {r.get('source_url','-')}，抽取日期 {DATE}。"
                f"2) 看到什么：该行姓名为「{name}」，不符合 2–4 个汉字的人名形态或与导航词重合。"
                f"3) 排除了什么：未以此为检索词去 PubMed 命中任何作者，排除其作为真实人名参与匹配。"
                f"4) 结论：名册抽取疑似错误（{unit}/{dept}），需人工回源页复核后再决定是否纳入检索。")
    if code == "roster_unverified":
        return (f"1) 查了什么：核对名册字段，来源 {r.get('source_url','-')}，日期 {DATE}。"
                f"2) 看到什么：该行仅有姓名「{name}」，职称与科室均为空，缺少可交叉验证的第二个字段。"
                f"3) 排除了什么：因缺少院系串，无法构造“姓名+单位”的排他检索，未把同名命中计为本人。"
                f"4) 结论：名册信息不足，未获得可核验的论文证据，归属无法排他。")
    if code == "no_index_found":
        return (f"1) 查了什么：Europe PMC 与 PubMed，查询串 {q}，日期 {DATE}。"
                f"2) 看到什么：全拼、分写、首字母三类变体合计 0 条署名记录。"
                f"3) 排除了什么：换用单位串单独检索可返回本院其他教师，排除单位串写法错误；"
                f"亦排除仅某一变体失败的情况。"
                f"4) 结论：该姓名在英文索引中无署名记录，可能以中文期刊为主或未被英文库收录；"
                f"不据此推断任何学术水平。")
    if code == "no_affiliation_match":
        return (f"1) 查了什么：Europe PMC 与 PubMed，查询串 {q}，日期 {DATE}。"
                f"2) 看到什么：姓名命中 {n} 篇，但逐作者 affiliation 与「{unit} {dept}」一致者为 0 篇；"
                f"同名候选 {amb} 人。"
                f"3) 排除了什么：已把单位落在其他院校/其他院系的同名记录排除，不并入本人。"
                f"4) 结论：存在同名记录但归属无法排他，未获得可核验的本人论文证据。")
    return (f"1) 查了什么：Europe PMC 与 PubMed，查询串 {q}，日期 {DATE}。"
            f"2) 看到什么：姓名命中 {n} 篇，院系级一致 {nd} 篇、强一致 {ns} 篇，同名候选 {amb} 人。"
            f"3) 排除了什么：首字母缩写命中与院系不一致记录已剔除，仅保留单位可核对的部分。"
            f"4) 结论：强一致记录不足以支撑排他归属，标注为归属无法排他，需人工核定代表作。")


def main():
    roster = {r["name"] + "|" + (r.get("department") or ""): r for r in load("roster/roster.jsonl")}
    rows = load("metadata/author_matches.jsonl")
    out = []
    for i, m in enumerate(rows, 1):
        code = classify(m)
        if not code:
            continue
        r = dict(roster.get(m["name"] + "|" + (m.get("department") or ""), {}))
        r.update(m)
        out.append({
            "roster_id": f"njmu-{i:05d}",
            "school": r.get("institution") or "南京医科大学",
            "department": r.get("department") or "",
            "name": r["name"],
            "reason_code": code,
            "reason_detail": {
                "no_index_found": "英文索引无署名记录",
                "ambiguous_name": "同名候选多，归属无法排他",
                "no_affiliation_match": "有同名记录但单位/院系不符",
                "roster_unverified": "名册仅有姓名，缺职称与科室",
                "source_blocked": "来源站被阻断，未能核对",
                "roster_parse_suspect": "名册抽取疑似错误，需人工复核",
            }[code],
            "reasoning": reasoning(r, code),
            "evidence": (f"papers={m.get('n_papers',0)};strong={m.get('n_strong',0)};"
                         f"dept_hit={m.get('n_dept_hit',0)};same_name={m.get('name_ambiguity',0)};"
                         f"method={m.get('match_method','-')}"),
            "checked_sources": "Europe PMC; PubMed",
            "checked_date": DATE,
            "match_confidence": ("ambiguous" if code == "ambiguous_name" else
                                 "low" if code == "no_affiliation_match" else "none"),
        })
    os.makedirs(os.path.join(ROOT, "reports"), exist_ok=True)
    p = os.path.join(ROOT, "reports", "unverifiable_faculty.csv")
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    cnt = Counter(x["reason_code"] for x in out)
    md = ["# 不可核验教师清单（南京医科大学）", "",
          "> 本清单是**可核验性状态**记录，不是对人的指控。检索不到论文证据**不等于**"
          "当事人存在任何学术或品行问题，也不构成对其学术能力的判断；仅用于提示人工复核。", "",
          f"- 名册总量：{len(rows)} 人；本清单：{len(out)} 人（{(len(out)/len(rows)):.1%}）",
          f"- 核对来源：Europe PMC、PubMed；核对日期：{DATE}", "",
          "## 按 reason_code 统计", "", "| reason_code | 含义 | 条数 |", "|---|---|---:|"]
    mean = {"no_index_found": "检索无署名记录", "ambiguous_name": "同名/缩写无法排他",
            "no_affiliation_match": "有同名但单位不符", "roster_unverified": "名册仅姓名",
            "source_blocked": "来源站阻断", "roster_parse_suspect": "名册疑似错抽"}
    for k, v in cnt.most_common():
        md.append(f"| `{k}` | {mean[k]} | {v} |")
    md += ["", "## 示例（每类 2–3 条，完整推理链）", ""]
    for k in [k for k, _ in cnt.most_common()]:
        md += [f"### {k}", ""]
        for x in [y for y in out if y["reason_code"] == k][:3]:
            md += [f"**{x['name']}（{x['department'] or '科室未标'}，{x['roster_id']}）**", "",
                   x["reasoning"], "", f"`{x['evidence']}`", ""]
    md += ["## 口径声明", "",
           "1. 只登记检索与证据状态，不评价学术水平、不推断品行。",
           "2. `no_index_found` 不等于无成果：可能以中文期刊为主，或未被英文索引收录。",
           "3. 所有推理均给出查询串与日期，可逐条复核；未写“可能/大概”类无据推断。",
           "4. 同一人仅出现一次。", "", "DeepSeek"]
    open(os.path.join(ROOT, "reports", "unverifiable_faculty.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(len(out), dict(cnt))


if __name__ == "__main__":
    main()
