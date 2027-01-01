import json,requests,sys
def q(s,p):
    r=requests.post('https://mast.stsci.edu/api/v0/invoke',data={'request':json.dumps(dict(service=s,params=p,format='json',pagesize=5000,page=1))},timeout=90);return r.json().get('data',[])
if __name__=='__main__':
    for t in sys.argv[1:]:
        o=q('Mast.Caom.Filtered',dict(columns='obs_id,provenance_name,t_exptime,sequence_number,target_name,dataURL',filters=[dict(paramName='target_name',values=[t]),dict(paramName='obs_collection',values=['TESS','HLSP'])]))
        import collections;print(t,len(o),collections.Counter((x['provenance_name'],x['t_exptime']) for x in o))
