v(536,"La flor de la canela era una lavandera","lacre","vals",
 "¡La flor de la canela era una lavandera! Se llamaba Victoria Angulo, vivía en Lima, y cruzaba el puente con una elegancia que llamaba la atención. Chabuca Granda le escribió un vals, y se lo cantó en su cumpleaños, en mil novecientos cincuenta. ¡Y dio la vuelta al mundo! ¿A quién le escribirías una canción?",
 ["LA FLOR DE","LA CANELA ERA","LAVANDERA"],"Victoria","canela","¿LAVANDERA?",
 [(None,98),("Chabuca",156),("vuelta",100)],[(None,"señala"),("canela","susto"),("Victoria","explica"),("Chabuca","explica"),("vuelta","festeja"),("escribirias","señala")],
 [("Victoria","Chabuca","VICTORIA ANGULO,","DEL RÍMAC, LIMA"),("Chabuca","dio","CHABUCA GRANDA","LE HIZO UN VALS"),("dio","escribirias","CUMPLEAÑOS","DE 1950")],
 ("escribirias","¿A quién le","harías una canción?"),"izq","fundido","hojas","""
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B = (58, 24, 20)
    P.tit(tp, w, "¡FELIZ CUMPLEAÑOS!" if k else "VICTORIA ANGULO", AC, m=36 if k else 40)
    if not k:
        tp.rect(40, 84, 440, 352, fill=(255, 214, 160))
        tp.circle(338, 142, 32, fill=(255, 240, 190))
        for x0, x1, y0, col in ((44, 128, 158, (240, 170, 110)), (128, 214, 138, (250, 226, 180)), (214, 300, 166, (214, 120, 100)), (300, 380, 176, (246, 206, 150)), (380, 438, 164, (200, 130, 120))):
            tp.rect(x0, y0, x1, 290, fill=col, outline=(150, 90, 70), w=3)
            m_ = (x0 + x1) / 2
            tp.rect(m_ - 24, y0 + 18, m_ + 24, y0 + 58, fill=(120, 70, 44), outline=(90, 50, 34), w=3)
            for q in (-14, 0, 14):
                tp.rect(m_ + q - 5, y0 + 24, m_ + q + 5, y0 + 46, fill=(255, 224, 150))
        tp.rect(40, 296, 440, 352, fill=(104, 164, 180))
        for i in range(9):
            u = (t * 14 + i * 46) % 380
            tp.arc(50 + u, 324 + (i % 3) * 10, 9, 190, 350, 3, (190, 226, 230))
        yp = lambda x: 292 - 24 * math.sin(math.pi * (x - 40) / 400)
        tp.poly([(40 + i * 20, yp(40 + i * 20)) for i in range(21)] + [(440 - i * 20, yp(440 - i * 20) + 17) for i in range(21)], fill=(170, 106, 60), outline=B, w=4)
        for i in range(1, 20):
            tp.line([(40 + i * 20, yp(40 + i * 20) + 2), (40 + i * 20, yp(40 + i * 20) + 15)], 2, (120, 70, 40))
        for x in (110, 240, 370):
            tp.rect(x - 7, yp(x) + 17, x + 7, 340, fill=(130, 80, 48), outline=B, w=3)
        u = min(1, t / TT["x"]) if TT else (t % 8) / 8
        x = 108 + 252 * u
        s = math.sin(t * 6)
        P.figura(tp, x + 3 * s, yp(x) + 4, 0.86, (250, 240, 220), pelo=(34, 24, 24), piel=(134, 86, 58), brazos=(24 + 10 * s, 24 - 10 * s), falda="larga", largo=False, borde=B, paso_=5 * s)
        for i, (a, b) in enumerate(((-24, -170), (-20, -180), (-12, -187), (20, -178))):
            tp.circle(x + 3 * s + a * 0.86, yp(x) + 4 + b * 0.86, 5, fill=WHITE, outline=B, w=1.5)
        for i in range(5):
            v = (t * 0.5 + i * 0.2) % 1
            fx, fy = x - 20 - 84 * v, yp(x) - 120 + 14 * math.sin(v * 9 + i) + 40 * v
            if 50 < fx < 430:
                for q in range(5):
                    tp.circle(fx + 5 * math.cos(q * 1.257 + t), fy + 5 * math.sin(q * 1.257 + t), 4 * (1 - v * 0.5), fill=WHITE)
                tp.circle(fx, fy, 3, fill=(250, 200, 70))
    else:
        tp.rect(40, 84, 440, 352, fill=(146, 62, 58))
        for i in range(8):
            x = 52 + i * 50
            tp.poly([(x, 92), (x + 40, 92), (x + 20, 122)], fill=((250, 200, 90), (120, 190, 170), (246, 236, 214))[i % 3], outline=B, w=2)
        tp.line([(40, 92), (440, 92)], 3, B)
        tp.rect(40, 330, 440, 352, fill=(110, 60, 44))
        s = math.sin(t * 5)
        P.figura(tp, 122, 344, 0.98, (60, 120, 130), pelo=(70, 40, 30), brazos=(40 * s, 0), boca=0.4 + 0.5 * abs(math.sin(t * 6)), guita="criolla", falda="larga", largo=False, borde=B)
        P.figura(tp, 372, 344, 0.98, (250, 240, 220), pelo=(34, 24, 24), piel=(134, 86, 58), brazos=(30, 30), codos=(-118 + 8 * s, -118 + 8 * s), falda="larga", largo=False, borde=B)
        for a, b in ((-24, -170), (-20, -181), (-12, -189), (20, -179)):
            tp.circle(372 + a * 0.98, 344 + b * 0.98, 5.5, fill=WHITE, outline=B, w=1.5)
        tp.rect(214, 286, 306, 346, fill=(250, 226, 190), outline=B, w=4, r=5)
        tp.rect(228, 254, 292, 288, fill=(250, 180, 190), outline=B, w=4, r=5)
        for i in range(4):
            tp.circle(236 + i * 16, 260, 7, fill=WHITE)
        for i in range(3):
            x = 242 + i * 18
            tp.rect(x - 3, 234, x + 3, 254, fill=((120, 190, 170), (250, 200, 90), (200, 90, 90))[i], outline=B, w=1.5)
            f = 2.4 * math.sin(t * 13 + i * 2)
            tp.poly([(x - 5, 232), (x + f, 215 - abs(f)), (x + 5, 232)], fill=(255, 214, 90))
        P.notas(tp, t, 196, 300, 210, 132, 4, (255, 226, 150), 0.9)
""",size=68,sfx="magia",tit="La flor de la canela era una lavandera 🌼🇵🇪",alts=("La mujer real detrás del vals","Un vals de regalo de cumpleaños"),
 desc="Victoria Angulo, lavandera afroperuana del Rímac, inspiró La flor de la canela. Chabuca Granda se la cantó por primera vez el 21 de julio de 1950, el día de su cumpleaños.",q="¿A quién le escribirías una canción?",tags="#chabucagranda #laflordelacanela #peru #valsperuano #curiosidadesdeguitarra",tt={"x":"Chabuca"})

