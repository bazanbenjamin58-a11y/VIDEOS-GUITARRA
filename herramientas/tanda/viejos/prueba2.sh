# hoja de prueba de un video viejo con fondos 3D:  prueba2.sh NN
cd /home/user/videos-guitarra; export VIDEOS_ANIMADOS=$SC/va
SOLO="${T:-0.6,3,5.5,8,10.5,13,15.5}" python3 herramientas/gemini_voz.py proyectos/$1/video.py Charon > $SC/t23/$1.log 2>&1
python3 herramientas/hoja.py $1 $SC/t23/h$1.jpg >> $SC/t23/$1.log 2>&1
echo "== $1 $(tail -3 $SC/t23/$1.log | tr '\n' '|')"
