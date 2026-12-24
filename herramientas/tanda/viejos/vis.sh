# hoja de control de finales: vis.sh salida.jpg NN NN ... (4 cuadros por video)
out=$1; shift; d=$SC/va/vis; mkdir -p $d; rm -f $d/*.jpg
for n in "$@"; do f=$(ls $SC/va/listos/$n\ *.mp4); D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
 for k in 1 2 3 4; do t=$(python3 -c "print([.6,$D*.36,$D*.62,$D-1.9][$k-1])"); ffmpeg -v error -y -ss $t -i "$f" -frames:v 1 -vf scale=216:-1 $d/$n-$k.jpg & done; wait
 ffmpeg -v error -y -i $d/$n-1.jpg -i $d/$n-2.jpg -i $d/$n-3.jpg -i $d/$n-4.jpg -filter_complex hstack=4 $d/f$n.jpg; done
L=(); for n in "$@"; do L+=(-i $d/f$n.jpg); done
N=$#; python3 - "$out" "$@" <<'P'
import sys
from PIL import Image
import os
d=os.environ['SC']+'/va/vis/'; ns=sys.argv[2:]
im=[Image.open(d+f'f{n}.jpg') for n in ns]; w,h=im[0].size; c=2; r=(len(im)+1)//2
o=Image.new('RGB',(w*c+12,h*r))
for i,x in enumerate(im): o.paste(x,((i%c)*(w+12),(i//c)*h))
o.save(sys.argv[1],quality=86)
P
