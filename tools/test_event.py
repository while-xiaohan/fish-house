import json,time,urllib.request
base="http://127.0.0.1:8899/api/v1/plugins/extensions/astrbot_plugin_fish_house"
def get():
    return json.loads(urllib.request.urlopen(base+"/state",timeout=5).read().decode())["state"]
def post(payload):
    req=urllib.request.Request(base+"/event", data=json.dumps(payload).encode(), headers={"Content-Type":"application/json"}, method="POST")
    return urllib.request.urlopen(req,timeout=8).read().decode()[:200]
print("BEFORE", get()["node_id"], get()["seq"], get()["event"])
print("POST work_start ->", post({"action":"work_start","activity":"测试干活"}))
time.sleep(1.2)
s=get(); print("AFTER ", s["node_id"], s["seq"], s["event"], s.get("bubble"))
print("POST work_end ->", post({"action":"work_end"}))
time.sleep(1.2)
s=get(); print("END   ", s["node_id"], s["seq"], s["event"])
