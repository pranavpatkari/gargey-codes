import json,os,sys,io,contextlib,builtins,sqlite3,subprocess,textwrap
C=json.load(open('content.json'))
os.chdir('/tmp/run')
builtins.input=lambda *a:'21'
fails=0
def run_py(src,label,extra=None):
    global fails
    g={'__name__':'__main__'}
    out=io.StringIO()
    try:
        with contextlib.redirect_stdout(out):exec(src,g)
        if extra:extra(g)
    except Exception as e:
        fails+=1;print('FAIL',label,type(e).__name__,e)
    return out.getvalue()
from fastapi.testclient import TestClient
def t_b2(g):
    c=TestClient(g['app']);assert c.get('/movies/1').status_code==200;assert c.get('/movies/9').status_code==404;assert c.get('/movies/abc').status_code==422;assert len(c.get('/movies?limit=0').json())==0
def t_b3(g):
    c=TestClient(g['app']);r=c.post('/bookings',json={'movie_id':2,'seats':['C4'],'email':'a@b.c'});assert r.status_code==201 and r.json()['id']==1,r.text
    assert c.post('/bookings',json={'movie_id':2,'seats':[],'email':'x'}).status_code==422
def t_b5(g):
    c=TestClient(g['app']);r=c.post('/movies',json={'title':'X','price':10});assert r.status_code==201 and r.json()['id'],r.text
    assert c.get('/movies').status_code==200;assert c.get('/movies/999').status_code==404
def t_b6(g):
    c=TestClient(g['app']);assert c.get('/me').status_code==401
    r=c.post('/login',params={'username':'gargey','password':'zopun123'});tok=r.json()['access_token']
    assert c.get('/me',headers={'Authorization':'Bearer '+tok}).json()=={'user':'gargey'}
    assert c.post('/login',params={'username':'gargey','password':'no'}).status_code==401
    assert c.get('/me',headers={'Authorization':'Bearer bad'}).status_code==401
T={'b2':t_b2,'b3':t_b3,'b5':t_b5,'b6':t_b6}
for u in C['units']:
    r=u['run']
    if os.path.exists('cinema.db'):os.remove('cinema.db')
    import sqlmodel;sqlmodel.SQLModel.metadata.clear()
    if r in('py','py-files','fastapi'):
        o=run_py(u['code'],u['id']+' lesson',T.get(u['id']))
        if u['id'] in('p1','p3','p4','p5','p6','p8'):print(u['id'],'→',o.strip().replace('\n',' | ')[:200])
        for i,d in enumerate(u['drills']):
            code=d['code']
            if code.startswith('# shell'):continue
            if u['id']=='p11' and 'notes.txt' in code:open('notes.txt','w').write('hi')
            if u['id']=='p11' and 'data.txt' in code:open('data.txt','w').write('a\nb\n')
            import sqlmodel;sqlmodel.SQLModel.metadata.clear()
            run_py(code,u['id']+' drill'+str(i))
    elif r=='sql':
        db=sqlite3.connect(':memory:')
        try:
            for st in u['code'].split(';\n'):
                cur=db.execute(st)
                if st.strip().upper().startswith('SELECT'):print('sql',cur.fetchall())
            for d in u['drills']:db.execute(d['code'].rstrip(';')).fetchall()
        except Exception as e:fails+=1;print('FAIL sql',e)
    elif r=='js':
        pre='const movies=[{title:"a",price:100}];const user={name:"n",email:"e"};const booking={};\n'
        if u['id']=='w3':
            p=subprocess.run(['node','-e',u['code']],capture_output=True,text=True);print('w3',p.stdout.strip()[:200],p.stderr[:200])
            for d in u['drills']:
                p=subprocess.run(['node','-e',pre+d['code']],capture_output=True,text=True)
                if p.returncode:fails+=1;print('FAIL w3',d['code'],p.stderr[:200])
        else:
            src='async function f(){'+pre+'const document={querySelector:()=>({addEventListener(){},textContent:""})};const btn={addEventListener(){}};const onBook=0;let res={json:async()=>1};const fetch=async()=>({ok:true,json:async()=>[]});\n'+'\n'.join('{'+d['code']+'}' for d in u['drills'] if 'fetch(' in d['code'] or 'json()' in d['code'])+'}'
            open('/tmp/w4.js','w').write(src);p=subprocess.run(['node','--check','/tmp/w4.js'],capture_output=True,text=True)
            if p.returncode:fails+=1;print('FAIL w4',p.stderr[:300])
print('fails',fails)
