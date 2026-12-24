v(274,"A su papá lo tragó la tierra","lacre","vals",
 "¡Al papá se lo tragó la tierra, y los hijos terminaron cantando! Coré se había rebelado contra Moisés. Pero la Biblia aclara que sus hijos no murieron. Sus descendientes fueron músicos del templo, y once salmos llevan su nombre. Uno dice: como el ciervo busca el agua. ¿Lo cantaste?",
 ["AL PAPÁ LO TRAGÓ","LA TIERRA Y ELLOS","CANTARON"],"Core","trago","¡LA TIERRA!",
 [(None,94),("musicos",153),("ciervo",133)],[(None,"señala"),("trago","susto"),("Core","explica"),("aclara","explica"),("musicos","festeja"),("ciervo","explica"),("Lo cantaste","señala")],
 [("Core","descendientes","NÚMEROS 26:11:","SUS HIJOS VIVIERON"),("descendientes","ciervo","11 SALMOS LLEVAN","SU NOMBRE"),("ciervo","Lo cantaste","SALMO 42: COMO","EL CIERVO")],
 ("Lo cantaste","¿Lo","cantaste?"),"izq","fundido","hojas","""
    P.tit(tp, w, "LOS HIJOS DE CORÉ", TINTA)
    k = smooth(min(1, (t * 0.3) % 1.7))
    tp.rect(26, 250, 454, 362, fill=(150, 98, 58), r=6)
    tp.rect(26, 250, 454, 266, fill=(120, 150, 70))
    tp.poly([(196, 250), (222, 280), (208, 306), (236, 334), (230, 362), (262, 362), (254, 332), (270, 304), (250, 282), (276, 250)], fill=(50, 26, 20))
    tp.poly([(214, 262), (234, 284), (224, 306), (246, 334), (244, 362), (250, 362), (250, 332), (258, 304), (244, 282), (258, 262)], fill=(236, 120, 40))
    pts = [(240 + 13 * math.sin(q * 0.8 + t * 1.2) * q / 12, 292 - 148 * k * q / 12) for q in range(13)]
    tp.line(pts, 11, (70, 110, 50))
    for q, d in ((4, -1), (6, 1), (8, -1), (10, 1), (12, 0)):
        if k * 12 > q - 1:
            x, y = pts[q]
            z = min(1, k * 12 - q + 1)
            a, b = x + d * 62 * z, y - 16 * z
            if d:
                tp.line([(x, y), (a, b + 10)], 7, (70, 110, 50))
            P.nota(tp, a - 6, b + 4, 0.95 * z, (AC, (230, 150, 40), (60, 130, 170), (150, 80, 160), AC)[(q - 4) // 2])
    for x in (70, 118, 372, 418):
        for d in (-8, 0, 8):
            tp.line([(x + d, 252), (x + d * 1.8 + 3 * math.sin(t * 2 + x), 232)], 4, (120, 150, 70))
""",size=58,tit="Al papá lo tragó la tierra y ellos cantaron 🌱🎶",alts=("Los hijos de Coré y sus once salmos","De la peor historia a la mejor canción"),
 desc="Coré se rebeló contra Moisés y la tierra lo tragó, pero Números 26:11 aclara que sus hijos no murieron. Sus descendientes sirvieron como músicos del templo, y once salmos llevan su nombre, como el 42.",q="¿Lo cantaste?",tags="#biblia #salmos #salmo42 #historiasbiblicas #curiosidadesdeguitarra")

v(275,"El salmo que es un abecedario","azul","lofi",
 "¡Este salmo es un abecedario! El ciento diecinueve tiene ciento setenta y seis versículos. En hebreo, los primeros ocho empiezan todos con la misma letra, los ocho siguientes con la segunda, y así con las veintidós. Muchos creen que ayudaba a memorizarlo. ¿Vos cómo te aprendés una letra?",
 ["ESTE SALMO ES","UN","ABECEDARIO"],"diecinueve","abecedario","¡UN ABECEDARIO!",
 [(None,107),("hebreo",95),("Muchos",99)],[(None,"señala"),("abecedario","susto"),("diecinueve","explica"),("hebreo","explica"),("veintidos","festeja"),("Muchos","explica"),("Vos como","señala")],
 [("diecinueve","siguientes","SALMO 119:","176 VERSÍCULOS"),("siguientes","Muchos","22 LETRAS POR 8:","176"),("Muchos","Vos como","UN TRUCO PARA","LA MEMORIA")],
 ("Vos como","¿Cómo te aprendés","una letra?"),"der","persiana","luces","""
    n = int(t * 3.2) % 26
    P.tit(tp, w, "VERSÍCULO %d" % min(176, 8 * (n + 1)), AC)
    for i in range(22):
        x, y = 424 - (i % 6) * 73.5, 116 + (i // 6) * 66
        if i >= 18:
            x = 424 - (i % 6) * 73.5 - 73.5
        on, ya = i == n, i <= n
        z = 1.16 if on else 1
        tp.rect(x - 29 * z, y - 27 * z, x + 29 * z, y + 27 * z, fill=COLOR if on else ((206, 222, 252) if ya else (240, 243, 250)), outline=TINTA, w=4 if on else 3, r=9)
        tp.text(x, y, "אבגדהוזחטיכלמנסעפצקרשת"[i], "arialblack", 37 * z, TINTA if ya else (176, 186, 206))
""",size=62,tit="Este salmo es un abecedario 🔤📖",alts=("El truco escondido del Salmo 119","22 letras, 176 versículos"),
 desc="El Salmo 119 es un acróstico: tiene 22 estrofas, una por cada letra del alfabeto hebreo, y los ocho versículos de cada estrofa empiezan con esa letra. 22 por 8 da sus 176 versículos.",q="¿Vos cómo te aprendés una letra?",tags="#biblia #salmo119 #salmos #memoria #curiosidadesdeguitarra")

