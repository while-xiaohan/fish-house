import json,time,urllib.request
url="http://127.0.0.1:8899/api/v1/plugins/extensions/astrbot_plugin_fish_house/state"
prev=None
for i in range(8):
    try:
        d=json.loads(urllib.request.urlopen(url,timeout=5).read().decode())["state"]
        print(i, "seq",d["seq"], "mode",d["mode"], "node",d.get("node_id"), d.get("node_label"), "work",d.get("work"), "upd",round(d["updated_at"],1), "event",d.get("event"))
    except Exception as e:
        print(i,"ERR",e)
    time.sleep(1.2)
