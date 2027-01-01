# Todo el 725 a calidad final: filma.sh SALIDA   (lo hecho se saltea; unas 5 h: si una tarea se corta a las 2 h, se vuelve a lanzar)
# Van todos los cuadros de verdad: hay números, letras y giros. Si Blender se cae, reintenta; LISTO aparece solo cuando están todos.
O=$1; cd $(dirname $0); mkdir -p $O; export ESC=67 MUE=20; rm -f $O/LISTO; TOTAL=936
for v in $(seq 40); do
  for x in "A 0 338" "B 0 156" "C 0 165" "D 0 83" "E 0 189"; do
    python3 escenas.py $O $x 1 > $O/sal.txt 2>$O/err.txt; r=$?; [ $r -ne 0 ] && { echo "$(date +%T) [$x] salida $r: $(grep -v -i deprec $O/err.txt | tail -1 | cut -c1-200)" >> $O/caidas.txt; sleep 5; }
  done
  [ $(ls $O/?_*.png | wc -l) -ge $TOTAL ] && { touch $O/LISTO; break; }; sleep 20
done
