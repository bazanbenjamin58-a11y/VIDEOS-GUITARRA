v(544,"El rollo que cuenta las canciones de David","lacre","epica",
 "¡Un rollo de dos mil años dice que David compuso cuatro mil cincuenta canciones! Apareció en una cueva de Qumrán, y da el detalle: tres mil seiscientos salmos, una canción para cada día del año, y otras para las fiestas. En la Biblia quedaron setenta y tres con su nombre. ¿Cuál es tu salmo preferido?",
 ["DAVID COMPUSO","4.050","CANCIONES"],"Aparecio","cincuenta","¿¡TANTAS!?",
 [(None,122),("detalle",107),("Biblia",153)],[(None,"señala"),("cincuenta","susto"),("Aparecio","explica"),("detalle","explica"),("Biblia","festeja"),("preferido","señala")],
 [("Aparecio","tres mil","ROLLO DE QUMRÁN,","CUEVA 11"),("tres mil","Biblia","3.600 SALMOS +","450 CANCIONES"),("Biblia","Cual es","EN LA BIBLIA:","73 CON SU NOMBRE")],
 ("Cual es","¿Cuál es tu","salmo preferido?"),"izq","fundido","luces","""
    k = P.fase(t, TT, ("l", "y"), 2.4)
    B = (58, 30, 18)
    P.tit(tp, w, ("¿CUÁNTAS HIZO?", "EL ROLLO DE QUMRÁN", "EN TU BIBLIA")[k], AC, m=36)
    if k < 2:
        tp.rect(40, 82, 440, 356, fill=(96, 66, 50))
        tp.ellipse(48, 92, 236, 312, fill=(134, 92, 64))
        tp.ellipse(66, 112, 218, 296, fill=(255, 214, 138))
        tp.ellipse(96, 132, 194, 230, fill=(255, 236, 184))
        tp.rect(40, 292, 440, 356, fill=(134, 94, 66))
        for x, y, s in ((60, 100, 13), (84, 92, 9), (424, 104, 14), (408, 92, 9)):
            tp.poly([(x - s, 82), (x + s, 82), (x, 82 + s * 2.4)], fill=(76, 50, 38))
        for i in range(9):
            u = (t * 0.12 + i * 0.11) % 1
            tp.circle(70 + (i * 47) % 130, 290 - 170 * u, 2.4, fill=(255, 250, 220))
        for x, y, s in ((84, 348, 1.0), (134, 352, 0.74)):
            f = P.giro(x, y, s, 0)
            tp.poly(P.suave([f(-24, 0), f(-33, -44), (f(-31, -84)), f(-20, -100), f(20, -100), f(31, -84), f(33, -44), f(24, 0)]), fill=(206, 138, 88), outline=B, w=5)
            tp.line([f(-22, -70), f(-24, -34)], 6 * s, (236, 180, 130))
            for q in (-78, -22):
                tp.line([f(-31, q), f(31, q)], 3 * s, (150, 92, 56))
            tp.poly(P.suave([f(-29, -100), f(-24, -116), f(24, -116), f(29, -100)]), fill=(180, 114, 70), outline=B, w=4)
            tp.circle(*f(0, -122), 8 * s, fill=(180, 114, 70), outline=B, w=3)
        if k:
            n = 1 + (t > TT["d"] - 0.1) + (t > TT["f"] - 0.1) + (t > TT["f"] + 0.7) if TT else 4
            ls = ["3.600 SALMOS", "364: UNA POR DÍA", "Y 86 MÁS", "= 4.050"]
            P.rollo(tp, 180, 112, 416, 334, [l if i < n else " " for i, l in enumerate(ls)], B, 26)
        else:
            q = 1 + 0.05 * math.sin(t * 6)
            P.rollo(tp, 180, 112, 416, 334, [" "], B)
            tp.text(298, 146, "DAVID COMPUSO", "arialblack", 23, B)
            tp.text(298, 212, "4.050", "arialblack", 64 * q, (190, 44, 34))
            tp.text(298, 268, "CANCIONES", "arialblack", 31, B)
            for i in range(3):
                tp.line([(206, 296 + i * 10), (390 - i * 22, 296 + i * 10)], 3, (196, 166, 112))
    else:
        tp.rect(40, 82, 440, 356, fill=(255, 226, 170))
        P.rayos(tp, 240, 218, 100, 126, 18, (250, 204, 120), t, 9)
        P.libro(tp, 246, 214, 1.12, (("SALMOS", "DE DAVID", " "), ("", "", "", "")), (150, 44, 36), size=30)
        q = min(1, (t - TT["y"]) / 0.4) if TT else 1
        tp.circle(336, 210, 56 * q, fill=(196, 48, 38), outline=(120, 24, 20), w=5)
        if q >= 1:
            tp.text(336, 208, "73", "arialblack", 60, (255, 236, 190))
        P.lira(tp, 156, 280, 0.62, (206, 140, 60), B, -6, t)
""",size=70,sfx="magia",tit="¿David escribió 4.050 canciones? 📜🎶",alts=("El rollo que contó las canciones de David","Lo que apareció en una cueva de Qumrán"),
 desc="El rollo de los Salmos de Qumrán (11QPsa) dice que David compuso 3.600 salmos y 450 canciones: 4.050 en total. En el texto hebreo de la Biblia, 73 salmos llevan su nombre.",q="¿Cuál es tu salmo preferido?",tags="#biblia #salmos #reydavid #qumran #curiosidadesdeguitarra",tt={"l":"tres mil","d":"cada dia","f":"fiestas","y":"Biblia"})

