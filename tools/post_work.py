import json,urllib.request
base="http://127.0.0.1:8899/api/v1/plugins/extensions/astrbot_plugin_fish_house"
req=urllib.request.Request(base+"/event", data=json.dumps({"action":"work_start","activity":"画布实时测试"}).encode(), headers={"Content-Type":"application/json"}, method="POST")
print(urllib.request.urlopen(req,timeout=8).read().decode()[:120])
