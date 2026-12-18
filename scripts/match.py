"""名册↔作者匹配：单位反查 + 姓名拼音交集 + 证据打分，输出匹配结果与校准样本。

评分只用于分级与排序，最终"是否同一人"由证据（单位串/科室串/ORCID/共同作者）判断。
"""
import json, os, re, sqlite3, sys, csv, random, collections

sys.path.insert(0, "/workspace/scrape/lit")
import common

DB = os.path.join(common.WORK, "epmc.db")
OUT = common.ROOT

# 名册中文科室 → 英文单位串关键词（只覆盖可可靠映射的科室，未列出的不做科室加分）
DEPT_KEYS = {
    "卫生统计学": ["biostatistic", "statistic"],
    "流行病学": ["epidemiolog"],
    "流行病学系": ["epidemiolog"],
    "劳动卫生与环境卫生学": ["occupational", "environmental health"],
    "营养与食品卫生学": ["nutrition", "food hygiene"],
    "卫生毒理学": ["toxicolog"],
    "毒理学系": ["toxicolog"],
    "生殖医学": ["reproductive"],
    "卫生信息学系": ["health informatics", "medical informatics"],
    "生物统计学系": ["biostatistic"],
    "社会医学与健康管理": ["social medicine", "health management"],
    "卫生政策": ["health policy"],
    "药剂学": ["pharmaceutics"],
    "药物化学": ["medicinal chemistry"],
    "药理学": ["pharmacolog"],
    "临床药学": ["clinical pharmacy"],
    "基础医学": ["basic medical"],
    "病理学": ["patholog"],
    "解剖学": ["anatomy"],
    "生理学": ["physiolog"],
    "生物化学与分子生物学": ["biochemistry", "molecular biology"],
    "免疫学": ["immunolog"],
    "组织胚胎学": ["histolog", "embryolog"],
    "法医学": ["forensic"],
    "医学遗传学": ["genetics"],
    "细胞生物学": ["cell biology"],
    "神经生物学": ["neurobiology"],
    "放射医学": ["radiology", "radiation"],
    "医学影像": ["medical imaging", "radiology"],
    "护理学": ["nursing"],
    "康复医学": ["rehabilitation"],
    # 附属医院临床科室（按具体→笼统顺序匹配）
    "心血管内科": ["cardiolog", "cardiac"],
    "心内科": ["cardiolog", "cardiac"],
    "消化内科": ["gastroenterolog", "digestive"],
    "呼吸与危重症": ["respiratory", "pulmonary", "respiratory medicine"],
    "呼吸内科": ["respiratory", "pulmonary"],
    "神经内科": ["neurolog"],
    "内分泌": ["endocrinolog"],
    "肾内科": ["nephrolog"],
    "血液": ["hematolog", "haematolog"],
    "肿瘤": ["oncolog", "cancer"],
    "放疗": ["radiation oncology", "radiotherapy"],
    "介入": ["intervention"],
    "普外科": ["general surgery"],
    "骨科": ["orthoped"],
    "脊柱": ["spine", "spinal"],
    "神经外科": ["neurosurgery", "neurosurgical"],
    "心胸外科": ["cardiothoracic", "thoracic surgery", "cardiac surgery"],
    "泌尿外科": ["urolog"],
    "产科": ["obstetric"],
    "妇科": ["gynecolog"],
    "妇产": ["obstetric", "gynecolog"],
    "儿科": ["pediatric", "paediatric"],
    "新生儿": ["neonat"],
    "眼科": ["ophthalmolog", "eye"],
    "耳鼻咽喉": ["otorhinolaryngolog", "otolaryngolog"],
    "口腔": ["stomatolog", "oral", "dental"],
    "颌面": ["maxillofacial", "oral and maxillofacial"],
    "牙周": ["periodont"],
    "口腔修复": ["prosthodont"],
    "正畸": ["orthodont"],
    "皮肤": ["dermatolog"],
    "急诊": ["emergency"],
    "麻醉": ["anesthesiolog", "anaesthesiolog"],
    "影像": ["radiolog", "imaging"],
    "放射": ["radiolog"],
    "超声": ["ultrasound", "ultrasonograph"],
    "检验": ["clinical laboratory", "laboratory medicine", "medical laboratory"],
    "病理": ["patholog"],
    "药学": ["pharmac"],
    "康复": ["rehabilitation"],
    "生物治疗": ["biotherapy", "biotherapeutics", "biological therapy"],
    "感染": ["infectious"],
    "重症": ["intensive care", "critical care"],
    "烧伤": ["burns", "burn"],
    "整形": ["plastic surgery", "plastic"],
    "老年": ["geriatric", "gerontolog"],
    "全科": ["general practice", "general medicine"],
    "中医": ["traditional chinese medicine", "chinese medicine"],
    "精神": ["psychiatr", "psycholog"],
    "麻醉科": ["anesthesiolog"],
    "内科学": ["internal medicine"],
    "外科学": ["surgery"],
    "临床检验诊断学": ["clinical laboratory", "laboratory medicine"],
    "消化": ["gastroenterolog", "digestive"],
    "心血管": ["cardiolog", "cardiac"],
    "呼吸": ["respiratory", "pulmonary"],
    "风湿": ["rheumatolog"],
    "胸外": ["thoracic surgery"],
    "心外": ["cardiac surgery"],
    "病原生物学": ["pathogen", "pathogenic biology"],
    "病理生理": ["pathophysiolog"],
    "人体解剖": ["human anatomy", "anatomy"],
    "医学生物化学": ["biochemistry"],
    "分子生物学": ["molecular biology"],
    "发育生物学": ["developmental biology"],
    "生物信息": ["bioinformatics"],
    "药物分析": ["pharmaceutical analysis"],
    "中药学": ["chinese materia medica"],
    "生药学": ["pharmacognosy"],
    "卫生检验": ["sanitary inspection", "health laboratory"],
    "妇幼卫生": ["maternal and child health"],
    "儿少卫生": ["child and adolescent health"],
    "食品卫生": ["food hygiene"],
    "卫生事业管理": ["health administration", "health management"],
    "医疗保险": ["health insurance"],
    "医学人文": ["medical humanities", "humanities"],
    "医学史": ["history of medicine"],
    "医学伦理": ["medical ethics", "bioethics"],
    "医学教育": ["medical education"],
    "体育": ["physical education", "sports"],
    "数学": ["mathematics"],
    "计算机": ["computer science", "computer"],
    "物理学": ["physics"],
    "化学": ["chemistry"],
}


