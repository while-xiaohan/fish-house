import json,urllib.request
B="http://127.0.0.1:8899/api/v1/plugins/extensions/astrbot_plugin_fish_house"
ov=json.loads(urllib.request.urlopen(B+"/overview",timeout=8).read().decode())
print("active_theme_id", ov.get("active_theme_id"))
print("themes", [(t.get("id"),t.get("name")) for t in (ov.get("themes") or [])])
print("state", {k:ov["state"].get(k) for k in ("mode","seq","node_id","node_video","event")})
print("flow nodes", len((ov.get("flow") or {}).get("nodes") or []))
