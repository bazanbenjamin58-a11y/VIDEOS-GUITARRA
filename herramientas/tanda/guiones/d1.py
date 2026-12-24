v(238,"La bendición que cantó el mundo encerrado","turquesa","epica",
 "¡La escribieron en un día, y la cantó el mundo entero! La Bendición salió en febrero de dos mil veinte, y la letra viene de la Biblia: Números seis, el Señor te bendiga y te guarde. Semanas después, con todos encerrados, la grabaron más de cien coros virtuales. ¿La cantaste vos?",
 ["ESCRITA EN UN DÍA","Y CANTADA EN","TODO EL MUNDO"],"La Bendicion","mundo","¡TODO EL MUNDO!",
 [(None,81),("Numeros",123),("encerrados",99)],[(None,"señala"),("mundo","festeja"),("La Bendicion","explica"),("Numeros","explica"),("coros","festeja"),("cantaste","señala")],
 [("La Bendicion","Semanas","LA LETRA SALE DE","NÚMEROS 6"),("Semanas","coros","TODOS","ENCERRADOS"),("coros","cantaste","MÁS DE 100","COROS VIRTUALES")],
 ("cantaste","¿La cantaste","vos?"),"izq","persiana","luces","""
    P.tit(tp, w, "NÚMEROS 6:24-26", AC, m=37)
    pl = ((236, 188, 150), (122, 80, 54), (206, 150, 110), (90, 58, 42), (244, 204, 170), (166, 112, 76))
    pe = ((52, 34, 26), (20, 16, 16), (30, 22, 20), (18, 14, 14), (196, 140, 70), (70, 44, 30))
    ro = ((226, 90, 80), (250, 180, 60), (70, 150, 220), (120, 190, 110), (190, 110, 200), (240, 130, 60))
    fo = ((206, 232, 240), (250, 226, 200), (222, 214, 244), (214, 238, 214), (250, 214, 220), (226, 230, 236))
    n = min(6, 1 + int((t * 0.7 % 1.7) * 7))
    for j in range(6):
        x, y = 122 + (j % 3) * 132, 138 + (j // 3) * 116
        if j >= n:
            tp.rect(x - 60, y - 50, x + 60, y + 50, fill=(60, 84, 92), outline=TINTA, w=4, r=8)
            tp.circle(x, y, 13, fill=(110, 140, 148))
            continue
        tp.rect(x - 60, y - 50, x + 60, y + 50, fill=fo[j], outline=TINTA, w=4, r=8)
        b = 2.5 * math.sin(t * 5 + j)
        tp.poly([(x - 38, y + 47), (x - 32, y + 28 + b), (x - 10, y + 18 + b), (x + 10, y + 18 + b), (x + 32, y + 28 + b), (x + 38, y + 47)], fill=ro[j])
        tp.circle(x, y - 6 + b, 24, fill=pe[j])
        tp.ellipse(x - 19, y - 24 + b, x + 19, y + 19 + b, fill=pl[j])
        for d in (-7, 7):
            tp.arc(x + d, y - 3 + b, 4, 180, 360, 2.5, (30, 24, 24))
        m = 2 + 5 * abs(math.sin(t * 6 + j * 0.4))
        tp.ellipse(x - 6, y + 8 - m + b, x + 6, y + 8 + m + b, fill=(130, 34, 44))
    P.notas(tp, t, 60, 430, 330, 90, 3, AC, 0.6)
    tp.text(250, 338, "EL SEÑOR TE BENDIGA", "arialblack", 27, TINTA)
""",size=58,tit="Escrita en un día y cantada en todo el mundo 🌍🙏",alts=("La Bendición y los 100 coros virtuales","Números 6 en plena cuarentena"),
 desc="The Blessing se escribió el 27 de febrero de 2020 y toma su letra de Números 6:24-26. Con el mundo encerrado, iglesias de todos lados la grabaron en más de cien coros virtuales.",q="¿La cantaste vos?",tags="#theblessing #labendicion #musicacristiana #biblia #curiosidadesdeguitarra")

