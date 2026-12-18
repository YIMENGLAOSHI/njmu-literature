"""生成三级画像骨架：医院（单位）→ 科室 → 教师/医生。

指标：发文量、年份分布、期刊集中度（无分区数据，标注"无法核实"）、OA 比例、
主要合作者（按同篇论文作者串粗匹配）。输出 CSV + Markdown 总览。
"""
import json, os, sys, csv, collections, re

sys.path.insert(0, "/workspace/scrape/lit")
import common

ROOT = common.ROOT
OUT = os.path.join(ROOT, "profile")
os.makedirs(OUT, exist_ok=True)

HOSP = "医院"


def norm_name(s):
    return re.sub(r"[^a-z]", "", (s or "").lower())


def pid_of(p):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", (p.get("doi") or p.get("pmid") or ""))[:120]


def load_critiques():
    """pid -> {rating, judge, issue}；解析 verdict.md。"""
    d = os.path.join(ROOT, "critiques")
    out = {}
    if not os.path.isdir(d):
        return out
    for pid in os.listdir(d):
        f = os.path.join(d, pid, "verdict.md")
        if not os.path.isfile(f):
            continue
        t = open(f, encoding="utf-8").read()
        rating = "未写明"
        for m in re.finditer(r"(?:可信度评级|可信度|评级)", t):
            mm = re.search(r"[高中低]", t[m.end(): m.end() + 300])
            if mm:
                rating = mm.group(0)
                break
        judge = "未写明"
        for kw in ("不建议引用", "不建议作为", "不宜作为", "需取得全文", "需修正", "可作为", "可引用"):
            if kw in t:
                judge = kw
                break
        issue = ""
        m = re.search(r"^[^\n]*三条(?:核心)?问题[^\n]*\n+([^\n]{10,200})", t, re.M)
        if m:
            issue = re.sub(r"^[#>\-\*\s\d\.、|]+", "", m.group(1)).strip()[:80]
        out[pid] = {"rating": rating, "judge": judge, "issue": issue}
    return out


