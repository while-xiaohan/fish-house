import re
p=r"upstream-v2.0.1\pages\panel\vue\app.js"
s=open(p,encoding="utf-8").read()
i=s.find("pollState")
while i!=-1 and i<len(s):
    print("----",i)
    print(s[i-60:i+420])
    i=s.find("pollState", i+1)
    if i>0 and s.count("pollState")>4: break
