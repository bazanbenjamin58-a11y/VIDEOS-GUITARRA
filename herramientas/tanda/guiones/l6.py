v(705,"El instrumento de diez cuerdas","naranja","folk",
 "¡La Biblia nombra un instrumento de diez cuerdas! Se llama decacordio: deca es diez, y cordio, cuerdas. Está en el Salmo noventa y dos, para alabar a la mañana y a la noche. En hebreo se dice asor, que significa, simplemente: diez. ¿Y qué forma tenía? Los estudiosos todavía lo discuten. ¡Cuatro cuerdas más que tu guitarra! ¿Te animarías a afinarlo?",
 ["LA BIBLIA NOMBRA","UN INSTRUMENTO","DE 10 CUERDAS"],"Se llama","diez cuerdas","¿¡DIEZ!?",
 [(None,150),("Esta en",153),("Y que forma",107)],[(None,"señala"),("diez cuerdas","susto"),("Se llama","explica"),("Esta en","festeja"),("En hebreo","explica"),("Y que forma","susto"),("Cuatro cuerdas","festeja"),("Te animarias","señala")],
 [("Se llama","Esta en","DECA = DIEZ,","CORDIO = CUERDAS"),("Esta en","Y que forma","SALMO 92:","DE DÍA Y DE NOCHE"),("Y que forma","Te animarias","NADIE SABE BIEN","QUÉ FORMA TENÍA")],
 ("Te animarias","¿Te animarías a","afinarlo?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("e", "f"), 2.3)
    B = (80, 40, 20)
    P.tit(tp, w, ("DECACORDIO", "DE DÍA Y DE NOCHE", "¿Y QUÉ FORMA TENÍA?")[k], AC, m=46)
    s = math.sin(t * 2.4)
    oro = (246, 196, 90)

    def lira(x, y, e, n, on=-1, num=False):
        z = P.giro(x, y, e, 0)
        for d in (-1, 1):
            pts = [z(d * 60, -30), z(d * 84, -100), z(d * 78, -160), z(d * 92, -204)]
            tp.line(P.suave(pts)[:-6], 27 * e, B)
            tp.line(P.suave(pts)[:-6], 17 * e, oro)
        tp.line([z(-104, -186), z(104, -186)], 24 * e, B)
        tp.line([z(-104, -186), z(104, -186)], 14 * e, (200, 120, 60))
        tp.poly(P.suave([z(-78, -46), z(0, -56), z(78, -46), z(86, -6), z(50, 24), z(0, 30), z(-50, 24), z(-86, -6)]), fill=(220, 140, 70), outline=B, w=6 * e)
        for i in range(n):
            u = -58 + 116 * i / (n - 1)
            a = 4 * math.sin(t * 40) if i == on else 0
            tp.line([z(u, -180), z(u + a, -90), z(u, 4)], (6 if i == on else 4) * e, (210, 50, 40) if i == on else (255, 250, 230))
            if num and i == on:
                q = z(u, -212)
                tp.text(q[0], q[1], str(i + 1), "arialblack", 30 * e, (210, 50, 40))
        tp.line([z(-62, 4), z(62, 4)], 9 * e, B)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 170))
        lira(240, 330, 1.0, 10, int(t * 3) % 10, True)
        P.notas(tp, t, 58, 112, 310, 140, 2, (210, 80, 40), 0.9)
        P.notas(tp, t + 1.2, 370, 424, 310, 140, 2, (210, 80, 40), 0.9)
    elif k == 1:
        tp.rect(28, 82, 240, 360, fill=(255, 206, 130))
        tp.rect(240, 82, 452, 360, fill=(44, 50, 104))
        for i in range(12):
            q = i * math.pi / 6 + t * 0.4
            tp.line([(92 + 38 * math.cos(q), 132 + 38 * math.sin(q)), (92 + 48 * math.cos(q), 132 + 48 * math.sin(q))], 6, (250, 170, 50))
        tp.circle(92, 132, 30, fill=(255, 226, 90), outline=(240, 160, 40), w=5)
        tp.circle(396, 130, 30, fill=(255, 246, 210))
        tp.circle(410, 122, 27, fill=(44, 50, 104))
        for i, (x, y) in enumerate(((270, 100), (318, 130), (350, 98), (280, 168), (432, 178), (344, 176))):
            tp.circle(x, y, 2.6 + 1.2 * math.sin(t * 4 + i), fill=(255, 250, 220))
        tp.rect(28, 326, 240, 360, fill=(180, 190, 100))
        tp.rect(240, 326, 452, 360, fill=(40, 70, 90))
        P.figura(tp, 240, 350, 1.08, (220, 90, 60), pelo=(50, 36, 30), brazos=(30, 56), codos=(80, 60), boca=1.0, falda="larga", largo=False, barba=(50, 36, 30), faja=(250, 200, 90), panio=(250, 236, 200), borde=B)
        P.lira(tp, 288, 256, 0.66, oro, B, ang=8, t=t)
        P.notas(tp, t, 120, 176, 250, 130, 2, (200, 70, 40), 0.8)
        P.notas(tp, t + 1.1, 336, 420, 310, 210, 2, (255, 220, 120), 0.8)
    else:
        tp.rect(28, 82, 452, 360, fill=(250, 232, 200))
        for i, (x, a) in enumerate(((94, "¿ASÍ?"), (240, "¿ASÍ?"), (386, "¿O ASÍ?"))):
            on = int(t * 1.5) % 3 == i
            tp.rect(x - 64, 90, x + 64, 236, fill=(255, 214, 120) if on else WHITE, outline=B, w=5, r=10)
            tp.text(x, 106, a, "arialblack", 17, (200, 60, 40) if on else B)
        lira(94, 214, 0.45, 10)
        x = 240
        tp.poly([(x - 46, 224), (x - 40, 128), (x - 26, 122), (x + 46, 224)], fill=oro, outline=B, w=5)
        tp.poly([(x - 33, 211), (x - 29, 146), (x + 18, 211)], fill=(255, 250, 230), outline=B, w=3)
        for i in range(10):
            u = i / 9
            tp.line([(x - 32 + 46 * u, 210), (x - 30 + 41 * u, 149 + 54 * u)], 2.4, (120, 70, 40))
        x = 386
        tp.poly([(x - 50, 220), (x - 38, 126), (x + 38, 126), (x + 50, 220)], fill=(220, 140, 70), outline=B, w=5)
        tp.circle(x, 184, 13, fill=(110, 60, 36), outline=B, w=3)
        for i in range(10):
            tp.line([(x - 40 + 80 * i / 9, 214), (x - 32 + 64 * i / 9, 132)], 2.4, (255, 250, 230))
        P.figura(tp, 240, 357, 0.55, (90, 120, 160), pelo=(236, 232, 226), brazos=(56, 152), codos=(36, 52), boca=-0.2, falda=None, largo=False, lentes=True, borde=B)
        tp.text(110, 304, "¿¿¿???", "arialblack", 32 + 2 * s, (200, 60, 40))
        tp.text(372, 304, "MMM…", "arialblack", 32, B)
""",size=80,sfx="magia",tit="El instrumento de diez cuerdas de la Biblia 🎶📖",alts=("¿Qué es un decacordio?","Cuatro cuerdas más que tu guitarra"),
 desc="«En el decacordio y en el salterio, en tono suave, con el arpa» (Salmo 92:3). El decacordio aparece también en los salmos 33 y 144. En hebreo es «asor», que viene de «diez». Era un instrumento de cuerdas de la familia de las arpas, pero su forma exacta todavía se discute.",q="¿Te animarías a afinarlo?",tags="#biblia #salmos #decacordio #musicabiblica #curiosidadesdeguitarra",tt={"e":"Está en","f":"Y qué forma"})

v(706,"El alquimista de los platillos","oro","rock",
 "¡Los platillos más famosos los descubrió uno que quería fabricar oro! Constantinopla, hace cuatrocientos años. Avedis era alquimista y se la pasaba mezclando metales. Oro no le salió… pero una mezcla sonaba fortísimo y no se rompía. El sultán le puso apellido: Zildjian, el hijo del que hace platillos. La familia los sigue fabricando, y la receta es secreta. ¿Los reconocés de tu batería?",
 ["QUERÍA HACER","ORO… Y LE SALIÓ","UN PLATILLO"],"Constantinopla","fabricar oro","¡TSSSSS!",
 [(None,118),("Oro no",91),("La familia",96)],[(None,"señala"),("fabricar oro","susto"),("Constantinopla","explica"),("Oro no","susto"),("una mezcla","festeja"),("El sultan","explica"),("La familia","explica"),("Los reconoces","señala")],
 [("Constantinopla","El sultan","AVEDIS, UN","ALQUIMISTA DE 1618"),("El sultan","La familia","ZILDJIAN: HIJO DEL","QUE HACE PLATILLOS"),("La familia","Los reconoces","400 AÑOS DE","RECETA SECRETA")],
 ("Los reconoces","¿Los reconocés de","tu batería?"),"der","persiana","luces","""
    k = P.fase(t, TT, ("n", "f"), 2.3)
    B = (40, 26, 14)
    P.tit(tp, w, ("¡QUE SEA ORO!", "¡TSSSSSS!", "RECETA SECRETA")[k], AC, m=46)
    s = math.sin(t * 2.4)
    oro = (255, 204, 70)

    def platillo(x, y, rx, ry, ang, c=oro):
        z = P.giro(x, y, 1, ang)
        def el(a, b, dy=0):
            return [z(a * math.cos(i * math.pi / 14), dy + b * math.sin(i * math.pi / 14)) for i in range(28)]
        tp.poly(el(rx, ry), fill=c, outline=B, w=5)
        tp.poly(el(rx * 0.72, ry * 0.7), outline=(200, 140, 40), w=3)
        tp.poly(el(rx * 0.26, ry * 0.55, -ry * 0.3), fill=(255, 226, 130), outline=B, w=4)

    def avedis(x, y, e, **o):
        man = P.figura(tp, x, y, e, (130, 80, 150), pelo=(120, 110, 104), falda="larga", largo=False, barba=(120, 110, 104), faja=(230, 180, 70), borde=B, **o)
        h = y - 200 * e
        tp.poly(P.suave([(x - 36 * e, h + 20 * e), (x - 38 * e, h - 4 * e), (x, h - 22 * e), (x + 38 * e, h - 4 * e), (x + 36 * e, h + 20 * e), (x, h + 12 * e)]), fill=(240, 236, 224), outline=B, w=4 * e)
        tp.circle(x, h + 2 * e, 7 * e, fill=(210, 60, 60), outline=B, w=3 * e)
        return man
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(90, 60, 80))
        for i in range(3):
            tp.rect(286, 128 + i * 50, 440, 134 + i * 50, fill=(150, 96, 60), outline=B, w=3)
            for j in range(4):
                x = 306 + j * 36
                tp.poly([(x - 10, 127 + i * 50), (x - 10, 110 + i * 50), (x - 4, 104 + i * 50), (x - 4, 97 + i * 50), (x + 4, 97 + i * 50), (x + 4, 104 + i * 50), (x + 10, 110 + i * 50), (x + 10, 127 + i * 50)], fill=((120, 200, 220), (230, 120, 110), (160, 210, 120), (240, 200, 100))[(i + j) % 4], outline=B, w=3)
        for i in range(7):
            f = 16 + 9 * math.sin(t * 9 + i * 1.7)
            tp.poly([(176 + i * 20, 356), (186 + i * 20, 340 - f), (196 + i * 20, 356)], fill=((255, 150, 50), (255, 210, 80))[i % 2])
        tp.poly(P.suave([(166, 262), (166, 312), (196, 338), (300, 338), (322, 312), (322, 262)]), fill=(70, 70, 86), outline=B, w=6)
        tp.ellipse(160, 244, 328, 278, fill=(255, 190, 60), outline=B, w=6)
        for i in range(4):
            u = (t * 0.6 + i / 4) % 1
            tp.circle(196 + i * 32, 256 - 34 * u, 9 * (1 - u) + 2, fill=(255, 226, 130), outline=B, w=2)
        avedis(104, 354, 1.0, brazos=(24, 76), codos=(30, 30 + 14 * s), boca=0.4)
        tp.line([(184 + 10 * s, 218), (226 + 16 * s, 256)], 11, B)
        tp.line([(184 + 10 * s, 218), (226 + 16 * s, 256)], 5, (200, 140, 90))
        tp.poly([(212, 158), (224, 134), (266, 134), (278, 158)], fill=oro, outline=B, w=4)
        tp.text(245, 147, "ORO", "arialblack", 14, B)
        tp.text(245, 182, "¿?", "arialblack", 26, (255, 220, 110))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(60, 110, 130))
        for i in range(3):
            x = 104 + i * 136
            tp.poly([(x - 56, 330), (x - 56, 190)] + [(x + 56 * math.cos(q), 190 - 74 * math.sin(q)) for q in [math.pi - j * math.pi / 12 for j in range(13)]] + [(x + 56, 330)], fill=(90, 150, 170), outline=(40, 80, 96), w=5)
        tp.rect(34, 326, 446, 360, fill=(170, 60, 70))
        a = abs(math.sin(t * 5))
        man = avedis(166, 356, 0.96, brazos=(36 + 22 * a, 36 + 22 * a), codos=(-84 + 30 * a, -84 + 30 * a), boca=1.0)
        if a < 0.4:
            P.rayos(tp, 166, man[0][1], 58, 80, 12, (255, 240, 170), t, 6)
        for d, m_ in zip((-1, 1), sorted(man)):
            platillo(m_[0], m_[1], 48, 14, 90 + d * 5)
            tp.circle(m_[0] + d * 15, m_[1], 11, fill=(238, 194, 158), outline=B, w=4)
        P.figura(tp, 350, 354, 1.0, (200, 50, 60), pelo=(40, 30, 28), brazos=(150, 150), codos=(20, 20), boca=1.0, falda="larga", largo=False, barba=(40, 30, 28), faja=oro, borde=B)
        tp.poly(P.suave([(308, 168), (300, 140), (322, 116), (350, 108), (378, 116), (400, 140), (392, 168), (350, 158)]), fill=(250, 246, 236), outline=B, w=5)
        tp.poly([(350, 118), (341, 134), (350, 148), (359, 134)], fill=(60, 180, 130), outline=B, w=3)
        tp.text(344, 98, "¡ME ENCANTA!", "arialblack", 20, (255, 240, 190))
    else:
        tp.rect(34, 82, 446, 360, fill=(50, 44, 70))
        tp.poly([(150, 82), (330, 82), (420, 352), (60, 352)], fill=(80, 70, 110))
        for x, y, a in ((104, 150, -12), (376, 150, 12)):
            q = 7 * math.sin(t * 6 + x)
            tp.line([(x, y), (x, 350)], 7, (190, 196, 210))
            platillo(x, y, 60, 13, a + q)
        for x, y, g, h in ((190, 236, 32, 40), (290, 236, 32, 40), (138, 278, 34, 62), (342, 266, 36, 30)):
            tp.rect(x - g, y, x + g, y + h, fill=(210, 50, 60), outline=B, w=5, r=4)
            tp.ellipse(x - g, y - 11, x + g, y + 11, fill=(244, 238, 226), outline=B, w=5)
        tp.circle(240, 300, 55, fill=(210, 50, 60), outline=B, w=6)
        tp.circle(240, 300, 45, fill=(244, 238, 226), outline=B, w=3)
        z = P.giro(240, 152, 0.94, 3 * s)
        tp.poly([z(-54, -56), z(54, -56), z(54, 40), z(-54, 40)], fill=(255, 240, 200), outline=B, w=5)
        tp.text(*z(0, -38), "RECETA", "arialblack", 18, B)
        for i in range(3):
            tp.rect(*z(-40, -20 + i * 15), *z(40 - i * 14, -11 + i * 15), fill=(60, 50, 50))
        tp.circle(*z(0, 34), 0.1, fill=B)
        q = z(34, 20)
        tp.arc(q[0], q[1] - 8, 9, 180, 360, 6, B)
        tp.rect(q[0] - 15, q[1] - 8, q[0] + 15, q[1] + 16, fill=oro, outline=B, w=4, r=4)
        tp.circle(q[0], q[1] + 4, 4, fill=B)
        tp.text(240, 300, "¡SHHH!", "arialblack", 18, B)
