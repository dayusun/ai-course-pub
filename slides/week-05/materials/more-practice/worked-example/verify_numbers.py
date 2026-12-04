"""Deterministic verifier: every number in the paragraph must appear in the table."""
import re, sys

def numbers(text):
    text = text.replace("−", "-").replace("–", "-")
    return re.findall(r"-?\d+(?:\.\d+)?", text)

table = set(numbers(open(sys.argv[1], encoding="utf-8").read()))
para = open(sys.argv[2], encoding="utf-8").read()
bad = [n for n in numbers(para) if n not in table and n.lstrip("-") not in table]
for n in numbers(para):
    print(("ok      " if n not in bad else "NOT IN TABLE ") + n)
print(f"{len(bad)} number(s) not found in the table")
sys.exit(1 if bad else 0)
