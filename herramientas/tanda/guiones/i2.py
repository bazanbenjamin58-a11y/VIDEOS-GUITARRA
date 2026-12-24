v(400,"El globo de plomo que voló","naranja","rock",
 "¡Led Zeppelin se llama así por una burla! Cuando Jimmy Page armaba la banda, le dijeron que iba a caer como un globo de plomo. En inglés, plomo lleva una a; su manager la sacó, para que lo pronunciaran bien. ¡Y ese globo voló altísimo! ¿Tu tema favorito?",
 ["LED ZEPPELIN SE","LLAMA ASÍ POR","¡UNA BURLA!"],"Cuando","burla","¡SE REÍAN!",
 [(None,109),("ingles",141),("ese",103)],[(None,"señala"),("burla","susto"),("Cuando","explica"),("ingles","explica"),("ese","festeja"),("Tu tema","señala")],
 [("Cuando","ingles","VA A CAER COMO UN","GLOBO DE PLOMO"),("ingles","ese","LE SACARON LA A:","DE LEAD A LED"),("ese","Tu tema","¡Y EL GLOBO","VOLÓ ALTÍSIMO!")],
 ("Tu tema","¿Cuál es tu","tema favorito?"),"izq","barrido","luces","""
    u = P.paso(t, TT, "s", dur=0.9)
    al = P.paso(t, TT, "v", dur=1.3)
    P.tit(tp, w, "LED ZEPPELIN" if u > 0.5 else "GLOBO DE PLOMO", AC)
    B, gris = (30, 32, 46), (140, 148, 164)
    tp.rect(28, 78, 452, 362, fill=(152, 208, 246))
    for i, (x, y) in enumerate(((92, 118), (384, 126), (330, 250))):
        x += 10 * math.sin(t * 0.8 + i)
        for dx, r in ((-18, 12), (0, 18), (19, 13)):
            tp.circle(x + dx, y, r, fill=WHITE)
    tp.rect(28, 334, 452, 362, fill=(116, 176, 98))
    for i in range(6):
        x = 44 + i * 70
        H = 20 + 9 * (i * 7 % 3)
        tp.rect(x, 336 - H, x + 40, 344, fill=((240, 196, 130), (232, 150, 120), (206, 214, 226))[i % 3], outline=B, w=3)
        tp.poly([(x - 5, 336 - H), (x + 20, 320 - H), (x + 45, 336 - H)], fill=(186, 70, 54), outline=B, w=3)
    cy = 246 - 74 * al + 4 * math.sin(t * 2.4)
    f = P.giro(240, cy, 1, 12 * (1 - al) - 8 * al)
    for s in (-1, 1):
        tp.poly([f(-100, s * 24), f(-164, s * 62), f(-186, s * 60), f(-150, s * 6)], fill=(98, 104, 120), outline=B, w=4)
    tp.poly([f(-34, 46), f(34, 46), f(26, 70), f(-26, 70)], fill=(214, 92, 40), outline=B, w=4)
    for d in (-14, 0, 14):
        tp.circle(*f(d, 58), 4, fill=(255, 236, 170))
    tp.poly(P.suave([f(-168, 0), f(-120, -38), f(0, -54), f(110, -42), f(166, 0), f(110, 42), f(0, 54), f(-120, 38)]), fill=gris, outline=B, w=5)
    tp.poly(P.suave([f(-120, -26), f(0, -42), f(108, -30), f(0, -30)]), fill=(186, 194, 208))
    for x in (-112, -96, 98, 114):
        for y in (-22, 0, 22):
            tp.circle(*f(x, y), 3.6, fill=(98, 104, 120))
    for c, a, b in (("L", -66, -46), ("E", -22, 0), ("D", 66, 46)):
        x, y = f(a + (b - a) * u, 4)
        tp.text(x, y, c, "arialblack", 50, B)
    x, y = f(22, 4)
    if u < 0.98:
        yy = y + 190 * u * u
        if yy < 330:
            tp.text(x + 30 * u, yy, "A", "arialblack", 50 - 16 * u, (214, 50, 40) if u > 0.02 else B)
""",size=68,sfx="boom",tit="Led Zeppelin se llama así por una burla 🎈🎸",alts=("El globo de plomo que voló altísimo","La letra que le sacaron al nombre"),
 desc="A Jimmy Page le bromearon con que su banda nueva iba a caer como un zepelín de plomo (lead, en inglés). El manager Peter Grant sacó la a para que nadie lo pronunciara mal: Led Zeppelin.",q="¿Cuál es tu tema favorito?",tags="#ledzeppelin #jimmypage #rock #guitarra #curiosidadesdeguitarra",tt={'s': 'saco', 'v': 'volo'})

