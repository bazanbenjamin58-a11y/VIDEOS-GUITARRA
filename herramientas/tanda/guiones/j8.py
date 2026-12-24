v(488,"La música del Tetris tiene más de 150 años","cian","pop",
 "¡La música del Tetris tiene más de ciento cincuenta años! Es una canción rusa, Korobéiniki, y la letra sale de un poema. Un vendedor ambulante le regatea a una chica, ¡y se enamoran! En mil novecientos ochenta y nueve sonó en el Game Boy. ¿Te animás a sacarla?",
 ["LA DEL TETRIS","TIENE MÁS DE","150 AÑOS"],"rusa","ciento","¡DE 1861!",
 [(None,99),("vendedor",101),("Game",141)],[(None,"señala"),("ciento","susto"),("rusa","explica"),("vendedor","explica"),("enamoran","festeja"),("animas","señala")],
 [("rusa","vendedor","KOROBÉINIKI,","CANCIÓN RUSA"),("vendedor","Game","UN VENDEDOR","Y UNA CHICA"),("Game","animas","GAME BOY, 1989:","NO SE FUE MÁS")],
 ("animas","¿Te animás","a sacarla?"),"izq","persiana","luces","""
    P.tit(tp, w, "NIVEL 1861", AC, m=44)
    B = (10, 16, 30)
    tp.rect(40, 82, 272, 362, fill=(16, 24, 46), outline=AC, w=5, r=6)
    cols = ((90, 210, 240), (250, 200, 70), (170, 110, 230), (110, 210, 120), (240, 100, 90), (90, 130, 240), (250, 150, 60))
    z = 27.5
    X = lambda c: 46 + c * z
    Y = lambda f: 86 + f * z

    def bloque(c, f, col):
        if f < 0:
            return
        tp.rect(X(c) + 1, Y(f) + 1, X(c) + z - 1, Y(f) + z - 1, fill=col, outline=B, w=2, r=4)
        tp.line([(X(c) + 6, Y(f) + 7), (X(c) + z - 8, Y(f) + 7)], 3, P.lerp3(col, WHITE, 0.6))
    fondo_ = ("44.55266", "41155.66", "41133.22", "71333.22")
    for i, fila in enumerate(fondo_):
        for j, ch in enumerate(fila):
            if ch != ".":
                bloque(j, 6 + i, cols[int(ch) - 1])
    piezas = (((0, 0), (1, 0), (2, 0), (1, 1)), ((0, 0), (0, 1), (1, 1), (2, 1)), ((0, 0), (1, 0), (1, 1), (2, 1)))
    k = int(t / 1.9) % 3
    u = (t / 1.9) % 1
    f0 = int(u * 7) - 1
    c0 = (2, 4, 1)[k]
    for a, b in piezas[k]:
        bloque(c0 + a, f0 + b, cols[(2, 5, 4)[k]])
    P.monigote(tp, 330, 352, 0.92, (190, 60, 50), pelo=(120, 80, 40), brazos=(60, 100 + 14 * math.sin(t * 5)), boca=0.5 + 0.4 * math.sin(t * 10), pant=(60, 70, 110))
    tp.poly([(304, 262), (356, 262), (350, 246), (310, 246)], fill=(60, 40, 30), outline=B, w=3)
    P.monigote(tp, 412, 352, 0.92, (60, 150, 150), pelo=(200, 120, 60), brazos=(20, 24), pant=(190, 90, 120))
    tp.poly([(346, 322), (396, 322), (388, 352), (354, 352)], fill=(200, 150, 90), outline=B, w=4)
    tp.arc(371, 324, 22, 180, 360, 5, (150, 100, 50))
    for d, col in ((-12, (230, 80, 90)), (2, (240, 200, 80)), (14, (90, 170, 230))):
        tp.circle(371 + d, 320, 8, fill=col, outline=B, w=2)
    P.notas(tp, t, 300, 440, 226, 108, 5, AC, 0.8)
    if P.paso(t, TT, "amor") > 0.5:
        P.corazon(tp, 372, 236 - 5 * math.sin(t * 6), 20 + 2 * math.sin(t * 8), (240, 90, 110))
""",size=70,sfx="chime",tit="La música del Tetris tiene más de 150 años 🎮🎶",alts=("El Tetris suena a una canción rusa de amor","Lo que cuenta la música del Tetris"),
 desc="«Korobéiniki» es una canción popular rusa con letra de un poema de Nikolái Nekrásov, de 1861: un vendedor ambulante y una chica regatean y coquetean. Hirokazu Tanaka la arregló para el Tetris de Game Boy, en 1989.",q="¿Te animás a sacarla en la guitarra?",tags="#tetris #korobeiniki #gameboy #guitarra #curiosidadesdeguitarra",tt={"amor":"enamoran"})

