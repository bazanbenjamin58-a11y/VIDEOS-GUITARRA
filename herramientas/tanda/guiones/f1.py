v(286,"La guitarra que se toca acostada","turquesa","bossa",
 "¡Esta guitarra se toca acostada, y sin apretar las cuerdas! Cuentan que un chico hawaiano, Joseph Kekuku, levantó un tornillo del piso, lo deslizó por las cuerdas, y sonó como un llanto. Después lo cambió por una barra de acero, ¡y así nació la steel guitar! ¿La escuchaste alguna vez?",
 ["SE TOCA ACOSTADA","Y SIN APRETAR","LAS CUERDAS"],"Cuentan","apretar","¡ACOSTADA!",
 [(None,92),("tornillo",133),("barra",161)],[(None,"señala"),("apretar","susto"),("Cuentan","explica"),("tornillo","explica"),("nacio","festeja"),("escuchaste","señala")],
 [("Cuentan","tornillo","HAWÁI,","FINES DE 1800"),("tornillo","Despues","UN TORNILLO","SOBRE LAS CUERDAS"),("Despues","escuchaste","NACIÓ LA","STEEL GUITAR")],
 ("escuchaste","¿La escuchaste","alguna vez?"),"izq","circulo","hojas","""
    P.tit(tp, w, "STEEL GUITAR", AC, m=40)
    xb = 262 + 96 * math.sin(t * 1.5)
    tp.poly([(64, 176), (428, 164), (444, 178), (444, 262), (428, 276), (64, 264), (28, 250), (28, 190)], fill=(168, 96, 48), outline=TINTA, w=5)
    tp.rect(96, 178, 388, 262, fill=(74, 44, 28))
    for i in range(8):
        tp.line([(112 + i * 36, 180), (112 + i * 36, 260)], 4, (226, 214, 180))
    tp.rect(396, 176, 412, 264, fill=(214, 216, 224), outline=TINTA, w=3)
    for i in range(6):
        y = 188 + i * 13
        tp.line([(48, y), (xb, y)], 2.6, (238, 224, 186))
        P.vibra(tp, xb, 404, y, 4.5, t + i, 2.6, (255, 246, 214))
        tp.circle(44, y, 5, fill=(214, 216, 224))
    tp.rect(xb - 12, 162, xb + 12, 282, fill=(172, 180, 194), outline=TINTA, w=4, r=5)
    for k in range(5):
        tp.line([(xb - 11, 214 + k * 13), (xb + 11, 208 + k * 13)], 3, (112, 120, 136))
    tp.poly([(xb - 26, 162), (xb - 26, 144), (xb - 13, 134), (xb + 13, 134), (xb + 26, 144), (xb + 26, 162)], fill=(196, 202, 214), outline=TINTA, w=4)
    P.notas(tp, t, 60, 420, 146, 106, 4, AC, 0.6)
    for j in range(3):
        y = 320 + j * 16
        tp.line([(34 + i * 12, y + 5 * math.sin(i * 0.8 + t * 3 + j)) for i in range(35)], 6, P.lerp3(AC, CARD, 0.2 + 0.22 * j))
""",size=62,sfx="magia",tit="La guitarra que se toca acostada 🌺🎸",alts=("Todo empezó con un tornillo","El llanto de la steel guitar"),
 desc="La historia más contada dice que Joseph Kekuku, un chico hawaiano, deslizó un tornillo por las cuerdas de su guitarra a fines del siglo XIX. Después usó una barra de acero, y ese sonido terminó en la música hawaiana, el country y el blues.",q="¿La escuchaste alguna vez?",tags="#guitarra #steelguitar #hawaii #historiadelamusica #curiosidadesdeguitarra")

