v(408,"La guitarra que le robó las efes al violín","lacre","blues",
 "¿Por qué algunas guitarras tienen agujeros de violín? Lloyd Loar trabajaba en Gibson, y quería una que se oyera en la orquesta. En mil novecientos veintidós copió al violín: tapa curvada, y dos agujeros en forma de efe. ¡Nació la L cinco! ¿Preferís el redondo o la efe?",
 ["LE ROBÓ LOS","AGUJEROS A","¡UN VIOLÍN!"],"Lloyd","violin","¡DE VIOLÍN!",
 [(None,80),("copio",142),("Nacio",91)],[(None,"señala"),("violin","susto"),("Lloyd","explica"),("copio","explica"),("Nacio","festeja"),("Preferis","señala")],
 [("Lloyd","copio","LLOYD LOAR QUERÍA","MÁS SONIDO"),("copio","Nacio","TAPA CURVADA Y","DOS EFES"),("Nacio","Preferis","GIBSON L-5,","AÑO 1922")],
 ("Preferis","¿Redondo","o efe?"),"izq","fundido","notas","""
    P.tit(tp, w, "LE ROBÓ LAS EFES", AC, m=40)
    B, mad = (58, 32, 16), (206, 128, 58)
    u = max(P.paso(t, TT, "v", "l", 0.7), P.paso(t, TT, "e", dur=0.7))

    def efe(x, y, s, d, col, ang=0):
        f = P.giro(x, y, s, ang)
        tp.line(P.suave([f(d * 10, -30), f(d * 6, -39), f(d * -3, -36), f(d * -4, -20), f(0, 0), f(d * 4, 20), f(d * 3, 36), f(d * -6, 39), f(d * -10, 30)])[:49], 6 * s, col)
        tp.circle(*f(d * 10, -29), 6 * s, fill=col)
        tp.circle(*f(d * -10, 29), 6 * s, fill=col)
        tp.line([f(-8, 0), f(8, 0)], 4 * s, col)

    def cuerpo(x, y, s, pts, col, borde):
        m = [(x + a * s, y + b * s) for a, b in pts] + [(x - a * s, y + b * s) for a, b in pts[::-1]]
        tp.poly(P.suave(m), fill=col, outline=borde, w=5)
    G = [(14, -92), (56, -84), (66, -50), (50, -18), (72, 22), (86, 58), (66, 96), (24, 106)]
    V = [(10, -76), (42, -72), (50, -46), (34, -26), (32, 4), (52, 26), (54, 58), (18, 72)]
    tp.rect(132, 74, 156, 190, fill=(74, 42, 24), outline=B, w=4)
    cuerpo(144, 244, 1.05, G, mad, B)
    cuerpo(144, 244, 0.94, G, P.lerp3(mad, (238, 176, 92), 0.55), None)
    tp.rect(134, 74, 154, 206, fill=(74, 42, 24))
    r = 30 * (1 - u)
    if r > 2:
        tp.circle(144, 228, r + 5, fill=(240, 214, 160))
        tp.circle(144, 228, r, fill=B)
    tp.rect(356, 78, 372, 190, fill=(50, 30, 20), outline=B, w=3)
    cuerpo(364, 268, 1.0, V, (176, 78, 34), B)
    cuerpo(364, 268, 0.88, V, (204, 104, 50), None)
    tp.rect(357, 80, 371, 246, fill=(50, 30, 20))
    for d in (-1, 1):
        efe(364 + d * 24, 276, 0.72, d, (120, 50, 20))
        x0, y0, x1, y1 = 364 + d * 24, 276, 144 + d * 46, 252
        if u > 0.02:
            efe(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - 70 * math.sin(math.pi * u), 0.72 + 0.34 * u, d, B, 30 * math.sin(math.pi * u))
    for cx, y in ((144, 292), (364, 292)):
        tp.rect(cx - 22, y, cx + 22, y + 8, fill=B, r=3)
    for i in range(4):
        x = 138 + i * 4
        tp.line([(x, 80), (x, 296)], 1.6, (250, 236, 206))
        x = 359 + i * 3.4
        tp.line([(x, 84), (x, 294)], 1.4, (250, 236, 206))
    tp.poly(P.suave([(136, 296), (152, 296), (158, 334), (130, 334)]), fill=(226, 180, 80), outline=B, w=3)
    if u > 0.9:
        P.notas(tp, t, 226, 300, 210, 110, 3, AC, 0.8)
""",size=66,sfx="magia",tit="La guitarra que le robó las efes al violín 🎻🎸",alts=("Por qué hay guitarras con agujeros en forma de efe","Lloyd Loar y la Gibson L-5"),
 desc="En 1922, Lloyd Loar diseñó para Gibson la L-5, una guitarra de tapa curvada con dos agujeros en forma de efe, inspirada en la construcción del violín. Fue la base de las guitarras de jazz.",q="¿Preferís el agujero redondo o la efe?",tags="#archtop #gibson #jazzguitar #luthier #curiosidadesdeguitarra",tt={'v': 'violin', 'l': 'trabajaba', 'e': 'copio'})