v(489,"La noche que Cosquín conoció a Mercedes Sosa","lacre","folk",
 "¡No la querían dejar cantar, y la plaza se vino abajo! Cosquín, mil novecientos sesenta y cinco. La comisión no quería, pero Jorge Cafrune la llamó igual, desde el escenario. Subió sola, con un bombo. ¡Y la ovacionaron! Era Mercedes Sosa. ¿Qué canción de ella te gusta?",
 ["NO LA DEJABAN","CANTAR… Y FUE","UNA OVACIÓN"],"Cosquin","dejar","¡QUE CANTE!",
 [(None,103),("Cafrune",93),("ovacionaron",138)],[(None,"señala"),("dejar","susto"),("Cosquin","explica"),("Cafrune","explica"),("ovacionaron","festeja"),("cancion","señala")],
 [("Cosquin","Cafrune","COSQUÍN,","31 DE ENERO DE 1965"),("Cafrune","ovacionaron","CAFRUNE LA LLAMÓ","AL ESCENARIO"),("ovacionaron","cancion","MERCEDES SOSA,","UNA VOZ Y UN BOMBO")],
 ("cancion","¿Qué canción","de ella te gusta?"),"der","circulo","notas","""
    o = P.paso(t, TT, "x", dur=0.6)
    P.tit(tp, w, "SOLA CON EL BOMBO", (150, 40, 30), m=36)
    B = (52, 26, 22)
    tp.rect(40, 82, 440, 360, fill=(38, 34, 74))
    for i in range(14):
        k = 0.5 + 0.5 * math.sin(t * 3 + i * 1.7)
        tp.circle(56 + (i * 83) % 372, 92 + (i * 37) % 60, 1.6 + 1.6 * k, fill=(250, 240, 200))
    tp.poly([(150, 82), (330, 82), (376, 306), (104, 306)], fill=(96, 78, 110))
    tp.poly([(186, 82), (294, 82), (330, 306), (150, 306)], fill=(170, 140, 130))
    tp.rect(40, 300, 440, 318, fill=(150, 92, 52), outline=B, w=4)
    x, y = 226, 300
    # poncho y pelo largo
    tp.poly(P.suave([(x - 24, y - 168), (x, y - 180), (x + 24, y - 168), (x + 34, y - 110), (x + 30, y - 84), (x - 30, y - 84), (x - 34, y - 110)]), fill=(28, 22, 28), outline=B, w=4)
    tp.poly([(x - 20, y - 118), (x + 20, y - 118), (x + 74, y - 34), (x + 52, y - 4), (x - 52, y - 4), (x - 74, y - 34)], fill=(200, 50, 50), outline=B, w=5)
    for i, c in enumerate(((250, 214, 90), (40, 30, 34), (250, 240, 220))):
        a = 20 + i * 9
        tp.line([(x - 26 - i * 14, y - 104 + a * 1.25), (x, y - 84 + a * 1.4), (x + 26 + i * 14, y - 104 + a * 1.25)], 6, c)
    tp.circle(x, y - 140, 25, fill=(206, 150, 112), outline=B, w=4)
    tp.poly(P.suave([(x - 27, y - 134), (x - 24, y - 162), (x, y - 170), (x + 24, y - 162), (x + 27, y - 134), (x + 14, y - 154), (x - 14, y - 154)]), fill=(28, 22, 28))
    for s in (-1, 1):
        tp.arc(x + s * 9, y - 140, 5, 200, 340, 3, B)
    bo = 0.4 + 0.6 * abs(math.sin(t * 5))
    tp.ellipse(x - 7, y - 128 - 1, x + 7, y - 128 + 9 * bo, fill=(130, 30, 40), outline=B, w=2)
    # bombo
    g = abs(math.sin(t * 5.2))
    bx, by = x + 66, y - 46
    tp.rect(bx - 34, by - 34, bx + 34, by + 40, fill=(214, 170, 110), outline=B, w=5, r=8)
    for i in range(4):
        tp.line([(bx - 30 + i * 17, by - 30), (bx - 21 + i * 17, by + 36)], 3, (150, 96, 50))
    tp.ellipse(bx - 38, by - 46, bx + 38, by - 20, fill=(250, 238, 214), outline=B, w=5)
    tp.line([(x + 46, y - 92), (bx + 4, by - 62 - 26 * g), (bx + 8, by - 38 - 20 * g)], 7, (150, 96, 50))
    tp.circle(bx + 8, by - 38 - 20 * g, 9, fill=(250, 238, 214), outline=B, w=3)
    if g < 0.25:
        tp.arc(bx, by - 34, 52, 200, 340, 4, (255, 226, 150))
    # público: brazos arriba cuando la ovacionan
    for i in range(11):
        px = 56 + i * 37
        py = 350 + 6 * (i % 2)
        a = (30 + 16 * abs(math.sin(t * 7 + i))) * o
        for s in (-1, 1):
            tp.line([(px + s * 12, py), (px + s * 15, py - a)], 6, (24, 20, 34)) if a > 3 else None
        tp.circle(px, py - 12, 13, fill=(24, 20, 34))
        tp.rect(px - 17, py - 2, px + 17, 360, fill=(24, 20, 34), r=6)
    P.notas(tp, t, 70, 150, 240, 112, 3, (255, 214, 120), 0.8)
    if o > 0.5:
        tp.text(384, 132, "¡BRAVO!", "arialblack", 22, (255, 226, 130))
""",size=62,sfx="boom",tit="La noche que Cosquín conoció a Mercedes Sosa 🥁🎶",alts=("No la querían dejar cantar y la ovacionaron","Mercedes Sosa: una voz, un bombo y una plaza"),
 desc="El 31 de enero de 1965, Jorge Cafrune hizo subir a Mercedes Sosa al escenario de Cosquín, aunque la comisión del festival no la quería. Cantó sola, con su bombo, y la plaza la ovacionó.",q="¿Qué canción de ella te gusta?",tags="#mercedessosa #cosquin #folklore #musicaargentina #curiosidadesdeguitarra",tt={"x":"ovacionaron"})