v(545,"Los capataces eran músicos","naranja","folk",
 "¡En esta obra de la Biblia, los capataces eran músicos! El templo se venía abajo, y había que arreglarlo. Fueron carpinteros, albañiles y cargadores. ¿Y quiénes dirigían a todos? Los levitas, expertos en tocar instrumentos. Lo cuenta el Segundo libro de Crónicas. ¿Vos trabajás con música de fondo?",
 ["LOS CAPATACES","DE LA OBRA","ERAN MÚSICOS"],"templo","musicos","¿¡MÚSICOS!?",
 [(None,164),("carpinteros",153),("levitas",95)],[(None,"señala"),("musicos","susto"),("templo","explica"),("carpinteros","explica"),("levitas","festeja"),("trabajas","señala")],
 [("templo","levitas","HABÍA QUE ARREGLAR","EL TEMPLO"),("levitas","Segundo","LOS DIRIGÍAN","LEVITAS MÚSICOS"),("Segundo","trabajas","2 CRÓNICAS","34:12-13")],
 ("trabajas","¿Trabajás con","música de fondo?"),"der","barrido","notas","""
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B = (62, 34, 20)
    P.tit(tp, w, "¡LOS MÚSICOS!" if k else "¿QUIÉN DIRIGE?", AC, m=44)
    tp.rect(28, 82, 452, 360, fill=(164, 214, 240))
    tp.circle(410, 118, 22, fill=(255, 236, 150))
    for x, y in ((92, 112), (300, 104)):
        x += 10 * math.sin(t * 0.5 + x)
        for dx, r_ in ((-18, 9), (0, 14), (18, 10)):
            tp.circle(x + dx, y, r_, fill=WHITE)
    tp.rect(28, 334, 452, 360, fill=(224, 188, 134))
    n = 27 + int(t * 1.1) % 9
    for i in range(min(n, 36)):
        f_, c_ = i // 9, i % 9
        x0 = 42 + c_ * 44 - (22 if f_ % 2 else 0)
        y1 = 336 - f_ * 29
        if x0 + 44 > 42:
            tp.rect(max(42, x0), y1 - 29, min(438, x0 + 44), y1, fill=((240, 216, 172), (230, 202, 154), (248, 228, 190))[(i * 5 + f_) % 3], outline=(156, 116, 76), w=3)
    # andamio
    for x in (120, 360):
        tp.line([(x, 336), (x, 212)], 8, (130, 82, 46))
    tp.line([(120, 330), (240, 222)], 5, (150, 98, 58))
    tp.line([(360, 330), (240, 222)], 5, (150, 98, 58))
    tp.rect(96, 206, 384, 220, fill=(176, 116, 66), outline=B, w=4)
    s = math.sin(t * 6)
    if k:
        m = P.figura(tp, 172, 208, 0.56, (90, 70, 160), pelo=(60, 40, 30), piel=(222, 170, 130), brazos=(40, 34), codos=(-86, -96), falda="larga", largo=False, faja=(240, 190, 80), panio=(246, 236, 214), barba=(70, 46, 34), boca=0.5, borde=B)
        P.lira(tp, 172, 146, 0.5, (226, 158, 66), B, -6, t)
        P.figura(tp, 308, 208, 0.56, (196, 70, 56), pelo=(60, 40, 30), piel=(206, 150, 112), brazos=(70 + 12 * s, 70 + 12 * s), codos=(60, 60), falda="larga", largo=False, faja=(90, 150, 150), panio=(250, 214, 140), barba=(50, 34, 28), boca=0.3, borde=B)
        for d in (-1, 1):
            tp.circle(308 + d * (22 + 12 * s), 118, 13, fill=(250, 206, 84), outline=B, w=3)
        P.notas(tp, t, 214, 268, 190, 96, 3, (190, 60, 40), 0.7)
    else:
        for x in (172, 308):
            P.figura(tp, x, 208, 0.56, (92, 78, 74), pelo=(92, 78, 74), piel=(92, 78, 74), brazos=(24, 24), falda="larga", largo=False, panio=(92, 78, 74), borde=(70, 58, 56), ojos=False)
            tp.text(x, 176, "?", "arialblack", 40 + 4 * math.sin(t * 6 + x), (255, 226, 130))
    # obreros
    v_ = abs(s) if k else abs(math.sin(t * 3))
    P.figura(tp, 82, 356, 0.6, (226, 196, 150), pelo=(50, 34, 28), piel=(206, 150, 112), brazos=(20, 150), codos=(0, 20), falda="corta", largo=False, faja=(150, 80, 50), borde=B, paso_=5 * s)
    tp.rect(62, 218 + 4 * v_, 118, 248 + 4 * v_, fill=(240, 216, 172), outline=B, w=4)
    a = 130 - 74 * v_
    m = P.figura(tp, 218, 356, 0.6, (120, 160, 120), pelo=(70, 40, 28), piel=(236, 190, 150), brazos=(20, a), codos=(0, 0), falda="corta", largo=False, faja=(90, 60, 40), borde=B)
    q = math.radians(a)
    hx, hy = m[1]
    ex, ey = hx + 26 * math.sin(q + 0.5), hy + 26 * math.cos(q + 0.5)
    tp.line([(hx, hy), (ex, ey)], 6, (120, 76, 44))
    tp.circle(ex, ey, 9, fill=(120, 126, 140), outline=B, w=3)
    P.figura(tp, 372, 356, 0.6, (200, 120, 80), pelo=(40, 30, 28), piel=(222, 170, 130), brazos=(60, 60), codos=(30, 30), falda="corta", largo=False, faja=(70, 90, 120), borde=B, paso_=4 * s)
    tp.rect(300, 272 + 3 * s, 440, 284 + 3 * s, fill=(190, 130, 76), outline=B, w=3)
""",size=72,sfx="boom",tit="Los capataces de esta obra eran músicos 🏗️🎶",alts=("El templo que se arregló con músicos al mando","¿Y si tu jefe tocara el arpa?"),
 desc="En 2 Crónicas 34:12-13, cuando se reparó el templo, los levitas hábiles en tocar instrumentos dirigían a los cargadores y a todos los obreros.",q="¿Vos trabajás con música de fondo?",tags="#biblia #levitas #musica #historiasbiblicas #curiosidadesdeguitarra",tt={"x":"levitas"})

