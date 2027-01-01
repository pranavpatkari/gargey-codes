from playwright.sync_api import sync_playwright
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':390,'height':760})
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/dojo/build/index.html');pg.wait_for_timeout(400)
    # answer every MCQ wrong on every challenge in every language: breakdown + follow-up must appear and work
    bad=[];n=0
    for lang in ('py','js','java'):
        res=pg.evaluate("""l=>{__t.S.dsaLang=l;__t.S.dsaMode='mcq';__t.S.dsa={};__t.save();const bad=[];let n=0;
          for(const p of __t.DSA.patterns)for(const q of p.qs){__t.DQ=null;__t.go('dq',q.id);
            const L=q.mcq.concat(q.mcqCode[l]?[q.mcqCode[l]]:[]);
            for(let i=0;i<L.length;i++){const w=(L[i].a+1)%L[i].o.length;document.querySelector('[data-mq="'+i+':'+w+'"]').click();n++;
              const deep=[...document.querySelectorAll('.card')].filter(c=>c.innerText.includes("Let's break it down")).length;
              const fu=document.querySelector('[data-fu^="'+i+':"]');
              if(deep<i+1||!fu){bad.push(q.id+':'+i+(fu?'':' nofollow'));continue}
              fu.click()}
          }return [n,bad]}""",lang)
        n+=res[0];bad+=res[1]
    print('wrong answers broken down:',n,'problems:',len(bad),bad[:12])
    pg.evaluate("__t.S.dsaLang='js';__t.S.dsa={};__t.save();__t.DQ=null;__t.go('dq','tp3')")
    pg.click('[data-mq="3:%d"]'%((pg.evaluate("__t.DSA.patterns.flatMap(p=>p.qs).find(q=>q.id==='tp3').mcqCode.js.a")+1)%4));pg.wait_for_timeout(200)
    pg.screenshot(path='/home/claude/test/dsa/dp1.png',full_page=True)
    # NQT practice wrong → breakdown + similar question
    bad2=[]
    for k in pg.evaluate("Object.keys(__t.NQ).concat([...new Set(__t.NQV.map(v=>'v:'+v.t))])"):
        pg.evaluate("k=>__t.go('nqtp',k)",k)
        if pg.query_selector('#npi'):pg.fill('#npi','-99999');pg.click('#npf button')
        else:
            a=pg.evaluate("()=>{const b=[...document.querySelectorAll('[data-na]')];return b.length}");pg.click('[data-na="0"]')
            if 'Not quite' not in pg.inner_text('#app'):pg.click('#npn');pg.click('[data-na="1"]') if pg.query_selector('[data-na]') else None
        t=pg.inner_text('#app')
        if 'Not quite' in t and "Let's break it down" not in t:bad2.append(k)
    print('nqt breakdown problems',bad2)
    pg.evaluate("__t.go('nqtp','train')");pg.fill('#npi','-99999') if pg.query_selector('#npi') else pg.click('[data-na="0"]')
    if pg.query_selector('#npf button'):pg.click('#npf button')
    pg.wait_for_timeout(200);pg.screenshot(path='/home/claude/test/dsa/dp2.png',full_page=True)
    b.close()
print('errors',errs[:5])
