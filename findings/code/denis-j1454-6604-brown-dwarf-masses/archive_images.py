import json,urllib.request,urllib.parse,csv,io,os
V={p['a']['source_id']:p for p in json.load(open('ucb/d.json'))}
def mast(svc,params):
    d='request='+urllib.parse.quote(json.dumps(dict(service=svc,params=params,format='json',pagesize=3000)))
    return json.loads(urllib.request.urlopen(urllib.request.Request('https://mast.stsci.edu/api/v0/invoke',d.encode()),timeout=120).read())['data']
for i in('5848753805085988352','1422931671711942016'):
    a,d=V[i]['j']; print('##',i,V[i]['sep'],V[i]['pa'])
    for z in mast('Mast.Caom.Cone',dict(ra=a,dec=d,radius=.01)):
        if z['obs_collection']!='HST': continue
        print(z['obs_id'],z['instrument_name'],z['filters'],z['t_exptime'],z['t_min'],z['proposal_id'],z['proposal_pi'],z['target_name'],z['dataRights'],(z['obs_title'] or '')[:110])
        if 'WFC3' in z['instrument_name'] or 'WFPC2/PC' in z['instrument_name']:
            for f in mast('Mast.Caom.Products',dict(obsid=z['obsid'])):
                n=f['productFilename']
                if n.endswith(('_flc.fits','_c0m.fits')) and not n.startswith('hst_') and not os.path.exists('img/'+n):
                    u='https://mast.stsci.edu/api/v0.1/Download/file?uri='+urllib.parse.quote(f['dataURI'],safe='')
                    try: b=urllib.request.urlopen(u,timeout=300).read(); open('img/'+n,'wb').write(b); print('   got',n,len(b))
                    except Exception as e: print('   fail',n,e)
q="select koaid,targname,filter,camname,itime,coadds,date_obs,progid,progpi,koaimtyp from koa_nirc2 where contains(point('icrs',ra,dec),circle('icrs',%.5f,%.5f,0.008))=1"%tuple(V['1422931671711942016']['j'])
try: t=urllib.request.urlopen('https://koa.ipac.caltech.edu/TAP/sync?'+urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q)),timeout=90).read().decode(); print(t[:5000])
except Exception as e: print(e, e.read()[:500] if hasattr(e,'read') else '')