v(239,"Escribió Bésame Mucho sin haber besado","rojo","bossa",
 "¡Escribió Bésame Mucho sin haber dado un solo beso! Consuelo Velázquez era una adolescente mexicana que estudiaba piano. Se imaginó cómo sería, y le salió uno de los boleros más cantados del mundo. A veces no hace falta vivirlo: alcanza con imaginarlo. ¿Cuál es tu bolero favorito?",
 ["ESCRIBIÓ","BÉSAME MUCHO","SIN HABER BESADO"],"Consuelo","solo beso","¡NI UN BESO!",
 [(None,116),("Consuelo",90),("imaginarlo",91)],[(None,"señala"),("solo beso","susto"),("Consuelo","explica"),("salio","festeja"),("A veces","explica"),("favorito","señala")],
 [("Consuelo","salio","CONSUELO VELÁZQUEZ,","MÉXICO"),("salio","A veces","UN BOLERO QUE","CANTÓ EL MUNDO"),("A veces","Cual es","ALCANZA CON","IMAGINARLO")],
 ("Cual es","¿Tu bolero","favorito?"),"der","circulo","notas","""
    P.tit(tp, w, "BESOS DADOS: 0", AC, m=39)
    z = 1.05 + 0.07 * math.sin(t * 5)
    f = P.giro(246, 176, z, 4 * math.sin(t * 2))
    ab = 5 + 5 * math.sin(t * 5)
    tp.poly([f(-84, 0), f(84, 0), f(40, 26), f(-40, 26)], fill=(110, 20, 34))
    tp.poly([f(-86, 0), f(-46, -32), f(-16, -40), f(0, -28), f(16, -40), f(46, -32), f(86, 0), f(36, -8), f(0, -2 - ab / 2), f(-36, -8)], fill=(222, 40, 66), outline=TINTA, w=4)
    tp.poly([f(-86, 0), f(-36, 10 + ab), f(0, 14 + ab), f(36, 10 + ab), f(86, 0), f(50, 36 + ab), f(0, 50 + ab), f(-50, 36 + ab)], fill=(222, 40, 66), outline=TINTA, w=4)
    tp.line([f(-34, 30 + ab), f(-8, 36 + ab)], 7, (255, 150, 165))
    for j in range(6):
        u = (t * 0.4 + j / 6) % 1
        s_ = 17 * min(1, u * 4, (1 - u) * 4)
        if s_ > 2:
            P.corazon(tp, 74 + j * 70 + 12 * math.sin(u * 8 + j), 290 - 190 * u, s_, (235, 80, 110) if j % 2 else (255, 150, 170))
    P.teclado(tp, 60, 280, 440, 358, 11, [int(t * 3) % 11, (int(t * 3) + 2) % 11, (int(t * 3) + 4) % 11], (255, 170, 180))
""",size=60,tit="Escribió Bésame Mucho sin haber besado 💋🎹",alts=("La adolescente detrás del bolero más famoso","Bésame Mucho: ni un beso"),
 desc="Consuelo Velázquez, pianista mexicana, compuso Bésame Mucho siendo adolescente. Ella misma contaba que todavía no la habían besado: se lo imaginó.",q="¿Cuál es tu bolero favorito?",tags="#guitarra #besamemucho #bolero #musicamexicana #curiosidadesdeguitarra")

v(240,"Cantaba La Bamba y no hablaba español","naranja","rock",
 "¡Cantó La Bamba, y no sabía hablar español! Ritchie Valens nació en California. Se aprendió la letra de memoria, sonido por sonido, con la ayuda de su tía. Tenía diecisiete años, y la puso en el lado B de un disco. ¡Hoy la canta todo el mundo! ¿Vos la sabés tocar?",
 ["CANTÓ LA BAMBA","Y NO SABÍA","ESPAÑOL"],"Ritchie","espanol","¡NO SABÍA!",
 [(None,116),("California",92),("disco",83)],[(None,"señala"),("espanol","susto"),("Ritchie","explica"),("memoria","explica"),("Hoy","festeja"),("sabes","señala")],
 [("Ritchie","diecisiete","LA APRENDIÓ","SONIDO POR SONIDO"),("diecisiete","Hoy","TENÍA 17 AÑOS","Y FUE EL LADO B"),("Hoy","sabes","LA CANTA","TODO EL MUNDO")],
 ("sabes","¿Vos la","sabés tocar?"),"izq","barrido","luces","""
    P.tit(tp, w, "SONIDO POR SONIDO", AC)
    i = int(t * 2.4) % 4
    u = (t * 2.4) % 1
    xs = (94, 194, 312, 410)
    for j, s in enumerate(("LA", "BAM", "BA", "…")):
        on = i == j
        a = (34, 52, 34, 28)[j]
        tp.rect(xs[j] - a - 6, 142, xs[j] + a + 6, 198, fill=AC if on else (250, 226, 200), outline=TINTA, w=4, r=12)
        tp.text(xs[j], 169, s, "arialblack", 34, WHITE if on else TINTA)
    x = xs[i] + (xs[(i + 1) % 4] - xs[i]) * (u if i < 3 else 0)
    tp.circle(x, 124 - 34 * abs(math.sin(math.pi * u)), 13, fill=(226, 50, 50), outline=TINTA, w=3)
    P.disco(tp, 132, 286, 70, (255, 200, 70), t, 0.75)
    tp.text(132, 286, "B", "arialblack", 26, TINTA)
    guitar(tp, 272, 296, 0.36, 82 + 4 * math.sin(t * 5), "electrica")
    P.notas(tp, t, 226, 440, 262, 210, 3, AC, 0.7)
""",size=60,tit="Cantó La Bamba y no sabía español 😅🎸",alts=("Ritchie Valens y la letra aprendida de oído","17 años y un lado B inmortal"),
 desc="Ritchie Valens creció en California hablando inglés. Para grabar La Bamba, en 1958, aprendió la letra por fonética con ayuda de su tía. Salió como lado B de Donna.",q="¿Vos la sabés tocar?",tags="#guitarra #labamba #ritchievalens #rockandroll #curiosidadesdeguitarra")