def dept_keys(dept):
    """名册科室串可能含多段（如"医技-生物医学研究室 / 老年医学"），取所有命中关键词的并集。"""
    d = (dept or "").strip()
    if not d:
        return []
    if d in DEPT_KEYS:
        return DEPT_KEYS[d]
    out = []
    for k, v in DEPT_KEYS.items():
        if k and k in d:
            out.extend(v)
    return list(dict.fromkeys(out))


# 全部科室关键词（用于在单位串中识别"本人科室"，出现但不匹配时判为科室冲突）
_ALL_DEPT_KW = sorted({kw for v in DEPT_KEYS.values() for kw in v}, key=len, reverse=True)
DEPT_PATTERN = None
if _ALL_DEPT_KW:
    import re as _re
    # 加左边界，避免 "ent" 之类的短词命中 "department" 内部
    DEPT_PATTERN = _re.compile(r"(?<![a-z])(" + "|".join(_re.escape(k) for k in _ALL_DEPT_KW) + ")")


def strong_link(r, unit):
    """人-论文链路的强证据：单位串×全名/科室，或科室×全名，或全拼姓名唯一×全名。
    跨院同名、跨科室同名是主要误配来源：
    - 单位串里出现"另一家附属医院"特征且无科室佐证，且本人也在医院序列 → 降级；
    - 单位串能识别出科室但与本人科室不符 → 降级。
    """
    hosp = "医院" in (unit or "")
    others = [u for u in r["other_units"] if u != unit and "医院" in u]
    if hosp and others and not r["dept_hit"]:
        return False
    if r.get("dept_conflict"):
        return False
    if r["unit_hit"] and (r["full_name"] or r["dept_hit"]):
        return True
    if r["dept_hit"] and r["full_name"]:
        return True
    if r["full_name"] and r["uniq_full"] and not r["other_units"]:
        return True
    return False


def build_index(people):
    idx = collections.defaultdict(list)
    for i, p in enumerate(people):
        for s, g in common.name_variants(p["name"]):
            idx[(s, g[0])].append((i, g))
    return idx


