O=$1; export ESC=80 MUE=28
ESC=75 MUE=40 python3 guitarra.py $O placa
python3 guitarra.py $O/f peli 0 240; VERT=1 python3 guitarra.py $O/f peli 0 240
python3 guitarra.py $O/f peli 1 239; VERT=1 python3 guitarra.py $O/f peli 1 239