""",size=80,sfx="boom",tit="Buscaba oro… y descubrió el mejor platillo 🥁✨",alts=("El alquimista que inventó un sonido","Cuatrocientos años de receta secreta"),
 desc="Según la historia de la marca, hacia 1618 el alquimista armenio Avedis buscaba fabricar oro en Constantinopla y dio con una aleación de cobre y estaño que sonaba con mucha fuerza sin quebrarse. El sultán le dio el apellido Zildjian: «hijo del que hace platillos». La empresa sigue en manos de la familia y el proceso es secreto.",q="¿Los reconocés de tu batería?",tags="#zildjian #bateria #platillos #historia #curiosidadesdeguitarra",tt={"n":"una mezcla","f":"La familia"})

v(707,"La nota que no se muere nunca","cian","lofi",
 "¡Una guitarra puede sonar como un violín, sin púa y sin arco! El truco es una cajita que entra en la mano, el E-Bow. La inventó Greg Heet en mil novecientos sesenta y nueve. Adentro tiene un electroimán que empuja la cuerda sin tocarla, y la nota no se muere nunca. Eso sí: va de a una cuerda. ¿Qué tema tocarías así?",
 ["UNA GUITARRA","QUE SUENA COMO","UN VIOLÍN"],"El truco","un violin","¿¡SIN PÚA!?",
 [(None,99),("La invento",111),("Eso si",105)],[(None,"señala"),("un violin","susto"),("El truco","explica"),("La invento","explica"),("sin tocarla","susto"),("no se muere","festeja"),("Eso si","explica"),("Que tema","señala")],
 [("El truco","Adentro","EL E-BOW,","DE GREG HEET, 1969"),("Adentro","Eso si","UN IMÁN MUEVE","LA CUERDA"),("Eso si","Que tema","VA DE A UNA","CUERDA POR VEZ")],
 ("Que tema","¿Qué tema","tocarías así?"),"izq","circulo","luces","""
    k = P.fase(t, TT, ("a", "n"), 2.3)
    B = (16, 34, 50)
    P.tit(tp, w, ("SIN PÚA NI ARCO", "MIRÁ SIN TOCAR", "NO SE MUERE NUNCA")[k], AC, m=46)
    s = math.sin(t * 2.4)
    CI = (80, 220, 255)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(40, 40, 84))
        tp.rect(34, 176, 446, 330, fill=(150, 90, 60))
        tp.rect(34, 176, 446, 184, fill=(110, 60, 40))
        tp.rect(34, 322, 446, 330, fill=(110, 60, 40))
        for i in range(6):
            tp.rect(70 + i * 68, 184, 75 + i * 68, 322, fill=(220, 224, 232))
        for i in range(6):
            y = 198 + i * 22
            if i == 2:
                P.vibra(tp, 34, 446, y, 7, t, 6, (255, 220, 110))
            else:
                tp.line([(34, y), (446, y)], 3 + i * 0.6, (226, 230, 236))
        x = 236 + 40 * math.sin(t * 0.9)
        tp.poly(P.suave([(x - 66, 218), (x - 58, 192), (x + 10, 184), (x + 66, 196), (x + 70, 222), (x + 40, 236), (x - 50, 238)]), fill=(196, 204, 216), outline=B, w=6)
        tp.circle(x + 44, 212, 8, fill=CI if int(t * 4) % 2 else (40, 120, 150), outline=B, w=3)
        tp.text(x - 8, 212, "E-BOW", "arialblack", 18, B)
        for i in range(3):
            u = (t * 0.8 + i / 3) % 1
            tp.arc(x, 236, 26 + 44 * u, 30, 150, 4, CI)
        tp.text(118, 118, "PÚA", "arialblack", 26, (230, 236, 246))
        tp.text(240, 118, "DEDOS", "arialblack", 26, (230, 236, 246))
        tp.text(368, 118, "ARCO", "arialblack", 26, (230, 236, 246))
        for x0, x1 in ((86, 150), (188, 292), (322, 414)):
            tp.line([(x0, 126), (x1, 110)], 6, (255, 90, 90))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(24, 34, 60))
        tp.poly([(120, 92), (360, 92), (360, 186), (330, 206), (150, 206), (120, 186)], fill=(196, 204, 216), outline=B, w=6)
        for d, c, n in ((-1, (230, 70, 70), "N"), (1, (70, 130, 230), "S")):
            x = 240 + d * 54
            tp.rect(x - 26, 112, x + 26, 190, fill=c, outline=B, w=5)
            tp.text(x, 130, n, "arialblack", 26, WHITE)
            for j in range(4):
                tp.line([(x - 32, 150 + j * 10), (x + 32, 146 + j * 10)], 6, (240, 170, 80))
        a = 20 * math.sin(t * 13)
        pts = [(40 + i * 10, 278 + a * math.sin(math.pi * i / 40) ** 2) for i in range(41)]
        for g in (1, -1):
            tp.line([(u, 278 + g * 20 * math.sin(math.pi * (u - 40) / 400) ** 2) for u, v_ in pts], 2.4, (70, 90, 130))
        tp.line(pts, 9, (255, 220, 110))
        up = math.cos(t * 13) < 0
        for i in range(5):
            x = 190 + i * 25
            y0, y1 = (258, 220) if up else (220, 258)
            tp.line([(x, y0), (x, y1)], 5, CI)
            dy = -9 if y1 < y0 else 9
            tp.poly([(x - 8, y1 - dy), (x, y1 + dy * 0.4), (x + 8, y1 - dy)], fill=CI)
        tp.text(240, 336, "¡TE EMPUJO, TE EMPUJO!", "arialblack", 21, CI)
    else:
        tp.rect(34, 82, 446, 360, fill=(24, 34, 60))
        for f, (y, tx, c) in enumerate(((146, "CON PÚA", (255, 150, 120)), (268, "CON E-BOW", CI))):
            tp.text(48, y - 40, tx, "arialblack", 21, c, anchor="lm")
            u = (t * 0.42) % 1
            m = int(4 + 74 * u)
            pts = []
            for i in range(m):
                x = 48 + i * 5
                d = math.exp(-i * 0.075) if f == 0 else 1
                pts.append((x, y + 27 * d * math.sin(i * 1.15)))
            tp.line([(44, y), (440, y)], 2, (60, 76, 116))
            tp.line(pts, 6, c)
            q = pts[-1]
            tp.circle(q[0], q[1], 8, fill=WHITE)
        if (t * 0.42) % 1 > 0.45:
            tp.text(420, 106, "ZZZ…", "arialblack", 22, (150, 160, 190), anchor="rm")
        tp.text(240, 334, "LAAAAAAAAAAAAA…"[:4 + int((t * 0.42) % 1 * 12)], "arialblack", 26, CI)
