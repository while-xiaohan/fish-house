import json,urllib.request
B="http://127.0.0.1:8899/api/v1/plugins/extensions/astrbot_plugin_fish_house"
req=urllib.request.Request(B+"/theme/project", data=json.dumps({"action":"load","id":"50756926fc"}).encode(), headers={"Content-Type":"application/json"}, method="POST")
p=json.loads(urllib.request.urlopen(req,timeout=10).read().decode())
pr=p["project"]
print("project keys:", list(pr.keys()))
cfg=pr["theme"]["config"]
print("config keys:", list(cfg.keys()))
print("nodes:", [(n["id"], n.get("label"), n.get("video")) for n in cfg["flow"]["nodes"]])
print("library:", [(x.get("id"), x.get("name"), x.get("video")) for x in (cfg.get("library") or [])][:6])