v(401,"Un scratch de DJ sin DJ","lima","rock",
 "¡Esta guitarra suena como un DJ haciendo scratch, y no hay ningún DJ! Tom Morello, de Rage Against the Machine, apaga un micrófono y deja el otro a pleno. Después mueve la llave, rápido, mientras frota las cuerdas. ¡Una perilla y una llave, nada más! ¿Lo probaste alguna vez?",
 ["TU GUITARRA","PUEDE SONAR","COMO UN DJ"],"Tom","ningun","¡SIN DJ!",
 [(None,86),("Despues",96),("perilla",103)],[(None,"señala"),("ningun","susto"),("Tom","explica"),("Despues","explica"),("perilla","festeja"),("probaste","señala")],
 [("Tom","Despues","UN MICRÓFONO EN CERO,","EL OTRO A PLENO"),("Despues","perilla","MOVÉ LA LLAVE","RAPIDÍSIMO"),("perilla","probaste","ALCANZA CON UNA","PERILLA Y UNA LLAVE")],
 ("probaste","¿Lo probaste","alguna vez?"),"der","persiana","luces","""
    P.tit(tp, w, "SCRATCH SIN DJ", AC)
    B = (16, 20, 20)
    on = (t * 6.4) % 2 < 1
    x, y = 132, 188
    tp.circle(x, y, 96, fill=(242, 234, 206), outline=(150, 142, 112), w=6)
    tp.text(x, y - 68, "0", "arialblack", 34, (190, 60, 50) if not on else (170, 160, 130))
    tp.text(x, y + 70, "10", "arialblack", 34, (40, 150, 60) if on else (170, 160, 130))
    for d in (-70, 70):
        tp.circle(x + d, y, 7, fill=(150, 142, 112))
        tp.line([(x + d - 4, y - 3), (x + d + 4, y + 3)], 2, B)
    tp.circle(x, y, 27, fill=(196, 202, 212), outline=B, w=4)
    tp.circle(x, y, 17, fill=(120, 126, 140))
    yy = y + (40 if on else -40)
    tp.line([(x, y), (x, yy)], 18, B)
    tp.line([(x, y), (x, yy)], 11, (214, 220, 230))
    tp.circle(x, yy, 17, fill=(255, 176, 60), outline=B, w=4)
    P.disco(tp, 344, 190, 96, (255, 96, 70), 0.10 * math.sin(t * 20), 1)
    m = 9 * math.sin(t * 20)
    tp.poly(P.suave([(338 + m, 118), (352 + m, 112), (368 + m, 122), (384 + m, 128), (404 + m, 96), (418 + m, 104), (400 + m, 150), (374 + m, 172), (356 + m, 168), (350 + m, 186), (338 + m, 184)]), fill=(240, 194, 156), outline=B, w=4)
    for i in range(35):
        q = (i - t * 16) % 6
        a = 34 * abs(math.sin(i * 1.7)) + 8 if q < 3 else 3
        xx = 36 + i * 12
        tp.line([(xx, 326 - a), (xx, 326 + a)], 6, AC if q < 3 else (70, 92, 70))
""",size=66,sfx="boom",tit="Hacé sonar tu guitarra como un DJ 🎧🎸",alts=("El truco de la llave de Tom Morello","Scratch de guitarra sin ningún pedal"),
 desc="Tom Morello baja a cero el volumen de un micrófono, deja el otro al máximo y mueve la llave selectora como un interruptor mientras frota las cuerdas. Funciona en guitarras con un volumen para cada micrófono, como una Les Paul.",q="¿Lo probaste alguna vez?",tags="#tommorello #rageagainstthemachine #trucosdeguitarra #guitarra #curiosidadesdeguitarra")

