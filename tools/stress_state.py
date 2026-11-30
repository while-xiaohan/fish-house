import json,urllib.request,threading,time
BASE="http://127.0.0.1:8899"
API=BASE+"/api/v1/plugins/extensions/astrbot_plugin_fish_house"
errs=[]; oks=0
def reader():
    global oks
    for _ in range(120):
        try:
            r=urllib.request.urlopen(BASE+"/fish_house/state.json",timeout=5)
            r.read(); oks+=1
        except Exception as e:
            errs.append(str(e)[:90])
def writer():
    for i in range(30):
        try:
            req=urllib.request.Request(API+"/event", data=json.dumps({"action":"work_ping","activity":"压测"}).encode(), headers={"Content-Type":"application/json"}, method="POST")
            urllib.request.urlopen(req,timeout=5).read()
        except Exception as e:
            errs.append("POST "+str(e)[:80])
        time.sleep(0.05)
t1=threading.Thread(target=reader); t2=threading.Thread(target=writer)
t1.start(); t2.start(); t1.join(); t2.join()
print("ok reads:",oks,"errors:",len(errs))
for e in errs[:6]: print(" -",e)
