import json,threading,time,urllib.request,copy
B="http://127.0.0.1:8899/api/v1/plugins/extensions/astrbot_plugin_fish_house"
def post(p,payload):
    req=urllib.request.Request(B+p, data=json.dumps(payload).encode(), headers={"Content-Type":"application/json"}, method="POST")
    return json.loads(urllib.request.urlopen(req,timeout=20).read().decode())
events=[]
def listen():
    r=urllib.request.urlopen("http://127.0.0.1:8899/fish_house/events",timeout=30)
    t0=time.time()
    for raw in r:
        line=raw.decode("utf-8").strip()
        if line.startswith("data: "):
            d=json.loads(line[6:])
            events.append((round(time.time()-t0,2), d.get("seq"), d.get("node_label"), d.get("node_video")))
            if len(events)>6: break
th=threading.Thread(target=listen,daemon=True); th.start()
time.sleep(0.6)
cfg = post("/theme/project", {"action":"load","id":"50756926fc"})["project"]["theme"]["config"]
a=copy.deepcopy(cfg)
for n in a["flow"]["nodes"]:
    if n["id"]=="wait_1": n["label"]="吃零食·SSE测试"
post("/theme/project",{"action":"save","id":"50756926fc","config":a,"apply":True})
time.sleep(1.2)
b=copy.deepcopy(cfg)
for n in b["flow"]["nodes"]:
    if n["id"]=="wait_1": n["label"]="吃零食"
post("/theme/project",{"action":"save","id":"50756926fc","config":b,"apply":True})
time.sleep(1.2)
print("SSE events (t秒, seq, label):")
for e in events: print("  ", e)