v(402,"Veintitrés veces le dijeron que no","rojo","rock",
 "¡Veintitrés discográficas le dijeron que no a Joan Jett! Nadie quería publicar su disco. ¿Y qué hizo? ¡Fundó su propio sello! Lo llamó Blackheart, corazón negro. Un tiempo después, I Love Rock and Roll estuvo siete semanas en el número uno. ¿A vos alguna vez te dijeron que no?",
 ["23 DISCOGRÁFICAS","LE DIJERON QUE","¡NO!"],"Nadie","no","¡23 VECES!",
 [(None,83),("Fundo",87),("tiempo",91)],[(None,"señala"),("no","susto"),("Nadie","explica"),("Fundo","festeja"),("tiempo","explica"),("A vos","señala")],
 [("Nadie","Fundo","NADIE QUERÍA","PUBLICAR SU DISCO"),("Fundo","tiempo","FUNDÓ SU SELLO:","BLACKHEART"),("tiempo","A vos","7 SEMANAS EN EL","NÚMERO 1")],
 ("A vos","¿Y a vos te","dijeron que no?"),"izq","circulo","luces","""
    c = P.tramo(t, TT, "x", 2.3, 4.4)
    n = min(23, int(c / 1.9 * 23) + 1)
    B = (50, 20, 26)
    P.tit(tp, w, "%d VECES NO" % n if c < 2.3 else "¡NÚMERO 1!", AC, m=40)
    if c < 2.3:
        for i in range(n):
            a, b = i % 6, i // 6
            s = min(1, (n - i) * 0.34 + 0.2)
            x, y = 78 + a * 66 + (8 if b % 2 else 0), 116 + b * 66
            q = P.giro(x, y, s, (i * 37) % 13 - 6)
            tp.poly([q(-30, -21), q(30, -21), q(30, 21), q(-30, 21)], fill=(255, 248, 230), outline=B, w=3)
            tp.line([q(-30, -21), q(0, 3), q(30, -21)], 3, (206, 186, 160))
            tp.text(x, y + 3, "NO", "arialblack", 24 * s, (222, 36, 44))
        if n == 23:
            tp.text(434, 314, "✗", "arialblack", 1, B)
    else:
        k = smooth(min(1, (c - 2.3) / 0.35))
        P.rayos(tp, 244, 222, 118 * k, 140 * k, 18, (255, 170, 80), t, 7)
        P.disco(tp, 244, 222, 114 * k, (222, 40, 48), t, 0.6)
        P.corazon(tp, 244, 222, 30 * k, (24, 18, 24))
        for d in (-1, 1):
            P.nota(tp, 244 + d * 168, 200 + 12 * math.sin(t * 5 + d), 1.0 * k, (222, 40, 48))
            tp.text(244 + d * 168, 300 + 8 * math.sin(t * 5 + d), "1", "arialblack", 62 * k, B)
""",size=66,sfx="boom",tit="23 discográficas le dijeron que no 🖤🎸",alts=("Joan Jett se fundó su propio sello","De 23 rechazos al número 1"),
 desc="A Joan Jett la rechazaron 23 discográficas, así que con su productor Kenny Laguna fundó Blackheart Records. En 1982, I Love Rock 'n' Roll estuvo siete semanas en el número 1 de Estados Unidos.",q="¿A vos alguna vez te dijeron que no?",tags="#joanjett #iloverocknroll #rock #guitarra #curiosidadesdeguitarra",tt={'x': 'siete semanas'})

