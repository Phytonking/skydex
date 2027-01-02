import sys,json; sys.path.insert(0,'lib'); from aip_tap import aq
R=[]
for t in('ResolvedPairAcceleration','ResolvedPairJerk'): R+=[dict(x) for x in aq(f"select * from gaiadr4.nss_resolved_pair where solution_type='{t}'")]
print(len(R)); ids=sorted({str(r[k]) for r in R for k in('source_id','source_id_secondary')}); G={}
for i in range(0,len(ids),400):
    for x in aq("select source_id,ra,dec,l,b,parallax,parallax_error,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,pseudocolour,ruwe from gaiadr4.gaia_source where source_id in ("+','.join(ids[i:i+400])+")"): x=dict(x); G[str(x['source_id'])]=x
print(len(ids),len(G)); json.dump(dict(R=R,G=G),open('hvy/a.json','w'),default=str)