v(537,"Amanda y Manuel existieron de verdad","azul","folk",
 "¡Amanda y Manuel existieron de verdad! Son los enamorados de la canción de Víctor Jara: ella corre hasta la fábrica, para verlo solo cinco minutos. ¿Y de dónde sacó los nombres? ¡De su mamá y su papá! Y la mamá, Amanda, era cantora: tocaba la guitarra en las bodas del campo. ¿Qué nombres pondrías vos?",
 ["AMANDA Y","MANUEL","EXISTIERON"],"Victor","verdad","¡DE VERDAD!",
 [(None,158),("nombres",110),("cantora",138)],[(None,"señala"),("verdad","susto"),("Victor","explica"),("nombres","explica"),("mama","festeja"),("pondrias","señala")],
 [("Victor","nombres","TE RECUERDO","AMANDA"),("nombres","cantora","SON LOS NOMBRES","DE SUS PADRES"),("cantora","pondrias","SU MAMÁ CANTABA","CON GUITARRA")],
 ("pondrias","¿Qué nombres","pondrías vos?"),"der","persiana","notas","""
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B = (24, 32, 60)
    P.tit(tp, w, "¡SU MAMÁ Y SU PAPÁ!" if k else "CINCO MINUTOS", AC, m=33 if k else 43)
    if not k:
        tp.rect(28, 82, 452, 362, fill=(190, 206, 226))
        # fábrica
        for i, x in enumerate((262, 312)):
            tp.rect(x, 108, x + 26, 220, fill=(170, 96, 80), outline=B, w=4)
            for q in range(3):
                u = (t * 0.35 + q / 3 + i * 0.17) % 1
                r = 8 + 13 * u
                tp.circle(min(452 - r, x + 13 + 56 * u), max(82 + r, 104 - 16 * u), r, fill=P.lerp3((236, 240, 248), (190, 206, 226), u))
        tp.poly([(214, 344), (214, 214), (274, 180), (274, 214), (334, 180), (334, 214), (394, 180), (394, 214), (452, 180), (452, 344)], fill=(206, 130, 104), outline=B, w=5)
        for i in range(4):
            tp.rect(232 + i * 54, 230, 266 + i * 54, 258, fill=(255, 228, 140), outline=B, w=3)
        tp.rect(342, 272, 406, 344, fill=(80, 60, 66), outline=B, w=4)
        tp.rect(28, 344, 452, 362, fill=(120, 130, 156))
        # reloj con los cinco minutos
        cx, cy = 86, 138
        tp.circle(cx, cy, 45, fill=WHITE, outline=B, w=6)
        a = t * 0.9 % 1
        tp.poly([(cx, cy)] + [(cx + 36 * math.sin(math.radians(q)), cy - 36 * math.cos(math.radians(q))) for q in range(0, 31, 5)], fill=(255, 150, 120))
        for q in range(12):
            tp.circle(cx + 36 * math.sin(q * math.pi / 6), cy - 36 * math.cos(q * math.pi / 6), 2.6, fill=B)
        tp.line([(cx, cy), (cx, cy - 32)], 5, B)
        tp.line([(cx, cy), (cx + 32 * math.sin(math.radians(30 * a)), cy - 32 * math.cos(math.radians(30 * a)))], 3, (220, 50, 50))
        tp.text(160, 118, "5", "arialblack", 44, AC)
        tp.text(170, 154, "MIN", "arialblack", 21, AC)
        # Manuel en el portón
        s = math.sin(t * 9)
        P.figura(tp, 374, 350, 0.72, (70, 110, 170), pelo=(40, 30, 28), brazos=(18, 140 + 14 * s), falda=None, largo=False, pant=(60, 80, 120), borde=B, boca=0.3)
        # Amanda corriendo
        x = 96 + (108 * min(1, max(0, t / TT["x"])) if TT else 50 + 40 * math.sin(t))
        P.figura(tp, x, 352 - 7 * abs(math.sin(t * 9)), 0.86, (226, 74, 86), pelo=(56, 36, 30), brazos=(38 + 26 * s, 38 - 26 * s), codos=(40, 40), falda="corta", borde=B, paso_=11 * s, gira=1, boca=0.4)
        for i in range(16):
            u = (t * 1.4 + i * 0.31) % 1
            a0, b0 = 34 + (i * 71) % 410, 90 + 240 * u
            tp.line([(a0, b0), (a0 - 4, b0 + 13)], 2, (120, 150, 200))
    else:
        tp.rect(28, 82, 452, 362, fill=(214, 228, 246))
        g = 1.2 * math.sin(t * 1.4)
        f = P.giro(240, 218, 1, g)
        tp.poly([f(-176, -128), f(176, -128), f(176, 128), f(-176, 128)], fill=(166, 108, 60), outline=B, w=5)
        tp.poly([f(-160, -112), f(160, -112), f(160, 112), f(-160, 112)], fill=(252, 238, 206), outline=B, w=4)
        tp.poly([f(-157, 40), f(-90, 18), f(0, 34), f(80, 12), f(157, 36), f(157, 109), f(-157, 109)], fill=(190, 206, 140))
        s = math.sin(t * 5)
        P.figura(tp, 160, 318, 0.9, (226, 74, 86), pelo=(56, 36, 30), brazos=(40 * s, 0), boca=0.35 + 0.5 * abs(math.sin(t * 6)), guita="criolla", falda="larga", largo=False, borde=B)
        P.figura(tp, 318, 318, 0.9, (240, 232, 214), pelo=(40, 30, 28), brazos=(16, 16), falda=None, largo=False, pant=(110, 84, 60), sombrero=(200, 160, 100), borde=B)
        for x, s_ in ((160, "AMANDA"), (318, "MANUEL")):
            tp.rect(x - 60, 318, x + 60, 348, fill=AC, outline=B, w=4, r=8)
            tp.text(x, 333, s_, "arialblack", 21, WHITE)
        P.notas(tp, t, 222, 262, 220, 128, 3, AC, 0.9)
        z = 1 + 0.1 * math.sin(t * 6)
        P.corazon(tp, 250, 262, 13 * z, (226, 74, 86))
""",size=70,sfx="chime",tit="Amanda y Manuel existieron de verdad 💌",alts=("Quiénes eran Amanda y Manuel","El secreto de Te recuerdo Amanda"),
 desc="Víctor Jara compuso Te recuerdo Amanda en 1968, mientras estaba en Inglaterra. La historia de los obreros es un cuento, pero los nombres son los de sus padres: Amanda Martínez y Manuel Jara.",q="¿Qué nombres pondrías vos?",tags="#victorjara #terecuerdoamanda #chile #folklore #curiosidadesdeguitarra",tt={"x":"nombres"})

