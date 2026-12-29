"""guion (JSON) -> build/ID.json (tiempos, subtítulos, iconos) + build/ID.wav. Uso: prepara.py guiones.json [ID...]"""
import json,sys,os,re,hashlib,subprocess,base64,random,urllib.request,time
import numpy as np
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__)); B=D+'/build'; os.makedirs(B+'/voz',exist_ok=True)
SR=44100; VOZ='nPczCjzI2devNBz1zQrb'
IC=json.load(open(D+'/iconos.json'))['icons']
PARED=['#46527f','#4a6d92','#2f6b4f','#7a3b52','#8a5a2b','#3f3a78','#286a74','#74443a']
SUELO=['#8a5a34','#6b8a2a','#5a5a66','#9a6a3a']
def voz(txt):
    h=hashlib.sha1((VOZ+txt).encode()).hexdigest()[:16]; p=f'{B}/voz/{h}'
    if not os.path.exists(p+'.json'):
        q=json.dumps({'text':txt,'model_id':'eleven_multilingual_v2','language_code':None,'voice_settings':{'stability':.42,'similarity_boost':.8,'style':.3,'speed':1.08}}).encode()
        for i in range(4):
            r=subprocess.run(['curl','-s','-m','90','-X','POST',f'https://api.elevenlabs.io/v1/text-to-speech/{VOZ}/with-timestamps?output_format=mp3_44100_128','-H','Content-Type: application/json','--data-binary','@-'],input=q,capture_output=True)
            try: d=json.loads(r.stdout); d['audio_base64']; break
            except Exception: print('voz: reintento',r.stdout[:200]); time.sleep(4*(i+1))
        else: raise SystemExit('sin voz')
        open(p+'.mp3','wb').write(base64.b64decode(d['audio_base64'])); json.dump(d['alignment'],open(p+'.json','w'))
    a=json.load(open(p+'.json')); return p+'.mp3',a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']
def wav(f,vol=1.):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy()*vol
def palabras(ch,a,b,off):
    o=[];w='';s=None
    for c,x,y in zip(ch+[' '],a+[0],b+[0]):
        if c.isspace():
            if w: o.append([w,s+off,e+off])
            w=''
        else:
            if not w:s=x
            w+=c;e=y
    return o
def subt(ws):
    o=[];i=0
    while i<len(ws):
        g=[ws[i]];i+=1
        while i<len(ws) and len(g)<3 and len(' '.join(x[0] for x in g))+len(ws[i][0])<14 and not re.search(r'[.,:;?!…]$',g[-1][0]): g.append(ws[i]);i+=1
        l=[re.sub(r'[.,:;«»"]+$|^[«"]','',x[0]) for x in g]; k=max(range(len(l)),key=lambda j:(any(c.isdigit() for c in l[j]),len(l[j])))
        o.append({'a':g[0][1]-.03,'b':g[-1][2]+.25,'w':[{'t':t.upper(),'a':x[1],'k':int(j==k and (len(t)>5 or t[:1].isdigit()))} for j,(t,x) in enumerate(zip(l,g))]})
    for p,q in zip(o,o[1:]): p['b']=min(q['a'],p['b']+.5)
    return o
rs=np.random.RandomState(1)
def media(x,n): # igual que np.convolve(x,ones(n)/n,'same'), en O(N)
    c=np.concatenate([[0.],np.cumsum(x,dtype=np.float64)]); i=np.arange(len(x))+(n-1)//2+1; return (c[np.minimum(i,len(x))]-c[np.maximum(i-n,0)])/n
def tn(f,d,v,dec=8): t=np.arange(int(SR*d))/SR; return (np.sin(2*np.pi*f*t)*np.exp(-dec*t)*v).astype(np.float32)
def sfx(k):
    if k=='pop': t=np.arange(int(SR*.09))/SR; return (np.sin(2*np.pi*(380+2600*t)*t)*np.exp(-30*t)*.22).astype(np.float32)
    if k=='tic': return tn(1150,.06,.2,60)
    if k=='ding': x=tn(1046,.9,.16,5); y=tn(1568,.9,.13,5); y=np.concatenate([np.zeros(int(.09*SR),np.float32),y]); y[:len(x)]+=x; return y
    if k=='golpe': return tn(85,.35,.7,14)+np.pad((rs.randn(int(SR*.05))*.15).astype(np.float32),(0,int(SR*.35)-int(SR*.05)))
    n=rs.randn(int(SR*.32)).astype(np.float32); n=np.convolve(n,np.ones(14)/14,'same'); return (n*np.sin(np.linspace(0,np.pi,len(n)))**2*.3).astype(np.float32)
def pon(m,x,t):
    i=int(t*SR); n=min(len(x),len(m)-i)
    if n>0: m[i:i+n]+=x[:n]