""",size=78,sfx="magia",tit="Una guitarra que suena como un violín 🎸🎻",alts=("La cajita que hace eterna una nota","Toca la cuerda sin tocarla"),
 desc="El EBow (de «electronic bow», arco electrónico) lo inventó Greg Heet en 1969 y salió a la venta en 1976. Genera un campo magnético que hace vibrar la cuerda sin tocarla, así que la nota dura todo lo que quieras. Se lo escucha en «(Don't Fear) The Reaper», de Blue Öyster Cult, y en «E-Bow the Letter», de R.E.M.",q="¿Qué tema tocarías así?",tags="#ebow #guitarraelectrica #efectos #guitarra #curiosidadesdeguitarra",tt={"a":"Adentro","n":"no se muere"})

v(708,"La maquinita que sonaba de verdad","violeta","pop",
 "¡La baterista más famosa de los ochenta era una máquina… y la inventó un guitarrista! Roger Linn estaba cansado de las cajas de ritmos: decía que sonaban a grillos. Entonces grabó a un baterista de verdad, golpe por golpe, y lo metió en un chip. Así salió, en mil novecientos ochenta, la LM-1. La usaron Prince, Queen y Michael Jackson. ¿Preferís baterista o maquinita?",
 ["LA BATERÍA DE","LOS OCHENTA ERA","UNA MÁQUINA"],"Roger","una maquina","¿¡UNA MÁQUINA!?",
 [(None,86),("Entonces",87),("La usaron",103)],[(None,"señala"),("una maquina","susto"),("Roger","explica"),("a grillos","susto"),("Entonces","explica"),("Asi salio","festeja"),("La usaron","festeja"),("Preferis","señala")],
 [("Roger","Entonces","ROGER LINN,","GUITARRISTA"),("Entonces","La usaron","GOLPES DE VERDAD","EN UN CHIP"),("La usaron","Preferis","PRINCE, QUEEN Y","MICHAEL JACKSON")],
 ("Preferis","¿Preferís baterista","o maquinita?"),"der","fundido","luces","""
    k = P.fase(t, TT, ("e", "s"), 2.3)
    B = (34, 20, 54)
    P.tit(tp, w, ("¿GRILLOS?", "GOLPE POR GOLPE", "¡AHORA SÍ!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def linn(x, y, e, **o):
        P.figura(tp, x, y, e, (240, 150, 70), pelo=(110, 70, 44), falda=None, largo=True, pant=(70, 90, 150), borde=B, **o)

    def maquina(x, y, e, on):
        z = P.giro(x, y, e, 0)
        tp.poly([z(-92, -56), z(92, -56), z(104, 50), z(-104, 50)], fill=(70, 66, 84), outline=B, w=6 * e)
        for d in (-1, 1):
            tp.poly([z(d * 92, -58), z(d * 106, -58), z(d * 118, 52), z(d * 104, 52)], fill=(170, 100, 60), outline=B, w=4 * e)
        tp.poly([z(-80, -46), z(-16, -46), z(-17, -22), z(-82, -22)], fill=(60, 10, 20), outline=B, w=3 * e)
        q = z(-49, -34)
        tp.text(q[0], q[1], "120", "arialblack", 21 * e, (255, 70, 80))
        q = z(40, -34)
        tp.text(q[0], q[1], "LM-1", "arialblack", 22 * e, (255, 210, 110))
        for f in range(2):
            for i in range(6):
                a, b = z(-90 + i * 31, -10 + f * 28), z(-65 + i * 31, 12 + f * 28)
                tp.rect(a[0], a[1], b[0], b[1], fill=((255, 220, 110), (255, 120, 190), (120, 220, 255))[(i + f) % 3] if (i + f * 6) in on else (150, 146, 170), outline=B, w=3 * e, r=3)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(120, 90, 180))
        tp.rect(34, 326, 446, 360, fill=(80, 56, 130))
        linn(128, 352, 1.02, brazos=(152, 152), codos=(48, 48), boca=-0.6)
        tp.rect(254, 270, 420, 336, fill=(200, 196, 210), outline=B, w=6, r=8)
        for i in range(4):
            tp.circle(282 + i * 36, 288, 9, fill=(90, 80, 110), outline=B, w=3)
            on = int(t * 6) % 4 == i
            tp.rect(270 + i * 36, 306, 294 + i * 36, 324, fill=(255, 120, 120) if on else (120, 110, 140), outline=B, w=3, r=3)
        for i, (x, y) in enumerate(((286, 236), (384, 214))):
            q = 5 * abs(math.sin(t * 8 + i * 1.6))
            for d in (-1, 1):
                tp.line([(x + d * 4, y - q), (x + d * 20 + 8, y - 20 - q), (x + d * 26 + 10, y + 12 - q)], 5, B)
            tp.ellipse(x - 34, y - 13 - q, x + 26, y + 13 - q, fill=(120, 200, 90), outline=B, w=4)
            tp.circle(x - 32, y - 5 - q, 15, fill=(140, 220, 100), outline=B, w=4)
            tp.circle(x - 36, y - 8 - q, 4, fill=B)
            for d in (0, 1):
                tp.line([(x - 40 + d * 9, y - 18 - q), (x - 56 + d * 22, y - 42 - q)], 4, B)
        for i, (x, y) in enumerate(((290, 158), (390, 134), (250, 118))):
            if (int(t * 5) + i) % 3:
                tp.text(x, y, "CRI", "arialblack", 25, (255, 240, 150))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(50, 40, 90))
        a = abs(math.sin(t * 6))
        tp.circle(120, 292, 52, fill=(230, 80, 90), outline=B, w=6)
        tp.circle(120, 292, 41, fill=(246, 240, 230), outline=B, w=3)
        tp.rect(48, 214, 100, 246, fill=(230, 80, 90), outline=B, w=5, r=4)
        tp.ellipse(46, 206, 102, 222, fill=(246, 240, 230), outline=B, w=4)
        q = 7 * math.sin(t * 6)
        tp.line([(186, 350), (186, 214)], 6, (200, 200, 214))
        tp.line([(150, 212 - q), (222, 212 + q)], 9, (255, 210, 90))
        tp.line([(74, 206 - 34 * a), (112, 164 - 26 * a)], 8, (240, 200, 140))
        tp.line([(116, 160 - 26 * a), (172, 100)], 27, B)
        tp.line([(116, 160 - 26 * a), (172, 100)], 18, (90, 200, 190))
        tp.circle(114, 162 - 26 * a, 13, fill=(244, 206, 170), outline=B, w=4)
        P.rayos(tp, 74, 210, 32, 46, 8, (255, 240, 150), t, 5) if a < 0.3 else None
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            x = 208 + 74 * u
            tp.poly([(x, 262), (x + 18, 274), (x, 286)], fill=(255, 220, 110))
            tp.line([(x - 16, 274), (x, 274)], 6, (255, 220, 110))
        for i in range(4):
            for d in (0, 1):
                y = 226 + i * 30
                tp.line([(306 if d == 0 else 418, y), (292 if d == 0 else 432, y)], 8, (200, 206, 220))
        tp.rect(306, 206, 418, 336, fill=(40, 120, 100), outline=B, w=6, r=8)
        for i in range(9):
            h = 6 + 24 * abs(math.sin(i * 1.9 + int(t * 6)))
            tp.line([(324 + i * 9.6, 262 - h), (324 + i * 9.6, 262 + h)], 5, (190, 255, 210))
        tp.text(362, 316, "CHIP", "arialblack", 20, (230, 255, 240))
        tp.text(316, 128, ("¡PUM!", "¡TAC!", "¡TSS!")[int(t * 2) % 3], "arialblack", 40, (255, 150, 210))
    else:
        tp.rect(34, 82, 446, 360, fill=(120, 40, 140))
        for i in range(12):
            q = i * math.pi / 6 + t * 0.3
            tp.poly([(min(446, max(34, a)), min(360, max(82, b))) for a, b in ((240, 210), (240 + 330 * math.cos(q), 210 + 330 * math.sin(q)), (240 + 330 * math.cos(q + 0.26), 210 + 330 * math.sin(q + 0.26)))], fill=(150, 60, 170))
        tp.rect(34, 318, 446, 360, fill=(70, 24, 90))
        on = {(0, 6, 2), (6, 3, 8), (0, 4, 10), (6, 1, 9)}
        pat = ((0, 7), (6,), (3, 9), (6, 1))[int(t * 5) % 4]
        maquina(240, 262, 1.1, pat)
        linn(94, 346, 0.84, brazos=(150, 40), codos=(20, 30), boca=1.0, guita=None)
        P.figura(tp, 392, 346, 0.84, (90, 60, 200), pelo=(30, 24, 30), piel=(196, 140, 104), brazos=(40, 150), codos=(30, 20), boca=1.0, falda=None, largo=False, pant=(90, 60, 200), borde=B)
        P.notas(tp, t, 176, 310, 186, 126, 4, (255, 220, 110), 0.8)
""",size=80,sfx="buzz",tit="La baterista de los 80 era una máquina 🥁🤖",alts=("La inventó un guitarrista harto de los grillos","El chip que grabó a un baterista"),
 desc="La LM-1, del ingeniero y guitarrista Roger Linn, salió en 1980 y fue la primera caja de ritmos con sonidos grabados de una batería real, tocada por el baterista de sesión Art Wood. Se fabricaron apenas unas 525, y la usaron Prince, Queen, Michael Jackson, Peter Gabriel y Human League, entre muchos otros.",q="¿Preferís baterista o maquinita?",tags="#rogerlinn #cajaderitmos #ochentas #bateria #curiosidadesdeguitarra",tt={"e":"Entonces","s":"Así salió"})

v(709,"Los chicos que no querían jugar","verde","folk",
 "¡Jesús contó que hay gente a la que ninguna música le viene bien! Decía que eran como unos chicos en la plaza. Los otros les reclaman: les tocamos la flauta, y no bailaron; les cantamos algo triste, y no lloraron. O sea: con la música alegre, no; con la triste, tampoco. ¡No había forma de conformarlos! Está en Mateo once. ¿Conocés a alguien así?",
 ["NINGUNA MÚSICA","LES VENÍA","BIEN"],"Decia","ninguna musica","¿¡NINGUNA!?",
 [(None,97),("les cantamos",98),("No habia",159)],[(None,"señala"),("ninguna musica","susto"),("Decia","explica"),("les tocamos","festeja"),("les cantamos","explica"),("O sea","explica"),("No habia","susto"),("Conoces","señala")],
 [("Decia","les cantamos","TOCARON LA FLAUTA","Y NADIE BAILÓ"),("les cantamos","No habia","CANTARON TRISTE","Y NADIE LLORÓ"),("No habia","Conoces","MATEO 11:","NADA LES VENÍA BIEN")],
 ("Conoces","¿Conocés a","alguien así?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("c", "n"), 2.3)
    B = (30, 60, 40)
    P.tit(tp, w, ("¡A BAILAR!", "¡BUAAA!", "NI FU NI FA")[k], AC, m=46)
    s = math.sin(t * 2.4)
    R = ((230, 100, 80), (90, 140, 210), (240, 190, 80), (150, 100, 190))

    def plaza(c, p):
        tp.rect(28, 82, 452, 360, fill=c)
        for x, h, cc in ((66, 96, (240, 214, 170)), (150, 70, (226, 190, 146)), (330, 80, (240, 214, 170)), (416, 104, (226, 190, 146))):
            tp.rect(x - 44 if x > 72 else 28, 306 - h, min(452, x + 44), 306, fill=cc, outline=B, w=4)
            tp.poly([(x - 9, 306), (x - 9, 306 - h * 0.42), (x + 9, 306 - h * 0.42), (x + 9, 306)], fill=(120, 84, 60))
        tp.rect(28, 304, 452, 360, fill=p)

    def nene(x, y, e, i, **o):
        P.figura(tp, x, y, e, R[i], pelo=((60, 40, 30), (110, 70, 40), (40, 30, 28), (90, 56, 36))[i], borde=B, falda="corta" if i % 2 else None, largo=bool(i % 2), faja=(250, 240, 210), **o)

    def quietos():
        for j, x in enumerate((330, 404)):
            nene(x, 352, 0.76, 2 + j, brazos=(-34, -34), codos=(-62, -62), boca=-0.5)
    if k == 0:
        plaza((180, 224, 240), (222, 200, 150))
        g = 10 * abs(math.sin(t * 5))
        nene(94, 352 - g * 0.4, 0.8, 0, brazos=(-52, 52), codos=(-60, 40), boca=0)
        y = 352 - g * 0.4 - 146 * 0.8
        z = P.giro(98, y, 1, 14)
        tp.poly([z(0, -6), z(66, -6), z(66, 6), z(0, 6)], fill=(200, 140, 80), outline=B, w=4)
        for i in range(4):
            tp.circle(*z(24 + i * 10, 0), 2.6, fill=B)
        nene(204, 352 - g, 0.8, 1, brazos=(140 + 20 * s, 140 - 20 * s), codos=(20, 20), boca=1.0)
        quietos()
        P.notas(tp, t, 120, 270, 176, 126, 4, (220, 80, 60), 0.85)
        tp.text(368, 176, "…", "arialblack", 40, B)
    elif k == 1:
        plaza((150, 170, 190), (170, 170, 150))
        nene(94, 352, 0.8, 0, brazos=(66, 66), codos=(120, 120), boca=-1.0)
        nene(204, 352, 0.8, 1, brazos=(26, 26), codos=(66, 66), boca=-1.0)
        for x in (94, 204):
            for d in (-1, 1):
                for i in range(2):
                    u = (t * 1.1 + i / 2) % 1
                    px, py = x + d * (16 + 16 * u), 214 + 60 * u
                    tp.poly([(px, py - 9), (px - 6, py + 3), (px, py + 8), (px + 6, py + 3)], fill=(60, 140, 230), outline=B, w=2)
        quietos()
        P.notas(tp, t, 120, 270, 176, 130, 2, (60, 80, 120), 0.8)
        tp.text(368, 176, "…", "arialblack", 40, B)
    else:
        tp.rect(28, 82, 452, 360, fill=(236, 246, 214))
        for x, tx, c, f in ((92, "ALEGRE", (240, 190, 70), 1), (388, "TRISTE", (110, 150, 210), -1)):
            tp.circle(x, 164, 48, fill=c, outline=B, w=6)
            for d in (-1, 1):
                tp.circle(x + d * 16, 154, 6, fill=B)
            tp.arc(x, 172 if f > 0 else 196, 20, 20 if f > 0 else 200, 160 if f > 0 else 340, 6, B)
            tp.text(x, 236, tx, "arialblack", 23, B)
            q = 0.8 + 0.2 * abs(math.sin(t * 4 + f))
            tp.line([(x - 44 * q, 164 - 44 * q), (x + 44 * q, 164 + 44 * q)], 11, (220, 60, 50))
            tp.line([(x + 44 * q, 164 - 44 * q), (x - 44 * q, 164 + 44 * q)], 11, (220, 60, 50))
        nene(240, 352, 1.12, 2, brazos=(-34, -34), codos=(-62, -62), boca=-0.7, gira=0.8 * s)
        tp.text(110, 312, "¡NO!", "arialblack", 34, (220, 60, 50))
        tp.text(372, 312, "¡TAMPOCO!", "arialblack", 23, (220, 60, 50))
""",size=80,sfx="magia",tit="A esta gente ninguna música le venía bien 🎶🙄",alts=("Les tocamos la flauta y no bailaron","La comparación más graciosa de Jesús"),
 desc="«Os tocamos flauta, y no bailasteis; os endechamos, y no lamentasteis» (Mateo 11:17). Jesús compara a su generación con chicos sentados en la plaza que no se conforman con ningún juego: ni con la música de fiesta ni con la de duelo.",q="¿Conocés a alguien así?",tags="#biblia #jesus #mateo11 #musicabiblica #curiosidadesdeguitarra",tt={"c":"les cantamos","n":"No había"})

