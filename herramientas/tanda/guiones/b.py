v(190,"El capítulo más corto es una canción","pizarra","lofi",
 "El capítulo más corto de la Biblia… ¡es una canción! El Salmo ciento diecisiete tiene solo dos versículos. Y muy cerquita está el más largo: el ciento diecinueve, con ciento setenta y seis. ¡Y los dos se hicieron para cantar! ¿Vos preferís las canciones cortas o las largas?",
 ["EL CAPÍTULO","MÁS CORTO ES","UNA CANCIÓN"],"Salmo","cancion","¡DOS VERSÍCULOS!",
 [(None,107),("Salmo",84),("largo",105)],[(None,"señala"),("cancion","festeja"),("Salmo","explica"),("largo","susto"),("cantar","festeja"),("preferis","señala")],
 [("Salmo","cerquita","SALMO 117","2 VERSÍCULOS"),("cerquita",("dos",1),"SALMO 119","176 VERSÍCULOS"),(("dos",1),"preferis","LOS DOS SON","PARA CANTAR")],
 ("preferis","¿Preferís cortas","o largas?"),"izq","barrido","hojas","""
    P.tit(tp, w, "CORTO Y LARGO", AC)
    k = smooth(ramp(t % 4, 0.3, 2.2))
    P.rollo(tp, 60, 105, 190, 165, [])
    for i in range(2):
        tp.line([(76, 126 + i * 20), (174, 126 + i * 20)], 4, (110, 70, 34))
    tp.text(125, 212, "117", "arialblack", 40, TIZA)
    tp.text(125, 250, "2", "arialblack", 30, (255, 170, 60))
    y1 = 125 + 152 * k
    P.rollo(tp, 270, 105, 420, y1, [])
    for i in range(int((y1 - 135) / 9)):
        tp.line([(284, 128 + i * 9), (406 - (i % 3) * 14, 128 + i * 9)], 3, (110, 70, 34))
    tp.text(345, 309, "119", "arialblack", 36, TIZA)
    tp.text(345, 342, str(int(176 * k)), "arialblack", 28, (255, 170, 60))
""",size=60,tit="El capítulo más corto de la Biblia es una canción 📖🎶",alts=("Salmo 117 contra Salmo 119","Dos versículos y a cantar"),
 desc="El Salmo 117 es el capítulo más corto de la Biblia, con 2 versículos. El más largo, el Salmo 119, tiene 176 y está a dos capítulos de distancia. Los dos son cantos.",q="¿Preferís las canciones cortas o las largas?",tags="#biblia #salmos #musicacristiana #curiosidadesbiblicas #musica")

v(191,"La oración que pedía cuerdas","rojo","folk",
 "Este profeta terminó su oración… ¡con una nota para los músicos! Se llama Habacuc. Dice que aunque no haya higos, ni uvas, ni ovejas, igual se va a alegrar. Y la última línea pide que la toquen… ¡con instrumentos de cuerda! ¿Qué canción te levanta en un mal día?",
 ["TERMINÓ SU ORACIÓN","CON UNA NOTA","PARA LOS MÚSICOS"],"Habacuc","nota","¡PARA MÚSICOS!",
 [(None,112),("Habacuc",159),("instrumentos",80)],[(None,"señala"),("nota","susto"),("Habacuc","explica"),("alegrar","festeja"),("cuerda","festeja"),("levanta","señala")],
 [("Habacuc","igual","SIN HIGOS, SIN UVAS,","SIN OVEJAS"),("igual","ultima","IGUAL SE IBA","A ALEGRAR"),("ultima","levanta","HABACUC 3:19","CON CUERDAS")],
 ("levanta","¿Qué canción","te levanta?"),"der","fundido","hojas","""
    P.tit(tp, w, "HABACUC 3:19", AC)
    c, o = (196, 132, 60), (96, 54, 24)
    pts = [(150, 330), (128, 250), (140, 170), (178, 118)]
    ptd = [(330, 330), (352, 250), (340, 170), (302, 118)]
    for q in (pts, ptd):
        tp.line(q, 26, o)
        tp.line(q, 17, c)
    tp.line([(166, 126), (314, 126)], 18, o)
    tp.line([(166, 126), (314, 126)], 10, c)
    tp.rect(138, 312, 342, 350, fill=c, outline=o, w=5, r=12)
    u = t * 2.5
    act = int(u) % 7
    for i in range(7):
        x = 180 + i * 20
        a = 7 * math.exp(-(u % 1) * 3) if i == act else 0
        tp.line([(x + a * math.sin(math.pi * k / 14) * math.sin(t * 50 + k), 130 + k * 13) for k in range(15)], 4, (255, 210, 90) if i == act else (120, 90, 70))
    P.notas(tp, t, 380, 445, 320, 95, 3, AC, 0.9)
    P.notas(tp, t + 1, 30, 95, 320, 95, 3, AC, 0.9)
""",size=58,tit="Terminó su oración con una nota para los músicos 🎻🙏",alts=("El profeta que pidió cuerdas","Habacuc 3: cantar en un mal día"),
 desc="Habacuc 3 es una oración que termina con una indicación musical: para el director de los cantores, con instrumentos de cuerda. Antes dice que aunque falte todo, igual se va a alegrar.",q="¿Qué canción te levanta en un mal día?",tags="#biblia #habacuc #musicacristiana #historiasbiblicas #cuerdas")

v(192,"La jueza que cantó la victoria","azul","folk",
 "Ganaron la batalla… ¡y lo primero que hicieron fue cantar! Débora era jueza y profetisa en Israel. Después de la victoria cantó junto a Barac, y quedó todo escrito en Jueces cinco. Para muchos estudiosos, es de lo más antiguo de la Biblia. ¿Vos qué cantás cuando ganás?",
 ["GANARON Y","LO PRIMERO FUE","CANTAR"],"Debora","cantar","¡A CANTAR!",
 [(None,124),("Debora",123),("Jueces",164)],[(None,"señala"),("cantar","festeja"),("Debora","explica"),("Jueces","festeja"),("antiguo","susto"),("ganas","señala")],
 [("Debora","victoria","DÉBORA: JUEZA","Y PROFETISA"),("victoria","estudiosos","JUECES 5: LA","CANCIÓN ENTERA"),("estudiosos","ganas","DE LO MÁS ANTIGUO","DE LA BIBLIA")],
 ("ganas","¿Qué cantás","cuando ganás?"),"izq","barrido","luces","""
    P.rayos(tp, 240, 225, 60, 136, 18, (255, 226, 150), t * 0.5, 14)
    P.tit(tp, w, "JUECES 5", AC)
    b = 7 * abs(math.sin(t * 5))
    for x, c, pelo in ((168, (170, 60, 90), (60, 34, 22)), (312, (50, 110, 150), (40, 26, 20))):
        y = 178 - (b if x < 240 else 7 - b)
        if x < 240:
            tp.poly([(x - 44, y + 60), (x - 34, y - 26), (x, y - 44), (x + 34, y - 26), (x + 44, y + 60)], fill=c)
        tp.poly([(x - 50, 345), (x - 28, y + 38), (x + 28, y + 38), (x + 50, 345)], fill=c, outline=TINTA, w=4)
        tp.circle(x, y, 32, fill=(232, 184, 144), outline=TINTA, w=4)
        if x < 240:
            tp.poly([(x - 34, y - 2), (x - 26, y - 30), (x, y - 40), (x + 26, y - 30), (x + 34, y - 2), (x, y - 22)], fill=c)
        else:
            tp.poly([(x - 31, y - 10), (x, y - 38), (x + 31, y - 10)], fill=pelo)
            tp.poly([(x - 24, y + 14), (x, y + 44), (x + 24, y + 14)], fill=pelo)
        for s in (-1, 1):
            tp.circle(x + s * 11, y - 3, 4, fill=(30, 20, 20))
        tp.ellipse(x - 8, y + 9, x + 8, y + 13 + 1.2 * b, fill=(120, 30, 40))
    P.notas(tp, t, 60, 430, 300, 90, 5, (225, 60, 60), 0.8)
""",size=58,tit="Ganaron la batalla y lo primero fue cantar ⚔️🎶",alts=("La canción de Débora","Una canción de más de 2.500 años"),
 desc="Jueces 5 guarda completa la canción que Débora y Barac cantaron después de la victoria. Muchos estudiosos la consideran uno de los textos más antiguos de la Biblia.",q="¿Qué cantás cuando ganás?",tags="#biblia #debora #historiasbiblicas #musicacristiana #mujeresdelabiblia")

