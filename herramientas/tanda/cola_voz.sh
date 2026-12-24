# pide de a 8 las voces que faltan, en orden, hasta que no quede cupo o existan todas (voz/parar lo termina)
cd /home/user/videos-guitarra; rm -f $SC/voz/parar; vueltas=0
while [ ! -e $SC/voz/parar ]; do
  L=$($SC/wh/bin/python - <<'P'
import os,sys
sys.path.insert(0,'/home/user/videos-guitarra/herramientas')
import voz_lote as v
S=os.environ['SC']+'/voz/'
prim=[int(x) for x in open(S+'primero.txt').read().split()] if os.path.exists(S+'primero.txt') else []
mal={}
if os.path.exists(S+'malos.txt'):
    for x in open(S+'malos.txt').read().split(): mal[int(x)]=mal.get(int(x),0)+1
f=[]
for n in prim+[x for x in range(166,1000) if x not in prim]:
    if os.path.exists(f'{v.REPO}/proyectos/{n}/video.py') and not os.path.exists(v.archivo(v.guion(n))) and mal.get(n,0)<3: f.append(n)
f.sort(key=lambda n: mal.get(n,0)>0)     # los que fallaron, al final
print(*f[:8])
P
)
  [ -z "$L" ] && { echo "TODAS"; break; }
  timeout 1800 $SC/wh/bin/python herramientas/voz_lote.py $L > $SC/voz/ult.txt 2>&1; r=$?
  date -u +%H:%M; cat $SC/voz/ult.txt
  grep -oE "^  [0-9]+: NO SE" $SC/voz/ult.txt | grep -oE "[0-9]+" >> $SC/voz/malos.txt
  [ $r = 3 ] && { echo "SIN CUPO"; break; }
  [ $r != 0 ] && [ $r != 9 ] && { vueltas=$((vueltas+1)); [ $vueltas -ge 3 ] && { echo "TRES FALLAS SEGUIDAS"; break; }; sleep 60; continue; }
  vueltas=0; sleep 8
done