v(710,"El piano que traía bombo","rojo","epica",
 "¡Hubo pianos que venían con el bombo incluido! Hace más de doscientos años, a los vieneses los volvían locos las bandas de los jenízaros, los soldados turcos: bombo, platillos y triángulo. Mozart las imitó en su Marcha turca. Y los fabricantes fueron más lejos: pusieron un pedal que golpeaba la madera, ¡pum!, y tocaba campanitas. ¿Lo pisarías todo el tiempo?",
 ["HUBO PIANOS","CON EL BOMBO","INCLUIDO"],"Hace mas","bombo incluido","¿¡CON BOMBO!?",
 [(None,91),("Hace mas",112),("pusieron",90)],[(None,"señala"),("bombo incluido","susto"),("Hace mas","explica"),("bombo, platillos","festeja"),("Mozart","explica"),("pusieron","explica"),("pum","susto"),("Lo pisarias","señala")],
 [("Hace mas","Mozart","JENÍZAROS: BOMBO,","PLATILLO Y TRIÁNGULO"),("Mozart","pusieron","MOZART LOS IMITÓ:","LA MARCHA TURCA"),("pusieron","Lo pisarias","UN PEDAL QUE","HACÍA ¡PUM!")],
 ("Lo pisarias","¿Lo pisarías","todo el tiempo?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("m", "p"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("¡LLEGA LA BANDA!", "MARCHA TURCA", "¡PUM! ¡TILÍN!")[k], AC, m=42)
    s = math.sin(t * 2.4)
    oro = (250, 200, 80)
    SK = (238, 194, 158)

    def gorro(x, y, e):
        h = y - 200 * e
        tp.poly([(x - 27 * e, h + 16 * e), (x - 30 * e, h - 14 * e), (x - 25 * e, h - 44 * e), (x + 25 * e, h - 44 * e), (x + 30 * e, h - 14 * e), (x + 27 * e, h + 16 * e), (x, h + 6 * e)], fill=(250, 246, 236), outline=B, w=4 * e)
        tp.line([(x - 26 * e, h + 9 * e), (x, h + 1 * e), (x + 26 * e, h + 9 * e)], 8 * e, oro)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 222, 160))
        tp.rect(44, 334, 446, 360, fill=(216, 160, 100))
        for i in range(9):
            x = 52 + i * 44
            tp.poly([(x, 86), (x + 30, 86), (x + 15, 112 + 3 * math.sin(t * 5 + i))], fill=((210, 60, 60), (250, 246, 236), (60, 150, 130))[i % 3], outline=B, w=2)
        a = abs(math.sin(t * 5))
        q = dict(pelo=(40, 30, 28), falda="larga", largo=False, barba=(40, 30, 28), faja=oro, borde=B, boca=0.7)
        P.figura(tp, 118, 352 - 4 * a, 0.92, (200, 50, 60), brazos=(34, 34), codos=(-74, -74), **q)
        gorro(118, 352 - 4 * a, 0.92)
        tp.circle(118, 278 - 4 * a, 45, fill=(200, 50, 60), outline=B, w=5)
        tp.circle(118, 278 - 4 * a, 35, fill=(250, 244, 230), outline=B, w=3)
        for d in (-1, 1):
            m = (118 + d * (54 + 16 * a), 276 - 4 * a)
            tp.line([m, (118 + d * (30 + 14 * a), 262)], 6, B)
            tp.circle(118 + d * (28 + 14 * a), 262, 9, fill=(240, 230, 210), outline=B, w=3)
            tp.circle(m[0], m[1], 9, fill=SK, outline=B, w=3)
        man = P.figura(tp, 246, 352 - 4 * a, 0.92, (60, 110, 190), brazos=(36 + 22 * a, 36 + 22 * a), codos=(-84 + 30 * a, -84 + 30 * a), **q)
        gorro(246, 352 - 4 * a, 0.92)
        for d, m_ in zip((-1, 1), sorted(man)):
            z = P.giro(m_[0], m_[1], 1, 90 + d * 5)
            for r1, r2, c in ((44, 13, oro), (13, 6, (255, 228, 140))):
                tp.poly([z(r1 * math.cos(i * math.pi / 14), r2 * math.sin(i * math.pi / 14)) for i in range(28)], fill=c, outline=B, w=4)
            tp.circle(m_[0] + d * 14, m_[1], 10, fill=SK, outline=B, w=4)
        man = P.figura(tp, 360, 352 - 4 * a, 0.92, (60, 150, 120), brazos=(40, 104), codos=(-90, 60), **q)
        gorro(360, 352 - 4 * a, 0.92)
        x, y = man[1][0] + 2, man[1][1] + 34
        tri = [(x, y - 26), (x + 22, y + 12), (x - 22, y + 12), (x - 3, y - 22)]
        tp.line(tri, 11, B)
        tp.line(tri, 5, (230, 236, 246))
        tp.circle(man[1][0], man[1][1], 9, fill=SK, outline=B, w=3)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(110, 160, 160))
        for x in (96, 394):
            tp.rect(x - 32, 104, x + 32, 214, fill=(84, 130, 134), outline=(230, 200, 130), w=5, r=20)
        man = P.figura(tp, 245, 356, 1.12, (210, 60, 60), pelo=(246, 244, 238), brazos=(24 + 5 * s, 24 - 5 * s), codos=(30, 30), boca=0.4, falda=None, largo=False, borde=B)
        for d in (-1, 1):
            for j in range(2):
                tp.circle(245 + d * 34, 158 + j * 17, 10, fill=(246, 244, 238), outline=B, w=3)
        tp.poly([(233, 206), (257, 206), (252, 234), (245, 240), (238, 234)], fill=WHITE, outline=B, w=3)
        tp.rect(104, 286, 386, 340, fill=(150, 84, 50), outline=B, w=6)
        for x in (120, 370):
            tp.rect(x - 8, 340, x + 8, 360, fill=(110, 60, 40), outline=B, w=3)
        P.teclado(tp, 112, 252, 378, 288, 14, (int(t * 6) % 6, 8 + int(t * 6 + 2) % 6), (255, 210, 90), B)
        for d, m_ in zip((-1, 1), sorted(man)):
            tp.circle(m_[0], 262 + 4 * d * s, 11, fill=SK, outline=B, w=4)
        tp.text(245, 314, "MOZART", "arialblack", 26, oro)
        P.notas(tp, t, 70, 150, 240, 130, 2, oro, 0.9)
        P.notas(tp, t + 1.2, 340, 420, 240, 130, 2, oro, 0.9)
    else:
        tp.rect(44, 82, 446, 360, fill=(246, 232, 208))
        tp.rect(44, 344, 446, 360, fill=(190, 130, 90))
        a = max(0, math.sin(t * 4.2)) ** 0.6
        for x in (112, 412):
            tp.poly([(x - 11, 206), (x + 11, 206), (x + 6, 348), (x - 6, 348)], fill=(110, 60, 40), outline=B, w=4)
        tp.rect(70, 136, 436, 210, fill=(160, 90, 54), outline=B, w=6, r=6)
        tp.rect(70, 160, 128, 176, fill=WHITE, outline=B, w=4)
        tp.rect(74, 152, 124, 162, fill=(40, 30, 34))
        tp.text(270, 173, "PIANO", "arialblack", 34, oro)
        y = 246 - 20 * a
        tp.line([(214, 336 + 6 * a), (262, 336 - 8 * a), (262, y)], 8, B)
        tp.circle(262, y, 18, fill=(250, 246, 236), outline=B, w=5)
        tp.poly([(176, 330 + 8 * a), (226, 334 + 6 * a), (226, 344 + 6 * a), (176, 340 + 8 * a)], fill=oro, outline=B, w=4)
        tp.line([(92, 268 + 5 * a), (150, 300 + 8 * a)], 32, B)
        tp.line([(92, 268 + 5 * a), (150, 300 + 8 * a)], 23, WHITE)
        tp.poly(P.suave([(136, 296 + 8 * a), (160, 290 + 8 * a), (176, 306 + 8 * a), (204, 316 + 8 * a), (204, 328 + 8 * a), (150, 326 + 8 * a)]), fill=(40, 30, 34), outline=B, w=4)
        tp.rect(156, 292 + 8 * a, 170, 304 + 8 * a, fill=oro, outline=B, w=3)
        for i in range(3):
            x = 320 + i * 32
            z = P.giro(x, 212, 1, 16 * a * math.sin(t * 22 + i))
            tp.line([z(0, 0), z(0, 14)], 4, B)
            tp.poly([z(-6, 12), z(6, 12), z(13, 36), z(-13, 36)], fill=oro, outline=B, w=4)
            tp.circle(*z(0, 40), 5, fill=B)
        if a > 0.6:
            tp.text(216, 268, "¡PUM!", "arialblack", 32 * a, (210, 50, 50))
            tp.text(350, 282, "¡TILÍN!", "arialblack", 25 * a, (210, 50, 50))