v(490,"La cacatúa que inventó catorce pasos","lima","pop",
 "¡Esta cacatúa inventó catorce pasos de baile! Se llama Snowball, y vive con su dueña en Estados Unidos. Le pusieron música de Queen, y los científicos la filmaron: cabeceos, patadas, giros. Nadie se los enseñó. ¡Baila porque le gusta! ¿Tu mascota también reacciona cuando tocás?",
 ["ESTA CACATÚA","TIENE 14 PASOS","DE BAILE"],"Snowball","catorce","¡CATORCE!",
 [(None,90),("cientificos",111),("Nadie",104)],[(None,"señala"),("catorce","susto"),("Snowball","explica"),("cientificos","explica"),("gusta","festeja"),("mascota","señala")],
 [("Snowball","cientificos","SNOWBALL,","LA CACATÚA BAILARINA"),("cientificos","Nadie","UN ESTUDIO CONTÓ","14 MOVIMIENTOS"),("Nadie","mascota","NADIE SE LOS","ENSEÑÓ")],
 ("mascota","¿La tuya baila","cuando tocás?"),"izq","fundido","notas","""
    B = (16, 34, 22)
    n = int(t * 1.35) % 14 + 1
    P.tit(tp, w, "PASO %d DE 14" % n, COLOR, m=42)
    tp.rect(34, 82, 446, 360, fill=(30, 58, 44))
    for i in range(7):
        for j in range(2):
            x = 34 + i * 58.9
            y = 300 + j * 30
            on = (i + j + int(t * 2.7)) % 3 == 0
            tp.poly([(x, y), (x + 58.9, y), (x + 58.9, y + 30), (x, y + 30)], fill=((250, 210, 80), (240, 110, 150), (100, 200, 240))[(i + 2 * j) % 3] if on else (52, 86, 68))
    s = math.sin(t * 8.5)
    c = math.cos(t * 4.25)
    x, y = 214 + 26 * c, 326
    # patas: una patada por compás
    pat = max(0, s)
    tp.line([(x - 16, y - 54), (x - 20, y - 4)], 8, (110, 116, 126))
    tp.line([(x + 18, y - 54), (x + 24 + 34 * pat, y - 6 - 26 * pat)], 8, (110, 116, 126))
    for px, py in ((x - 20, y - 4), (x + 24 + 34 * pat, y - 6 - 26 * pat)):
        for d in (-10, 0, 10):
            tp.line([(px, py), (px + d, py + 8)], 5, (110, 116, 126))
    f = P.giro(x, y - 104, 0.94, 9 * c)
    # cola, cuerpo, alas
    tp.poly(P.suave([f(-30, 40), f(-70, 96), f(-46, 104), f(-6, 58)]), fill=(232, 236, 236), outline=B, w=4)
    tp.poly(P.suave([f(-46, 30), f(-44, -20), f(-14, -52), f(24, -50), f(46, -14), f(42, 34), f(10, 62), f(-26, 58)]), fill=(250, 252, 250), outline=B, w=5)
    al = 26 * abs(s)
    tp.poly(P.suave([f(-38, -14), f(-78 - al * 0.5, 6 - al), f(-70 - al * 0.4, 34 - al * 0.6), f(-30, 36)]), fill=(236, 240, 240), outline=B, w=4)
    tp.poly(P.suave([f(38, -14), f(78 + al * 0.5, 6 - al), f(70 + al * 0.4, 34 - al * 0.6), f(30, 36)]), fill=(236, 240, 240), outline=B, w=4)
    g = P.giro(*f(6, -68 + 8 * s), 0.86, 12 * s)
    for i in range(5):
        q = math.radians(-118 + i * 19)
        L = 44 + 5 * abs(s)
        tp.line([g(4 * math.cos(q), -14), g(L * math.cos(q), -10 + L * math.sin(q))], 13, B)
        tp.line([g(4 * math.cos(q), -14), g(L * math.cos(q), -10 + L * math.sin(q))], 8, (250, 214, 70))
    tp.circle(*g(0, 0), 32, fill=(250, 252, 250), outline=B, w=5)
    tp.poly(P.suave([g(20, -14), g(48, -6), g(46, 18), g(32, 14), g(20, 12)]), fill=(70, 74, 84), outline=B, w=3)
    tp.circle(*g(8, -6), 6, fill=B)
    tp.circle(*g(10, -8), 2, fill=WHITE)
    tp.circle(*g(2, 12), 6, fill=(250, 206, 120))
    # parlante
    pu = 1 + 0.08 * abs(s)
    tp.rect(356, 188, 432, 300, fill=(40, 42, 50), outline=B, w=5, r=7)
    tp.circle(394, 214, 13 * pu, fill=(90, 96, 110), outline=COLOR, w=3)
    tp.circle(394, 260, 27 * pu, fill=(90, 96, 110), outline=COLOR, w=4)
    P.notas(tp, t, 330, 420, 180, 100, 3, COLOR, 0.8)
    P.notas(tp, t + 0.6, 50, 110, 260, 110, 3, COLOR, 0.8)
""",size=70,sfx="chime",tit="Esta cacatúa inventó 14 pasos de baile 🦜🕺",alts=("Snowball, la cacatúa que baila con ritmo","Los animales también bailan: mirá a Snowball"),
 desc="En 2019, un equipo de científicos publicó en Current Biology que Snowball, una cacatúa, hace 14 movimientos distintos al ritmo de la música, sin que nadie la entrene.",q="¿Tu mascota también reacciona cuando tocás?",tags="#snowball #cacatua #baile #mascotas #curiosidadesdeguitarra")