def main():
    people = common.load_roster()
    idx = build_index(people)
    # 每人的拼音键歧义度（名册内同拼音键人数）
    key_count = collections.Counter()
    for (s, ini), lst in idx.items():
        names = {(people[i]["name"]) for i, _ in lst}
        key_count[(s, ini)] = len(names)
    amb_person = []
    for p in people:
        keys = {(s, g[0]) for s, g in common.name_variants(p["name"])}
        amb_person.append(max([key_count.get(k, 0) for k in keys] or [0]))
    # 全拼姓名唯一性：同名拼音（姓+全名）在名册内对应的不同汉字姓名数
    full_count = collections.defaultdict(set)
    for p in people:
        for s, g in common.name_variants(p["name"]):
            full_count[(s, g)].add(p["name"])

    con = sqlite3.connect(DB)
    con.execute("PRAGMA query_only=1")
    paper_meta = {}
    for r in con.execute("SELECT eid,pmid,doi,pmcid,title,journal,year,oa,in_pmc,has_pdf,pub_date,ft_urls FROM papers"):
        paper_meta[r[0]] = r

    ev = {}  # (pidx, eid) -> dict
    cur = con.execute("SELECT eid,seq,surname,given,initials,orcid,affils FROM authors")
    n = 0
    while True:
        rows = cur.fetchmany(50000)
        if not rows:
            break
        for eid, seq, sn, given, ini, orcid, affils in rows:
            n += 1
            cands = idx.get((sn.lower(), ini[:1].lower()))
            if not cands:
                continue
            al = (affils or "").lower()
            has_njmu = any(h in al for h in common.NJMU_HINTS)
            if not has_njmu and not any(h in al for h in common.HOSPITAL_ONLY_HINTS):
                continue
            gnorm = common.norm(given)
            initials_only = len(gnorm) <= 2
            found_d = set(DEPT_PATTERN.findall(al)) if DEPT_PATTERN else set()
            for pidx, gvar in cands:
                p = people[pidx]
                gv = common.norm(gvar)
                # 作者给出完整名时要求全拼一致；只给缩写时退回首字母
                if initials_only:
                    if not gv.startswith(common.norm(ini)):
                        continue
                    full_name = False
                else:
                    if gnorm != gv:
                        continue
                    full_name = True
                pats = common.unit_patterns(p["unit"])
                unit_hit = any(x in al for x in pats) if pats else False
                # 该单位串若属其它单位，则记为错位证据
                other_units = []
                for u, ps in common.UNIT_PATTERNS.items():
                    if u != p["unit"] and ps and any(x in al for x in ps):
                        other_units.append(u)
                dks = set(dept_keys(p.get("department")))
                dept_hit = bool(dks & found_d)
                dept_conflict = bool(dks) and bool(found_d) and not (dks & found_d)
                if not has_njmu and not unit_hit:
                    continue
                # 无单位命中时，只有"全名一致 + 拼音键歧义小"才保留（弱证据）
                if not unit_hit and not (full_name and has_njmu and amb_person[pidx] <= 3):
                    continue
                key = (pidx, eid)
                uniq_full = len(full_count.get((sn.lower(), gv), ())) == 1
                rec = ev.get(key)
                if rec is None:
                    rec = {"pidx": pidx, "eid": eid, "unit_hit": 0, "dept_hit": 0,
                           "full_name": 0, "generic": 0, "orcid": set(), "affs": [],
                           "other_units": set(), "hosp_only": 0, "uniq_full": 0,
                           "dept_conflict": 0}
                    ev[key] = rec
                rec["uniq_full"] = max(rec["uniq_full"], int(uniq_full))
                rec["dept_conflict"] = max(rec["dept_conflict"], int(dept_conflict))
                rec["unit_hit"] = max(rec["unit_hit"], int(unit_hit))
                rec["dept_hit"] = max(rec["dept_hit"], int(dept_hit))
                rec["full_name"] = max(rec["full_name"], int(full_name))
                rec["generic"] = max(rec["generic"], int(has_njmu and not unit_hit))
                rec["hosp_only"] = max(rec["hosp_only"], int(not has_njmu))
                if orcid:
                    rec["orcid"].add(orcid)
                if len(rec["affs"]) < 3:
                    rec["affs"].append(affils[:400])
                rec["other_units"].update(other_units)

    print("扫描作者行", n, "匹配(人,论文)对", len(ev), flush=True)

    # 聚合到人
    per = collections.defaultdict(list)
    for (pidx, eid), rec in ev.items():
        per[pidx].append(rec)

    results = []
    for i, p in enumerate(people):
        recs = per.get(i, [])
        n_papers = len(recs)
        n_unit = sum(1 for r in recs if r["unit_hit"])
        n_dept = sum(1 for r in recs if r["dept_hit"])
        n_full = sum(1 for r in recs if r["full_name"])
        n_gen = sum(1 for r in recs if r["generic"] and not r["unit_hit"])
        orc = collections.Counter()
        for r in recs:
            for o in r["orcid"]:
                orc[o] += 1
        top_orcid = orc.most_common(1)[0][0] if orc else ""
        orcid_conf = orc.most_common(1)[0][1] if orc else 0
        keys = {(s, g[0]) for s, g in common.name_variants(p["name"])}
        amb = amb_person[i]
        # 证据串样例
        aff_samples = []
        for r in recs:
            if r["unit_hit"] and r["affs"]:
                aff_samples.append(r["affs"][0])
            if len(aff_samples) >= 3:
                break
        if not aff_samples:
            for r in recs[:3]:
                if r["affs"]:
                    aff_samples.append(r["affs"][0])
        method = ""
        n_strong = sum(1 for r in recs if strong_link(r, p["unit"]))
        n_strong_dept = sum(1 for r in recs if r["dept_hit"])
        if n_strong >= 2:
            conf = "high"
        elif n_strong == 1:
            conf = "medium"
        elif n_unit == 1 and n_full >= 1 and amb <= 2:
            conf = "medium"
        elif n_papers >= 1:
            conf = "low"
        else:
            conf = "none"
        if n_strong_dept >= 1 and n_unit >= 1:
            method = "unit_affiliation+department"
        elif n_strong >= 1:
            method = "unit_affiliation+fullname"
        elif n_unit >= 1:
            method = "unit_affiliation_initials"
        elif n_papers >= 1:
            method = "name+generic_affiliation"
        else:
            method = "none"
        titles = []
        for r in sorted(recs, key=lambda x: (-x["unit_hit"], -int(paper_meta.get(x["eid"], [0]*13)[6] or 0))):
            pm = paper_meta.get(r["eid"])
            if pm and pm[4] and len(titles) < 3:
                titles.append({"eid": r["eid"], "pmid": pm[1], "doi": pm[2], "year": pm[6],
                               "title": pm[4], "unit_hit": r["unit_hit"]})
        results.append({
            "name": p["name"], "unit": p["unit"], "department": p.get("department", ""),
            "title": p.get("title", ""), "role": p.get("role", ""),
            "research_area": p.get("research_area", ""),
            "source_url": p.get("source_url", ""),
            "name_ambiguity": amb,
            "n_papers": n_papers, "n_unit_hit": n_unit, "n_dept_hit": n_dept,
            "n_fullname": n_full, "n_generic_only": n_gen, "n_strong": n_strong,
            "orcid": top_orcid, "orcid_papers": orcid_conf,
            "match_method": method, "match_confidence": conf,
            "evidence_affiliations": aff_samples,
            "sample_papers": titles,
        })

    os.makedirs(os.path.join(OUT, "metadata"), exist_ok=True)
    with open(os.path.join(OUT, "metadata", "author_matches.jsonl"), "w", encoding="utf-8") as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # (人,论文) 明细
    with open(os.path.join(OUT, "metadata", "person_papers.jsonl"), "w", encoding="utf-8") as f:
        for (pidx, eid), rec in ev.items():
            p = people[pidx]
            pm = paper_meta.get(eid)
            f.write(json.dumps({
                "name": p["name"], "unit": p["unit"], "department": p.get("department", ""),
                "eid": eid, "pmid": pm[1] if pm else "", "doi": pm[2] if pm else "",
                "pmcid": pm[3] if pm else "", "title": pm[4] if pm else "",
                "journal": pm[5] if pm else "", "year": pm[6] if pm else None,
                "unit_hit": rec["unit_hit"], "dept_hit": rec["dept_hit"],
                "full_name": rec["full_name"], "generic_only": rec["generic"],
                "uniq_full": rec["uniq_full"], "strong": int(strong_link(rec, p["unit"])),
                "other_unit_hits": sorted(rec["other_units"]),
                "orcid": sorted(rec["orcid"])[:2],
                "affiliation": rec["affs"][0] if rec["affs"] else "",
            }, ensure_ascii=False) + "\n")

    # 校准样本：分层 20/10/20
    random.seed(20261218)
    def stratum(p):
        u = p["unit"]
        if "康达" in u:
            return "kangda"
        if "附属" in u or "医院" in u:
            return "hospital"
        return "campus"
    buckets = collections.defaultdict(list)
    for r in results:
        buckets[stratum(r)].append(r)
    sample = []
    for k, want in (("campus", 20), ("kangda", 10), ("hospital", 20)):
        pool = buckets[k]
        # 有候选者与无候选者按 7:3 抽取，便于同时观察误配与漏配
        pos = [x for x in pool if x["n_papers"] > 0]
        neg = [x for x in pool if x["n_papers"] == 0]
        random.shuffle(pos); random.shuffle(neg)
        n_pos = min(len(pos), round(want * 0.7))
        pick = pos[:n_pos] + neg[:max(0, want - n_pos)]
        if len(pick) < want:
            rest = pos[n_pos:] + neg[len(neg[:want - n_pos]):]
            pick += rest[:want - len(pick)]
        for x in pick:
            x = dict(x); x["stratum"] = k
            sample.append(x)
    with open(os.path.join(OUT, "reports", "calibration_sample.jsonl"), "w", encoding="utf-8") as f:
        for r in sample:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("校准样本", len(sample), collections.Counter(x["stratum"] for x in sample), flush=True)
    print("置信度分布", collections.Counter(r["match_confidence"] for r in results), flush=True)
    cov = sum(1 for r in results if r["n_papers"] > 0)
    print("有候选人数", cov, "/", len(results), flush=True)


if __name__ == "__main__":
    main()