v(538,"El serrucho que canta","verde","lofi",
 "¡Este serrucho no corta: canta! Lo agarrás entre las rodillas, lo doblás como una ese, y pasás un arco de violín por el lado sin dientes. Cuanto más lo doblás, más aguda sale la nota. ¡Parece un fantasma cantando! Marlene Dietrich se lo tocaba a los soldados, en la Segunda Guerra. ¿Te animás con el de tu casa?",
 ["ESTE SERRUCHO","NO CORTA:","CANTA"],"agarras","serrucho","¿UN SERRUCHO?",
 [(None,80),("fantasma",122),("Marlene",109)],[(None,"señala"),("serrucho","susto"),("agarras","explica"),("fantasma","festeja"),("Marlene","explica"),("animas","señala")],
 [("agarras","Cuanto","RODILLAS, UNA ESE","Y UN ARCO"),("Cuanto","Marlene","MÁS DOBLADO,","MÁS AGUDO"),("Marlene","animas","MARLENE DIETRICH,","1944")],
 ("animas","¿Te animás con","el de tu casa?"),"izq","circulo","notas","""
    k = 1 if TT and t >= TT["x"] else 0
    B = (24, 40, 34)
    b = 0.5 - 0.5 * math.cos(t * 1.7)
    P.tit(tp, w, "PARA LOS SOLDADOS" if k else "MÁS DOBLADO, MÁS AGUDO" if TT and t >= TT["m"] or not TT else "¡CON UN ARCO!", AC, m=36 if k else 29 if TT and t >= TT["m"] or not TT else 44)

    def sierra(x0, y0, e, d=1, mano=None):
        tx, ty = x0 + d * e * (18 + 104 * b), y0 - e * (190 - 34 * b)
        pts = []
        for i in range(25):
            u = i / 24
            pts.append((x0 + (tx - x0) * u ** 1.4 + d * e * 24 * b * math.sin(2 * math.pi * u) + 1.4 * math.sin(t * 50 + i) * b, y0 + (ty - y0) * u))
        L, R_ = [], []
        for i, (a, c) in enumerate(pts):
            p0, p1 = pts[max(0, i - 1)], pts[min(24, i + 1)]
            n = math.hypot(p1[0] - p0[0], p1[1] - p0[1]) or 1
            nx, ny = -(p1[1] - p0[1]) / n, (p1[0] - p0[0]) / n
            wd = e * (36 - 24 * i / 24)
            L.append((a + d * nx * -wd * 0.5, c + d * ny * -wd * 0.5))
            q = wd * 0.5 + (6 * e if i % 2 else 0)
            R_.append((a + d * nx * q, c + d * ny * q))
        tp.poly(L + R_[::-1], fill=(206, 214, 222), outline=B, w=4)
        tp.line([(a + 5 * d * e, c) for a, c in L[2:-2]], 3, (244, 248, 252))
        tp.poly(P.suave([(x0 - 26 * e, y0 - 4), (x0 + 26 * e, y0 - 4), (x0 + 30 * e, y0 + 46 * e), (x0 - 22 * e, y0 + 50 * e)]), fill=(196, 126, 66), outline=B, w=4)
        tp.ellipse(x0 - 8 * e, y0 + 12 * e, x0 + 12 * e, y0 + 34 * e, fill=(228, 244, 234), outline=B, w=3)
        return tx, ty, L[11]
    if not k:
        tp.rect(28, 82, 452, 362, fill=(228, 244, 234))
        tx, ty, me = sierra(176, 292, 1.0)
        # rodillas
        for d in (-1, 1):
            tp.poly(P.suave([(176 + d * 28, 362), (176 + d * 24, 316), (176 + d * 40, 298), (176 + d * 84, 304), (176 + d * 118, 340), (176 + d * 122, 362)]), fill=(70, 96, 150), outline=B, w=5)
        # mano en la punta
        tp.line([(438, 100), (tx + 10, ty - 4)], 30, B)
        tp.line([(438, 100), (tx + 10, ty - 4)], 21, (214, 80, 70))
        tp.line([(tx + 44, ty - 4 + (104 - ty) * 34 / max(60, 428 - tx)), (tx + 10, ty - 4)], 21, (238, 194, 158))
        tp.circle(tx + 6, ty - 2, 16, fill=(238, 194, 158), outline=B, w=4)
        # arco
        o = 26 * math.sin(t * 4.2)
        x1 = me[0] + 4
        tp.line([(x1 - 106 + o, me[1] - 14), (x1 + 6 + o, me[1] - 18)], 9, B)
        tp.line([(x1 - 106 + o, me[1] - 14), (x1 + 6 + o, me[1] - 18)], 4, (196, 126, 66))
        tp.line([(x1 - 104 + o, me[1] - 2), (x1 + 6 + o, me[1] - 6)], 4, (120, 110, 100))
        tp.line([(44, me[1] + 60), (x1 - 104 + o, me[1] - 6)], 28, B)
        tp.line([(44, me[1] + 60), (x1 - 104 + o, me[1] - 6)], 19, (214, 80, 70))
        tp.circle(x1 - 104 + o, me[1] - 7, 15, fill=(238, 194, 158), outline=B, w=4)
        tp.rect(24, me[1] + 20, 28, me[1] + 90, fill=WHITE)
        # fantasmita que sube con la nota
        gx, gy = 392, 306 - 128 * b + 4 * math.sin(t * 5)
        tp.poly(P.suave([(gx - 30, gy + 32), (gx - 32, gy - 6), (gx - 18, gy - 32), (gx + 18, gy - 32), (gx + 32, gy - 6), (gx + 30, gy + 32), (gx + 16, gy + 22 + 3 * math.sin(t * 9)), (gx, gy + 34), (gx - 16, gy + 22 - 3 * math.sin(t * 9))]), fill=WHITE, outline=B, w=4)
        for d in (-1, 1):
            tp.circle(gx + d * 10, gy - 9, 4.4, fill=B)
        tp.ellipse(gx - 6 - 2 * b, gy + 2, gx + 6 + 2 * b, gy + 12 + 7 * b, fill=B)
        tp.text(gx, gy - 50 if gy > 214 else gy + 54, "¡UUUH!", "arialblack", 20 + 6 * b, AC)
    else:
        tp.rect(28, 82, 452, 362, fill=(92, 120, 96))
        for i in range(3):
            tp.poly([(70 + i * 150, 82), (130 + i * 150, 82), (240 + (i - 1) * 30 + 60, 320), (240 + (i - 1) * 30 - 60, 320)], fill=(112, 142, 112))
        tp.rect(28, 300, 452, 362, fill=(150, 104, 70), outline=B, w=4)
        s = math.sin(t * 4)
        P.figura(tp, 214, 318, 1.0, (240, 220, 160), pelo=(250, 220, 130), brazos=(34, 62 - 20 * b), codos=(-30 + 12 * s, 40), falda="larga", largo=True, borde=B, boca=0.3)
        tx, ty, me = sierra(258, 262, 0.62)
        o = 14 * math.sin(t * 4.2)
        tp.line([(me[0] - 74 + o, me[1] - 6), (me[0] + 12 + o, me[1] - 8)], 7, B)
        tp.line([(me[0] - 74 + o, me[1] - 6), (me[0] + 12 + o, me[1] - 8)], 3, (196, 126, 66))
        for i in range(7):
            x = 58 + i * 60
            y = 352 - 4 * abs(math.sin(t * 3 + i))
            tp.circle(x, y, 20, fill=((238, 194, 158), (200, 146, 106), (120, 78, 52))[i % 3], outline=B, w=3)
            tp.poly(P.suave([(x - 27, y - 2), (x - 22, y - 23), (x, y - 31), (x + 22, y - 23), (x + 27, y - 2), (x, y - 8)]), fill=(84, 100, 62), outline=B, w=4)
        tp.rect(28, 356, 452, 376, fill=CARD)
        P.notas(tp, t, 330, 420, 230, 120, 4, (255, 226, 130), 1.0)
""",size=72,sfx="magia",tit="El serrucho que no corta: canta 🪚👻",alts=("El instrumento que tenés en el galpón","Marlene Dietrich y su serrucho"),
 desc="El serrucho musical se toca doblando la hoja en forma de S y frotando con un arco el borde sin dientes. Marlene Dietrich lo tocaba en sus shows para las tropas en 1944.",q="¿Te animás con el de tu casa?",tags="#serruchomusical #instrumentosraros #marlenedietrich #musica #curiosidadesdeguitarra",tt={"m":"Cuanto mas","x":"Marlene"})