v(193,"La iglesia que apagó la banda","cian","lofi",
 "Una iglesia sacó la banda y el sonido… ¡y quedaron solo las voces! Pasó en Inglaterra, en los años noventa. Sentían que la música tapaba lo importante. En ese silencio, Matt Redman escribió The Heart of Worship. Los instrumentos volvieron, pero ya no era igual. ¿Vos cantarías sin banda?",
 ["UNA IGLESIA","APAGÓ LA BANDA","Y PASÓ ESTO"],"Inglaterra","voces","¡SOLO VOCES!",
 [(None,81),("Inglaterra",101),("Redman",107)],[(None,"señala"),("voces","susto"),("Inglaterra","explica"),("silencio","explica"),("Heart","festeja"),("cantarias","señala")],
 [("Inglaterra","silencio","LA MÚSICA TAPABA","LO IMPORTANTE"),("silencio","volvieron","NACIÓ THE HEART","OF WORSHIP"),("volvieron","cantarias","LA BANDA VOLVIÓ,","PERO DISTINTO")],
 ("cantarias","¿Cantarías","sin banda?"),"der","fundido","luces","""
    u = t % 4
    off = u > 1.4
    P.tit(tp, w, "SOLO LAS VOCES" if off else "CON TODO", AC)
    g = (52, 56, 72)
    guitar(tp, 90, 197, 0.2, 0, "acustica")
    tp.circle(240, 168, 46, fill=g if off else (225, 60, 70), outline=(120, 126, 146), w=5)
    tp.circle(240, 168, 32, fill=(70, 74, 92) if off else (246, 246, 250))
    tp.rect(355, 105, 430, 225, fill=g if off else (90, 70, 60), outline=(120, 126, 146), w=5, r=6)
    for y in (140, 192):
        tp.circle(392, y, 21, fill=(34, 36, 48), outline=(120, 126, 146), w=4)
    if off:
        for x in (90, 240, 392):
            tp.line([(x - 40, 116), (x + 40, 214)], 9, (255, 80, 90))
            tp.line([(x - 40, 214), (x + 40, 116)], 9, (255, 80, 90))
    for i in range(6):
        x = 65 + i * 70
        b = 4 * abs(math.sin(t * 4 + i))
        tp.circle(x, 300 - b, 24, fill=(236, 188, 150), outline=(20, 22, 32), w=4)
        for s in (-1, 1):
            tp.circle(x + s * 8, 295 - b, 3, fill=(20, 22, 32))
        tp.ellipse(x - 7, 306 - b, x + 7, 310 + (8 if off else 1) * abs(math.sin(t * 6 + i)) - b + 2, fill=(140, 40, 50))
        tp.poly([(x - 30, 356), (x - 22, 326 - b), (x + 22, 326 - b), (x + 30, 356)], fill=((70, 150, 220), (90, 180, 110), (225, 150, 60))[i % 3])
""",size=56,tit="Apagaron la banda… y nació esta canción 🤫🙏",alts=("La historia de The Heart of Worship","Una iglesia sin instrumentos"),
 desc="A fines de los 90, la iglesia de Matt Redman, en Watford, Inglaterra, dejó por un tiempo la banda y el equipo de sonido para volver a lo esencial. De esa etapa salió The Heart of Worship.",q="¿Cantarías sin banda?",tags="#heartofworship #mattredman #musicacristiana #adoracion #historiasdecanciones")

v(194,"Corazones al mismo tiempo","rojo","lofi",
 "Cuando cantás con otros… ¡los corazones se sincronizan! Lo midieron en Suecia, con los chicos de un coro. Como todos respiran en los mismos lugares de la canción, el pulso sube y baja a la vez. Por eso cantar juntos se siente tan distinto. ¿Vos cantás en grupo o solo?",
 ["AL CANTAR JUNTOS","LOS CORAZONES SE","SINCRONIZAN"],"Suecia","corazones","¡A LA VEZ!",
 [(None,108),("Suecia",101),("juntos",93)],[(None,"señala"),("corazones","festeja"),("Suecia","explica"),("respiran","explica"),("juntos","festeja"),("grupo","señala")],
 [("Suecia","respiran","LO MIDIERON","EN UN CORO"),("respiran","juntos","RESPIRAN EN EL","MISMO LUGAR"),("juntos","grupo","EL PULSO SUBE Y","BAJA A LA VEZ")],
 ("grupo","¿Cantás en grupo","o solo?"),"izq","circulo","luces","""
    P.tit(tp, w, "UN SOLO PULSO", AC)
    u = (t * 1.25) % 1
    b = math.exp(-u * 6) + 0.6 * math.exp(-((u - 0.22) % 1) * 9)
    for i in range(3):
        y = 130 + i * 84
        c = ((225, 60, 70), (235, 130, 50), (70, 140, 210))[i]
        P.corazon(tp, 72, y, 27 + 7 * b, c)
        pts = []
        for x in range(125, 451, 3):
            q = ((x - 125) / 163 - t * 1.25) % 1
            h = 0
            if 0.40 < q < 0.46:
                h = -10
            elif 0.46 < q < 0.50:
                h = 34
            elif 0.50 < q < 0.54:
                h = -18
            pts.append((x, y - h))
        tp.line(pts, 5, c)
""",size=58,tit="Al cantar juntos, los corazones se sincronizan ❤️🎶",alts=("Lo que le pasa a tu corazón en un coro","La ciencia de cantar con otros"),
 desc="En 2013, la Universidad de Gotemburgo midió el pulso de un coro: como todos respiran en las mismas frases, el ritmo del corazón sube y baja a la vez. Fue un estudio chico, con 15 chicos de 18 años.",q="¿Cantás en grupo o solo?",tags="#coro #cantar #musica #ciencia #curiosidadesmusicales")

v(195,"La grabó manejando","verde","pop",
 "Empezó a escribir esta canción… ¡manejando! Jenn Johnson iba por una ruta de campo, en pleno proceso de adopción de su hijo. Se puso a cantar lo que sentía, y lo guardó en el celular, como nota de voz. Así nació La Bondad de Dios. ¿Cuántas ideas tenés en tu celular?",
 ["EMPEZÓ ESTA","CANCIÓN","MANEJANDO"],"Jenn","manejando","¡EN LA RUTA!",
 [(None,106),("Jenn",85),("Bondad",81)],[(None,"señala"),("manejando","susto"),("Jenn","explica"),("guardo","festeja"),("Bondad","festeja"),("Cuantas","señala")],
 [("Jenn","cantar","EN PLENA ADOPCIÓN","DE SU HIJO"),("guardo","Bondad","LA GUARDÓ COMO","NOTA DE VOZ"),("Bondad","Cuantas","NACIÓ LA BONDAD","DE DIOS, 2019")],
 ("Cuantas","¿Cuántas ideas","tenés guardadas?"),"der","barrido","hojas","""
    P.tit(tp, w, "NOTA DE VOZ", AC)
    tp.rect(150, 80, 330, 352, fill=(30, 34, 46), outline=TINTA, w=6, r=24)
    tp.rect(163, 98, 317, 334, fill=(245, 250, 244), r=12)
    m = 0.5 + 0.5 * math.sin(t * 6)
    tp.circle(240, 285, 25 + 4 * m, fill=(255, 190, 190))
    tp.circle(240, 285, 19, fill=(225, 45, 55))
    s = int(t * 4) % 60
    tp.text(240, 130, "0:%02d" % s, "arialblack", 36, (20, 40, 30))
    for i in range(15):
        h = 6 + 30 * abs(math.sin(i * 1.3 + t * 5)) * abs(math.sin(i * 0.5 + t))
        tp.line([(174 + i * 9.5, 200 - h), (174 + i * 9.5, 200 + h)], 5, AC)
    P.notas(tp, t, 370, 440, 330, 100, 3, ROJO, 0.95)
    P.notas(tp, t + 0.9, 35, 105, 330, 100, 3, AC, 0.95)
""",size=58,tit="Empezó esta canción manejando 🚗🙏",alts=("La historia de Goodness of God","Una nota de voz que dio la vuelta al mundo"),
 desc="Jenn Johnson contó que empezó Goodness of God (La Bondad de Dios) cantando mientras manejaba por una ruta de campo, en pleno proceso de adopción de su hijo, y la guardó como nota de voz. Salió en 2019.",q="¿Cuántas ideas tenés guardadas?",tags="#goodnessofgod #labondaddedios #musicacristiana #adoracion #historiasdecanciones")