v(241,"Dos Oscar y no lee música","oro","milonga",
 "¡Ganó dos Oscar, y no sabe leer música! Gustavo Santaolalla, argentino, compone todo de oído. Con una guitarra y un ronroco, que es como un charango grande, hizo la música de Secreto en la Montaña y de Babel. ¡Dos años seguidos, dos estatuillas! ¿Vos leés música, o tocás de oído?",
 ["GANÓ DOS OSCAR","Y NO SABE","LEER MÚSICA"],"Gustavo","leer musica","¡DE OÍDO!",
 [(None,104),("ronroco",79),("seguidos",91)],[(None,"señala"),("leer musica","susto"),("Gustavo","explica"),("ronroco","explica"),("seguidos","festeja"),("Vos","señala")],
 [("Gustavo","ronroco","GUSTAVO","SANTAOLALLA"),("ronroco","seguidos","GUITARRA","Y RONROCO"),("seguidos","Vos","DOS AÑOS SEGUIDOS,","DOS ESTATUILLAS")],
 ("Vos","¿Leés música o","tocás de oído?"),"der","fundido","luces","""
    P.tit(tp, w, "TODO DE OÍDO", COLOR)
    for j, (x, a) in enumerate(((92, "2006"), (388, "2007"))):
        g = 0.5 + 0.5 * math.sin(t * 3 + j * 3)
        P.rayos(tp, x, 178, 74, 90 + 8 * g, 12, (255, 224, 140), t * (1 if j else -1), 5)
        oro, osc = (246, 200, 80), (190, 138, 36)
        tp.circle(x, 120, 16, fill=oro, outline=osc, w=3)
        tp.poly([(x - 26, 142), (x + 26, 142), (x + 19, 192), (x + 12, 248), (x - 12, 248), (x - 19, 192)], fill=oro, outline=osc, w=4)
        tp.line([(x, 164), (x, 244)], 5, osc)
        tp.line([(x - 18, 166), (x + 18, 166)], 5, osc)
        tp.rect(x - 34, 248, x + 34, 262, fill=osc, r=4)
        tp.rect(x - 38, 262, x + 38, 296, fill=(60, 48, 34), outline=osc, w=3, r=4)
        tp.text(x, 279, a, "arialblack", 21, COLOR)
    f = P.giro(240, 214, 1, 10 + 4 * math.sin(t * 4))
    tp.poly([f(-8, -30), f(-8, -88), f(8, -88), f(8, -30)], fill=(96, 58, 34), outline=WHITE, w=3)
    tp.poly([f(-17, -86), f(-15, -132), f(15, -132), f(17, -86)], fill=(130, 80, 44), outline=WHITE, w=3)
    pts = [f((44 + 9 * math.cos(2 * a)) * math.sin(a) * (0.82 if math.cos(a) > 0 else 1), 18 - 52 * math.cos(a)) for a in [i * math.pi / 18 for i in range(37)]]
    tp.poly(pts, fill=(206, 134, 66), outline=WHITE, w=4)
    tp.circle(*f(0, 4), 13, fill=(46, 28, 18))
    for d in (-8, -3, 3, 8):
        tp.line([f(d, -126), f(d, 50)], 1.5, (240, 236, 220))
    for x in range(8):
        a = 22 + (x * 62 + t * 40) % 496 - 30
        if 22 < a < 420:
            tp.rect(a, 314, a + 40, 350, fill=(190, 170, 130), r=4)
    for y in (308, 356):
        tp.line([(22, y), (458, y)], 6, (90, 76, 50))
""",size=60,tit="Ganó dos Oscar y no sabe leer música 🏆👂",alts=("Santaolalla compone todo de oído","El argentino de los dos Oscar"),
 desc="Gustavo Santaolalla ganó el Oscar dos años seguidos, por Secreto en la Montaña (2006) y Babel (2007). No lee partituras: compone de oído, con guitarra y ronroco.",q="¿Vos leés música, o tocás de oído?",tags="#guitarra #santaolalla #ronroco #musicaargentina #curiosidadesdeguitarra")