""",size=80,sfx="boom",tit="El piano que venía con bombo incluido 🎹🥁",alts=("La Marcha turca tenía un secreto","Un pedal que hacía ¡pum!"),
 desc="A fines del siglo XVIII las bandas militares de los jenízaros estaban de moda en Europa, y Mozart las imitó en el «Rondó alla turca». Hacia 1800, muchos pianos trajeron un pedal «turco» o «jenízaro»: un mazo golpeaba la tabla armónica como un bombo y, a la vez, sonaban campanitas.",q="¿Lo pisarías todo el tiempo?",tags="#mozart #piano #marchaturca #historiadelamusica #curiosidadesdeguitarra",tt={"m":"Mozart","p":"pusieron"})

v(711,"La isla donde se habla silbando","turquesa","folk",
 "¡Hay una isla donde se habla silbando! Es La Gomera, en las Canarias. Como hay barrancos enormes entre las montañas, los pastores se mandaban mensajes con un silbido que llega a varios kilómetros. No es una clave: es español, silbado. Dos silbidos hacen las vocales y cuatro, las consonantes. ¡Y los chicos lo aprenden en la escuela! ¿Qué dirías vos silbando?",
 ["UNA ISLA DONDE","SE HABLA","SILBANDO"],"Es La Gomera","habla silbando","¿¡SILBANDO!?",
 [(None,92),("Como hay",160),("los chicos",98)],[(None,"señala"),("habla silbando","susto"),("Es La Gomera","explica"),("Como hay","explica"),("No es","explica"),("Dos silbidos","explica"),("los chicos","festeja"),("Que dirias","señala")],
 [("Es La Gomera","No es","LA GOMERA,","ISLAS CANARIAS"),("No es","los chicos","ES ESPAÑOL,","PERO SILBADO"),("los chicos","Que dirias","¡LO ENSEÑAN","EN LA ESCUELA!")],
 ("Que dirias","¿Qué dirías vos","silbando?"),"der","circulo","hojas","""
    k = P.fase(t, TT, ("d", "c"), 2.3)
    B = (20, 60, 66)
    P.tit(tp, w, ("¡FIUUU, FIUUU!", "ASÍ FUNCIONA", "¡HOY, SILBIDO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def silba(x, y, e, d, **o):
        P.figura(tp, x, y, e, brazos=((8, 24) if d > 0 else (24, 8)), codos=((0, 20) if d > 0 else (20, 0)), boca=0.0, borde=B, **o)
        c = [(x - d * 26 * e, y - 128 * e), (x - d * 56 * e, y - 122 * e), (x + d * 6 * e, y - 154 * e)]
        tp.line(c, 18 * e, B)
        tp.line(c, 11 * e, o["ropa"])
        tp.circle(c[2][0], c[2][1], 8 * e, fill=o.get("piel", (238, 194, 158)), outline=B, w=3 * e)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(196, 236, 242))
        tp.poly([(130, 360), (190, 236), (222, 262), (258, 214), (300, 262), (350, 360)], fill=(150, 196, 190))
        tp.poly([(44, 360), (44, 224), (92, 216), (150, 224), (166, 262), (182, 290), (196, 360)], fill=(120, 160, 90), outline=B, w=5)
        tp.poly([(446, 360), (446, 224), (398, 216), (340, 224), (324, 262), (308, 290), (294, 360)], fill=(120, 160, 90), outline=B, w=5)
        tp.poly([(196, 360), (182, 330), (240, 344), (308, 330), (294, 360)], fill=(80, 170, 200))
        silba(100, 222, 0.58, 1, ropa=(210, 90, 60), sombrero=(230, 200, 130), falda=None, largo=False, pant=(80, 70, 60))
        silba(390, 222, 0.58, -1, ropa=(80, 110, 190), sombrero=(230, 200, 130), falda=None, largo=False, pant=(80, 70, 60))
        for i in range(4):
            u = (t * 0.45 + i / 4) % 1
            x = 142 + 200 * u
            tp.arc(x, 136, 16 + 8 * math.sin(math.pi * u), -55, 55, 6, (230, 110, 60))
        tp.line([(176, 300), (314, 300)], 6, B)
        for d in (-1, 1):
            tp.poly([(245 + d * 82, 300), (245 + d * 64, 289), (245 + d * 64, 311)], fill=B)
        tp.text(245, 274, "KILÓMETROS", "arialblack", 17, B)
    elif k == 1:
        n = int(t * 1.6) % 6
        cur = ([(0, .22), (1, .22)], [(0, .78), (1, .78)], [(0, .8), (.5, .3), (1, .25)], [(0, .25), (.5, .7), (1, .75)], [(0, .3), (.5, .85), (1, .3)], [(0, .8), (.5, .2), (1, .8)])
        for f, (y, tx, ini, c) in enumerate(((104, "VOCALES: 2 SILBIDOS", 0, (230, 110, 60)), (232, "CONSONANTES: 4 SILBIDOS", 2, (40, 130, 170)))):
            tp.text(245, y, tx, "arialblack", 24, c)
            m = 2 if f == 0 else 4
            for i in range(m):
                on = n == ini + i
                an = 116 if f == 0 else 86
                x = 245 + (i - (m - 1) / 2) * (an + 14)
                tp.rect(x - an / 2, y + 22, x + an / 2, y + 100, fill=c if on else (236, 246, 244), outline=B, w=5, r=10)
                pts = [(x - an * 0.34 + an * 0.68 * a, y + 32 + 58 * b) for a, b in cur[ini + i]]
                if len(pts) == 3:
                    pts = [(pts[0][0] * (1 - u) ** 2 + 2 * u * (1 - u) * pts[1][0] + u * u * pts[2][0], pts[0][1] * (1 - u) ** 2 + 2 * u * (1 - u) * (2 * pts[1][1] - (pts[0][1] + pts[2][1]) / 2) + u * u * pts[2][1]) for u in [j / 12 for j in range(13)]]
                tp.line(pts, 8, WHITE if on else c)
                tp.circle(pts[-1][0], pts[-1][1], 7, fill=WHITE if on else c)
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 236, 200))
        tp.rect(44, 338, 446, 360, fill=(210, 160, 110))
        tp.rect(176, 98, 436, 210, fill=(40, 100, 84), outline=(140, 90, 56), w=9)
        tp.text(306, 128, "FIU = HOLA", "arialblack", 23, (236, 246, 236))
        P.onda(tp, 206, 406, 174, 13, t * 0.5, (255, 220, 120), 5, 0.07)
        silba(106, 354, 1.02, 1, ropa=(90, 70, 160), pelo=(110, 70, 44), falda="larga", largo=True)
        for i, x in enumerate((220, 306, 392)):
            silba(x, 354 - 4 * abs(math.sin(t * 5 + i)), 0.62, 1 if i < 2 else -1, ropa=((230, 100, 70), (60, 150, 200), (240, 180, 60))[i], pelo=((50, 36, 30), (150, 90, 50), (30, 26, 28))[i], piel=((238, 194, 158), (214, 164, 124), (238, 194, 158))[i], falda="corta" if i == 1 else None, largo=i == 1, pant=(70, 80, 120))
