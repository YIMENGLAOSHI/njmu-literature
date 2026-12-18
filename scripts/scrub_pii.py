"""入库前 PII 清理：抹掉文本产物中的私人邮箱与手机号。

只处理本项目生成的文本文件（jsonl/csv/md/txt），PDF 为已发表全文，不改动。
命中内容替换为占位符，字符串长度变化不影响 JSON 结构。
"""
import json, os, re, sys

ROOT = "/workspace/njmu-literature-ready"
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
TARGET_DIRS = ["metadata", "reports", "critiques", "profile", "roster"]
EXT = (".jsonl", ".json", ".csv", ".md", ".txt")


def main():
    changed, hits = [], {"email": 0, "phone": 0}
    for d in TARGET_DIRS:
        for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, d)):
            for fn in filenames:
                if not fn.endswith(EXT):
                    continue
                p = os.path.join(dirpath, fn)
                t = open(p, encoding="utf-8", errors="ignore").read()
                n1 = len(EMAIL.findall(t))
                n2 = len(PHONE.findall(t))
                if not (n1 or n2):
                    continue
                t2 = EMAIL.sub("[email-redacted]", t).replace("E-mail：[email-redacted]", "E-mail：[email-redacted]")
                t2 = PHONE.sub("[phone-redacted]", t2)
                open(p, "w", encoding="utf-8").write(t2)
                hits["email"] += n1
                hits["phone"] += n2
                changed.append(os.path.relpath(p, ROOT))
    print(json.dumps({"files": len(changed), "hits": hits, "sample": changed[:6]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
