p=r"upstream-v2.0.1\main.py"
lines=open(p,encoding="utf-8").read().split("\n")
print("\n".join(f"{n+1}: {lines[n]}" for n in range(2760,2870)))
