# Todo el 723 a calidad final: filma.sh SALIDA   (lo hecho se saltea; unas 2 h 20 min: si una tarea se corta a las 2 h, se vuelve a lanzar)
O=$1; cd $(dirname $0); export ESC=67 MUE=28; rm -f $O/LISTO
for x in "A 0 45 1" "I 0 18 3" "I 19 73 1" "K 0 36 3" "K 38 67 1" "J 0 102 2" "V 0 64 2" "H 0 78 2" "A 48 129 3" "M 0 114 3" "G 0 93 3" "L 0 96 3" "B 0 72 3"; do python3 escenas.py $O $x > /dev/null 2>$O/err.txt; done; touch $O/LISTO
