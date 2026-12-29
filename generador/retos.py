import random
from base import L
def R(id,titulo,tags,portada,voz,**e):
    L.append(dict(id=f'VN{id}',tipo='reto',titulo=titulo,tags=tags.split()+['reto','juegomental'],portada=portada,voz=voz,escena=e,fuentes=''))
# ---- encuentra el diferente
DIF=[(121,'tiger-face','leopard','ANIMALES','Uno de estos tigres no es un tigre. Tienes cinco segundos.','un leopardo',5,'cat-face'),
(122,'red-apple','tomato','FRUTAS','Entre todas estas manzanas se ha colado un tomate. ¡Encuéntralo!','el tomate',7,0),
(123,'grinning-face-with-smiling-eyes','beaming-face-with-smiling-eyes','CARAS','Todas estas caras son iguales. Menos una. ¿La ves?','la cara distinta',7,0),
(124,'dog-face','wolf','PERROS','Entre tantos perros se esconde un lobo. Tienes cinco segundos.','el lobo',7,0),
(125,'tangerine','peach','FRUTAS','Hay un melocotón escondido entre las mandarinas. ¿Dónde está?','el melocotón',7,0),
(126,'full-moon','waning-gibbous-moon','LUNAS','Una de estas lunas no está llena del todo. ¡Búscala!','la luna que mengua',6,0),
(127,'dolphin','shark','EN EL MAR','Entre los delfines hay un tiburón. ¡Encuéntralo antes de que te encuentre él!','el tiburón',7,0),
(128,'croissant','bagel','PANADERÍA','Entre los cruasanes hay una rosquilla. ¿La encuentras en cinco segundos?','la rosquilla',7,0),
(129,'blue-heart','light-blue-heart','CORAZONES','Uno de estos corazones es de otro azul. ¿Lo ves?','el corazón más claro',7,0)]
for i,a,b,c,v,q,n,_ in DIF:
    r=random.Random(i); f,co=r.choice([(f,co) for f in range(n) for co in range(n) if f>0])
    if i==121:a='tiger-face';b='lion';v='Entre todos estos tigres hay un león. Tienes cinco segundos.';q='el león';n=7
    R(i,{'ANIMALES':'¿Ves al león entre los tigres?','FRUTAS':v.split('.')[0].split('¡')[0].strip(),'CARAS':'Una cara es distinta, ¿la ves?','PERROS':'Encuentra al lobo entre los perros','LUNAS':'Una luna no está llena, ¿la ves?','EN EL MAR':'Encuentra al tiburón entre los delfines','PANADERÍA':'¿Dónde está la rosquilla?','CORAZONES':'Un corazón es distinto, ¿lo ves?'}[c],'encuentraeldiferente agudezavisual',['SOLO 5 SEGUNDOS','¿LO VES?','UNO ES DIFERENTE'],[v,f'¡Aquí estaba {q}! ¿Lo has visto a tiempo?'],tipo='diferente',cab='ENCUENTRA EL DIFERENTE',n=n,pos=f*n+co,ia=a,ib=b,r='¿LO VISTE A TIEMPO?')
# ---- cuenta
for i,a,otros,n,nom,gen in [(130,'cat-face',['dog-face','fox','panda'],9,'gatos','s'),(131,'butterfly',['honeybee','lady-beetle','bird'],8,'mariposas','as'),(132,'strawberry',['cherries','red-apple','tomato'],11,'fresas','as'),(133,'star',['yellow-circle','sun','glowing-star'],10,'estrellas de cinco puntas','as'),(134,'penguin',['duck','owl','bird'],7,'pingüinos','s'),(135,'balloon',['lollipop','party-popper','wrapped-gift'],12,'globos','s')]:
    if i==133: otros=['yellow-circle','sun','crescent-moon']; nom='estrellas'
    r=random.Random(i); c=[(x,y) for y in range(6) for x in range(6)]; r.shuffle(c); c=c[:30]; it=[]
    for k,(x,y) in enumerate(c):
        s=r.randint(104,128); it.append(dict(k=a if k<n else r.choice(otros),x=140+x*160+r.randint(-14,14),y=582+y*159+r.randint(-14,14),s=s,r=round(r.uniform(-.4,.4),2)))
    r.shuffle(it); q='Cuántas' if gen=='as' else 'Cuántos'
    R(i,f'¿{q} {nom} hay?','cuenta agudezavisual',['PONTE A PRUEBA',f'¿{q.upper()} HAY?',nom.upper()],[f'¿{q} {nom} hay? Cuenta rápido: tienes seis segundos.',f'Hay {n}. ¿Los contaste bien?' if gen=='s' else f'Hay {n}. ¿Las contaste bien?'],tipo='cuenta',cab=f'¿{q.upper()} {nom.upper()} HAY?',dur=6,ia=a,items=it,r='¿ACERTASTE?')
