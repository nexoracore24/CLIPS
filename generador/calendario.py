"""guiones.json -> calendario.json: 6 ene (1) y 7 ene-28 feb 2027 (3 al día), con la publicación de Metricool casi montada (falta el SHA)"""
import json,random,datetime as dt
from collections import defaultdict
L=json.load(open('guiones.json')); I={v['id']:v for v in L}
G=lambda t:[v['id'] for v in L if v['tipo']==t]
D=[v['id'] for v in L if v['tipo'] not in('mito','reto')];M=G('mito');R=G('reto')
dia=lambda i:dt.date(2027,1,7)+dt.timedelta(i)
F1,F2,F14=[(dt.date(2027,2,d)-dia(0)).days for d in(1,2,14)]
GEN={'animales','mito','historia','ciencia','salud','reto','juegomental','comida','curioso','fisica','espacio'}
K=lambda i:set(I[i]['tags'])-GEN
def tipos():
    g=defaultdict(list); [g[I[i]['escena']['tipo']].append(i) for i in R]; r=random.Random(5); [r.shuffle(x) for x in g.values()]
    o=[]
    while any(g.values()):
        c=sorted((t for t in g if g[t] and (not o or I[o[-1]]['escena']['tipo']!=t)),key=lambda t:-len(g[t])) or [t for t in g if g[t]]; o.append(g[c[0]].pop())
    return o
def intento(s):
    r=random.Random(s); d=[i for i in D if i not in('VN50','VN51')]; m=[i for i in M if i!='VN68']; r.shuffle(d); r.shuffle(m)
    uno=d.pop(); x=d[-2:]; d=d[:-2]; d.insert(F1,'VN50'); d.insert(F2,'VN51'); m.insert(F14,'VN68'); q=tipos(); q.insert(17,x[0]); q.insert(35,x[1])
    P=[[a,b,c] for a,b,c in zip(d,m,q)]; mal=0
    for i in range(53):
        S=[K(k) for p in P[max(0,i-3):i+1] for k in p if I[k]['tipo']!='reto']
        mal+=sum(1 for a in range(len(S)) for b in range(a) if S[a]&S[b])
        mal+=I[P[i][0]]['escenas'][0]['icon']==I[P[i][1]]['escenas'][0]['icon']
    return mal,uno,P
mal,uno,P=min((intento(s) for s in range(300)),key=lambda q:q[0]); print('coincidencias de tema cercanas',mal)
H=['12:23','16:37','19:07']; C=[('2027-01-06T19:07:00',uno)]
for i,p in enumerate(P):
    k=i%3; C+=[(f'{dia(i)}T{h}:00',v) for h,v in zip(H,p[k:]+p[:k])]
MUS='Música: «Discovery Hit» y «On the Shore» — Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 — creativecommons.org/licenses/by/4.0/'
def post(f,i):
    v=I[i]; T=v['titulo']; reto=v['tipo']=='reto'
    tg=list(dict.fromkeys(v['tags']+['vayadato','curiosidades','sabiasque']))
    cu='¿Lo has sacado? Cuéntanoslo en los comentarios.\n\nJuego original de VAYA DATO. Voz sintética (IA) · Voz: ElevenLabs.' if reto else f"Fuentes: {v['fuentes']}\n\nAnimación original de VAYA DATO. Narración con voz sintética (IA) · Voz: ElevenLabs."+('' if v['tipo']=='mito' else ' Los documentos en pantalla son recreaciones ilustrativas.')
    u=f'https://raw.githubusercontent.com/nexoracore24/CLIPS/@SHA@/{i}/{i}'
    return dict(autoPublish=True,draft=False,text=f"{T}\n\n{cu}\n\n{MUS}\n\n"+' '.join('#'+t for t in tg),providers=[{'network':n} for n in('facebook','instagram','tiktok','youtube')],publicationDate=dict(dateTime=f,timezone='Europe/Madrid'),media=[u+'.mp4'],videoThumbnailUrl=u+'_portada.png',facebookData=dict(type='REEL',title=T),instagramData=dict(type='REEL',isAiGenerated=True,showReelOnFeed=True),youtubeData=dict(title=T+' #shorts',type='short',privacy='public',tags=tg,category='EDUCATION',madeForKids=False),tiktokData=dict(privacyOption='PUBLIC_TO_EVERYONE',title=T,isAigc=True))
O=[dict(fecha=f+'+01:00',id=i,info=post(f,i)) for f,i in C]
assert len(O)==160==len({o['id'] for o in O})==len({o['fecha'] for o in O})
assert all(len(o['info']['youtubeData']['title'])<=100 and not any(' ' in t for t in o['info']['youtubeData']['tags']) for o in O),[o['id'] for o in O]
print('texto máx',max(len(o['info']['text']) for o in O),'título máx',max(len(o['info']['youtubeData']['title']) for o in O),'sin fuentes',[o['id'] for o in O if I[o['id']]['tipo']!='reto' and not I[o['id']]['fuentes']])
json.dump(O,open('calendario.json','w'),ensure_ascii=False,indent=1)