v(403,"La guitarra que no tenía curvas","naranja","blues",
 "¿Quién dijo que una guitarra tiene que tener curvas? ¡Bo Diddley la hizo cuadrada! De chico, en la escuela, armó una con forma de caja, como las que se hacían con cajas de cigarros. En mil novecientos cincuenta y ocho, Gretsch se la fabricó. ¿Vos tocarías con una así?",
 ["¿QUIÉN DIJO QUE","TENÍA QUE TENER","CURVAS?"],"chico","cuadrada","¡CUADRADA!",
 [(None,80),("cajas",161),("Gretsch",88)],[(None,"señala"),("cuadrada","susto"),("chico","explica"),("cajas","explica"),("Gretsch","festeja"),("Vos","señala")],
 [("chico","cajas","LA ARMÓ DE CHICO","EN LA ESCUELA"),("cajas","Gretsch","COMO LAS GUITARRAS","DE CAJA DE CIGARROS"),("Gretsch","Vos","EN 1958 SE LA","FABRICÓ GRETSCH")],
 ("Vos","¿Tocarías","con una así?"),"der","fundido","notas","""
    P.tit(tp, w, "¿CURVAS? NO, GRACIAS", AC, m=36)
    u = P.paso(t, TT, "x", dur=0.6)
    B = (40, 22, 14)
    C = [(-96, 0), (-84, -56), (-38, -72), (6, -48), (42, -58), (76, -34), (84, 0), (76, 34), (42, 58), (6, 48), (-38, 72), (-84, 56)]
    R = [(-104, 0), (-104, -62), (-42, -62), (6, -62), (44, -62), (92, -62), (92, 0), (92, 62), (44, 62), (6, 62), (-42, 62), (-104, 62)]
    S = P.suave(C, 6)
    L = [tuple(R[i][j] + (R[(i + 1) % 12][j] - R[i][j]) * k / 6 for j in (0, 1)) for i in range(12) for k in range(6)]
    f = P.giro(146, 212 + 4 * math.sin(t * 3), 1, -7)
    P.rayos(tp, 146, 212, 112, 128, 16, (255, 220, 150), t, 7)
    tp.poly([f(80, -11), f(256, -9), f(256, 9), f(80, 11)], fill=(96, 56, 34), outline=B, w=4)
    tp.poly([f(254, -13), f(306, -18), f(306, 18), f(254, 13)], fill=(214, 50, 44), outline=B, w=4)
    for i in range(7):
        tp.line([f(108 + i * 22, -9), f(108 + i * 22, 9)], 3, (230, 220, 200))
    tp.poly([f(a + (c - a) * u, b + (d - b) * u) for (a, b), (c, d) in zip(S, L)], fill=(214, 50, 44), outline=B, w=6)
    for x in (-22, 30):
        tp.poly([f(x - 9, -26), f(x + 9, -26), f(x + 9, 26), f(x - 9, 26)], fill=(236, 236, 240), outline=B, w=3)
    tp.poly([f(-66, -24), f(-52, -24), f(-52, 24), f(-66, 24)], fill=(200, 160, 80), outline=B, w=3)
    for j in range(4):
        y = -7.5 + j * 5
        tp.line([f(-58, y), f(300, y * 0.8)], 2, (250, 244, 230))
    for j, (a, b) in enumerate(((262, -24), (280, -26), (298, -28), (262, 24), (280, 26), (298, 28))):
        tp.circle(*f(a, b), 5, fill=(220, 220, 226), outline=B, w=2)
    s = P.giro(364, 306, 1, 5)
    tp.poly([s(-70, -40), s(70, -40), s(70, 40), s(-70, 40)], fill=(206, 156, 92), outline=B, w=5)
    tp.poly([s(-70, -40), s(70, -40), s(70, -24), s(-70, -24)], fill=(178, 124, 66), outline=B, w=4)
    tp.text(364, 312, "CIGARROS", "arialblack", 21, (150, 44, 30))
    tp.line([s(-54, 28), s(54, 28)], 4, (150, 44, 30))
""",size=66,sfx="boom",tit="¿Quién dijo que tenía que tener curvas? 🟥🎸",alts=("La guitarra cuadrada de Bo Diddley","De una caja de cigarros al rock and roll"),
 desc="Bo Diddley armó su primera guitarra rectangular en la escuela, en Chicago, siguiendo la tradición de las guitarras hechas con cajas de cigarros. En 1958 Gretsch le fabricó la suya.",q="¿Vos tocarías con una así?",tags="#bodiddley #gretsch #rockandroll #guitarra #curiosidadesdeguitarra",tt={'x': 'cuadrada'})