# ---- acertijos
for i,l,ic,sol,resp,tit in [
(136,['CUANTO MÁS LE QUITAS,','MÁS GRANDE SE HACE.','¿QUÉ ES?'],'hole','UN AGUJERO','Un agujero. Cuanto más quitas, más grande es.','Cuanto más le quitas, más grande se hace'),
(137,['TIENE DIENTES','Y NO MUERDE.','¿QUÉ ES?'],'hair-pick','EL PEINE','¡El peine! Tiene dientes, pero no muerde.','Tiene dientes y no muerde'),
(138,['SI ME NOMBRAS,','DESAPAREZCO.','¿QUIÉN SOY?'],'shushing-face','EL SILENCIO','El silencio. En cuanto lo nombras, se rompe.','Si me nombras, desaparezco'),
(139,['TENGO CIUDADES SIN CASAS','Y RÍOS SIN AGUA.','¿QUÉ SOY?'],'world-map','UN MAPA','¡Un mapa! Ciudades sin casas y ríos sin agua.','Tengo ciudades sin casas y ríos sin agua'),
(140,['SECA Y SECA,','Y CADA VEZ','ESTÁ MÁS MOJADA.','¿QUÉ ES?'],'bathtub','LA TOALLA','¡La toalla! Te seca a ti, y se moja ella.','Cuanto más seca, más mojada está'),
(141,['EL PADRE DE ANA','TIENE CINCO HIJAS:','NANA, NENE, NINI, NONO...','¿CÓMO SE LLAMA LA QUINTA?'],'girl','ANA','¡Ana! Lo decía al principio. ¿Has dicho Nunu?','¿Cómo se llama la quinta hija?'),
(142,['¿QUÉ PESA MÁS:','UN KILO DE HIERRO','O UN KILO DE PLUMAS?'],'balance-scale','PESAN LO MISMO','Pesan lo mismo: un kilo es un kilo.','¿Un kilo de hierro o un kilo de plumas?'),
(143,['ADELANTAS AL SEGUNDO','EN UNA CARRERA.','¿EN QUÉ PUESTO VAS?'],'2nd-place-medal','EL SEGUNDO','Vas segundo. Al primero todavía no lo has alcanzado.','Adelantas al segundo: ¿en qué puesto vas?'),
(144,['¿CUÁNTOS MESES','DEL AÑO','TIENEN 28 DÍAS?'],'calendar','¡LOS DOCE!','¡Todos! Los doce tienen, al menos, 28 días.','¿Cuántos meses tienen 28 días?'),
(145,['SUBE Y BAJA','PERO NUNCA','SE MUEVE DEL SITIO.','¿QUÉ ES?'],'ladder','LA ESCALERA','¡La escalera! Sube y baja, pero no se mueve.','Sube y baja, pero no se mueve'),
(146,['UN BATE Y UNA PELOTA','CUESTAN 1,10 €.','EL BATE CUESTA','1 € MÁS QUE LA PELOTA.','¿CUÁNTO VALE LA PELOTA?'],'baseball','5 CÉNTIMOS','Cinco céntimos. Si costara diez, el bate valdría uno diez, y juntos serían uno veinte.','El problema que casi todos fallan'),
(147,['TIENE CUELLO','PERO NO CABEZA.','¿QUÉ ES?'],'t-shirt','LA CAMISETA','La camiseta. ¿Habías dicho la botella? ¡También vale!','Tiene cuello pero no cabeza')]:
    v0=' '.join(l).lower().capitalize()
    v0={141:'El padre de Ana tiene cinco hijas: Nana, Nene, Nini, Nono... ¿Cómo se llama la quinta?',146:'Un bate y una pelota cuestan un euro con diez. El bate cuesta un euro más que la pelota. ¿Cuánto vale la pelota?',138:'Si me nombras, desaparezco. ¿Quién soy?',142:'¿Qué pesa más: un kilo de hierro o un kilo de plumas?',143:'Adelantas al segundo en una carrera. ¿En qué puesto vas?',144:'¿Cuántos meses del año tienen 28 días?'}.get(i) or '. '.join(p.strip()[:1].upper()+p.strip()[1:] for p in v0.replace('?','').split('.')).replace('. ¿','. ¿')+'?'
    v0=v0.replace('¿qué','¿Qué').replace('¿quién','¿Quién')
    R(i,tit,'acertijo adivinanza',['ACERTIJO','¿LO SACAS?','TIENES 6 SEGUNDOS'],[v0,resp],tipo='acertijo',cab='ACERTIJO',dur=6,lineas=l,icon=ic,sol=sol,r='¿LO SACASTE?')
# ---- sombras
for i,ic,sol,un in [(148,'giraffe','UNA JIRAFA','una jirafa'),(149,'lobster','UNA LANGOSTA','una langosta'),(150,'bicycle','UNA BICICLETA','una bicicleta'),(151,'pineapple','UNA PIÑA','una piña'),(152,'saxophone','UN SAXOFÓN','un saxofón'),(153,'hedgehog','UN ERIZO','un erizo')]:
    R(i,['¿De quién es esta sombra?','¿Qué animal es esta sombra?','¿Qué objeto se esconde en la sombra?','Adivina la sombra','¿Qué instrumento es esta sombra?','¿Reconoces esta silueta?'][i-148],'sombra adivina',['¿QUÉ ES?','ADIVINA LA SOMBRA','TIENES 5 SEGUNDOS'],['¿De quién es esta sombra? Tienes cinco segundos.' if i in(148,149,153) else '¿Qué es esta sombra? Tienes cinco segundos.',f'¡Es {un}! ¿Lo habías adivinado?'],tipo='sombra',cab='¿QUÉ ES?',icon=ic,sol=sol,r='¿LO ADIVINASTE?')
