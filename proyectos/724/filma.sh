# Todo el 724 a calidad final: filma.sh SALIDA   (lo hecho se saltea; unas 3 h 30 min: si una tarea se corta a las 2 h, se vuelve a lanzar)
O=$1; cd $(dirname $0); export ESC=67 MUE=20; rm -f $O/LISTO
for x in "0 135 3" "135 183 2" "183 255 1" "255 333 3" "333 351 2" "351 401 1" "401 413 2" "413 491 2" "491 803 3" "803 947 2"; do python3 escenas.py $O P $x > /dev/null 2>$O/err.txt; done; touch $O/LISTO
