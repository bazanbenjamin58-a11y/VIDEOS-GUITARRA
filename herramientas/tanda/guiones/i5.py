v(424,"La voz que nadie podía escuchar","lacre","vals",
 "¡La primera voz grabada de la historia se hizo para mirarla, no para escucharla! En mil ochocientos sesenta, Scott de Martinville registró una canción como un dibujo en papel ahumado. Nadie podía oírlo… ¡hasta dos mil ocho! Una computadora lo hizo sonar. ¿Qué voz guardarías vos?",
 ["LA PRIMERA VOZ","GRABADA NO SE","PODÍA ESCUCHAR"],"En mil","mirarla","¡PARA MIRARLA!",
 [(None,146),("Nadie",107),("computadora",111)],[(None,"señala"),("mirarla","susto"),("En mil","explica"),("Nadie","explica"),("computadora","festeja"),("Que voz","señala")],
 [("En mil","Nadie","1860: UNA CANCIÓN","DIBUJADA EN PAPEL"),("Nadie","computadora","148 AÑOS SIN QUE","NADIE LA OYERA"),("computadora","Que voz","EN 2008, UNA PC","LA HIZO SONAR")],
 ("Que voz","¿Qué voz","guardarías vos?"),"izq","fundido","notas","""
    P.tit(tp, w, "EL DIBUJO DE UNA VOZ", AC, m=36)
    B = (58, 32, 16)
    u = P.paso(t, TT, "x", dur=0.4)
    q = lambda k: math.sin(k * 0.55) * math.sin(k * 0.083) * (0.5 + 0.5 * math.sin(k * 0.021))
    tp.poly([(54, 92), (54, 226), (152, 186), (152, 134)], fill=(214, 164, 84), outline=B, w=5)
    for i in range(1, 4):
        x = 54 + i * 25
        d = 67 - i * 10.2
        tp.line([(x, 159 - d), (x, 159 + d)], 3, (160, 112, 50))
    tp.ellipse(38, 90, 70, 228, fill=(104, 66, 34), outline=B, w=5)
    tp.rect(150, 128, 166, 192, fill=(186, 60, 40), outline=B, w=4, r=4)
    a = 7 * q(t * 60)
    tp.line([(166, 160), (212, 160 + a)], 5, B)
    tp.rect(196, 96, 446, 224, fill=(120, 78, 40), outline=B, w=5, r=12)
    tp.rect(208, 104, 434, 216, fill=(42, 36, 38))
    for i in range(4):
        y = 120 + i * 27
        tp.line([(214 + j * 5, y + 11 * q(t * 60 - j * 1.6 - i * 70)) for j in range(44)], 2.6, (244, 236, 214))
    tp.circle(212, 160 + a, 5, fill=(255, 214, 90), outline=B, w=2)
    if u < 0.5:
        for j in range(2):
            k = (t * 0.7 + j / 2) % 1
            tp.arc(54, 159, 20 + 60 * (1 - k), 150, 210, 5, P.lerp3((244, 226, 184), AC, k)) if 54 - 20 - 60 * (1 - k) > 24 else None
    tp.rect(40, 246, 440, 356, fill=(255, 248, 226), outline=B, w=5, r=14)
    if u < 0.5:
        m = 13 * math.sin(t * 2)
        tp.poly([(64 + 9.6 * i, 301 - 38 * math.sin(math.pi * i / 10)) for i in range(11)] + [(160 - 9.6 * i, 301 + 38 * math.sin(math.pi * i / 10)) for i in range(1, 10)], fill=WHITE, outline=B, w=5)
        tp.circle(112 + m, 301, 23, fill=(80, 140, 190), outline=B, w=4)
        tp.circle(112 + m, 301, 10, fill=B)
        tp.text(304, 286, "EN 1860", "arialblack", 34, B)
        tp.text(304, 326, "SOLO SE MIRABA", "arialblack", 23, AC)
    else:
        tp.poly([(66, 286), (84, 286), (110, 262), (110, 340), (84, 316), (66, 316)], fill=AC, outline=B, w=4)
        for j in range(3):
            k = 0.5 + 0.5 * math.sin(t * 9 - j)
            tp.arc(112, 301, 18 + j * 15, -42, 42, 6, P.lerp3((255, 248, 226), AC, 0.3 + 0.7 * k))
        tp.text(304, 286, "EN 2008", "arialblack", 34, B)
        tp.text(304, 326, "¡SE ESCUCHÓ!", "arialblack", 26, AC)
""",size=66,sfx="magia",tit="La primera voz grabada… ¡nadie la podía escuchar! 🗣️📜",alts=("148 años de silencio","La canción que estaba dibujada en humo"),
 desc="El 9 de abril de 1860, Édouard-Léon Scott de Martinville registró a alguien cantando Au clair de la lune con su fonoautógrafo, que dibujaba el sonido sobre papel ahumado. Recién en 2008 lograron reproducirlo.",q="¿Qué voz guardarías vos?",tags="#historiadelamusica #grabacion #sonido #musica #curiosidadesdeguitarra",tt={'x': 'Una computadora'})