v(491,"El tema que empieza en código morse","violeta","rock",
 "¡Este tema de rock empieza en código morse! Es YYZ, de la banda canadiense Rush. Esas tres letras son el código del aeropuerto de Toronto, su ciudad. Raya, punto, raya, raya… ¡ese es el ritmo del comienzo! Cada vez que lo oían, ya estaban en casa. ¿Qué dirías vos en morse?",
 ["ESTE TEMA","EMPIEZA EN","CÓDIGO MORSE"],"YYZ","morse","¡BIP, BIIIP!",
 [(None,97),("aeropuerto",109),("ritmo",87)],[(None,"señala"),("morse","susto"),("YYZ","explica"),("aeropuerto","explica"),("ritmo","festeja"),("dirias","señala")],
 [("YYZ","aeropuerto","YYZ, DE RUSH,","AÑO 1981"),("aeropuerto","Raya","EL CÓDIGO DEL","AEROPUERTO DE TORONTO"),("Raya","dirias","EL MORSE ES","EL RITMO")],
 ("dirias","¿Qué dirías","vos en morse?"),"der","barrido","luces","""
    P.tit(tp, w, "EL RITMO DE UN CÓDIGO", COLOR, m=34)
    B = (20, 12, 36)
    tp.rect(34, 82, 446, 360, fill=(34, 24, 62))
    # torre y avión
    tp.poly([(66, 240), (78, 166), (96, 166), (108, 240)], fill=(150, 150, 176), outline=B, w=4)
    tp.poly([(56, 168), (118, 168), (108, 140), (66, 140)], fill=(110, 200, 240), outline=B, w=4)
    tp.rect(62, 132, 112, 142, fill=(200, 60, 80), outline=B, w=3)
    cod = "-.-- -.-- --.."
    pasos = []
    for ch in cod:
        pasos += [(3, 1), (1, 0)] if ch == "-" else [(1, 1), (1, 0)] if ch == "." else [(2, 0)]
    tot = sum(a for a, _ in pasos) + 6
    pos = (t * 7.5) % tot
    ac, on, idx = 0, 0, -1
    for i, (a, b) in enumerate(pasos):
        if ac <= pos < ac + a:
            on, idx = b, i
        ac += a
    if on:
        for r in (18, 32, 46):
            tp.arc(87, 132, r * 0.8, 208, 332, 5, COLOR)
    tp.circle(87, 126, 7, fill=(255, 120, 130) if on else (120, 60, 80), outline=B, w=2)
    u = (t * 0.13) % 1
    ax, ay = 470 - 300 * u, 122 + 62 * u
    if ax < 408:
        f = P.giro(ax, ay, 0.8, -10)
        tp.poly(P.suave([f(-52, 0), f(-34, -13), f(38, -12), f(52, -4), f(40, 8), f(-34, 11)]), fill=(240, 242, 250), outline=B, w=4)
        tp.poly([f(28, -10), f(50, -36), f(58, -36), f(46, -6)], fill=(200, 60, 80), outline=B, w=3)
        tp.poly([f(-8, 2), f(26, 30), f(38, 30), f(14, 0)], fill=(200, 206, 224), outline=B, w=3)
        for k in range(5):
            tp.circle(*f(-28 + k * 13, -3), 3, fill=(80, 120, 190))
    # letras con sus rayas y puntos
    x = 52
    i = 0
    pi = 0
    for li, (l, m_) in enumerate((("Y", "-.--"), ("Y", "-.--"), ("Z", "--.."))):
        cx = 104 + li * 136
        act = False
        xs = cx - 58
        for ch in m_:
            enc = on and pi == idx
            act = act or enc
            an = 27 if ch == "-" else 11
            tp.rect(xs, 316, xs + an, 330, fill=COLOR if enc else (110, 96, 150), r=6)
            xs += an + 7
            pi += 2
        pi += 1
        tp.rect(cx - 40, 246, cx + 40, 306, fill=(74, 54, 124) if act else (48, 36, 84), outline=COLOR if act else (110, 96, 150), w=4, r=10)
        tp.text(cx, 276, l, "arialblack", 46 + (5 if act else 0), WHITE if act else (190, 180, 214))
    tp.line([(44 + q * 8, 347 + (9 * math.sin(q * 1.9 + t * 40) if on else 0)) for q in range(50)], 4, COLOR)
""",size=66,sfx="buzz",tit="Este tema de rock empieza en código morse 📡🥁",alts=("Rush escondió un aeropuerto en un ritmo","YYZ: el tema que habla en morse"),
 desc="«YYZ», del disco Moving Pictures (1981), arranca con el código morse del aeropuerto de Toronto: raya punto raya raya, raya punto raya raya, raya raya punto punto. Rush es de esa ciudad.",q="¿Qué dirías vos en morse?",tags="#rush #yyz #rock #bateria #curiosidadesdeguitarra")

