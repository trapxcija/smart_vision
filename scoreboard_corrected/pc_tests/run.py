import subprocess,sys,threading,os,json,time
from http.server import *
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
class Proc:
    def __init__(s,p): s.p=subprocess.Popen([p],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,errors='replace'); s.k=threading.Lock()
    def cmd(s,l):
        with s.k:
            s.p.stdin.write(l+'\n'); s.p.stdin.flush(); o=[]
            while (x:=s.p.stdout.readline().rstrip('\n'))!='END': o.append(x)
            return o
class Bench:
    def __init__(s,v,port):
        s.a=Proc(f'./{v}/a32'); s.d=Proc(f'./{v}/a8266'); s.panel=[]; s.log=[]; B=s
        class Q(BaseHTTPRequestHandler):
            def log_message(*a):pass
            def go(q,m,data):
                u=urlsplit(q.path); o=B.send(f'{m} {u.path} {data or u.query}'); x=o[-1]
                if x.startswith('R '): q.send_response(302); q.send_header('Location',x[2:]); q.end_headers()
                elif x.startswith('B '): _,c,t,b=x.split(' ',3); q.send_response(int(c)); q.send_header('Content-Type',t); q.end_headers(); q.wfile.write(b.encode())
                else:
                    f=f'{v}/data/'+(u.path.strip('/') or 'start.html')
                    if os.path.isfile(f): q.send_response(200); q.send_header('Content-Type','text/css' if f.endswith('css') else 'text/html'); q.end_headers(); q.wfile.write(open(f,'rb').read())
                    else: q.send_response(404); q.end_headers()
            def do_GET(q): q.go('GET','')
            def do_POST(q): q.go('POST',q.rfile.read(int(q.headers.get('Content-Length',0))).decode())
        s.h=ThreadingHTTPServer(('127.0.0.1',port),Q); threading.Thread(target=s.h.serve_forever,daemon=True).start(); s.u=f'http://127.0.0.1:{port}'
    def send(s,l):
        o=s.a.cmd(l)
        for x in o:
            if x.startswith('SER '):
                s.log.append(x[4:]); d=s.d.cmd(x[4:])
                if 'CLR' in d or any(y.startswith('DRAW') for y in d): s.panel=[y.split(' ',3)[3] for y in d if y.startswith('DRAW')]
        return o
def suite(v,port,shots=None):
    out={}
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        def new(n):
            B=Bench(v,port+new.i); new.i+=1; g=b.new_page(viewport={'width':390,'height':560},device_scale_factor=2); g.set_default_timeout(5000)
            g.goto(B.u+'/'); g.fill('#team_num',str(n)); btn(g,'Submit').click(); g.wait_for_timeout(250); I=g.locator('input[type=text]')
            for i in range(I.count()): I.nth(i).fill('T%d'%(i+1))
            btn(g,'Submit').click(); g.wait_for_timeout(250); return B,g
        new.i=0
        btn=lambda g,n:g.get_by_role('button',name=n,exact=True)
        rows=lambda g:[[c.inner_text().strip() for c in r.locator('th,td').all()] for r in g.locator('tbody tr').all()]
        W=lambda g:g.wait_for_timeout(250)
        def play(g,a,c,submit=True,k=0):
            btn(g,'Start').nth(k).click(); W(g); g.fill('#score1',str(a)); g.fill('#score2',str(c))
            if submit: btn(g,'Submit').click(); W(g)
            btn(g,'End match').click(); W(g); return rows(g)
        B,g=new(4); r=rows(g); out[1]=(len(r)==2,str(r))
        btn(g,'Start').first.click(); W(g); x=(g.input_value('#score1'),g.input_value('#score2')); out[2]=(g.url.endswith('index.html') and x==('0','0'),str(x))
        g.fill('#score1','2'); g.fill('#score2','1'); btn(g,'Submit').click(); W(g); x=(g.input_value('#score1'),g.input_value('#score2')); out[3]=(x==('2','1') and '02' in B.panel and '01' in B.panel,f'{x} panel {B.panel}')
        B,g=new(4); r=play(g,0,2); out[4]=(r[0][3]=='T2',str(r[0]))
        B,g=new(4); btn(g,'Start').first.click(); W(g); g.fill('#score1','100'); btn(g,'Submit').click(); W(g); ok=g.evaluate("document.querySelector('#score1').checkValidity()"); out[5]=(not ok and '100' not in B.panel,f'accepted by form: {ok}')
        B,g=new(4); r=play(g,3,0,False); out[6]=(r[0][3]=='T1',str(r[0]))
        B,g=new(4); btn(g,'Start').first.click(); W(g); g.fill('#score1','3'); btn(g,'Start').click(); W(g); x=g.input_value('#score1'); out[7]=(x=='3',f'score {x} panel {B.panel}')
        B,g=new(4); play(g,1,0); btn(g,'Reset').click(); W(g); u=g.url; m=json.loads(B.send('GET /matches')[-1].split(' ',3)[3]); out[8]=(u.endswith('start.html') and 'MATCH0' not in m,f'{u[-20:]} {m}')
        B,g=new(5); r=rows(g); out[9]=(r[2][3]=='T5',str(r[2]))
        B,g=new(4); r=play(g,10,9); out[10]=(r[0][3]=='T1',str(r[0]))
        B,g=new(4); r=play(g,12,5); out[11]=(r[0][3]=='T1',str(r[0]))
        B,g=new(4); btn(g,'Start').first.click(); W(g); btn(g,'Start').click(); W(g); st=json.loads(B.log[-1])['isTime']; btn(g,'End match').click(); W(g); btn(g,'Start').first.click(); W(g); g.fill('#score1','1'); btn(g,'Submit').click(); W(g); t=json.loads(B.log[-1])['isTime']; out[12]=(st and not t,f'first match timer {st}, second match timer {t}')
        # additional
        B,g=new(4); play(g,1,0); g.goto(B.u+'/'); g.fill('#team_num','4'); btn(g,'Submit').click(); W(g); I=g.locator('input[type=text]'); [I.nth(i).fill('N%d'%i) for i in range(4)]; btn(g,'Submit').click(); W(g); r=rows(g); out[13]=(r[0][3]=='Start',str(r[0]))
        B,g=new(4); btn(g,'Start').first.click(); W(g); B.send('BTN 1'); B.send('BTN 1'); B.send('BTN 0'); g.reload(); W(g); x=(g.input_value('#score1'),g.input_value('#score2')); out[14]=(x==('2','1'),f'{x} panel {B.panel}')
        if shots:
            B,g=new(5); r=play(g,10,9); g.screenshot(path=shots)
        b.close()
    return out
R={v:suite(v,p,s) for v,p,s in(('orig',8300,'orig.png'),('fix',8400,'fix.png'))}
for i in sorted(R['orig']): print(i,*('PASS' if R[v][i][0] else 'FAIL' for v in R)); print('    ',R['orig'][i][1][:170]); print('    ',R['fix'][i][1][:170])
os._exit(0)
