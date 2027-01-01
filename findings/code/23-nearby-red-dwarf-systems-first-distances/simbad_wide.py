import json,math,csv,io,time,urllib.request,urllib.parse
exec(open('nbr/d.py').read().split("N=json.load")[0])
time.sleep(5); K=json.load(open('nbr/keep.json')); X=json.load(open('nbr/x.json'))
for i in K:
    r=X[i]['sys'][0]; d=F(r,'dec')-17.5*F(r,'pmdec')/3.6e6; a=F(r,'ra')-17.5*F(r,'pmra')/3.6e6/math.cos(math.radians(d))
    s=tap(f"select top 8 main_id,otype,sp_type,plx_value,pmra,pmdec,ra,dec from basic where contains(point('ICRS',ra,dec),circle('ICRS',{a},{d},0.0125))=1")
    print(i,f'{a:.5f} {d:+.5f}',[(z.get('main_id'),z.get('otype'),z.get('pmra'),z.get('pmdec'),round(math.hypot((F(z,'ra')-a)*math.cos(math.radians(d)),F(z,'dec')-d)*3600)) for z in s],flush=True)