v(492,"El baterista que toca lo mismo 169 veces","oro","vals",
 "¡En esta obra, un músico toca lo mismo ciento sesenta y nueve veces! Es el Bolero de Ravel, y es el redoblante. Empieza solito, casi sin sonido. Se van sumando los demás, cada vez más fuerte, ¡y él no cambia nada! Si se apura, arruina a todos. ¿Te aguantarías quince minutos así?",
 ["TOCA LO MISMO","169 VECES","SIN PARAR"],"Bolero","sesenta","¡169!",
 [(None,91),("Empieza",129),("fuerte",142)],[(None,"señala"),("sesenta","susto"),("Bolero","explica"),("Empieza","explica"),("cambia","festeja"),("aguantarias","señala")],
 [("Bolero","Empieza","BOLERO DE RAVEL,","PARÍS, 1928"),("Empieza","apura","SE SUMAN TODOS,","CADA VEZ MÁS FUERTE"),("apura","aguantarias","EL REDOBLANTE","NO SE PUEDE APURAR")],
 ("aguantarias","¿Aguantarías","15 minutos así?"),"izq","circulo","notas","""
    B = (40, 26, 10)
    n = int(max(1, min(169, 1 + t * 11)))
    P.tit(tp, w, "VUELTA %d DE 169" % n, AC, m=38)
    e = min(1, t / 15)
    # redoblante
    x, y = 130, 250
    g = math.sin(t * 22)
    tp.line([(x - 40, y + 44), (x + 34, y + 104)], 6, (150, 154, 166))
    tp.line([(x + 40, y + 44), (x - 34, y + 104)], 6, (150, 154, 166))
    tp.rect(x - 74, y - 10, x + 74, y + 44, fill=(196, 50, 46), outline=B, w=5, r=6)
    for i in range(6):
        tp.line([(x - 62 + i * 25, y - 8), (x - 62 + i * 25, y + 42)], 4, (250, 220, 130))
    tp.ellipse(x - 78, y - 32, x + 78, y + 12, fill=(250, 246, 236), outline=B, w=5)
    for s in (-1, 1):
        k = max(0, s * g)
        px, py = x + s * 22, y - 12 - 30 * k
        tp.line([(px, py), (px + s * 58, py - 62)], 8, B)
        tp.line([(px, py), (px + s * 58, py - 62)], 5, (214, 160, 90))
        tp.circle(px, py, 7, fill=(214, 160, 90), outline=B, w=2)
        if k < 0.15:
            tp.arc(x + s * 22, y - 12, 20, 200, 340, 3, AC)
    # la orquesta va creciendo
    cols = ((90, 150, 210), (110, 180, 110), (230, 150, 60), (190, 90, 160), (220, 80, 70), (250, 200, 70))
    noms = ("FLAUTA", "OBOE", "SAXO", "CUERDAS", "TROMPETAS", "TODOS")
    for i in range(6):
        k = max(0, min(1, e * 6.6 - i))
        yy = 342 - i * 41
        tp.rect(236, yy - 30, 444, yy, fill=(238, 228, 206), r=6)
        if k > 0:
            L = (60 + 146 * (i + 1) / 6) * smooth(k)
            L += 5 * math.sin(t * 9 + i) * k
            tp.rect(238, yy - 28, 238 + max(8, min(204, L)), yy - 2, fill=cols[i], r=6)
        tp.text(296, yy - 15, noms[i], "arialblack", 15, B if k > 0.2 else (170, 156, 130))
    P.notas(tp, t, 60, 200, 186, 96, 3, AC, 0.5 + 0.5 * e)
""",size=66,sfx="chime",tit="Un músico que toca lo mismo 169 veces 🥁",alts=("Bolero de Ravel: el redoblante no descansa","El trabajo más repetitivo de la orquesta"),
 desc="En el «Bolero» de Maurice Ravel (1928), el redoblante repite el mismo ritmo 169 veces, durante unos quince minutos, mientras la orquesta va creciendo.",q="¿Aguantarías quince minutos así?",tags="#ravel #bolero #percusion #orquesta #curiosidadesdeguitarra")

