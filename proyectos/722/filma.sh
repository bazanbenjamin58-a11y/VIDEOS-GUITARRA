O=$1; cd $(dirname $0); export ESC=67 MUE=28; rm -f $O/LISTO
for x in "C 0 45 1" "D 0 80 1" "A 0 108 3" "B 0 111 3" "E 0 195 3" "F 0 96 3" "G 0 156 3" "C 46 116 2"; do python3 escenas.py $O $x; done; touch $O/LISTO
