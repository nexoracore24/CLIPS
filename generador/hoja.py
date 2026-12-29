import sys
from PIL import Image,ImageDraw
# hoja.py salida.jpg t1,t2 ID...: tira de control
o,ts,ids=sys.argv[1],sys.argv[2].split(','),sys.argv[3:]
w,h=230,409;C=11;f=[(i,t) for i in ids for t in ts];im=Image.new('RGB',(C*w,-(-len(f)//C)*h));d=ImageDraw.Draw(im)
for k,(i,t) in enumerate(f):
    q=Image.open(f'build/{i}_{t}.jpg').resize((w,h));im.paste(q,(k%C*w,k//C*h));d.text((k%C*w+4,k//C*h+4),i,fill='white')
im.save(o,quality=85)
