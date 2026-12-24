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
