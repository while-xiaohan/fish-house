import json,urllib.request,copy,time
B="http://127.0.0.1:8899/api/v1/plugins/extensions/astrbot_plugin_fish_house"
def post(p,payload):
    req=urllib.request.Request(B+p, data=json.dumps(payload).encode(), headers={"Content-Type":"application/json"}, method="POST")
    return json.loads(urllib.request.urlopen(req,timeout=20).read().decode())
def pub():
    return json.loads(urllib.request.urlopen("http://127.0.0.1:8899/fish_house/state.json?t=%d"%time.time(),timeout=5).read().decode())
def code(u):
    try: return urllib.request.urlopen("http://127.0.0.1:8899/fish_house/"+u,timeout=8).status
    except Exception as e: return f"ERR {e}"

s=pub(); print("[现状] node=%s label=%s video=%s -> %s" % (s["node_id"],s["node_label"],s["node_video"],code(s["node_video"])))

cfg = post("/theme/project", {"action":"load","id":"50756926fc"})["project"]["theme"]["config"]
test = copy.deepcopy(cfg)
for n in test["flow"]["nodes"]:
    if n["id"]=="wait_1":
        n["label"]="吃零食·改后端验证"
        n["video"]="videos/asset_pcloop-2c3d-soft1080.mp4"
r=post("/theme/project",{"action":"save","id":"50756926fc","config":test,"apply":True}); print("save applied:",r.get("applied"))
time.sleep(0.5); s=pub(); print("[改了] node=%s label=%s video=%s -> %s" % (s["node_id"],s["node_label"],s["node_video"],code(s["node_video"])))

orig = copy.deepcopy(test)
for n in orig["flow"]["nodes"]:
    if n["id"]=="wait_1":
        n["label"]="吃零食"
        n["video"]="videos/asset_pcgo-0a1b-soft1080.mp4"
r=post("/theme/project",{"action":"save","id":"50756926fc","config":orig,"apply":True}); print("restore applied:",r.get("applied"))
time.sleep(0.5); s=pub(); print("[还原] node=%s label=%s video=%s -> %s" % (s["node_id"],s["node_label"],s["node_video"],code(s["node_video"])))