v(546,"El rey que tuvo sus propios cantantes","oro","vals",
 "¡El rey más rico de la Biblia tuvo cantantes propios, y no le alcanzó! En Eclesiastés cuenta que juntó plata, oro, cantores, cantoras y todos los placeres. ¿Y cómo se sintió? Dijo que todo era como correr detrás del viento. ¡Ni la mejor música llena sola un vacío! ¿Vos para qué tocás?",
 ["TUVO CANTANTES","PROPIOS Y NO","LE ALCANZÓ"],"Eclesiastes","alcanzo","¡NI ASÍ!",
 [(None,153),("sintio",94),("mejor musica",159)],[(None,"señala"),("alcanzo","susto"),("Eclesiastes","explica"),("sintio","explica"),("mejor musica","festeja"),("para que","señala")],
 [("Eclesiastes","sintio","PLATA, ORO Y","CANTANTES PROPIOS"),("sintio","mejor musica","COMO CORRER DETRÁS","DEL VIENTO"),("mejor musica","para que","ECLESIASTÉS","2:8-11")],
 ("para que","¿Vos para","qué tocás?"),"izq","circulo","luces","""
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B, oro = (30, 20, 14), (250, 200, 80)
    P.tit(tp, w, "CORRER TRAS EL VIENTO" if k else "LO TENÍA TODO", AC, m=44)
    if not k:
        tp.rect(34, 82, 446, 356, fill=(112, 44, 60))
        for i in range(9):
            tp.line([(56 + i * 46, 82), (56 + i * 46, 318)], 3, (130, 56, 72))
        tp.rect(34, 318, 446, 356, fill=(168, 104, 60))
        for x in (52, 428):
            tp.rect(x - 14, 96, x + 14, 318, fill=(236, 206, 150), outline=B, w=4)
            tp.rect(x - 20, 86, x + 20, 100, fill=oro, outline=B, w=4)
            tp.rect(x - 20, 312, x + 20, 324, fill=oro, outline=B, w=4)
        # trono
        tp.rect(100, 128, 190, 330, fill=(196, 142, 50), outline=B, w=5, r=12)
        tp.rect(112, 142, 178, 300, fill=(150, 40, 60), r=8)
        for x in (100, 190):
            tp.circle(x, 128, 11, fill=oro, outline=B, w=4)
        s = math.sin(t * 5)
        P.figura(tp, 145, 346, 0.98, (90, 60, 150), pelo=(50, 34, 28), piel=(222, 170, 130), brazos=(34, 34), codos=(-70, -70), falda="larga", largo=False, faja=oro, corona=oro, barba=(60, 40, 32), borde=B)
        for i, (x, ro) in enumerate(((240, (70, 140, 150)), (302, (214, 96, 76)), (364, (96, 150, 90)))):
            q = 1 if not TT or t < TT["h"] else P.paso(t, TT, "c", dur=0.3) if i < 2 else P.paso(t, TT, "d", dur=0.3)
            if q > 0.05:
                P.figura(tp, x + 60 * (1 - q), 350, 0.74, ro, pelo=((60, 40, 30), (90, 54, 34), (34, 26, 26))[i], piel=((222, 170, 130), (236, 190, 150), (190, 134, 98))[i], brazos=(26 + 9 * s, 26 - 9 * s), codos=(66, 66), falda="larga", largo=i != 0, faja=(246, 220, 150), boca=0.4 + 0.6 * abs(math.sin(t * 5 + i)), borde=B)
        P.notas(tp, t, 226, 400, 190, 100, 4, oro, 0.75)
        # monedas
        g = 1 if not TT or t < TT["h"] else P.paso(t, TT, "p", dur=0.8)
        for f_ in range(5):
            for i in range(6 - f_):
                if f_ / 5 < g:
                    tp.ellipse(182 + i * 15 + f_ * 7, 340 - f_ * 9, 200 + i * 15 + f_ * 7, 352 - f_ * 9, fill=oro if (i + f_) % 3 else (226, 230, 240), outline=(140, 90, 20), w=2)
    else:
        tp.rect(34, 82, 446, 356, fill=(255, 190, 130))
        tp.circle(380, 146, 34, fill=(255, 236, 180))
        tp.poly([(34, 300)] + [(34 + i * 10.3, 276 - 22 * math.sin(i * 0.16 + 0.6)) for i in range(41)] + [(446, 300)], fill=(228, 150, 92))
        tp.poly([(34, 356)] + [(34 + i * 10.3, 312 + 9 * math.sin(i * 0.2 + 2)) for i in range(41)] + [(446, 356)], fill=(204, 124, 72))
        for i in range(5):
            u = (t * 0.55 + i * 0.2) % 1
            x0, y0 = 150 + 190 * u, 130 + i * 36
            p_ = [(x0 + a * 1.7, y0 + 9 * math.sin(a * 0.11 + i)) for a in range(0, 50, 4)]
            cx, cy = p_[-1]
            p_ += [(cx + 15 * math.sin(q) * (1 - q / 9), cy - 15 + 15 * math.cos(q) * (1 - q / 9)) for q in [j * 0.5 for j in range(1, 11)]]
            tp.line([(min(440, a), b) for a, b in p_], 6, WHITE)
        for i in range(6):
            u = (t * 0.7 + i / 6) % 1
            x, y = 130 + 300 * u, 120 + (i * 53) % 170 + 14 * math.sin(u * 9)
            f = P.giro(x, y, 1, t * 200 + i * 60)
            tp.poly(P.suave([f(-9, 0), f(0, -5), f(9, 0), f(0, 5)]), fill=(120, 150, 70))
        s = math.sin(t * 11)
        x, y = 128 + 14 * math.sin(t * 1.3), 344 - 7 * abs(s)
        P.figura(tp, x, y, 0.96, (90, 60, 150), pelo=(50, 34, 28), piel=(222, 170, 130), brazos=(-62, 82 + 8 * s), codos=(0, 8), falda="larga", largo=False, faja=oro, barba=(60, 40, 32), borde=B, paso_=12 * s, gira=1, boca=0.6)
        f = P.giro(x - 4 - 8 * abs(s), y - 216 - 9 * abs(s), 0.82, -14 + 8 * s)
        tp.poly([f(-29, 14), f(-32, -20), f(-16, -4), f(0, -25), f(16, -4), f(32, -20), f(29, 14)], fill=oro, outline=B, w=4)
""",size=70,sfx="chime",tit="El rey que tuvo cantantes propios… y no le alcanzó 👑🎶",alts=("Como correr detrás del viento","Lo tenía todo, hasta coro propio"),
 desc="En Eclesiastés 2:8-11, el rey cuenta que juntó plata, oro, cantores y cantoras y no se negó ningún placer. Su conclusión: todo era vanidad y correr tras el viento.",q="¿Vos para qué tocás?",tags="#biblia #eclesiastes #musica #reflexion #curiosidadesdeguitarra",tt={"x":"sintio","h":"Eclesiastes","p":"plata","c":"cantores","d":"cantoras"})