v(409,"El micrófono torcido a propósito","azul","pop",
 "¿Viste que el micrófono del puente está torcido? ¡No es un error! Del lado de las cuerdas gordas queda más lejos del puente, y suenan con más cuerpo. Del lado de las finitas queda más cerca, y suenan más brillantes. ¡Un solo micrófono, dos sonidos! ¿El tuyo está torcido?",
 ["TU MICRÓFONO","ESTÁ TORCIDO…","¡A PROPÓSITO!"],"Del lado","torcido","¡TORCIDO!",
 [(None,88),("finitas",87),("solo",91)],[(None,"señala"),("torcido","susto"),("Del lado","explica"),("finitas","explica"),("solo","festeja"),("tuyo","señala")],
 [("Del lado","finitas","CUERDAS GORDAS:","MÁS CUERPO"),("finitas","solo","CUERDAS FINITAS:","MÁS BRILLO"),("solo","tuyo","UN MICRÓFONO,","DOS SONIDOS")],
 ("tuyo","¿El tuyo","está torcido?"),"der","circulo","luces","""
    P.tit(tp, w, "¡NO ES UN ERROR!", AC)
    B = (24, 30, 46)
    u = P.ida_vuelta(t, 1.0, 0.45)
    tp.rect(108, 82, 372, 360, fill=(96, 190, 226), outline=B, w=5, r=22)
    tp.rect(122, 96, 358, 268, fill=(248, 246, 238), outline=(190, 194, 204), w=3, r=20)
    x0, x1 = 158, 322
    f = P.giro(240, 214, 1, -15 * u)
    tp.poly([f(-104, -17), f(104, -17), f(104, 17), f(-104, 17)], fill=WHITE, outline=B, w=5)
    for j in range(6):
        a = -82 + j * 32.8
        tp.circle(*f(a, 0), 8, fill=(190, 196, 208), outline=B, w=2)
    tp.rect(140, 316, 340, 344, fill=(206, 212, 222), outline=B, w=4, r=5)
    for j in range(6):
        x = x0 + j * 32.8
        tp.rect(x - 11, 306, x + 11, 324, fill=(230, 234, 240), outline=B, w=3, r=3)
        g = 6.4 - j * 0.85
        a = (3.4 - j * 0.35) * (1 if (int(t * 2) % 2 == 0) == (j < 3) else 0.3)
        tp.line([(x + a * math.sin(math.pi * k / 20) * math.sin(k * 0.9 + t * 46), 84 + 224 * k / 20) for k in range(21)], g, (150, 156, 170))
    for s, xe, c in ((-1, 74, (206, 70, 50)), (1, 406, (24, 140, 80))):
        y = f(s * 104, 0)[1]
        tp.line([(xe, y + 6), (xe, 312)], 5, c)
        for yy, d in ((y + 2, 1), (316, -1)):
            tp.poly([(xe - 10, yy + d * 12), (xe + 10, yy + d * 12), (xe, yy)], fill=c)
        P.onda(tp, xe - 32, xe + 32, 126, 20 if s < 0 else 11, t, c, 5, 0.09 if s < 0 else 0.3)
        tp.text(xe, 172, "LEJOS" if s < 0 else "CERCA", "arialblack", 16, c) if u > 0.6 else tp.text(xe, 172, "IGUAL", "arialblack", 17, (140, 148, 164))
""",size=66,sfx="boom",tit="Tu micrófono está torcido a propósito 🤔🎸",alts=("Un micrófono, dos sonidos","Por qué el del puente está en diagonal"),
 desc="Muchas guitarras tienen el micrófono del puente en diagonal: del lado de las graves queda más lejos del puente, donde el sonido tiene más cuerpo, y del lado de las agudas, más cerca, donde es más brillante.",q="¿El tuyo está torcido?",tags="#stratocaster #telecaster #pickups #guitarra #curiosidadesdeguitarra")

