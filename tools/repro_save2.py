import json,urllib.request,copy,time
B="http://127.0.0.1:8899/api/v1/plugins/extensions/astrbot_plugin_fish_house"
def post(p,payload):
    req=urllib.request.Request(B+p, data=json.dumps(payload).encode(), headers={"Content-Type":"application/json"}, method="POST")
    return json.loads(urllib.request.urlopen(req,timeout=20).read().decode())
def state():
    return json.loads(urllib.request.urlopen(B+"/state",timeout=5).read().decode())["state"]
orig = post("/theme/project", {"action":"load","id":"50756926fc"})["project"]["theme"]["config"]
cfg = copy.deepcopy(orig)
for n in cfg["flow"]["nodes"]:
    if n["id"] == "wait_1":
        n["label"] = "吃零食·热更新测试2"
        n["video"] = "videos/asset_pcloop-2c3d-soft1080.mp4"
r = post("/theme/project", {"action":"save","id":"50756926fc","config":cfg,"apply":True})
print("applied:", r.get("applied"))
time.sleep(0.8)
s=state(); print("state ->", s["node_id"], s["node_label"], s["node_video"], "seq", s["seq"])
try: print("url:", urllib.request.urlopen("http://127.0.0.1:8899/fish_house/"+s["node_video"],timeout=6).status)
except Exception as e: print("url ERR", e)
# 还原
r2 = post("/theme/project", {"action":"save","id":"50756926fc","config":orig,"apply":True})
print("restore applied:", r2.get("applied"))
time.sleep(0.8)
s2=state(); print("restored ->", s2["node_id"], s2["node_label"], s2["node_video"], "seq", s2["seq"])
