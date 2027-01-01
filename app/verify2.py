import json,os,subprocess,tempfile,time,urllib.request,socket,sys
C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'content.json')))
NM=os.environ.get('NM','/tmp/jsv')  # folder with node_modules (express, cors, jsonwebtoken, bcryptjs, pg, react, react-dom, esbuild)
fails=0
def fail(*a):
    global fails;fails+=1;print('FAIL',*a)
def sh(cmd,cwd=None,env=None,inp=None,t=60):
    return subprocess.run(cmd,cwd=cwd,env=env,capture_output=True,text=True,timeout=t,input=inp)
def node_check(src,label):
    d=tempfile.mkdtemp();p=os.path.join(d,'x.mjs');open(p,'w').write(src)
    r=sh(['node','--check',p])
    if r.returncode:fail(label,r.stderr.strip().split('\n')[-1][:200]);return False
    return True
def esb(src,label,run=False):
    d=tempfile.mkdtemp(dir=NM);p=os.path.join(d,'x.jsx');open(p,'w').write(src);o=os.path.join(d,'x.cjs')
    r=sh([NM+'/node_modules/.bin/esbuild',p,'--bundle','--platform=node','--format=cjs','--jsx=automatic','--outfile='+o,'--log-level=error'],cwd=NM)
    if r.returncode:return r.stderr.strip()[:300]
    if run:
        r=sh(['node',o],cwd=NM)
        if r.returncode:return 'RUN '+r.stderr.strip()[:300]
        return 'OUT '+r.stdout.strip()[:300]
    return ''
def free_port():
    s=socket.socket();s.bind(('',0));p=s.getsockname()[1];s.close();return p
def req(port,method,path,body=None,headers=None):
    h={'Content-Type':'application/json'};h.update(headers or {})
    r=urllib.request.Request(f'http://127.0.0.1:{port}{path}',method=method,data=json.dumps(body).encode() if body is not None else None,headers=h)
    try:
        with urllib.request.urlopen(r) as resp:return resp.status,resp.read().decode()
    except urllib.error.HTTPError as e:return e.code,e.read().decode()