v(539,"El instrumento que es un dragón","rojo","folk",
 "¡Este instrumento es un dragón! Al koto japonés le pusieron nombres de dragón por todas partes: cabeza, cola, ojos, cuernos y hasta lengua. Mide casi dos metros, y tiene trece cuerdas. ¿Y cómo se afina? Moviendo unos puentecitos, uno por cada cuerda. Si tu guitarra fuera un animal, ¿cuál sería?",
 ["ESTE","INSTRUMENTO ES","UN DRAGÓN"],"koto","dragon","¡UN DRAGÓN!",
 [(None,126),("Mide",119),("puentecitos",126)],[(None,"señala"),("dragon","susto"),("koto","explica"),("Mide","explica"),("puentecitos","festeja"),("animal","señala")],
 [("koto","Mide","EL KOTO,","DE JAPÓN"),("Mide","como","CASI 2 METROS,","13 CUERDAS"),("como","animal","SE AFINA CON","PUENTECITOS")],
 ("animal","Si tu guitarra","fuera un animal…"),"der","fundido","hojas","""
    B = (50, 28, 34)
    k = 1 if TT and t >= TT["p"] or not TT and t % 6 > 3.4 else 0
    P.tit(tp, w, "¡Y SE AFINA ASÍ!" if k else "KOTO = DRAGÓN", AC, m=42)
    tp.rect(40, 84, 446, 352, fill=(252, 226, 214))
    tp.circle(330, 150, 48, fill=(240, 120, 100))
    for i in range(4):
        x = (t * 9 + i * 130) % 480 - 20
        if 84 < x < 402:
            tp.ellipse(x - 40, 106 + i * 15, x + 40, 118 + i * 15, fill=(255, 244, 236))
    # cuerpo: tabla larga en perspectiva
    y = lambda x: 252 - 10 * math.sin(math.pi * (x - 120) / 300) + 2.2 * math.sin(t * 2.2 + x * 0.012)
    xs = [132 + i * 12 for i in range(24)]
    tp.poly([(x, y(x) - 34) for x in xs] + [(x, y(x) + 34) for x in xs[::-1]], fill=(206, 134, 74), outline=B, w=5)
    tp.poly([(x, y(x) + 34) for x in xs] + [(x, y(x) + 58) for x in xs[::-1]], fill=(150, 88, 48), outline=B, w=5)
    for i in range(1, 7):
        a = 132 + i * 42
        tp.arc(a, y(a) + 46, 11, 180, 360, 3, (190, 120, 66))
    # cola
    s = math.sin(t * 3)
    tp.poly(P.suave([(402, y(402) - 30), (424, 226 + 6 * s), (430, 178 + 10 * s), (414, 150 + 10 * s), (440, 164 + 10 * s), (442, 222 + 6 * s), (426, 288), (402, y(402) + 54)]), fill=(90, 160, 110), outline=B, w=5)
    tp.poly([(414, 150 + 10 * s), (402, 126 + 12 * s), (424, 138 + 12 * s), (438, 122 + 12 * s), (440, 164 + 10 * s)], fill=(240, 190, 80), outline=B, w=4)
    # cuerdas y puentes
    for i in range(13):
        d = -29 + i * 4.85
        pu = 172 + i * 13 + (24 * math.sin(t * 2.6 + i * 0.7) * (1 if k else 0.0))
        toca = (int(t * 6) * 5) % 13 == i
        am = 2.4 * math.sin(t * 70) if toca else 0
        tp.line([(136, y(136) + d), (pu, y(pu) + d - 5), ((pu + 396) / 2, y(300) + d + am), (396, y(396) + d)], 2, (255, 246, 226) if not toca else (255, 220, 90))
        tp.poly([(pu - 6, y(pu) + d + 4), (pu, y(pu) + d - 7), (pu + 6, y(pu) + d + 4)], fill=(240, 80, 80) if k else WHITE, outline=B, w=2)
    # cabeza de dragón
    m = TT["l"] if TT else 0
    le = (1 if m <= t < m + 1.6 else 0.25) if TT else 0.5 + 0.5 * math.sin(t * 3)
    hx, hy = 98, 226 + 3 * s
    tp.poly([(64, hy + 22), (54 - 8 * le, hy + 30 + 4 * s), (42, hy + 24 + 8 * s), (52, hy + 38 + 4 * s), (42, hy + 48 + 6 * s), (60, hy + 42), (74, hy + 34)], fill=(230, 50, 70), outline=B, w=3)
    for a in (86, 116):
        tp.poly(P.suave([(a, hy - 40), (a + 2, hy - 74), (a + 22, hy - 92), (a + 16, hy - 70), (a + 18, hy - 40)]), fill=(240, 190, 80), outline=B, w=4)
    tp.poly(P.suave([(144, hy - 34), (120, hy - 50), (84, hy - 44), (66, hy - 18), (46, hy - 8), (46, hy + 14), (72, hy + 20), (72, hy + 34), (58, hy + 46), (92, hy + 58), (144, hy + 60)]), fill=(110, 180, 120), outline=B, w=5)
    tp.line([(50, hy + 15), (86, hy + 19), (100, hy + 10)], 4, B)
    for i in range(3):
        tp.poly([(54 + i * 11, hy + 15), (59 + i * 11, hy + 25), (64 + i * 11, hy + 16)], fill=WHITE, outline=B, w=2)
    tp.circle(54, hy + 1, 3.6, fill=B)
    oj = 0.15 if t % 3 > 2.85 else 1
    tp.ellipse(88, hy - 22 - 11 * oj, 112, hy - 22 + 11 * oj, fill=(255, 236, 130), outline=B, w=3)
    tp.ellipse(94, hy - 22 - 7 * oj, 102, hy - 22 + 7 * oj, fill=B)
    for i, (a, b) in enumerate(((118, 14), (132, 34), (112, 40), (134, -10))):
        tp.arc(a, hy + b, 8, 200, 340, 3, (60, 120, 80))
    # carteles de las partes
    if not k:
        partes = (("CABEZA", 92, 116, "c1"), ("COLA", 392, 108, "c2"), ("LENGUA", 96, 318, "l"))
        for s_, a, b, q in partes:
            on = t >= TT[q] if TT else True
            if on:
                w_ = 15 * len(s_) + 22
                tp.rect(a - w_ / 2, b - 15, a + w_ / 2, b + 15, fill=WHITE, outline=B, w=4, r=9)
                tp.text(a, b, s_, "arialblack", 20, AC)
    else:
        for i in range(3):
            q = 200 + i * 70 + 10 * math.sin(t * 2.6)
            P.nota(tp, q, 150 - 12 * math.sin(t * 3 + i * 2), 0.9, AC)
""",size=70,sfx="boom",tit="El instrumento que es un dragón 🐉🎶",alts=("Cabeza, cola y lengua: así es el koto","El dragón japonés de trece cuerdas"),
 desc="El koto japonés tiene trece cuerdas y mide unos 180 a 190 cm. Sus partes llevan nombres de dragón: cabeza, cola, cuernos, ojos y lengua. Se afina moviendo un puente por cada cuerda.",q="Si tu guitarra fuera un animal, ¿cuál sería?",tags="#koto #japon #instrumentos #dragon #curiosidadesdeguitarra",tt={"c1":"cabeza","c2":"cola","l":"lengua","p":"como se afina"})

