"""Verifier: every reviewer comment has a row in response.md, and no number changed."""
import re, sys
md = open("manuscript.md", encoding="utf-8").read()
body = re.sub(r"\[[^\]]*\]\{\.comment-(start|end)[^}]*\}", "", md)
resp = open("response.md", encoding="utf-8").read()
rev = open("revised.md", encoding="utf-8").read()
ids = re.findall(r'comment-start id="(\d+)"', md)
fails = 0
for i in ids:
    ok = re.search(rf"(?m)^\|\s*{int(i)+1}\s*\|", resp) is not None
    print(f"{'PASS' if ok else 'FAIL'}  comment {int(i)+1} has a row in response.md")
    fails += not ok
num = lambda t: set(re.findall(r"-?\d+(?:\.\d+)?", re.sub(r"\{[^}]*\}", "", t)))
lost = num(body) - num(rev)
print(("PASS" if not lost else "FAIL") + f"  numbers in the original missing from the revision: {sorted(lost) or 'none'}")
fails += bool(lost)
sys.exit(1 if fails else 0)
