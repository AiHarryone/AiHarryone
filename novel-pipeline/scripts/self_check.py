#!/usr/bin/env python3
"""小说自查脚本（五步审核第1步）：字数、母题词频、重复句、旧错误关键词。
用法: python3 self_check.py <章节目录> [合并稿路径]
例: python3 self_check.py ~/workspace/novel-dreame/serial2 ~/workspace/novel-dreame/chapters-serial2.md
"""
import glob, os, re, sys
from collections import Counter

MOTIFS = ["two hundred", "witness", "sanctuary", "eastern road",
          "borrowed dress", "behind my ribs", "help her find the road"]
BAD = ["marris", "denny", "sealed letter", "six days", "dawn vote",
       "unanswered", "cache box", "begged no one for mercy"]

def words(text):
    return len(re.findall(r"[A-Za-z']+", text))

def main():
    chap_dir = os.path.expanduser(sys.argv[1])
    files = sorted(glob.glob(os.path.join(chap_dir, "chapter-*.md")))
    total = 0
    print("== 章节字数（目标1800-2000）==")
    for f in files:
        n = words(open(f).read())
        total += n
        flag = "" if 1800 <= n <= 2000 else "  <-- 超标"
        print(f"{os.path.basename(f)}: {n}{flag}")
    print(f"总计 {len(files)} 章 {total} 词\n")

    merged = sys.argv[2] if len(sys.argv) > 2 else None
    text = open(os.path.expanduser(merged)).read() if merged else \
        "\n".join(open(f).read() for f in files)
    low = text.lower()

    print("== 母题词频（个位数低段为佳）==")
    for m in MOTIFS:
        print(f"{m}: {low.count(m)}")

    print("\n== 旧错误关键词（应为0）==")
    for b in BAD:
        c = low.count(b)
        if c: print(f"{b}: {c}  <-- 检查")

    print("\n== 重复句（8词以上整句重复）==")
    sents = [s.strip() for s in re.split(r"[.!?]\s+", text) if words(s) >= 8]
    dup = [s for s, c in Counter(sents).items() if c > 1]
    print("\n".join(dup) if dup else "无")

    print("\n== 否定修正/格言粗查 ==")
    print("not...but 结构约:", len(re.findall(r"\bnot\b[^.]{0,60}\bbut\b", low)))
    print("like 明喻约:", len(re.findall(r"\blike\b", low)))

if __name__ == "__main__":
    main()