v(540,"Setenta y una generaciones con la misma música","oro","folk",
 "¡Setenta y una generaciones de músicos, de padres a hijos! Eso contaba la familia de Toumani Diabaté, en Mali. Él tocaba la kora: media calabaza, un mástil y veintiuna cuerdas. Se toca solo con los pulgares y los índices, ¡y parece que tocaran tres personas a la vez! ¿Qué heredaste vos de tu familia?",
 ["71 GENERACIONES","DE MÚSICOS","SEGUIDAS"],"Eso","generaciones","¡SETENTA Y UNA!",
 [(None,94),("kora",93),("pulgares",84)],[(None,"señala"),("generaciones","susto"),("Eso","explica"),("kora","explica"),("pulgares","festeja"),("heredaste","señala")],
 [("Eso","El tocaba","TOUMANI DIABATÉ,","DE MALI"),("El tocaba","Se toca","LA KORA:","21 CUERDAS"),("Se toca","heredaste","SOLO PULGARES","E ÍNDICES")],
 ("heredaste","¿Qué heredaste","de tu familia?"),"izq","barrido","notas","""
    B = (24, 18, 12)
    k = 1 if TT and t >= TT["x"] or not TT and t % 6 > 3 else 0
    P.tit(tp, w, "LA KORA" if k else "DE PADRES A HIJOS", AC, m=46 if k else 36)
    tp.rect(34, 82, 446, 360, fill=(92, 58, 38) if k else (240, 170, 96))
    s = math.sin(t * 4)
    if not k:
        tp.circle(332, 150, 44, fill=(255, 224, 140))
        tp.poly([(34, 262)] + [(34 + i * 10.3, 246 - 12 * math.sin(i * 0.22)) for i in range(41)] + [(446, 262), (446, 360), (34, 360)], fill=(206, 122, 66))
        # árbol baobab
        tp.poly(P.suave([(388, 262), (394, 190), (376, 164), (396, 172), (404, 146), (412, 172), (434, 160), (418, 192), (424, 262)]), fill=(130, 76, 48))
        for a, b, r in ((376, 156, 15), (404, 138, 18), (430, 152, 14)):
            tp.circle(a, b, r, fill=(110, 130, 60))
        N = 9
        ropas = ((70, 120, 170), (220, 90, 70), (90, 150, 100), (240, 200, 90), (150, 90, 150), (60, 150, 160), (230, 130, 60), (110, 110, 190), (200, 70, 90))
        paso_ = (t * 0.9) % 1
        viaje = (t * 2.2) % (N + 1.5)
        for i in range(N):
            q = i / (N - 1)
            e = 0.24 + 0.66 * q ** 1.5
            x = 372 - 276 * q ** 0.86 - 8 * math.sin(q * 6)
            y = 262 + 86 * q ** 1.3
            on = abs(viaje - i) < 0.6
            P.figura(tp, x, y - (8 * e if on else 0), e, ropas[i], pelo=(26, 20, 20), piel=(110, 70, 46), brazos=(26, 26 + (90 if on else 0)), falda="larga", largo=False, borde=B, barba=(236, 230, 220) if i < 3 else None, boca=0.5 if on else 0)
            if on:
                P.nota(tp, x + 34 * e, y - 190 * e - 6, 0.5 + 0.8 * e, (255, 250, 220))
        n = int(71 * min(1, max(0, t - TT["n"]) / 1.6)) if TT else int(71 * min(1, (t % 3) / 1.6))
        tp.rect(262, 278, 438, 352, fill=(30, 24, 18), outline=AC, w=4, r=10)
        tp.text(350, 304, "×%d" % max(1, n), "arialblack", 38, AC)
        tp.text(350, 337, "GENERACIONES", "arialblack", 18, WHITE)
    else:
        for i in range(9):
            for j in range(6):
                a, b = 58 + i * 46, 104 + j * 46
                tp.poly([(a, b - 14), (a + 14, b), (a, b + 14), (a - 14, b)], fill=(108, 70, 46))
        cx, cy = 240, 286
        # mástil
        tp.line([(cx, 340), (cx, 92)], 20, B)
        tp.line([(cx, 338), (cx, 94)], 13, (150, 90, 52))
        for i in range(11):
            tp.line([(cx - 11, 112 + i * 10), (cx + 11, 112 + i * 10)], 5, (70, 44, 30))
        # calabaza con cuero
        tp.circle(cx, cy - 8, 82, fill=B)
        tp.circle(cx, cy - 8, 77, fill=(226, 160, 84))
        tp.circle(cx, cy - 8, 66, fill=(250, 232, 200), outline=(160, 104, 56), w=3)
        for i in range(20):
            a = i * math.pi / 10
            tp.circle(cx + 71 * math.cos(a), cy - 8 + 71 * math.sin(a), 3.6, fill=(90, 56, 36))
        tp.circle(cx + 40, cy - 34, 12, fill=(60, 38, 26), outline=(160, 104, 56), w=3)
        # agarraderas y puente
        for d in (-1, 1):
            tp.line([(cx + d * 46, 356), (cx + d * 46, 176)], 13, B)
            tp.line([(cx + d * 46, 355), (cx + d * 46, 178)], 7, (170, 106, 62))
        tp.rect(cx - 13, cy - 46, cx + 13, cy + 26, fill=(196, 130, 70), outline=B, w=3)
        for i in range(21):
            d = -1 if i % 2 else 1
            j = i // 2
            on = int(t * 9 + (0 if d < 0 else 4)) % 11 == j
            am = 3 * math.sin(t * 60) if on else 0
            y0, y1 = cy - 42 + j * 6.2, 114 + j * 9.4
            tp.line([(cx + d * 13, y0), (cx + d * (16 + j * 0.2) + am, (y0 + y1) / 2), (cx + d * 9, y1)], 2, AC if on else (255, 248, 230))
        # manos: pulgar e índice
        piel = (110, 70, 46)
        for d in (-1, 1):
            g = 7 * math.sin(t * 9 + (0 if d < 0 else 1.6))
            wx, wy = cx + d * 104, cy - 58
            tp.line([(cx + d * 196, cy + 60), (wx + d * 6, wy + 6)], 42, B)
            tp.line([(cx + d * 200, cy + 62), (wx + d * 6, wy + 6)], 33, (70, 120, 170))
            tp.circle(wx - d * 14, wy, 27, fill=piel, outline=B, w=4)
            for q in range(3):
                tp.line([(wx - d * 16, wy + 2 + q * 11), (cx + d * 46, wy + 8 + q * 11)], 14, B)
                tp.line([(wx - d * 16, wy + 2 + q * 11), (cx + d * 47, wy + 8 + q * 11)], 8, piel)
            for (a, b), (e, f) in (((wx - d * 24, wy - 18), (cx + d * 20, wy - 40 + g)), ((wx - d * 24, wy - 6), (cx + d * 20, wy - 8 - g))):
                tp.line([(a, b), ((a + e) / 2 + d * 4, min(b, f) - 8), (e, f)], 16, B)
                tp.line([(a, b), ((a + e) / 2 + d * 4, min(b, f) - 8), (e, f)], 10, piel)
        P.notas(tp, t, 58, 130, 210, 110, 3, AC, 0.9)
        P.notas(tp, t + 0.5, 350, 424, 210, 110, 3, AC, 0.9)
        tp.rect(34, 356, 446, 362, fill=(92, 58, 38))
""",size=66,sfx="chime",tit="Setenta y una generaciones de músicos 👨‍👦🎶",alts=("La familia que nunca dejó de tocar","Así suena la kora de Mali"),
 desc="Toumani Diabaté (1965-2024), de Mali, contaba que venía de 71 generaciones de músicos de kora, de padres a hijos. La kora tiene 21 cuerdas y se toca con los pulgares y los índices.",q="¿Qué heredaste vos de tu familia?",tags="#kora #mali #toumanidiabate #africa #curiosidadesdeguitarra",tt={"n":"Setenta","x":"la kora"})