def main():
    papers = [json.loads(l) for l in open(os.path.join(ROOT, "metadata", "papers.jsonl"), encoding="utf-8")]
    crit = load_critiques()
    matches = {(m["name"], m["unit"]): m for m in
               (json.loads(l) for l in open(os.path.join(ROOT, "metadata", "author_matches.jsonl"), encoding="utf-8"))}
    keep_conf = {"high", "medium"}

    # 人 → 指标
    person = collections.defaultdict(lambda: {
        "papers": [], "years": collections.Counter(), "journals": collections.Counter(),
        "co": collections.Counter(), "oa": 0, "crit": [], "ratings": collections.Counter()})
    for p in papers:
        keys = {(m["name"], m["unit"]) for m in p["matched_persons"] if m["confidence"] in keep_conf}
        if not keys:
            continue
        # 作者串：形如 "Zhang S"
        authors = p.get("authors") or []
        for name, unit in keys:
            m = matches.get((name, unit))
            if not m:
                continue
            d = person[(name, unit)]
            d["papers"].append(p)
            d["years"][p["year"]] += 1
            d["journals"][p["journal"]] += 1
            if p["access"] == "oa":
                d["oa"] += 1
            c = crit.get(pid_of(p))
            if c:
                d["crit"].append((p.get("title"), c))
                d["ratings"][c["rating"]] += 1
            # 合作者：与本人拼音姓氏+首字母一致者视为本人，其余计为合作者
            py = common.name_variants(name)
            sur = {s for s, _ in py}
            ini = {g[0] for _, g in py}
            for a in authors:
                parts = a.split()
                if len(parts) >= 2 and parts[0].lower() in sur and parts[1][:1].lower() in ini:
                    continue
                nm = a.strip().rstrip(".")
                if nm and not nm.isupper():
                    d["co"][nm] += 1

    rows_person = []
    for (name, unit), d in person.items():
        n = len(d["papers"])
        if not n:
            continue
        yrs = sorted(y for y in d["years"] if y)
        recent = sum(c for y, c in d["years"].items() if y and y >= 2021)
        m = matches.get((name, unit), {})
        rows_person.append({
            "姓名": name, "单位": unit, "科室": m.get("department", ""), "职称": m.get("title", ""),
            "role": m.get("role", ""), "匹配置信度": m.get("match_confidence", ""),
            "发文量": n, "近5年(2021+)": recent,
            "年份区间": f"{min(yrs)}–{max(yrs)}" if yrs else "",
            "OA篇数": d["oa"], "OA比例": round(d["oa"] / n * 100, 1),
            "期刊数": len(d["journals"]),
            "Top期刊": "; ".join(f"{j}({c})" for j, c in d["journals"].most_common(3)),
            "Top合作者": "; ".join(f"{a}({c})" for a, c in d["co"].most_common(5)),
            "年份分布": "; ".join(f"{y}:{c}" for y, c in sorted(d["years"].items()) if y),
            "已批判篇数": len(d["crit"]),
            "批判评级分布": "; ".join(f"{k}:{v}" for k, v in d["ratings"].items()),
            "批判要点": " | ".join(f"{c['rating']}｜{c['issue']}" for _, c in d["crit"][:2])[:200],
        })
    rows_person.sort(key=lambda x: -x["发文量"])

    # 科室 / 单位聚合
    def agg(level_key):
        g = collections.defaultdict(lambda: {"persons": 0, "papers": set(), "years": collections.Counter(),
                                             "journals": collections.Counter(), "oa": 0, "co": collections.Counter(),
                                             "top": collections.Counter(), "oa_papers": set(), "crit": set()})
        for r in rows_person:
            k = level_key(r)
            a = g[k]
            a["persons"] += 1
            for y, c in re.findall(r"(\d{4}):(\d+)", r["年份分布"]):
                a["years"][int(y)] += int(c)
            for j, c in re.findall(r"([^;]+)\((\d+)\)", r["Top期刊"]):
                a["journals"][j.strip()] += int(c)
            for x, c in re.findall(r"([^;]+)\((\d+)\)", r["Top合作者"]):
                a["co"][x.strip()] += int(c)
            a["top"][r["姓名"]] += r["发文量"]
            for p in person[(r["姓名"], r["单位"])]["papers"]:
                key = p.get("doi") or p.get("pmid") or p.get("title")
                a["papers"].add(key)
                if p["access"] == "oa":
                    a["oa_papers"].add(key)
                if pid_of(p) in crit:
                    a["crit"].add(pid_of(p))
        out = []
        for k, a in g.items():
            n = len(a["papers"])
            out.append({
                "层级键": k, "教师数": a["persons"], "论文数": n,
                "篇均": round(n / a["persons"], 1) if a["persons"] else 0,
                "OA比例": round(len(a["oa_papers"]) / n * 100, 1) if n else 0,
                "已批判篇数": len(a["crit"]),
                "年份分布": "; ".join(f"{y}:{c}" for y, c in sorted(a["years"].items())),
                "Top期刊": "; ".join(f"{j}({c})" for j, c in a["journals"].most_common(5)),
                "Top合作者": "; ".join(f"{j}({c})" for j, c in a["co"].most_common(10)),
                "Top教师": "; ".join(f"{j}({c})" for j, c in a["top"].most_common(5)),
            })
        out.sort(key=lambda x: -x["论文数"])
        return out

    rows_dept = agg(lambda r: f'{r["单位"]} / {r["科室"] or "未标注科室"}')
    rows_unit = agg(lambda r: r["单位"])

    def dump(rows, fn):
        if not rows:
            return
        with open(os.path.join(OUT, fn), "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)

    dump(rows_person, "person_metrics.csv")
    dump(rows_dept, "department_metrics.csv")
    dump(rows_unit, "hospital_metrics.csv")

    # Markdown 总览
    L = []
    L.append("# 三级画像骨架（医院 → 科室 → 教师/医生）\n")
    L.append("生成日期：2026-12-18　｜　数据源：`metadata/papers.jsonl`（高/中置信 + 强证据链），名册 `roster/roster.jsonl`。\n")
    L.append("## 一、口径说明\n")
    L.append("- 层级：单位（附属医院/学院）→ 科室（名册 department，缺失者归“未标注科室”）→ 教师本人。")
    L.append("- 发文量：该教师在 2016–2026 年 NJMU 隶属论文中可归属到其名下的论文数（仅统计强证据链路）。")
    L.append("- 年份分布：按 `year` 计数；近 5 年口径为 2021 年及以后。")
    L.append("- OA 比例：`access=oa` 的论文占比（是否已下载全文另有 `pdf_path` 字段，二者不等价）。")
    L.append("- **期刊层次**：当前未接入 JCR/中科院分区数据，故不给出分区结论；以“期刊数”“Top 期刊集中度”作为替代指标，分区与影响因子标注为**无法核实**。")
    L.append("- 主要合作者：按同篇论文的作者串粗匹配（姓氏 + 首字母），可能与同名者混淆；仅作线索，不作事实认定。")
    L.append("- 画像为**骨架**：批判结果产出后，再把 `critiques/<pid>/verdict.md` 的评价要点并入对应教师条目。")
    L.append("- 单位/科室层的“论文数”为去重后的论文数；**双聘/兼职人员会在多个单位各计一次**（如胡志斌同时出现在公共卫生学院与生殖医学国重），"
             "故单位层数字不可直接相加得到全校总量。")
    L.append("")
    L.append("## 二、单位层（Top 15，按论文数）\n")
    L.append("| 单位 | 教师数 | 论文数 | 篇均 | OA比例 | Top 教师 |")
    L.append("|---|---:|---:|---:|---:|---|")
    for r in rows_unit[:15]:
        L.append(f'| {r["层级键"]} | {r["教师数"]} | {r["论文数"]} | {r["篇均"]} | {r["OA比例"]}% | {r["Top教师"]} |')
    L.append("")
    L.append("## 三、科室层（Top 20，按论文数）\n")
    L.append("| 单位 / 科室 | 教师数 | 论文数 | 篇均 | OA比例 | Top 教师 |")
    L.append("|---|---:|---:|---:|---:|---|")
    for r in rows_dept[:20]:
        L.append(f'| {r["层级键"]} | {r["教师数"]} | {r["论文数"]} | {r["篇均"]} | {r["OA比例"]}% | {r["Top教师"]} |')
    L.append("")
    L.append("## 四、教师层（Top 20，按论文数）\n")
    L.append("| 姓名 | 单位 | 科室 | 置信度 | 论文数 | 年份区间 | OA比例 | Top 期刊 |")
    L.append("|---|---|---|---|---:|---|---:|---|")
    for r in rows_person[:20]:
        L.append(f'| {r["姓名"]} | {r["单位"]} | {r["科室"]} | {r["匹配置信度"]} | {r["发文量"]} | {r["年份区间"]} | {r["OA比例"]}% | {r["Top期刊"]} |')
    L.append("")
    L.append("## 五、覆盖与缺口\n")
    n_person = len(rows_person)
    L.append(f"- 进入画像的教师：**{n_person}** 人（有 ≥1 篇强证据论文，且匹配置信度为 high/medium）。")
    L.append(f"- 有候选但无强证据（low）：不进入画像，保留在 `metadata/author_matches.jsonl` 待人工确认。")
    L.append("- 第一附属医院（江苏省人民医院）名册缺位，其论文无法回填到人，故单位层不含该院。")
    L.append("- 科室字段来自名册页面，部分医院页面无科室，已归入“未标注科室”。")
    L.append("")
    L.append("## 五点五、批判结果并入\n")
    n_crit_person = sum(1 for r in rows_person if r["已批判篇数"] > 0)
    ratings = collections.Counter()
    for r in rows_person:
        for kv in (r["批判评级分布"] or "").split("; "):
            if ":" in kv:
                k, v = kv.split(":")
                ratings[k] += int(v)
    L.append(f"- 已并入批判的教师：**{n_crit_person}** 人；教师名下被批判论文合计 {sum(r['已批判篇数'] for r in rows_person)} 篇（同一篇被多教师命中时各计一次）。")
    L.append(f"- 批判评级分布（按人-论文计）：{dict(ratings)}；评级“低”表示该篇结论不可直接采信，不代表教师整体水平。")
    L.append("- 教师层 CSV 增加 `已批判篇数`、`批判评级分布`、`批判要点` 三列；科室/单位层增加 `已批判篇数`。逐篇细节仍以 `critiques/<pid>/` 为准。")
    L.append("")
    L.append("## 六、文件\n")
    L.append("| 文件 | 内容 |")
    L.append("|---|---|")
    L.append("| `hospital_metrics.csv` | 单位层指标（教师数、论文数、篇均、OA 比例、Top 期刊/合作者/教师） |")
    L.append("| `department_metrics.csv` | 科室层指标 |")
    L.append("| `person_metrics.csv` | 教师层指标（含年份分布、Top 期刊、Top 合作者） |")
    L.append("")
    with open(os.path.join(OUT, "profile.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print("教师", len(rows_person), "科室", len(rows_dept), "单位", len(rows_unit))


if __name__ == "__main__":
    main()