""",size=78,sfx="chime",tit="La isla donde se habla silbando 🏝️😗🎶",alts=("Español, pero silbado","El idioma que cruza barrancos"),
 desc="El silbo gomero es el español de la isla de La Gomera, en las Canarias, hablado con silbidos: dos para las cinco vocales y cuatro para las consonantes. Lo usaban los pastores para comunicarse de un barranco a otro, se enseña en las escuelas de la isla desde 1999 y es Patrimonio de la Humanidad de la Unesco desde 2009.",q="¿Qué dirías vos silbando?",tags="#silbogomero #lagomera #canarias #silbido #curiosidadesdeguitarra",tt={"d":"Dos silbidos","c":"los chicos"})

v(712,"El tambor que cuenta chistes","lima","reggae",
 "¡Hay un tambor que habla, y se entiende lo que dice! Es de los yoruba, en Nigeria. Su idioma es casi una melodía: las mismas sílabas, más graves o más agudas, son otra palabra. El tambor tiene forma de reloj de arena: al apretar las cuerdas, la nota sube. Así imita la voz, y hasta cuenta chistes y refranes. ¿Qué te gustaría que dijera?",
 ["HAY UN TAMBOR","QUE HABLA Y","SE LE ENTIENDE"],"Es de los","tambor que habla","¿¡HABLA!?",
 [(None,93),("El tambor tiene",110),("Asi imita",128)],[(None,"señala"),("tambor que habla","susto"),("Es de los","explica"),("Su idioma","explica"),("El tambor tiene","explica"),("la nota sube","festeja"),("Asi imita","festeja"),("Que te","señala")],
 [("Es de los","El tambor tiene","IDIOMA YORUBA:","CASI UNA MELODÍA"),("El tambor tiene","Asi imita","APRETÁS LAS CUERDAS","Y LA NOTA SUBE"),("Asi imita","Que te","CUENTA CHISTES","Y REFRANES")],
 ("Que te","¿Qué te gustaría","que dijera?"),"izq","persiana","hojas","""
    k = P.fase(t, TT, ("e", "a"), 2.3)
    B = (24, 40, 16)
    P.tit(tp, w, ("CADA TONO, OTRA PALABRA", "¡SUBE LA NOTA!", "¡TIENE CHISTES!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(40, 70, 40))
        n = int(t * 2.2) % 3
        for i, (y, tx, c) in enumerate(((286, "GRAVE", (90, 170, 220)), (226, "MEDIO", (250, 200, 80)), (166, "AGUDO", (250, 120, 90)))):
            x = 104 + i * 136
            tp.rect(x - 58, y, x + 58, 352, fill=c if n == i else (76, 112, 70), outline=B, w=5, r=8)
            tp.text(x, y + 24, tx, "arialblack", 21, B if n == i else (190, 220, 170))
            q = 12 * abs(math.sin(t * 6.9)) if n == i else 0
            tp.circle(x, y - 34 - q, 27, fill=c if n == i else (110, 146, 100), outline=B, w=5)
            tp.text(x, y - 34 - q, "BA", "arialblack", 22, B)
        tp.text(144, 116, "MISMA SÍLABA…", "arialblack", 21, (230, 250, 200))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(70, 90, 40))
        a = 0.5 + 0.5 * math.sin(t * 3.2)
        cx = 186
        g = 1 - 0.42 * a
        tp.poly([(cx - 66, 128), (cx - 20, 226), (cx - 66, 324), (cx + 66, 324), (cx + 20, 226), (cx + 66, 128)], fill=(150, 84, 46), outline=B, w=5)
        for i in range(-5, 6):
            u = i / 5
            tp.line([(cx + 74 * u, 130), (cx + 66 * u * g, 226), (cx + 74 * u, 322)], 4, (250, 226, 170))
        tp.line([(cx - 68 * g, 226), (cx + 68 * g, 226)], 8, (220, 90, 60))
        for y in (124, 328):
            tp.ellipse(cx - 78, y - 18, cx + 78, y + 18, fill=(250, 238, 210), outline=B, w=6)
        for d in (-1, 1):
            x = cx + d * (74 * g + 14)
            tp.poly([(x, 226), (x + d * 24, 206), (x + d * 24, 217), (x + d * 46, 217), (x + d * 46, 235), (x + d * 24, 235), (x + d * 24, 246)], fill=(250, 120, 90), outline=B, w=4)
        tp.rect(372, 120, 386, 330, fill=(40, 56, 24), outline=B, w=4, r=7)
        for i in range(6):
            tp.line([(364, 138 + i * 35), (394, 138 + i * 35)], 3, (170, 200, 110))
        P.nota(tp, 376, 318 - 170 * a, 1.3, (255, 226, 90))
        tp.text(314, 122, "¡IIII!" if a > 0.7 else "", "arialblack", 24, (255, 226, 90))
        tp.text(314, 338, "¡OOOO!" if a < 0.3 else "", "arialblack", 17, (255, 226, 90))
    else:
        tp.rect(34, 82, 446, 360, fill=(230, 160, 80))
        tp.rect(34, 322, 446, 360, fill=(190, 110, 60))
        g = 4 * abs(math.sin(t * 5))
        man = P.figura(tp, 118, 352, 1.04, (60, 130, 200), pelo=(26, 22, 24), piel=(112, 74, 52), brazos=(40, 74 + 9 * math.sin(t * 9)), codos=(-90, 14), boca=0.6, falda="larga", largo=False, faja=(250, 210, 80), borde=B)
        tp.poly([(90, 156), (94, 130), (130, 124), (148, 134), (146, 156), (118, 148)], fill=(250, 210, 80), outline=B, w=4)
        z = P.giro(196, 262, 0.62, 78)
        tp.poly([z(-60, -90), z(-18, 0), z(-60, 90), z(60, 90), z(18, 0), z(60, -90)], fill=(150, 84, 46), outline=B, w=4)
        for i in range(-3, 4):
            tp.line([z(i * 21, -90), z(i * 15, 0), z(i * 21, 90)], 3, (250, 226, 170))
        for y in (-90, 90):
            tp.poly([z(70 * math.cos(j * math.pi / 12), y + 16 * math.sin(j * math.pi / 12)) for j in range(24)], fill=(250, 238, 210), outline=B, w=4)
        a, b = man[1]
        for g_, c_ in ((13, B), (6, (240, 200, 140))):
            tp.line([(a, b), (a + 15, b + 10), (a + 16, b + 26), (a + 4, b + 38)], g_, c_)
        tp.circle(a, b, 9, fill=(112, 74, 52), outline=B, w=4)
        for i, (x, r, p) in enumerate(((318, (210, 70, 90), (112, 74, 52)), (400, (90, 160, 80), (92, 60, 44)))):
            P.figura(tp, x, 354 - g * (1 + i), 0.76, r, pelo=(26, 22, 24), piel=p, brazos=(-36, -36), codos=(-30, -30), boca=1.0, falda="corta" if i == 0 else None, largo=False, ojos=False, gira=0.6 * s, borde=B)
        tp.poly([(238, 200), (262, 168), (278, 176)], fill=WHITE, outline=B, w=4)
        tp.rect(214, 96, 436, 172, fill=WHITE, outline=B, w=5, r=20)
        tp.poly([(246, 184), (262, 164), (274, 168)], fill=WHITE)
        tp.text(325, 134, "¡TUN, TIN, TON!", "arialblack", 21, (200, 70, 60))
""",size=80,sfx="boom",tit="El tambor que habla y cuenta chistes 🥁🗣️",alts=("Un tambor que se entiende","¿Cómo hace un tambor para hablar?"),
 desc="El dùndún es el tambor parlante de los yoruba, de Nigeria. El yoruba es un idioma tonal, con tres tonos principales, y el tambor imita esas subidas y bajadas apretando las cuerdas que unen los dos parches. Con él se dan anuncios, saludos, refranes, poesía y hasta chistes.",q="¿Qué te gustaría que dijera?",tags="#tamborparlante #yoruba #percusion #africa #curiosidadesdeguitarra",tt={"e":"El tambor tiene","a":"Así imita"})

v(713,"El violín de Einstein","azul","vals",
 "¡Este violín se vendió en más de un millón de dólares, y no es un Stradivarius! Era de Einstein. Lo bautizó Lina, como a todos los que tuvo. En mil novecientos treinta y dos, poco antes de dejar Alemania, se lo regaló a un amigo. Decía que, si no fuera físico, sería músico. Y que muchas veces pensaba en música. ¿Qué hubieras elegido vos?",
 ["¿DE QUIÉN ERA","ESTE VIOLÍN DE","UN MILLÓN?"],"Era de","un millon","¡UN MILLÓN!",
 [(None,107),("En mil",97),("Decia",113)],[(None,"señala"),("un millon","susto"),("Era de","festeja"),("Lo bautizo","explica"),("En mil","explica"),("Decia","explica"),("pensaba","festeja"),("Que hubieras","señala")],
 [("Era de","En mil","ALBERT EINSTEIN","LE DECÍA LINA"),("En mil","Decia","1932: SE LO REGALÓ","A UN AMIGO"),("Decia","Que hubieras","«SI NO FUERA FÍSICO,","SERÍA MÚSICO»")],
 ("Que hubieras","¿Qué hubieras","elegido vos?"),"der","fundido","notas","""
    k = P.fase(t, TT, ("e", "r", "d"), 2.3)
    B = (24, 40, 80)
    P.tit(tp, w, ("¿QUIÉN DA MÁS?", "¡SE LLAMA LINA!", "UN REGALO", "¿FÍSICO O MÚSICO?")[k], AC, m=46)
    s = math.sin(t * 2.4)
    SK = (238, 194, 158)
    CA = (240, 238, 232)

    def violin(x, y, e, ang):
        z = P.giro(x, y, e, ang)
        tp.line([z(0, -56), z(0, -146)], 17 * e, B)
        tp.circle(*z(0, -156), 11 * e, fill=(150, 80, 40), outline=B, w=4 * e)
        tp.poly(P.suave([z(-34, -52), z(0, -64), z(34, -52), z(38, -28), z(24, -6), z(40, 20), z(44, 44), z(0, 64), z(-44, 44), z(-40, 20), z(-24, -6), z(-38, -28)]), fill=(200, 106, 50), outline=B, w=5 * e)
        for d in (-1, 1):
            tp.line([z(d * 15, -14), z(d * 19, 0), z(d * 15, 14)], 4 * e, B)
        tp.line([z(0, -144), z(0, -4)], 10 * e, (60, 40, 36))
        tp.poly([z(-9, 30), z(9, 30), z(5, 56), z(-5, 56)], fill=(60, 40, 36))
        for j in (-1.5, -0.5, 0.5, 1.5):
            tp.line([z(j * 3, -144), z(j * 4, 40)], 1.6, (244, 240, 230))
        tp.line([z(-13, 16), z(13, 16)], 5 * e, (244, 214, 160))

    def einstein(x, y, e, **o):
        h = y - 178 * e
        for i in range(9):
            q = math.radians(200 + i * 17.5)
            tp.circle(x + 34 * e * math.cos(q), h + 6 * e + 34 * e * math.sin(q), (13 + 3 * (i % 2)) * e, fill=CA, outline=B, w=4 * e)
        man = P.figura(tp, x, y, e, (120, 90, 70), pelo=CA, falda=None, largo=False, pant=(70, 74, 96), borde=B, **o)
        for i in range(7):
            q = math.radians(205 + i * 21.5)
            tp.circle(x + 27 * e * math.cos(q), h + 4 * e + 27 * e * math.sin(q), 11 * e, fill=CA)
        tp.poly(P.suave([(x - 15 * e, y - 156 * e), (x - 6 * e, y - 166 * e), (x, y - 163 * e), (x + 6 * e, y - 166 * e), (x + 15 * e, y - 156 * e), (x, y - 158 * e)]), fill=CA, outline=B, w=2.5 * e)
        return man
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(200, 60, 70))
        for i in range(9):
            tp.rect(28 + i * 48, 82, 50 + i * 48, 300, fill=(176, 44, 56))
        tp.rect(120, 300, 316, 360, fill=(150, 96, 60), outline=B, w=5)
        P.rayos(tp, 218, 214, 92, 108, 14, (255, 220, 120), t, 5)
        violin(218, 238, 0.86, 0)
        v_ = ("300.000", "600.000", "900.000", "1.100.000")[int(t * 2.2) % 4]
        tp.rect(300, 98, 444, 146, fill=WHITE, outline=B, w=5, r=8)
        tp.text(372, 122, "$ " + v_, "arialblack", 19, (200, 50, 60))
        a = abs(math.sin(t * 4))
        z = P.giro(424, 318, 1, -50 * a)
        tp.line([z(0, 0), z(-62, -14)], 9, B)
        tp.rect(340, 324, 392, 338, fill=(150, 96, 60), outline=B, w=4)
        q = z(-62, -14)
        z2 = P.giro(q[0], q[1], 1, -50 * a + 12)
        tp.poly([z2(-14, -22), z2(14, -22), z2(14, 22), z2(-14, 22)], fill=(150, 96, 60), outline=B, w=5)
        for i, x in enumerate((60, 100)):
            y = 316 - 30 * max(0, math.sin(t * 3 + i * 2))
            tp.rect(x - 7, y, x + 7, 360, fill=SK, outline=B, w=3)
            tp.circle(x, y - 22, 22, fill=WHITE, outline=B, w=5)
            tp.text(x, y - 22, str(7 + i * 5), "arialblack", 18, B)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(150, 200, 230))
        tp.rect(28, 330, 452, 360, fill=(180, 130, 90))
        tp.rect(54, 104, 146, 214, fill=(220, 240, 250), outline=WHITE, w=8)
        man = einstein(214, 354, 1.16, brazos=(-60, 60), codos=(-30, 60), boca=0.0)
        violin(258, 206, 0.62, 74)
        q = 14 * math.sin(t * 5)
        tp.line([(268 + q, 158), (240 + q, 262)], 5, (110, 60, 40))
        for m_ in (man[1], (241 + q, 258)):
            tp.circle(m_[0], m_[1], 10, fill=SK, outline=B, w=4)
        P.corazon(tp, 386, 150 + 3 * s, 42 + 3 * s, (230, 70, 90))
        tp.text(386, 146 + 3 * s, "LINA", "arialblack", 22, WHITE)
        P.notas(tp, t, 330, 430, 330, 226, 3, (40, 90, 180), 0.9)
    elif k == 2:
        tp.rect(28, 82, 452, 360, fill=(176, 190, 214))
        tp.rect(28, 118, 452, 268, fill=(50, 110, 100), outline=B, w=5)
        tp.rect(28, 224, 452, 236, fill=(240, 210, 120))
        for i in range(4):
            tp.rect(46 + i * 106, 138, 122 + i * 106, 206, fill=(255, 236, 170), outline=B, w=5, r=6)
        tp.rect(28, 300, 452, 360, fill=(150, 150, 164))
        for i in range(16):
            x = 34 + (i * 157.3 + (i * i * 31.7) % 97) % 412
            y = 88 + (i * 61.3 + t * 46) % 262
            tp.circle(x, y, 3.4, fill=WHITE)
        einstein(142, 354, 1.02, brazos=(20, 66), codos=(20, 26 + 5 * s), boca=0.3)
        P.figura(tp, 340, 354, 1.02, (60, 70, 100), pelo=(90, 70, 56), brazos=(66, 20), codos=(26 - 5 * s, 20), boca=1.0, falda=None, largo=False, pant=(50, 54, 74), lentes=True, borde=B)
        z = P.giro(241, 240 + 4 * s, 1, 4 * s)
        tp.poly(P.suave([z(-54, -10), z(-30, -20), z(4, -13), z(34, -22), z(52, 0), z(34, 22), z(4, 13), z(-30, 20), z(-54, 10)]), fill=(70, 44, 40), outline=B, w=5)
        tp.poly([z(-14, -16), z(0, -30), z(14, -30), z(26, -17)], outline=B, w=5)
        P.corazon(tp, 241, 122 + 2 * s, 17, (230, 70, 90))
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 236, 190))
        einstein(240, 356, 1.0, brazos=(20, 152), codos=(20, 52), boca=0.2)
        for d, x in ((-1, 104), (1, 376)):
            y = 156 + 4 * math.sin(t * 2 + d)
            for j, r in ((0, 7), (1, 11)):
                tp.circle(240 + d * (52 + j * 22), 190 - j * 14, r, fill=WHITE, outline=B, w=4)
            tp.ellipse(x - 72, y - 50, x + 72, y + 50, fill=WHITE, outline=B, w=5)
            if d < 0:
                tp.text(x, y, "E = mc²", "arialblack", 27, (40, 90, 180))
            else:
                P.nota(tp, x - 30, y + 24, 0.95, (230, 70, 90))
                P.nota(tp, x + 14, y + 18, 0.95, (230, 70, 90))
        tp.text(104, 290, "¿FÍSICO?", "arialblack", 23, (40, 90, 180))
        tp.text(376, 290, "¿MÚSICO?", "arialblack", 23, (230, 70, 90))