v(547,"Lo que significa hosanna","verde","pop",
 "¡Hosanna no es lo que pensás! Hoy suena a festejo, pero en hebreo era un pedido: ¡salvanos, por favor! Sale del Salmo ciento dieciocho. Con el tiempo, el ruego se volvió grito de alegría, y con esa palabra y con palmas recibieron a Jesús en Jerusalén. ¿Qué otra palabra cantás sin saber qué significa?",
 ["HOSANNA NO","ES LO QUE","VOS PENSÁS"],"Hoy suena","pensas","¿CÓMO?",
 [(None,81),("hebreo",107),("tiempo",164)],[(None,"señala"),("pensas","susto"),("Hoy suena","explica"),("hebreo","explica"),("palmas","festeja"),("Que otra","señala")],
 [("Hoy suena","Sale","EN HEBREO:","¡SALVANOS!"),("Sale","tiempo","SALMO 118:25,","UN RUEGO"),("tiempo","Que otra","DESPUÉS, GRITO","DE ALEGRÍA")],
 ("Que otra","¿Qué otra palabra","cantás sin saber?"),"der","persiana","hojas","""
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B = (24, 52, 34)
    P.tit(tp, w, "GRITO DE ALEGRÍA" if k else "DOS PALABRAS", AC, m=42)
    if not k:
        tp.rect(28, 82, 452, 360, fill=(226, 244, 224))
        for i in range(7):
            for j in range(4):
                tp.circle(58 + i * 61, 112 + j * 74, 4, fill=(200, 228, 200))
        a = 1 if not TT else P.paso(t, TT, "h", dur=0.4)
        b = 1 if not TT else P.paso(t, TT, "s", dur=0.35)
        P.cartel(tp, 240, 126, 330 + 8 * math.sin(t * 5), 66, "HOSANNA", (44, 150, 84), WHITE, 1.5 * math.sin(t * 2), 50, B)
        for x, y, s, tr, an in ((138, 220, "HOSHÍA", "SALVANOS", 186), (350, 220, "NA", "POR FAVOR", 176)):
            if a > 0.05:
                x0 = 240 + (x - 240) * a
                tp.line([(240 + (x - 240) * 0.3, 160), (240 + (x - 240) * 0.3 + (x0 - 240) * 0.7, 160 + 30 * a)], 7, B)
                P.cartel(tp, x0, 160 + 60 * a, an * a, 56 * a, s if a > 0.6 else " ", WHITE, B, 0, 38, B)
            if b > 0.05:
                tp.poly([(x - 12, 254), (x + 12, 254), (x, 254 + 16 * b)], fill=AC)
                P.cartel(tp, x, 304, an * b, 58 * b, tr if b > 0.6 else " ", (255, 206, 84), B, 0, 34, B)
    else:
        tp.rect(28, 82, 452, 360, fill=(176, 220, 244))
        tp.circle(92, 124, 24, fill=(255, 238, 160))
        tp.rect(28, 160, 452, 320, fill=(232, 204, 158))
        for i in range(11):
            tp.rect(28 + i * 40, 146, 28 + min(424, i * 40 + 24), 164, fill=(232, 204, 158), outline=(170, 130, 88), w=3)
        for j in range(5):
            for i in range(8):
                tp.line([(max(28, 28 + i * 58 + (29 if j % 2 else 0)), 172 + j * 28), (min(452, 50 + i * 58 + (29 if j % 2 else 0)), 172 + j * 28)], 3, (204, 170, 122))
        tp.poly([(178, 322), (178, 226)] + [(240 - 62 * math.cos(a_ * math.pi / 12), 226 - 58 * math.sin(a_ * math.pi / 12)) for a_ in range(13)] + [(302, 322)], fill=(255, 232, 176), outline=(150, 106, 68), w=6)
        tp.rect(28, 318, 452, 360, fill=(214, 172, 118))
        tp.poly([(196, 318), (284, 318), (330, 360), (150, 360)], fill=(176, 60, 70))
        s = math.sin(t * 6)
        for i, (x, ro, pa, pi) in enumerate(((80, (70, 120, 170), (246, 236, 214), (222, 170, 130)), (146, (206, 96, 70), None, (236, 190, 150)), (334, (120, 90, 160), (250, 214, 140), (190, 134, 98)), (400, (70, 150, 120), None, (222, 170, 130)))):
            q = 13 * math.sin(t * 6 + i)
            m = P.figura(tp, x, 354 - 7 * abs(math.sin(t * 6 + i)), 0.8, ro, pelo=((60, 40, 30), (90, 54, 34))[i % 2], piel=pi, brazos=(150 + q, 150 - q), falda="larga", largo=pa is None, panio=pa, faja=(246, 220, 150), boca=0.4 + 0.6 * abs(math.sin(t * 6 + i)), borde=B)
            d = 1 if i % 2 else -1
            f = P.giro(*m[1 if d > 0 else 0], 0.66, d * 10 + q * 0.8)
            tp.line([f(0, 14), f(0, -78)], 5, (90, 120, 50))
            for j in range(7):
                for e in (-1, 1):
                    tp.poly([f(0, -10 - j * 11), f(e * (30 - j * 2.6), -30 - j * 11), f(e * (20 - j * 2), -14 - j * 11)], fill=(84, 168, 74), outline=(44, 104, 48), w=1.5)
        P.cartel(tp, 240, 112, 232, 46, "¡HOSANNA!", WHITE, AC, 1.6 * s, 36, B)
""",size=74,sfx="magia",tit="Hosanna no significa lo que pensás 🌿🎶",alts=("De ruego a grito de alegría","La palabra que cantás sin saber"),
 desc="Hosanna viene del hebreo hoshía na, salvá por favor, y aparece en el Salmo 118:25. Con el tiempo pasó de ruego a aclamación: así recibieron a Jesús en Jerusalén.",q="¿Qué otra palabra cantás sin saber qué significa?",tags="#hosanna #biblia #salmos #musicacristiana #curiosidadesdeguitarra",tt={"x":"tiempo","h":"hebreo","s":"salvanos"})

