"""生成校准复核表与校准报告（人工判定结果写死在 VERDICTS 中）。"""
import json, os, sys, csv, collections

sys.path.insert(0, "/workspace/scrape/lit")
import common

OUT = common.ROOT
ROWS = [json.loads(l) for l in open(os.path.join(OUT, "reports", "calibration_sample.jsonl"), encoding="utf-8")]

# 序号(1-based) -> (判定, 依据)
VERDICTS = {
    1: ("正确", "卫生统计系/生物统计学 AD + 全名一致，70 篇"),
    2: ("正确", "生物医学工程与信息学院 AD + 全名，8 篇"),
    3: ("正确", "基础医学院 AD + 免疫学系科室命中，6 篇"),
    4: ("正确", "病原生物学系 AD + 全名，32 篇"),
    5: ("正确", "生物医学工程与信息学院 AD + 全名，37 篇"),
    6: ("正确(存疑)", "马克思主义学院 AD + 全名，但论文主题为眼科微循环，与医学人文方向不符"),
    7: ("正确", "临床药理学 AD + 全名，8 篇"),
    8: ("正确", "卫生政策与管理学院 AD + 全名；名册单位记为护理学院（跨聘）"),
    9: ("误配", "仅首字母 + 生化/组胚 AD，与名册病理学不符；同名极多"),
    10: ("正确", "数字健康治理实验室 AD + 全名，2 篇"),
    11: ("无法判定", "仅首字母 + 心血管重点实验室，1 篇；方向与病理生理学相符但无法确认"),
    12: ("正确", "消化内科 AD + 科室命中，3 篇（胃癌方向相符）"),
    13: ("正确", "马克思主义学院 AD + 全名 + 官网邮箱"),
    14: ("无法判定", "仅首字母 + 基础医学实验中心，3 篇"),
    21: ("正确", "康达学院 + 药理学 AD，科室命中"),
    22: ("误配", "康达/滨海医院重症医学，名册为马克思主义学部；同名极多"),
    23: ("正确", "康达学院 AD + 全名，1 篇（电化学传感器，与药学部相符）"),
    24: ("正确", "康达学院 AD + 全名，2 篇（骨生物力学与解剖方向相符）"),
    25: ("正确", "流行病学 AD + 科室命中，12 篇"),
    26: ("正确", "康达学院人体解剖 AD，科室命中"),
    27: ("正确", "康达学院 + 药学 AD，4 篇"),
    31: ("正确", "口腔修复科 AD，科室命中"),
    32: ("正确", "无锡人民医院临床检验 AD + 科室命中，21 篇"),
    33: ("正确", "江宁医院心内科 AD + 科室命中，2 篇"),
    34: ("正确", "淮安一院检验 AD + 科室命中，4 篇"),
    35: ("正确", "淮安一院神经内科 AD + 科室命中，8 篇"),
    36: ("无法判定", "仅首字母 + 口腔颌面外科 AD，1 篇；名册为牙周病科"),
    37: ("正确", "二附院妇产科 AD + 科室命中，1 篇（另 1 篇神经介入同名链已剔除）"),
    38: ("无法判定", "无锡人民医院急诊 AD + 全名，1 篇；名册为神经外科"),
    39: ("正确", "淮安一院烧伤整形 AD + 科室命中，2 篇（心内科同名链已剔除）"),
    40: ("正确", "儿童医院烧伤整形 AD，3 篇"),
    41: ("正确", "儿童医院心胸外科 AD，18 篇"),
    42: ("正确", "二附院消化疾病中心 AD，3 篇"),
    43: ("正确", "二附院生物治疗 AD，16 篇强链"),
    44: ("正确", "江苏省肿瘤医院介入放射 AD，18 篇"),
}
NO_MATCH_NOTE = "未命中；独立姓名检索显示同名者为外单位作者，未发现同单位漏配"