v(287,"La guitarra con un plato de metal","naranja","blues",
 "¿Por qué esta guitarra tiene un plato de metal? ¡Para gritar más fuerte! Adentro lleva un cono de aluminio que trabaja como un parlante, pero sin enchufe. La hicieron los hermanos Dopyera, y la llamaron Dobro: por Dopyera Brothers, y porque en eslovaco significa bueno. ¿La habías visto?",
 ["ESTA GUITARRA","TIENE UN PLATO","DE METAL"],"Adentro","fuerte","¡MÁS FUERTE!",
 [(None,161),("Adentro",158),("llamaron",88)],[(None,"señala"),("fuerte","susto"),("Adentro","explica"),("hermanos","explica"),("porque","festeja"),("habias","señala")],
 [("Adentro","hermanos","UN CONO DE ALUMINIO","COMO PARLANTE"),("hermanos","porque","DOBRO =","DOPYERA BROTHERS"),("porque","habias","EN ESLOVACO","QUIERE DECIR BUENO")],
 ("habias","¿La habías","visto?"),"der","barrido","luces","""
    P.tit(tp, w, "DOBRO", AC)
    g = 1 + 0.03 * math.sin(t * 9)
    P.rayos(tp, 162, 238, 114, 122 + 4 * math.sin(t * 9), 22, COLOR, t, 7)
    tp.rect(300, 226, 470, 262, fill=(74, 44, 28), outline=TINTA, w=4)
    for i in range(6):
        tp.line([(318 + i * 26, 228), (318 + i * 26, 260)], 3, (226, 214, 180))
    tp.ellipse(212, 158, 336, 334, fill=(150, 78, 38), outline=TINTA, w=5)
    tp.ellipse(62, 138, 262, 354, fill=(150, 78, 38), outline=TINTA, w=5)
    tp.ellipse(214, 163, 330, 329, fill=(150, 78, 38))
    tp.circle(178, 246, 76 * g, fill=(206, 212, 222), outline=TINTA, w=5)
    tp.circle(178, 246, 60 * g, outline=(150, 158, 172), w=4)
    for j in range(8):
        q = j * math.pi / 4 + 0.2
        x, y = 178 + 46 * g * math.cos(q), 246 + 46 * g * math.sin(q)
        f = P.giro(x, y, 1, math.degrees(q))
        tp.poly([f(-13, 0), f(0, -8), f(13, 0), f(0, 8)], fill=(70, 74, 88))
    tp.circle(178, 246, 20 * g, fill=(236, 240, 246), outline=TINTA, w=4)
    q = t * 1.4
    tp.line([(178 + 68 * math.cos(q + j * 0.1), 246 + 68 * math.sin(q + j * 0.1)) for j in range(6)], 7, WHITE)
    for i in range(4):
        P.vibra(tp, 178, 468, 234 + i * 7, 3, t + i, 2.4, (255, 240, 200))
    for s in (-1, 1):
        tp.circle(276, 246 + s * 52, 13, fill=(206, 212, 222), outline=TINTA, w=4)
""",size=64,sfx="boom",tit="¿Por qué esta guitarra tiene un plato de metal? 🍽️🎸",alts=("Dobro quiere decir bueno","La guitarra con parlante sin enchufe"),
 desc="Antes de los amplificadores, los hermanos Dopyera metieron un cono de aluminio adentro de la guitarra para que sonara más fuerte. La llamaron Dobro por Dopyera Brothers, y además en eslovaco dobro significa bueno.",q="¿La habías visto?",tags="#guitarra #dobro #resonador #blues #curiosidadesdeguitarra")

v(288,"Micrófonos en tubos de labial","violeta","rock",
 "¡Los micrófonos de esta guitarra van adentro de tubos de lápiz labial! En los años cincuenta, Nathan Daniel quería hacer guitarras baratas. Usó madera prensada y tubos de labiales, que ya venían cromados. Sonaban brillantes y distintas, ¡y ese modelo se sigue fabricando! ¿Te animás a tocar una?",
 ["SUS MICRÓFONOS","VAN EN TUBOS DE","LÁPIZ LABIAL"],"cincuenta","labial","¡LABIALES!",
 [(None,120),("Uso",158),("Sonaban",83)],[(None,"señala"),("labial","susto"),("cincuenta","explica"),("Uso","explica"),("Sonaban","festeja"),("animas","señala")],
 [("cincuenta","Uso","GUITARRAS BARATAS","PARA TODOS"),("Uso","Sonaban","MADERA PRENSADA","Y TUBOS CROMADOS"),("Sonaban","animas","DANELECTRO:","SONIDO BRILLANTE")],
 ("animas","¿Te animás","a tocar una?"),"izq","persiana","luces","""
    P.tit(tp, w, "TUBO DE LABIAL", AC)
    u = P.ida_vuelta(t, 0.7, 0.9)
    sube = 62 * (1 - u)
    tp.poly([(88, 232), (88, 196 - sube), (120, 176 - sube), (136, 184 - sube), (136, 232)], fill=(226, 40, 84), outline=WHITE, w=3)
    tp.rect(82, 214, 142, 262, fill=(232, 236, 244), outline=(120, 126, 142), w=4)
    tp.rect(72, 258, 152, 344, fill=(176, 184, 200), outline=(120, 126, 142), w=4, r=6)
    tp.rect(82, 264, 94, 338, fill=WHITE, r=4)
    tp.line([(176, 246), (214, 246)], 9, AC)
    tp.poly([(212, 230), (236, 246), (212, 262)], fill=AC)
    tp.rect(254, 104, 450, 350, fill=(46, 150, 160), outline=WHITE, w=4, r=22)
    for j, y in enumerate((172, 282)):
        tp.rect(276, y - 19, 428, y + 19, fill=(214, 220, 232), outline=(110, 116, 132), w=4, r=19)
        tp.rect(290, y - 11, 414, y - 4, fill=WHITE, r=4)
        tp.circle(352 + 48 * math.sin(t * 2 + j * 2), y - 7, 6, fill=WHITE)
    for i in range(6):
        x = 294 + i * 23
        tp.line([(x + 3.4 * math.sin(k * 0.9 + t * 40 + i) * math.sin(math.pi * k / 16), 106 + 242 * k / 16) for k in range(17)], 3, (255, 240, 190))
""",size=62,sfx="chime",tit="Sus micrófonos van en tubos de lápiz labial 💄🎸",alts=("La guitarra de los labiales","El secreto de la Danelectro"),
 desc="Nathan Daniel, creador de Danelectro, buscaba guitarras accesibles. Usó madera prensada (masonite) y puso las bobinas adentro de tubos de lápiz labial cromados. Ese sonido brillante todavía tiene fanáticos.",q="¿Te animás a tocar una?",tags="#guitarra #danelectro #pastillas #guitarraelectrica #curiosidadesdeguitarra")