v(242,"De la calle a París con un cavaquinho","azul","bossa",
 "¡A los diez años vivía en la calle, y terminó de estrella en París! Oscar Alemán, chaqueño, quedó huérfano en Brasil. Juntó monedas hasta comprarse un cavaquinho, y aprendió solo. Años después era el guitarrista de Josephine Baker. ¿Qué excusa nos queda a nosotros?",
 ["DE VIVIR EN LA","CALLE, A ESTRELLA","EN PARÍS"],"Oscar","calle","¡EN PARÍS!",
 [(None,98),("Brasil",133),("Josephine",91)],[(None,"señala"),("Paris","susto"),("Oscar","explica"),("monedas","explica"),("Josephine","festeja"),("excusa","señala")],
 [("Oscar","monedas","OSCAR ALEMÁN,","DEL CHACO"),("monedas","Josephine","JUNTÓ MONEDAS","Y APRENDIÓ SOLO"),("Josephine","excusa","GUITARRISTA DE","JOSEPHINE BAKER")],
 ("excusa","¿Qué excusa","nos queda?"),"izq","barrido","notas","""
    P.tit(tp, w, "OSCAR ALEMÁN", AC)
    P0, P1, P2 = (74, 318), (196, 262), (404, 214)
    k = (t * 0.34) % 1.25
    cam = []
    for i in range(41):
        u = i / 40
        if u < 0.4:
            q = u / 0.4
            a, b, c = P0, (128, 246), P1
        else:
            q = (u - 0.4) / 0.6
            a, b, c = P1, (300, 118), P2
        cam.append(tuple((1 - q) ** 2 * a[d] + 2 * q * (1 - q) * b[d] + q * q * c[d] for d in (0, 1)))
    for i in range(0, 40, 2):
        tp.line([cam[i], cam[i + 1]], 7, COLOR if i / 40 < k else (190, 204, 228))
    tp.poly([(404, 96), (412, 150), (440, 246), (420, 246), (408, 190), (400, 190), (388, 246), (368, 246), (396, 150)], fill=(90, 110, 150), outline=TINTA, w=4)
    tp.line([(388, 170), (420, 170)], 7, TINTA)
    tp.line([(378, 206), (430, 206)], 7, TINTA)
    for (x, y), s, dy in ((P0, "CHACO", 28), (P1, "SANTOS", 28), ((404, 246), "PARÍS", 28)):
        tp.circle(x, y, 11, fill=ROJO, outline=WHITE, w=3)
        tp.text(x, y + dy, s, "arialblack", 23, TINTA)
    x, y = cam[min(40, int(40 * min(1, k)))]
    guitar(tp, x, y - 6 + 3 * math.sin(t * 9), 0.17, 18 + 8 * math.sin(t * 5), "criolla")
    for j in range(4):
        u = (t * 0.7 + j / 4) % 1
        c = abs(math.cos(t * 7 + j))
        a, b = 92 + j * 30, 92 + 74 * u
        if u < 0.9:
            tp.ellipse(a - 13 * c - 2, b - 13, a + 13 * c + 2, b + 13, fill=(255, 205, 70), outline=(170, 116, 20), w=3)
""",size=60,tit="De vivir en la calle a estrella en París 🗼🎸",alts=("La historia de Oscar Alemán","El chaqueño que conquistó París"),
 desc="Oscar Alemán nació en el Chaco, quedó huérfano a los 10 años en Santos, Brasil, y juntó monedas para su cavaquinho. En los años 30 era el guitarrista de la orquesta de Josephine Baker en París.",q="¿Qué excusa nos queda a nosotros?",tags="#guitarra #oscaraleman #jazz #musicaargentina #curiosidadesdeguitarra")

v(243,"El guitarrista del nombre al revés","verde","milonga",
 "¡Tocaba Bach vestido de cacique y con plumas! Agustín Barrios, paraguayo, salía al escenario con el nombre de Nitsuga. Dalo vuelta: ¡es Agustín al revés! Con ese personaje recorrió media América, y hoy es uno de los grandes de la guitarra clásica. ¿Cómo queda tu nombre al revés?",
 ["TOCABA BACH","CON PLUMAS","DE CACIQUE"],"Agustin","plumas","¡CON PLUMAS!",
 [(None,91),("Dalo",133),("recorrio",79)],[(None,"señala"),("plumas","susto"),("Agustin","explica"),("Dalo","festeja"),("recorrio","explica"),("Como queda","señala")],
 [("Agustin","Dalo","AGUSTÍN BARRIOS","MANGORÉ"),("Dalo","recorrio","NITSUGA:","AGUSTÍN AL REVÉS"),("recorrio","Como queda","UN GRANDE DE LA","GUITARRA CLÁSICA")],
 ("Como queda","¿Cómo queda tu","nombre al revés?"),"der","persiana","hojas","""
    k = P.paso(t, TT, "x")
    P.tit(tp, w, "AL REVÉS" if k < 0.5 else "¡AGUSTÍN!", AC)
    cols = ((226, 60, 50), (250, 180, 40), (40, 150, 200), (60, 170, 90), (240, 120, 40), (150, 80, 190), (226, 60, 50), (250, 180, 40), (40, 150, 200))
    for i, c in enumerate(cols):
        a = -64 + i * 16 + 2 * math.sin(t * 2 + i)
        f = P.giro(240, 206, 1, a)
        tp.poly([f(0, -40), f(-12, -78), f(-9, -110), f(0, -124), f(9, -110), f(12, -78)], fill=c, outline=TINTA, w=3)
        tp.line([f(0, -42), f(0, -112)], 3, WHITE)
    tp.poly([(178, 190), (240, 170), (302, 190), (306, 210), (240, 192), (174, 210)], fill=(170, 106, 54), outline=TINTA, w=4)
    for i, ch in enumerate("NITSUGA"):
        j = 6 - i
        a = math.pi * k
        cx = 240
        d = (i - 3) * 60
        x = cx + d * math.cos(a)
        y = 276 + d * 0.42 * math.sin(a)
        tp.rect(x - 26, y - 31, x + 26, y + 31, fill=(250, 246, 230), outline=TINTA, w=4, r=8)
        tp.text(x, y, ch, "arialblack", 38, AC if (k < 0.02 or k > 0.98) else TINTA)
""",size=60,tit="Tocaba Bach con plumas de cacique 🪶🎸",alts=("Nitsuga es Agustín al revés","La historia de Barrios Mangoré"),
 desc="Agustín Barrios, el gran guitarrista paraguayo, se presentaba como Nitsuga Mangoré, vestido de cacique. Nitsuga es Agustín al revés. Hoy sus obras, como La Catedral, las estudia todo guitarrista clásico.",q="¿Cómo queda tu nombre al revés?",tags="#guitarraclasica #agustinbarrios #mangore #paraguay #curiosidadesdeguitarra",tt={'x': 'Dalo vuelta'})