v(196,"Cómo suena así de pesado","rojo","rock",
 "¿Cómo hacen para que suene así de pesado? ¡Apoyando la mano! Se llama palm mute. Apoyá el costado de la palma bien pegado al puente, y tocá las cuerdas graves. Si no suena la nota, estás muy adelante. Si suena abierta, muy atrás. ¿Te sale parejo?",
 ["¿CÓMO SUENA","ASÍ DE","PESADO?"],"llama","mano","¡LA MANO!",
 [(None,96),("llama",158),("abierta",86)],[(None,"señala"),("mano","festeja"),("llama","explica"),("puente","explica"),("adelante","susto"),("parejo","señala")],
 [("llama","graves","APOYÁ LA PALMA","PEGADA AL PUENTE"),("graves","abierta","¿NO SUENA LA NOTA?","MUY ADELANTE"),("abierta","parejo","¿SUENA ABIERTA?","MUY ATRÁS")],
 ("parejo","¿Te sale","parejo?"),"izq","persiana","luces","""
    P.tit(tp, w, "PALM MUTE", AC)
    u = (t * 3.2) % 1
    g = math.exp(-u * 8)
    tp.rect(30, 85, 450, 330, fill=(214, 70, 60), r=12)
    tp.rect(380, 110, 420, 305, fill=(210, 212, 222), outline=TINTA, w=4, r=6)
    for i in range(6):
        y = 124 + i * 34
        P.vibra(tp, 30, 380, y, 6 * g if i > 2 else 0, t, 2 + i * 0.9, (250, 246, 235))
    d = 5 * g
    pal = (236, 188, 150)
    P.pua(tp, 212, 272 + 2 * d, 0.8, (255, 205, 60), TINTA, 20)
    dedos = [([(318, 262 + d), (292, 306 + d)], 24), ([(342, 270 + d), (324, 312 + d)], 24), ([(366, 270 + d), (356, 308 + d)], 22),
             ([(330, 178 + d), (264, 206 + d), (230, 252 + d)], 27), ([(330, 238 + d), (276, 256 + d), (236, 262 + d)], 25)]
    for g_, c_ in ((9, TINTA), (0, pal)):
        tp.poly([(470, 70 - g_ / 2), (470, 158 + g_ / 2), (414, 226 + d + g_ / 2), (346 - g_ / 2, 172 + d - g_ / 2)], fill=c_)
        for pts, q in dedos:
            tp.line(pts, q + g_, c_)
        tp.ellipse(296 - g_ / 2, 160 + d - g_ / 2, 412 + g_ / 2, 286 + d + g_ / 2, fill=c_)
    tp.line([(318, 196 + d), (268, 212 + d), (238, 246 + d)], 3, (196, 140, 106))
    tp.text(240, 354, "TUCU TUCU TUCU", "arialblack", 26, TINTA)
""",size=60,sfx="boom",tit="El truco para que suene PESADO 🤘🎸",alts=("Palm mute en 15 segundos","Apoyá la mano acá"),
 desc="Palm mute: apoyá el costado de la palma pegado al puente y tocá las graves. Si la nota se apaga del todo, llevá la mano hacia atrás; si suena abierta, un poquito adelante.",q="¿Te sale parejo?",tags="#guitarra #palmmute #metal #guitarraelectrica #aprenderguitarra")

v(197,"Acordes de rock con un dedo","cian","rock",
 "Aflojá una sola cuerda… ¡y hacés acordes con un dedo! Bajá la sexta de Mi a Re: se llama Drop D. Ahora acostá un dedo sobre las tres cuerdas graves, en cualquier traste. ¡Ahí tenés un acorde de rock! Movelo, y ya es un riff. ¿Lo probaste?",
 ["AFLOJÁ UNA","CUERDA Y HACÉ","ESTO"],"Baja","dedo","¡UN DEDO!",
 [(None,99),("Baja",88),("riff",130)],[(None,"señala"),("dedo","festeja"),("Baja","explica"),("acosta","explica"),("riff","festeja"),("probaste","señala")],
 [("Baja","acosta","LA 6ª BAJA","DE MI A RE"),("acosta","Movelo","UN DEDO SOBRE","LAS TRES GRAVES"),("Movelo","probaste","MOVELO","Y ES UN RIFF")],
 ("probaste","¿Lo","probaste?"),"der","barrido","luces","""
    P.tit(tp, w, "DROP D", AC)
    P.mastil(tp, w, [], TINTA, primero=1, trastes=5)
    sec = (1, 1, 3, 4, 3, 1)
    u = t * 2.2
    f0, f1 = sec[int(u) % 6], sec[(int(u) + 1) % 6]
    f = lerp(f0, f1, smooth(ramp(u % 1, 0.7, 0.3)))
    dx = (w - 70) / 5
    x = 45 + (f - 0.5) * dx
    y0, y1 = 105 + 3 * 36, 105 + 5 * 36
    g = math.exp(-(u % 1) * 3)
    for s in (3, 4, 5):
        P.vibra(tp, x, w - 25, 105 + s * 36, 7 * g, t, 5, COLOR)
    tp.rect(x - 19, y0 - 19, x + 19, y1 + 19, fill=ROJO, outline=WHITE, w=4, r=19)
    tp.text(x, (y0 + y1) / 2, "1", "arialblack", 26, WHITE)
""",size=60,sfx="boom",tit="Acordes de rock con UN solo dedo 🤘🎸",alts=("Drop D: aflojá una cuerda y listo","El truco del rock pesado"),
 desc="Bajá la 6ª cuerda de Mi a Re (un tono): eso es Drop D. Con un dedo acostado sobre la 6ª, 5ª y 4ª en el mismo traste ya tenés un power chord. Movelo por el mástil.",q="¿Lo probaste?",tags="#guitarra #dropd #rock #riffs #aprenderguitarra")

v(198,"De alegre a triste con un dedo","violeta","blues",
 "Una sola nota cambia todo: ¡de alegre a triste! Tocá La mayor. Ahora bajá un traste el dedo de la segunda cuerda. ¡Ya es La menor! Esa nota se llama tercera, y decide el ánimo del acorde. Con Mi pasa lo mismo: levantá el índice. ¿Team mayor o team menor?",
 ["DE ALEGRE","A TRISTE CON","UN DEDO"],"Toca","triste","¡UNA NOTA!",
 [(None,85),("Toca",90),("tercera",126)],[(None,"señala"),("triste","susto"),("Toca","explica"),("menor","festeja"),("tercera","explica"),("Team","señala")],
 [("Toca","tercera","LA MAYOR: BAJÁ","EL DE LA 2ª CUERDA"),("tercera","pasa","SE LLAMA TERCERA:","DECIDE EL ÁNIMO"),("pasa","Team","MI MAYOR: LEVANTÁ","EL ÍNDICE")],
 ("Team","¿Team mayor","o menor?"),"izq","circulo","luces","""
    k = P.ida_vuelta(t, 1.0, 0.35)
    P.tit(tp, w, "LA MAYOR" if k < 0.5 else "LA MENOR", AC)
    P.diagrama(tp, [(4, 2, "", (120, 110, 160)), (3, 2, "", (120, 110, 160))], TINTA, x0=48, dx=38, dy=60, trastes=4, arriba=[(6, "X", (255, 90, 100)), (5, "O", (120, 220, 140)), (1, "O", (120, 220, 140))])
    x, y = 48 + 4 * 38, 115 + (1.5 - k) * 60
    tp.circle(x, y, 24, fill=(255, 60, 90), outline=WHITE, w=4)
    P.carita(tp, 372, 205, 74, P.lerp3((255, 210, 70), (110, 150, 230), k), 1 - 2 * k)
    tp.text(372, 316, "ALEGRE" if k < 0.5 else "TRISTE", "arialblack", 32, COLOR)
""",size=60,tit="De alegre a triste con UN dedo 🙂➡️😢🎸",alts=("La nota que decide el ánimo","Mayor o menor: cambia una sola nota"),
 desc="Entre La mayor y La menor cambia una sola nota: la de la 2ª cuerda baja del traste 2 al 1. Esa nota es la tercera. En Mi mayor, si levantás el índice de la 3ª cuerda, queda Mi menor.",q="¿Team mayor o team menor?",tags="#guitarra #acordes #mayorymenor #teoriamusical #aprenderguitarra")

