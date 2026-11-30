p=r"upstream-v2.0.1\pages\panel\vue\canvas.js"
s=open(p,encoding="utf-8").read()
print(s[:2600])
print("\n=== template 片段 ===")
i=s.find("<section class=\"tab-page canvas-page\"")
print(s[i:i+1200])
