from fit import *
for r in (1.5,2.,2.5,3.,3.5):
    s=Star(ME,102,r); e=Star(ME,101,r); print('radius',r,'noise per exposure (ppm)',np.round(np.array(s.sig)*1e6),'early',np.round(np.array(e.sig)*1e6),'| all dips %.0f +- %.0f'%s.depth(EPH),'| 604-651 only %.0f +- %.0f'%Star(ME,102,r,which=[2]).depth(EPH),'| early dip %.0f +- %.0f'%e.depth(EPH))
    print('   each',[(round(float(a),2),round(b),round(c)) for a,b,c in s.depth(EPH,per=True)])
