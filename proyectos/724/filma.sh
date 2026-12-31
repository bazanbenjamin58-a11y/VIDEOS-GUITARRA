# Todo el 724 a calidad final: filma.sh SALIDA   (lo hecho se saltea; unas 3 h 45 min: si una tarea se corta a las 2 h, se vuelve a lanzar)
# Si Blender se cae, reintenta; LISTO aparece solo cuando están todos los cuadros.
O=$1; cd $(dirname $0); export ESC=67 MUE=20; rm -f $O/LISTO; TOTAL=448
for v in $(seq 40); do
  for x in "0 135 3" "135 183 2" "183 255 1" "255 333 3" "333 351 2" "351 401 1" "401 413 2" "413 491 2" "491 803 3" "803 947 2"; do
    python3 escenas.py $O P $x > $O/sal.txt 2>$O/err.txt; r=$?; [ $r -ne 0 ] && { echo "$(date +%T) [$x] salida $r: $(grep -v -i deprec $O/err.txt | tail -1 | cut -c1-200)" >> $O/caidas.txt; sleep 5; }
  done
  [ $(ls $O/P_*.png | wc -l) -ge $TOTAL ] && { touch $O/LISTO; break; }; sleep 20
done
