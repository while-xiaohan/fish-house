p=r"upstream-v2.0.1\pages\panel\vue\canvas.js"
s=open(p,encoding="utf-8").read()
import re
for m in re.finditer(r"loadFlow|queueSave", s):
    print(m.start(), s[max(0,m.start()-40):m.start()+40].replace("\n"," "))
