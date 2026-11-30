import json,time,urllib.request
B="http://127.0.0.1:8899/api/v1/plugins/extensions/astrbot_plugin_fish_house"
def post(p,payload):
    req=urllib.request.Request(B+p, data=json.dumps(payload).encode(), headers={"Content-Type":"application/json"}, method="POST")
    return urllib.request.urlopen(req,timeout=10).read().decode()[:160]
print(post("/action", {"action":"flow_goto","node_id":"wait_1"}))
time.sleep(1.2)
s=json.loads(urllib.request.urlopen(B+"/state",timeout=5).read().decode())["state"]
print("now:", s["node_id"], s["node_label"], "seq", s["seq"])
