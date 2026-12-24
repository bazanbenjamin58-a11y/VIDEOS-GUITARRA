cd /home/user/videos-guitarra
SOLO="${T:-0.6,3,5.5,8,10.5,13,15.5}" herramientas/render.sh $1 >$SC/t16/$1.log 2>&1
python3 herramientas/hoja.py $1 $SC/t16/h$1.jpg >>$SC/t16/$1.log 2>&1
echo "== $1 $(grep -v 'toma descartada' $SC/t16/$1.log | tail -4 | tr '\n' '|')"