v(276,"El primer coro no fue de personas","violeta","epica",
 "¡El primer coro de la Biblia no fue de personas! En el libro de Job, Dios cuenta que, cuando puso los cimientos de la tierra, cantaban juntas las estrellas del alba. Antes del primer instrumento, y antes del primer cantante, ¡ya había música! ¿Vos mirás las estrellas cuando tocás?",
 ["EL PRIMER CORO","NO FUE DE","PERSONAS"],"libro","personas","¡LAS ESTRELLAS!",
 [(None,113),("cimientos",78),("primer cantante",125)],[(None,"señala"),("personas","susto"),("libro","explica"),("cimientos","explica"),("estrellas","festeja"),("Antes","explica"),("Vos miras","señala")],
 [("libro","estrellas","JOB 38: ANTES","DE TODO"),("estrellas","Antes","CANTABAN LAS","ESTRELLAS DEL ALBA"),("Antes","Vos miras","YA HABÍA","MÚSICA")],
 ("Vos miras","¿Mirás las estrellas","cuando tocás?"),"izq","circulo","luces","""
    P.tit(tp, w, "JOB 38:7", COLOR)
    rnd = random.Random(3)
    for i in range(40):
        a, b = rnd.uniform(26, 454), rnd.uniform(80, 350)
        tp.circle(a, b, 1.4 + 1.2 * abs(math.sin(t * 2 + i)), fill=(226, 216, 255))
    for i, (x, y, r, c) in enumerate(((92, 150, 40, (255, 222, 110)), (212, 122, 32, (255, 190, 220)), (330, 138, 38, (160, 226, 255)), (418, 214, 28, (255, 222, 110)), (62, 258, 28, (190, 240, 170)))):
        y += 5 * math.sin(t * 2.4 + i)
        g = 0.1 * math.sin(t * 1.7 + i)
        pts = [(x + (r if q % 2 == 0 else r * 0.56) * math.sin(q * math.pi / 5 + g), y - (r if q % 2 == 0 else r * 0.56) * math.cos(q * math.pi / 5 + g)) for q in range(10)]
        tp.poly(pts, fill=c, outline=WHITE, w=4)
        m = 2 + 6 * abs(math.sin(t * 5 + i * 0.5)) * r / 36
        for d in (-1, 1):
            tp.arc(x + d * r * 0.22, y - r * 0.08, r * 0.1, 180, 360, 3, (50, 34, 80))
        tp.ellipse(x - 5, y + r * 0.24 - m, x + 5, y + r * 0.24 + m, fill=(130, 40, 80))
    k = smooth(min(1, (t * 0.36) % 1.6))
    x, y, r = 240, 300, 26 + 34 * k
    tp.circle(x, y, r, fill=(60, 140, 220), outline=WHITE, w=4)
    for a, b, p, q in ((-0.4, -0.3, 0.34, 0.26), (0.36, 0.1, 0.3, 0.36), (-0.16, 0.5, 0.26, 0.16)):
        tp.ellipse(x + r * (a - p), y + r * (b - q), x + r * (a + p), y + r * (b + q), fill=(110, 200, 110))
    P.notas(tp, t, 120, 370, 236, 180, 3, COLOR, 0.7)
""",size=60,tit="El primer coro de la Biblia no fue de personas ✨🎶",alts=("Las estrellas que cantaban","Había música antes que músicos"),
 desc="En Job 38:4-7, Dios le pregunta a Job dónde estaba cuando fundaba la tierra, mientras cantaban a coro las estrellas del alba. Es una de las imágenes musicales más lindas de la Biblia.",q="¿Vos mirás las estrellas cuando tocás?",tags="#biblia #job #estrellas #alabanza #curiosidadesdeguitarra")