v(404,"La palanca que inventó un mecánico de motos","turquesa","rock",
 "¡Esta palanca de guitarra la inventó un mecánico de motos! Paul Bigsby corría carreras y fabricaba sus propias piezas. Un día, Merle Travis le llevó un vibrato que desafinaba. En vez de arreglarlo, ¡hizo uno nuevo! Y adentro puso un resorte… ¡de moto! ¿Tu guitarra tiene palanca?",
 ["LA INVENTÓ UN","MECÁNICO DE","¡MOTOS!"],"Paul","motos","¡DE MOTOS!",
 [(None,106),("Merle",96),("vez",80)],[(None,"señala"),("motos","susto"),("Paul","explica"),("Merle","explica"),("vez","festeja"),("Tu guitarra","señala")],
 [("Paul","Merle","PAUL BIGSBY CORRÍA","Y HACÍA SUS PIEZAS"),("Merle","vez","MERLE TRAVIS:","ESTO DESAFINA"),("vez","Tu guitarra","HIZO UNO NUEVO","CON RESORTE DE MOTO")],
 ("Tu guitarra","¿La tuya","tiene palanca?"),"izq","barrido","luces","""
    P.tit(tp, w, "DE LA MOTO AL ROCK", AC, m=38)
    B, res = (20, 34, 40), (244, 124, 40)

    def resorte(x0, y0, x1, y1, a, n=6, g=6):
        L = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        pts = [(x0 + ux * L * i / (n * 6) - uy * a * math.sin(i * math.pi / 3), y0 + uy * L * i / (n * 6) + ux * a * math.sin(i * math.pi / 3)) for i in range(n * 6 + 1)]
        tp.line(pts, g + 5, B)
        tp.line(pts, g, res)
    b = 2.4 * math.sin(t * 22)
    for i in range(5):
        x = 42 + (i * 46 - t * 170) % 190
        tp.line([(x, 344), (min(228, x + 24), 344)], 5, (170, 190, 190))
    for x in (78, 196):
        tp.circle(x, 300, 35, fill=(40, 48, 56), outline=B, w=4)
        tp.circle(x, 300, 23, fill=(230, 236, 238))
        for j in range(4):
            q = t * 12 + j * math.pi / 4
            tp.line([(x - 22 * math.cos(q), 300 - 22 * math.sin(q)), (x + 22 * math.cos(q), 300 + 22 * math.sin(q))], 3, (120, 130, 140))
        tp.circle(x, 300, 6, fill=B)
    tp.line([(196, 300), (174, 216 + b)], 9, (170, 178, 188))
    tp.line([(78, 300), (132, 290 + b), (160, 236 + b)], 8, (190, 50, 44))
    resorte(84, 288, 92, 236 + b, 8, 4, 5)
    tp.poly(P.suave([(112, 262 + b), (150, 256 + b), (160, 296 + b), (118, 300 + b)]), fill=(196, 202, 210), outline=B, w=4)
    tp.poly(P.suave([(118, 238 + b), (138, 216 + b), (172, 218 + b), (180, 240 + b), (150, 254 + b)]), fill=(214, 60, 50), outline=B, w=4)
    tp.poly(P.suave([(62, 232 + b), (84, 220 + b), (122, 230 + b), (116, 246 + b), (76, 246 + b)]), fill=(46, 40, 44), outline=B, w=4)
    tp.line([(172, 216 + b), (166, 192 + b), (142, 188 + b)], 7, B)
    tp.circle(186, 222 + b, 11, fill=(255, 236, 160), outline=B, w=3)
    for j in range(3):
        q = (t * 1.8 + j / 3) % 1
        tp.circle(50 - 6 * q + 0, 306 - 26 * q, 4 + 8 * q, fill=P.lerp3((160, 170, 176), (250, 250, 240), q))
    tp.text(138, 128, "RESORTE", "arialblack", 28, res)
    tp.line([(92, 150), (88, 214)], 5, res)
    tp.poly([(78, 206), (98, 206), (88, 224)], fill=res)
    tp.poly([(240, 150), (262, 136), (262, 144), (276, 144), (276, 156), (262, 156), (262, 164)][::-1], fill=(255, 253, 245))
    a = 9 * math.sin(t * 5)
    tp.poly(P.suave([(250, 116), (330, 92), (446, 92), (450, 230), (446, 356), (330, 352), (252, 330), (268, 224)]), fill=(232, 146, 58), outline=B, w=5)
    tp.poly([(344, 150), (430, 150), (424, 300), (350, 300)], fill=(206, 214, 222), outline=B, w=4)
    tp.poly([(362, 176), (412, 176), (408, 280), (366, 280)], fill=(232, 146, 58), outline=B, w=3)
    for j in range(6):
        y0 = 142 + j * 3.4
        tp.line([(262 + j * 2, 176 + j * 13), (352, 164 + j * 12)], 2.4, (250, 250, 250))
    tp.rect(338, 156, 356, 236, fill=(170, 178, 190), outline=B, w=4, r=8)
    resorte(388, 296, 388, 252 + a, 13, 4, 6)
    tp.poly([(376, 244 + a), (402, 244 + a), (402, 254 + a), (376, 254 + a)], fill=(170, 178, 190), outline=B, w=3)
    tp.line([(390, 246 + a), (352, 222 + a * 0.7), (300, 284 + a * 2.2)], 13, B)
    tp.line([(390, 246 + a), (352, 222 + a * 0.7), (300, 284 + a * 2.2)], 7, (226, 232, 240))
    tp.circle(300, 284 + a * 2.2, 11, fill=(250, 248, 240), outline=B, w=3)
""",size=64,sfx="boom",tit="La palanca que inventó un mecánico de motos 🏍️🎸",alts=("El vibrato que tenía un resorte de moto","Paul Bigsby: de las carreras al rock"),
 desc="Paul Bigsby era mecánico y corredor de motos. Hacia 1951, cuando Merle Travis le llevó un vibrato que desafinaba, prefirió diseñar uno nuevo. El primer resorte salió, según se cuenta, de una pieza de moto.",q="¿Tu guitarra tiene palanca?",tags="#bigsby #vibrato #guitarraelectrica #guitarra #curiosidadesdeguitarra")

