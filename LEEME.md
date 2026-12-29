# Paquete VK01–VK30 · VAYA DATO

Contenido: carpetas `VK01/ … VK30/`, cada una con:
- `VKxx.mp4` (V1, 1080×1920, 30 fps)
- `VKxx_portada.png`
- `VKxx_zoom.mp4` + portada (V3, solo Instagram, +3 días)
- `VKxx_gancho.mp4` + portada (V4, solo Instagram, +7 días)

Además:
- `publicar.json`: por vídeo, fechas (V1, V3, V4), título, texto completo, etiquetas de YouTube y URL raw que tendrá cada archivo en CLIPS-2-.
- `ganchos.tsv`: gancho de cada vídeo.

## Pasos en la sesión nueva (con CLIPS-2- seleccionado)
1. Descomprimir los zip `VKxx-VKyy.zip` dentro del repositorio CLIPS-2- (quedan `VK01/ … VK30/` en la raíz, con `VKxx.mp4` y `VKxx_portada.png`).
1b. Generar las variantes V3/V4: copiar `herramientas/Montserrat.ttf` a `/home/user/viral/curiosos/app/public/Montserrat.ttf` (o cambiar FONT en el script) y, para cada ID, `python3 herramientas/variantes.py ID "GANCHO"` con el gancho de `ganchos.tsv` (columna 2). Ajustar la ruta `D` del script a la carpeta del repositorio si no es `/home/user/clips-2-`.
2. `git add VK* && git commit -m "VK01–VK30" && git push origin main`.
3. Comprobar que `https://raw.githubusercontent.com/NexoraSolutions24/CLIPS-2-/main/VK01/VK01.mp4` responde 200.
4. Metricool (blogId 8884525, Europe/Madrid), para cada entrada de `publicar.json`:
   - V1 en facebook (REEL), instagram (TRIAL_REEL, isAiGenerated, showReelOnFeed), tiktok (PUBLIC_TO_EVERYONE, isAigc), youtube (short, public, EDUCATION, madeForKids false, título + " #shorts"), en `fecha_V1`, con `videoThumbnailUrl` = portada.
   - Instagram V3 (`video_zoom`) en `fecha_IG_V3_zoom` y V4 (`video_gancho`) en `fecha_IG_V4_gancho`, ambos TRIAL_REEL.
   - Antes, revisar con getScheduledPosts que no choque con lo ya programado (VJ27–VJ30 el 29-12; IG 10:07/14:47/21:07 hasta el 22-01).
   - Metricool Free tiene 20 huecos/mes: si se alcanza el límite, programar lo que quepa y dejar el resto para el mes siguiente.
5. Paso 2 del método (pasar el reel de prueba al perfil): a mano en la app de Instagram a las 72 h.

Voz: Brian (ElevenLabs, plan gratuito, uso no comercial, atribución en el texto). Ningún vídeo está aprobado hasta la revisión audiovisual del usuario.
