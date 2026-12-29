"""Imprime las publicaciones listas para programar. Uso: posts.py SHA desde n   (orden del calendario; salta las que no están en ese commit)"""
import json,sys,subprocess
sha,a,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ok=set(subprocess.run(['git','ls-tree','-r','--name-only',sha],capture_output=True,text=True).stdout.split())
for k,o in list(enumerate(json.load(open('generador/calendario.json'))))[a:a+n]:
    if f"{o['id']}/{o['id']}.mp4" not in ok: print(k,o['id'],'FALTA'); continue
    print(k,o['fecha'],json.dumps(o['info'],ensure_ascii=False,separators=(',',':')).replace('@SHA@',sha))