v(541,"El Ave María que nació en una cueva","violeta","vals",
 "¡El Ave María más famosa no nació para la iglesia! Schubert la escribió en mil ochocientos veinticinco, para un poema escocés de aventuras. Una chica, escondida en una cueva con su papá, le reza a la Virgen. Como empezaba con Ave María, después le pusieron la oración en latín. ¿En qué casamiento la escuchaste?",
 ["ESTE AVE MARÍA","NO NACIÓ PARA","LA IGLESIA"],"Schubert","iglesia","¿NO?",
 [(None,108),("escoces",122),("latin",81)],[(None,"señala"),("iglesia","susto"),("Schubert","explica"),("cueva","explica"),("latin","festeja"),("casamiento","señala")],
 [("Schubert","Una chica","SCHUBERT, 1825:","UN POEMA ESCOCÉS"),("Una chica","Como","ELLEN REZA","EN UNA CUEVA"),("Como","casamiento","DESPUÉS LLEGÓ","LA LETRA EN LATÍN")],
 ("casamiento","¿En qué casamiento","la escuchaste?"),"der","circulo","luces","""
    B = (22, 12, 40)
    k = 1 if TT and t >= TT["x"] or not TT and t % 6 > 3 else 0
    P.tit(tp, w, "…Y LLEGÓ AL ALTAR" if k else "ELLEN, EN LA CUEVA", COLOR, m=36)
    if not k:
        tp.rect(34, 82, 446, 360, fill=(48, 40, 92))
        tp.circle(312, 142, 28, fill=(250, 244, 214))
        for i in range(12):
            tp.circle(150 + (i * 53) % 250, 96 + (i * 31) % 80, 1.6 + 0.8 * abs(math.sin(t * 2 + i)), fill=WHITE)
        tp.poly([(120, 262), (190, 190), (240, 232), (306, 186), (400, 262)], fill=(70, 62, 124))
        tp.rect(100, 258, 420, 300, fill=(86, 104, 170))
        for i in range(5):
            a = 292 + 10 * math.sin(t * 2 + i)
            tp.line([(a - 24 + i * 5, 264 + i * 7), (a + 34 - i * 5, 264 + i * 7)], 3, (220, 220, 250))
        # boca de la cueva
        roca = (58, 42, 66)
        tp.poly([(34, 82), (446, 82), (446, 360), (404, 360), (418, 300), (396, 236), (408, 178), (372, 126), (300, 104), (236, 112), (176, 100), (124, 132), (98, 190), (108, 250), (88, 310), (92, 360), (34, 360)], fill=roca)
        tp.line([(404, 360), (418, 300), (396, 236), (408, 178), (372, 126), (300, 104), (236, 112), (176, 100), (124, 132), (98, 190), (108, 250), (88, 310), (92, 360)], 6, B)
        tp.poly([(34, 316), (120, 306), (240, 314), (360, 304), (446, 316), (446, 360), (34, 360)], fill=(80, 60, 84))
        fu = 1 + 0.12 * math.sin(t * 11)
        for r, c in ((58, (104, 74, 84)), (40, (150, 100, 80))):
            tp.circle(240, 318, r * fu * 0.8, fill=c)
        tp.line([(216, 340), (264, 326)], 9, (90, 56, 40))
        tp.line([(216, 326), (264, 340)], 9, (110, 70, 46))
        for a, h_ in ((-12, 26), (0, 42), (12, 28)):
            f = 4 * math.sin(t * 12 + a)
            tp.poly([(240 + a - 9, 332), (240 + a + f, 332 - h_ * fu), (240 + a + 9, 332)], fill=(255, 190, 80) if a else (255, 226, 130))
        # Ellen arrodillada, de perfil
        x, y = 156, 346
        s = 1.6 * math.sin(t * 2)
        tp.poly(P.suave([(x - 44, y), (x - 34, y - 36), (x - 14, y - 74 + s), (x + 8, y - 84 + s), (x + 20, y - 66 + s), (x + 18, y - 36), (x + 40, y - 22), (x + 44, y)]), fill=(110, 170, 150), outline=B, w=5)
        for i in range(3):
            tp.line([(x - 30 + i * 18, y - 6), (x - 18 + i * 12, y - 40)], 3, (240, 220, 130))
        tp.poly(P.suave([(x - 14, y - 66 + s), (x - 22, y - 104 + s), (x - 8, y - 132 + s), (x + 18, y - 134 + s), (x + 30, y - 112 + s), (x + 8, y - 84 + s)]), fill=(226, 130, 60), outline=B, w=4)
        tp.circle(x + 14, y - 106 + s, 20, fill=(244, 208, 178), outline=B, w=4)
        tp.poly(P.suave([(x - 10, y - 100 + s), (x - 6, y - 126 + s), (x + 14, y - 131 + s), (x + 32, y - 118 + s), (x + 14, y - 116 + s), (x + 4, y - 100 + s)]), fill=(226, 130, 60), outline=B, w=3)
        tp.arc(x + 23, y - 106 + s, 4, 10, 170, 3, B)
        tp.arc(x + 24, y - 96 + s, 5, 20, 140, 3, (190, 60, 80))
        tp.line([(x + 4, y - 70 + s), (x + 24, y - 52 + s), (x + 44, y - 82 + s)], 15, B)
        tp.line([(x + 4, y - 70 + s), (x + 24, y - 52 + s), (x + 43, y - 80 + s)], 8, (110, 170, 150))
        tp.poly([(x + 38, y - 78 + s), (x + 42, y - 100 + s), (x + 49, y - 100 + s), (x + 50, y - 76 + s)], fill=(244, 208, 178), outline=B, w=3)
        P.figura(tp, 334, 350, 0.82, (120, 90, 130), pelo=(222, 222, 230), piel=(236, 190, 160), brazos=(20, 20), codos=(-100, -100), falda="corta", largo=False, barba=(222, 222, 230), borde=B, ojos=False)
        P.notas(tp, t, 190, 226, 230, 130, 3, COLOR, 0.8)
    else:
        tp.rect(34, 82, 446, 360, fill=(70, 46, 104))
        for i, h_ in enumerate((70, 96, 124, 150, 124, 96, 70)):
            x = 240 + (i - 3) * 24
            on = int(t * 4) % 7 == (i * 3) % 7
            tp.rect(x - 10, 244 - h_, x + 10, 244, fill=(255, 226, 140) if on else (222, 180, 90), outline=B, w=3, r=4)
            tp.poly([(x - 6, 226), (x + 6, 226), (x, 238)], fill=B)
        for x in (92, 388):
            tp.poly(P.suave([(x - 30, 240), (x - 30, 150), (x, 104), (x + 30, 150), (x + 30, 240)]), fill=(120, 190, 220), outline=B, w=4)
            tp.line([(x, 112), (x, 238)], 4, B)
            tp.line([(x - 30, 176), (x + 30, 176)], 4, B)
            P.corazon(tp, x, 208, 9, (250, 130, 160))
        tp.rect(34, 244, 446, 360, fill=(120, 84, 120))
        tp.poly([(196, 244), (284, 244), (344, 360), (136, 360)], fill=(210, 70, 100))
        s = math.sin(t * 3)
        P.figura(tp, 200, 352, 0.94, (250, 248, 252), pelo=(90, 56, 40), brazos=(22, 34), codos=(0, 20), falda="larga", borde=B)
        tp.poly(P.suave([(172, 200), (178, 164), (200, 154), (222, 164), (228, 200), (222, 176), (200, 170), (178, 176)]), fill=(244, 240, 252), outline=B, w=3)
        P.figura(tp, 282, 352, 0.94, (40, 40, 58), pelo=(50, 34, 30), brazos=(34, 22), codos=(20, 0), falda=None, largo=False, pant=(40, 40, 58), borde=B)
        tp.poly([(274, 220), (290, 220), (282, 250)], fill=WHITE)
        tp.poly([(274, 222), (282, 227), (274, 232)], fill=(210, 70, 100))
        tp.poly([(290, 222), (282, 227), (290, 232)], fill=(210, 70, 100))
        for i in range(14):
            u = (t * 0.4 + i * 0.173) % 1
            tp.circle(60 + (i * 91) % 366, 90 + 260 * u, 4, fill=((250, 130, 160), (255, 226, 140), WHITE)[i % 3])
        tp.rect(34, 354, 446, 361, fill=(120, 84, 120))
""",size=66,sfx="chime",tit="El Ave María que nació en una cueva 🕯️🎼",alts=("No se escribió para la iglesia","El poema escocés detrás del Ave María"),
 desc="Schubert compuso su Ave María en 1825 para La dama del lago, un poema de Walter Scott: es la oración de Ellen, escondida en una cueva. La letra en latín se le adaptó después.",q="¿En qué casamiento la escuchaste?",tags="#avemaria #schubert #musicaclasica #casamiento #curiosidadesdeguitarra",tt={"x":"en latin"})