v(199,"El dedo que hace bailar al Re","azul","pop",
 "Este truco está en miles de canciones: ¡un dedo que entra y sale! Hacé un Re mayor, y apoyá el meñique en la primera cuerda, traste tres. Sacalo. Ahora levantá el dedo del traste dos. ¡El acorde baila! Se llama Re suspendido. ¿Te suena a algún tema?",
 ["EL TRUCO QUE","ESTÁ EN MILES","DE CANCIONES"],"Hace","dedo","¡ENTRA Y SALE!",
 [(None,92),("Hace",93),("suspendido",127)],[(None,"señala"),("dedo","festeja"),("Hace","explica"),("levanta","explica"),("baila","festeja"),("suena","señala")],
 [("Hace","Sacalo","RE MAYOR Y EL","MEÑIQUE AL 3"),("Sacalo","baila","LEVANTÁ EL DEDO","DEL TRASTE 2"),("baila","suena","RE SUSPENDIDO:","RESUS4 Y RESUS2")],
 ("suena","¿Te suena","a algún tema?"),"der","barrido","notas","""
    q = int(t * 1.5) % 4
    P.tit(tp, w, ("RE", "RE SUS4", "RE", "RE SUS2")[q], AC)
    arr = [(6, "X", ROJO), (5, "X", ROJO), (4, "O", VERDE)]
    pts = [(3, 2, "1", AC), (2, 3, "3", AC)]
    if q == 3:
        arr.append((1, "O", VERDE))
    P.diagrama(tp, pts, TINTA, arriba=arr)
    x = 130 + 5 * 44
    if q in (0, 2):
        tp.circle(x, 115 + 1.5 * 58, 23, fill=ROJO)
        tp.text(x, 115 + 1.5 * 58, "2", "arialblack", 26, WHITE)
    if q == 1:
        tp.circle(x, 115 + 1.5 * 58, 21, fill=(170, 176, 190))
        tp.text(x, 115 + 1.5 * 58, "2", "arialblack", 24, WHITE)
        tp.circle(x, 115 + 2.5 * 58, 25, fill=ROJO)
        tp.text(x, 115 + 2.5 * 58, "4", "arialblack", 26, WHITE)
    P.notas(tp, t, 395, 450, 330, 110, 3, COLOR, 0.8)
    P.notas(tp, t + 1, 30, 85, 330, 110, 3, COLOR, 0.8)
""",size=58,tit="Un dedo que entra y sale: el truco del Re 💃🎸",alts=("Hacé bailar tu Re mayor","Re suspendido en 15 segundos"),
 desc="Con Re mayor puesto, apoyá el meñique en la 1ª cuerda, traste 3 (Resus4), sacalo, y después levantá el dedo de la 1ª cuerda (Resus2). Ir y volver le da movimiento al acorde.",q="¿Te suena a algún tema?",tags="#guitarra #acordes #resus4 #trucosdeguitarra #aprenderguitarra")

v(200,"Sacá un dedo y suena más lindo","verde","lofi",
 "Sacá un dedo… ¡y el acorde suena más lindo! Hacé La menor, y levantá el anular de la tercera cuerda. Ahora es La menor siete: más abierto, más de canción lenta. Con Do pasa algo parecido: sacá el índice, y es Do mayor siete. ¿Cuál te gusta más?",
 ["SACÁ UN DEDO","Y SUENA","MÁS LINDO"],"Hace","lindo","¡UN DEDO MENOS!",
 [(None,101),("Hace",126),("parecido",89)],[(None,"señala"),("lindo","festeja"),("Hace","explica"),("abierto","festeja"),("parecido","explica"),("Cual","señala")],
 [("Hace","abierto","LA MENOR SIN","EL ANULAR"),("abierto","parecido","ES LA MENOR 7:","MÁS ABIERTO"),("parecido","Cual","DO SIN EL ÍNDICE:","DO MAYOR 7")],
 ("Cual","¿Cuál te gusta","más?"),"izq","fundido","hojas","""
    k = P.ida_vuelta(t, 1.0, 0.35)
    P.tit(tp, w, "LA MENOR" if k < 0.5 else "LA MENOR 7", AC)
    arr = [(6, "X", ROJO), (5, "O", VERDE), (1, "O", VERDE)]
    if k > 0.6:
        arr.append((3, "O", VERDE))
    P.diagrama(tp, [(2, 1, "1", AC), (4, 2, "2", AC)], TINTA, arriba=arr)
    x, y = 130 + 3 * 44 + 118 * k, 115 + 1.5 * 58 - 24 * math.sin(math.pi * k) + 46 * k
    tp.circle(x, y, 22, fill=ROJO)
    tp.text(x, y, "3", "arialblack", 26, WHITE)
    if k > 0.9:
        P.rayos(tp, 262, 90, 18, 28, 8, (255, 190, 60), t, 4)
        tp.text(414, 306, "¡CHAU!", "arialblack", 24, ROJO)
""",size=60,tit="Sacá un dedo y el acorde suena más lindo ✨🎸",alts=("De La menor a La menor 7","Menos dedos, mejor sonido"),
 desc="La menor sin el anular (3ª cuerda al aire) es La menor 7. Do sin el índice (2ª cuerda al aire) es Do mayor 7. Menos dedos y un sonido más abierto.",q="¿Cuál te gusta más?",tags="#guitarra #acordes #lam7 #principiantes #aprenderguitarra")

v(201,"Grabate treinta segundos","rojo","pop",
 "¿Querés mejorar más rápido? ¡Grabate treinta segundos! Con el celular, hoy. Cuando tocás, tu cabeza está ocupada y no escucha los errores. Cuando mirás el video, los ves todos. Guardalo, y grabá lo mismo dentro de un mes. ¡No lo vas a poder creer! ¿Te animás a escucharte?",
 ["MEJORÁ RÁPIDO","CON ESTOS","30 SEGUNDOS"],"celular","Grabate","¡GRABATE!",
 [(None,99),("celular",87),("mes",131)],[(None,"señala"),("Grabate","festeja"),("celular","explica"),("errores","susto"),("creer","festeja"),("animas","señala")],
 [("celular","miras","TOCANDO NO OÍS","TUS ERRORES"),("miras","Guardalo","EN EL VIDEO","LOS VES TODOS"),("Guardalo","animas","REPETILO EN","UN MES")],
 ("animas","¿Te animás a","escucharte?"),"der","persiana","luces","""
    P.tit(tp, w, "HOY Y EN UN MES", AC)
    k = P.ida_vuelta(t, 1.1, 0.4)
    for i, (x, s) in enumerate(((135, "HOY"), (345, "1 MES"))):
        on = (k > 0.5) == (i == 1)
        tp.rect(x - 78, 84, x + 78, 312, fill=(40, 30, 40), outline=(210, 45, 45) if on else (150, 120, 120), w=7, r=18)
        tp.rect(x - 64, 102, x + 64, 294, fill=(250, 222, 200) if i == 0 else (206, 236, 214), r=8)
        guitar(tp, x - 24, 222, 0.2, 60 + (9 * math.sin(t * 7) if on else 0), "acustica")
        if on and t % 0.8 < 0.5:
            tp.circle(x - 46, 120, 8, fill=(225, 40, 50))
        for j in range(5):
            tp.circle(x - 40 + j * 20, 278, 7, fill=(235, 160, 40) if j < (2 if i == 0 else 5) else (190, 180, 170))
        tp.text(x, 338, s, "arialblack", 28, TINTA)
""",size=58,tit="Grabate 30 segundos y mejorá más rápido 📱🎸",alts=("El truco que casi nadie hace","Tu yo de hoy contra el de dentro de un mes"),
 desc="Mientras tocás no escuchás todos tus errores. Grabate 30 segundos con el celular, miralo, guardalo y repetí lo mismo dentro de un mes: ahí se nota el progreso.",q="¿Te animás a escucharte?",tags="#guitarra #practicarguitarra #consejos #principiantes #aprenderguitarra")

v(202,"El doble de trabajo con la púa","cian","rock",
 "¿Tocás siempre con la púa para abajo? ¡Estás haciendo el doble de trabajo! Probá abajo, arriba, abajo, arriba, sin cortar nunca. Se llama púa alternada. Movimientos chiquitos, desde la muñeca. Empezá en una sola cuerda, con cuatro golpes por nota. ¿A qué velocidad llegás?",
 ["¿SIEMPRE PARA","ABAJO? HACÉS EL","DOBLE DE TRABAJO"],"Proba","doble","¡EL DOBLE!",
 [(None,96),("Proba",128),("Empeza",82)],[(None,"señala"),("doble","susto"),("Proba","explica"),("chiquitos","explica"),("Empeza","festeja"),("velocidad","señala")],
 [("Proba","chiquitos","ABAJO, ARRIBA,","ABAJO, ARRIBA"),("chiquitos","Empeza","MOVIMIENTO CHICO","DESDE LA MUÑECA"),("Empeza","velocidad","UNA CUERDA, CUATRO","GOLPES POR NOTA")],
 ("velocidad","¿A qué velocidad","llegás?"),"izq","barrido","luces","""
    P.tit(tp, w, "PÚA ALTERNADA", AC)
    v = 1.6 + 1.4 * (0.5 + 0.5 * math.sin(t * 0.7))
    u = t * v
    y = 185
    P.vibra(tp, 40, 440, y, 6, t, 6, COLOR)
    d = math.sin(u * math.pi * 2)
    P.pua(tp, 240, y - 22 + 34 * d, 1.5, (255, 90, 90), WHITE)
    for i in range(4):
        x = 90 + i * 100
        on = int(u * 2) % 4 == i
        ab = i % 2 == 0
        c = COLOR if on else (90, 96, 118)
        s = 1 if ab else -1
        tp.line([(x, 300 - 26 * s), (x, 300 + 18 * s)], 12, c)
        tp.poly([(x - 22, 300 + 8 * s), (x + 22, 300 + 8 * s), (x, 300 + 38 * s)], fill=c)
""",size=58,tit="¿Siempre para abajo? Hacés el doble de trabajo 😅🎸",alts=("Púa alternada en 15 segundos","Tocá más rápido con menos esfuerzo"),
 desc="Púa alternada: abajo, arriba, abajo, arriba, sin cortar. Movimientos chicos desde la muñeca. Empezá en una sola cuerda, cuatro golpes por nota, y subí la velocidad de a poco.",q="¿A qué velocidad llegás?",tags="#guitarra #puaalternada #tecnicadeguitarra #guitarraelectrica #aprenderguitarra")