v(244,"La orquesta hecha de basura","lima","pop",
 "¡Este instrumento era basura! En Cateura, Paraguay, los chicos tocan con violines y guitarras hechos de latas, caños y tapitas, sacados de un basural. Los arma un reciclador, y los dirige Favio Chávez. ¡Llegaron a abrir los shows de Metallica! ¿Vos con qué harías una guitarra?",
 ["ESTA GUITARRA","ERA","BASURA"],"Cateura","basura","¡ERA BASURA!",
 [(None,115),("arma",80),("Metallica",103)],[(None,"señala"),("basura","susto"),("Cateura","explica"),("arma","explica"),("Metallica","festeja"),("harias","señala")],
 [("Cateura","arma","CATEURA,","PARAGUAY"),("arma","Metallica","LATAS, CAÑOS","Y TAPITAS"),("Metallica","harias","TOCARON CON","METALLICA")],
 ("harias","¿Con qué harías","una guitarra?"),"izq","circulo","luces","""
    P.tit(tp, w, "LATA + CAÑO + TENEDOR", COLOR)
    k = P.paso(t, TT, "x", dur=1.0)
    e = 1 - k
    f = P.giro(150 - 40 * e, 222, 1, 0)
    tp.rect(*f(-92, -72), *f(92, 72), fill=(196, 202, 212), outline=WHITE, w=4, r=10)
    tp.rect(*f(-92, -44), *f(92, 44), fill=(214, 60, 50))
    tp.text(*f(-32, 0), "TOMATE", "arialblack", 21, WHITE)
    for x in (-80, -66, 66, 80):
        tp.line([f(x, -70), f(x, 70)], 3, (150, 158, 170))
    tp.circle(*f(48, 0), 25, fill=(30, 30, 34), outline=(255, 230, 170), w=5)
    x0 = 242 + 28 * e
    y0 = 222 - 70 * e
    tp.rect(x0, y0 - 14, x0 + 176, y0 + 14, fill=(176, 116, 62), outline=WHITE, w=4, r=4)
    for i in range(5):
        tp.line([(x0 + 24 + i * 24, y0 - 12), (x0 + 24 + i * 24, y0 + 12)], 3, (230, 230, 235))
    for i, c in enumerate(((60, 150, 230), (250, 200, 60), (80, 190, 110), (230, 80, 70))):
        a = x0 + 126 + (i % 2) * 34
        b = y0 + (-28 if i < 2 else 28) + (90 if i >= 2 else -14) * e
        q = t * 3 * e + i
        tp.circle(a, b, 14, fill=c, outline=WHITE, w=3)
        tp.line([(a - 7 * math.cos(q), b - 7 * math.sin(q)), (a + 7 * math.cos(q), b + 7 * math.sin(q))], 3, WHITE)
    g = P.giro(78 - 20 * e, 222 + 100 * e, 1, 90 + 200 * e)
    tp.line([g(0, 34), g(0, -4)], 8, (222, 226, 234))
    for d in (-9, -3, 3, 9):
        tp.line([g(d, -8), g(d, -30)], 3.4, (222, 226, 234))
    tp.line([g(-9, -8), g(9, -8)], 5, (222, 226, 234))
    if k > 0.95:
        for i in range(4):
            tp.line([(62, 210 + i * 8), (404, 213 + i * 6)], 2, (250, 250, 220))
        P.notas(tp, t, 90, 380, 190, 90, 4, COLOR)
    tp.text(240, 334, "¡SUENA!" if k > 0.95 else "ARMANDO…", "arialblack", 34, COLOR)
""",size=62,tit="Esta guitarra era basura ♻️🎸",alts=("La orquesta reciclada de Cateura","Del basural a tocar con Metallica"),
 desc="En Cateura, junto al basural de Asunción, los chicos tocan instrumentos hechos con latas, caños, tenedores y tapitas. La Orquesta de Reciclados, que dirige Favio Chávez, llegó a abrir shows de Metallica.",q="¿Vos con qué harías una guitarra?",tags="#guitarra #cateura #paraguay #reciclaje #curiosidadesdeguitarra",tt={'x': 'Los arma'})

