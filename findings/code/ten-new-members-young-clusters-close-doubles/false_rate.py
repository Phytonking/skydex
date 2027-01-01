import sys; sys.path[:0]=['lib','clu']
s=open('clu/multi.py').read().replace('for nm in sys.argv[1:] or CL: run(nm)','').replace("rt=[","Q=[r for r in Q if F(r,'phot_g_mean_mag')<17]; rt=[").replace("for a in(40,90,180,270,320)","for a in range(30,331,30)").replace("    M=[dict(r)","    print(nm,rt,sum(rt)/len(rt),flush=True); return\n    M=[dict(r)")
exec(s)
for nm in CL: run(nm)
