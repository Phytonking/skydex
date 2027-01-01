"""Data Lab TAP query to csv."""
import sys,time,requests
def dl(q,out,n=6):
    for _ in range(n):
        try:
            r=requests.post('https://datalab.noirlab.edu/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q,MAXREC=400000),timeout=100)
            if r.text[:1]!='<':open(out,'w').write(r.text);print(out,len(r.text.splitlines()));return
            e=r.text[200:700]
        except Exception as x:e=repr(x)[:200]
        time.sleep(3)
    print('FAILED',e)
if __name__=='__main__':dl(sys.argv[2],sys.argv[1])