v(289,"La marca que lleva un apodo","azul","pop",
 "¡Esta marca de guitarras lleva el apodo de su dueño! Se llamaba Epaminondas Stathopoulos, hijo de un luthier griego, y todos le decían Epi. Le sumó phone, que en griego es sonido, ¡y quedó Epiphone! Años después la compró Gibson. ¿Vos qué nombre le pondrías a tu marca?",
 ["ESTA MARCA LLEVA","EL APODO DE","SU DUEÑO"],"llamaba","apodo","¡UN APODO!",
 [(None,88),("llamaba",129),("Epiphone",87)],[(None,"señala"),("apodo","susto"),("llamaba","explica"),("Le sumo","explica"),("Epiphone","festeja"),("Vos","señala")],
 [("llamaba","Le sumo","EPAMINONDAS:","PARA TODOS, EPI"),("Le sumo","Anos","EPI + PHONE,","SONIDO EN GRIEGO"),("Anos","Vos","EN 1957","LA COMPRÓ GIBSON")],
 ("Vos","¿Qué nombre","le pondrías?"),"der","fundido","notas","""
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "¡EPIPHONE!" if u > 0.85 else "EPI + PHONE", AC)
    d = 34 * (1 - u)
    if u > 0.85:
        P.rayos(tp, 240, 164, 70, 88, 18, COLOR, t, 7)
    y = 160
    tp.poly([(64 - d, y - 48), (206 - d, y - 48), (206 - d, y - 16)] + [(206 - d + 18 * math.sin(q), y - 16 * math.cos(q)) for q in [i * math.pi / 8 for i in range(9)]] + [(206 - d, y + 48), (64 - d, y + 48)], fill=(226, 72, 60), outline=TINTA, w=5)
    tp.poly([(206 + d, y - 48), (420 + d, y - 48), (420 + d, y + 48), (206 + d, y + 48), (206 + d, y + 16)] + [(206 + d + 18 * math.sin(q), y - 16 * math.cos(q)) for q in [math.pi - i * math.pi / 8 for i in range(9)]] + [(206 + d, y - 16)], fill=(40, 110, 214), outline=TINTA, w=5)
    tp.text(134 - d, y, "EPI", "arialblack", 48, WHITE)
    tp.text(322 + d, y, "PHONE", "arialblack", 46, WHITE)
    P.monigote(tp, 110, 362, 0.92, (90, 70, 60), pelo=(60, 44, 34), brazos=(60, 150 + 14 * math.sin(t * 6)), boca=0.4 + 0.3 * math.sin(t * 9))
    guitar(tp, 312, 312, 0.3, 72, "acustica")
    if u > 0.85:
        P.notas(tp, t, 180, 420, 280, 226, 4, AC, 0.6)
""",size=62,sfx="magia",tit="Esta marca de guitarras lleva un apodo 🎸",alts=("¿Por qué se llama Epiphone?","Epi + phone"),
 desc="Epaminondas Stathopoulos, Epi para todos, era hijo de un luthier griego y llevó adelante el taller de la familia en Nueva York. Unió su apodo con phone, sonido en griego. Gibson compró la marca en 1957.",q="¿Qué nombre le pondrías a tu marca de guitarras?",tags="#guitarra #epiphone #gibson #marcasdeguitarra #curiosidadesdeguitarra",tt={'x': 'quedo Epiphone'})

v(290,"Squier no nació haciendo guitarras","rojo","rock",
 "¡Squier no nació haciendo guitarras: hacía cuerdas! Victor Squier las fabricaba desde mil ochocientos noventa. Fender se las compraba, y un día compró la fábrica entera. En el ochenta y dos les puso ese nombre a sus guitarras más accesibles, ¡y medio mundo arrancó con una! ¿Vos tuviste una?",
 ["SQUIER NO NACIÓ","HACIENDO","GUITARRAS"],"Victor","cuerdas","¡CUERDAS!",
 [(None,96),("Victor",158),("ochenta",120)],[(None,"señala"),("cuerdas","susto"),("Victor","explica"),("Fender","explica"),("ochenta","festeja"),("Vos","señala")],
 [("Victor","Fender","1890: CUERDAS","DE VIOLÍN Y BANJO"),("Fender","ochenta","FENDER COMPRÓ","TODA LA FÁBRICA"),("ochenta","Vos","1982: LLEGAN","LAS GUITARRAS")],
 ("Vos","¿Vos tuviste","una?"),"izq","barrido","notas","""
    u = P.paso(t, TT, "o")
    P.tit(tp, w, "1982: GUITARRAS" if u > 0.5 else "1890: CUERDAS", AC, m=38)
    q = t * 3
    cx, cy = 128, 214
    tp.circle(cx, cy, 78, fill=(196, 140, 84), outline=TINTA, w=5)
    for k in range(5):
        tp.circle(cx, cy, 68 - k * 8, outline=(206, 210, 220) if k % 2 else (150, 156, 170), w=6)
    tp.circle(cx, cy, 26, fill=(196, 140, 84), outline=TINTA, w=4)
    for j in range(3):
        a = q + j * 2 * math.pi / 3
        tp.line([(cx, cy), (cx + 22 * math.cos(a), cy + 22 * math.sin(a))], 6, TINTA)
    tp.circle(cx, cy, 8, fill=TINTA)
    tp.poly([(86, 344), (108, 262), (148, 262), (170, 344)], fill=(120, 80, 48), outline=TINTA, w=5)
    tp.circle(cx, cy, 8, fill=TINTA)
    guitar(tp, 352 - 8 * u, 266 - 9 * u * abs(math.sin(t * 5)), 0.36 + 0.05 * u, 12, "crema")
    pts = [(cx + 10, cy - 70)]
    for i in range(1, 17):
        k = i / 16
        pts.append((138 + 236 * k, 144 + 24 * k - 34 * math.sin(math.pi * k) + 5 * math.sin(k * 14 - t * 8)))
    tp.line(pts, 4, (120, 126, 142))
    P.notas(tp, t, 196, 270, 330, 200, 3, AC, 0.7)
""",size=66,sfx="chime",tit="Squier no nació haciendo guitarras 😮🎸",alts=("Antes de guitarras, hacía cuerdas","De dónde salió el nombre Squier"),
 desc="V. C. Squier fabricaba cuerdas de violín, banjo y guitarra en Michigan desde 1890. Fender compró la empresa en 1965, y en 1982 usó el nombre para su línea más accesible.",q="¿Vos tuviste una?",tags="#guitarra #squier #fender #primeraguitarra #curiosidadesdeguitarra",tt={'o': 'ochenta y dos'})