v(425,"El órgano que toca una cueva","turquesa","epica",
 "¡Hay un órgano que no tiene tubos: toca una cueva entera! Está en Luray, Estados Unidos. Leland Sprinkle, un matemático, visitó las cavernas con su hijo, y escuchó una estalactita sonar. Eligió y pulió las mejores, y les puso martillitos de goma. ¡La cueva canta! ¿Te animás a entrar?",
 ["ESTE ÓRGANO NO","TIENE TUBOS:","¡TOCA UNA CUEVA!"],"Luray","cueva","¡UNA CUEVA!",
 [(None,122),("escucho",133),("martillitos",108)],[(None,"señala"),("cueva","susto"),("Luray","explica"),("escucho","explica"),("martillitos","festeja"),("Te animas","señala")],
 [("Luray","escucho","LO INVENTÓ UN","MATEMÁTICO"),("escucho","martillitos","ELIGIÓ Y PULIÓ LAS","MEJORES PIEDRAS"),("martillitos","Te animas","MARTILLITOS DE GOMA","LAS HACEN SONAR")],
 ("Te animas","¿Te animás","a entrar?"),"der","circulo","luces","""
    P.tit(tp, w, "¡TOCA LA CUEVA!", AC, m=40)
    B, roca = (26, 30, 44), (104, 92, 118)
    tp.rect(44, 82, 450, 362, fill=(44, 42, 70))
    tp.poly(P.suave([(44, 300), (110, 262), (190, 288), (250, 266), (330, 292), (400, 262), (450, 296), (450, 362), (44, 362)], 1), fill=(66, 58, 90))
    L = (64, 104, 84, 128, 72, 112, 92)
    act = int(t * 3.2) % 7
    f = (t * 3.2) % 1
    orden = (0, 3, 1, 5, 2, 6, 4)
    act = orden[act]
    for i in range(7):
        x = 74 + i * 57
        on = i == act
        c = P.lerp3((214, 190, 168), (255, 226, 120), max(0, 1 - f * 1.2) if on else 0)
        m = 2.4 * math.sin(t * 60) * max(0, 1 - f * 2) if on else 0
        y1 = 82 + L[i]
        tp.poly([(x - 22, 82), (x + 22, 82), (x + 11 + m, 82 + L[i] * 0.55), (x + m, y1), (x - 11 + m, 82 + L[i] * 0.55)], fill=c, outline=B, w=4)
        tp.line([(x - 9, 88), (x - 4 + m, 82 + L[i] * 0.6)], 4, P.lerp3(c, WHITE, 0.5))
        k = max(0, 1 - f * 4) if on else 0
        hx = x + 31 - 12 * k
        yy = 82 + L[i] * 0.52
        tp.line([(x + 36, yy - 22), (hx, yy)], 4, (206, 212, 222))
        tp.rect(hx - 7, yy - 6, hx + 7, yy + 7, fill=(226, 70, 60), outline=B, w=3, r=3)
        if on:
            for r in (0, 1):
                tp.arc(x + m, y1, 10 + 26 * f + r * 9, 30, 150, 4, P.lerp3((255, 226, 120), (44, 42, 70), f))
            if f < 0.8:
                P.nota(tp, x + 10, y1 + 38 + 20 * f, 0.7 * (1 - f * 0.6), (255, 226, 120))
    tp.poly([(44, 82), (450, 82), (450, 92), (420, 98), (360, 90), (300, 100), (240, 90), (170, 100), (110, 90), (60, 100), (44, 92)], fill=roca, outline=None)
    tp.rect(160, 270, 336, 354, fill=(150, 96, 54), outline=B, w=5, r=6)
    P.teclado(tp, 172, 296, 324, 316, 14, ((act * 2 + 1) % 14,), (255, 214, 90), B)
    P.teclado(tp, 172, 320, 324, 340, 14, ((act * 3 + 2) % 14,), (255, 214, 90), B)
    for j in range(6):
        tp.circle(184 + j * 26, 283, 5, fill=(250, 246, 236), outline=B, w=2)
    P.monigote(tp, 248, 360, 0.92, (60, 120, 200), brazos=(128 + 12 * math.sin(t * 11), 128 - 12 * math.sin(t * 11)), espalda=True)
    for x, s in ((86, 1.0), (404, 0.86)):
        tp.poly([(x - 22 * s, 362), (x, 362 - 66 * s), (x + 22 * s, 362)], fill=(170, 150, 150), outline=B, w=4)
""",size=66,sfx="magia",tit="El órgano que toca… ¡una cueva entera! 🪨🎶",alts=("Las estalactitas que cantan","El instrumento más grande del mundo está bajo tierra"),
 desc="En las cavernas de Luray, Virginia, Leland Sprinkle conectó un teclado a martillos de goma que golpean estalactitas pulidas. El Gran Órgano de Estalactitas ocupa unas 1,4 hectáreas de cueva.",q="¿Te animás a entrar?",tags="#cuevas #organo #estadosunidos #musica #curiosidadesdeguitarra")