v(493,"El corazón de Chopin viajó escondido","rojo","vals",
 "¡El corazón de Chopin viajó escondido en un frasco! El músico murió en París, pero quería volver a Polonia. Su hermana Ludwika cumplió: guardó el corazón en alcohol, y cruzó la frontera con el frasco escondido. Hoy está adentro de una columna, en una iglesia de Varsovia. ¿Dónde quedaría el tuyo?",
 ["EL CORAZÓN DE","CHOPIN VIAJÓ","ESCONDIDO"],"murio","frasco","¡SHHH!",
 [(None,142),("Ludwika",97),("columna",157)],[(None,"señala"),("frasco","susto"),("murio","explica"),("Ludwika","explica"),("columna","explica"),("quedaria","señala")],
 [("murio","Ludwika","MURIÓ EN PARÍS,","EN 1849"),("Ludwika","columna","SU HERMANA CRUZÓ","LA FRONTERA"),("columna","quedaria","EN UNA COLUMNA,","EN VARSOVIA")],
 ("quedaria","¿Dónde quedaría","tu corazón?"),"der","fundido","hojas","""
    B = (50, 34, 40)
    q = P.fase(t, TT, ("viaje", "igle"), 2.2)
    P.tit(tp, w, ("PARÍS", "EL VIAJE", "VARSOVIA")[q], AC, m=44)
    u = min(1, max(0, (t - TT["viaje"]) / (TT["igle"] - TT["viaje"]))) if TT else (t % 6.6) / 6.6
    if q == 2:
        u = 1
    tp.poly(P.suave([(62, 304), (110, 266), (200, 286), (290, 252), (380, 272), (430, 266), (430, 344), (250, 354), (70, 346)]), fill=(214, 226, 206), outline=(170, 190, 160), w=3)
    tp.rect(56, 238, 122, 300, fill=(236, 220, 190), outline=B, w=4)
    tp.rect(50, 228, 128, 242, fill=(246, 234, 210), outline=B, w=4)
    tp.poly([(76, 300), (76, 268), (89, 256), (102, 268), (102, 300)], fill=(120, 100, 96))
    tp.rect(382, 214, 442, 290, fill=(236, 206, 170), outline=B, w=4)
    for sx in (384, 428):
        tp.rect(sx, 176, sx + 14, 220, fill=(236, 206, 170), outline=B, w=3)
        tp.poly([(sx - 4, 178), (sx + 7, 152), (sx + 18, 178)], fill=(110, 160, 130), outline=B, w=3)
    tp.poly([(402, 290), (402, 258), (412, 248), (422, 258), (422, 290)], fill=(120, 80, 60))
    pts = [(124 + 250 * k / 20, 276 - 26 * math.sin(math.pi * k / 20) + 5 * math.sin(k)) for k in range(21)]
    for k in range(0, 20, 2):
        tp.line([pts[k], pts[k + 1]], 4, AC if k / 20 < u else (200, 180, 176))
    # la hermana con la capa y el frasco
    k = u * 20
    i = min(19, int(k))
    px = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * (k - i)
    py = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * (k - i)
    if q < 2:
        b = 4 * abs(math.sin(t * 7)) if q == 1 else 0
        tp.poly(P.suave([(px - 26, py + 8), (px - 18, py - 52 - b), (px, py - 66 - b), (px + 18, py - 52 - b), (px + 26, py + 8)]), fill=(96, 60, 110), outline=B, w=4)
        tp.circle(px, py - 72 - b, 17, fill=(240, 200, 170), outline=B, w=3)
        tp.poly(P.suave([(px - 19, py - 66 - b), (px - 14, py - 90 - b), (px + 8, py - 94 - b), (px + 20, py - 76 - b), (px + 10, py - 82 - b), (px - 8, py - 80 - b)]), fill=(120, 74, 46))
    # el frasco grande
    fx, fy = 240, 132
    late = 1 + 0.12 * max(0, math.sin(t * 6)) ** 3
    P.rayos(tp, fx, fy + 4, 66, 84, 14, (250, 200, 190), t, 5)
    tp.rect(fx - 40, fy - 32, fx + 40, fy + 52, fill=(250, 232, 200), outline=B, w=5, r=14)
    tp.rect(fx - 36, fy - 12, fx + 36, fy + 48, fill=(240, 190, 120), r=11)
    tp.rect(fx - 30, fy - 48, fx + 30, fy - 30, fill=(150, 100, 60), outline=B, w=4, r=5)
    P.corazon(tp, fx, fy + 14, 23 * late, (214, 50, 66))
    tp.line([(fx - 28, fy - 18), (fx - 28, fy + 34)], 5, WHITE)
""",size=66,sfx="boom",tit="El corazón de Chopin viajó escondido en un frasco 🫀🎹",alts=("La hermana de Chopin cumplió su último deseo","El corazón de Chopin está en una columna"),
 desc="Chopin murió en París en 1849. Su hermana Ludwika llevó su corazón a Varsovia, en un frasco con alcohol y a escondidas. Está guardado en una columna de la iglesia de la Santa Cruz, y en 2014 lo revisaron especialistas.",q="¿Dónde quedaría tu corazón?",tags="#chopin #piano #varsovia #musicaclasica #curiosidadesdeguitarra",tt={"viaje":"Ludwika","igle":"adentro de"})