v(277,"La madera que no se vio nunca más","naranja","milonga",
 "¡Hicieron arpas con una madera que nunca más se vio! La trajeron en barco desde Ofir, para el templo de Jerusalén. Con ella hicieron barandas, arpas y liras para los cantores. Y la Biblia avisa que madera así no volvió a llegar jamás. ¿Vos sabés de qué madera es tu guitarra?",
 ["UNA MADERA QUE","NO SE VIO","NUNCA MÁS"],"barco","nunca","¡NUNCA MÁS!",
 [(None,80),("barco",131),("templo",153)],[(None,"señala"),("nunca","susto"),("Ofir","explica"),("arpas y","festeja"),("avisa","susto"),("sabes","señala")],
 [("barco","arpas y","LLEGÓ EN BARCO","DESDE OFIR"),("arpas y","avisa","ARPAS Y LIRAS PARA","LOS CANTORES"),("avisa","sabes","1 REYES 10:12:","NO HUBO MÁS")],
 ("sabes","¿De qué madera","es tu guitarra?"),"der","barrido","hojas","""
    P.tit(tp, w, "1 REYES 10:12", AC)
    k = P.paso(t, TT, "x", dur=0.7)
    x, y = 142, 226
    r = 86
    tp.poly([(x, y - r), (x + 150 * (1 - k) + 20, y - r + 12), (x + 150 * (1 - k) + 20, y + r - 12), (x, y + r)], fill=(120, 66, 38), outline=TINTA, w=5)
    tp.circle(x, y, r, fill=(226, 160, 96), outline=TINTA, w=6)
    for i in range(6):
        q = 74 - i * 13
        tp.circle(x + 2 * math.sin(i), y + 2 * math.cos(i * 2), q, outline=(178, 104, 56), w=4)
    tp.line([(x + 6, y + 4), (x + 58, y - 36)], 4, (150, 84, 44))
    tp.line([(x - 4, y + 6), (x - 48, y + 40)], 4, (150, 84, 44))
    f = P.giro(362, 226, 0.92 * k + 0.02, 0)
    if k > 0.05:
        cu = [f(60 - 118 * q / 14 + 0, -118 + 34 * math.sin(math.pi * q / 14) - 18 * (q / 14)) for q in range(15)]
        for i in range(9):
            a = -46 + i * 12
            top = -118 + 34 * math.sin(math.pi * (60 - a) / 118) - 18 * ((60 - a) / 118)
            tp.line([f(a, top), f(a, 100 - (a + 58) * 1.02)], 3, (250, 214, 120) if (i + int(t * 6)) % 4 else WHITE)
        tp.line(cu, 15 * k, (166, 84, 42))
        tp.line([f(-58, -136), f(-58, 112)], 15 * k, (166, 84, 42))
        tp.line([f(-58, 112), f(60, -112)], 20 * k, (196, 108, 56))
        P.notas(tp, t, 330, 440, 200, 90, 3, AC, 0.6 * k)
    tp.text(142, 344, "MADERA DE OFIR", "arialblack", 22, TINTA)
""",size=60,tit="La madera que no se vio nunca más 🪵🎶",alts=("Las arpas de madera de Ofir","El mejor luthier de la Biblia"),
 desc="En 1 Reyes 10:11-12, en tiempos de Salomón, los barcos de Hiram trajeron de Ofir una madera con la que hicieron arpas y liras para los cantores. El texto dice que nunca más se vio madera así.",q="¿Vos sabés de qué madera es tu guitarra?",tags="#biblia #luthier #maderas #arpa #curiosidadesdeguitarra",tt={'x': 'arpas y'})

v(278,"Le cantaron a un pozo","turquesa","folk",
 "¡Le cantaron a un pozo! El pueblo de Israel cruzaba el desierto, y Dios les prometió agua. Entonces, mientras cavaban, cantaban todos juntos: ¡sube, oh pozo! Era una canción de trabajo, de esas que se cantan para hacer fuerza. Está en Números veintiuno. ¿Qué tema te da fuerza a vos?",
 ["LE CANTARON","A UN POZO","Y SALIÓ AGUA"],"pueblo","pozo","¡SUBE, POZO!",
 [(None,123),("cavaban",94),("trabajo",110)],[(None,"señala"),("pozo","susto"),("pueblo","explica"),("cavaban","festeja"),("trabajo","explica"),("Que tema","señala")],
 [("pueblo","cavaban","EN MEDIO","DEL DESIERTO"),("cavaban","trabajo","CAVABAN","Y CANTABAN"),("trabajo","Que tema","NÚMEROS 21:17","¡SUBE, OH POZO!")],
 ("Que tema","¿Qué tema te","da fuerza?"),"izq","persiana","luces","""
    P.tit(tp, w, "¡SUBE, OH POZO!", AC, m=38)
    a = abs(math.sin(t * 2.3))
    ag = (70, 170, 230)
    for i in range(7):
        q = -1 + i / 3
        h_ = (96 - 40 * abs(q)) * (0.55 + 0.45 * a)
        pts = [(246 + q * 74 * v_ / 8, 236 - h_ * math.sin(math.pi * min(1, v_ / 6))) for v_ in range(9)]
        tp.line(pts, 11, ag)
    tp.ellipse(166, 214, 326, 262, fill=(40, 110, 170), outline=TINTA, w=5)
    tp.ellipse(180, 220, 312, 250, fill=ag)
    tp.poly([(166, 238), (326, 238), (316, 340), (176, 340)], fill=(196, 176, 150), outline=TINTA, w=5)
    for j in range(4):
        for i in range(4):
            x = 178 + i * 38 + (j % 2) * 16
            if x + 30 < 318:
                tp.rect(x, 254 + j * 21, x + 32, 270 + j * 21, outline=(140, 118, 92), w=3, r=4)
    for s, x, c in ((-1, 92, (226, 100, 70)), (1, 400, (120, 90, 180))):
        b = 40 * max(0, math.sin(t * 4.6))
        P.monigote(tp, x, 350, 0.95, c, pelo=(40, 26, 20), piel=(206, 150, 110), brazos=(70 + b, 70 + b), boca=0.6 * abs(math.sin(t * 5)))
        f = P.giro(x - s * 38, 268 - b * 0.7, 1, -s * (30 + b))
        tp.line([f(0, 44), f(0, -34)], 7, (120, 78, 46))
        tp.poly([f(-13, -30), f(13, -30), f(10, -58), f(0, -66), f(-10, -58)], fill=(150, 156, 168), outline=TINTA, w=3)
    P.notas(tp, t, 60, 430, 190, 90, 4, COLOR, 0.7)
""",size=62,tit="Le cantaron a un pozo… y salió agua 💧🎶",alts=("La canción de trabajo de la Biblia","¡Sube, oh pozo!"),
 desc="En Números 21:16-18, camino a la tierra prometida, Dios le dice a Moisés que junte al pueblo para darles agua. Entonces Israel le canta al pozo: ¡Sube, oh pozo; a él cantad!",q="¿Qué tema te da fuerza a vos?",tags="#biblia #alabanza #historiasbiblicas #canciones #curiosidadesdeguitarra")