v(291,"El luthier de los camarines","oro","rock",
 "¡Este luthier vendía sus guitarras colándose en los camarines! Paul Reed Smith iba a los recitales, y les mostraba su trabajo a las estrellas. El trato era simple: si no te enamorás, te devuelvo la plata. Así llegó a Carlos Santana, ¡y después nació PRS! ¿Vos te hubieras animado?",
 ["VENDÍA SUS","GUITARRAS EN","LOS CAMARINES"],"Paul","camarines","¡SE COLABA!",
 [(None,103),("Paul",91),("Santana",88)],[(None,"señala"),("camarines","susto"),("Paul","explica"),("trato","explica"),("Santana","festeja"),("Vos","señala")],
 [("Paul","trato","LES MOSTRABA","SU TRABAJO"),("trato","Asi llego","¿NO TE GUSTA?","TE DEVUELVO LA PLATA"),("Asi llego","Vos","SANTANA SE SUMÓ","Y NACIÓ PRS")],
 ("Vos","¿Vos te","hubieras animado?"),"der","persiana","luces","""
    P.tit(tp, w, "CAMARÍN", AC)
    u = P.ida_vuelta(t, 0.9, 0.6)
    tp.rect(150, 90, 330, 356, fill=(60, 48, 30), outline=AC, w=5)
    tp.rect(162, 102, 318, 356, fill=(255, 224, 140) if u > 0.1 else (90, 70, 40))
    if u > 0.1:
        for i in range(5):
            tp.circle(180 + i * 30, 120, 8, fill=WHITE)
        x = 380 - 150 * u
        P.monigote(tp, 214, 354, 1.2, (150, 60, 160), pelo=(30, 22, 20), brazos=(16, 104), boca=0.8 * u)
        guitar(tp, x + 40, 268, 0.34, 24, "electrica")
    k = 1 - 0.78 * u
    x1 = 162 + 156 * k
    tp.poly([(162, 102), (x1, 102 - 16 * u), (x1, 356 + 14 * u), (162, 356)], fill=(150, 34, 44), outline=WHITE, w=4)
    cx = (162 + x1) / 2
    e = []
    for i in range(10):
        r = 34 if i % 2 == 0 else 14
        q = -math.pi / 2 + i * math.pi / 5
        e.append((cx + r * k * math.cos(q), 186 + r * math.sin(q)))
    tp.poly(e, fill=AC)
    tp.circle(x1 - 14 * k, 240, 7, fill=AC)
    for s in (-1, 1):
        P.nota(tp, 240 + s * 178, 230 + 12 * math.sin(t * 3 + s), 1.1, AC)
""",size=64,sfx="magia",tit="Vendía sus guitarras en los camarines 🚪🎸",alts=("El trato del señor PRS","Si no te enamorás, te devuelvo la plata"),
 desc="Antes de tener su marca, Paul Reed Smith iba a los recitales de Washington y Baltimore y se metía en los camarines con una guitarra bajo el brazo. Les prometía a los músicos devolverles la plata si no se enamoraban. PRS nació en 1985.",q="¿Vos te hubieras animado?",tags="#guitarra #prs #santana #luthier #curiosidadesdeguitarra")