v(203,"Si te cansás es por el brazo","verde","folk",
 "Si te cansás al rasguear… ¡estás usando el brazo! El movimiento sale de la muñeca, como cuando te sacudís agua de la mano. Y que nunca se frene: baja y sube siempre, aunque a veces no toques las cuerdas. Ese vaivén es tu reloj. ¿Se te cansa a vos también?",
 ["¿TE CANSÁS","AL RASGUEAR?","ES POR ESTO"],"movimiento","brazo","¡EL BRAZO!",
 [(None,93),("movimiento",133),("reloj",97)],[(None,"señala"),("brazo","susto"),("movimiento","explica"),("frene","explica"),("reloj","festeja"),("vos","señala")],
 [("movimiento","frene","SALE DE LA MUÑECA,","NO DEL BRAZO"),("frene","reloj","NO LA FRENES","NUNCA"),("reloj","vos","EL VAIVÉN ES","TU RELOJ")],
 ("vos","¿Se te cansa","a vos también?"),"der","circulo","hojas","""
    P.tit(tp, w, "LA MUÑECA", AC)
    a = 0.75 * math.sin(t * 7)
    pal = (236, 188, 150)
    tp.line([(44, 156), (190, 190)], 54, (60, 120, 190))
    tp.line([(180, 188), (232, 200)], 36, pal)
    cx, cy = 236, 201

    def R(px, py):
        q = a + 0.5
        return (cx + px * math.cos(q) - py * math.sin(q), cy + px * math.sin(q) + py * math.cos(q))
    tp.poly([R(-8, -22), R(50, -30), R(78, -18), R(80, 18), R(48, 28), R(-8, 20)], fill=pal, outline=TINTA, w=4)
    for i in range(4):
        tp.line([R(72, -14 + i * 10), R(104 - i * 5, -10 + i * 10)], 11, pal)
    P.pua(tp, *R(112, 8), 0.75, ROJO, WHITE, math.degrees(a) - 60)
    for i in range(6):
        P.vibra(tp, 330, 460, 120 + i * 38, 5 if abs(a) < 0.5 else 1, t, 3 + i * 0.6, (150, 120, 80))
    tp.arc(cx, cy, 142, -26, 78, 5, AC)
    if int(t * 7 / math.pi) % 2:
        tp.text(110, 300, "SUBE", "arialblack", 40, AC)
    else:
        tp.text(110, 300, "BAJA", "arialblack", 40, ROJO)
""",size=60,tit="¿Te cansás al rasguear? Es por el brazo 💪🎸",alts=("El secreto está en la muñeca","Rasgueá sin cansarte"),
 desc="El rasgueo sale de la muñeca, como cuando te sacudís agua de la mano. No la frenes nunca: que baje y suba siempre, aunque a veces no toque las cuerdas. Ese vaivén te marca el tiempo.",q="¿Se te cansa a vos también?",tags="#guitarra #rasgueo #ritmo #principiantes #aprenderguitarra")

v(204,"Convertí tu guitarra en batería","azul","pop",
 "Convertí tu guitarra… ¡en una batería! Al rasguear para abajo, dejá caer la palma sobre las cuerdas. Suena un golpe seco, como un redoblante. Ponelo en el dos y en el cuatro, y ya tenés ritmo y percusión, todo junto. ¿Te sale seco, o se te escapa la nota?",
 ["CONVERTÍ TU","GUITARRA EN","UNA BATERÍA"],"rasguear","bateria","¡PUM - CHAC!",
 [(None,102),("rasguear",128),("percusion",122)],[(None,"señala"),("bateria","festeja"),("rasguear","explica"),("redoblante","festeja"),("Ponelo","explica"),("escapa","señala")],
 [("rasguear","golpe","DEJÁ CAER","LA PALMA"),("golpe","Ponelo","SUENA SECO, COMO","UN REDOBLANTE"),("Ponelo","escapa","EN EL 2","Y EN EL 4")],
 ("escapa","¿Te sale seco o","se escapa la nota?"),"izq","persiana","notas","""
    u = t * 1.9
    k, f = int(u) % 4, u % 1
    g = math.exp(-f * 5)
    chac = k in (1, 3)
    P.tit(tp, w, "¡CHAC!" if chac else "PUM", ROJO if chac else AC, m=46 + 8 * g)
    c = (232, 170, 92)
    tp.circle(240, 205, 112, fill=c, outline=TINTA, w=6)
    tp.circle(240, 205, 42, fill=(60, 34, 20))
    for i in range(6):
        P.vibra(tp, 100, 380, 170 + i * 14, 0 if chac else 5 * g, t, 2 + i * 0.5, (250, 246, 230))
    y = 212 if chac else 168
    y = lerp(y - 26, y, g)
    if chac:
        P.rayos(tp, 290, y, 62, 92, 10, (255, 190, 60), t, 7)
    tp.circle(290, y, 34, fill=(236, 188, 150), outline=TINTA, w=4)
    for j in range(4):
        tp.line([(268 + j * 14, y - 22), (258 + j * 18, y - 62)], 13, (236, 188, 150))
    for i in range(4):
        on = i == k
        x = 105 + i * 90
        tp.circle(x, 342, 21, fill=(ROJO if i in (1, 3) else AC) if on else (214, 220, 232))
        tp.text(x, 342, str(i + 1), "arialblack", 26, WHITE if on else TINTA)
""",size=58,sfx="boom",tit="Convertí tu guitarra en una batería 🥁🎸",alts=("El golpe que suma percusión","Ritmo y batería a la vez"),
 desc="Al rasguear para abajo, dejá caer la palma sobre las cuerdas: suena un golpe seco. Ponelo en el 2 y en el 4 y tenés ritmo y percusión con una sola guitarra.",q="¿Te sale seco o se te escapa la nota?",tags="#guitarra #ritmo #percusion #rasgueo #aprenderguitarra")