v(279,"Un consejo de guitarra en la Biblia","rojo","rock",
 "¡La Biblia tiene un consejo para guitarristas! Pablo escribió que, si la trompeta da un sonido que no se entiende, nadie se prepara para la batalla. Y dice lo mismo de la flauta y del arpa: si no se distinguen las notas, nadie sabe qué tocás. ¡Tocá claro! ¿Se entiende tu rasgueo?",
 ["LA BIBLIA TIENE UN","CONSEJO PARA","GUITARRISTAS"],"Pablo","guitarristas","¡TOCÁ CLARO!",
 [(None,129),("batalla",124),("claro",87)],[(None,"señala"),("guitarristas","susto"),("Pablo","explica"),("batalla","susto"),("distinguen","explica"),("Toca claro","festeja"),("Se entiende tu","señala")],
 [("Pablo","dice lo","SI LA TROMPETA","NO SE ENTIENDE…"),("dice lo","nadie sabe","LO MISMO CON LA","FLAUTA Y EL ARPA"),("nadie sabe","Se entiende tu","1 CORINTIOS","14:7-8")],
 ("Se entiende tu","¿Se entiende","tu rasgueo?"),"izq","fundido","luces","""
    k = P.paso(t, TT, "x")
    bien = k >= 0.5
    P.tit(tp, w, "¡A TOCAR CLARO!" if bien else "¿QUÉ DIJO?", AC if bien else (130, 110, 110), m=40)
    P.trompeta(tp, 134, 158, 0.80, (240, 186, 70), TINTA, -6 + 3 * math.sin(t * 9))
    x0 = 218
    if bien:
        P.onda(tp, x0, 446, 150, 26, t, AC, 8, 0.05)
    else:
        rnd = random.Random(int(t * 7))
        tp.line([(x0 + i * 7, 150 + rnd.uniform(-34, 34)) for i in range(33)], 6, (150, 130, 130))
    for i, x in enumerate((96, 240, 384)):
        b = 9 * abs(math.sin(t * 6)) if bien else 0
        g = 0 if bien else 5 * math.sin(t * 2 + i * 2)
        P.monigote(tp, x + g, 350 - b, 0.92, ((90, 120, 190), (200, 90, 70), (90, 150, 100))[i], pelo=((40, 26, 20), (90, 58, 34), (24, 18, 16))[i], brazos=(150, 150) if bien else (28, 104), boca=0.6 if bien else 0.1)
        if not bien:
            tp.text(x + 44, 232 + 5 * math.sin(t * 4 + i), "?", "arialblack", 40, AC)
""",size=56,tit="La Biblia tiene un consejo para guitarristas 🎺🎸",alts=("Tocá claro: lo dice Pablo","Si no se distinguen las notas…"),
 desc="En 1 Corintios 14:7-8, Pablo usa la música como ejemplo: si la flauta o el arpa no dan notas distinguibles, nadie sabe qué se toca, y si la trompeta suena confusa, nadie se prepara para la batalla.",q="¿Se entiende tu rasgueo?",tags="#biblia #guitarra #ritmo #aprenderguitarra #curiosidadesdeguitarra",tt={'x': 'Toca claro'})

