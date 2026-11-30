p=r"upstream-v2.0.1\pages\panel\vue\canvas.js"
s=open(p,encoding="utf-8").read()
i=s.find("loadFlow")
print(s[i-80:i+900])
print("=== queueSave / save ===")
j=s.find("queueSave")
print(s[j-100:j+700])
