import urllib.request,urllib.parse,json
for nm,n in dict(ComaBer='Melotte_111',Pleiades='Melotte_22',Praesepe='NGC_2632',AlphaPer='Melotte_20',IC2602='IC_2602',IC2391='IC_2391',Blanco1='Blanco_1',NGC2451A='NGC_2451A',Hyades='Melotte_25').items():
    for c in('GaiaDR3,RA_ICRS,DE_ICRS,Prob,pmRA,pmDE,Plx,Gmag',):
        u=f"http://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J/A%2BA/686/A42/members&Name={n}&-out.max=99999&-out={c}"
        try:
            s=urllib.request.urlopen(u,timeout=200).read().decode('utf8','replace'); L=[l for l in s.split('\n') if l and l[0]!='#']; open(f'clu/hunt_{nm}.tsv','w').write('\n'.join(L)); print(nm,len(L),L[0][:120],flush=True)
        except Exception as e: print(nm,'ERR',repr(e)[:100],flush=True)