v(410,"Un millón de dólares por la barba","verde","blues",
 "¡Un millón de dólares por afeitarse, y dijeron que no! Billy Gibbons cuenta que una marca de afeitadoras tentó así a los barbudos de ZZ Top. La empresa lo niega. ¿Y el único sin barba? ¡El baterista, que se apellida Beard: barba, en inglés! ¿Vos te afeitarías?",
 ["UN MILLÓN POR","AFEITARSE…","¡Y DIJERON NO!"],"Billy","no","¡NI LOCOS!",
 [(None,130),("empresa",106),("unico",103)],[(None,"señala"),("no","susto"),("Billy","explica"),("empresa","explica"),("unico","festeja"),("Vos","señala")],
 [("Billy","empresa","UN MILLÓN A CADA UNO","POR LA BARBA"),("empresa","unico","LA MARCA DICE","QUE NO PASÓ"),("unico","Vos","EL ÚNICO SIN BARBA","SE APELLIDA BEARD")],
 ("Vos","¿Te afeitarías","por un millón?"),"izq","barrido","luces","""
    P.tit(tp, w, "BARBAS INTOCABLES", AC, m=38)
    B = (26, 24, 30)
    tp.rect(28, 80, 452, 362, fill=(255, 214, 130))
    P.rayos(tp, 240, 230, 60, 300, 0, WHITE, t)
    for i in range(12):
        q = i * math.pi / 6 + t * 0.15
        if i % 2 == 0:
            a, b = (240 + 130 * math.cos(q), 226 + 130 * math.sin(q)), (240 + 130 * math.cos(q + 0.26), 226 + 130 * math.sin(q + 0.26))
            tp.poly([(240, 226), a, b], fill=(255, 232, 172))
    tp.rect(28, 332, 452, 362, fill=(150, 98, 60))
    m = math.sin(t * 5)
    for x, d, c in ((122, 1, (60, 90, 160)), (262, -1, (150, 50, 60))):
        xx = x + 9 * m
        P.monigote(tp, xx, 352, 1.12, c, pelo=(150, 84, 50), piel=(238, 190, 150), brazos=(40 + 8 * m, 40 - 8 * m))
        y = 352 - 116 * 1.12
        L = 74 + 4 * math.sin(t * 5 + 1)
        tp.poly(P.suave([(xx - 21, y + 2), (xx - 12, y + 10), (xx, y + 6), (xx + 12, y + 10), (xx + 21, y + 2), (xx + 25 + 3 * m, y + 34), (xx + 9 + 6 * m, y + L), (xx - 9 + 6 * m, y + L), (xx - 25 + 3 * m, y + 34)]), fill=(196, 118, 66), outline=B, w=4)
        tp.line([(xx - 7, y + 15), (xx, y + 18), (xx + 7, y + 15)], 3, (120, 40, 40))
        for s in (-1, 1):
            tp.rect(xx + s * 10 - 9, y - 9, xx + s * 10 + 9, y + 3, fill=(20, 20, 26), r=4)
        tp.line([(xx - 10, y - 5), (xx + 10, y - 5)], 3, (20, 20, 26))
        tp.ellipse(xx - 38, y - 26, xx + 38, y - 10, fill=(56, 40, 34), outline=B, w=3)
        tp.poly([(xx - 22, y - 18), (xx - 18, y - 46), (xx + 18, y - 46), (xx + 22, y - 18)], fill=(56, 40, 34), outline=B, w=3)
        guitar(tp, xx - 12, 306, 0.24, 62 + 5 * m, "electrica" if d > 0 else "crema")
    k = (t * 0.8) % 1
    xa = 432 - 74 * math.sin(math.pi * min(1, k * 1.5)) if k < 0.67 else 432
    f = P.giro(xa - 26, 214 + 6 * math.sin(t * 9), 1, -28)
    tp.line([f(0, 0), f(70, 0)], 15, B)
    tp.line([f(0, 0), f(70, 0)], 9, (70, 150, 220))
    tp.poly([f(-14, -28), f(6, -28), f(6, 28), f(-14, 28)], fill=(226, 232, 240), outline=B, w=4)
    tp.line([f(-8, -22), f(-8, 22)], 3, (120, 130, 150))
    if 0.3 < k < 0.62:
        P.rayos(tp, 330, 210, 10, 26, 7, (222, 50, 40), t, 5)
    q = P.giro(396, 306, 1, 6 + 3 * math.sin(t * 4))
    tp.poly([q(-48, -24), q(48, -24), q(48, 24), q(-48, 24)], fill=(110, 186, 110), outline=B, w=4)
    tp.text(396, 306, "US$ 1.000.000", "arialblack", 12.4, WHITE)
    tp.line([q(-54, -32), q(54, 32)], 7, (222, 50, 40))
""",size=68,sfx="boom",tit="Un millón de dólares por afeitarse… ¡y dijeron NO! 🧔💰",alts=("Las barbas más caras del rock","El único sin barba se apellida Barba"),
 desc="Billy Gibbons contó que en los 80 les ofrecieron un millón de dólares a cada uno por afeitarse en una publicidad. La marca dice que no tiene registro. Y el integrante sin la barba larga se llama… Frank Beard.",q="¿Vos te afeitarías por un millón?",tags="#zztop #rock #blues #guitarra #curiosidadesdeguitarra")

