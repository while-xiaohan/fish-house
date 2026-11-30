import urllib.request,re
def get(p):
    return urllib.request.urlopen("http://127.0.0.1:8899"+p,timeout=8).read().decode("utf-8","ignore")
js=get("/panel/vue/app.js")
i=js.find("saveProjectFlow")
print("== 在线 app.js saveProjectFlow 片段")
print(js[i-200:i+600] if i>0 else "未找到")
print("== 在线 app.js 是否含 apply:true ->", "apply: true" in js or "apply:true" in js)