v(280,"Lo escuchaban como a un cantante","verde","bossa",
 "¡Les encantaba escucharlo, y no le hacían ni caso! Dios le dijo a Ezequiel que, para la gente, él era como un cantante de canciones de amor: linda voz, y toca bien. Oían sus palabras, pero no cambiaban nada. ¿Te pasó con alguna letra, que recién años después la entendiste?",
 ["LES ENCANTABA","Y NO LE HACÍAN","NI CASO"],"Ezequiel","ni caso","¡NI CASO!",
 [(None,150),("cantante",91),("Te paso",99)],[(None,"señala"),("ni caso","susto"),("Ezequiel","explica"),("cantante","festeja"),("Oian","explica"),("Te paso","señala")],
 [("Ezequiel","linda","EZEQUIEL 33:32:","COMO UN CANTANTE"),("linda","Oian","LINDA VOZ,","Y TOCA BIEN"),("Oian","Te paso","OÍAN, PERO NO","CAMBIABAN NADA")],
 ("Te paso","¿Qué letra entendiste","años después?"),"der","persiana","notas","""
    P.tit(tp, w, "ENTRA Y SALE", AC)
    x, y = 240, 222
    m = 4 * math.sin(t * 2)
    tp.rect(x - 28, y + 74, x + 28, y + 124, fill=(236, 188, 150), outline=TINTA, w=5)
    tp.rect(x - 86, y + 110, x + 86, y + 150, fill=(60, 140, 90), outline=TINTA, w=5, r=20)
    for s in (-1, 1):
        tp.circle(x + s * 92, y + 8, 24, fill=(236, 188, 150), outline=TINTA, w=5)
        tp.arc(x + s * 92, y + 8, 12, 60 if s < 0 else -120, 300 if s < 0 else 120, 4, (180, 120, 90))
    tp.ellipse(x - 90, y - 92, x + 90, y + 98, fill=(236, 188, 150), outline=TINTA, w=6)
    tp.poly([(x - 90, y - 20), (x - 84, y - 68), (x - 40, y - 104), (x + 30, y - 106), (x + 82, y - 70), (x + 90, y - 20), (x + 62, y - 52), (x - 56, y - 54)], fill=(74, 46, 30), outline=TINTA, w=5)
    for d in (-1, 1):
        tp.arc(x + d * 32, y + 4, 13, 190, 350, 6, TINTA)
        tp.circle(x + d * 56, y + 34, 10, fill=(250, 160, 140))
    tp.arc(x, y + 34, 24, 15, 165, 6, TINTA)
    for i in range(5):
        u = (t * 0.32 + i / 5) % 1
        a = 24 + 432 * u
        if abs(a - 240) > 104:
            P.nota(tp, a - 6, y + 14 + 12 * math.sin(u * 14 + i), 0.86, (AC, COLOR, (240, 160, 40))[i % 3])
""",size=58,tit="Les encantaba… y no le hacían ni caso 🎤🙃",alts=("Ezequiel, el cantante que nadie obedecía","La letra que entendiste años después"),
 desc="En Ezequiel 33:32, Dios le dice al profeta que para el pueblo él es como un cantor de amores, de hermosa voz y que toca bien: oyen sus palabras, pero no las ponen en práctica.",q="¿Qué letra entendiste recién años después?",tags="#biblia #ezequiel #letras #canciones #curiosidadesdeguitarra")

v(281,"La canción que nadie puede aprender","oro","epica",
 "¡Hay una canción que casi nadie puede aprender! Está en Apocalipsis catorce. Se escucha como un trueno, y como muchos arpistas a la vez. Es un canto nuevo, y dice que solo lo podían aprender ciento cuarenta y cuatro mil. ¿Cuál es la canción que más te costó a vos?",
 ["LA CANCIÓN QUE","NADIE PUEDE","APRENDER"],"Apocalipsis","aprender","¡IMPOSIBLE!",
 [(None,108),("trueno",163),("nuevo",95)],[(None,"señala"),("aprender","susto"),("Apocalipsis","explica"),("trueno","susto"),("nuevo","festeja"),("Cual es","señala")],
 [("Apocalipsis","nuevo","APOCALIPSIS 14:","COMO UN TRUENO"),("nuevo","solo lo","UN CANTO","NUEVO"),("solo lo","Cual es","SOLO LO PODÍAN","APRENDER 144.000")],
 ("Cual es","¿Qué canción te","costó más?"),"izq","circulo","luces","""
    P.tit(tp, w, "CANTO NUEVO", COLOR)
    P.rayos(tp, 240, 224, 120, 134, 22, (150, 116, 50), t * 0.6, 5)
    f = P.giro(168, 214, 1, -6 + 1.5 * math.sin(t * 2))
    tp.poly([f(-104, -108), f(104, -108), f(104, 112), f(-104, 112)], fill=(250, 240, 212), outline=(120, 84, 34), w=5)
    for j in range(3):
        for i in range(5):
            tp.line([f(-86, -80 + j * 64 + i * 8), f(86, -80 + j * 64 + i * 8)], 2, (150, 124, 84))
        for i in range(5):
            a = -66 + i * 34
            b = -64 + j * 64 + 14 * math.sin(i * 1.9 + j * 2.3)
            tp.circle(*f(a, b), 7, fill=(70, 46, 24))
            tp.line([f(a + 6, b), f(a + 6, b - 27)], 3, (70, 46, 24))
    s = 6 * math.sin(t * 26) * max(0, math.sin(t * 2.2))
    x, y = 344 + s, 236
    tp.arc(x, y - 44, 42, 180, 360, 17, (190, 196, 208))
    for d in (-42, 42):
        tp.line([(x + d, y - 44), (x + d, y - 8)], 17, (190, 196, 208))
    tp.rect(x - 70, y - 16, x + 70, y + 98, fill=(240, 184, 60), outline=(120, 84, 24), w=6, r=14)
    tp.circle(x, y + 28, 17, fill=(70, 46, 24))
    tp.poly([(x - 9, y + 34), (x + 9, y + 34), (x + 14, y + 74), (x - 14, y + 74)], fill=(70, 46, 24))
""",size=56,tit="La canción que casi nadie puede aprender 🔒🎶",alts=("El canto nuevo del Apocalipsis","Solo 144.000 la podían aprender"),
 desc="En Apocalipsis 14:2-3 se escucha una voz como estruendo de muchas aguas y como arpistas tocando sus arpas. Cantan un cántico nuevo que nadie podía aprender sino los 144.000.",q="¿Cuál es la canción que más te costó a vos?",tags="#biblia #apocalipsis #adoracion #canciones #curiosidadesdeguitarra")