v(411,"La banda que se llama como su profe","turquesa","rock",
 "¡Lynyrd Skynyrd es el nombre de su profe de gimnasia! Se llamaba Leonard Skinner, y mandaba a los chicos a la dirección por tener el pelo largo. Para burlarse, la banda usó su nombre, mal escrito. Años después, el profe terminó amigo de ellos. ¿Qué profe te marcó?",
 ["LE PUSIERON A LA","BANDA EL NOMBRE","DE SU PROFE"],"llamaba","gimnasia","¡EL PROFE!",
 [(None,107),("Para",96),("despues",110)],[(None,"señala"),("gimnasia","susto"),("llamaba","explica"),("Para","festeja"),("despues","explica"),("Que profe","señala")],
 [("llamaba","Para","LOS RETABA POR","EL PELO LARGO"),("Para","despues","USARON SU NOMBRE","MAL ESCRITO"),("despues","Que profe","EL PROFE TERMINÓ","AMIGO DE ELLOS")],
 ("Que profe","¿Qué profe","te marcó?"),"der","circulo","notas","""
    P.tit(tp, w, "¡A LA DIRECCIÓN!", AC, m=40)
    B = (24, 34, 40)
    u = P.paso(t, TT, "x", dur=0.6)
    tp.rect(44, 82, 446, 186, fill=(40, 84, 66), outline=(150, 100, 60), w=8, r=6)
    a, b = "LEONARD SKINNER", "LYNYRD SKYNYRD"
    s = a if u < 0.5 else b
    e = 1 - 0.9 * math.sin(math.pi * min(1, max(0, u)))
    n = len(s)
    for i, c in enumerate(s):
        x = 245 + (i - (n - 1) / 2) * 25
        yel = c == "Y" and u >= 0.5
        tp.text(x, 128 + (5 * math.sin(t * 9 + i) if yel else 0), c, "arialblack", max(3, 30 * e), (255, 214, 80) if yel else (240, 244, 236))
    tp.text(245, 166, "EL PROFE" if u < 0.5 else "LA BANDA", "arialblack", 17, (170, 214, 180))
    tp.rect(60, 188, 116, 194, fill=(240, 240, 236))
    g = 14 * math.sin(t * 8)
    P.monigote(tp, 122, 356, 1.12, (214, 60, 50), pelo=(120, 90, 60), brazos=(14, 100 + g), boca=0.7 + 0.3 * math.sin(t * 11))
    y = 356 - 116 * 1.12
    tp.poly([(98, y - 8), (100, y - 26), (144, y - 26), (146, y - 8)], fill=(40, 70, 150), outline=B, w=3)
    tp.poly([(142, y - 14), (172, y - 8), (170, y - 3), (142, y - 6)], fill=(40, 70, 150), outline=B, w=3)
    tp.circle(122, y + 48, 8, fill=(220, 226, 234), outline=B, w=3)
    tp.line([(112, y + 24), (122, y + 42), (132, y + 24)], 3, B)
    for j, x in enumerate((282, 392)):
        c = ((60, 110, 180), (110, 80, 150))[j]
        h = 5 * math.sin(t * 3 + j * 2)
        py = 356 - 116 * 1.02
        pel = ((206, 150, 70), (84, 52, 36))[j]
        tp.poly(P.suave([(x - 24, py - 14), (x, py - 28), (x + 24, py - 14), (x + 32 + h, py + 30), (x + 24 + h, py + 62), (x, py + 54), (x - 24 + h, py + 62), (x - 32 + h, py + 30)]), fill=pel, outline=B, w=4)
        P.monigote(tp, x, 356, 1.02, c, pelo=pel, brazos=(16, 24))
    if t % 1.4 < 0.9:
        for j in range(3):
            tp.line([(182, 232 + j * 14), (204 + 8 * (j == 1), 226 + j * 20)], 5, (214, 60, 50))
""",size=66,sfx="boom",tit="La banda que se llama como su profe de gimnasia 🏫🎸",alts=("El profe que odiaba el pelo largo","Lynyrd Skynyrd: una broma de la secundaria"),
 desc="En una secundaria de Jacksonville, Florida, el profesor Leonard Skinner castigaba a los chicos por el pelo largo. La banda usó su nombre, cambiando las vocales por y griegas. Años después se amigaron.",q="¿Qué profe te marcó?",tags="#lynyrdskynyrd #rock #sweethomealabama #guitarra #curiosidadesdeguitarra",tt={'x': 'uso su nombre'})