v(205,"Do Re Mi en una sola cuerda","violeta","pop",
 "Tocá Do Re Mi… ¡con una sola cuerda! Arrancá en la segunda, traste uno: ese es Do. Después: tres, cinco, seis, ocho, diez, doce y trece. ¡Ahí está la escala completa! Casi siempre saltás dos trastes, y solo dos veces, uno. ¿Qué melodía te sale?",
 ["DO RE MI CON","UNA SOLA","CUERDA"],"Arranca","sola","¡UNA SOLA!",
 [(None,126),("Arranca",132),("escala",84)],[(None,"señala"),("sola","festeja"),("Arranca","explica"),("trece","festeja"),("Casi","explica"),("melodia","señala")],
 [("Arranca","escala","SEGUNDA CUERDA:","1-3-5-6-8-10-12-13"),("escala","solo","LA ESCALA","COMPLETA"),(("solo",0,"exact"),"melodia","SALTÁS DOS, Y DOS","VECES SOLO UNO")],
 ("melodia","¿Qué melodía","te sale?"),"der","barrido","notas","""
    fr = (1, 3, 5, 6, 8, 10, 12, 13)
    nm = ("DO", "RE", "MI", "FA", "SOL", "LA", "SI", "DO")
    k = int(t * 1.7) % 8
    P.tit(tp, w, nm[k], COLOR)
    x0, x1 = 28, 452

    def X(f):
        return x0 + (x1 - x0) * (f / 13.0)
    tp.rect(x0, 175, x1, 265, fill=(105, 65, 40), r=6)
    for f in range(14):
        tp.line([(X(f), 175), (X(f), 265)], 7 if f == 0 else 3, (215, 215, 225))
    for f in (3, 5, 7, 9):
        tp.circle(X(f - 0.5), 250, 5, fill=(240, 235, 220))
    P.vibra(tp, X(fr[k] - 0.5), x1, 215, 9 * math.exp(-((t * 1.7) % 1) * 3), t, 5, COLOR)
    tp.line([(x0, 215), (X(fr[k] - 0.5), 215)], 5, (235, 215, 170))
    for i, f in enumerate(fr):
        on = i == k
        x = X(f - 0.5)
        tp.circle(x, 215, 17 if on else 12, fill=(255, 60, 90) if on else (120, 100, 170), outline=WHITE, w=3)
        tp.text(x, 292, str(f), "arialblack", 19, COLOR if on else TINTA)
    P.nota(tp, X(fr[k] - 0.5) - 5, 140 - 8 * abs(math.sin(t * 5)), 0.9, COLOR)
    P.tit(tp, w, "2ª CUERDA", TINTA, y=342, m=28)
""",size=56,tit="Do Re Mi con UNA sola cuerda 🎶🎸",alts=("La escala más fácil de aprender","Tu primera escala, sin cambiar de cuerda"),
 desc="En la 2ª cuerda: traste 1 (Do), 3 (Re), 5 (Mi), 6 (Fa), 8 (Sol), 10 (La), 12 (Si) y 13 (Do). Entre Mi y Fa, y entre Si y Do, hay un solo traste.",q="¿Qué melodía te sale?",tags="#guitarra #escala #doremi #principiantes #aprenderguitarra")

v(206,"La cuerda que siempre se corta","azul","blues",
 "¿Se te corta siempre la misma cuerda? ¡No es mala suerte! Mirá en qué parte se cortó. Si fue en el puente, hay un filo: suavizalo con lija bien finita. Si fue arriba, en la clavija, quedó mal enrollada: dos o tres vueltas prolijas. ¿A vos cuál se te corta?",
 ["¿SE CORTA SIEMPRE","LA MISMA","CUERDA?"],"Mira","suerte","¡HAY UN MOTIVO!",
 [(None,80),("Mira",96),("clavija",88)],[(None,"señala"),("suerte","susto"),("Mira","explica"),("filo","explica"),("vueltas","festeja"),("cual","señala")],
 [("Mira","filo","MIRÁ DÓNDE","SE CORTÓ"),("filo","arriba","EN EL PUENTE:","HAY UN FILO"),("arriba","cual","EN LA CLAVIJA:","2 O 3 VUELTAS")],
 ("cual","¿Cuál se te","corta a vos?"),"izq","barrido","luces","""
    u = t % 3
    P.tit(tp, w, "¡CLAC!" if 1.2 < u < 1.8 else "¿DÓNDE SE CORTÓ?", ROJO if 1.2 < u < 1.8 else AC)
    met = (196, 202, 214)
    tp.rect(30, 268, 200, 345, fill=(214, 150, 80), outline=TINTA, w=5, r=8)
    tp.rect(90, 225, 140, 270, fill=met, outline=TINTA, w=5, r=4)
    tp.rect(290, 268, 450, 345, fill=(110, 66, 38), outline=TINTA, w=5, r=8)
    tp.rect(352, 170, 388, 270, fill=met, outline=TINTA, w=5, r=6)
    for i in range(3):
        tp.line([(350, 238 - i * 13), (390, 232 - i * 13)], 6, (170, 120, 40))
    if u < 1.2:
        P.vibra(tp, 115, 352, 222, 3 + 6 * u, t, 5, (170, 120, 40))
    else:
        q = min(1, (u - 1.2) * 3)
        tp.line([(115, 222), (150 + 10 * q, 200 - 60 * q), (128 + 60 * q, 150 - 40 * q), (170 + 20 * q, 120)], 5, (170, 120, 40))
        tp.line([(352, 222), (310 - 10 * q, 190 - 40 * q), (322 - 50 * q, 160 - 30 * q)], 5, (170, 120, 40))
        P.rayos(tp, 115, 222, 20, 38, 9, (255, 80, 60), t, 5)
    tp.text(115, 308, "PUENTE", "arialblack", 26, TINTA)
    tp.text(370, 308, "CLAVIJA", "arialblack", 26, WHITE)
""",size=56,sfx="boom",tit="¿Se te corta siempre la misma cuerda? 😤🎸",alts=("No es mala suerte: mirá dónde se cortó","Puente o clavija: dos causas, dos soluciones"),
 desc="Fijate dónde se cortó. En el puente: puede haber un filo en la selleta, y se suaviza con lija al agua muy fina. En la clavija: enrollala prolija, con dos o tres vueltas, sin que se doble.",q="¿A vos cuál se te corta?",tags="#guitarra #cuerdas #mantenimiento #luthier #consejosdeguitarra")

v(207,"Por qué zumba tu guitarra","pizarra","blues",
 "¿Tu guitarra zumba? ¡Buscá en qué lugar! Si zumba al aire, suele ser la cejuela. Si zumba en los primeros trastes, el mástil puede estar muy derecho. Y si zumba en uno solo, puede haber un traste levantado. Anotalo, y se lo decís al luthier. ¿En cuál zumba la tuya?",
 ["¿TU GUITARRA","ZUMBA?","ESCUCHÁ DÓNDE"],"aire","lugar","¡TRES PISTAS!",
 [(None,88),("aire",121),("Anotalo",96)],[(None,"señala"),("lugar","susto"),("aire","explica"),("primeros","explica"),("Anotalo","festeja"),("tuya","señala")],
 [("aire","primeros","AL AIRE:","LA CEJUELA"),("primeros","levantado","PRIMEROS TRASTES:","EL MÁSTIL"),("levantado","tuya","EN UNO SOLO:","ESE TRASTE")],
 ("tuya","¿En cuál zumba","la tuya?"),"der","persiana","luces","""
    P.tit(tp, w, "BZZZZZ", AC)
    k = int(t / 1.5) % 3
    x0, x1 = 40, 440
    tp.rect(x0, 215, x1, 290, fill=(105, 65, 40), r=6)
    tp.rect(x0 - 14, 192, x0 + 6, 290, fill=(245, 240, 225), r=4)
    for f in range(1, 8):
        x = x0 + f * 54
        alto = 12 if f == 5 else 0
        tp.rect(x - 5, 200 - alto, x + 5, 222, fill=(255, 90, 80) if k == 2 and f == 5 else (215, 218, 228), r=4)
    P.vibra(tp, x0, x1, 178, 8, t, 5, (255, 225, 130), 60)
    xz = (x0 - 4, x0 + 54 * 1.6, x0 + 54 * 5)[k]
    for j in range(3):
        a = t * 6 + j * 2.1
        x, y = xz + 34 * math.cos(a) + 20, 128 + 18 * math.sin(a * 1.3)
        for s in (-1, 1):
            tp.ellipse(x + s * 7 - 6, y - 15, x + s * 7 + 6, y + 1, fill=(210, 230, 240))
        tp.ellipse(x - 12, y - 7, x + 12, y + 8, fill=(255, 200, 60), outline=(40, 30, 20), w=3)
    tp.poly([(xz - 13, 318), (xz + 13, 318), (xz, 296)], fill=(255, 90, 80))
    P.tit(tp, w, ("CEJUELA", "MÁSTIL", "UN TRASTE")[k], TIZA, y=345, m=32)
""",size=58,tit="¿Tu guitarra zumba? Escuchá dónde 🐝🎸",alts=("Tres pistas para encontrar el zumbido","Cejuela, mástil o traste"),
 desc="Zumba al aire: mirá la cejuela. En los primeros trastes: el mástil puede estar muy derecho. En uno solo: puede haber un traste levantado al lado. Con ese dato, el luthier lo resuelve mucho más rápido.",q="¿En cuál zumba la tuya?",tags="#guitarra #mantenimiento #luthier #calibracion #consejosdeguitarra")

