# genera los proyectos de la tanda 2 desde los guiones que haya
cd /home/user/videos-guitarra; export SC
cat $SC/t16/cab.py | sed '/^v(166/,$d' > $SC/t21/gen.py; cat $SC/t21/[c-h][0-9].py >> $SC/t21/gen.py
echo 'json.dump(V,open(os.environ["SC"]+"/t21/caps.json","w"),ensure_ascii=False); print(len(V),"videos", sorted(V)[0], sorted(V)[-1])' >> $SC/t21/gen.py
python3 $SC/t21/gen.py