v(412,"El bluesman que practicaba en un cementerio","oro","blues",
 "¡Dicen que le vendió el alma al diablo para tocar así! La verdad es mejor. Robert Johnson desapareció un tiempo, y volvió tocando como nadie. ¿El secreto? Un maestro, Ike Zimmerman, y horas de práctica… ¡en un cementerio! Ahí nadie se iba a quejar. ¿Vos dónde practicás?",
 ["NO LE VENDIÓ EL","ALMA AL DIABLO:","¡PRACTICÓ!"],"verdad","diablo","¡ES UN MITO!",
 [(None,106),("secreto",161),("cementerio",124)],[(None,"señala"),("diablo","susto"),("verdad","explica"),("secreto","explica"),("cementerio","festeja"),("Vos","señala")],
 [("verdad","secreto","SE FUE UN TIEMPO Y","VOLVIÓ HECHO UN CRACK"),("secreto","cementerio","TUVO UN MAESTRO:","IKE ZIMMERMAN"),("cementerio","Vos","PRACTICABA DE NOCHE","EN UN CEMENTERIO")],
 ("Vos","¿Y vos","dónde practicás?"),"izq","fundido","notas","""
    P.tit(tp, w, "PÚBLICO CALLADITO", AC, m=38)
    B, cielo = (12, 14, 24), (38, 44, 84)
    tp.rect(28, 80, 452, 362, fill=cielo)
    for i in range(18):
        tp.circle(40 + (i * 173) % 404, 92 + (i * 71) % 116, 1.8 + 1.2 * abs(math.sin(t * 2 + i)), fill=(255, 244, 206))
    tp.circle(376, 132, 34, fill=(255, 240, 190))
    tp.circle(388, 124, 7, fill=(236, 214, 160))
    tp.circle(366, 144, 5, fill=(236, 214, 160))
    tp.poly(P.suave([(20 + 8, 362), (28, 296), (120, 272), (240, 286), (360, 268), (452, 292), (452, 362)], 1), fill=(44, 74, 60))
    tp.line([(66, 300), (72, 220), (58, 172)], 13, (26, 22, 30))
    for a, b, c, d in ((70, 236, 104, 196), (64, 200, 34, 176), (68, 220, 42, 210), (100, 200, 116, 176)):
        tp.line([(a, b), (c, d)], 6, (26, 22, 30))
    for x, y, s, r in ((132, 330, 0.9, -5), (330, 326, 1.0, 4), (414, 340, 0.86, -3)):
        f = P.giro(x, y, s, r)
        tp.poly([f(-26, 14), f(-26, -36)] + [f(26 * math.cos(math.radians(a)), -36 - 24 * math.sin(math.radians(a))) for a in range(180, -1, -20)] + [f(26, 14)], fill=(150, 158, 172), outline=B, w=4)
        tp.line([f(0, -46), f(0, -16)], 5, (96, 104, 120))
        tp.line([f(-10, -36), f(10, -36)], 5, (96, 104, 120))
    tp.rect(182, 306, 284, 346, fill=(128, 136, 152), outline=B, w=4, r=5)
    m = 3 * math.sin(t * 5)
    x, y = 234, 238 + m * 0.5
    tp.line([(222, 304), (196, 316), (190, 348)], 17, B)
    tp.line([(246, 304), (268, 318), (270, 348)], 17, B)
    tp.line([(222, 304), (196, 316), (190, 348)], 11, (60, 58, 70))
    tp.line([(246, 304), (268, 318), (270, 348)], 11, (60, 58, 70))
    tp.rect(x - 24, y + 14, x + 24, y + 74, fill=(70, 68, 84), outline=B, w=4, r=11)
    tp.poly([(x - 8, y + 16), (x + 8, y + 16), (x, y + 44)], fill=WHITE)
    tp.line([(x, y + 20), (x, y + 42)], 5, (200, 50, 50))
    tp.circle(x, y, 21, fill=(124, 80, 54), outline=B, w=4)
    for d in (-7, 7):
        tp.line([(x + d - 4, y - 1), (x + d + 4, y - 1)], 3, B)
    tp.line([(x - 6, y + 9), (x, y + 11), (x + 6, y + 8)], 3, B)
    tp.ellipse(x - 34, y - 20, x + 34, y - 6, fill=(96, 74, 56), outline=B, w=3)
    tp.poly([(x - 20, y - 13), (x - 17, y - 36), (x + 17, y - 36), (x + 20, y - 13)], fill=(96, 74, 56), outline=B, w=3)
    guitar(tp, x - 6, y + 64, 0.27, 66, "acustica")
    tp.line([(x + 20, y + 26), (x + 44, y + 50), (x + 58, y + 34)], 10, (70, 68, 84))
    tp.circle(x + 60, y + 32, 7, fill=(124, 80, 54))
    s = 8 * math.sin(t * 12)
    tp.line([(x - 20, y + 26), (x - 38, y + 52), (x - 8, y + 62 + s)], 10, (70, 68, 84))
    tp.circle(x - 6, y + 62 + s, 7, fill=(124, 80, 54))
    P.notas(tp, t, 270, 336, 200, 106, 3, AC, 0.8)
    if t % 3.4 > 2.2:
        for i, xx in enumerate((132, 330, 414)):
            tp.text(xx, 264 - 5 * abs(math.sin(t * 8 + i)), "¡BRAVO!", "arialblack", 13, (206, 214, 236))
""",size=68,sfx="boom",tit="No le vendió el alma al diablo: ¡practicó! 🌙🎸",alts=("El secreto de Robert Johnson estaba en un cementerio","La leyenda del cruce de caminos, al revés"),
 desc="La leyenda dice que Robert Johnson hizo un pacto en un cruce de caminos. Los investigadores cuentan otra cosa: estudió con Ike Zimmerman y practicaban de noche en un cementerio, porque ahí nadie se quejaba.",q="¿Y vos dónde practicás?",tags="#robertjohnson #blues #mitoorealidad #guitarra #curiosidadesdeguitarra")