v(405,"La traba que salvó a la palanca","cian","rock",
 "¿La palanca te desafina la guitarra? A Floyd Rose también. Tocaba en una banda, usaba la palanca a lo Hendrix, y terminaba desafinado. Su idea fue simple: ¡trabar las cuerdas en las dos puntas! Si no se mueven, no se desafinan. ¿Te animás a cambiarle las cuerdas?",
 ["SI LA PALANCA","TE DESAFINA, HAY","UNA SOLUCIÓN"],"Floyd","desafina","¡DESAFINADA!",
 [(None,103),("idea",111),("mueven",88)],[(None,"señala"),("desafina","susto"),("Floyd","explica"),("idea","festeja"),("mueven","explica"),("Te animas","señala")],
 [("Floyd","idea","A FLOYD ROSE LE","PASABA LO MISMO"),("idea","mueven","TRABÓ LAS CUERDAS","EN LAS DOS PUNTAS"),("mueven","Te animas","SI NO SE MUEVEN,","NO SE DESAFINAN")],
 ("Te animas","¿Te animás a","cambiarle cuerdas?"),"der","persiana","luces","""
    P.tit(tp, w, "DOBLE TRABA", AC)
    B = (10, 12, 18)
    s = math.sin(t * 9) * (1 if t % 3 < 1.7 else 0)
    cx, cy = 240, 172
    tp.poly([(cx + 84 * math.cos(math.radians(a)), cy + 84 * math.sin(math.radians(a))) for a in range(-160, -19, 5)] + [(cx + 20, cy), (cx - 20, cy)], fill=(40, 46, 62), outline=(90, 100, 126), w=4)
    for a in range(-150, -29, 20):
        q = math.radians(a)
        tp.line([(cx + 64 * math.cos(q), cy + 64 * math.sin(q)), (cx + 76 * math.cos(q), cy + 76 * math.sin(q))], 4, (80, 230, 120) if a == -90 else (150, 160, 184))
    q = math.radians(-90 + 40 * s)
    ok = abs(s) < 0.15
    tp.line([(cx, cy - 4), (cx + 68 * math.cos(q), cy + 68 * math.sin(q))], 5, (80, 230, 120) if ok else (255, 120, 80))
    tp.circle(cx, cy - 4, 8, fill=WHITE)
    tp.rect(28, 212, 452, 310, fill=(112, 66, 40))
    tp.rect(28, 212, 452, 218, fill=(150, 96, 60))
    for i in range(7):
        x = 134 + i * 34
        tp.line([(x, 212), (x, 310)], 5, (206, 212, 224))
    for j in range(6):
        y = 224 + j * 15
        a = 5 * s
        tp.line([(34, y), (92, y)] + [(92 + 254 * k / 24, y + a * math.sin(k * math.pi / 24) * math.sin(k + t * 40)) for k in range(25)] + [(352, y)], 3 + (5 - j) * 0.3 if j < 5 else 3, (236, 240, 250))
    for x0, x1 in ((60, 108), (342, 420)):
        for j in range(3):
            y = 216 + j * 31
            tp.rect(x0, y, x1, y + 28, fill=(30, 34, 46), outline=AC, w=4, r=5)
            tp.circle((x0 + x1) / 2, y + 14, 8, fill=(190, 198, 214))
            tp.poly([((x0 + x1) / 2 + 5 * math.cos(k * math.pi / 3), y + 14 + 5 * math.sin(k * math.pi / 3)) for k in range(6)], fill=B)
    f = P.giro(404, 300, 1, 10 * s)
    tp.line([f(0, 0), f(-20, 22), f(-116, 40)], 13, B)
    tp.line([f(0, 0), f(-20, 22), f(-116, 40)], 7, (224, 230, 242))
    tp.circle(*f(-116, 40), 10, fill=WHITE)
    for x in (84, 440):
        tp.rect(x - 15, 178, x + 15, 200, fill=(255, 208, 80), outline=B, w=3, r=4) if x < 200 else None
    tp.arc(84, 178, 9, 180, 360, 5, (255, 208, 80))
    tp.rect(367, 178, 397, 200, fill=(255, 208, 80), outline=B, w=3, r=4)
    tp.arc(382, 178, 9, 180, 360, 5, (255, 208, 80))
""",size=66,sfx="magia",tit="¿La palanca te desafina la guitarra? 🔒🎸",alts=("El invento que trabó las cuerdas","Por qué el Floyd Rose no se desafina"),
 desc="Floyd Rose tocaba en una banda y se cansó de desafinarse con la palanca. A fines de los 70 ideó un sistema que traba las cuerdas en la cejuela y en el puente, y lo patentó en 1979.",q="¿Te animás a cambiarle las cuerdas a un Floyd?",tags="#floydrose #guitarraelectrica #palanca #guitarra #curiosidadesdeguitarra")