v(208,"Sacá un tema de oído","verde","lofi",
 "Sacá un tema de oído… ¡en tres pasos! Uno: cantá la nota más grave, la que hace el bajo. Dos: buscala en la sexta cuerda, traste por traste. Tres: probá el acorde mayor y el menor de esa nota. ¡Uno de los dos casi siempre encaja! ¿Qué tema querés sacar?",
 ["SACÁ UN TEMA","DE OÍDO EN","3 PASOS"],"Uno","tres","¡TRES PASOS!",
 [(None,83),("Dos",99),("encaja",117)],[(None,"señala"),("tres","festeja"),("Uno","explica"),("Dos","explica"),("encaja","festeja"),("queres","señala")],
 [("Uno","Dos","1. CANTÁ LA NOTA","DEL BAJO"),("Dos",("Tres",1),"2. BUSCALA EN","LA SEXTA CUERDA"),(("Tres",1),"queres","3. PROBÁ MAYOR","Y MENOR")],
 ("queres","¿Qué tema","querés sacar?"),"izq","circulo","notas","""
    P.tit(tp, w, "DE OÍDO", AC)
    k = int(t / 1.4) % 3
    pal = (236, 188, 150)
    tp.ellipse(38, 95, 178, 300, fill=pal, outline=TINTA, w=6)
    tp.arc(112, 185, 50, 150, 400, 9, (180, 120, 90))
    tp.arc(108, 205, 24, 100, 330, 8, (180, 120, 90))
    for j in range(3):
        u = (t * 0.7 + j / 3) % 1
        P.nota(tp, 420 - 230 * u, 330 - 30 * math.sin(u * 6) - 20 * j, 0.75 * (1 - 0.4 * u), ROJO)
    for i, s in enumerate(("EL BAJO", "6ª CUERDA", "¿MAYOR O MENOR?")):
        y = 118 + i * 58
        on = i == k
        tp.rect(200, y - 24, 462, y + 24, fill=AC if on else (222, 232, 222), r=14)
        tp.circle(224, y, 17, fill=WHITE if on else (190, 206, 190))
        tp.text(224, y, str(i + 1), "arialblack", 24, TINTA)
        tp.text(352, y, s, "arialblack", min(26, 200 / (0.7 * len(s))), WHITE if on else TINTA)
""",size=58,tit="Sacá un tema de oído en 3 pasos 👂🎸",alts=("Sin tablatura: usá la oreja","El truco es escuchar el bajo"),
 desc="1) Cantá la nota más grave, la del bajo. 2) Buscala en la 6ª cuerda, traste por traste. 3) Probá el acorde mayor y el menor de esa nota: casi siempre uno encaja.",q="¿Qué tema querés sacar?",tags="#guitarra #deoido #acordes #aprenderguitarra #consejosdeguitarra")

v(209,"El número del paquete de cuerdas","violeta","blues",
 "¿Qué significa el nueve, cuarenta y dos de tus cuerdas? ¡Es el grosor! La primera mide nueve milésimas de pulgada, y la sexta, cuarenta y dos. Más finitas: más blandas para estirar. Más gruesas: más cuerpo, y más fuerza. Para empezar, nueve o diez va perfecto. ¿Qué usás vos?",
 ["¿QUÉ SIGNIFICA","EL 09 - 42 DE","TUS CUERDAS?"],"primera","grosor","¡EL GROSOR!",
 [(None,88),("primera",80),("empezar",96)],[(None,"señala"),("grosor","festeja"),("primera","explica"),("finitas","explica"),("gruesas","susto"),("usas","señala")],
 [("primera","finitas","MILÉSIMAS","DE PULGADA"),("finitas","empezar","FINAS: BLANDAS","GRUESAS: CUERPO"),("empezar","usas","PARA EMPEZAR:","09 O 10")],
 ("usas","¿Qué usás","vos?"),"der","barrido","luces","""
    P.tit(tp, w, "09 - 42", AC)
    act = int(t * 1.4) % 6
    for i, n in enumerate(("09", "11", "16", "24", "32", "42")):
        y = 105 + i * 43
        on = i == act
        g = 3 + int(n) * 0.42
        tp.line([(105, y), (440, y)], g, (255, 210, 120) if on else (176, 170, 200))
        if i > 2:
            for x in range(110, 440, 9):
                tp.line([(x, y - g / 2), (x + 4, y + g / 2)], 2, (120, 90, 60) if on else (110, 104, 136))
        tp.circle(58, y, 20, fill=(255, 60, 90) if on else (70, 54, 104))
        tp.text(58, y, n, "arialblack", 21, WHITE)
""",size=56,tit="¿Qué significa el 09-42 de tus cuerdas? 🤔🎸",alts=("El número del paquete, explicado","09, 10 u 11: cuál te conviene"),
 desc="Es el grosor en milésimas de pulgada: 09 la primera, 42 la sexta. Más finas son más blandas para estirar; más gruesas dan más cuerpo y piden más fuerza. Para empezar en eléctrica, 09 o 10.",q="¿Qué usás vos?",tags="#guitarra #cuerdas #calibre #guitarraelectrica #consejosdeguitarra")

v(210,"La llavecita que cambia todo","rojo","rock",
 "¿Esa llavecita de la eléctrica? ¡Cambia toda la guitarra! Hacia el lado del mástil suena más redonda y oscura, ideal para solos suaves. Hacia el puente, más brillante y filosa, ideal para riffs. ¿Por qué? Porque la cuerda vibra distinto en cada lugar. ¿Vos dónde la dejás siempre?",
 ["LA LLAVECITA","QUE CAMBIA","TODO"],"mastil","Cambia","¡TODO!",
 [(None,86),("mastil",87),("puente",126)],[(None,"señala"),("Cambia","festeja"),("mastil","explica"),("puente","festeja"),("vibra","explica"),("dejas","señala")],
 [("mastil","puente","LADO DEL MÁSTIL:","REDONDA Y OSCURA"),("puente","vibra","LADO DEL PUENTE:","BRILLANTE Y FILOSA"),("vibra","dejas","LA CUERDA VIBRA","DISTINTO")],
 ("dejas","¿Dónde la dejás","siempre?"),"izq","circulo","luces","""
    k = P.ida_vuelta(t, 1.1, 0.25)
    P.tit(tp, w, "MÁSTIL" if k < 0.5 else "PUENTE", AC)
    tp.rect(35, 95, 445, 235, fill=(214, 70, 60), outline=TINTA, w=5, r=14)
    for i, x in enumerate((120, 240, 360)):
        on = (i == 0 and k < 0.5) or (i == 2 and k >= 0.5)
        tp.rect(x - 24, 110, x + 24, 220, fill=(255, 225, 120) if on else (250, 246, 236), outline=TINTA, w=4, r=22)
        for j in range(6):
            tp.circle(x, 124 + j * 16.5, 5, fill=(110, 110, 120))
    for j in range(6):
        P.vibra(tp, 35, 445, 124 + j * 16.5, 4, t + j, 2, (235, 235, 240))
    tp.rect(60, 275, 180, 300, fill=(60, 40, 44), outline=TINTA, w=4, r=12)
    x = 78 + 84 * k
    tp.line([(120, 288), (x, 262)], 13, (225, 225, 232))
    tp.circle(x, 260, 14, fill=(250, 246, 236), outline=TINTA, w=4)
    if k < 0.5:
        P.onda(tp, 215, 445, 305, 26, t, (120, 60, 90), 8, 0.05)
    else:
        P.onda(tp, 215, 445, 305, 26, t, (255, 120, 40), 6, 0.17, 0.5)
    tp.text(120, 338, "LLAVE", "arialblack", 26, TINTA)
""",size=58,tit="La llavecita que cambia toda la guitarra 🎚️🎸",alts=("Mástil o puente: qué cambia","El control que muchos ignoran"),
 desc="Es la llave selectora de micrófonos. Hacia el mástil, el sonido es más redondo y oscuro; hacia el puente, más brillante y filoso, porque la cuerda vibra distinto en cada lugar.",q="¿Vos dónde la dejás siempre?",tags="#guitarraelectrica #microfonos #tono #stratocaster #aprenderguitarra")