v(494,"El cantante que maneja el avión de la gira","azul","rock",
 "¡El cantante de la banda es el que maneja el avión! Es Bruce Dickinson, de Iron Maiden, y es piloto comercial. En dos mil ocho llevó a todo el grupo, con instrumentos y escenario, en un Boeing pintado con el nombre de la banda. ¡Volaba de día y cantaba de noche! ¿Te subirías?",
 ["EL CANTANTE","MANEJA EL AVIÓN","DE LA GIRA"],"Dickinson","maneja","¡ABRÓCHENSE!",
 [(None,109),("llevo",106),("Volaba",103)],[(None,"señala"),("maneja","susto"),("Dickinson","explica"),("llevo","explica"),("Volaba","festeja"),("subirias","señala")],
 [("Dickinson","llevo","BRUCE DICKINSON,","PILOTO COMERCIAL"),("llevo","Volaba","ED FORCE ONE:","EL BOEING DE LA BANDA"),("Volaba","subirias","DE DÍA PILOTO,","DE NOCHE CANTANTE")],
 ("subirias","¿Te subirías","a ese avión?"),"izq","barrido","luces","""
    B = (24, 34, 64)
    n = P.paso(t, TT, "x", dur=0.5)
    P.tit(tp, w, "DE NOCHE, CANTA" if n > 0.5 else "DE DÍA, PILOTO", AC, m=42)
    cie = P.lerp3((150, 208, 246), (44, 40, 92), n)
    tp.rect(34, 82, 446, 360, fill=cie)
    if n > 0.4:
        for i in range(16):
            tp.circle(48 + (i * 71) % 386, 94 + (i * 43) % 90, 1.6 + 1.4 * (0.5 + 0.5 * math.sin(t * 4 + i)), fill=(250, 244, 210))
    for i, (y, s) in enumerate(((128, 1), (206, 0.7), (322, 1.2))):
        x = 470 - ((t * (70 + 30 * i) + i * 170) % 500)
        for a, r in ((-24, 13), (0, 19), (24, 13)):
            if 52 < x + a * s < 428:
                tp.circle(x + a * s, y, r * s, fill=P.lerp3(WHITE, (96, 90, 150), n))
    f = P.giro(236, 224 + 7 * math.sin(t * 2.2), 1, -6 + 2 * math.sin(t * 1.7))
    # ala de atrás, cuerpo, cola, ala de adelante
    tp.poly([f(8, -20), f(66, -74), f(84, -74), f(56, -18)], fill=(170, 180, 204), outline=B, w=4)
    tp.poly([f(-134, -14), f(-176, -78), f(-146, -78), f(-92, -24)], fill=(206, 50, 54), outline=B, w=5)
    tp.poly(P.suave([f(-150, -8), f(-120, -28), f(20, -32), f(120, -30), f(160, -14), f(176, 6), f(150, 24), f(20, 30), f(-90, 26)]), fill=(250, 250, 252), outline=B, w=5)
    tp.poly([f(-140, -4), f(168, 2), f(166, 12), f(-126, 10)], fill=(206, 50, 54))
    tp.poly([f(-20, 8), f(-86, 74), f(-60, 76), f(44, 12)], fill=(200, 208, 226), outline=B, w=5)
    tp.ellipse(f(-34, 44)[0] - 24, f(-34, 44)[1] - 12, f(-34, 44)[0] + 24, f(-34, 44)[1] + 12, fill=(120, 130, 160), outline=B, w=4)
    for i in range(8):
        tp.circle(*f(-92 + i * 22, -13), 6, fill=(255, 224, 130) if n > 0.5 else (110, 160, 220), outline=B, w=2)
    # cabina con el piloto
    tp.poly(P.suave([f(108, -29), f(140, -26), f(160, -12), f(136, -4), f(108, -6)]), fill=(150, 214, 246), outline=B, w=4)
    px, py = f(128, -20)
    tp.circle(px, py, 13, fill=(240, 200, 166), outline=B, w=3)
    if n > 0.5:
        tp.poly(P.suave([(px - 14, py + 6), (px - 15, py - 8), (px, py - 17), (px + 13, py - 8), (px + 4, py - 8), (px - 8, py - 6)]), fill=(140, 90, 50))
    else:
        tp.poly([(px - 14, py - 6), (px - 13, py - 16), (px + 11, py - 16), (px + 13, py - 6)], fill=(30, 44, 90), outline=B, w=2)
        tp.line([(px - 2, py - 5), (px + 18, py - 4)], 4, (20, 26, 50))
    if n > 0.5:
        P.notas(tp, t, 300, 430, 150, 96, 4, (255, 214, 90), 0.8)
        g = P.giro(92, 322, 0.9, 20 + 6 * math.sin(t * 5))
        tp.line([g(0, 0), g(0, 46)], 9, B)
        tp.circle(*g(0, -8), 17, fill=(190, 196, 210), outline=B, w=4)
        for s in (-1, 1):
            tp.line([g(-10, -8 + s * 6), g(10, -8 + s * 6)], 2, B)
    else:
        for i in range(3):
            x = 60 + i * 34
            tp.line([(x, 326), (x + 20, 326)], 5, WHITE)
""",size=66,sfx="boom",tit="El cantante de Iron Maiden maneja el avión ✈️🤘",alts=("De día piloto, de noche cantante","Bruce Dickinson y el avión de la banda"),
 desc="Bruce Dickinson, cantante de Iron Maiden, es piloto comercial. En la gira de 2008 llevó a la banda y los equipos en el Ed Force One, un Boeing 757; más adelante usaron un 747.",q="¿Te subirías a ese avión?",tags="#ironmaiden #brucedickinson #heavymetal #avion #curiosidadesdeguitarra",tt={"x":"cantaba"})