v(548,"Así desfilaba la banda de la Biblia","turquesa","pop",
 "¡La Biblia cuenta cómo se acomodaba la banda para desfilar! Está en el Salmo sesenta y ocho: adelante iban los cantores, atrás los que tocaban las cuerdas, y en el medio, las chicas con sus panderos. ¡Nada de amontonarse! Cada uno tenía su lugar, hace miles de años. ¿Vos en cuál irías?",
 ["ASÍ DESFILABA","LA BANDA","DE LA BIBLIA"],"Salmo","desfilar","¡EN FILA!",
 [(None,164),("cuerdas",94),("Nada",95)],[(None,"señala"),("desfilar","susto"),("Salmo","explica"),("cuerdas","explica"),("Nada","festeja"),("en cual","señala")],
 [("Salmo","atras","ADELANTE:","LOS CANTORES"),("atras","Nada","ATRÁS: CUERDAS","MEDIO: PANDEROS"),("Nada","en cual","SALMO 68:25,","CADA UNO SU LUGAR")],
 ("en cual","¿En qué lugar","irías vos?"),"izq","barrido","notas","""
    B = (12, 44, 52)
    P.tit(tp, w, "CADA UNO EN SU LUGAR", AC, m=36)
    tp.rect(40, 82, 446, 358, fill=(190, 230, 240))
    tp.circle(404, 118, 22, fill=(255, 236, 150))
    tp.poly([(40, 230)] + [(40 + i * 10.15, 196 - 20 * math.sin(i * 0.17 + 1.2)) for i in range(41)] + [(446, 230)], fill=(196, 206, 150))
    tp.rect(196, 128, 446, 232, fill=(236, 210, 164), outline=(168, 128, 86), w=3)
    for i in range(8):
        tp.rect(196 + i * 32, 114, min(446, 214 + i * 32), 132, fill=(236, 210, 164), outline=(168, 128, 86), w=3)
    tp.poly([(378, 232), (378, 178), (392, 160), (412, 154), (432, 160), (446, 178), (446, 232)], fill=(120, 84, 58), outline=(168, 128, 86), w=4)
    for i in range(12):
        tp.rect(206 + (i * 43) % 160, 146 + (i * 29) % 76, 226 + (i * 43) % 160, 150 + (i * 29) % 76, fill=(212, 178, 130))
    tp.rect(40, 230, 446, 358, fill=(226, 192, 140))
    for i in range(12):
        x = 40 + (i * 37 - t * 34) % 396
        tp.rect(x, 330 + (i * 7) % 20, x + 10, 334 + (i * 7) % 20, fill=(202, 164, 112))
    s = math.sin(t * 7)
    L = [TT[q] - 0.1 if TT else 0 for q in ("b", "c", "a")]
    gr = ((76, 134, "CUERDAS"), (212, 268, "PANDEROS"), (342, 398, "VOCES"))
    cols = ((214, 110, 70), (90, 110, 180), (200, 80, 120), (240, 170, 60), (70, 150, 120), (140, 96, 170))
    for g, (x0, x1, lb) in enumerate(gr):
        dt = t - L[g]
        salto = 16 * abs(math.sin(dt * 7)) if TT and 0 <= dt < 1.4 else 0
        for j, x in enumerate((x0, x1)):
            i = g * 2 + j
            y = 318 - 5 * abs(math.sin(t * 7 + i)) - salto
            q = 10 * math.sin(t * 7 + i)
            pi = ((222, 170, 130), (190, 134, 98), (236, 190, 150))[i % 3]
            br, co = ((36, 30), (-84, -92)) if g == 0 else ((128 + q, 20 + q), (30, 0)) if g == 1 else ((26 + q, 26 - q), (66, 66))
            m = P.figura(tp, x, y, 0.72, cols[i], pelo=((60, 40, 30), (34, 26, 26), (96, 58, 36))[i % 3], piel=pi, brazos=br, codos=co, falda="larga", largo=g == 1, faja=(250, 224, 150), panio=(250, 240, 220) if g != 1 and j else None,
                         barba=(60, 40, 32) if g != 1 and not j else None, boca=0.4 + 0.6 * abs(math.sin(t * 5 + i)) if g == 2 else 0.0, borde=B, paso_=8 * math.sin(t * 7 + i), gira=1)
            if g == 0:
                P.lira(tp, x + 3, y - 84, 0.56, (214, 146, 62), B, 8, t + i)
            if g == 1:
                a, b = m[0]
                f = P.giro(a - 4, b - 10, 1, 14 * math.sin(t * 14 + i))
                tp.circle(a - 4, b - 10, 19, fill=(255, 246, 224), outline=(196, 60, 60), w=6)
                for u in range(6):
                    tp.circle(*f(18 * math.cos(u * 1.047), 18 * math.sin(u * 1.047)), 3.6, fill=(250, 206, 84), outline=B, w=1.5)
        if not TT or dt > 0 or t < TT["h"]:
            on = TT and 0 <= dt < 1.6
            P.cartel(tp, (x0 + x1) / 2, 339, 128, 32, lb, AC if on else (255, 253, 245), WHITE if on else B, 0, 23, B)
    P.notas(tp, t, 330, 430, 151, 107, 3, (200, 60, 90), 0.7)
""",size=72,sfx="magia",tit="Así se acomodaba la banda para desfilar 🥁🎶",alts=("Cantores adelante, cuerdas atrás","El orden de la banda, según un salmo"),
 desc="El Salmo 68:25 describe una procesión: adelante los cantores, detrás los que tocaban instrumentos de cuerda, y en medio las jóvenes con panderos.",q="¿Vos en qué lugar irías?",tags="#biblia #salmos #banda #musica #curiosidadesdeguitarra",tt={"h":"Salmo","a":"cantores","b":"cuerdas","c":"chicas"})