""",size=78,sfx="magia",tit="El violín de un millón de dólares 🎻🧠",alts=("Einstein tocaba el violín","El violín que se llamaba Lina"),
 desc="En octubre de 2025, un violín de 1894 que había sido de Albert Einstein se remató en Inglaterra por 860.000 libras. Einstein les decía «Lina» a sus violines, y este se lo dio en 1932 a su amigo, el físico Max von Laue, poco antes de irse de Alemania. En 1929 dijo: «Si no fuera físico, probablemente sería músico. A menudo pienso en música».",q="¿Qué hubieras elegido vos?",tags="#einstein #violin #musica #historia #curiosidadesdeguitarra",tt={"e":"Einstein","r":"En mil","d":"Decía"})

v(714,"El disco que estaba prohibido grabar","lacre","vals",
 "¡Le prohibieron grabar este disco… y lo grabó igual! Milán, mil novecientos dos. Fred Gaisberg buscaba voces para un invento nuevo: el gramófono. Un tenor joven le pidió cien libras por diez arias. Gaisberg preguntó a Londres, y le contestaron: carísimo, te prohibimos grabar. ¡No hizo caso! Las grabó en una tarde, en un hotel. El tenor era Enrico Caruso. ¿Vos hubieras desobedecido?",
 ["LE PROHIBIERON","GRABAR… Y LO","GRABÓ IGUAL"],"Milan","grabo igual","¡PROHIBIDO!",
 [(None,91),("Un tenor",90),("El tenor era",83)],[(None,"señala"),("grabo igual","susto"),("Milan","explica"),("Un tenor","explica"),("carisimo","susto"),("No hizo","festeja"),("El tenor era","festeja"),("Vos hubieras","señala")],
 [("Milan","pregunto","MILÁN, 1902:","UN INVENTO NUEVO"),("pregunto","El tenor era","«CARÍSIMO:","PROHIBIDO GRABAR»"),("El tenor era","Vos hubieras","EL TENOR ERA","ENRICO CARUSO")],
 ("Vos hubieras","¿Vos hubieras","desobedecido?"),"izq","fundido","notas","""
    k = P.fase(t, TT, ("p", "n"), 2.3)
    B = (76, 34, 26)
    P.tit(tp, w, ("EL GRAMÓFONO", "DESDE LONDRES…", "¡A GRABAR!")[k], AC, m=44)
    s = math.sin(t * 2.4)
    oro = (244, 190, 80)
    SK = (238, 194, 158)

    def bocina(x, y, e, d, a=0):
        z = P.giro(x, y, e, a)
        q = lambda u, v_: z(d * u, v_)
        tp.poly([q(0, 8), q(0, -8), q(40, -20), q(92, -58), q(92, 58), q(40, 20)], fill=oro, outline=B, w=5 * e)
        tp.poly([q(92 + 19 * math.cos(i * math.pi / 12), 62 * math.sin(i * math.pi / 12)) for i in range(24)], fill=(160, 90, 40), outline=B, w=6 * e)
        for i in (-1, 1):
            tp.line([q(20, i * 6), q(86, i * 30)], 3 * e, (200, 140, 50))
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(226, 190, 140))
        tp.rect(40, 330, 440, 360, fill=(170, 110, 74))
        for i in range(8):
            tp.rect(58 + i * 50, 82, 70 + i * 50, 330, fill=(216, 176, 124))
        P.figura(tp, 116, 354, 1.02, (90, 80, 100), pelo=(90, 60, 44), sombrero=(70, 60, 80), brazos=(22, 70), codos=(4, 20 + 6 * s), boca=0.7, falda=None, largo=False, pant=(60, 54, 70), borde=B)
        tp.rect(46, 300, 96, 348, fill=(150, 90, 56), outline=B, w=5, r=5)
        tp.line([(60, 300), (60, 290), (82, 290), (82, 300)], 5, B)
        tp.rect(210, 318, 384, 354, fill=(150, 90, 56), outline=B, w=5)
        tp.rect(228, 270, 366, 318, fill=(190, 120, 70), outline=B, w=6, r=4)
        tp.ellipse(222, 246, 372, 282, fill=(30, 26, 30), outline=B, w=4)
        tp.ellipse(276, 257, 318, 270, fill=(200, 60, 50))
        q = t * 5
        tp.line([(297 + 24 * math.cos(q), 263 + 6 * math.sin(q)), (297 + 66 * math.cos(q), 263 + 14 * math.sin(q))], 3, (120, 116, 126))
        tp.line([(368, 300), (392, 300), (392, 316)], 6, B)
        tp.line([(330, 258), (336, 226), (318, 214)], 9, B)
        bocina(322, 214, 1.02, 1, -42)
        P.notas(tp, t, 236, 300, 226, 128, 3, (180, 50, 40), 0.85)
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(150, 170, 176))
        z = P.giro(240, 222, 1, -3 + 1.5 * s)
        tp.poly([z(-160, -116), z(160, -116), z(160, 116), z(-160, 116)], fill=(255, 244, 208), outline=B, w=6)
        tp.poly([z(-160, -116), z(160, -116), z(160, -78), z(-160, -78)], fill=(60, 80, 130), outline=B, w=5)
        tp.text(*z(0, -97), "TELEGRAMA", "arialblack", 25, WHITE)
        u = (t / 2.3) % 1 if not TT else min(1, (t - TT["p"]) / 3.4)
        for i, (tx, sz) in enumerate((("MUY CARO.", 32), ("TE PROHIBIMOS", 32), ("GRABAR.", 32))):
            m = int(max(0, min(1, u * 3.2 - i)) * len(tx) + 0.5)
            if m:
                a, b = z(-138, -48 + i * 44)
                tp.text(a, b, tx[:m], "arialblack", sz, (190, 50, 40) if i else B, anchor="lm")
        a, b = z(140, 92)
        tp.text(a, b, "— LONDRES", "arialblack", 20, B, anchor="rm")
    else:
        tp.rect(40, 82, 440, 360, fill=(190, 90, 80))
        tp.rect(40, 334, 440, 360, fill=(120, 60, 50))
        for i in range(6):
            tp.rect(40 + i * 70, 82, 74 + i * 70, 334, fill=(176, 76, 68))
        g = 3 * abs(math.sin(t * 5))
        P.figura(tp, 128, 354, 1.12, (50, 44, 60), pelo=(40, 30, 30), brazos=(40, 74), codos=(20, 26 + 8 * s), boca=1.0, falda=None, largo=False, pant=(50, 44, 60), manga=(50, 44, 60), borde=B)
        tp.poly([(114, 200), (142, 200), (136, 232), (128, 240), (120, 232)], fill=WHITE, outline=B, w=3)
        tp.poly([(116, 200), (128, 206), (140, 200), (140, 212), (128, 206), (116, 212)], fill=(190, 40, 50), outline=B, w=2)
        tp.line([(118, 177), (128, 173), (138, 177)], 5, (40, 30, 30))
        tp.rect(286, 272, 420, 318, fill=(190, 120, 70), outline=B, w=6, r=4)
        tp.rect(296, 318, 410, 356, fill=(150, 90, 56), outline=B, w=5)
        tp.ellipse(290, 250, 416, 282, fill=(30, 26, 30), outline=B, w=4)
        tp.ellipse(334, 260, 372, 272, fill=(200, 60, 50))
        tp.line([(350, 262), (356, 214), (344, 200)], 9, B)
        bocina(348, 200, 1.0, -1, 6)
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            tp.arc(160 + 60 * u, 184, 10 + 24 * u, -45, 45, 6, (255, 226, 150))
        tp.text(330, 112, "¡LAAAA!", "arialblack", 32, (255, 236, 190))