v(542,"Por qué el piano tiene 88 teclas","cian","pop",
 "¿Por qué el piano tiene ochenta y ocho teclas? El primero tenía cincuenta y cuatro. Los compositores pedían más y más, hasta que Steinway llegó a las ochenta y ocho, hacia mil ochocientos ochenta. Y ahí frenaron: más allá, el oído casi no distingue la nota. ¡Igual existe uno de ciento ocho! ¿Cuántas usás vos?",
 ["¿POR QUÉ EL","PIANO TIENE","88 TECLAS?"],"El primero","ochenta","¿POR QUÉ?",
 [(None,90),("compositores",91),("ciento ocho",87)],[(None,"señala"),("ochenta","susto"),("El primero","explica"),("Steinway","explica"),("ciento ocho","festeja"),("usas","señala")],
 [("El primero","compositores","EL PRIMERO","TENÍA 54"),("compositores","ahi","HACIA 1880","LLEGÓ A 88"),("ahi","usas","MÁS ALLÁ, EL OÍDO","SE PIERDE")],
 ("usas","¿Cuántas teclas","usás vos?"),"izq","persiana","notas","""
    B = (8, 14, 28)
    if TT:
        a = P.paso(t, TT, "p", dur=0.5)
        b = P.paso(t, TT, "s", dur=1.6)
        c = P.paso(t, TT, "c", dur=0.8)
        n = 88 if a <= 0 else 88 - 34 * a + 34 * b + 20 * c
        et = "¡RÉCORD: 108!" if c > 0.5 else "STEINWAY, 1880" if b > 0.02 else "EL PRIMERO, 1700" if a > 0.5 else "¿POR QUÉ 88?"
    else:
        q = t % 7
        n = 54 + 34 * smooth(min(1, max(0, q - 1.6) / 1.4)) + 20 * smooth(min(1, max(0, q - 4.4) / 0.8))
        et = "¡RÉCORD: 108!" if q > 4.8 else "STEINWAY, 1880" if q > 1.7 else "EL PRIMERO, 1700"
    P.tit(tp, w, et, COLOR, m=38)
    tp.rect(34, 82, 446, 360, fill=(24, 32, 56))
    bl = n * 52 / 88
    kw = min(7.0, 372 / bl)
    W = bl * kw
    x0, x1 = 240 - W / 2, 240 + W / 2
    yk0, yk1 = 262, 330
    # piano de cola visto de arriba
    tp.poly(P.suave([(x0 - 2, yk0), (x0 - 2, 210), (x0 + 2, 132), (x0 + W * 0.16, 100), (x0 + W * 0.4, 112), (x0 + W * 0.56, 168), (x0 + W * 0.8, 200), (x1 - 4, 218), (x1 + 2, yk0)]), fill=(52, 60, 92), outline=COLOR, w=5)
    cu = 16
    for i in range(cu):
        u = i / (cu - 1)
        xx = x0 + 10 + (W - 26) * u
        top = 128 + 88 * u ** 0.7 + 8
        on = int(t * 6) % cu == (i * 5) % cu
        am = 2 * math.sin(t * 60) if on else 0
        tp.line([(xx, 252), (xx + am, (252 + top) / 2), (xx, min(248, top))], 2.4 if on else 1.6, (255, 226, 130) if on else (130, 146, 190))
    tp.rect(x0 - 8, yk0 - 8, x1 + 8, yk1 + 6, fill=B, outline=COLOR, w=4)
    N = int(round(bl))
    kk = W / N
    for i in range(N):
        on = int(t * 7) % N == (i * 7) % N
        tp.rect(x0 + i * kk, yk0, x0 + (i + 1) * kk - 0.9, yk1, fill=(255, 214, 90) if on else WHITE)
    for i in range(N - 1):
        if (i + 5) % 7 in (0, 1, 3, 4, 5):
            tp.rect(x0 + (i + 1) * kk - kk * 0.32, yk0, x0 + (i + 1) * kk + kk * 0.26, yk0 + 41, fill=B)
    # contador
    tp.rect(316, 94, 438, 166, fill=(12, 18, 34), outline=COLOR, w=5, r=12)
    tp.text(377, 121, "%d" % round(n), "arialblack", 44, COLOR)
    tp.text(377, 152, "TECLAS", "arialblack", 17, WHITE)
    # flechas que empujan
    if 54.5 < n < 87.5 or 88.5 < n < 107.5:
        g = 5 * math.sin(t * 12)
        for d in (-1, 1):
            xx = 240 + d * (W / 2 + 22 + g)
            if 40 < xx < 440:
                tp.poly([(xx, 280), (xx + d * 16, 296), (xx, 312)], fill=(255, 214, 90))
    tp.text(76, 346, "GRAVE", "arialblack", 16, (150, 170, 220))
    tp.text(402, 346, "AGUDO", "arialblack", 16, (150, 170, 220))
""",size=70,sfx="chime",tit="¿Por qué el piano tiene 88 teclas? 🎹",alts=("El primer piano tenía solo 54","Hay un piano con 108 teclas"),
 desc="El piano de Bartolomeo Cristofori, de 1700, tenía 54 teclas. En la década de 1880 Steinway fijó las 88. Más allá, el oído distingue mal la altura, pero en 2018 Stuart & Sons hizo uno de 108.",q="¿Cuántas teclas usás vos?",tags="#piano #teclas #historiadelamusica #instrumentos #curiosidadesdeguitarra",tt={"p":"El primero","s":"Steinway","c":"ciento ocho"})