# ---- memoria
for i,ics,f,s in [(154,'pizza guitar soccer-ball cactus rocket glasses',3,'el cactus'),(155,'umbrella key banana clown-face anchor drum',1,'la llave'),(156,'ice-cream train crown frog hammer balloon',4,'el martillo'),(157,'robot carrot trumpet kite watch snail',2,'la trompeta'),(158,'turtle camera lemon top-hat airplane candle',5,'la vela'),(159,'octopus bell watermelon scissors car magnet',0,'el pulpo')]:
    R(i,f'Juego de memoria {i-153}: ¿qué objeto ha desaparecido?','memoria',['JUEGO DE MEMORIA','¿CUÁL FALTA?','6 OBJETOS'],['Memoriza estos seis objetos. Uno va a desaparecer.',f'¡Faltaba {s}! ¿Te acordabas?'],tipo='memoria',cab='¿CUÁL FALTA?',ic=ics.replace('car ','automobile ').split(),falta=f,r=s.upper())
# ---- cálculo (la última fila se calcula aquí; × va antes que +)
NM={'red-apple':'la manzana','pizza':'la pizza','cat-face':'el gato','rocket':'el cohete','doughnut':'el dónut','soccer-ball':'el balón'}
def ev(e,val):
    x=''.join({'×':'*'}.get(q,q) if q in '+-×' else str(val[q]) for q in e.split()); return eval(x)
for i,val,fs,exp in [(160,{'red-apple':6,'banana':4,'grapes':3},['red-apple + red-apple','red-apple + banana','banana + grapes','red-apple + banana + grapes'],''),
(161,{'pizza':5,'hamburger':7,'french-fries':2},['pizza + pizza','pizza + hamburger','hamburger - french-fries','pizza + hamburger × french-fries'],'Primero se multiplica'),
(162,{'cat-face':8,'dog-face':3,'mouse-face':1},['cat-face + cat-face','cat-face - dog-face','dog-face + mouse-face','cat-face + dog-face - mouse-face'],''),
(163,{'rocket':10,'star':2,'full-moon':6},['rocket + rocket','rocket - star','full-moon + star','rocket + star × full-moon'],'Primero se multiplica'),
(164,{'doughnut':9,'cookie':4,'cupcake':5},['doughnut + doughnut','doughnut + cookie','cupcake - cookie','doughnut + cupcake - cookie'],''),
(165,{'soccer-ball':7,'basketball':3,'tennis':2},['soccer-ball + soccer-ball','soccer-ball - basketball','basketball + tennis','soccer-ball + basketball × tennis'],'Primero se multiplica')]:
    F=[dict(e=e.split(),v=ev(e,val)) for e in fs]; v=F[-1]['v']
    R(i,f'Muchos fallan esta cuenta: ¿{NM[fs[-1].split()[0]]} vale lo que crees?' if exp else f'¿Cuánto vale {NM[fs[-1].split()[0]]}?','matematicas calculo',['PONTE A PRUEBA','RESUÉLVELO','SIN CALCULADORA'],['¿Cuánto vale la última línea? Tienes ocho segundos.',f'{exp+", así que son" if exp else "La respuesta es"} {v}.'],tipo='calculo',cab='¿CUÁNTO VALE?',dur=8,fil=F,r='PRIMERO SE MULTIPLICA' if exp else '¿LO CLAVASTE?')
# ---- vasos
for i,ic,no,n,d in [(166,'basketball','la pelota',7,.5),(167,'coin','la moneda',8,.46),(168,'gem-stone','el diamante',9,.44),(169,'egg','el huevo',8,.46),(170,'ring','el anillo',9,.42),(171,'strawberry','la fresa',10,.4)]:
    r=random.Random(i); m=[];
    while len(m)<n:
        q=r.choice([[0,1],[1,2],[0,2]])
        if not m or q!=m[-1]: m.append(q)
    R(i,f'¿Dónde está {no}?','concentracion',['NO LA PIERDAS DE VISTA' if no[0:2]=='la' else 'NO LO PIERDAS DE VISTA','¿DÓNDE ESTÁ?','1, 2 O 3'],[f'Sigue {no} y no {"la" if no[:2]=="la" else "lo"} pierdas de vista.','¡Aquí estaba! ¿Acertaste el vaso?'],tipo='vasos',cab='¿EN QUÉ VASO ESTÁ?',bola=r.randrange(3),icon=ic,mov=m,d=d,r='¿LO SEGUISTE?')
