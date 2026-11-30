import json,time,urllib.request
B="http://127.0.0.1:8899/api/v1/plugins/extensions/astrbot_plugin_fish_house"
req=urllib.request.Request(B+"/flow", data=json.dumps({"action":"goto","node_id":"wait_1"}).encode(), headers={"Content-Type":"application/json"}, method="POST")
r=urllib.request.urlopen(req,timeout=10).read().decode()
print(r[:120])
time.sleep(1.2)
s=json.loads(urllib.request.urlopen(B+"/state",timeout=5).read().decode())["state"]
print("now:", s["node_id"], s["node_label"], "seq", s["seq"])