def hace(v):
    n=int(re.sub(r'\D','',v['id'])); R=random.Random(n); ev=[]; vz=[]
    j={'id':v['id'],'wall':v.get('pared') or PARED[n%8],'floor':v.get('suelo') or SUELO[n%4],'p1':n%4,'p2':(n+1+n//4%3)%4,'tag':v.get('tag','¿SABÍAS QUE...?'),'src':v.get('fuente',''),'cov':v['portada'],'mito':int(v['tipo']=='mito')}
    if j['p1']==j['p2']: j['p2']=(j['p2']+1)%4
    if v['tipo']!='reto':
        N=v['voz']; T=' '.join(N); f,ch,a,b=voz(T); o=.12; vz.append((f,o)); ini=[];p=0
        for x in N: ini.append(p);p+=len(x)+1
        W=palabras(ch,a,b,o); c=[max(0,a[i]+o-.1) for i in ini]; c[0]=0; fin=W[-1][2]+.55
        sc=[{**s,'a':x,'b':y} for s,x,y in zip(v['escenas'],c,c[1:]+[fin])]; assert len(sc)==len(N)==len(c)
        for s in sc:
            ev.append(('fiu',max(0,s['a']-.1)))
            if s['k']=='veredicto': ev+= [('golpe',s['a']+.42)]
            else: ev.append(('pop',s['a']+.45))
        j['caps']=subt(W); j['tp']=min(1.6,sc[0]['b']-.1)
    else:
        s=dict(v['escena']); f1,ch,a,b=voz(v['voz'][0]); W=palabras(ch,a,b,.15); e=W[-1][2]; vz.append((f1,.15)); t=s['tipo']; dur=s.pop('dur',5)
        if t=='vasos': s['tm']=max(e-.2,2.4); s.setdefault('d',.5); s['t0']=s['tm']+len(s['mov'])*s['d']+.2; dur=4; ev+=[('fiu',s['tm']+i*s['d']) for i in range(len(s['mov']))]
        elif t=='memoria': s['tm']=max(e+.8,4.6); s['t0']=s['tm']+.6; ev.append(('fiu',s['tm']))
        else: s['t0']=e+.25
        s['t1']=s['t0']+dur; ev+=[('tic',s['t0']+i) for i in range(dur)]+[('ding',s['t1'])]
        f2,ch,a,b=voz(v['voz'][1]); W2=palabras(ch,a,b,s['t1']+.25); vz.append((f2,s['t1']+.25)); fin=max(W2[-1][2]+.7,s['t1']+2.6)
        sc=[{'k':'reto',**s,'a':0,'b':fin}]; j['caps']=subt(W)+subt(W2); j['tp']=min(s['t1']-.5,(s['tm']-.5 if t=='memoria' else 1.5 if t=='vasos' else s['t1']-.05))
        W=W+W2
    ev.append(('fiu',fin)); sc.append({'k':'cierre','a':fin,'b':fin+2.4}); j['sc']=sc; j['dur']=fin+2.4
    t=[];
    for w in W:
        if t and w[1]-t[-1][1]<.18: t[-1][1]=w[2]
        else: t.append([w[1],w[2]])
    j['talk']=t
    ks=set()
    def busca(o):
        if isinstance(o,dict): [busca(x) for x in o.values()]
        elif isinstance(o,list): [busca(x) for x in o]
        elif isinstance(o,str) and o in IC: ks.add(o)
    busca(sc); j['svg']={k:'data:image/svg+xml;base64,'+base64.b64encode(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="640" height="640" viewBox="0 0 32 32">{IC[k]["body"]}</svg>'.encode()).decode() for k in ks}
    for s in sc:
        for k in ([s['icon']] if s.get('icon') else [])+s.get('icons',[])+s.get('ic',[])+[s[q] for q in('ia','ib') if q in s]: assert k in IC,(v['id'],k)
    m=np.zeros(int(j['dur']*SR),np.float32); V=np.zeros_like(m)
    for f,o in vz: pon(V,wav(f),o)
    bed=wav(D+'/musica/m_On_the_Shore.mp3'); k=int((4+n%5*9)*SR); bed=bed[k:k+len(m)]; bed=np.pad(bed,(0,len(m)-len(bed)))
    env=media(np.abs(V),8820); duck=np.where(env>.012,.45,1.); duck=media(duck,11025).astype(np.float32)
    rms=lambda x:np.sqrt((x**2).mean())+1e-9
    m+=V/rms(V[V!=0])*.12; m+=bed/rms(bed)*.035*duck; hit=wav(D+'/musica/m_Discovery_Hit.mp3'); hit=hit/np.abs(hit).max()*.28; pon(m,hit[:int(2.4*SR)]*np.linspace(1,0,int(2.4*SR))**.6,fin)
    for q,x in ev: pon(m,sfx(q),x)
    m[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR)); m=np.tanh(m*1.1)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','44100',f'{B}/{v["id"]}.wav'],input=m.astype(np.float32).tobytes(),check=True)
    json.dump(j,open(f'{B}/{v["id"]}.json','w'),ensure_ascii=False); return v['id'],round(j['dur'],1)
if __name__=='__main__':
    L=json.load(open(sys.argv[1])); s=set(sys.argv[2:]); L=[v for v in L if not s or v['id'] in s]
    with ThreadPoolExecutor(3) as e:
        for r in e.map(hace,L): print(*r,flush=True)