v(549,"El arpa del hombre que más sufrió","azul","lofi",
 "¡Hasta Job, el que más sufrió en la Biblia, tenía su arpa! Perdió a sus hijos, su salud y sus bienes. Y dijo una frase que duele: mi arpa se cambió por luto, y mi flauta, por la voz de los que lloran. A veces, la música también llora. ¿Qué canción te acompañó en un mal momento?",
 ["HASTA JOB","EN SU DOLOR","TENÍA UN ARPA"],"Perdio","arpa","¿UN ARPA?",
 [(None,94),("frase",122),("A veces",159)],[(None,"señala"),("arpa","susto"),("Perdio","explica"),("frase","explica"),("A veces","explica"),("Que cancion","señala")],
 [("Perdio","frase","PERDIÓ HIJOS,","SALUD Y BIENES"),("frase","A veces","JOB 30:31:","MI ARPA ES LUTO"),("A veces","Que cancion","LA MÚSICA TAMBIÉN","SABE LLORAR")],
 ("Que cancion","¿Qué canción te","acompañó a vos?"),"der","fundido","notas","""
    k = P.fase(t, TT, ("x", "x"), 2.6) and 1
    B = (20, 28, 58)
    P.tit(tp, w, "SU ARPA LLORA" if k else "JOB LO PERDIÓ TODO", AC, m=42)
    s = math.sin(t * 1.8)
    if not k:
        tp.rect(28, 82, 452, 360, fill=(244, 214, 176))
        tp.circle(396, 128, 26, fill=(255, 238, 196))
        tp.poly([(28, 262)] + [(28 + i * 10.6, 236 - 16 * math.sin(i * 0.18)) for i in range(41)] + [(452, 262)], fill=(222, 180, 132))
        tp.rect(28, 258, 452, 360, fill=(206, 160, 112))
        P.figura(tp, 124, 350 + 1.5 * s, 1.12, (120, 132, 156), pelo=(120, 116, 116), piel=(222, 170, 130), brazos=(30, 26), codos=(-60, -52), falda="larga", largo=False, faja=(88, 96, 120), barba=(170, 166, 164), boca=-1, borde=B, ojos=t % 3.1 > 0.16)
        P.lira(tp, 220, 306, 0.9, (190, 122, 56), B, 16)
        cosas = [TT[q] for q in ("a", "b", "c")] if TT else [0.3, 0.9, 1.5]
        for i, (x, y) in enumerate(((306, 164), (404, 212), (330, 300))):
            u = (t % 2.6 if not TT else t) - cosas[i]
            if i == 0:
                for d, z, c_ in ((-22, 0.32, (214, 100, 80)), (22, 0.32, (90, 140, 190)), (0, 0.26, (240, 190, 90))):
                    P.figura(tp, x + d, y + 36, z, c_, pelo=(70, 44, 32), piel=(236, 190, 150), falda="corta", largo=False, borde=B)
            elif i == 1:
                P.corazon(tp, x, y, 34, (226, 70, 84))
                tp.line([(x - 26, y), (x - 10, y), (x - 3, y - 15), (x + 5, y + 13), (x + 11, y), (x + 26, y)], 4, WHITE)
            else:
                for d in (0, 1):
                    a, b = x - 24 + d * 56, y + d * 12
                    for q in (-9, 9):
                        tp.line([(a + q, b + 8), (a + q, b + 24)], 5, B)
                    for dx, dy in ((-12, 0), (-4, -8), (6, -8), (13, 0), (4, 6), (-5, 6)):
                        tp.circle(a + dx, b + dy, 10, fill=(250, 248, 240))
                    tp.ellipse(a + 14, b - 13, a + 32, b + 4, fill=(70, 62, 66))
            if u > 0:
                z = 40 * min(1, u / 0.18)
                for d in (-1, 1):
                    tp.line([(x - z, y - d * z), (x + z, y + d * z)], 13, (210, 40, 50))
    else:
        tp.rect(28, 82, 452, 360, fill=(58, 78, 130))
        for i in range(22):
            tp.circle(40 + (i * 97) % 402, 94 + (i * 41) % 116, 1.6 + (i % 3) * 0.7, fill=(214, 224, 250))
        tp.circle(392, 126, 25, fill=(246, 240, 214))
        tp.circle(402, 119, 21, fill=(58, 78, 130))
        tp.rect(28, 306, 452, 360, fill=(40, 56, 100))
        tp.ellipse(56, 318, 272, 350, fill=(96, 146, 214))
        for i in range(3):
            u = (t * 0.6 + i / 3) % 1
            tp.ellipse(164 - 96 * u, 334 - 13 * u, 164 + 96 * u, 334 + 13 * u, outline=(170, 206, 246), w=3)
        P.lira(tp, 164, 208, 2.0, (206, 138, 62), B, -4 + 2 * s, t, (240, 244, 255))
        for i in range(9):
            u = (t * 0.62 + i * 0.37) % 1
            x, y = 126 + (i * 31) % 80, 236 + 94 * u * u
            tp.poly([(x, y - 14), (x + 6, y - 2), (x + 4, y + 5), (x, y + 7), (x - 4, y + 5), (x - 6, y - 2)], fill=(150, 200, 255), outline=B, w=2)
        P.figura(tp, 352, 354 + 2 * s, 1.14, (120, 132, 156), pelo=(120, 116, 116), piel=(222, 170, 130), brazos=(22, 24), codos=(-58, 4), falda="larga", largo=False, faja=(88, 96, 120), barba=(170, 166, 164), boca=-1, borde=B, ojos=False)
        for d in (-1, 1):
            u = (t * 0.5 + (d > 0) * 0.5) % 1
            tp.circle(352 + d * 11, 164 + 34 * u, 4.4 * (1 - u * 0.4), fill=(150, 200, 255), outline=B, w=1.5)
""",size=76,sfx="chime",tit="El arpa del hombre que más sufrió 💧🎶",alts=("Cuando la música también llora","Job tenía un arpa"),
 desc="En Job 30:31, en medio de su dolor, Job dice que su arpa se cambió por luto y su flauta por la voz de los que lloran.",q="¿Qué canción te acompañó en un mal momento?",tags="#biblia #job #musica #consuelo #curiosidadesdeguitarra",tt={"x":"frase","a":"hijos","b":"salud","c":"bienes"})