v(292,"El slide que era un frasco","lima","blues",
 "¡El slide más famoso del rock era un frasco de remedios! Duane Allman estaba lastimado en su casa, y su hermano Gregg le llevó un disco y unas pastillas para el resfrío. Vació el frasquito, se lo puso en el dedo, ¡y aprendió a tocar así! ¿Con qué probaste vos?",
 ["EL SLIDE MÁS","FAMOSO ERA","UN FRASCO"],"Duane","frasco","¡UN FRASCO!",
 [(None,161),("Duane",99),("aprendio",103)],[(None,"señala"),("frasco","susto"),("Duane","explica"),("Vacio","explica"),("aprendio","festeja"),("Con que","señala")],
 [("Duane","Vacio","REGALO DE","SU HERMANO GREGG"),("Vacio","aprendio","EL FRASCO VACÍO","EN EL DEDO"),("aprendio","Con que","ALLMAN BROTHERS:","PURO SLIDE")],
 ("Con que","¿Con qué","probaste vos?"),"izq","circulo","notas","""
    P.tit(tp, w, "FRASCO = SLIDE", AC)
    tp.rect(24, 196, 456, 322, fill=(86, 52, 34))
    for i in range(7):
        tp.line([(52 + i * 64, 196), (52 + i * 64, 322)], 5, (206, 210, 220))
    x = 236 + 108 * math.sin(t * 1.3)
    for i in range(6):
        y = 212 + i * 19
        tp.line([(24, y), (x, y)], 3, (236, 220, 180))
        P.vibra(tp, x, 456, y, 5, t + i * 0.7, 3, (255, 248, 214))
    tp.rect(x - 28, 150, x + 28, 330, fill=(176, 224, 236), outline=WHITE, w=4, r=12)
    tp.rect(x - 18, 160, x - 9, 316, fill=WHITE, r=4)
    tp.rect(x - 20, 126, x + 20, 154, fill=(150, 200, 214), outline=WHITE, w=4, r=5)
    for k in range(3):
        tp.line([(x - 18, 134 + k * 7), (x + 18, 134 + k * 7)], 2.5, WHITE)
    tp.poly([(x - 17, 382), (x - 17, 214), (x - 12, 196), (x, 190), (x + 12, 196), (x + 17, 214), (x + 17, 382)], fill=(236, 188, 150), outline=OSCURO, w=4)
    tp.poly([(x - 9, 220), (x - 7, 204), (x + 7, 204), (x + 9, 220)], fill=(250, 220, 200))
    for j in range(5):
        u = (t * 0.7 + j / 5) % 1
        px, py = x + 34 + 60 * u + j * 6, 132 - 60 * math.sin(math.pi * u) + 30 * u
        f = P.giro(px, py, 1, 200 * u + j * 60)
        tp.line([f(-8, 0), f(0, 0)], 12, (240, 70, 80))
        tp.line([f(0, 0), f(8, 0)], 12, WHITE)
""",size=68,sfx="chime",tit="El slide más famoso del rock era un frasco 💊🎸",alts=("Un regalo de cumpleaños con suerte","Cómo aprendió slide Duane Allman"),
 desc="Según contó Gregg Allman, le llevó a su hermano Duane un disco de Taj Mahal y un frasco de pastillas para el resfrío. Duane vació el frasco y lo usó como slide. Hoy se venden réplicas de ese frasquito de vidrio.",q="¿Con qué probaste vos?",tags="#guitarra #slideguitar #duaneallman #blues #curiosidadesdeguitarra")

v(293,"Dejó la púa por los vecinos","cian","lofi",
 "¡Dejó la púa para no molestar a los vecinos! Wes Montgomery, genio del jazz, trabajaba de día y practicaba de noche. Con la púa sonaba muy fuerte, así que empezó a tocar con el pulgar. Le quedó un sonido redondo y suave, ¡que todos quisieron copiar! ¿Probaste alguna vez?",
 ["DEJÓ LA PÚA PARA","NO MOLESTAR A","LOS VECINOS"],"Wes","vecinos","¡SHHH!",
 [(None,115),("Con la",99),("redondo",91)],[(None,"señala"),("vecinos","susto"),("Wes","explica"),("Con la","explica"),("redondo","festeja"),("Probaste","señala")],
 [("Wes","Con la","DE DÍA, LA FÁBRICA;","DE NOCHE, GUITARRA"),("Con la","redondo","CAMBIÓ LA PÚA","POR EL PULGAR"),("redondo","Probaste","UN SONIDO REDONDO","Y SUAVE")],
 ("Probaste","¿Probaste","alguna vez?"),"der","fundido","notas","""
    pua = P.paso(t, TT, "x") < 0.5
    P.tit(tp, w, "CON PÚA" if pua else "CON PULGAR", (255, 110, 110) if pua else AC)
    tp.rect(44, 88, 300, 356, fill=(58, 50, 78), outline=WHITE, w=4)
    for i in range(3):
        for j in range(3):
            x, y = 64 + j * 78, 104 + i * 82
            centro = i == 1 and j == 1
            luz = centro or pua
            tp.rect(x, y, x + 60, y + 62, fill=(255, 214, 110) if luz else (30, 34, 56), outline=(20, 20, 30), w=4)
            if centro:
                P.pua(tp, x + 30, y + 32, 0.75, AC if not pua else (240, 60, 70), WHITE, 10 * math.sin(t * 12))
            elif pua:
                P.carita(tp, x + 30, y + 35 + 2 * math.sin(t * 14 + i + j), 21, (240, 130, 100), -1)
            else:
                k = (t * 0.6 + (i * 3 + j) * 0.17) % 1
                tp.text(x + 24 + 14 * k, y + 42 - 22 * k, "z", "arialblack", 18 + 10 * k, (150, 170, 220))
    cx, cy = 388, 232
    if pua:
        for j in range(10):
            q = j * math.pi / 5 + t * 2
            tp.line([(cx + 36 * math.cos(q), cy + 36 * math.sin(q)), (cx + (62 + 8 * math.sin(t * 30 + j)) * math.cos(q), cy + 62 * math.sin(q))], 7, (255, 110, 110))
        P.pua(tp, cx, cy, 0.95, (255, 110, 110), WHITE)
    else:
        for k in range(3):
            u = (t * 0.5 + k / 3) % 1
            tp.circle(cx, cy, 30 + 44 * u, outline=P.lerp3(AC, CARD, u), w=5)
        tp.poly([(cx - 19, cy + 74), (cx - 21, cy + 2), (cx - 15, cy - 22), (cx, cy - 31), (cx + 15, cy - 22), (cx + 21, cy + 2), (cx + 19, cy + 74)], fill=(150, 98, 66), outline=WHITE, w=4)
        tp.poly([(cx - 11, cy - 2), (cx - 9, cy - 19), (cx, cy - 24), (cx + 9, cy - 19), (cx + 11, cy - 2)], fill=(214, 170, 140))
""",size=62,sfx="magia",tit="Dejó la púa para no molestar a los vecinos 🤫🎸",alts=("El pulgar más famoso del jazz","Wes Montgomery practicaba de noche"),
 desc="Wes Montgomery trabajaba en una fábrica y estudiaba de noche. Se cuenta que por las quejas de los vecinos (y de su esposa) dejó la púa y empezó a tocar con el pulgar. Ese sonido redondo se volvió su marca.",q="¿Probaste alguna vez tocar con el pulgar?",tags="#guitarra #wesmontgomery #jazz #jazzguitar #curiosidadesdeguitarra",tt={'x': 'con el pulgar'})