""",size=78,sfx="buzz",tit="Le prohibieron grabar este disco… y lo grabó igual 🎙️📀",alts=("El telegrama que nadie obedeció","La tarde que grabó Caruso"),
 desc="El 11 de abril de 1902, en un hotel de Milán, Fred Gaisberg grabó diez arias al joven tenor Enrico Caruso por cien libras. Según contó después, desde Londres le habían telegrafiado: «Precio exorbitante, le prohibimos grabar». Caruso terminó siendo la primera gran estrella del disco.",q="¿Vos hubieras desobedecido?",tags="#caruso #opera #gramofono #historiadelamusica #curiosidadesdeguitarra",tt={"p":"preguntó","n":"No hizo"})

v(715,"La broma más famosa de internet","violeta","pop",
 "¡La broma más famosa de internet es una canción de los ochenta! La canta Rick Astley: Never Gonna Give You Up, de mil novecientos ochenta y siete. Veinte años después, alguien prometió un video buenísimo… y el enlace llevaba a esta canción. Cayeron millones. El primero de abril de dos mil ocho, YouTube lo hizo en su propia portada. ¿Caíste alguna vez?",
 ["LA BROMA MÁS","FAMOSA DE","INTERNET"],"La canta","internet","¡CAÍSTE!",
 [(None,99),("Veinte",86),("El primero",111)],[(None,"señala"),("internet","susto"),("La canta","festeja"),("Veinte","explica"),("el enlace","susto"),("Cayeron","festeja"),("El primero","explica"),("Caiste","señala")],
 [("La canta","Veinte","RICK ASTLEY,","AÑO 1987"),("Veinte","El primero","EL ENLACE ERA","UNA TRAMPA"),("El primero","Caiste","¡HASTA YOUTUBE","HIZO LA BROMA!")],
 ("Caiste","¿Caíste","alguna vez?"),"der","persiana","luces","""
    k = P.fase(t, TT, ("v", "p"), 2.3)
    B = (34, 20, 54)
    P.tit(tp, w, ("¡A BAILAR!", "TOCÁ EL ENLACE…", "¡TODOS IGUALES!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def canta(x, y, e, f=0.0):
        q = math.sin(t * 5 + f)
        P.figura(tp, x + 5 * e * q, y, e, (214, 184, 140), pelo=(214, 120, 60), brazos=(40 + 26 * q, 40 - 26 * q), codos=(76, 76), boca=0.8 + 0.2 * q, falda=None, largo=False, pant=(60, 64, 96), paso_=6 * e * q, borde=B)
        tp.poly(P.suave([(x + 5 * e * q - 24 * e, y - 190 * e), (x + 5 * e * q - 16 * e, y - 218 * e), (x + 5 * e * q + 22 * e, y - 222 * e), (x + 5 * e * q + 32 * e, y - 200 * e), (x + 5 * e * q + 10 * e, y - 198 * e)]), fill=(214, 120, 60), outline=B, w=max(2, 4 * e))
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(90, 60, 150))
        for i in range(7):
            h = 40 + 70 * abs(math.sin(t * 4 + i * 1.3))
            tp.rect(48 + i * 58, 330 - h, 90 + i * 58, 330, fill=((255, 110, 180), (110, 210, 255), (255, 214, 100))[i % 3])
        tp.rect(34, 330, 446, 360, fill=(60, 36, 110))
        for d in (-1, 1):
            tp.poly([(240 + d * 190, 82), (240 + d * 130, 82), (240 + d * 20, 330), (240 + d * 110, 330)], fill=(120, 86, 190))
        canta(240, 352, 1.14)
        P.notas(tp, t, 70, 140, 236, 130, 2, (255, 220, 110), 0.95)
        P.notas(tp, t + 1.1, 340, 420, 236, 130, 2, (255, 150, 210), 0.95)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(50, 40, 90))
        u = (t * 0.42) % 1
        tp.rect(54, 100, 426, 344, fill=(238, 236, 250), outline=B, w=6, r=12)
        tp.rect(54, 100, 426, 132, fill=(150, 130, 210), outline=B, w=5, r=12)
        for i in range(3):
            tp.circle(78 + i * 22, 116, 7, fill=((255, 110, 110), (255, 214, 100), (120, 220, 130))[i])
        if u < 0.5:
            tp.text(240, 168, "¡EL VIDEO MÁS", "arialblack", 26, B)
            tp.text(240, 200, "INCREÍBLE!", "arialblack", 26, B)
            on = u > 0.4
            tp.rect(120, 232, 360, 296, fill=(230, 60, 90) if not on else (180, 30, 60), outline=B, w=6, r=14)
            tp.text(240, 264, "VER AHORA", "arialblack", 29, WHITE)
            v_ = smooth(min(1, u / 0.36))
            x, y = 400 - 90 * v_, 340 - 62 * v_
            tp.poly([(x, y), (x, y + 44), (x + 11, y + 34), (x + 20, y + 52), (x + 29, y + 47), (x + 20, y + 30), (x + 34, y + 29)], fill=WHITE, outline=B, w=4)
        else:
            P.rayos(tp, 240, 240, 96, 100, 0, WHITE, t)
            tp.rect(60, 136, 420, 338, fill=(255, 150, 200))
            canta(240, 336, 0.88)
            tp.text(112, 172, "¡JA!", "arialblack", 30, (120, 20, 80))
            tp.text(370, 172, "¡JA!", "arialblack", 30, (120, 20, 80))
    else:
        tp.rect(34, 82, 446, 360, fill=(238, 236, 250))
        n = int(t * 2.4) % 6
        for i in range(6):
            x, y = 104 + (i % 3) * 136, 158 + (i // 3) * 136
            tp.rect(x - 60, y - 62, x + 60, y + 46, fill=((255, 150, 200), (130, 200, 250), (255, 214, 110), (160, 226, 150), (250, 170, 120), (190, 160, 240))[i], outline=(230, 40, 80) if i == n else B, w=9 if i == n else 5, r=8)
            canta(x, y + 42, 0.42, i)
            tp.line([(x - 54, y + 58), (x + 40 - (i % 3) * 14, y + 58)], 7, (150, 140, 180))
""",size=80,sfx="buzz",tit="La broma más famosa de internet es una canción 😂🎤",alts=("¿Caíste alguna vez en esta trampa?","El enlace que engañó a millones"),
 desc="El «rickroll» nació en 2007: el enlace prometía un video espectacular y abría «Never Gonna Give You Up», de Rick Astley. El 1 de abril de 2008 YouTube lo hizo con los videos de su portada, y en julio de 2021 el video superó los mil millones de reproducciones.",q="¿Caíste alguna vez?",tags="#rickroll #rickastley #ochentas #internet #curiosidadesdeguitarra",tt={"v":"Veinte","p":"El primero"})

v(716,"Salieri y Mozart, amigos","pizarra","vals",
 "¡Salieri no envenenó a Mozart: hasta escribieron una canción juntos! La película los pinta como enemigos, pero en dos mil quince apareció en Praga una partitura perdida, con música de los dos. Era para festejar que una cantante amiga se había curado. Además, Salieri fue maestro de Beethoven, de Schubert, de Liszt ¡y del hijo de Mozart! ¿Le creías a la película?",
 ["SALIERI NO","ENVENENÓ","A MOZART"],"La pelicula","cancion juntos","¿¡JUNTOS!?",
 [(None,91),("en dos mil",107),("Ademas",90)],[(None,"señala"),("cancion juntos","susto"),("La pelicula","explica"),("en dos mil","explica"),("Era para","festeja"),("Ademas","explica"),("del hijo","susto"),("Le creias","señala")],
 [("en dos mil","Era para","PRAGA, 2015:","PARTITURA PERDIDA"),("Era para","Ademas","FESTEJABAN A UNA","AMIGA CURADA"),("Ademas","Le creias","MAESTRO DEL","HIJO DE MOZART")],
 ("Le creias","¿Le creías a","la película?"),"izq","circulo","notas","""
    k = P.fase(t, TT, ("j", "m"), 2.3)
    P.tit(tp, w, ("¿ENEMIGOS?", "¡COLEGAS!", "EL PROFE SALIERI")[k], AC, m=46)
    s = math.sin(t * 2.4)
    MO = dict(pelo=(240, 238, 232), falda=None, largo=False, borde=TIZA)

    def rulos(x, y, e):
        for d in (-1, 1):
            for j in range(2):
                tp.circle(x + d * 31 * e, y - (176 - j * 15) * e, 9 * e, fill=(240, 238, 232), outline=TIZA, w=2.5)
    if k == 0:
        P.figura(tp, 128, 352, 1.12, (90, 70, 130), brazos=(-52, 24), codos=(-46, 10), boca=-0.6, pant=(70, 60, 100), **MO)
        rulos(128, 352, 1.12)
        P.figura(tp, 352, 352, 1.12, (190, 70, 70), brazos=(24, -52), codos=(10, -46), boca=-0.6, pant=(130, 60, 60), **MO)
        rulos(352, 352, 1.12)
        z = P.giro(240, 200, 1, 6 * s)
        tp.poly([z(-9, -44), z(9, -44), z(9, -24), z(26, 4), z(22, 36), z(-22, 36), z(-26, 4), z(-9, -24)], fill=(90, 170, 110), outline=TIZA, w=5)
        tp.rect(*z(-8, -58), *z(8, -44), fill=(190, 140, 90), outline=TIZA, w=3) if abs(s) < 2 else None
        tp.circle(*z(0, 6), 11, fill=TIZA)
        for d in (-1, 1):
            tp.circle(*z(d * 4.5, 5), 3, fill=(40, 80, 60))
        q = 0.85 + 0.15 * abs(math.sin(t * 4))
        for d in (-1, 1):
            tp.line([(240 - 58 * q, 200 - d * 58 * q), (240 + 58 * q, 200 + d * 58 * q)], 13, ROJO)
        tp.text(240, 304, "MITO", "arialblack", 34, (255, 214, 110))
    elif k == 1:
        tp.rect(150, 108, 330, 344, fill=(250, 240, 210), outline=TIZA, w=4)
        for f in range(4):
            for j in range(5):
                tp.line([(164, 130 + f * 42 + j * 6), (316, 130 + f * 42 + j * 6)], 1.8, (110, 90, 70))
            for i in range(5):
                tp.ellipse(172 + i * 30, 132 + f * 42 + (i * 5 + f * 3) % 4 * 6, 184 + i * 30, 141 + f * 42 + (i * 5 + f * 3) % 4 * 6, fill=(60, 44, 40))
                tp.line([(183 + i * 30, 136 + f * 42 + (i * 5 + f * 3) % 4 * 6), (183 + i * 30, 116 + f * 42 + (i * 5 + f * 3) % 4 * 6)], 3, (60, 44, 40))
        tp.text(204, 322, "Mozart", "arialblack", 17, (190, 60, 60))
        tp.text(280, 322, "Salieri", "arialblack", 17, (90, 70, 150))
        P.figura(tp, 84, 352, 1.0, (190, 70, 70), brazos=(20, 100 + 10 * s), codos=(10, 30), boca=1.0, pant=(130, 60, 60), **MO)
        rulos(84, 352, 1.0)
        P.figura(tp, 396, 352, 1.0, (90, 70, 130), brazos=(100 - 10 * s, 20), codos=(30, 10), boca=1.0, pant=(70, 60, 100), **MO)
        rulos(396, 352, 1.0)
    else:
        P.figura(tp, 94, 352, 1.08, (90, 70, 130), brazos=(18, 96), codos=(10, 20 + 10 * s), boca=0.7, pant=(70, 60, 100), **MO)
        rulos(94, 352, 1.08)
        for i, (n, r, p) in enumerate((("BEETHOVEN", (90, 120, 170), (80, 60, 50)), ("SCHUBERT", (120, 150, 100), (90, 60, 40)), ("LISZT", (170, 130, 80), (220, 190, 120)), ("¡MOZART HIJO!", (190, 70, 70), (190, 140, 80)))):
            x, y = 240 + (i % 2) * 136, 194 + (i // 2) * 136
            g = 4 * abs(math.sin(t * 4 + i * 1.3))
            P.figura(tp, x, y - g, 0.5, r, pelo=p, brazos=(24, 150 if int(t * 1.5) % 4 == i else 24), codos=(20, 10), boca=0.8, falda=None, largo=i == 2, pant=(70, 80, 100), lentes=i == 1, borde=TIZA)
            tp.text(x, y + 14, n, "arialblack", 16, (255, 214, 110) if i == 3 else TIZA)
""",size=80,sfx="magia",tit="Salieri no envenenó a Mozart: escribieron juntos 🎼🤝",alts=("La película te mintió","La partitura perdida de Mozart y Salieri"),
 desc="En 2015 apareció en Praga la cantata «Per la ricuperata salute di Ofelia», de 1785, con música de Mozart, de Salieri y de un tal Cornetti, para celebrar que la soprano Nancy Storace había recuperado la voz. Salieri fue maestro de Beethoven, Schubert, Liszt y del hijo menor de Mozart; lo del veneno es un rumor que los historiadores descartan.",q="¿Le creías a la película?",tags="#mozart #salieri #musicaclasica #historia #curiosidadesdeguitarra",tt={"j":"en dos mil","m":"Además"})

v(717,"El gallo jefe canta primero","naranja","folk",
 "¡Los gallos cantan por orden de jerarquía! El jefe va primero, y los demás esperan su turno, según el rango. Lo descubrieron en Japón: si sacan al jefe, arranca el segundo. ¿Y cómo saben la hora? No es por el sol: tienen un reloj adentro, y sin ver el amanecer cantan igual. ¿A vos te despierta alguno?",
 ["LOS GALLOS","CANTAN POR","JERARQUÍA"],"El jefe va","jerarquia","¡QUIQUIRIQUÍ!",
 [(None,110),("Y como",121),("tienen un",160)],[(None,"señala"),("jerarquia","susto"),("El jefe va","explica"),("Lo descubrieron","explica"),("Y como","susto"),("tienen un","festeja"),("A vos","señala")],
 [("El jefe va","Y como","PRIMERO EL JEFE,","DESPUÉS EL RESTO"),("Y como","tienen un","¿ES POR EL SOL?","¡NO!"),("tienen un","A vos","TIENEN UN RELOJ","ADENTRO")],
 ("A vos","¿A vos te","despierta alguno?"),"der","barrido","hojas","""
    k = P.fase(t, TT, ("c", "r"), 2.3)
    B = (84, 40, 22)
    P.tit(tp, w, ("¡PRIMERO EL JEFE!", "¿ES POR EL SOL?", "¡RELOJ INTERNO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def gallo(x, y, e, canta, c, cola):
        z = P.giro(x, y, e, -7 if canta else 0)
        for d in (-1, 1):
            tp.line([z(d * 9 + 2, -34), z(d * 10, -5), z(d * 10 + 11, -3)], 7 * e, (236, 160, 40))
        for i, (a, b) in enumerate(((-66, -112), (-80, -88), (-78, -60))):
            pts = P.suave([z(-22, -58), z((a - 22) / 2 - 12, (b - 58) / 2 - 18), z(a, b)])[:-6]
            tp.line(pts, 19 * e, B)
            tp.line(pts, 11 * e, cola[i])
        for i in range(3):
            tp.circle(*z(22 + i * 11, -132 - (7 if i == 1 else 0)), 9 * e, fill=(226, 50, 50), outline=B, w=3 * e)
        tp.poly(P.suave([z(-42, -54), z(-20, -74), z(8, -82), z(16, -112), z(32, -128), z(48, -116), z(48, -94), z(42, -60), z(20, -32), z(-20, -30)]), fill=c, outline=B, w=5 * e)
        tp.poly(P.suave([z(-26, -58), z(-2, -66), z(12, -54), z(-4, -40), z(-20, -42)]), fill=cola[1], outline=B, w=3 * e)
        if canta:
            tp.poly([z(47, -114), z(74, -122), z(49, -104)], fill=(250, 190, 60), outline=B, w=3 * e)
            tp.poly([z(48, -103), z(68, -92), z(46, -95)], fill=(250, 190, 60), outline=B, w=3 * e)
        else:
            tp.poly([z(47, -112), z(70, -103), z(47, -96)], fill=(250, 190, 60), outline=B, w=3 * e)
        tp.circle(*z(47, -86), 7 * e, fill=(226, 50, 50), outline=B, w=3 * e)
        tp.circle(*z(36, -111), 4.4 * e, fill=B)
    C1 = ((60, 130, 100), (40, 90, 120), (90, 60, 120))
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(255, 206, 150))
        n = int(t * 1.5) % 4
        for i, (x, y, e, c) in enumerate(((128, 266, 1.0, (236, 120, 50)), (268, 296, 0.84, (240, 230, 214)), (388, 322, 0.66, (190, 110, 70)))):
            tp.rect(x - 58 * e, y, x + 56 * e, 360, fill=(180, 120, 70), outline=B, w=5)
            tp.text(x, (y + 360) / 2, "%dº" % (i + 1), "arialblack", 34 * e, WHITE)
            gallo(x, y, e, n == i, c, C1)
        if n < 3:
            tp.text((322, 346, 374)[n], (112, 150, 156)[n], "¡KIKIRIKÍ!", "arialblack", (28, 24, 20)[n], (206, 60, 40))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(180, 220, 240))
        tp.rect(28, 326, 452, 360, fill=(150, 190, 90))
        P.rayos(tp, 338, 176, 60, 78, 12, (250, 180, 60), t, 7)
        tp.circle(338, 176, 50, fill=(255, 220, 90), outline=B, w=5)
        q = 0.85 + 0.15 * abs(math.sin(t * 4))
        for d in (-1, 1):
            tp.line([(338 - 60 * q, 176 - d * 60 * q), (338 + 60 * q, 176 + d * 60 * q)], 14, (214, 50, 40))
        gallo(156, 338, 1.2, False, (236, 120, 50), C1)
        tp.text(96, 126, "¿?", "arialblack", 46 + 3 * s, (206, 60, 40))
    else:
        tp.rect(28, 82, 452, 360, fill=(44, 44, 92))
        for i, (x, y) in enumerate(((64, 110), (120, 150), (380, 112), (426, 170), (340, 96), (60, 214), (410, 236))):
            tp.circle(x, y, 2.6 + 1.3 * math.sin(t * 4 + i), fill=(255, 246, 210))
        tp.rect(28, 334, 452, 360, fill=(60, 80, 70))
        can = int(t * 1.4) % 2 == 0
        gallo(226, 346, 1.62, can, (236, 120, 50), C1)
        x, y = 226, 258
        tp.circle(x, y, 37, fill=WHITE, outline=B, w=6)
        for i in range(12):
            q = i * math.pi / 6
            tp.line([(x + 27 * math.cos(q), y + 27 * math.sin(q)), (x + 32 * math.cos(q), y + 32 * math.sin(q))], 3, B)
        for r, q in ((24, t * 2.4), (16, t * 0.2 + 2)):
            tp.line([(x, y), (x + r * math.sin(q), y - r * math.cos(q))], 6, (206, 60, 40) if r == 24 else B)
        tp.circle(x, y, 5, fill=B)
        if can:
            tp.text(376, 206, "¡KIKI", "arialblack", 27, (255, 214, 110))
            tp.text(376, 238, "RIKÍ!", "arialblack", 27, (255, 214, 110))
""",size=80,sfx="buzz",tit="Los gallos cantan por orden de jerarquía 🐓⏰",alts=("El gallo jefe canta primero","¿Cómo sabe la hora un gallo?"),
 desc="Investigadores de la Universidad de Nagoya, en Japón, mostraron que los gallos tienen un reloj interno de unas 23,8 horas: cantan antes del amanecer aunque no vean la luz (2013). Y en grupo cantan por rango: primero el jefe y después los demás; si el jefe no está, empieza el segundo (2015).",q="¿A vos te despierta alguno?",tags="#gallo #animales #ciencia #sonido #curiosidadesdeguitarra",tt={"c":"Y cómo","r":"tienen un"})