v(413,"El apellido falso de los Ramones","cian","rock",
 "¡Los Ramones no eran hermanos, y ninguno se llamaba Ramón! El nombre salió de Paul McCartney: para que no lo reconocieran en los hoteles, se anotaba como Paul Ramon. A la banda le gustó, y todos se pusieron ese apellido. ¿Qué apellido falso usarías vos?",
 ["NINGÚN RAMONE","SE LLAMABA","RAMONE"],"nombre","hermanos","¡NO ERAN!",
 [(None,134),("anotaba",143),("banda",103)],[(None,"señala"),("hermanos","susto"),("nombre","explica"),("anotaba","explica"),("banda","festeja"),("Que apellido","señala")],
 [("nombre","anotaba","EL NOMBRE SALIÓ DE","PAUL McCARTNEY"),("anotaba","banda","EN LOS HOTELES ERA","PAUL RAMON"),("banda","Que apellido","TODOS SE PUSIERON","ESE APELLIDO")],
 ("Que apellido","¿Qué apellido","falso usarías?"),"der","persiana","luces","""
    P.tit(tp, w, "HOLA, SOY RAMONE", AC, m=40)
    B = (10, 10, 16)
    tp.rect(28, 80, 452, 362, fill=(128, 64, 54))
    for r in range(8):
        y = 80 + r * 36
        tp.line([(28, y), (452, y)], 3, (92, 42, 36))
        for j in range(7):
            x = 58 + j * 66 + (33 if r % 2 else 0)
            if x < 450:
                tp.line([(x, y), (x, min(362, y + 36))], 3, (92, 42, 36))
    tp.rect(28, 338, 452, 362, fill=(70, 72, 84))
    for i, x in enumerate((82, 187, 293, 398)):
        m = 2.5 * math.sin(t * 8 + i * 1.5)
        s = (1.16, 1.3, 1.12, 1.2)[i]
        y = 356 - 116 * s
        P.monigote(tp, x, 356, s, (34, 34, 42), pelo=(38, 26, 24), piel=(240, 200, 166), brazos=(12 + 2 * m, 12 - 2 * m), pant=(70, 104, 160))
        r = 20 * s
        tp.poly([(x - 9 * s, y + 21 * s), (x + 9 * s, y + 21 * s), (x + 4 * s, y + 76 * s), (x - 4 * s, y + 76 * s)], fill=WHITE)
        for d in (-1, 1):
            tp.line([(x + d * 11 * s, y + 22 * s), (x + d * 5 * s, y + 46 * s), (x + d * 5 * s, y + 74 * s)], 3, (120, 122, 136))
        tp.poly(P.suave([(x - r - 5, y + 16 * s), (x - r - 6, y - 8 * s), (x - 12 * s, y - 25 * s), (x + 12 * s, y - 25 * s), (x + r + 6, y - 8 * s), (x + r + 5, y + 16 * s), (x + r - 5, y + 14 * s), (x + r - 5, y - 5 * s), (x - r + 5, y - 5 * s), (x - r + 5, y + 14 * s)], 3), fill=(38, 26, 24), outline=B, w=3)
        if i % 2:
            for d in (-1, 1):
                tp.circle(x + d * 8 * s, y + 1, 7 * s, fill=(20, 20, 26))
            tp.line([(x - 6, y), (x + 6, y)], 3, (20, 20, 26))
        k = (t * 0.7 - i * 0.22) % 2.4
        e = smooth(min(1, max(0, k / 0.2))) if k < 1.9 else 0
        if e > 0.05:
            f = P.giro(x, 122 + (8 if i % 2 == 0 else 0), e, (-6, 4, -4, 6)[i])
            tp.poly([f(-46, -26), f(46, -26), f(46, 28), f(-46, 28)], fill=WHITE, outline=B, w=4)
            tp.poly([f(-46, -26), f(46, -26), f(46, -6), f(-46, -6)], fill=(222, 46, 50))
            tp.text(*f(0, -16), "HOLA, SOY", "arialblack", 11 * e, WHITE)
            tp.text(*f(0, 11), "RAMONE", "arialblack", 18.5 * e, B)
""",size=68,sfx="boom",tit="Los Ramones no eran hermanos… ¡ni se llamaban así! 🧥🎸",alts=("El apellido falso que salió de un Beatle","Hola, soy Ramone"),
 desc="Ninguno de los Ramones tenía ese apellido. Lo tomaron de Paul Ramon, el nombre falso que usaba Paul McCartney al principio de los Beatles. Todos los que pasaron por la banda se lo pusieron.",q="¿Qué apellido falso usarías vos?",tags="#ramones #punk #beatles #guitarra #curiosidadesdeguitarra")