v(543,"El trombón gigante de cartón","lima","pop",
 "¡Un trombón gigante, hecho con tubos de cartón! Gerardo Masana metió unos tubos adentro de otros, les puso rueditas, y lo llamó bass pipe a vara. Fue uno de los primeros inventos de un grupo argentino que nació en mil novecientos sesenta y siete: ¡Les Luthiers! ¿Con qué cosa de tu casa armarías un instrumento?",
 ["UN TROMBÓN","GIGANTE HECHO","DE CARTÓN"],"Masana","carton","¿DE CARTÓN?",
 [(None,104),("rueditas",96),("Luthiers",91)],[(None,"señala"),("carton","susto"),("Masana","explica"),("rueditas","explica"),("Luthiers","festeja"),("armarias","señala")],
 [("Masana","Fue uno","GERARDO MASANA","Y SU BASS PIPE"),("Fue uno","Luthiers","BUENOS AIRES,","1967"),("Luthiers","armarias","¡NACEN","LES LUTHIERS!")],
 ("armarias","¿Con qué armarías","un instrumento?"),"der","barrido","luces","""
    B = (16, 26, 16)
    k = 1 if TT and t >= TT["x"] or not TT and t % 6 > 3.4 else 0
    P.tit(tp, w, "¡LES LUTHIERS!" if k else "BASS PIPE A VARA", COLOR, m=42 if k else 38)
    tp.rect(34, 82, 446, 360, fill=(96, 34, 44))
    for i in range(10):
        x = 34 + i * 41.2
        tp.poly([(x, 82), (x + 20, 82), (x + 17 + 2 * math.sin(t + i), 326), (x + 3, 326)], fill=(116, 42, 52))
    tp.rect(34, 322, 446, 360, fill=(130, 84, 56), outline=B, w=3)
    ca, ca2 = (206, 156, 100), (232, 188, 130)

    def tubo(x0, x1, y, r, col):
        tp.rect(x0, y - r, x1, y + r, fill=col, outline=B, w=4)
        for i in range(int((x1 - x0) / 16)):
            a = x0 + 6 + i * 16
            if a + 10 < x1 - 3:
                tp.line([(a, y + r - 3), (a + 10, y - r + 3)], 2, tuple(int(c * 0.86) for c in col))

    def smoking(x, y, e, pelo, brazos, codos=(0, 0), boca=0.0, lentes=False, barba=None):
        P.figura(tp, x, y, e, (30, 32, 44), pelo=pelo, brazos=brazos, codos=codos, falda=None, largo=False, pant=(30, 32, 44), borde=B, boca=boca, lentes=lentes, barba=barba)
        tp.poly([(x - 11 * e, y - 145 * e), (x + 11 * e, y - 145 * e), (x, y - 98 * e)], fill=WHITE)
        for d in (-1, 1):
            tp.poly([(x, y - 139 * e), (x + d * 12 * e, y - 146 * e), (x + d * 12 * e, y - 132 * e)], fill=(220, 50, 60), outline=B, w=2)
    if not k:
        s = math.sin(t * 2.6)
        sl = 34 * s
        # carro con ruedas
        for x in (214, 400):
            tp.circle(x, 332, 17, fill=(70, 74, 84), outline=B, w=4)
            for q in range(3):
                a = t * 3 * (1 if s > 0 else -1) + q * 2.09
                tp.line([(x, 332), (x + 12 * math.cos(a), 332 + 12 * math.sin(a))], 3, (200, 206, 216))
        tp.line([(200, 312), (418, 312)], 12, B)
        tp.line([(202, 312), (416, 312)], 6, (180, 186, 196))
        for x in (232, 388):
            tp.line([(x, 312), (x, 176)], 10, B)
            tp.line([(x, 310), (x, 178)], 5, (180, 186, 196))
        for i, (y, r, f) in enumerate(((288, 20, 1), (240, 17, -0.8), (197, 14, 0.7), (160, 11, -0.6))):
            tubo(196 + sl * f, 300, y, r - 5, ca2)
            tubo(262, 430, y, r, ca)
            tp.ellipse(424, y - r, 438, y + r, fill=(80, 50, 34), outline=B, w=3)
        for i in range(3):
            u = (t * 1.1 + i / 3) % 1
            tp.arc(410, 134, 10 + 30 * u, 200, 340, 4, COLOR)
        smoking(116, 350, 1.0, (60, 40, 32), (20, 78 + 14 * s), (-70, 14), boca=0.6, barba=None)
        z = 1 + 0.08 * math.sin(t * 9)
        tp.text(262, 114, "¡BUUUUM!", "arialblack", 25 * z, COLOR)
    else:
        for i in range(3):
            tp.poly([(120 + i * 120 - 14, 82), (120 + i * 120 + 14, 82), (120 + i * 120 + 54, 340), (120 + i * 120 - 54, 340)], fill=(140, 62, 70))
        s = math.sin(t * 5)
        # manguera con embudo, lata con mástil y tubo
        smoking(110, 350, 0.98, (50, 36, 30), (60, 60), (-90, -90), boca=0.4, lentes=True)
        smoking(240, 350, 1.04, (90, 60, 40), (34, 34), (-80, -80), barba=(70, 48, 36))
        smoking(372, 350, 0.98, (40, 32, 34), (60, 60), (-90, -90), boca=0.5)
        # 1: tubo de cartón como flauta
        tp.line([(110, 206), (74, 250 + 3 * s)], 22, B)
        tp.line([(110, 206), (75, 249 + 3 * s)], 15, ca)
        # 2: lata con mástil
        tp.line([(226, 276), (300, 206)], 13, B)
        tp.line([(226, 276), (299, 207)], 7, (150, 96, 56))
        tp.rect(200, 252, 252, 304, fill=(190, 200, 210), outline=B, w=4, r=6)
        tp.rect(204, 268, 248, 286, fill=(220, 60, 60))
        tp.circle(226, 277, 7, fill=B)
        for q in (-3, 3):
            tp.line([(222 + q, 284 + q), (296 + q, 210 + q)], 1.6, WHITE)
        # 3: embudo
        tp.poly(P.suave([(372, 200), (398, 218), (420, 236 - 4 * s), (412, 268), (392, 250), (372, 212)]), fill=(250, 170, 60), outline=B, w=4)
        P.notas(tp, t, 60, 420, 155, 111, 5, COLOR, 0.8)
        tp.rect(34, 354, 446, 361, fill=(130, 84, 56))
""",size=70,sfx="boom",tit="El trombón gigante hecho de cartón 📦🎺",alts=("Así empezaron Les Luthiers","El invento con tubos de cartón"),
 desc="El bass-pipe a vara fue uno de los primeros instrumentos informales de Les Luthiers: tubos de cartón que se deslizan unos dentro de otros, sobre ruedas. Lo construyó Gerardo Masana, fundador del grupo en 1967.",q="¿Con qué cosa de tu casa armarías un instrumento?",tags="#lesluthiers #argentina #humor #instrumentos #curiosidadesdeguitarra",tt={"x":"Luthiers"})
