# Todo el 724 a calidad final: filma.sh SALIDA   (lo hecho se saltea; unas 5 h: si una tarea se corta a las 2 h, se vuelve a lanzar)
# Con el dial en pantalla van todos los cuadros: si se interpolan, las letras se rompen.
# Si Blender se cae, reintenta; LISTO aparece solo cuando están todos los cuadros.
O=$1; cd $(dirname $0); export ESC=67 MUE=20; rm -f $O/LISTO; TOTAL=599
for v in $(seq 40); do
  for x in "903 947 1" "0 255 1" "255 333 3" "333 413 1" "413 491 2" "491 803 3" "803 903 2"; do
    python3 escenas.py $O P $x > $O/sal.txt 2>$O/err.txt; r=$?; [ $r -ne 0 ] && { echo "$(date +%T) [$x] salida $r: $(grep -v -i deprec $O/err.txt | tail -1 | cut -c1-200)" >> $O/caidas.txt; sleep 5; }
  done
  [ $(ls $O/P_*.png | wc -l) -ge $TOTAL ] && { touch $O/LISTO; break; }; sleep 20
done