v(406,"El pedal que vale más que tu guitarra","oro","blues",
 "¡Este pedalcito vale más que tu guitarra! Se llama Klon Centaur. Bill Finnegan armó unos ocho mil, y tapó el circuito con una resina negra para que nadie lo copiara. Cuando dejó de hacerlos, el precio explotó: ¡más de cinco mil dólares! ¿Vos cuánto pagarías por un pedal?",
 ["ESTE PEDAL VALE","MÁS QUE TODA","TU GUITARRA"],"llama","guitarra","¡CARÍSIMO!",
 [(None,87),("resina",111),("precio",83)],[(None,"señala"),("guitarra","susto"),("llama","explica"),("resina","explica"),("precio","festeja"),("Vos","señala")],
 [("llama","resina","KLON CENTAUR: SE","HICIERON 8.000"),("resina","precio","CIRCUITO TAPADO","CON RESINA NEGRA"),("precio","Vos","HOY CUESTA MÁS DE","5.000 DÓLARES")],
 ("Vos","¿Cuánto","pagarías vos?"),"izq","circulo","luces","""
    P.tit(tp, w, "¿ORO? NO, UN PEDAL", AC, m=38)
    B, oro = (34, 24, 10), (226, 176, 62)
    sube, cae = t % 3.6 - 0.54, t % 3.6 - 0.18
    if TT:
        sube, cae = t - 0.2 if t < TT["l"] - 0.1 else t - TT["p"] + 0.1, t - TT["r"] + 0.1
    precio = int(230 + 4800 * smooth(min(1, max(0, sube / 1.4))))
    P.rayos(tp, 160, 224, 128, 146, 16, (120, 94, 40), t, 7)
    tp.rect(72, 92, 248, 358, fill=oro, outline=B, w=5, r=12)
    tp.rect(82, 102, 238, 348, outline=(250, 216, 120), w=3, r=8)
    for i, a in enumerate((-40, 20, 70)):
        x = 112 + i * 48
        q = math.radians(-90 + a + 14 * math.sin(t * 2 + i))
        tp.circle(x, 142, 20, fill=(120, 34, 36), outline=B, w=4)
        tp.line([(x, 142), (x + 16 * math.cos(q), 142 + 16 * math.sin(q))], 4, WHITE)
        tp.text(x, 178, ("GAIN", "TONO", "VOL")[i], "arialblack", 14, B)
    tp.line([(160 + 27 * math.cos(math.radians(a)), 232 - 30 * math.sin(math.radians(a))) for a in range(-52, 233, 12)], 15, (150, 104, 30))
    for a in (-30, 10, 50, 130, 170, 210):
        tp.circle(160 + 27 * math.cos(math.radians(a)), 232 - 30 * math.sin(math.radians(a)), 2.6, fill=(250, 216, 120))
    tp.circle(160, 312, 24, fill=(206, 212, 222), outline=B, w=4)
    tp.circle(160, 312, 14, fill=(236, 240, 246))
    tp.circle(212, 282, 8, fill=(255, 70, 50) if t % 0.8 < 0.5 else (120, 30, 24), outline=B, w=3)
    tp.rect(284, 92, 446, 214, fill=(40, 120, 74), outline=(20, 60, 40), w=4, r=8)
    for i in range(5):
        y = 108 + i * 22
        tp.line([(294, y), (330 + 20 * (i % 3), y), (346 + 20 * (i % 3), y + 12), (436, y + 12)], 3, (150, 214, 130))
    for x, y in ((312, 124), (372, 150), (414, 118), (330, 186), (420, 190)):
        tp.rect(x - 12, y - 7, x + 12, y + 7, fill=(214, 170, 110), outline=B, w=2, r=3)
    k = smooth(min(1, max(0, cae / 1.3)))
    Y = 92 + 122 * k
    if k > 0.02:
        tp.poly([(284, 92), (446, 92)] + [(446 - i * 13.5, Y - 7 + 10 * math.sin(i * 1.6 + 1)) if Y > 112 else (446 - i * 13.5, Y) for i in range(13)], fill=(18, 16, 20))
        tp.rect(300, 98, 320, 104, fill=(70, 66, 76), r=3)
    q = P.giro(366, 292, 1, -5 + 4 * math.sin(t * 4))
    tp.line([(300, 252), q(-66, 0)], 3, (200, 180, 140))
    tp.poly([q(-84, 0), q(-62, -42), q(80, -42), q(80, 42), q(-62, 42)], fill=(255, 246, 222), outline=B, w=5)
    tp.circle(*q(-64, 0), 7, fill=(32, 27, 20))
    tp.text(376, 274, "US$", "arialblack", 24, (150, 60, 30))
    tp.text(376, 306, "{:,}".format(precio).replace(",", "."), "arialblack", 38, (30, 120, 50) if precio < 5000 else (206, 40, 40))
""",size=68,sfx="boom",tit="Este pedal vale más que tu guitarra 💰🎸",alts=("El circuito que taparon para que nadie lo copie","8.000 pedales y un precio que explotó"),
 desc="Bill Finnegan fabricó unos 8.000 Klon Centaur entre mediados de los 90 y 2008, con el circuito cubierto de resina epoxi negra. Hoy los originales se venden usados por más de 5.000 dólares.",q="¿Vos cuánto pagarías por un pedal?",tags="#pedales #klon #overdrive #guitarra #curiosidadesdeguitarra",tt={'l': 'llama', 'r': 'resina', 'p': 'precio'})

