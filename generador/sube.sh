#!/bin/bash
# Comprueba y sube los vídeos ya terminados según los registros de render. Uso: sube.sh
cd "$(dirname "$0")/.."
for i in $(grep -h ^OK generador/build/render*.log | cut -d' ' -f2); do git ls-files --error-unmatch $i/$i.mp4 >/dev/null 2>&1 && continue
 r=$(ffprobe -v error -show_entries stream=codec_name,width,height -show_entries format=duration -of csv=p=0 $i/$i.mp4 | tr '\n' ' '); case "$r" in *h264,1080,1920*aac*) git add $i/$i.mp4 $i/${i}_portada.png; echo -n "$i ";; *) echo "MAL $i $r";; esac; done
git commit -qm "Vídeos nuevos de VAYA DATO

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SQKSHwConAcxEB6oRdj1hG" && git push -q -u origin claude/zealous-mccarthy-suovo9; echo; git rev-parse HEAD; git status -sb | head -1