v(282,"Wonderwall con dos dedos quietos","lima","pop",
 "¡Wonderwall se toca con dos dedos que no se mueven! Dejá el anular y el meñique clavados en el tercer traste, en las dos cuerdas finitas. Los otros dos hacen los cambios: Mi menor siete, Sol, Re sus cuatro y La siete sus cuatro. ¡Ya suena a Oasis! ¿Te sale?",
 ["WONDERWALL CON","DOS DEDOS","QUIETOS"],"Deja","mueven","¡CLAVADOS!",
 [(None,86),("Los otros",102),("Oasis",123)],[(None,"señala"),("mueven","susto"),("Deja","explica"),("Los otros","explica"),("Oasis","festeja"),("sale","señala")],
 [("Deja","Los otros","ANULAR Y MEÑIQUE:","NO SE LEVANTAN"),("Los otros","Ya suena","SOLO SE MUEVEN","ÍNDICE Y MAYOR"),("Ya suena","sale","CON CAPO EN EL 2","SUENA IGUAL")],
 ("sale","¿Te","sale?"),"der","barrido","notas","""
    ac = (("Mim7", ((5, 2, "1"), (4, 2, "2")), ((6, "O"), (3, "O"))),
          ("SOL", ((6, 3, "2"), (5, 2, "1")), ((4, "O"), (3, "O"))),
          ("REsus4", ((3, 2, "1"),), ((6, "X"), (5, "X"), (4, "O"))),
          ("LA7sus4", ((4, 2, "1"), (3, 2, "2")), ((6, "X"), (5, "O"))))
    i = P.fase(t, TT, ("b", "c", "d"), 1.1) if not TT or t < TT["e"] else int((t - TT["e"]) * 1.2) % 4
    u = (t * 0.9) % 1
    n, mov, arr = ac[i]
    P.tit(tp, w, n, COLOR)
    P.diagrama(tp, [(s, f, l, (60, 150, 230)) for s, f, l in mov], WHITE, x0=70, y0=128, dx=42, dy=54, arriba=[(s, m, (200, 220, 200)) for s, m in arr])
    for s, l in ((2, "3"), (1, "4")):
        x, y = 70 + (6 - s) * 42, 128 + 2.5 * 54
        z = 1 + 0.14 * max(0, 1 - u * 4)
        tp.circle(x, y, 23 * z, fill=ROJO, outline=WHITE, w=4)
        tp.text(x, y, l, "arialblack", 25, WHITE)
    for j, s in enumerate(("NO SE", "MUEVEN")):
        tp.text(382, 236 + j * 34, s, "arialblack", 25, (255, 120, 110))
    tp.line([(322, 262), (308, 262)], 6, (255, 120, 110))
    tp.poly([(312, 250), (312, 274), (294, 262)], fill=(255, 120, 110))
    for j in range(4):
        tp.circle(338 + j * 30, 150, 11 if j == i else 7, fill=COLOR if j == i else (90, 110, 90))
""",size=64,tit="Wonderwall con dos dedos quietos 🎸🔥",alts=("El truco de los dos dedos clavados","Tocá Oasis hoy mismo"),
 desc="El secreto de Wonderwall: anular y meñique quedan fijos en el tercer traste de la segunda y la primera. Los acordes son Mim7, Sol, REsus4 y LA7sus4, con capo en el segundo traste para que suene como el disco.",q="¿Te sale?",tags="#guitarra #wonderwall #oasis #acordes #curiosidadesdeguitarra",tt={'b': 'Sol', 'c': 'Re sus', 'd': 'La siete', 'e': 'Ya suena'})