v(294,"La leyenda que limpiaba la casa","lacre","folk",
 "¡Trabajaba limpiando la casa de unos músicos, y la leyenda era ella! Elizabeth Cotten había escrito Freight Train cuando era una nena. Dejó la guitarra muchos años, hasta que en esa casa la escucharon tocar… ¡al revés, porque era zurda! Con más de noventa, ganó un Grammy. ¿Conocías su historia?",
 ["LIMPIABA LA CASA","Y LA LEYENDA","ERA ELLA"],"Elizabeth","ella","¡ERA ELLA!",
 [(None,114),("Elizabeth",97),("noventa",91)],[(None,"señala"),("ella","susto"),("Elizabeth","explica"),("escucharon","explica"),("noventa","festeja"),("Conocias","señala")],
 [("Elizabeth","Dejo","FREIGHT TRAIN:","LA ESCRIBIÓ DE NENA"),("Dejo","noventa","ZURDA: TOCABA","AL REVÉS"),("noventa","Conocias","GRAMMY CON","MÁS DE 90 AÑOS")],
 ("Conocias","¿Conocías","su historia?"),"izq","barrido","notas","""
    P.tit(tp, w, "FREIGHT TRAIN", AC)
    b = 2.5 * abs(math.sin(t * 9))
    for i in range(12):
        x = (i * 44 - t * 150) % 528 - 30
        if 26 <= x <= 434:
            tp.line([(x, 326), (x + 20, 326)], 9, (150, 104, 60))
    tp.line([(26, 316), (454, 316)], 6, TINTA)
    for k, c in enumerate(((60, 110, 150), (196, 130, 50))):
        x = 30 + k * 116
        tp.rect(x, 214 + b, x + 102, 288 + b, fill=c, outline=TINTA, w=5, r=4)
        for m in range(3):
            tp.line([(x + 26 + m * 26, 218 + b), (x + 26 + m * 26, 284 + b)], 3, TINTA)
        tp.line([(x + 102, 278 + b), (x + 116, 278 + b)], 7, TINTA)
        for dx in (24, 78):
            tp.circle(x + dx, 298, 16, fill=(70, 60, 56), outline=TINTA, w=4)
    tp.rect(262, 176 + b, 330, 288 + b, fill=AC, outline=TINTA, w=5, r=4)
    tp.rect(276, 192 + b, 316, 228 + b, fill=(255, 230, 160), outline=TINTA, w=4)
    tp.rect(252, 164 + b, 340, 180 + b, fill=TINTA, r=4)
    tp.rect(328, 218 + b, 432, 288 + b, fill=(60, 56, 62), outline=TINTA, w=5, r=14)
    tp.poly([(386, 218 + b), (380, 176 + b), (416, 176 + b), (410, 218 + b)], fill=(60, 56, 62), outline=TINTA, w=5)
    tp.poly([(430, 288 + b), (458, 306), (430, 306)], fill=AC, outline=TINTA, w=4)
    for dx, r in ((296, 20), (354, 20), (404, 20)):
        tp.circle(dx, 294, r, fill=(150, 60, 40), outline=TINTA, w=5)
        q = t * 8
        tp.line([(dx - r * 0.7 * math.cos(q), 294 - r * 0.7 * math.sin(q)), (dx + r * 0.7 * math.cos(q), 294 + r * 0.7 * math.sin(q))], 4, TINTA)
    for j in range(5):
        u = (t * 0.4 + j / 5) % 1
        P.nota(tp, 398 - 300 * u, 164 - 30 * math.sin(u * 2.2) + 6 * math.sin(t * 4 + j), 0.55 + 0.35 * u, P.lerp3(AC, CARD, max(0, u - 0.55) * 2))
""",size=62,sfx="magia",tit="Limpiaba la casa… y la leyenda era ella 🚂🎸",alts=("La escribió de nena y ganó un Grammy a los 90","La zurda que tocaba al revés"),
 desc="Elizabeth Cotten trabajaba en la casa de los Seeger, una familia de músicos, cuando la descubrieron tocando. Era zurda y tocaba una guitarra común al revés. Había compuesto Freight Train de chica, y ganó un Grammy con más de 90 años.",q="¿Conocías su historia?",tags="#guitarra #elizabethcotten #folk #historiadelamusica #curiosidadesdeguitarra")

