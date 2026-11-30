import json,urllib.request,copy,time
B="http://127.0.0.1:8899/api/v1/plugins/extensions/astrbot_plugin_fish_house"
def post(p,payload):
    req=urllib.request.Request(B+p, data=json.dumps(payload).encode(), headers={"Content-Type":"application/json"}, method="POST")
    return json.loads(urllib.request.urlopen(req,timeout=20).read().decode())
def state():
    return json.loads(urllib.request.urlopen(B+"/state",timeout=5).read().decode())["state"]

orig = post("/theme/project", {"action":"load","id":"50756926fc"})["project"]["theme"]["config"]
before = state()
print("BEFORE node/label/video/seq:", before["node_id"], before["node_label"], before["node_video"], before["seq"])

cfg = copy.deepcopy(orig)
for n in cfg["flow"]["nodes"]:
    if n["id"] == "wait_1":
        n["label"] = "吃零食·热更新测试"
        n["video"] = "videos/asset_1794316415-ced776-sharp1080.mp4"
r = post("/theme/project", {"action":"save","id":"50756926fc","config":cfg,"apply":True})
print("SAVE resp applied =", r.get("applied"), "status", r.get("status"))
time.sleep(1.0)
after = state()
print("AFTER  node/label/video/seq:", after["node_id"], after["node_label"], after["node_video"], after["seq"])
try:
    code = urllib.request.urlopen("http://127.0.0.1:8899/fish_house/"+after["node_video"], timeout=5).status
except Exception as e:
    code = f"ERR {e}"
print("video url status:", code)
