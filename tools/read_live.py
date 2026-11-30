p=r"upstream-v2.0.1\web\live\app.js"
s=open(p,encoding="utf-8").read()
i=s.find("async function pollState")
if i<0:
    i=s.find("pollState")
print(s[max(0,i-700):i+900])