v(295,"Las cincuenta afinaciones de Joni Mitchell","verde","folk",
 "¡Usó más de cincuenta afinaciones, porque su mano no podía! De chica, Joni Mitchell tuvo polio, y la mano izquierda le quedó débil. Entonces cambió la afinación de la guitarra, para armar los acordes con menos dedos. ¡Y le salieron unos que nadie había usado! ¿Qué te cuesta a vos?",
 ["USÓ MÁS DE 50","AFINACIONES POR","SU MANO"],"chica","podia","¡NO PODÍA!",
 [(None,93),("chica",101),("salieron",121)],[(None,"señala"),("podia","susto"),("chica","explica"),("Entonces","explica"),("salieron","festeja"),("Que te","señala")],
 [("chica","Entonces","POLIO A LOS 10:","UNA MANO DÉBIL"),("Entonces","salieron","CAMBIÓ LA AFINACIÓN,","NO LAS GANAS"),("salieron","Que te","ACORDES QUE","NADIE USABA")],
 ("Que te","¿Qué te","cuesta a vos?"),"der","circulo","hojas","""
    A = (("MI", "LA", "RE", "SOL", "SI", "MI"), ("RE", "LA", "RE", "SOL", "LA", "RE"), ("RE", "SOL", "RE", "SOL", "SI", "RE"), ("DO", "SOL", "RE", "FA", "DO", "MI"), ("RE", "LA", "RE", "FA#", "LA", "RE"))
    n = int(t / 1.3) % 5
    u = (t % 1.3) / 1.3
    P.tit(tp, w, "AFINACIÓN %d" % (1 + int(t / 1.3) * 7 % 53), AC)
    tp.poly([(150, 92), (330, 92), (350, 118), (326, 300), (300, 362), (180, 362), (154, 300), (130, 118)], fill=(176, 108, 56), outline=TINTA, w=5)
    base = A[(n - 1) % 5]
    for i in range(6):
        izq = i < 3
        y = (274, 206, 138)[i] if izq else (138, 206, 274)[i - 3]
        s = -1 if izq else 1
        x = 240 + s * 58
        cambia = A[n][i] != base[i] and t > 1.3
        g = (1 - smooth(min(1, u * 2.2))) * 180 if cambia else 0
        tp.line([(240 + s * (12 + 9 * abs(i - 2.5)), 362), (x, y)], 3, (244, 232, 200))
        tp.circle(x, y, 9, fill=(214, 218, 226), outline=TINTA, w=3)
        tp.line([(240 + s * 86, y), (240 + s * 122, y)], 7, TINTA)
        f = P.giro(240 + s * 134, y, 1, g)
        tp.poly([f(-15, -22), f(15, -22), f(20, 0), f(15, 22), f(-15, 22), f(-20, 0)], fill=COLOR if cambia else (236, 236, 240), outline=TINTA, w=4)
        tp.text(240 + s * 192, y, A[n][i] if not cambia or u > 0.2 else "?", "arialblack", 32 if len(A[n][i]) < 3 else 25, AC if cambia else TINTA)
""",size=62,sfx="magia",tit="Usó más de 50 afinaciones… por su mano 🖐️🎸",alts=("Su mano no podía, así que cambió la guitarra","El truco de Joni Mitchell"),
 desc="Joni Mitchell tuvo polio a los 10 años y le quedó débil la mano izquierda. Con afinaciones abiertas podía armar acordes con menos dedos. Llegó a usar más de 50, y con ellas encontró sonidos que nadie tenía.",q="¿Qué te cuesta a vos con la guitarra?",tags="#guitarra #jonimitchell #afinacion #afinacionabierta #curiosidadesdeguitarra")