v(283,"El dibujo que te dice qué acordes van","cian","lofi",
 "¡Este dibujo te dice qué acordes van juntos! Se llama círculo de quintas. Elegí uno, por ejemplo Do. Sus vecinos, Fa y Sol, son sus mejores amigos: con esos tres ya armás una canción. ¿Te queda alto para cantar? Corré los tres un lugar, y listo. ¿En qué tono cantás vos?",
 ["ESTE DIBUJO DICE","QUÉ ACORDES","VAN JUNTOS"],"llama","juntos","¡AHÍ ESTÁ!",
 [(None,99),("Elegi",120),("Corre",128)],[(None,"señala"),("juntos","festeja"),("llama","explica"),("amigos","festeja"),("Te queda","explica"),("En que","señala")],
 [("llama","amigos","CÍRCULO","DE QUINTAS"),("amigos","Te queda","LOS TRES VECINOS","ARMAN UNA CANCIÓN"),("Te queda","En que","CORRÉ LOS TRES","UN LUGAR")],
 ("En que","¿En qué tono","cantás vos?"),"izq","circulo","luces","""
    no = ("DO", "SOL", "RE", "LA", "MI", "SI", "FA#", "REb", "LAb", "MIb", "SIb", "FA")
    paso = t * 0.7
    i = int(paso)
    u = smooth(min(1, (paso % 1) * 3.4))
    c = (i - 1 + u) if i > 0 else 0
    act = i % 12
    P.tit(tp, w, "%s - %s - %s" % (no[(act - 1) % 12], no[act], no[(act + 1) % 12]), COLOR, m=42)
    x, y, r = 240, 222, 112
    tp.circle(x, y, r + 32, fill=(30, 36, 54), outline=(84, 96, 130), w=4)
    a0, a1 = (c - 1.5) * 30, (c + 1.5) * 30
    pts = [(x + (r + 30) * math.sin(math.radians(a0 + (a1 - a0) * q / 14)), y - (r + 30) * math.cos(math.radians(a0 + (a1 - a0) * q / 14))) for q in range(15)]
    tp.poly([(x, y)] + pts, fill=(34, 92, 120), outline=COLOR, w=5)
    for j, n in enumerate(no):
        a = math.radians(j * 30)
        px, py = x + r * math.sin(a), y - r * math.cos(a)
        cen = j == act
        ve = j in ((act - 1) % 12, (act + 1) % 12)
        tp.circle(px, py, 28 if cen else 23, fill=(255, 190, 70) if cen else (COLOR if ve else (58, 66, 92)), outline=WHITE, w=4 if cen or ve else 2)
        tp.text(px, py, n, "arialblack", (24 if cen else 20) if len(n) < 3 else 17, (24, 28, 42) if cen or ve else WHITE)
    tp.circle(x, y, 40, fill=(24, 28, 42), outline=COLOR, w=4)
    P.nota(tp, x - 8, y + 14, 0.85, COLOR)
""",size=54,tit="Este dibujo te dice qué acordes van juntos 🎡🎸",alts=("El círculo de quintas en 15 segundos","Tres vecinos y ya tenés canción"),
 desc="En el círculo de quintas, cada acorde mayor tiene a los costados a sus dos mejores compañeros: el cuarto y el quinto grado. En Do son Fa y Sol. Para cambiar de tono, corré los tres un lugar.",q="¿En qué tono cantás vos?",tags="#guitarra #circulodequintas #teoriamusical #acordes #curiosidadesdeguitarra")

v(284,"Tu primer tapping","violeta","rock",
 "¡Con un dedo de la mano derecha en el mástil sonás a rockstar! Se llama tapping. Pisá el quinto traste con el índice, golpeá el doce con la derecha, soltá tirando un poquito, y martillá el ocho. Tres notas: doce, cinco, ocho. Lento primero, ¡y después volá! ¿Lo probaste?",
 ["UN DEDO EN EL","MÁSTIL Y SONÁS","A ROCKSTAR"],"llama","rockstar","¡TAPPING!",
 [(None,103),("Pisa",96),("Lento",132)],[(None,"señala"),("rockstar","festeja"),("llama","explica"),("Pisa","explica"),("Tres notas","festeja"),("Lento","explica"),("probaste","señala")],
 [("llama","Tres notas","5 CON EL ÍNDICE,","12 CON LA DERECHA"),("Tres notas","Lento","12 - 5 - 8","Y A REPETIR"),("Lento","probaste","PRIMERO LENTO,","DESPUÉS VOLÁ")],
 ("probaste","¿Lo","probaste?"),"der","persiana","luces","""
    vel = 3.0
    n = int(t * vel)
    u = (t * vel) % 1
    i = n % 3
    P.tit(tp, w, "12 - 5 - 8", COLOR)
    x0, x1, y = 34, 450, 210
    tp.rect(x0, 128, x1, 292, fill=(96, 58, 40), outline=WHITE, w=4, r=6)
    dx = (x1 - x0) / 9
    for f in range(1, 9):
        tp.line([(x0 + f * dx, 131), (x0 + f * dx, 289)], 5, (206, 206, 214))
    for f in (7, 9):
        tp.circle(x0 + (f - 4.5) * dx + 0, 268, 6, fill=(226, 216, 196))
    for f in range(5, 14):
        tp.text(x0 + (f - 4.5) * dx, 314, str(f), "arialblack", 21, COLOR if f in (5, 8, 12) else (140, 120, 170))
    pos = {0: 12, 1: 5, 2: 8}[i]
    px = x0 + (pos - 4.5) * dx
    P.vibra(tp, x0 + 6, x1 - 6, y, 8 * math.exp(-u * 2.2), t, 6, (255, 236, 190))
    for f, c, l in ((5, (60, 150, 230), "1"), (8, (60, 150, 230), "3"), (12, (250, 90, 110), "T")):
        on = f == pos
        q = x0 + (f - 4.5) * dx
        alto = 0 if on or f == 5 else 34 * (1 if (f == 12) else 0.8)
        z = 1.25 if on else 1
        if on:
            tp.circle(q, y, 27 + 22 * u, outline=P.lerp3(c, (96, 58, 40), u), w=5)
        tp.circle(q, y - alto, 21 * z, fill=c if on or f == 5 else tuple(int(v * 0.7) for v in c), outline=WHITE, w=4)
        tp.text(q, y - alto, l, "arialblack", 24 * z, WHITE)
    tp.text(140, 346, "IZQUIERDA", "arialblack", 21, (110, 180, 250))
    tp.text(372, 346, "DERECHA", "arialblack", 21, (255, 130, 145))
""",size=58,tit="Tu primer tapping en 15 segundos 🤘🎸",alts=("12, 5, 8: el truco del rockstar","Un dedo en el mástil y volás"),
 desc="Tapping para empezar, todo en una cuerda: golpeá el traste 12 con la mano derecha, soltá tirando apenas la cuerda para que suene el 5, y martillá el 8. Repetí 12-5-8, lento y parejo.",q="¿Lo probaste?",tags="#guitarra #tapping #guitarraelectrica #aprenderguitarra #curiosidadesdeguitarra")

