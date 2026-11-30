import json,time,urllib.request
B="http://127.0.0.1:8899/api/v1/plugins/extensions/astrbot_plugin_fish_house"
req=urllib.request.Request(B+"/event", data=json.dumps({"action":"work_end"}).encode(), headers={"Content-Type":"application/json"}, method="POST")
print(urllib.request.urlopen(req,timeout=8).read().decode()[:100])
time.sleep(1.5)
s=json.loads(urllib.request.urlopen(B+"/state",timeout=5).read().decode())["state"]
print("now node:", s["node_id"], s["node_label"], "video:", s["node_video"], "seq", s["seq"])