v(296,"Lo subieron al escenario a escondidas","pizarra","vals",
 "¡Lo subieron al escenario a escondidas, y se quedó con el puesto! Era mil novecientos treinta y nueve. Benny Goodman no quería una guitarra eléctrica, y eligió un tema que él no iba a conocer. Cuentan que Charlie Christian improvisó más de cuarenta minutos. ¿Cuánto durás vos improvisando?",
 ["LO SUBIERON AL","ESCENARIO A","ESCONDIDAS"],"Era","escondidas","¡A ESCONDIDAS!",
 [(None,91),("Goodman",102),("Charlie",89)],[(None,"señala"),("escondidas","susto"),("Era","explica"),("eligio","explica"),("Charlie","festeja"),("Cuanto","señala")],
 [("Benny","eligio","GOODMAN NO QUERÍA","UNA ELÉCTRICA"),("eligio","Cuentan","LE ELIGIÓ UN TEMA","PARA COMPLICARLO"),("Cuentan","Cuanto","CHARLIE CHRISTIAN:","40 MINUTOS DE SOLO")],
 ("Cuanto","¿Cuánto durás","improvisando?"),"izq","persiana","notas","""
    m = 45 * (smooth(max(0, min(1, (t - TT["x"]) / 2.6))) if TT else smooth(min(1, ((t * 0.32) % 1) * 1.2)))
    P.tit(tp, w, "¡Y SEGUÍA!" if m > 1 else "¿LO CONOCERÁ?", AC, m=46 if m > 1 else 40)
    cx, cy, r = 148, 210, 98
    tp.circle(cx, cy, r, fill=(250, 246, 232), outline=AC, w=9)
    a = -math.pi / 2
    b = a + m / 60 * 2 * math.pi
    if m > 0.5:
        tp.poly([(cx, cy)] + [(cx + 78 * math.cos(a + (b - a) * k / 24), cy + 78 * math.sin(a + (b - a) * k / 24)) for k in range(25)], fill=(255, 208, 140))
    for i in range(12):
        q = i * math.pi / 6
        tp.line([(cx + 80 * math.cos(q), cy + 80 * math.sin(q)), (cx + 89 * math.cos(q), cy + 89 * math.sin(q))], 6 if i % 3 == 0 else 3, (40, 50, 46))
    tp.line([(cx, cy), (cx + 78 * math.cos(b), cy + 78 * math.sin(b))], 7, (200, 60, 40))
    tp.circle(cx, cy, 9, fill=(40, 50, 46))
    tp.text(cx, cy + 124, "%d MIN" % int(m), "arialblack", 30, WHITE)
    guitar(tp, 366, 288, 0.31, 14 + 6 * math.sin(t * 5), "acustica")
    pts = [(274 + i * 6, 108 + 20 * math.sin(i * 0.55 + t * 6) * math.sin(i * 0.23 + t * 2)) for i in range(29)]
    tp.line(pts, 7, AC)
    P.notas(tp, t, 270, 330, 260, 170, 3, WHITE, 0.6)
""",size=66,sfx="magia",tit="Lo subieron al escenario a escondidas 🤫🎸",alts=("Un solo de más de 40 minutos","Así entró la guitarra eléctrica al jazz"),
 desc="En agosto de 1939, John Hammond hizo subir a Charlie Christian al escenario sin avisarle a Benny Goodman. Goodman eligió Rose Room, pensando que no lo iba a conocer. Cuentan que tocaron más de 40 minutos, y Christian entró a la banda.",q="¿Cuánto durás vos improvisando?",tags="#guitarra #charliechristian #jazz #improvisacion #curiosidadesdeguitarra",tt={'x': 'improviso'})

v(297,"Un tema en una sola cuerda","azul","rock",
 "¡Un chico le pidió un tema en una sola cuerda! Dick Dale se acordó de una melodía que tocaban sus tíos libaneses, la aceleró al máximo, y salió Misirlou, la de Pulp Fiction. Tocaba tan fuerte que quemó casi cincuenta parlantes, ¡y Fender le armó un equipo nuevo! ¿La ubicás?",
 ["LE PIDIERON UN","TEMA EN UNA","SOLA CUERDA"],"Dick","cuerda","¡UNA SOLA!",
 [(None,92),("tios",123),("fuerte",103)],[(None,"señala"),("cuerda","susto"),("Dick","explica"),("salio","festeja"),("quemo","susto"),("ubicas","señala")],
 [("Dick","salio","UNA MELODÍA ÁRABE","A TODA VELOCIDAD"),("salio","Tocaba tan","MISIRLOU:","LA DE PULP FICTION"),("Tocaba tan","ubicas","QUEMÓ CASI","50 PARLANTES")],
 ("ubicas","¿La","ubicás?"),"der","barrido","luces","""
    P.tit(tp, w, "MISIRLOU", AC)
    x, y = 4 * math.sin(t * 43), 3 * math.sin(t * 57)
    tp.rect(140 + x, 110 + y, 340 + x, 302 + y, fill=(70, 62, 58), outline=TINTA, w=6, r=12)
    tp.rect(152 + x, 122 + y, 328 + x, 290 + y, fill=(206, 190, 150), r=6)
    k = 1 + 0.09 * math.sin(t * 34)
    for dx in (196, 284):
        for dy in (164, 246):
            tp.circle(dx + x, dy + y, 38 * k, fill=(54, 50, 54), outline=TINTA, w=5)
            tp.circle(dx + x, dy + y, 24 * k, outline=(110, 104, 108), w=4)
            tp.circle(dx + x, dy + y, 11 * k, fill=(150, 144, 150))
    for j in range(6):
        u = (t * 0.6 + j / 6) % 1
        s = 1 if j % 2 else -1
        tp.circle(240 + s * (84 + 44 * u), 110 - 22 * u + 4 * math.sin(j + t * 3), 7 + 9 * u, fill=P.lerp3((120, 120, 128), CARD, u))
    P.vibra(tp, 24, 132, 200, 26, t, 6, (226, 70, 50), 60)
    P.vibra(tp, 348, 456, 200, 26, t + 1, 6, (226, 70, 50), 60)
    for j, c in enumerate(((104, 188, 240), (56, 140, 220), (28, 96, 186))):
        yb = 306 + j * 18
        tp.poly([(22, 362)] + [(22 + i * 14.5, yb + 9 * math.sin(i * 0.62 + t * (3 + j) + j * 2)) for i in range(31)] + [(457, 362)], fill=c)
""",size=66,sfx="boom",tit="Le pidieron un tema en una sola cuerda 🌊🎸",alts=("Así nació Misirlou","Quemó casi 50 parlantes"),
 desc="Un chico le preguntó a Dick Dale si podía tocar algo en una sola cuerda. Él se acordó de Misirlou, una melodía tradicional que tocaba su familia libanesa, y la aceleró. Según contó, quemó más de 48 parlantes hasta que Leo Fender le armó un equipo más potente.",q="¿La ubicás?",tags="#guitarra #misirlou #dickdale #surfrock #curiosidadesdeguitarra")
