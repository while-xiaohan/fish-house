p=r"upstream-v2.0.1\main.py"
lines=open(p,encoding="utf-8").read().split("\n")
i=[n for n,l in enumerate(lines) if "async def api_theme_project" in l][0]
print("\n".join(f"{n+1}: {lines[n]}" for n in range(i+62,i+130)))