EXP={
 'n3':[('GET','/movies?limit=1',None,{},200,'Misal'),('GET','/movies/2',None,{},200,'Zopun'),('GET','/movies/9',None,{},404,'not found')],
 'n4':[('POST','/echo',{'msg':'hi'},{},201,'hi'),('POST','/echo',{},{},400,'msg missing')],
 'n5':[('POST','/api/bookings',{'movieId':2,'seats':['C4']},{},201,'"id":1'),('POST','/api/bookings',{'movieId':2,'seats':[]},{},400,'required'),('GET','/api/bookings',None,{},200,'C4'),('DELETE','/api/bookings/1',None,{},204,''),('DELETE','/api/bookings/1',None,{},404,'Not found')],
}
def express_test(u):
    port=free_port();d=tempfile.mkdtemp(dir=NM);p=os.path.join(d,'app.js');open(p,'w').write(u['code'].replace('require("bcryptjs")','require("bcryptjs")'))
    env=dict(os.environ,PORT=str(port),NODE_PATH=NM+'/node_modules')
    pr=subprocess.Popen(['node',p],cwd=NM,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    for _ in range(50):
        try:socket.create_connection(('127.0.0.1',port),timeout=.2).close();break
        except OSError:time.sleep(.1)
    try:
        if u['id']=='n7':
            st,_=req(port,'GET','/me');assert st==401,st
            st,_=req(port,'POST','/signup',{'email':'g@x.com','password':'pw123'});assert st==201,st
            st,b=req(port,'POST','/login',{'email':'g@x.com','password':'nope'});assert st==401,st
            st,b=req(port,'POST','/login',{'email':'g@x.com','password':'pw123'});tok=json.loads(b)['token']
            st,b=req(port,'GET','/me',headers={'Authorization':'Bearer '+tok});assert st==200 and 'g@x.com' in b,(st,b)
        else:
            for m,path,body,h,code,sub in EXP[u['id']]:
                st,b=req(port,m,path,body,h)
                assert st==code and sub in b,(m,path,st,b)
        print('express',u['id'],'ok')
    except AssertionError as e:fail('express',u['id'],e)
    finally:pr.kill();out=pr.communicate()[1]
    if 'Error' in out and u['id']!='n4':print('  stderr',out[:200])
WRAPS=['{CODE}','function T(){\n{CODE}\n}','async function T(){\n{CODE}\n}','const x = (<div>{CODE}</div>);','const x = (\n{CODE}\n);','class Z { constructor(){ {CODE} } }']
for u in C['units']:
    r=u['run']
    if r=='jsnode':
        o=sh(['node','-e',u['code']])
        if o.returncode:fail(u['id'],'lesson',o.stderr[:200])
        else:print(u['id'],'→',o.stdout.strip().replace('\n',' | ')[:220])
        for i,d in enumerate(u['drills']):
            if d['code'].startswith('#'):continue
            ok=False
            for w in WRAPS[:3]+['export function f(){}\n{CODE}']:
                src=w.replace('{CODE}',d['code'])
                if subprocess.run(['node','--check','-'],input=src,capture_output=True,text=True).returncode==0 or sh(['node','--input-type=module','--check'],inp=src).returncode==0:ok=True;break
            if not ok:fail(u['id'],'drill',i,d['code'][:80])
    elif r in('react','jsx'):
        if r=='react':
            out=esb(u['code'],u['id'],run=True)
            if not out.startswith('OUT'):fail(u['id'],'lesson',out)
            else:print(u['id'],'→',out[4:220])
        else:
            out=esb(u['code'].replace('from "react-router-dom"','from "react"'),u['id'])
            if out:fail(u['id'],'lesson syntax',out)
            else:print(u['id'],'syntax ok')
        for i,d in enumerate(u['drills']):
            if d['code'].startswith('#'):continue
            if not any(esb('import React from "react";\n'+w.replace('{CODE}',d['code']),u['id'])=='' for w in WRAPS):fail(u['id'],'drill',i,d['code'][:80])
    elif r=='node':
        d=tempfile.mkdtemp();p=os.path.join(d,'x.js');open(p,'w').write(u['code'])
        o=sh(['node',p,'Gargey'],cwd=d)
        if o.returncode:fail(u['id'],o.stderr[:200])
        else:print(u['id'],'→',o.stdout.strip()[:200])
        for i,dr in enumerate(u['drills']):
            if dr['code'].startswith('#'):continue
            if not any(subprocess.run(['node','--check','-'],input=w.replace('{CODE}',dr['code']),capture_output=True,text=True).returncode==0 for w in WRAPS[:3]):fail(u['id'],'drill',i)
    elif r=='node-syntax':
        if subprocess.run(['node','--check','-'],input=u['code'],capture_output=True,text=True).returncode:fail(u['id'],'syntax')
        else:
            env=dict(os.environ,NODE_PATH=NM+'/node_modules')
            o=sh(['node','-e',u['code']+'\nconsole.log(typeof getMovie, typeof addBooking);pool.end()'],env=env)
            print(u['id'],'→',o.stdout.strip()[:100],o.stderr[:100])
        for i,dr in enumerate(u['drills']):
            if not any(subprocess.run(['node','--check','-'],input=w.replace('{CODE}',dr['code']),capture_output=True,text=True).returncode==0 for w in WRAPS[:3]):fail(u['id'],'drill',i)
    elif r=='express':
        express_test(u)
        for i,dr in enumerate(u['drills']):
            if dr['code'].startswith('#'):continue
            if not any(subprocess.run(['node','--check','-'],input=w.replace('{CODE}',dr['code']),capture_output=True,text=True).returncode==0 for w in WRAPS[:3]):fail(u['id'],'drill',i,dr['code'][:60])
    elif r=='java':
        def jrun(src,label,show=False):
            d=tempfile.mkdtemp();open(os.path.join(d,'Main.java'),'w').write(src)
            o=sh(['java','Main.java'],cwd=d)
            if o.returncode:fail(label,(o.stderr.replace('Picked up JAVA_TOOL_OPTIONS','')[-300:]));return
            if show:print(label,'→',o.stdout.strip().replace('\n',' | ')[:220])
        jrun(u['code'],u['id'],True)
        for i,dr in enumerate(u['drills']):jrun(dr['code'],u['id']+' drill'+str(i))
print('fails',fails)
