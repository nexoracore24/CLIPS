import json,datos1,datos2,datos3,mitos1,mitos2,retos
from base import L
IC=json.load(open('iconos.json'))['icons']
def b(o):
    if isinstance(o,dict):
        for k,x in o.items():
            if k in('icon','ia','ib','k','icons','ic') and k!='k' or (k=='k' and 'x' in o):
                for q in (x if isinstance(x,list) else [x]):
                    if q not in IC: print('SIN ICONO',q)
            b(x)
    elif isinstance(o,list): [b(x) for x in o]
for v in L: b(v)
assert len({v['id'] for v in L})==len(L); json.dump(L,open('guiones.json','w'),ensure_ascii=False,indent=1)
print(len(L),'caracteres',sum(len(' '.join(v['voz'])) for v in L)); 
if __name__=='__main__':
    for v in L:
        if v['tipo']=='reto': print(v['id'],v['titulo'],'|',v['voz'])
