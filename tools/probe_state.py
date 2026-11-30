import json,urllib.request
base="http://127.0.0.1:8899"
for path in ["/api/v1/plugins/extensions/astrbot_plugin_fish_house/state","/panel/"]:
    try:
        r=urllib.request.urlopen(base+path, timeout=6)
        body=r.read().decode("utf-8","ignore")
        print("==",path,r.status,len(body))
        print(body[:1500])
    except Exception as e:
        print("==",path,"ERR",e)