v(245,"El instrumento que se afina cantando una fruta","turquesa","vals",
 "¡Este instrumento se afina cantando una fruta! Es el cuatro venezolano, y sus cuatro cuerdas se cantan así: cam, bur, pin, tón. Son La, Re, Fa sostenido y Si. En Venezuela, un cambur pintón es una banana a medio madurar. ¿Qué frase le pondrías a tu guitarra?",
 ["SE AFINA","CANTANDO","UNA FRUTA"],"cuatro venezolano","fruta","¡UNA FRUTA!",
 [(None,98),("cuerdas",92),("Venezuela,",133)],[(None,"señala"),("fruta","susto"),("cuatro venezolano","explica"),("cam","festeja"),("banana","explica"),("frase","señala")],
 [("cuatro venezolano","Son La","CUATRO CUERDAS:","CUATRO SÍLABAS"),("Son La","En Venezuela","LA - RE","FA# - SI"),("En Venezuela","frase","CAMBUR PINTÓN:","BANANA CASI MADURA")],
 ("frase","¿Qué frase le","pondrías a la tuya?"),"der","persiana","hojas","""
    P.tit(tp, w, "CAM - BUR - PIN - TÓN", AC)
    i = P.fase(t, TT, ("b", "c", "d"), 0.6) if not TT or t < TT["e"] else P.fase(t, TT, ("f", "g", "h")) if t < TT["h"] + 0.8 else int(t * 1.7) % 4
    u = (t * 1.7) % 1
    for j, (s, n_) in enumerate((("CAM", "LA"), ("BUR", "RE"), ("PIN", "FA#"), ("TÓN", "SI"))):
        x = 98 + j * 74
        on = i == j
        a = 11 * math.exp(-u * 2.4) if on else 0
        tp.line([(x + a * math.sin(math.pi * q / 24) * math.sin(q * 0.8 + t * 44), 138 + q * 6.9) for q in range(25)], 4 + (3 - j) * 0.7, AC if on else (120, 140, 144))
        z = 1.12 if on else 0.94
        tp.circle(x, 112, 31 * z, fill=AC if on else (214, 232, 230), outline=TINTA, w=4)
        tp.text(x, 112, s, "arialblack", 20 * z, WHITE if on else TINTA)
        tp.text(x, 328, n_, "arialblack", 29 * z, AC if on else TINTA)
    f = P.giro(406, 222 - 5 * abs(math.sin(t * 5.3)), 1.05, -18 + 7 * math.sin(t * 2.6))
    ext = [f(46 * math.cos(a), 74 * math.sin(a)) for a in [math.radians(-86 + q * 172 / 16) for q in range(17)]]
    inn = [f(14 * math.cos(a) - 4, 66 * math.sin(a)) for a in [math.radians(82 - q * 164 / 16) for q in range(17)]]
    tp.poly(ext + inn, fill=(255, 214, 60), outline=TINTA, w=4)
    tp.line([f(24 * math.cos(a) + 8, 62 * math.sin(a)) for a in [math.radians(-66 + q * 132 / 12) for q in range(13)]], 4, (226, 168, 30))
    tp.poly([f(-6, -88), f(8, -90), f(8, -70), f(-3, -66)], fill=(120, 150, 50), outline=TINTA, w=3)
    tp.poly([f(-4, 66), f(5, 70), f(2, 80), f(-7, 78)], fill=(90, 66, 30))
""",size=60,tit="Se afina cantando una fruta 🍌🎶",alts=("Cam-bur-pin-tón: el cuatro venezolano","El truco para afinar un cuatro"),
 desc="El cuatro venezolano se afina La - Re - Fa sostenido - Si, y para acordarse se canta cam-bur-pin-tón. Cambur es banana, y pintón, que está a medio madurar.",q="¿Qué frase le pondrías a tu guitarra?",tags="#cuatrovenezolano #venezuela #guitarra #afinacion #curiosidadesdeguitarra",tt={'b': 'bur', 'c': 'pin', 'd': 'ton', 'e': 'Son La', 'f': ('Re', 0, 'exact'), 'g': ('Fa', 0, 'exact'), 'h': ('Si', 0, 'exact')})

v(246,"El no que salvó a Piazzolla","pizarra","milonga",
 "¡Un no de su papá le salvó la vida a Piazzolla! Tenía catorce años y vivía en Nueva York. Gardel lo escuchó tocar el bandoneón, y lo invitó a su gira. El papá dijo que era muy chico. Poco después, el avión de Gardel se estrelló en Medellín. ¿Conocías esta historia?",
 ["UN NO DE SU PAPÁ","LE SALVÓ LA VIDA","A PIAZZOLLA"],"Tenia","salvo","¡NO!",
 [(None,115),("York",89),("avion",109)],[(None,"señala"),("salvo","susto"),("Tenia","explica"),("Gardel","festeja"),("papa dijo","explica"),("avion","susto"),("Conocias","señala")],
 [("Tenia","papa dijo","14 AÑOS","Y TOCÓ CON GARDEL"),("papa dijo","Poco","EL PAPÁ DIJO:","TODAVÍA NO"),("Poco","Conocias","24 DE JUNIO","DE 1935")],
 ("Conocias","¿Conocías","esta historia?"),"izq","fundido","notas","""
    P.tit(tp, w, "NUEVA YORK, 1935", COLOR, m=38)
    u = (t * 0.22) % 1
    x, y = 40 + 400 * u, 128 - 26 * math.sin(math.pi * u)
    for i in range(int(u * 26)):
        q = i / 26
        tp.circle(40 + 400 * q, 128 - 26 * math.sin(math.pi * q), 3, fill=TIZA)
    f = P.giro(x, y, 1, -8 + 16 * u)
    tp.poly([f(-34, -6), f(26, -8), f(38, 0), f(26, 8), f(-34, 5)], fill=(200, 206, 216), outline=TIZA, w=3)
    tp.poly([f(-6, 0), f(-22, 26), f(-8, 26), f(14, 0)], fill=(150, 158, 172), outline=TIZA, w=3)
    tp.poly([f(-34, -4), f(-46, -24), f(-34, -24), f(-22, -6)], fill=(150, 158, 172), outline=TIZA, w=3)
    a = 0.5 + 0.5 * math.sin(t * 2.6)
    an = 50 + 60 * a
    for i in range(13):
        q = -1 + i / 6
        h_ = 62 - 7 * (i % 2) + 8 * math.cos(q * 1.4) * a
        tp.line([(170 + q * an, 254 - h_ + 10 * q * q * a), (170 + q * an, 254 + h_ + 12 * q * q * a)], 9, (176, 40, 44) if i % 2 else (236, 220, 200), cap=False)
    for s in (-1, 1):
        x0 = 170 + s * (an + 4)
        f = P.giro(x0, 254 + 5 * a, 1, s * 9 * a)
        tp.poly([f(0, -72), f(s * 44, -72), f(s * 44, 72), f(0, 72)], fill=(40, 26, 24), outline=TIZA, w=4)
        for i in range(9):
            tp.circle(*f(s * (13 + 17 * (i % 2)), -50 + i * 12.5), 5, fill=(250, 244, 230))
    z = 1 + 0.06 * math.sin(t * 8)
    P.cartel(tp, 396, 252, 116 * z, 84 * z, "¡NO!", (236, 226, 200), (196, 40, 40), -8, 46 * z, (196, 40, 40))
""",size=60,sfx="boom",tit="Un no le salvó la vida a Piazzolla 😳✈️",alts=("La gira de Gardel a la que no fue","Piazzolla, Gardel y el permiso que no le dieron"),
 desc="En 1935, en Nueva York, Gardel invitó a Astor Piazzolla, de 14 años, a sumarse a su gira. Su papá no lo dejó por ser tan chico. El 24 de junio, Gardel y sus músicos murieron en el accidente de Medellín.",q="¿Conocías esta historia?",tags="#piazzolla #gardel #tango #musicaargentina #curiosidadesdeguitarra")