v(426,"El órgano que toca el mar","azul","bossa",
 "¡En esta ciudad, el que toca el órgano es el mar! En Zadar, Croacia, el arquitecto Nikola Bašić escondió treinta y cinco tubos debajo de una escalera. Las olas empujan el aire, y cada una hace sonar un acorde distinto. ¡Nunca se repite! ¿Te quedarías a escucharlo?",
 ["ESTE ÓRGANO","LO TOCA","¡EL MAR!"],"Zadar","mar","¡EL MAR!",
 [(None,163),("olas",105),("Nunca",92)],[(None,"señala"),("mar","susto"),("Zadar","explica"),("olas","explica"),("Nunca","festeja"),("Te quedarias","señala")],
 [("Zadar","olas","35 TUBOS BAJO","UNA ESCALERA"),("olas","Nunca","LAS OLAS EMPUJAN","EL AIRE"),("Nunca","Te quedarias","NUNCA SUENA DOS","VECES IGUAL")],
 ("Te quedarias","¿Te quedarías","a escucharlo?"),"izq","fundido","notas","""
    P.tit(tp, w, "TOCA EL MAR", AC)
    B = (24, 34, 60)
    tp.rect(28, 80, 452, 362, fill=(255, 196, 150))
    tp.rect(28, 80, 452, 130, fill=(250, 160, 140))
    tp.circle(384, 164, 34, fill=(255, 240, 190))
    ola = 0.5 + 0.5 * math.sin(t * 1.9)
    tp.poly([(262, 362)] + [(262 + i * 9.6, 214 + 4 * math.sin(i * 0.6 + t * 2)) for i in range(21)] + [(452, 362)], fill=(90, 170, 220))
    for j in range(3):
        y = 230 + j * 14
        tp.line([(344 + 14 * math.sin(t + j), y), (420 + 14 * math.sin(t * 1.2 + j), y)], 4, (255, 226, 180))
    esc = [(28, 190), (112, 190), (112, 214), (166, 214), (166, 238), (220, 238), (220, 262), (274, 262), (274, 286), (328, 286), (328, 362), (28, 362)]
    tp.poly(esc, fill=(232, 226, 214), outline=B, w=5)
    tubos = ((112, 330, 60), (166, 340, 100), (220, 346, 150))
    for k, (x, yb, x0) in enumerate(tubos):
        y0 = 226 + k * 24
        tp.line([(x - 26, y0), (x - 26, yb - 8 * k), (334, yb - 8 * k)], 21, B)
        tp.line([(x - 26, y0), (x - 26, yb - 8 * k), (334, yb - 8 * k)], 13, (150, 214, 226))
        tp.rect(x - 36, y0 - 10, x - 16, y0 + 2, fill=B, r=3)
        for j in range(3):
            u = (t * 0.7 + j / 3 + k * 0.17) % 1
            L1, L2 = 334 - (x - 26), yb - 8 * k - y0
            s = u * (L1 + L2)
            px, py = (334 - s, yb - 8 * k) if s < L1 else (x - 26, yb - 8 * k - (s - L1))
            tp.circle(px, py, 4.4, fill=WHITE)
        u = (t * 0.7 + k * 0.33) % 1
        e = min(1, u * 5, (1 - u) * 4) * 0.8
        if e > 0.1:
            P.nota(tp, x - 30 + 12 * math.sin(u * 6 + k), y0 - 22 - 84 * u, e, ((30, 100, 220), (222, 70, 80), (250, 250, 250))[k])
    lv = 300 - 34 * ola
    tp.poly([(334, 362)] + [(334 + i * 5.9, lv + 5 * math.sin(i * 0.7 + t * 3) - (10 * ola if i < 4 else 0)) for i in range(21)] + [(452, 362)], fill=(40, 120, 200))
    tp.line([(334 + i * 5.9, lv + 5 * math.sin(i * 0.7 + t * 3) - (10 * ola if i < 4 else 0)) for i in range(21)], 5, WHITE)
    for j in range(5):
        a = math.radians(200 + j * 28)
        r = 30 * ola
        if ola > 0.5:
            tp.circle(338 + r * math.cos(a) * 0.8, lv - 8 + r * math.sin(a), 4, fill=WHITE)
    x, y = 66, 190
    tp.line([(x - 4, y - 10), (x + 26, y - 8), (x + 30, y + 0)], 13, B)
    tp.rect(x - 19, y - 58, x + 15, y - 4, fill=(236, 90, 70), outline=B, w=4, r=9)
    tp.circle(x - 1, y - 76, 18, fill=(240, 194, 156), outline=B, w=4)
    tp.poly([(x - 20 + 0, y - 74), (x - 18, y - 92), (x + 2, y - 98), (x + 16, y - 88), (x + 4, y - 86), (x - 10, y - 80)], fill=(60, 40, 32))
    tp.line([(x + 1, y - 78), (x + 9, y - 78)], 3, B)
""",size=66,sfx="magia",tit="En esta ciudad, el órgano lo toca el mar 🌊🎶",alts=("35 tubos escondidos bajo una escalera","La música que nunca se repite"),
 desc="El Órgano del Mar está en Zadar, Croacia, desde 2005. El arquitecto Nikola Bašić puso 35 tubos debajo de unos escalones de la costa: las olas empujan el aire y suenan acordes que nunca se repiten.",q="¿Te quedarías a escucharlo?",tags="#zadar #croacia #mar #musica #curiosidadesdeguitarra")