v(407,"La catedral escondida en tu ampli","verde","lofi",
 "¡Dentro de tu amplificador puede haber una catedral! Cuando un ampli tiene reverb, muchas veces adentro hay… resortes. El sonido entra por una punta, rebota ida y vuelta, y sale con eco. La idea nació para que un órgano casero sonara como en una iglesia. ¿El tuyo tiene resortes?",
 ["EN TU AMPLI HAY","ESCONDIDA UNA","CATEDRAL"],"Cuando","catedral","¡CATEDRAL!",
 [(None,81),("sonido",87),("idea",108)],[(None,"señala"),("catedral","susto"),("Cuando","explica"),("sonido","explica"),("idea","festeja"),("tuyo","señala")],
 [("Cuando","sonido","ADENTRO HAY…","¡RESORTES!"),("sonido","idea","EL SONIDO REBOTA","IDA Y VUELTA"),("idea","tuyo","NACIÓ PARA IMITAR","UNA IGLESIA")],
 ("tuyo","¿El tuyo","tiene resortes?"),"der","fundido","notas","""
    P.tit(tp, w, "RESORTES = ECO", AC)
    B = (20, 30, 28)
    tp.rect(30, 82, 450, 360, fill=(48, 40, 38), outline=B, w=5, r=14)
    tp.rect(44, 96, 436, 212, fill=(240, 214, 156), r=4)
    for i in range(5):
        x = 84 + i * 78
        tp.poly([(x - 30, 212), (x - 30, 152)] + [(x - 30 + 60 * k / 12, 152 - 46 * math.sin(math.pi * k / 12) ** 0.8) for k in range(1, 12)] + [(x + 30, 152), (x + 30, 212)], fill=(196, 150, 96))
        c = ((92, 160, 220), (226, 96, 80), (250, 200, 80), (110, 190, 110), (170, 120, 210))[i]
        g = 0.5 + 0.5 * math.sin(t * 3 - i)
        tp.poly([(x - 18, 200), (x - 18, 156)] + [(x - 18 + 36 * k / 10, 156 - 32 * math.sin(math.pi * k / 10) ** 0.8) for k in range(1, 10)] + [(x + 18, 156), (x + 18, 200)], fill=P.lerp3(c, WHITE, 0.4 * g), outline=(120, 84, 52), w=3)
        tp.line([(x, 124), (x, 200)], 3, (120, 84, 52))
        tp.line([(x - 18, 168), (x + 18, 168)], 3, (120, 84, 52))
    tp.rect(44, 224, 436, 348, fill=(26, 32, 36), r=8)
    u = (t * 0.55) % 1
    for j in range(3):
        y = 250 + j * 36
        pts = []
        for i in range(181):
            x = 92 + 296 * i / 180
            p = 0
            for r, k in ((0, 1.0), (1, 0.55)):
                q = u * 2 - r
                c = 92 + 296 * (q if r == 0 else 1 - q)
                if 0 <= q <= 1:
                    p += k * math.exp(-((x - c) / 26) ** 2)
            pts.append((x + 7 * p * math.sin(i * 1.0), y + (9 + 6 * p) * math.sin(i * 1.05)))
        tp.line(pts, 4, P.lerp3((186, 198, 206), (170, 240, 60), 0.35 + 0.5 * math.sin(t * 6 + j) ** 2 if u < 0.9 else 0))
    for x in (60, 390):
        tp.rect(x, 236, x + 30, 338, fill=(214, 164, 70), outline=B, w=4, r=5)
    k = max(0, 1 - u * 5)
    if k > 0:
        P.nota(tp, 76, 288, 0.9 + 0.3 * k, WHITE)
    for j in range(3):
        q = u * 2 - 0.9 - j * 0.28
        if 0 < q < 0.5:
            P.nota(tp, 404, 300 - 90 * q - 10 * j, 0.9 - 0.2 * j, P.lerp3(WHITE, (214, 164, 70), 0.25 * j))
""",size=66,sfx="magia",tit="Tu ampli puede tener una catedral adentro ⛪🎸",alts=("El eco que sale de unos resortes","Por qué tu reverb suena a iglesia"),
 desc="La reverb a resortes fue patentada por Hammond en 1939 para que sus órganos sonaran como en una iglesia grande. A principios de los 60, Fender la llevó a los amplificadores de guitarra.",q="¿El tuyo tiene resortes?",tags="#reverb #amplificador #guitarraelectrica #guitarra #curiosidadesdeguitarra")