v(211,"El plástico de la guitarra flamenca","rojo","folk",
 "¿Por qué la guitarra flamenca lleva un plástico en la tapa? ¡Porque también se golpea! Se llama golpeador. En el flamenco, los dedos marcan el ritmo sobre la madera. Sin esa lámina, las uñas la gastarían. Muchas veces es transparente, y casi no se ve. ¿Vos golpeás la tuya?",
 ["¿POR QUÉ LLEVA","UN PLÁSTICO","EN LA TAPA?"],"llama","golpea","¡SE GOLPEA!",
 [(None,156),("llama",93),("lamina",80)],[(None,"señala"),("golpea","festeja"),("llama","explica"),("ritmo","festeja"),("lamina","explica"),("golpeas","señala")],
 [("llama","lamina","SE LLAMA","GOLPEADOR"),("lamina","transparente","CUIDA LA MADERA","DE LAS UÑAS"),("transparente","golpeas","SUELE SER","TRANSPARENTE")],
 ("golpeas","¿Vos golpeás","la tuya?"),"der","fundido","luces","""
    P.tit(tp, w, "EL GOLPEADOR", AC)
    c = (236, 184, 110)
    tp.poly([(240 + 172 * math.cos(math.radians(q)), min(362, 320 + 172 * math.sin(math.radians(q)))) for q in range(0, 360, 4)], fill=c, outline=TINTA, w=6)
    tp.rect(196, 78, 284, 230, fill=(70, 38, 24))
    tp.circle(240, 238, 50, fill=(40, 22, 14), outline=(180, 60, 50), w=8)
    brillo = 0.5 + 0.5 * math.sin(t * 2)
    for s in (-1, 1):
        tp.poly([(240 + s * 60, 220), (240 + s * 128, 235), (240 + s * 134, 330), (240 + s * 40, 340), (240 + s * 58, 280)], fill=P.lerp3((250, 226, 176), (255, 244, 214), brillo), outline=(190, 140, 80), w=4)
    for i in range(6):
        x = 210 + i * 12
        tp.line([(x, 78), (x, 358)], 2, (250, 246, 230))
    u = (t * 2.6) % 1
    d = 26 * abs(math.sin(math.pi * u))
    x, y = 352, 300 - d
    if u < 0.25 or u > 0.9:
        P.rayos(tp, 340, 300, 24, 44, 8, (210, 45, 45), t, 6)
    for j in range(3):
        tp.line([(x + 60 + j * 8, y - 70 + j * 10), (x + 4 - j * 14, y - 10 + j * 4)], 17, (236, 188, 150))
    tp.text(88, 128, "TOC", "arialblack", 34, AC)
    tp.text(112, 172, "TOC", "arialblack", 26, AC)
""",size=56,tit="¿Por qué la guitarra flamenca lleva un plástico? 💃🎸",alts=("Qué es el golpeador","La guitarra que también se golpea"),
 desc="Es el golpeador. En el flamenco, los dedos golpean la tapa para marcar el ritmo mientras se toca, y esa lámina protege la madera de las uñas. Muchas veces es transparente.",q="¿Vos golpeás la tuya?",tags="#guitarraflamenca #flamenco #golpeador #guitarra #curiosidadesdeguitarra")

v(212,"La guitarra sin cabeza","cian","rock",
 "¿Dónde está la cabeza de esta guitarra? ¡No tiene! Ned Steinberger sacó las clavijas de arriba, y las pasó a la otra punta. Primero hizo un bajo, y después llegó la guitarra. Pesa menos, no se te cae para adelante, y es más corta. ¿La tocarías o te parece rara?",
 ["¿DÓNDE ESTÁ","LA CABEZA DE","ESTA GUITARRA?"],"Ned","tiene","¡SIN CABEZA!",
 [(None,86),("Ned",78),("Pesa",119)],[(None,"señala"),("tiene","susto"),("Ned","explica"),("bajo","explica"),("Pesa","festeja"),("tocarias","señala")],
 [("Ned","Primero","LAS CLAVIJAS","EN LA OTRA PUNTA"),("Primero","Pesa","PRIMERO UN BAJO,","DESPUÉS LA GUITARRA"),("Pesa","tocarias","MÁS LIVIANA","Y MÁS CORTA")],
 ("tocarias","¿La tocarías o","te parece rara?"),"izq","persiana","luces","""
    P.tit(tp, w, "SIN CABEZA", AC)
    y = 215 + 5 * math.sin(t * 2)
    tp.rect(52, y - 13, 300, y + 13, fill=(60, 64, 84), outline=(20, 22, 30), w=4)
    for i in range(12):
        tp.line([(66 + i * 19, y - 12), (66 + i * 19, y + 12)], 3, (190, 196, 214))
    tp.rect(44, y - 16, 58, y + 16, fill=(230, 232, 240), r=3)
    tp.rect(285, y - 58, 428, y + 58, fill=(40, 44, 60), outline=AC, w=5, r=10)
    for x in (322, 362):
        tp.rect(x - 9, y - 32, x + 9, y + 32, fill=(18, 20, 28), r=4)
    tp.rect(388, y - 30, 414, y + 30, fill=(200, 206, 222), r=4)
    for i in range(6):
        yy = y - 10 + i * 4
        tp.line([(52, yy), (400, yy)], 1.6, (235, 238, 250))
        q = t * 3 + i
        tp.circle(434, y - 25 + i * 10, 6, fill=COLOR if int(q) % 6 == i else (150, 156, 176))
    k = (t * 0.6) % 1
    for s in (-1, 1):
        tp.poly([(22 + s * 10, y - 62), (22, y - 42), (22 - s * 10, y - 62)], fill=(255, 80, 90))
    tp.text(52, y - 86, "¿?", "arialblack", 44, (255, 80, 90))
    tp.text(392, y + 92, "CLAVIJAS", "arialblack", 24, COLOR)
    tp.line([(420, y + 76), (434, y + 40)], 5, COLOR)
""",size=58,sfx="boom",tit="¿Dónde está la cabeza de esta guitarra? 😳🎸",alts=("La guitarra sin cabeza de Steinberger","Las clavijas en la otra punta"),
 desc="Ned Steinberger pasó las clavijas al cuerpo: primero hizo un bajo sin cabeza, a fines de los 70, y después llegó la guitarra. Es más corta, más liviana y no se va para adelante.",q="¿La tocarías o te parece rara?",tags="#guitarra #steinberger #headless #guitarraelectrica #curiosidadesdeguitarra")

v(213,"El fracaso que vale una fortuna","azul","rock",
 "Fue un fracaso total… ¡y hoy vale una fortuna! La Gibson Flying V salió en mil novecientos cincuenta y ocho, con forma de flecha futurista. Hicieron menos de cien en dos años, y dejaron de fabricarla. Después el rock la convirtió en leyenda. ¿Vos la tocarías sentado?",
 ["FUE UN FRACASO","Y HOY VALE","UNA FORTUNA"],"Gibson","fortuna","¡UNA FORTUNA!",
 [(None,88),("Gibson",104),("leyenda",103)],[(None,"señala"),("fortuna","festeja"),("Gibson","explica"),("Hicieron","susto"),("leyenda","festeja"),("sentado","señala")],
 [("Gibson","Hicieron","FLYING V","AÑO 1958"),("Hicieron","leyenda","98 GUITARRAS","EN DOS AÑOS"),("leyenda","sentado","EL ROCK LA HIZO","LEYENDA")],
 ("sentado","¿La tocarías","sentado?"),"der","barrido","luces","""
    k = P.ida_vuelta(t, 1.2, 0.5)
    P.tit(tp, w, "1958: NADIE" if k < 0.5 else "HOY: TODOS", ROJO if k < 0.5 else AC)
    a = math.radians(-24 + 5 * math.sin(t * 1.6))

    def R(px, py):
        return (160 + 0.8 * (px * math.cos(a) - py * math.sin(a)), 226 + 0.8 * (px * math.sin(a) + py * math.cos(a)))
    tp.poly([R(-2, 20), R(-66, 118), R(-104, 118), R(-32, -26), R(-14, -36), R(14, -36), R(32, -26), R(104, 118), R(66, 118), R(2, 20)], fill=(222, 170, 92), outline=TINTA, w=5)
    tp.poly([R(-8, 6), R(-8, -128), R(8, -128), R(8, 6)], fill=(70, 42, 26))
    tp.poly([R(-14, -126), R(0, -158), R(14, -126)], fill=(222, 170, 92), outline=TINTA, w=4)
    for y in (-14, 6):
        tp.line([R(-15, y), R(15, y)], 9, (40, 40, 46))
    x0, y0 = 300, 335
    h = 24 + 175 * k
    tp.line([(x0, 110), (x0, y0), (452, y0)], 5, TINTA)
    pts = [(x0 + 6, y0 - 12), (x0 + 50, y0 - 16), (x0 + 96, y0 - 20 - 0.35 * h), (x0 + 142, y0 - h)]
    tp.line(pts, 9, ROJO if k < 0.5 else (45, 175, 85))
    tp.circle(*pts[-1], 13, fill=ROJO if k < 0.5 else (45, 175, 85))
    tp.text(x0 + 100, 356, "PRECIO", "arialblack", 22, TINTA)
""",size=60,tit="Fue un fracaso… y hoy vale una fortuna 💸🎸",alts=("La Flying V de 1958","Hicieron 98 y nadie la quería"),
 desc="Entre 1958 y 1959 se fabricaron 98 Gibson Flying V, y dejaron de hacerla porque no se vendía. Hoy las originales están entre las guitarras de serie más caras del mundo.",q="¿Vos la tocarías sentado?",tags="#guitarra #flyingv #gibson #historiadelaguitarra #curiosidadesdeguitarra")