def main():
    out_rows = []
    for i, r in enumerate(ROWS, 1):
        v, why = VERDICTS.get(i, ("未命中", NO_MATCH_NOTE))
        out_rows.append({
            "序号": i, "姓名": r["name"], "单位": r["unit"], "科室": r.get("department", ""),
            "职称": r.get("title", ""), "分层": r["stratum"],
            "候选论文数": r["n_papers"], "强证据数": r.get("n_strong", 0),
            "科室命中数": r["n_dept_hit"], "全名一致数": r["n_fullname"],
            "拼音歧义度": r["name_ambiguity"], "置信度": r["match_confidence"],
            "匹配方法": r["match_method"], "ORCID": r.get("orcid", ""),
            "证据单位串": (r["evidence_affiliations"][0] if r["evidence_affiliations"] else ""),
            "样例论文": (r["sample_papers"][0]["title"] if r["sample_papers"] else ""),
            "人工判定": v, "判定依据": why,
        })

    csvp = os.path.join(OUT, "reports", "calibration_review.csv")
    with open(csvp, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)

    # 指标
    def stat(key):
        return collections.Counter(x["人工判定"] for x in out_rows if key(x))
    conf_hm = [x for x in out_rows if x["置信度"] in ("high", "medium")]
    conf_low = [x for x in out_rows if x["置信度"] == "low"]
    conf_none = [x for x in out_rows if x["置信度"] == "none"]
    hm = collections.Counter(x["人工判定"] for x in conf_hm)
    lw = collections.Counter(x["人工判定"] for x in conf_low)
    nm = len(conf_none)
    print("高/中置信", len(conf_hm), dict(hm))
    print("低置信", len(conf_low), dict(lw))
    print("未命中", nm)
    print("分层", collections.Counter((x["分层"], x["人工判定"]) for x in out_rows))

    correct_hm = sum(v for k, v in hm.items() if k.startswith("正确"))
    wrong_hm = hm.get("误配", 0)
    print(f"高/中置信准确率 {correct_hm}/{len(conf_hm)} = {correct_hm/len(conf_hm)*100:.1f}%")

    lines = []
    lines.append("# 50 人校准样本报告（姓名→作者匹配）\n")
    lines.append("抓取/核验日期：2026-12-18。样本：从 4,174 条名册记录中按“校本部院系 20 / 康达学院 10 / 附属医院 20”分层随机抽取 50 条（有候选:无候选 ≈ 7:3），逐条人工核验。\n")
    lines.append("## 一、总体结果\n")
    lines.append("| 口径 | 人数 | 说明 |")
    lines.append("|---|---:|---|")
    lines.append(f"| 有候选作者 | {len(out_rows)-nm} | 至少 1 条候选论文链路 |")
    lines.append(f"| 高/中置信 | {len(conf_hm)} | 可直接使用 |")
    lines.append(f"| 低置信 | {len(conf_low)} | 仅首字母或弱证据，需人工确认 |")
    lines.append(f"| 无候选 | {nm} | 库内无同单位同名作者 |")
    lines.append("")
    lines.append("## 二、准确率与误配率\n")
    lines.append("| 置信层 | 人数 | 正确 | 误配 | 无法判定 | 准确率 | 误配率 |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|")
    lines.append(f"| high+medium | {len(conf_hm)} | {correct_hm} | {wrong_hm} | {hm.get('无法判定',0)} | "
                 f"{correct_hm/len(conf_hm)*100:.1f}% | {wrong_hm/len(conf_hm)*100:.1f}% |")
    cl_correct = sum(v for k, v in lw.items() if k.startswith("正确"))
    lines.append(f"| low | {len(conf_low)} | {cl_correct} | {lw.get('误配',0)} | {lw.get('无法判定',0)} | "
                 f"{cl_correct/len(conf_low)*100:.1f}% | {lw.get('误配',0)/len(conf_low)*100:.1f}% |")
    lines.append(f"| 有候选合计 | {len(out_rows)-nm} | {correct_hm+cl_correct} | {wrong_hm+lw.get('误配',0)} | "
                 f"{hm.get('无法判定',0)+lw.get('无法判定',0)} | "
                 f"{(correct_hm+cl_correct)/(len(out_rows)-nm)*100:.1f}% | "
                 f"{(wrong_hm+lw.get('误配',0))/(len(out_rows)-nm)*100:.1f}% |")
    lines.append("")
    lines.append("结论：**高/中置信层的准确率 %.1f%%，误配率 %.1f%%**；低置信层（仅首字母）不建议直接使用。"
                 % (correct_hm / len(conf_hm) * 100, wrong_hm / len(conf_hm) * 100))
    lines.append("")
    lines.append("## 三、典型误配与漏配分析\n")
    lines.append("- 误配 1（序号 9，张晓／基础医学院·病理学）：作者仅给首字母 `Zhang X`，单位串为生物化学与分子生物学、组织胚胎学；名册科室为病理学，且“张晓”拼音键同名 34 人 → 判为误配。当前规则已把此类“仅首字母 + 无科室命中”降为 low。")
    lines.append("- 误配 2（序号 22，李勇／康达学院·马克思主义学部）：命中的是康达学院附属滨海医院重症医学科的同名临床医生；名册身份为马克思主义学部教师 → 判为误配。说明“学院名 + 全名”在同一学院跨学部时仍可能串味。")
    lines.append("- 跨院同名已被规则拦截：王晶（淮安一院·烧伤整形）的 8 篇一附院心内科论文、陈健（二附院·产科）的 1 篇神经介入论文，均因“他院特征 + 无科室佐证”被降级剔除。")
    lines.append("- 漏配风险：无候选的 15 人中，独立用 `AUTH` 姓名检索复核，命中的同名作者绝大多数隶属外单位（浙大、复旦、中国医科院等），说明“无候选”多为真无匹配，而非规则漏配；但以下情况仍会漏：①仅以医院名（不含 Nanjing Medical University）署名的论文；②未进入 PubMed/Europe PMC 的中文期刊论文；③拼音写法异常（如 Lü/Lyu、复姓）。")
    lines.append("")
    lines.append("## 四、逐人结果\n")
    lines.append("| # | 姓名 | 单位 | 科室 | 置信度 | 强证据 | 判定 | 依据 |")
    lines.append("|---:|---|---|---|---|---:|---|---|")
    for x in out_rows:
        lines.append(f"| {x['序号']} | {x['姓名']} | {x['单位']} | {x['科室']} | {x['置信度']} | {x['强证据数']} | {x['人工判定']} | {x['判定依据']} |")
    lines.append("")
    lines.append("完整证据（单位串原文、样例论文、ORCID）见 `calibration_review.csv`。\n")
    with open(os.path.join(OUT, "reports", "calibration_report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("已写", csvp)


if __name__ == "__main__":
    main()