v(427,"El instrumento que hacen las termitas","lacre","folk",
 "¡Este instrumento lo fabrican las termitas! El didgeridoo es de los pueblos originarios del norte de Australia. Las termitas se comen el corazón del eucalipto, y dejan un tubo hueco. Después lo limpian, lo decoran, ¡y a soplar! Se toca sin parar, respirando por la nariz. ¿Escuchaste uno?",
 ["A ESTE","INSTRUMENTO LO","HACEN TERMITAS"],"didgeridoo","termitas","¡TERMITAS!",
 [(None,110),("comen",85),("limpian",93)],[(None,"señala"),("termitas","susto"),("didgeridoo","explica"),("comen","explica"),("limpian","festeja"),("Escuchaste","señala")],
 [("didgeridoo","comen","ES DE LOS PUEBLOS","DE AUSTRALIA"),("comen","limpian","COMEN EL CENTRO Y","QUEDA UN TUBO"),("limpian","Escuchaste","SE TOCA RESPIRANDO","POR LA NARIZ")],
 ("Escuchaste","¿Escuchaste","uno alguna vez?"),"der","persiana","hojas","""
    P.tit(tp, w, "LUTHIERS MUY CHIQUITOS", AC, m=34)
    B = (58, 32, 16)
    c = t % 5
    k = min(1, c / 2.3)
    tp.poly(P.suave([(34, 118), (150, 124), (290, 118), (444, 104), (450, 156), (444, 210), (290, 196), (150, 190), (34, 194)], 5), fill=(176, 110, 58), outline=B, w=5)
    tp.poly([(44, 134), (430, 128), (430, 186), (44, 180)], fill=(232, 190, 130))
    for j in range(5):
        tp.line([(52, 140 + j * 9), (424, 136 + j * 11)], 2, (206, 158, 100))
    xe = 436 - 390 * k
    tp.poly([(436, 124), (xe, 134 + 6 * math.sin(t * 9)), (xe - 12, 158), (xe, 180 + 5 * math.sin(t * 8)), (436, 190)], fill=(70, 40, 24))
    if c < 2.5:
        for j in range(5):
            x = xe + 4 + j * 30 + 4 * math.sin(t * 9 + j * 2)
            y = 158 + 13 * math.sin(j * 2.6 + t * 2)
            if 46 < x < 424:
                for a in (-1, 0, 1):
                    tp.line([(x + a * 6, y), (x + a * 7 - 2, y + 9 * (1 if (int(t * 14) + a) % 2 else -1))], 2, (250, 226, 170))
                tp.ellipse(x - 4, y - 6, x + 17, y + 6, fill=(250, 226, 170), outline=B, w=2)
                tp.circle(x - 7, y, 6, fill=(230, 150, 70), outline=B, w=2)
        for j in range(4):
            u = (t * 1.3 + j / 4) % 1
            tp.circle(xe + 8 + 14 * math.sin(j * 5), 176 + 34 * u, 3, fill=(206, 158, 100))
    else:
        for j in range(3):
            u = (t * 1.1 + j / 3) % 1
            tp.arc(404, 157, 18 + 30 * u, -34, 34, 5, P.lerp3((255, 206, 110), (176, 110, 58), u))
    g = smooth(min(1, max(0, (c - 2.5) / 0.4)))
    cols = ((250, 244, 226), (214, 80, 40), (250, 190, 70), (60, 40, 30))
    tp.poly(P.suave([(44, 246), (150, 252), (300, 246), (430, 232), (438, 268), (430, 304), (300, 292), (150, 288), (44, 292)], 5), fill=(140, 78, 40), outline=B, w=5)
    n = int(9 * g)
    for i in range(n):
        x = 72 + i * 41
        col = cols[i % 4]
        d = 17 + i * 1.6
        tp.rect(x - 9, 269 - d, x + 9, 269 + d, fill=cols[(i + 1) % 4])
        for a in range(4):
            tp.circle(x, 269 - d + 6 + a * (2 * d - 12) / 3, 4, fill=col if col != cols[(i + 1) % 4] else B)
        for a in range(3):
            tp.circle(x + 20, 257 + a * 12, 3.4, fill=(250, 244, 226))
    tp.rect(36, 250, 50, 288, fill=(230, 180, 90), outline=B, w=3, r=4)
    tp.text(240, 336, "TERMITAS TRABAJANDO…" if c < 2.5 else "¡LISTO PARA SOPLAR!", "arialblack", 23, B if c < 2.5 else AC)
""",size=66,sfx="boom",tit="El instrumento que fabrican… ¡las termitas! 🐜🎶",alts=("Un tubo que nadie talló","El sonido que no para para respirar"),
 desc="El didgeridoo es un instrumento de los pueblos originarios del norte de Australia, donde también se lo llama yidaki. Se hace con eucaliptos ahuecados por termitas y se toca con respiración circular, sin cortar el sonido.",q="¿Escuchaste uno alguna vez?",tags="#didgeridoo #australia #instrumentos #musica #curiosidadesdeguitarra")