v(414,"La guitarra escondida en Netflix","rojo","epica",
 "¡El sonido de Netflix esconde una guitarra! Ese tudum que escuchás antes de cada serie lo hizo Lon Bender: golpeó su anillo de casado contra un mueble, y le sumó un acorde de guitarra eléctrica… ¡al revés! Casi le ponen una cabra. ¿Lo reconocés con los ojos cerrados?",
 ["EL SONIDO DE","NETFLIX ESCONDE","UNA GUITARRA"],"tudum","guitarra","¡TUDUM!",
 [(None,104),("golpeo",120),("sumo",87)],[(None,"señala"),("guitarra","susto"),("tudum","explica"),("golpeo","explica"),("sumo","festeja"),("reconoces","señala")],
 [("tudum","golpeo","ESE SONIDO ANTES","DE CADA SERIE"),("golpeo","sumo","UN ANILLO CONTRA","UN MUEBLE"),("sumo","reconoces","UN ACORDE DE","GUITARRA AL REVÉS")],
 ("reconoces","¿Lo reconocés","sin mirar?"),"izq","circulo","luces","""
    c = t % 2.6
    P.tit(tp, w, "TU…" if c < 0.42 else ("¡TUDUM!" if c < 2.3 else "…"), AC, m=44)
    B = (44, 22, 26)
    g1 = max(0, 1 - abs(c - 0.12) / 0.12) if c < 0.3 else max(0, 1 - abs(c - 0.46) / 0.12)
    tp.rect(48, 224, 236, 246, fill=(176, 112, 62), outline=B, w=4, r=4)
    tp.rect(62, 246, 222, 300, fill=(150, 92, 50), outline=B, w=4, r=4)
    tp.circle(142, 272, 6, fill=(240, 200, 90), outline=B, w=2)
    f = P.giro(146, 176 + 26 * g1, 1, 10 - 16 * g1)
    tp.line([f(20, -34), f(74, -76)], 38, B)
    tp.line([f(20, -34), f(74, -76)], 30, (90, 130, 200))
    tp.poly(P.suave([f(-34, -14), f(-24, -40), f(8, -50), f(36, -38), f(36, -8), f(20, 12), f(-26, 14)]), fill=(240, 196, 160), outline=B, w=4)
    for i in range(4):
        x, y = f(-24 + i * 15, 8)
        tp.circle(x, y, 10, fill=(240, 196, 160), outline=B, w=3)
    x, y = f(6, 4)
    tp.rect(x - 9, y - 5, x + 9, y + 4, fill=(255, 208, 70), outline=B, w=3, r=3)
    if g1 > 0.35:
        P.rayos(tp, 138, 220, 22, 42, 9, (222, 40, 48), 0, 5)
    k = smooth(min(1, max(0, (c - 0.45) / 0.3))) if c < 2.3 else 1 - (c - 2.3) / 0.3
    guitar(tp, 344, 232 - 6 * k * abs(math.sin(t * 9)), 0.37, 16, "electrica")
    for i in range(3):
        x = 306 - i * 24 - 5 * math.sin(t * 6)
        tp.poly([(x, 118), (x + 22, 104), (x + 22, 132)], fill=(222, 40, 48) if k > 0.5 else (236, 190, 180))
    n = 40
    for i in range(n):
        x = 50 + i * 9.8
        u = i / (n - 1)
        a = 26 * math.exp(-((u - 0.06) / 0.022) ** 2) + 28 * math.exp(-((u - 0.2) / 0.026) ** 2) + (26 * ((u - 0.24) / 0.6) ** 1.4 if 0.24 < u < 0.84 else (26 * (1 - (u - 0.84) / 0.16) if u >= 0.84 else 0))
        a = 3 + a * (0.62 + 0.38 * abs(math.sin(i * 2.3)))
        pas = u < c / 2.3
        tp.line([(x, 334 - a), (x, 334 + a)], 6, (222, 40, 48) if pas else (226, 196, 186))
""",size=66,sfx="boom",tit="El sonido de Netflix esconde una guitarra 🎬🎸",alts=("Un anillo, un mueble y una guitarra al revés","El tudum casi fue una cabra"),
 desc="El diseñador de sonido Lon Bender armó el tudum con golpes de su anillo de casado sobre un mueble y un fragmento de guitarra eléctrica al revés. Una de las opciones descartadas terminaba con el balido de una cabra.",q="¿Lo reconocés con los ojos cerrados?",tags="#tudum #diseñodesonido #guitarraelectrica #guitarra #curiosidadesdeguitarra")