v(550,"Se mudaron con doscientos cantantes","rojo","folk",
 "¡Se mudaron de país, y se llevaron doscientos cantantes! Cuando el pueblo volvió de Babilonia a Jerusalén, alguien anotó todo: setecientos treinta y seis caballos, doscientas cuarenta y cinco mulas… ¡y doscientos cantores y cantoras! El templo seguía destruido, pero música no iba a faltar. ¿Qué no puede faltar en tu mudanza?",
 ["SE MUDARON","CON DOSCIENTOS","CANTANTES"],"Cuando","cantantes","¡DOSCIENTOS!",
 [(None,154),("caballos",94),("El templo",164)],[(None,"señala"),("cantantes","susto"),("Cuando","explica"),("setecientos","explica"),("cantoras","festeja"),("en tu","señala")],
 [("Cuando","setecientos","DE BABILONIA","A JERUSALÉN"),("setecientos","El templo","CABALLOS, MULAS…","¡Y 200 CANTORES!"),("El templo","Que no","ESDRAS 2:65,","MÚSICA NO FALTÓ")],
 ("Que no","¿Qué no puede","faltar en la tuya?"),"izq","persiana","hojas","""
    B = (62, 24, 26)
    P.tit(tp, w, "LA LISTA DEL VIAJE", AC, m=40)
    tp.rect(40, 210, 446, 358, fill=(250, 214, 160))
    tp.circle(398, 238, 17, fill=(255, 240, 190))
    tp.poly([(40, 330)] + [(40 + i * 10.15, 286 - 15 * math.sin(i * 0.19 + 0.5)) for i in range(41)] + [(446, 330)], fill=(228, 176, 112))
    tp.rect(40, 324, 446, 358, fill=(204, 144, 88))

    def animal(x, y, z, col, camello):
        G = lambda a, b: (x + a * z, y + b * z)
        q = 9 * math.sin(t * 6)
        for a, d in ((-32, 1), (-20, -1), (22, 1), (32, -1)):
            tp.line([G(a, -34), G(a + q * d, 0)], 11 * z, B)
            tp.line([G(a, -34), G(a + q * d, -2)], 6 * z, col)
        lomo = [(-46, -46), (-34, -66), (-20, -70), (-4, -98), (12, -70), (30, -66), (42, -50), (34, -32), (-36, -30)] if camello else [(-46, -48), (-34, -64), (0, -62), (30, -66), (42, -52), (34, -34), (-36, -32)]
        cue = [(32, -46), (50, -58), (56, -96), (66, -106), (86, -98), (84, -88), (70, -86), (62, -50), (44, -36)] if camello else [(28, -48), (48, -92), (60, -100), (82, -78), (76, -68), (62, -74), (46, -42)]
        tp.poly(P.suave([G(*c) for c in cue]), fill=col, outline=B, w=4)
        tp.poly(P.suave([G(*c) for c in lomo]), fill=col, outline=B, w=4)
        for a in ((58, 62) if camello else (54, 64)):
            tp.poly([G(a, -100), G(a + 2, -118), G(a + 8, -98)], fill=col, outline=B, w=2)
        tp.circle(*G(70, -97) if camello else G(66, -85), 2.8, fill=B)
        tp.line([G(-45, -48), G(-55, -30 + q * 0.4)], 5 * z, B)
        tp.poly([G(-22, -72), G(18, -72), G(24, -42), G(-26, -42)], fill=(196, 60, 60), outline=B, w=3)
        tp.line([G(-24, -56), G(21, -56)], 4 * z, (250, 206, 84))
    x = 4 * math.sin(t * 1.2)
    animal(364 + x, 348, 0.8, (222, 166, 104), True)
    animal(262 + x, 350, 0.72, (150, 126, 118), False)
    for i, (a, ro, pi) in enumerate(((86, (90, 130, 180), (222, 170, 130)), (134, (214, 110, 80), (236, 190, 150)), (182, (90, 150, 110), (190, 134, 98)))):
        q = 10 * math.sin(t * 6 + i)
        P.figura(tp, a + x, 354 - 4 * abs(math.sin(t * 6 + i)), 0.62, ro, pelo=((60, 40, 30), (90, 54, 34), (34, 26, 26))[i], piel=pi, brazos=(26 + q, 26 - q), codos=(66, 66), falda="larga", largo=i == 1, faja=(250, 224, 150), panio=(250, 240, 220) if i == 0 else None, barba=(60, 40, 32) if i == 2 else None,
                 boca=0.4 + 0.6 * abs(math.sin(t * 5 + i)), borde=B, paso_=6 * math.sin(t * 6 + i), gira=1)
    P.notas(tp, t, 218, 330, 262, 226, 3, AC, 0.55)
    # la lista
    tp.rect(56, 78, 430, 206, fill=(246, 230, 192), outline=(150, 100, 60), w=4)
    for y in (78, 206):
        tp.rect(46, y - 8, 440, y + 8, fill=(214, 178, 124), outline=(150, 100, 60), w=3, r=8)
    for i, (q, n, s_) in enumerate((("a", "736", "CABALLOS"), ("b", "245", "MULAS"), ("c", "200", "CANTORES"))):
        y = 110 + i * 34
        ve = not TT or t < TT["h"] or t > TT[q] - 0.1
        if ve:
            r_ = 1 + (0.12 * math.exp(-max(0, t - TT[q]) * 4) if TT and t >= TT[q] - 0.1 else 0)
            tp.text(172, y, n, "arialblack", 33 * r_, AC if i == 2 else B, anchor="rm")
            tp.text(190, y, s_, "arialblack", 29 * r_, AC if i == 2 else B, anchor="lm")
        tp.rect(74, y - 10, 94, y + 10, outline=B, w=3, r=3)
        if ve:
            tp.line([(77, y - 1), (83, y + 7), (98, y - 13)], 5, (40, 150, 80))
""",size=70,sfx="boom",tit="Se mudaron con 200 cantantes 🐪🎶",alts=("La lista de mudanza más musical de la Biblia","736 caballos y 200 cantores"),
 desc="Esdras 2 trae la lista de los que volvieron de Babilonia a Jerusalén: 736 caballos, 245 mulas, 435 camellos, 6.720 burros y 200 cantores y cantoras.",q="¿Qué no puede faltar en tu mudanza?",tags="#biblia #esdras #cantantes #musica #curiosidadesdeguitarra",tt={"h":"Cuando","a":"setecientos","b":"doscientas","c":"cantores"})