v(428,"El instrumento que salió de un barril","naranja","reggae",
 "¡Con un barril de petróleo vacío inventaron un instrumento! En Trinidad prohibieron los tambores, y los músicos empezaron a golpear lo que había: latas, tapas y barriles. Descubrieron que cada abolladura daba una nota distinta. ¡Así nació el steelpan, el instrumento nacional del país! ¿Con qué harías música vos?",
 ["HICIERON MÚSICA","CON UN BARRIL","DE PETRÓLEO"],"Trinidad","petroleo","¡UN BARRIL!",
 [(None,92),("golpear",100),("Descubrieron",98)],[(None,"señala"),("petroleo","susto"),("Trinidad","explica"),("golpear","explica"),("Descubrieron","festeja"),("Con que","señala")],
 [("Trinidad","golpear","PROHIBIERON","LOS TAMBORES"),("golpear","Descubrieron","GOLPEABAN LATAS","Y BARRILES"),("Descubrieron","Con que","CADA ABOLLADURA,","UNA NOTA")],
 ("Con que","¿Con qué harías","música vos?"),"izq","barrido","hojas","""
    P.tit(tp, w, "UN BARRIL QUE CANTA", AC, m=37)
    B = (44, 34, 40)
    tp.rect(28, 80, 452, 362, fill=(255, 226, 150))
    tp.rect(28, 300, 452, 362, fill=(250, 200, 120))
    tp.poly([(28, 300)] + [(28 + i * 21.2, 262 + 4 * math.sin(i * 0.8 + t * 2)) for i in range(21)] + [(452, 300)], fill=(70, 190, 200))
    for x, s in ((414, 1), (62, -1)):
        tp.line([(x, 300), (x - 6 * s, 220), (x - 16 * s, 150)], 11, (150, 100, 60))
        for a in (200, 235, 275, 315, 345):
            q = math.radians(a + 5 * math.sin(t * 2 + a))
            x0, y0 = x - 16 * s, 150
            p = [(x0 + r * math.cos(q) , y0 + r * math.sin(q) + (r / 46) ** 2 * 16) for r in (0, 16, 32, 48)]
            p = [(min(450, max(30, a_)), max(84, b_)) for a_, b_ in p]
            tp.line(p, 9, (60, 160, 90))
    cx, cy, rx, ry = 240, 220, 142, 86
    tp.poly([(cx - rx, cy), (cx + rx, cy), (cx + rx, cy + 62), (cx - rx, cy + 62)], fill=(60, 110, 180), outline=B, w=5)
    tp.ellipse(cx - rx, cy + 62 - 22, cx + rx, cy + 62 + 22, fill=(60, 110, 180), outline=B, w=5)
    tp.poly([(cx - rx + 3, cy), (cx + rx - 3, cy), (cx + rx - 3, cy + 60), (cx - rx + 3, cy + 60)], fill=(60, 110, 180))
    tp.text(cx, cy + 84 - 14, "", "arialblack", 12, WHITE)
    tp.ellipse(cx - rx, cy - ry, cx + rx, cy + ry, fill=(226, 232, 240), outline=B, w=6)
    tp.ellipse(cx - rx + 14, cy - ry + 10, cx + rx - 14, cy + ry - 8, fill=(196, 206, 220))
    zonas = [(math.radians(-90 + i * 60 + 30), 0.68) for i in range(6)] + [(math.radians(45 + i * 90), 0.26) for i in range(4)]
    beat = t * 4
    act = (0, 3, 6, 2, 5, 8, 1, 4, 7, 9)[int(beat) % 10]
    f = beat % 1
    for i, (a, r) in enumerate(zonas):
        x, y = cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)
        s = 34 if i < 6 else 17
        on = i == act
        c = ((255, 120, 70), (255, 200, 60), (120, 200, 100), (80, 170, 230), (180, 120, 220), (240, 110, 160))[i % 6]
        e = max(0, 1 - f * 1.4) if on else 0
        tp.ellipse(x - s - 4 * e, y - s * 0.62 - 3 * e, x + s + 4 * e, y + s * 0.62 + 3 * e, fill=P.lerp3((216, 224, 236), c, 0.35 + 0.65 * e), outline=(130, 144, 166), w=3)
        if on:
            hx, hy = x, y - 40 * min(1, f * 2.2)
            d = 1 if x > cx else -1
            tp.line([(hx, hy), (hx + d * 62, hy - 50)], 9, B)
            tp.line([(hx, hy), (hx + d * 62, hy - 50)], 5, (206, 156, 96))
            tp.circle(hx, hy, 12, fill=(236, 80, 60), outline=B, w=3)
            if f < 0.85:
                P.nota(tp, x - d * 26, y - 30 - 44 * f, 0.85 * (1 - f * 0.5), (222, 70, 40))
    tp.rect(186, 314, 294, 340, fill=WHITE, outline=B, w=3, r=5)
    tp.text(240, 327, "PETRÓLEO", "arialblack", 16, B)
    tp.line([(180, 340), (300, 314)], 6, (222, 50, 40))
""",size=64,sfx="boom",tit="Hicieron un instrumento con un barril de petróleo 🛢️🎶",alts=("Les prohibieron los tambores y pasó esto","El instrumento que nació a los golpes"),
 desc="En Trinidad, las autoridades coloniales prohibieron los tambores. Los músicos pasaron al bambú, a las latas y, entre los años 30 y 40, a los barriles de petróleo vacíos: así nació el steelpan.",q="¿Con qué harías música vos?",tags="#steelpan #trinidad #calypso #musica #curiosidadesdeguitarra")