v(247,"Asturias se escribió para piano","lacre","vals",
 "¡Este clásico de la guitarra se escribió para piano! Isaac Albéniz compuso Asturias pensando en el piano, pero imitando una guitarra. Después la pasaron a las seis cuerdas, y ahí se volvió famosa. ¡Y ni siquiera se llamaba así: el nombre se lo puso el editor! ¿La escuchaste en piano?",
 ["ESTE CLÁSICO DE","GUITARRA ERA","PARA PIANO"],"Isaac","para piano","¡PARA PIANO!",
 [(None,90),("pasaron",80),("nombre",156)],[(None,"señala"),("para piano","susto"),("Isaac","explica"),("pasaron","festeja"),("nombre","explica"),("escuchaste","señala")],
 [("Isaac","pasaron","ALBÉNIZ, 1892:","IMITABA UNA GUITARRA"),("pasaron","siquiera","EN LAS SEIS CUERDAS","SE HIZO FAMOSA"),("siquiera","escuchaste","EL NOMBRE LO","PUSO EL EDITOR")],
 ("escuchaste","¿La escuchaste","en piano?"),"der","circulo","notas","""
    P.tit(tp, w, "DEL PIANO A LA GUITARRA", TINTA)
    seq = (2, 5, 2, 7, 2, 9, 2, 5)
    n_ = t * 3.2
    i = seq[int(n_) % 8]
    P.teclado(tp, 40, 84, 440, 166, 12, [i], (214, 96, 60))
    tp.rect(40, 236, 440, 350, fill=(96, 58, 34), outline=TINTA, w=5, r=6)
    for x in (120, 200, 280, 360):
        tp.line([(x, 239), (x, 347)], 5, (210, 200, 180))
    for s in range(6):
        y = 250 + s * 17
        tp.line([(43, y), (437, y)], 1.6 + s * 0.5, (240, 230, 200))
    for q in range(4):
        m = int(n_) - q
        u = (n_ - m) / 3.4
        if m < 0 or u > 1:
            continue
        i = seq[m % 8]
        x0 = 40 + (i + 0.5) * 400 / 12
        ys = 250 + (5 - i % 6) * 17
        y = 172 + (ys - 172) * min(1, u * 1.5)
        if u < 0.67:
            P.nota(tp, x0, y, 0.75, AC)
        else:
            tp.circle(x0, ys, 11, fill=(255, 190, 92), outline=TINTA, w=3)
            tp.circle(x0, ys, 11 + 30 * (u - 0.67) * 3, outline=(255, 190, 92), w=3)
""",size=60,tit="Este clásico de guitarra se escribió para piano 🎹➡️🎸",alts=("El secreto de Asturias, de Albéniz","La obra que cambió de instrumento"),
 desc="Isaac Albéniz publicó esta pieza para piano en 1892, como preludio, imitando el toque de una guitarra. El título Asturias se lo agregó un editor, y en las transcripciones para guitarra encontró su fama.",q="¿La escuchaste en piano?",tags="#guitarraclasica #albeniz #asturias #musicaclasica #curiosidadesdeguitarra")

