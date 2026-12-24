# renderiza en tamaño final, de a uno, el primer escenario de cola3d.txt que falte (se puede editar mientras corre; "fin" lo termina)
tail --pid=$1 -f /dev/null; rm -f $SC/f3/parar3d
hecho(){ python3 - $1 <<'P'
import glob,sys
from PIL import Image
g=glob.glob(f'/home/user/videos-guitarra/fondos/fondo_{int(sys.argv[1]):02d}_*.jpg')
sys.exit(0 if g and Image.open(g[0]).size==(1080,1920) else 1)
P
}
while true; do
  [ -e $SC/t23/parar3d ] && break; s=
  for n in $(cat $SC/t23/cola3d.txt); do [ $n = fin ] && { echo FIN; exit; }; grep -qx $n $SC/t23/fallo3d.txt 2>/dev/null && continue; hecho $n || { s=$n; break; }; done
  [ -z "$s" ] && { sleep 5; continue; }
  bash $SC/ffin.sh $s; hecho $s || echo $s >> $SC/t23/fallo3d.txt
done