v(429,"El gaitero condenado por su gaita","rojo","epica",
 "¡A un hombre lo juzgaron por tocar la gaita! Era mil setecientos cuarenta y seis. James Reid, gaitero escocés, dijo que él no había usado armas. Pero el tribunal contestó que la gaita era un instrumento de guerra, ¡y lo condenó a muerte! ¿La música puede ser un arma?",
 ["LO CONDENARON","POR TOCAR","¡LA GAITA!"],"Era","gaita","¡LA GAITA!",
 [(None,132),("tribunal",107),("condeno",112)],[(None,"señala"),("gaita","susto"),("Era","explica"),("tribunal","explica"),("condeno","susto"),("La musica","señala")],
 [("Era","tribunal","JAMES REID NO HABÍA","USADO ARMAS"),("tribunal","condeno","LA GAITA ES UN","ARMA DE GUERRA"),("condeno","La musica","PASÓ EN YORK,","AÑO 1746")],
 ("La musica","¿La música puede","ser un arma?"),"der","fundido","luces","""
    P.tit(tp, w, "ACUSADA: LA GAITA", AC, m=36)
    B = (50, 22, 26)
    tp.rect(44, 82, 450, 362, fill=(236, 214, 178))
    for i in range(6):
        tp.rect(44 + i * 68, 82, 108 + i * 68 if i < 5 else 450, 250, fill=(172, 112, 66), outline=(136, 84, 46), w=3)
    f = (t * 1.1) % 1
    a = -48 + 48 * (smooth(min(1, f / 0.16)) if f < 0.16 else 1 - smooth(min(1, (f - 0.16) / 0.5)))
    P.monigote(tp, 122, 296, 1.05, (40, 36, 44), pelo=(236, 236, 240), piel=(240, 200, 170), brazos=(20, 96 + a * 0.6))
    y = 296 - 116 * 1.05
    for d in (-1, 1):
        for j in range(4):
            tp.circle(122 + d * (23 + (j % 2) * 3), y - 4 + j * 12, 8, fill=(244, 244, 248), outline=(190, 190, 200), w=2)
    tp.rect(56, 232, 226, 356, fill=(140, 84, 44), outline=B, w=5, r=4)
    tp.rect(48, 220, 234, 240, fill=(176, 112, 62), outline=B, w=4, r=4)
    g = P.giro(224, 202, 1, a)
    tp.line([g(0, 0), g(-52, -6)], 9, B)
    tp.line([g(0, 0), g(-52, -6)], 5, (206, 156, 96))
    q = [g(-12, -20), g(12, -20), g(12, 14), g(-12, 14)]
    tp.poly(q, fill=(120, 66, 36), outline=B, w=4)
    if f < 0.3:
        P.rayos(tp, 218, 222, 18, 34, 8, AC, 0, 5)
    tp.text(141, 300, "YORK", "arialblack", 26, (240, 206, 150))
    b = 1 + 0.05 * math.sin(t * 4)
    x, y = 356, 246
    for i, (dx, dy, an) in enumerate(((-26, -58, -16), (2, -68, 2), (30, -58, 18))):
        z = P.giro(x + dx * 0.6, y - 20, 1, an)
        tp.line([z(0, 0), z(0, -92)], 15, B)
        tp.line([z(0, 0), z(0, -92)], 9, (60, 44, 40))
        for k in (-34, -62, -90):
            tp.line([z(-6, k), z(6, k)], 7, (240, 226, 190))
        u = (t * 0.8 + i / 3) % 1
        if u < 0.85:
            m = z(0, -104)
            tp.arc(m[0], m[1] + 6, 6 + 14 * u, 210, 330, 4, P.lerp3(AC, (172, 112, 66), u))
    tp.poly(P.suave([(x - 62 * b, y + 4), (x - 44 * b, y - 32 * b), (x + 6, y - 38 * b), (x + 54 * b, y - 24 * b), (x + 62 * b, y + 14), (x + 30, y + 44 * b), (x - 34, y + 38 * b)]), fill=(190, 40, 50), outline=B, w=5)
    for i in range(4):
        tp.line([(x - 40 + i * 26, y - 26), (x - 44 + i * 26, y + 28)], 4, (30, 90, 60))
        tp.line([(x - 48, y - 16 + i * 14), (x + 46, y - 18 + i * 14)], 3, (250, 210, 90)) if i < 3 else None
    tp.line([(x - 52, y - 10), (x - 88, y - 50)], 9, B)
    tp.line([(x + 6, y + 38), (x - 2, y + 104)], 13, B)
    tp.line([(x + 6, y + 38), (x - 2, y + 104)], 7, (90, 60, 44))
    for i in range(4):
        tp.circle(x + 4 - i * 2, y + 54 + i * 13, 3, fill=(250, 240, 214))
    tp.rect(262, 334, 446, 358, fill=(140, 84, 44), outline=B, w=4, r=4)
    if t % 2.4 > 1.1:
        z = P.giro(356, 312, 1, -8)
        tp.poly([z(-84, -20), z(84, -20), z(84, 20), z(-84, 20)], fill=(255, 250, 240), outline=(206, 30, 40), w=6)
        tp.text(356, 312, "CULPABLE", "arialblack", 27, (206, 30, 40))
""",size=66,sfx="boom",tit="Lo condenaron… ¡por tocar la gaita! ⚖️🎶",alts=("El juicio en el que la gaita fue un arma","El gaitero que perdió contra un tribunal"),
 desc="Después de la batalla de Culloden, el gaitero James Reid fue juzgado en York en 1746. Dijo que no llevaba armas, pero el tribunal sostuvo que un regimiento escocés no marchaba sin gaita y que era un instrumento de guerra.",q="¿La música puede ser un arma?",tags="#gaita #escocia #historia #musica #curiosidadesdeguitarra")

