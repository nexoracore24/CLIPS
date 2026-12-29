#!/usr/bin/env python3
# variantes.py ID "GANCHO" [VIDEO]  → genera en /home/user/clips-2-/ID/:
#   ID_zoom.mp4  (paso 3 del método: zoom 1,05, mismo audio)
#   ID_gancho.mp4 (paso 4: texto de gancho nuevo en tarjeta blanca, primeros 4 s)
#   ID_zoom_portada.png, ID_gancho_portada.png
# No toca el vídeo original. Sin créditos.
import sys, os, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont
vid, gancho = sys.argv[1], sys.argv[2]
D = f'/home/user/clips-2-/{vid}'
src = sys.argv[3] if len(sys.argv) > 3 else max([f'{D}/{f}' for f in os.listdir(D) if f.endswith('.mp4') and f.startswith(vid) and 'zoom' not in f and 'gancho' not in f], key=os.path.getmtime)
FONT = '/home/user/viral/curiosos/app/public/Montserrat.ttf'
def tarjeta(path):
    W, H = 1080, 1920; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, 58); 
    try: f.set_variation_by_axes([900])
    except Exception: pass
    lines = textwrap.wrap(gancho, 24)[:3]; lh = 72
    bw = max(d.textlength(l, font=f) for l in lines) + 90; bh = lh * len(lines) + 56
    x0, y0 = (W - bw) / 2, 110
    d.rounded_rectangle([x0 + 8, y0 + 10, x0 + bw + 8, y0 + bh + 10], 28, fill=(0, 0, 0, 90))
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 28, fill=(255, 255, 255, 255))
    for i, l in enumerate(lines): d.text((W / 2, y0 + 28 + i * lh + lh / 2 - 4), l, font=f, fill=(17, 17, 17), anchor='mm')
    im.save(path)
card = f'/tmp/card_{vid}.png'; tarjeta(card)
enc = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart']
run = lambda a: subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y'] + a, check=True)
run(['-i', src, '-vf', 'scale=1134:2016:flags=lanczos,crop=1080:1920', *enc, f'{D}/{vid}_zoom.mp4'])
run(['-i', src, '-loop', '1', '-t', '4.6', '-i', card, '-filter_complex', "[1]format=rgba,fade=t=out:st=4.0:d=0.6:alpha=1[c];[0][c]overlay=0:0:eof_action=pass", *enc, f'{D}/{vid}_gancho.mp4'])
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
run(['-ss', f'{dur*0.35:.2f}', '-i', f'{D}/{vid}_zoom.mp4', '-frames:v', '1', f'{D}/{vid}_zoom_portada.png'])
run(['-ss', '1.2', '-i', f'{D}/{vid}_gancho.mp4', '-frames:v', '1', f'{D}/{vid}_gancho_portada.png'])
print('OK', vid, src)
