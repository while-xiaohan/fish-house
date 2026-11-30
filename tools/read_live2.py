p=r"upstream-v2.0.1\web\live\app.js"
s=open(p,encoding="utf-8").read()
i=s.find("async function pollState")
print(s[i+900:i+2400])