v(248,"La melodía que nadie sabe quién escribió","violeta","vals",
 "¡Todos la tocamos, y nadie sabe quién la escribió! Por eso se llama Romance Anónimo. Varios dijeron que era suya, y nunca se pudo probar. Es ideal para empezar: la melodía va en la primera cuerda, y la segunda y la tercera suenan al aire. ¿Vos ya la sacaste?",
 ["TODOS LA TOCAN","Y NADIE SABE","DE QUIÉN ES"],"Por eso","nadie","¡ANÓNIMO!",
 [(None,102),("Varios",157),("primera",101)],[(None,"señala"),("nadie","susto"),("Por eso","explica"),("Varios","explica"),("ideal","festeja"),("sacaste","señala")],
 [("Por eso","ideal","ROMANCE","ANÓNIMO"),("ideal","segunda","LA MELODÍA VA","EN LA PRIMERA"),("segunda","sacaste","SEGUNDA Y TERCERA","AL AIRE")],
 ("sacaste","¿Vos ya","la sacaste?"),"izq","persiana","notas","""
    P.tit(tp, w, "AUTOR: ¿?", COLOR)
    n_ = t * 4.2
    i = int(n_) % 3
    u = n_ % 1
    for j in range(3):
        y = 124 + j * 74
        on = i == j
        c = COLOR if on else (150, 136, 176)
        P.vibra(tp, 96, 446, y, 12 * math.exp(-u * 2) if on else 0, t, 4 + j * 1.2, c)
        tp.circle(56, y, 26, fill=c if on else (70, 52, 100), outline=WHITE, w=3)
        tp.text(56, y, str(j + 1), "arialblack", 29, (32, 20, 52) if on else WHITE)
        for q in range(8):
            if (q - int(n_)) % 3 == j:
                x = 160 + q * 40 - (u * 40)
                if x > 120:
                    tp.circle(x, y, 9, fill=(255, 225, 120) if j == 0 else (190, 176, 220))
    tp.text(240, 330, "CANTA LA PRIMERA", "arialblack", 29, (255, 225, 120))
""",size=62,tit="Todos la tocan y nadie sabe de quién es 🤷🎸",alts=("El misterio del Romance Anónimo","La primera pieza que saca todo guitarrista"),
 desc="Romance Anónimo aparece en manuscritos sin firma y varios se atribuyeron la autoría, pero nunca se comprobó. La melodía va en la primera cuerda, con la segunda y la tercera al aire: ideal para tus primeros arpegios.",q="¿Vos ya la sacaste?",tags="#guitarra #romanceanonimo #guitarraclasica #aprenderguitarra #curiosidadesdeguitarra")

v(249,"Fue a alquilar una guitarra y se la regalaron","naranja","folk",
 "¡Fue a alquilar una guitarra, y se la regalaron! Andrés Segovia era un pibe, y necesitaba una buena para tocar en Madrid. El luthier Ramírez lo escuchó probarla… ¡y se la dio! Hoy está en el museo más grande de Nueva York. ¿Vos se la hubieras dado?",
 ["FUE A ALQUILAR","UNA GUITARRA Y SE","LA REGALARON"],"Andres","regalaron","¡REGALADA!",
 [(None,80),("museo",95),("hubieras",91)],[(None,"señala"),("regalaron","festeja"),("Andres","explica"),("luthier","explica"),("museo","festeja"),("hubieras","señala")],
 [("Andres","luthier","ANDRÉS SEGOVIA,","UN PIBE DE 19"),("luthier","Hoy","RAMÍREZ LO ESCUCHÓ","Y SE LA DIO"),("Hoy","hubieras","HOY ESTÁ EN EL","MUSEO MET")],
 ("hubieras","¿Vos se la","hubieras dado?"),"der","barrido","hojas","""
    k = P.paso(t, TT, "x")
    P.tit(tp, w, "PARA ALQUILAR" if k < 0.5 else "¡TE LA REGALO!", (120, 100, 84) if k < 0.5 else AC)
    tp.poly([(150, 84), (330, 84), (366, 330), (114, 330)], fill=(255, 238, 200))
    tp.rect(120, 324, 360, 356, fill=(196, 140, 84), outline=TINTA, w=5, r=5)
    guitar(tp, 240, 268, 0.4, 0, "criolla")
    for x in (52, 428):
        tp.line([(x, 352), (x, 262)], 10, (222, 170, 60))
        tp.circle(x, 256, 11, fill=(222, 170, 60), outline=TINTA, w=3)
        tp.ellipse(x - 20, 344, x + 20, 358, fill=(180, 130, 40), outline=TINTA, w=3)
    for a, b in ((52, 120), (360, 428)):
        tp.line([(a + (b - a) * i / 10, 272 + 26 * math.sin(math.pi * i / 10)) for i in range(11)], 8, (190, 40, 44))
    s = abs(1 - 2 * k)
    f = P.giro(300, 196, 1, 12 + 6 * math.sin(t * 3))
    tp.line([(252, 158), f(-46, 0)], 3, TINTA)
    c = (240, 236, 226) if k < 0.5 else (255, 200, 70)
    tp.poly([f(-52, 0), f(-32, -30 * s), f(98, -30 * s), f(98, 30 * s), f(-32, 30 * s)], fill=c, outline=TINTA, w=4)
    if s > 0.35:
        tp.text(*f(36, 0), "ALQUILER" if k < 0.5 else "REGALO", "arialblack", 21 * s, TINTA)
""",size=60,tit="Fue a alquilar una guitarra y se la regalaron 🎁🎸",alts=("Segovia y la guitarra de Ramírez","La guitarra que hoy está en el Met"),
 desc="Hacia 1912, Andrés Segovia fue al taller de Manuel Ramírez a alquilar una guitarra para tocar en Madrid. Cuando lo escucharon, se la dieron. Hoy se puede ver en el Metropolitan Museum de Nueva York.",q="¿Vos se la hubieras dado?",tags="#guitarraclasica #andressegovia #luthier #historiadelaguitarra #curiosidadesdeguitarra",tt={'x': 'se la dio'})
