import json,re,glob,subprocess,time,urllib.parse,urllib.request
exec(open('nbr/d.py').read().split("N=json.load")[0])
K=json.load(open('ucb/c.json')); C=[p for p in K if not p['eb'] and not p['sh'] and not any(s[1]=='**' and 'SIPS J1146' not in s[0] and 'SIPS J0108' not in s[0] for s in p['sim']) and not any(str(u.get('multiplesystem_unresolved_in_this_table','')).startswith('Y:') for u in p['ucs'])]
print(len(C)); json.dump(C,open('ucb/cand.json','w'))
kw=re.compile(r'binar|compan|multipl|resolv|adaptive|imaging|orbit|pair|doubl|interferom|astrometr',re.I)
txt={f:open(f,errors='replace').read() for f in glob.glob('bd/ucs/2*/**/*',recursive=True)+glob.glob('rdp/lit/**/*',recursive=True) if re.search(r'\.(tex|txt|csv|dat|tsv|mrt)$',f)}
for p in C:
    nm=[s for s in p['sim'] if s[0] and not s[0].startswith('Gaia')]
    if not nm: continue
    print('\n##',p['a']['source_id'],f"{1000/p['plx']:.0f}pc {p['sep']:.2f}\"",nm)
    for s in nm:
        r=tap("select r.bibcode,r.title from basic b join has_ref h on h.oidref=b.oid join ref r on r.oidbib=h.oidbibref where b.main_id='"+s[0].replace("'","''")+"'")
        for x in r:
            if kw.search(str(x.get('title'))): print('   ',x.get('bibcode'),str(x.get('title'))[:120])
        m=re.search(r'J(\d{4})\d*\.?\d*([+-]\d{4})',s[0])
        if m:
            pat=re.compile(re.escape(m[1])+r'[\d.]{0,5}\s*\$?'+('[+]' if m[2][0]=='+' else r'[-−–]{1,2}')+r'\$?\s*'+m[2][1:])
            for f,t in txt.items():
                for q in list(pat.finditer(t))[:2]: print('      lit',f[-45:],repr(t[max(0,q.start()-40):q.end()+130])[:230])