v(551,"Cantarle al de al lado","violeta","pop",
 "¡En la Biblia no se canta solo para arriba, también para el de al lado! San Pablo escribió: hablen entre ustedes con salmos, himnos y canciones. O sea, cantar juntos servía para darse ánimo y enseñarse cosas. ¡Nadie se quedaba de público! Está en la carta a los Efesios. ¿Vos cantás, o movés los labios?",
 ["CANTAR NO ES","SOLO MIRAR","PARA ARRIBA"],"San Pablo","al lado","¡AL DE AL LADO!",
 [(None,81),("hablen",162),("Nadie",108)],[(None,"señala"),("al lado","susto"),("San Pablo","explica"),("O sea","explica"),("Nadie","festeja"),("Vos cantas","señala")],
 [("San Pablo","O sea","HABLEN CON SALMOS,","HIMNOS Y CANCIONES"),("O sea","Nadie","PARA DARSE ÁNIMO","Y ENSEÑARSE"),("Nadie","Vos cantas","EFESIOS 5:19,","CANTAN TODOS")],
 ("Vos cantas","¿Cantás o movés","los labios?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B = (24, 14, 40)
    P.tit(tp, w, "ENTRE USTEDES" if k else "¿SOLO PARA ARRIBA?", AC, m=44)
    pi = ((236, 190, 150), (190, 134, 98), (222, 170, 130), (120, 80, 56), (246, 206, 170))
    if not k:
        tp.rect(34, 82, 446, 356, fill=(56, 40, 96))
        tp.poly([(196, 82), (284, 82), (338, 340), (142, 340)], fill=(96, 74, 150))
        tp.poly([(220, 82), (260, 82), (294, 340), (186, 340)], fill=(134, 108, 190))
        tp.rect(34, 326, 446, 356, fill=(40, 26, 70))
        s = math.sin(t * 3)
        P.figura(tp, 240, 350, 0.95, (240, 120, 160), pelo=(60, 36, 40), piel=pi[0], brazos=(146 + 7 * s, 146 - 7 * s), falda="larga", faja=(255, 210, 110), boca=0.5 + 0.5 * abs(math.sin(t * 5)), borde=B)
        for i in range(5):
            u = (t * 0.5 + i / 5) % 1
            P.nota(tp, 236 + 54 * math.sin(i * 2.1), 152 - 36 * u, 0.8 * min(1, u * 6, (1 - u) * 6 + 0.12), (255, 226, 130))
        for x in (92, 388):
            P.figura(tp, x, 346, 0.8, (78, 62, 122), pelo=(58, 44, 92), piel=(110, 92, 150), brazos=(14, 14), falda="larga", largo=x < 200, borde=(44, 32, 76), ojos=False)
            tp.text(x, 154, "?", "arialblack", 38 + 3 * math.sin(t * 5 + x), AC)
    else:
        tp.rect(34, 82, 446, 356, fill=(92, 56, 74))
        for i in range(8):
            tp.line([(34 + i * 59, 82), (34 + i * 59, 300)], 3, (106, 66, 84))
        for x in (112, 240, 368):
            tp.line([(x, 82), (x, 104)], 3, (40, 24, 40))
            tp.circle(x, 122, 23 + 2 * math.sin(t * 9 + x), fill=(150, 96, 84))
            tp.poly(P.suave([(x - 17, 112), (x + 17, 112), (x + 10, 124), (x - 10, 124)]), fill=(214, 150, 80), outline=B, w=3)
            tp.poly([(x - 5, 111), (x + 1.6 * math.sin(t * 11 + x), 94), (x + 5, 111)], fill=(255, 226, 120))
        tp.rect(34, 300, 446, 356, fill=(150, 92, 70))
        ps = ((92, 332, 0.74), (166, 312, 0.7), (240, 306, 0.68), (314, 312, 0.7), (388, 332, 0.74))
        ro = ((240, 120, 160), (90, 170, 190), (250, 190, 90), (130, 190, 120), (150, 120, 210))
        tp.ellipse(130, 316, 350, 354, fill=(196, 126, 78), outline=B, w=4)
        for i in (2, 1, 3, 0, 4):
            x, y, z = ps[i]
            q = 8 * math.sin(t * 5 + i)
            P.figura(tp, x, y + 12, z, ro[i], pelo=((60, 36, 40), (40, 28, 30), (230, 230, 236), (28, 22, 26), (110, 60, 40))[i], piel=pi[i], brazos=(28 + q, 28 - q), codos=(62, 62), falda="larga", largo=i in (0, 3), faja=(250, 230, 180), barba=(40, 28, 30) if i == 1 else (230, 230, 236) if i == 2 else None,
                     boca=0.3 + 0.7 * abs(math.sin(t * 5 + i * 1.3)), borde=B, gira=(1, 1, 0, -1, -1)[i])
        for i, (a, b) in enumerate(((0, 1), (1, 3), (3, 4), (4, 2), (2, 0))):
            u = (t * 0.55 + i * 0.2) % 1
            x0, y0, x1, y1 = ps[a][0], ps[a][1] - 126, ps[b][0], ps[b][1] - 126
            P.nota(tp, x0 + (x1 - x0) * u, max(150, y0 + (y1 - y0) * u - 62 * math.sin(math.pi * u)), 0.72 * min(1, u * 7, (1 - u) * 7 + 0.1), ((255, 226, 130), (150, 240, 250), (255, 160, 200))[i % 3])
""",size=74,sfx="magia",tit="Cantar no es solo mirar para arriba 🎶🤝",alts=("También se canta para el de al lado","Una reunión sin público"),
 desc="En Efesios 5:19, San Pablo pide hablarse unos a otros con salmos, himnos y cantos; en Colosenses 3:16 agrega que así también se enseñan y se animan.",q="¿Vos cantás, o movés los labios?",tags="#biblia #efesios #coro #cantarjuntos #curiosidadesdeguitarra",tt={"x":"hablen"})
