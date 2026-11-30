import json,urllib.request
B="http://127.0.0.1:8899"
s1=json.loads(urllib.request.urlopen(B+"/fish_house/state.json",timeout=5).read().decode())
s2=json.loads(urllib.request.urlopen(B+"/api/v1/plugins/extensions/astrbot_plugin_fish_house/state",timeout=5).read().decode())["state"]
print("state.json seq", s1["seq"], "api seq", s2["seq"], "same:", s1["seq"]==s2["seq"], "node", s1["node_id"])