v(430,"Tocó la guitarra mientras lo operaban","cian","blues",
 "¡Le operaban el cerebro, y él tocaba la guitarra! Musa Manzini, músico sudafricano de jazz, estaba despierto, con su guitarra, en plena cirugía. ¿Para qué? Para que los médicos vieran que no tocaban la parte que mueve los dedos. ¡Y la operación salió bien! ¿Vos te animarías?",
 ["LE OPERABAN EL","CEREBRO… ¡Y ÉL","TOCABA!"],"Musa","guitarra","¡DESPIERTO!",
 [(None,111),("despierto",78),("medicos",87)],[(None,"señala"),("guitarra","susto"),("Musa","explica"),("despierto","explica"),("medicos","festeja"),("Vos","señala")],
 [("Musa","despierto","MUSA MANZINI,","MÚSICO DE JAZZ"),("despierto","medicos","DESPIERTO EN PLENA","OPERACIÓN"),("medicos","Vos","ASÍ CUIDABAN LA","ZONA DE LOS DEDOS")],
 ("Vos","¿Vos te","animarías?"),"izq","circulo","notas","""
    P.tit(tp, w, "QUIRÓFANO CON SOLO", AC, m=38)
    B = (14, 18, 28)
    tp.rect(28, 80, 452, 362, fill=(196, 232, 236))
    for i in range(1, 9):
        tp.line([(28 + i * 47, 80), (28 + i * 47, 362)], 2, (176, 216, 222))
    for i in range(1, 6):
        tp.line([(28, 80 + i * 47), (452, 80 + i * 47)], 2, (176, 216, 222))
    tp.line([(196, 80), (196, 100)], 8, (140, 156, 170))
    tp.poly([(150, 112), (242, 112), (300, 262), (96, 262)], fill=(228, 248, 240))
    tp.poly([(146, 116), (160, 98), (232, 98), (246, 116)], fill=(230, 236, 242), outline=B, w=4)
    for j in range(3):
        tp.circle(168 + j * 28, 115, 8, fill=(255, 246, 180))
    tp.rect(292, 92, 444, 208, fill=(20, 28, 44), outline=B, w=5, r=8)
    x, y = 336, 142
    tp.poly(P.suave([(x - 32, y + 6), (x - 28, y - 18), (x - 6, y - 30), (x + 18, y - 26), (x + 34, y - 8), (x + 32, y + 12), (x + 14, y + 20), (x - 14, y + 20)]), fill=(240, 160, 176), outline=WHITE, w=3)
    for d in ((-14, -14), (4, -10), (-4, 6), (16, 4)):
        tp.arc(x + d[0], y + d[1], 8, 20, 220, 3, (200, 100, 124))
    k = 0.5 + 0.5 * math.sin(t * 9)
    tp.circle(x + 6, y - 20, 7 + 3 * k, fill=P.lerp3((255, 214, 80), WHITE, k))
    tp.text(412, 122, "DEDOS", "arialblack", 14, (255, 214, 80))
    tp.text(412, 146, "OK", "arialblack", 27, (90, 230, 130))
    pts = []
    for i in range(35):
        u = (i / 12 - t * 1.3) % 1
        pts.append((300 + i * 4, 186 - 16 * math.exp(-((u - 0.5) / 0.05) ** 2) + 8 * math.exp(-((u - 0.62) / 0.05) ** 2)))
    tp.line(pts, 4, (90, 230, 130))
    tp.rect(60, 306, 420, 326, fill=(140, 200, 210), outline=B, w=4, r=8)
    tp.rect(220, 326, 250, 362, fill=(150, 164, 178), outline=B, w=4)
    tp.poly(P.suave([(176, 306), (182, 272), (230, 262), (330, 270), (408, 284), (412, 306)], 5), fill=(92, 184, 176), outline=B, w=4)
    tp.rect(92, 286, 150, 308, fill=WHITE, outline=B, w=4, r=10)
    tp.circle(132, 266, 27, fill=(132, 86, 58), outline=B, w=4)
    tp.poly([(106, 262)] + [(132 + 28 * math.cos(math.radians(a)), 266 + 28 * math.sin(math.radians(a))) for a in range(190, 300, 12)] + [(142, 250), (120, 264)], fill=(120, 200, 230), outline=B, w=3)
    tp.circle(142, 262, 3.4, fill=B)
    tp.circle(155, 264, 3.2, fill=B)
    tp.line([(140, 277), (148, 281), (156, 276)], 3.4, WHITE)
    m = 5 * math.sin(t * 13)
    guitar(tp, 224, 268, 0.33, 74, "acustica")
    tp.line([(180, 288), (196, 306), (224, 278 + m)], 15, B)
    tp.line([(180, 288), (196, 306), (224, 278 + m)], 10, (132, 86, 58))
    tp.circle(226, 276 + m, 9, fill=(132, 86, 58), outline=B, w=3)
    tp.line([(196, 270), (270, 236), (316, 246)], 14, B)
    tp.line([(196, 270), (270, 236), (316, 246)], 9, (132, 86, 58))
    tp.circle(318, 246 + m * 0.3, 9, fill=(132, 86, 58), outline=B, w=3)
    P.monigote(tp, 64, 312, 1.0, (70, 170, 160), brazos=(20, 112 + m))
    tp.poly([(42, 192), (44, 172), (84, 172), (86, 192)], fill=(50, 140, 134), outline=B, w=3)
    tp.rect(48, 198, 80, 214, fill=WHITE, outline=B, w=2, r=4)
    P.notas(tp, t, 196, 280, 226, 124, 3, (222, 80, 60), 0.75)
""",size=66,sfx="boom",tit="Tocaba la guitarra mientras le operaban el cerebro 🧠🎸",alts=("Despierto, en el quirófano y tocando","La cirugía con música en vivo"),
 desc="En diciembre de 2018, en Durban, Sudáfrica, el músico Musa Manzini tocó la guitarra durante una operación para sacarle un tumor cerebral. Así los cirujanos controlaban que no se afectara el movimiento de los dedos.",q="¿Vos te animarías?",tags="#cerebro #medicina #jazz #guitarra #curiosidadesdeguitarra")