v(415,"La canción que puede salvar una vida","verde","pop",
 "¡Esta canción puede salvar una vida! Si alguien sufre un paro cardíaco, llamá a emergencias y comprimí fuerte en el centro del pecho, a cien o ciento veinte por minuto. ¿Cómo medís esa velocidad? Cantando Stayin' Alive, de los Bee Gees: ¡tiene ese ritmo! ¿Qué otra canción usarías?",
 ["ESTA CANCIÓN","PUEDE SALVAR","UNA VIDA"],"alguien","vida","¡UNA VIDA!",
 [(None,102),("comprimi",116),("velocidad",91)],[(None,"señala"),("vida","susto"),("alguien","explica"),("comprimi","explica"),("velocidad","festeja"),("Que otra","señala")],
 [("alguien","comprimi","PARO CARDÍACO:","LLAMÁ A EMERGENCIAS"),("comprimi","velocidad","CENTRO DEL PECHO:","100 A 120 POR MINUTO"),("velocidad","Que otra","AL RITMO DE","STAYIN' ALIVE")],
 ("Que otra","¿Qué otra","canción usarías?"),"der","barrido","notas","""
    P.tit(tp, w, "100 POR MINUTO", AC)
    B = (30, 34, 44)
    f = (t * 100 / 60) % 1
    p = max(0, 1 - f * 3.2)
    tp.rect(30, 82, 450, 362, fill=(224, 244, 232), r=16)
    r = 96 - 11 * p
    P.corazon(tp, 240, 246 + 9 * p, r + 7, (150, 24, 34))
    P.corazon(tp, 240, 246 + 9 * p, r, (232, 54, 62))
    tp.ellipse(240 - r * 0.62, 246 - r * 0.62, 240 - r * 0.32, 246 - r * 0.32, fill=(255, 160, 160))
    y = 140 + 26 * p
    for d, dy in ((-1, 14), (1, 0)):
        tp.line([(240 + d * 74, y - 50 + dy * 0), (240 + d * 20, y + 2 + dy)], 34, B)
        tp.line([(240 + d * 74, y - 50 + dy * 0), (240 + d * 20, y + 2 + dy)], 26, (60, 120, 200))
    tp.poly(P.suave([(206, y + 18), (212, y - 2), (240, y - 10), (270, y - 2), (276, y + 18), (262, y + 38), (220, y + 38)]), fill=(240, 196, 160), outline=B, w=4)
    for i in range(4):
        tp.line([(222 + i * 12, y + 12), (222 + i * 12, y + 32)], 3, (196, 140, 110))
    if p > 0.3:
        for d in (-1, 1):
            for j in range(3):
                q = math.radians(-24 + j * 24)
                tp.line([(240 + d * 108 * math.cos(q), 236 + 108 * math.sin(q)), (240 + d * 128 * math.cos(q), 236 + 128 * math.sin(q))], 6, (232, 54, 62))
    pts = []
    for i in range(103):
        x = 36 + i * 4
        u = (i / 34 - t * 100 / 60 * 0.75) % 1
        e = -30 * math.exp(-((u - 0.5) / 0.03) ** 2) + 14 * math.exp(-((u - 0.57) / 0.03) ** 2) - 6 * math.exp(-((u - 0.75) / 0.06) ** 2)
        pts.append((x, 334 + e * 0.8))
    tp.line(pts, 5, (30, 150, 80))
    for d, x in ((-1, 66), (1, 414)):
        P.nota(tp, x, 210 + 10 * math.sin(t * 100 / 60 * 2 * math.pi + d), 0.95, AC)
""",size=66,sfx="boom",tit="Esta canción puede salvar una vida ❤️🎶",alts=("El ritmo exacto para hacer RCP","Aprendé RCP cantando"),
 desc="La Asociación Americana del Corazón recomienda comprimir fuerte en el centro del pecho a 100-120 por minuto, y sugiere guiarse con Stayin' Alive. Primero, llamá a emergencias (en Argentina, 107 o 911). Lo mejor es hacer un curso de RCP.",q="¿Qué otra canción con ese ritmo usarías?",tags="#rcp #primerosauxilios #musica #guitarra #curiosidadesdeguitarra")
