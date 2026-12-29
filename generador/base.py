L=[]
def D(id,titulo,tags,icon,t,s,v,doc,fuente,prop,fin,tag='¿SABÍAS QUE...?'):
    """v: 4 frases | doc: cabecera,subtítulo,dato grande,icono | prop: rótulo,iconos,título,subtítulo | fin: icono,título"""
    L.append(dict(id=id,tipo='dato',titulo=titulo,tags=tags.split(),tag=tag,portada=[tag,t,s],fuente='Fuente: '+fuente,fuentes=fuente,voz=v,escenas=[
     dict(k='gancho',icon=icon,t=t,s=s),dict(k='doc',head=doc[0],small=doc[1],big=doc[2],icon=doc[3]),
     dict(k='prop',label=prop[0],icons=prop[1].split(),t=prop[2],s=prop[3]),dict(k='final',icon=fin[0],t=fin[1],s='¿LO SABÍAS?')]))
def M(id,titulo,tags,icon,t,s,ok,v,ver,fuente,prop,fin):
    """ver: título, subtítulo del veredicto"""
    L.append(dict(id=id,tipo='mito',titulo=titulo,tags=tags.split(),tag='¿VERDAD O MITO?',portada=['¿VERDAD O MITO?',t,s],fuente='Fuente: '+fuente,fuentes=fuente,voz=v,escenas=[
     dict(k='gancho',icon=icon,t=t,s=s),dict(k='veredicto',ok=ok,v='VERDAD' if ok else 'MITO',icon=icon,t=ver[0],s=ver[1]),
     dict(k='prop',label=prop[0],icons=prop[1].split(),t=prop[2],s=prop[3]),dict(k='final',icon=fin[0],t=fin[1],s='¿LO SABÍAS?')]))
