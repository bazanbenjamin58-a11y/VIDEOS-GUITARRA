# tj.sh nombre NN NN ...: arma la hoja de tarjetas y la deja lista para mirar en $SC/t23/<nombre>.jpg (1500 px de ancho)
o=$1; shift; cd /home/user/videos-guitarra; COL=${COL:-5} python3 $SC/t23/tarjetas.py $SC/t23/_$o.jpg "$@" 2>&1 | grep -v " 5 $"
python3 - $SC/t23/_$o.jpg $SC/t23/$o.jpg <<'P'
import sys
from PIL import Image
im=Image.open(sys.argv[1]); w,h=im.size; W=1500; im.resize((W,h*W//w),Image.LANCZOS).save(sys.argv[2],quality=86); print(W,h*W//w)
P