v(285,"El dedo que no podés levantar","naranja","pop",
 "¡Te apuesto a que no podés levantar este dedo! Apoyá la mano en la mesa, doblá el dedo mayor para adentro, y probá levantar el anular. ¿Viste? Sus tendones están conectados con los del vecino. Por eso el anular cuesta tanto en la guitarra. No sos vos, es tu mano. ¿Te salió?",
 ["TE APUESTO A QUE","NO LEVANTÁS","ESTE DEDO"],"Apoya","levantar","¡PROBÁ AHORA!",
 [(None,114),("tendones",111),("guitarra",86)],[(None,"señala"),("levantar","festeja"),("Apoya","explica"),("Viste","susto"),("tendones","explica"),("No sos","festeja"),("salio","señala")],
 [("Apoya","Viste","DOBLÁ EL MAYOR","Y APOYÁ LA MANO"),("Viste","No sos","LOS TENDONES","ESTÁN CONECTADOS"),("No sos","salio","NO SOS VOS:","ES TU MANO")],
 ("salio","¿Te salió","levantarlo?"),"izq","circulo","luces","""
    orden = (("PULGAR", 0), ("ÍNDICE", 1), ("MEÑIQUE", 4), ("ANULAR", 3))
    i = int(t * 1.05 + 3) % 4
    u = (t * 1.05) % 1
    nom, cual = orden[i]
    mal = cual == 3
    P.tit(tp, w, "ANULAR: ¡NO SUBE!" if mal else nom + ": SUBE", ROJO if mal else (40, 150, 80), m=40)
    tp.rect(24, 300, 456, 362, fill=(196, 140, 90), r=8)
    tp.line([(24, 302), (456, 302)], 7, TINTA)
    pi, so = (240, 192, 152), (206, 150, 112)
    base = ((150, 262), (182, 214), (222, 204), (262, 208), (298, 224))
    pun = ((96, 206), (160, 116), (222, 176), (274, 104), (330, 140))
    f_ = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
    tp.poly([(158, 322), (150, 262), (166, 214), (222, 196), (292, 210), (312, 244), (304, 322)], fill=pi, outline=TINTA, w=5)
    for j in range(5):
        a, b = base[j], pun[j]
        g = 34 if j else 32
        dy = 0
        if j == cual:
            if mal:
                b = (b[0] + 4 * math.sin(t * 46), b[1])
            else:
                dy = -20 * math.sin(math.pi * min(1, u * 1.3))
        b = (b[0], b[1] + dy)
        if j == 2:
            tp.circle(222, 206, 21, fill=so, outline=TINTA, w=5)
            continue
        c = (255, 150, 140) if (j == cual and mal) else ((180, 230, 170) if j == cual else pi)
        tp.line([a, b], g + 9, TINTA)
        tp.line([a, b], g, c)
        e = f_(a, b, 0.96)
        tp.circle(e[0], e[1], g * 0.3, fill=(255, 226, 206))
    tp.poly([(170, 320), (164, 262), (180, 226), (222, 212), (282, 220), (298, 248), (292, 320)], fill=pi)
    tp.circle(222, 214, 18, fill=so, outline=TINTA, w=4)
    x, y = 400, 200
    if mal:
        for s in (-1, 1):
            tp.line([(x - 28, y - s * 28), (x + 28, y + s * 28)], 15, ROJO)
    else:
        tp.line([(x - 32, y + 2), (x - 8, y + 26), (x + 34, y - 28)], 15, (40, 150, 80))
""",size=56,tit="Te apuesto a que no podés levantar este dedo ☝️😅",alts=("Probá esto con la mano en la mesa","Por qué el anular cuesta tanto"),
 desc="Con el dedo mayor doblado, el anular casi no se puede levantar: los tendones que extienden esos dedos están conectados entre sí. Por eso cuesta tanto independizarlo en la guitarra. Con práctica lenta mejora.",q="¿Te salió levantarlo?",tags="#guitarra #manos #tecnica #reto #curiosidadesdeguitarra")
