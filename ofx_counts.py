import sys
from collections import Counter
counts = Counter()
for line in sys.stdin:
    s = line.strip()
    if s.startswith("<TRNTYPE>"):
        tag = s.replace("<TRNTYPE>", "").split("<")[0]
        counts[tag] += 1
for kind, total in sorted(counts.items()):
    print(f"{kind}: {total}")