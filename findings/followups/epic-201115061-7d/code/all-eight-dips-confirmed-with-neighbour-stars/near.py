"""K2 campaign 10 stars near EPIC 201115061 (MAST): writes near.txt"""
import json,urllib.request,urllib.parse
def q(s,p):
    d=urllib.parse.urlencode({"request":json.dumps({"service":s,"params":p,"format":"json","pagesize":5000,"page":1})}).encode(); return json.load(urllib.request.urlopen(urllib.request.Request("https://mast.stsci.edu/api/v0/invoke",d),timeout=90))
r=q("Mast.Caom.Filtered.Position",{"columns":"target_name,obs_id,s_ra,s_dec,dataproduct_type,sequence_number","filters":[{"paramName":"obs_collection","values":["K2"]}],"position":"181.429662, -6.173130, 1.0"})["data"]
import math
def dist(x): return math.hypot((x["s_ra"]-181.429662)*math.cos(math.radians(6.17)),x["s_dec"]+6.17313)*3600
s=sorted({(dist(x),x["obs_id"]) for x in r if "c10" in x["obs_id"]})
# 2000xxxxx are strips for moving bodies, not stars
with open("near.txt","w") as o:
    seen=set()
    for d,i in s:
        n=i[4:13]
        if n.startswith("201") and n not in seen: seen.add(n); o.write(f"{n} {d/60:.1f}\n")
print(len(r),len(seen),[x['obs_id'] for x in r[:4]])