v(431,"El pez que reconoce a Bach","verde","vals",
 "¡Un pez dorado puede distinguir a Bach de Stravinski! En la Universidad de Keio, en Japón, les ponían música en la pecera: si sonaba Bach, mordían una bolita y había comida. Con Stravinski, nada. Acertaron el setenta y cinco por ciento. ¡Tienen oído! ¿Tu mascota reacciona a la música?",
 ["TU PEZ TIENE","MEJOR OÍDO DE","LO QUE CREÉS"],"Keio","Bach","¡UN PEZ!",
 [(None,127),("Con Stravinski",91),("Acertaron",90)],[(None,"señala"),("Bach","susto"),("Keio","explica"),("Con Stravinski","explica"),("Acertaron","festeja"),("mascota","señala")],
 [("Keio","Con Stravinski","SONABA BACH:","MORDÍAN Y COMÍAN"),("Con Stravinski","Acertaron","SONABA STRAVINSKI:","NO HABÍA COMIDA"),("Acertaron","mascota","ACERTARON 3 DE","CADA 4 VECES")],
 ("mascota","¿Tu mascota","reacciona?"),"der","circulo","notas","""
    q, e_, v_ = t if TT else t % 4.6, TT.get("x", 2.7), TT.get("y", 4.6)
    bach = not e_ <= q < v_
    c = (q if q < e_ else q - v_) if bach else q - e_
    P.tit(tp, w, "SUENA BACH" if bach else "STRAVINSKI", AC if bach else (206, 70, 50))
    B = (22, 44, 40)
    cx, cy, R = 190, 238, 122
    tp.circle(cx, cy, R, fill=(224, 244, 250), outline=B, w=6)
    top = cy - 62
    pts = [(cx + (R - 4) * math.cos(math.radians(a)), cy + (R - 4) * math.sin(math.radians(a))) for a in range(-28, 209, 6)]
    tp.poly(pts + [(pts[-1][0] + (pts[0][0] - pts[-1][0]) * i / 12, top + 4 * math.sin(i * 0.9 + t * 3)) for i in range(1, 12)], fill=(130, 206, 236))
    tp.poly([(cx + (R - 5) * math.cos(math.radians(a)), cy + (R - 5) * math.sin(math.radians(a))) for a in range(40, 141, 6)], fill=(236, 206, 140))
    for j, x in enumerate((116, 262, 246)):
        tp.line(P.suave([(x, 330), (x + 9 * math.sin(t * 2 + j), 300), (x - 6 * math.sin(t * 2 + j), 270 + j * 8), (x + 9 * math.sin(t * 2 + j + 1), 246 + j * 12)])[:19], 8, (60, 160, 90))
    k = smooth(min(1, c / 0.7)) if bach else 1 - smooth(min(1, c / 0.6))
    bx, by = 176, 214 + 4 * math.sin(t * 5) * k
    tp.line([(176, 104), (bx, by)], 3, B)
    tp.circle(bx, by, 12, fill=(226, 60, 70), outline=B, w=3)
    fx = 236 - 24 * k + 3 * math.sin(t * 3)
    fy = 246 - 30 * k + 5 * math.sin(t * 2.4) * (1 - k)
    m = 9 * math.sin(t * 12)
    f = P.giro(fx, fy, 1, 10 * (1 - k) + (4 * math.sin(t * 14) if k > 0.95 else 0))
    tp.poly(P.suave([f(34, 0), f(66, -24 + m), f(60, 0), f(66, 24 + m)]), fill=(255, 170, 60), outline=B, w=4)
    tp.poly(P.suave([f(-6, -22), f(14, -42), f(26, -18)]), fill=(255, 170, 60), outline=B, w=4)
    tp.poly(P.suave([f(-38, 0), f(-26, -20), f(4, -27), f(32, -12), f(40, 0), f(32, 12), f(4, 25), f(-26, 18)]), fill=(255, 128, 40), outline=B, w=4)
    tp.poly(P.suave([f(2, 4), f(20, 14 + m * 0.4), f(18, 0)]), fill=(255, 190, 90), outline=B, w=2)
    tp.circle(*f(-20, -6), 8, fill=WHITE, outline=B, w=2)
    tp.circle(*f(-22, -6), 4, fill=B)
    tp.circle(*f(-37, 5), 5 if k > 0.9 and math.sin(t * 14) > 0 else 3, fill=(170, 60, 30))
    for j in range(3):
        u = (t * 0.6 + j / 3) % 1
        tp.circle(fx - 44 + 7 * math.sin(u * 9), fy - 6 - (fy - top - 12) * u, 4 + 3 * u, outline=WHITE, w=2)
    if bach and c > 0.9:
        for j in range(7):
            u = (t * 0.5 + j / 7) % 1
            tp.rect(130 + j * 18 + 5 * math.sin(u * 8), top + 6 + 74 * u, 137 + j * 18 + 5 * math.sin(u * 8), top + 12 + 74 * u, fill=(200, 110, 50))
    tp.rect(332, 96, 448, 236, fill=(58, 54, 70), outline=B, w=5, r=8)
    b = 1 + 0.07 * math.sin(t * (9 if bach else 26))
    tp.circle(390, 188, 34 * b, fill=(150, 156, 172), outline=(20, 20, 28), w=4)
    tp.circle(390, 188, 14 * b, fill=(58, 54, 70))
    tp.circle(390, 124, 15, fill=(150, 156, 172), outline=(20, 20, 28), w=3)
    if bach:
        P.notas(tp, t, 300, 350, 150, 88, 2, AC, 0.6)
    s = P.giro(390, 300, 1, 5 * math.sin(t * 3))
    tp.poly([s(-56, -34), s(56, -34), s(56, 34), s(-56, 34)], fill=(110, 200, 120) if bach else (240, 200, 190), outline=B, w=4)
    if bach:
        tp.line([(364, 300), (384, 320), (418, 280)], 12, WHITE)
    else:
        tp.line([(370, 280), (410, 320)], 12, (206, 60, 50))
        tp.line([(410, 280), (370, 320)], 12, (206, 60, 50))
""",size=66,sfx="boom",tit="Tu pez puede reconocer a Bach 🐠🎶",alts=("El experimento de los peces con oído","Bach sí, Stravinski no"),
 desc="Investigadores de la Universidad de Keio, en Japón, entrenaron peces dorados para morder una bolita con un compositor y no con el otro. Distinguieron a Bach de Stravinski el 75 % de las veces. El estudio salió en 2013.",q="¿Tu mascota reacciona a la música?",tags="#peces #bach #ciencia #mascotas #curiosidadesdeguitarra",tt={'x': 'Con Stravinski', 'y': 'Acertaron'})