v(495,"El cómic con sangre de verdad","naranja","rock",
 "¡Este cómic está impreso con sangre de verdad! En mil novecientos setenta y siete, los cuatro de Kiss se sacaron sangre. Una enfermera juntó los tubitos, y los volcaron en la tinta roja de la imprenta. ¡Hasta firmó un escribano! Fue la historieta de Marvel sobre la banda. ¿Vos la leerías?",
 ["ESTE CÓMIC","TIENE SANGRE","DE VERDAD"],"Kiss","sangre","¡PUAJ!",
 [(None,83),("enfermera",111),("escribano",107)],[(None,"señala"),("sangre","susto"),("Kiss","explica"),("enfermera","explica"),("escribano","festeja"),("leerias","señala")],
 [("Kiss","enfermera","LOS CUATRO DE KISS,","AÑO 1977"),("enfermera","escribano","SANGRE EN LA","TINTA ROJA"),("escribano","leerias","CON FIRMA","DE ESCRIBANO")],
 ("leerias","¿Vos la","leerías?"),"der","persiana","luces","""
    B = (52, 28, 14)
    k = P.fase(t, TT, ("tinta", "firma"), 2.0)
    P.tit(tp, w, ("4 TUBITOS", "A LA TINTA ROJA", "CERTIFICADO")[k], AC, m=42)
    # tacho de tinta
    x, y = 126, 276
    tp.rect(x - 72, y - 46, x + 72, y + 74, fill=(120, 126, 140), outline=B, w=5, r=8)
    tp.rect(x - 60, y - 4, x + 60, y + 48, fill=(250, 246, 238), outline=B, w=3, r=4)
    tp.text(x, y + 12, "TINTA", "arialblack", 25, B)
    tp.text(x, y + 36, "ROJA", "arialblack", 23, (210, 40, 40))
    tp.ellipse(x - 72, y - 66, x + 72, y - 26, fill=(200, 34, 40), outline=B, w=5)
    tp.arc(x + 10 * math.sin(t * 2), y - 46, 26, 200, 330, 4, (240, 120, 110))
    # los cuatro tubitos
    for i in range(4):
        incl = smooth(min(1, max(0, (t - (TT["tinta"] if TT else 2.0) - i * 0.25) / 0.5))) if (k >= 1 or not TT) else 0
        incl = 1 if k == 2 else incl if k == 1 else 0
        f = P.giro(60 + i * 44, 134 + 3 * math.sin(t * 3 + i), 1, 0 + 118 * incl * (1 if i < 2 else -1))
        tp.poly([f(-10, -38), f(10, -38), f(10, 26), f(6, 34), f(-6, 34), f(-10, 26)], fill=(236, 244, 250), outline=B, w=4)
        if k < 2:
            top = -14 + 44 * incl
            if top < 28:
                tp.poly([f(-7, top), f(7, top), f(7, 25), f(4, 30), f(-4, 30), f(-7, 25)], fill=(210, 30, 40))
        tp.poly([f(-13, -46), f(13, -46), f(13, -36), f(-13, -36)], fill=((230, 60, 60), (70, 110, 210), (240, 190, 60), (120, 180, 90))[i], outline=B, w=3)
        if 0.6 < incl and k == 1:
            u = (t * 2.2 + i * 0.3) % 1
            gx, gy = 60 + i * 44, 160 + 56 * u
            tp.poly(P.suave([(gx, gy - 11), (gx - 7, gy + 2), (gx, gy + 9), (gx + 7, gy + 2)]), fill=(210, 30, 40), outline=B, w=2)
    # el cómic
    g = P.giro(342, 224, 1, 5 + 2 * math.sin(t * 2.4))
    tp.poly([g(-84, -124), g(90, -124), g(90, 126), g(-84, 126)], fill=(230, 200, 150), outline=B, w=4)
    tp.poly([g(-90, -128), g(84, -128), g(84, 122), g(-90, 122)], fill=(255, 206, 70), outline=B, w=5)
    tp.poly([g(-90, -128), g(84, -128), g(84, -72), g(-90, -72)], fill=(214, 44, 44), outline=B, w=5)
    tp.text(*g(-3, -100), "HISTORIETA", "arialblack", 23, WHITE)
    for i in range(4):
        cx, cy = g(-48 + (i % 2) * 90, -24 + (i // 2) * 84)
        tp.circle(cx, cy, 31, fill=(24, 22, 26))
        tp.ellipse(cx - 21, cy - 23, cx + 21, cy + 26, fill=(250, 250, 250))
        for s in (-1, 1):
            if i == 0:
                tp.poly([(cx + s * 9, cy - 16), (cx + s * 13, cy - 5), (cx + s * 9, cy + 5), (cx + s * 5, cy - 5)], fill=(24, 22, 26))
            elif i == 1:
                tp.circle(cx + s * 9, cy - 5, 7, fill=(180, 186, 200))
            elif i == 2:
                tp.poly([(cx + s * 3, cy - 2), (cx + s * 10, cy - 15), (cx + s * 18, cy - 4), (cx + s * 9, cy + 3)], fill=(24, 22, 26))
            else:
                tp.circle(cx + s * 9, cy - 5, 7, fill=(80, 160, 90))
        tp.line([(cx - 8, cy + 14), (cx + 8, cy + 14)], 4, (210, 30, 40))
    if k == 2:
        z = P.giro(388, 316, 1 + 0.04 * math.sin(t * 7), -14)
        tp.poly([z(-52, -26), z(52, -26), z(52, 26), z(-52, 26)], fill=(255, 250, 240), outline=(40, 120, 70), w=6)
        tp.text(*z(0, 0), "¡POSTA!", "arialblack", 19, (40, 120, 70))
""",size=68,sfx="buzz",tit="Este cómic está impreso con sangre de verdad 🩸📖",alts=("Kiss puso su sangre en una historieta","La tinta más rockera de la historia"),
 desc="En 1977, los cuatro integrantes de Kiss donaron sangre para mezclarla con la tinta roja del cómic que Marvel hizo sobre ellos. Una enfermera la extrajo y un escribano certificó el proceso.",q="¿Vos la leerías?",tags="#kiss #rock #marvel #comics #curiosidadesdeguitarra",tt={"tinta":"los volcaron","firma":"firmo"})
