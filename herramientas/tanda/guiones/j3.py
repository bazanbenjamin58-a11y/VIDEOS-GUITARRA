v(448,"El baterista de un solo brazo","rojo","rock",
 "¡Perdió un brazo, y siguió siendo baterista! Rick Allen, de Def Leppard, tuvo un accidente en mil novecientos ochenta y cuatro. Armó una batería con pedales: su pie hace lo que hacía el brazo. Volvió… ¡y grabaron su disco más vendido! ¿Cuál es tu excusa para no practicar?",
 ["PERDIÓ UN BRAZO","Y SIGUIÓ SIENDO","BATERISTA"],"Rick","brazo","¡Y SIGUIÓ!",
 [(None,109),("pedales",96),("Volvio",103)],[(None,"señala"),("brazo","susto"),("Rick","explica"),("pedales","explica"),("Volvio","festeja"),("excusa","señala")],
 [("Rick","pedales","RICK ALLEN,","DE DEF LEPPARD"),("pedales","Volvio","EL PIE HACE LO QUE","HACÍA EL BRAZO"),("Volvio","excusa","HYSTERIA: MÁS DE","20 MILLONES")],
 ("excusa","¿Cuál es tu","excusa?"),"izq","persiana","luces","""
    P.tit(tp, w, "BATERÍA CON PEDALES", AC, m=33)
    B, piel = (40, 20, 26), (240, 200, 168)
    tp.rect(44, 82, 450, 362, fill=(66, 38, 72))
    for i, a in enumerate((92, 196, 300, 404)):
        k = 0.4 + 0.4 * math.sin(t * 4 + i * 1.7)
        tp.poly([(a - 10, 82), (a + 10, 82), (a + 44, 250), (a - 44, 250)], fill=P.lerp3((66, 38, 72), ((250, 120, 90), (120, 140, 250))[i % 2], 0.25 + 0.3 * k))
    tp.rect(44, 274, 450, 362, fill=(250, 236, 214))
    tp.line([(44, 274), (450, 274)], 4, B)
    b = t * 3.2
    f = b % 1
    sel = (0, 2, 1, 2)[int(b) % 4]
    g = max(0, 1 - f * 1.8)
    x, y = 247, 150
    tp.rect(x - 27, y + 18, x + 27, y + 84, fill=(36, 36, 48), outline=B, w=4, r=12)
    tp.poly(P.suave([(x - 27, y + 8), (x - 30, y - 20), (x, y - 34), (x + 30, y - 20), (x + 27, y + 10), (x + 16, y - 6), (x - 16, y - 6)]), fill=(120, 74, 40), outline=B, w=3)
    tp.circle(x, y + 1, 20, fill=piel, outline=B, w=3)
    tp.poly([(x - 21, y - 5), (x - 8, y - 20), (x + 14, y - 20), (x + 21, y - 4), (x, y - 9)], fill=(120, 74, 40))
    for d in (-7, 7):
        tp.circle(x + d, y + 2, 2.6, fill=B)
    tp.arc(x, y + 7, 7, 10, 170, 3, B)
    tp.poly([(x + 20, y + 22), (x + 36, y + 28), (x + 34, y + 44), (x + 24, y + 42)], fill=(36, 36, 48), outline=B, w=3)
    for cx, cy, r, an in ((128, 130, 42, -8), (366, 130, 42, 8)):
        z = P.giro(cx, cy, 1, an + 5 * math.sin(t * 9))
        tp.line([(cx, cy), (cx, 270)], 4, (190, 196, 210))
        tp.poly([z(r * math.cos(math.radians(a)), 9 * math.sin(math.radians(a))) for a in range(0, 360, 15)], fill=(250, 206, 90), outline=B, w=3)
    piezas = (("TOM", 180, 196, 30, 24), ("REDOBLANTE", 326, 208, 36, 22), ("PLATO", 366, 130, 0, 0))
    for k, (n, cx, cy, r, h) in enumerate(piezas[:2]):
        e = g if sel == k else 0
        tp.poly([(cx - r, cy), (cx + r, cy), (cx + r - 2, cy + h + 14), (cx - r + 2, cy + h + 14)], fill=(214, 50, 60), outline=B, w=4)
        tp.ellipse(cx - r, cy - 10, cx + r, cy + 10, fill=P.lerp3((244, 240, 232), (255, 226, 90), e), outline=B, w=4)
        if e > 0.1:
            P.rayos(tp, cx, cy, r * 0.6 + 14 * f, r * 0.9 + 22 * f, 9, (255, 226, 90), 0, 4)
    if sel == 2 and g > 0.1:
        P.rayos(tp, 366, 130, 20, 34 + 18 * f, 10, (255, 250, 220), 0, 4)
    tp.circle(247, 236, 43, fill=(214, 50, 60), outline=B, w=5)
    tp.circle(247, 236, 34, fill=(250, 246, 240), outline=B, w=3)
    tp.poly(P.rayo_pts(247, 236, 1.0) if hasattr(P, "rayo_pts") else [(252, 212), (232, 240), (246, 240), (240, 262), (262, 232), (248, 232)], fill=(250, 180, 40), outline=B, w=3)
    m = abs(math.sin(b * math.pi))
    hx, hy = x - 62, 186 - 34 * m
    tp.line([(x - 20, y + 30), (x - 50, y + 44 - 14 * m), (hx + 10, hy - 6)], 15, B)
    tp.line([(x - 20, y + 30), (x - 50, y + 44 - 14 * m), (hx + 10, hy - 6)], 10, piel)
    tp.line([(hx + 14, hy - 10), (hx - 24, hy + 8)], 6, B)
    tp.line([(hx + 14, hy - 10), (hx - 24, hy + 8)], 3, (230, 190, 130))
    for k, px in enumerate((118, 206, 294)):
        an = 6 if sel == k and f < 0.5 else 18
        z = P.giro(px - 26, 346, 1, -an)
        tp.poly([(px - 32, 344), (px + 32, 344), (px + 32, 354), (px - 32, 354)], fill=(70, 70, 86), outline=B, w=3)
        tp.poly([z(0, -12), z(56, -12), z(56, -1), z(0, -1)], fill=(250, 180, 40) if sel == k else (180, 186, 200), outline=B, w=3)
        if sel == k:
            q = P.giro(px - 30, 334, 1, -an)
            tp.poly(P.suave([q(-4, -2), q(-6, -34), q(16, -36), q(30, -20), q(58, -14), q(62, -2)], 4), fill=(230, 60, 70), outline=B, w=4)
            tp.line([q(0, -3), q(60, -3)], 6, WHITE)
            for d in (18, 28):
                tp.line([q(d, -30 + (d - 18)), q(d + 10, -24 + (d - 18))], 3, WHITE)
    tp.rect(344, 296, 440, 350, fill=(36, 36, 48), outline=B, w=4, r=8)
    tp.text(392, 312, "SUENA", "arialblack", 14, (200, 206, 220))
    tp.text(392, 334, ("TOM", "CAJA", "PLATO")[sel], "arialblack", 19, (255, 206, 80))
""",size=62,sfx="boom",tit="Perdió un brazo y siguió siendo baterista 🥁💪",alts=("La batería que se toca con los pies","De un accidente al disco más vendido"),
 desc="Rick Allen, baterista de Def Leppard, perdió el brazo izquierdo en un accidente el 31 de diciembre de 1984. Con una batería electrónica a medida, su pie izquierdo reemplaza al brazo. Volvió a tocar en 1986 y grabó Hysteria, que vendió más de 20 millones de copias.",q="¿Cuál es tu excusa para no practicar?",tags="#defleppard #rickallen #bateria #motivacion #curiosidadesdeguitarra")

v(449,"El que compone con la mirada","cian","blues",
 "¡Compone música moviendo solamente los ojos! Jason Becker era uno de los guitarristas más rápidos del mundo. A los veinte años, una enfermedad, la ELA, lo dejó sin poder moverse ni hablar. Su papá inventó un tablero para leerle la mirada… ¡y sigue haciendo discos! ¿Conocías su historia?",
 ["COMPONE MÚSICA","MOVIENDO SOLO","LOS OJOS"],"Jason","ojos","¡CON LOS OJOS!",
 [(None,113),("enfermedad",101),("tablero",87)],[(None,"señala"),("ojos","susto"),("Jason","explica"),("enfermedad","explica"),("discos","festeja"),("Conocias","señala")],
 [("Jason","enfermedad","JASON BECKER,","GUITARRISTA VIRTUOSO"),("enfermedad","tablero","ELA: NO PUEDE","MOVERSE NI HABLAR"),("tablero","Conocias","SU PAPÁ INVENTÓ","UN TABLERO")],
 ("Conocias","¿Conocías","su historia?"),"der","circulo","luces","""
    P.tit(tp, w, "NOTA POR NOTA", AC, m=41)
    B = (10, 14, 24)
    celdas = ("DO", "RE", "MI", "FA", "SOL", "LA")
    orden = (4, 1, 5, 2, 0, 3)
    s = int(t / 0.75)
    f = (t / 0.75) % 1
    sel, ant = orden[s % 6], orden[(s - 1) % 6]
    pos = lambda k: (112 + (k % 3) * 128, 218 + (k // 3) * 58)
    e = smooth(min(1, f / 0.35))
    p0, p1 = pos(ant), pos(sel)
    mx, my = p0[0] + (p1[0] - p0[0]) * e, p0[1] + (p1[1] - p0[1]) * e
    tp.rect(34, 82, 446, 180, fill=(26, 40, 66), outline=(60, 110, 160), w=3, r=14)
    par = max(0, 1 - abs((t % 2.7) - 2.5) / 0.1)
    for x in (156, 324):
        ap = 34 * (1 - 0.92 * par)
        pts = [(x - 56 + i * 11.2, 131 - ap * math.sin(math.pi * i / 10)) for i in range(11)] + [(x + 56 - i * 11.2, 131 + ap * math.sin(math.pi * i / 10)) for i in range(1, 10)]
        tp.poly(pts, fill=WHITE, outline=B, w=5)
        if par < 0.5:
            dx, dy = (mx - 240) * 0.17, 3 + (my - 218) * 0.13
            tp.circle(x + dx, 131 + dy, 19, fill=(60, 140, 200), outline=B, w=3)
            tp.circle(x + dx, 131 + dy, 9, fill=B)
            tp.circle(x + dx + 6, 125 + dy, 4, fill=WHITE)
        tp.line([(x - 54, 92 + 4 * par), (x + 46 if x < 240 else x + 54, 88 + 4 * par)] if x > 240 else [(x - 54, 88 + 4 * par), (x + 54, 92 + 4 * par)], 9, (150, 104, 60))
    for k in range(6):
        x, y = pos(k)
        on = k == sel and f > 0.35
        tp.rect(x - 58, y - 25, x + 58, y + 25, fill=AC if on else (222, 236, 246), outline=B, w=4, r=9)
        tp.text(x, y, celdas[k], "arialblack", 25, B if on else (40, 66, 100))
    tp.circle(mx, my + 18, 5, fill=(255, 90, 90))
    tp.circle(mx, my + 18, 11 + 2 * math.sin(t * 8), outline=(255, 90, 90), w=3)
    tp.rect(34, 312, 446, 360, fill=(250, 248, 240), outline=B, w=4, r=8)
    for i in range(5):
        tp.line([(44, 322 + i * 7), (436, 322 + i * 7)], 1.6, (150, 160, 176))
    n = min(9, s % 11)
    for i in range(n):
        k = orden[(s - n + i + 1) % 6] if i < n - 1 or f > 0.4 else None
        if k is None:
            continue
        x, y = 66 + i * 42, 352 - k * 4.6
        tp.ellipse(x - 7, y - 5, x + 7, y + 5, fill=B)
        tp.line([(x + 6, y), (x + 6, y - 22)], 3, B)
""",size=66,sfx="magia",tit="Compone música moviendo solo los ojos 👁️🎶",alts=("El guitarrista que nunca dejó de componer","El tablero que inventó su papá"),
 desc="A Jason Becker le diagnosticaron ELA en 1990, a los 20 años, cuando tocaba en la banda de David Lee Roth. No puede moverse ni hablar, pero se comunica con un sistema de miradas que inventó su papá, Gary, y sigue componiendo.",q="¿Conocías su historia?",tags="#jasonbecker #ela #guitarrista #motivacion #curiosidadesdeguitarra")

v(450,"El guitarrista que tocó con los pies para el Papa","azul","folk",
 "¡Nació sin brazos, y tocó la guitarra para el Papa… con los pies! Tony Meléndez, de Nicaragua, cantó en Los Ángeles en mil novecientos ochenta y siete. Cuando terminó, Juan Pablo Segundo bajó del escenario para abrazarlo… ¡y darle un beso! ¿A vos qué te cuesta más?",
 ["TOCÓ PARA","EL PAPA…","¡CON LOS PIES!"],"Tony","pies","¡CON LOS PIES!",
 [(None,81),("Angeles",103),("bajo",84)],[(None,"señala"),("pies","susto"),("Tony","explica"),("Angeles","explica"),("abrazarlo","festeja"),("A vos","señala")],
 [("Tony","Angeles","TONY MELÉNDEZ,","DE NICARAGUA"),("Angeles","Cuando","15 DE SEPTIEMBRE","DE 1987"),("Cuando","A vos","EL PAPA BAJÓ","A ABRAZARLO")],
 ("A vos","¿A vos qué te","cuesta más?"),"izq","fundido","notas","""
    P.tit(tp, w, "DEDOS DE LOS PIES", AC, m=39)
    B, piel = (30, 36, 60), (214, 160, 118)
    tp.rect(28, 80, 452, 362, fill=(255, 238, 200))
    P.rayos(tp, 150, 168, 74, 130 if False else 96, 14, (255, 250, 230), t * 0.3, 14)
    tp.rect(28, 312, 452, 362, fill=(206, 160, 110))
    tp.line([(28, 312), (452, 312)], 4, B)
    x, y = 120, 148 + 1.6 * math.sin(t * 3)
    tp.rect(x - 34, 276, x + 30, 292, fill=(120, 76, 44), outline=B, w=4, r=4)
    for d in (-28, 24):
        tp.line([(x + d, 292), (x + d * 1.15, 344)], 7, B)
    tp.line([(x - 34, 278), (x - 40, 208)], 7, B)
    m = [6 * math.sin(t * 9 + k * 1.6) for k in (0, 1)]
    guitar(tp, 236, 322, 0.36, 90, "acustica")
    for k, (hx, tono) in enumerate(((286 + m[0], (46, 60, 110)), (228 + m[1] * 0.6, (58, 74, 130)))):
        L = [(x + 4, 262), (x + 76, 232 + 10 * k), (hx - 20, 296)]
        tp.line(L, 31, B)
        tp.line(L, 23, tono)
        z = P.giro(hx - 18, 298, 1, 22)
        tp.poly(P.suave([z(-10, -10), z(20, -9), z(42, 2), z(40, 13), z(-8, 13)], 4), fill=piel, outline=B, w=3)
        for j in range(4):
            tp.circle(*z(38 - j * 3 + 2, 14 - j * 6), 4.4, fill=piel, outline=B, w=2)
    tp.poly(P.suave([(x - 31, 200), (x - 26, 178), (x, 170), (x + 26, 178), (x + 31, 200), (x + 26, 276), (x - 28, 276)], 6), fill=(60, 140, 200), outline=B, w=4)
    tp.poly([(x - 10, 172), (x + 10, 172), (x, 192)], fill=piel)
    tp.circle(x, y, 27, fill=piel, outline=B, w=4)
    tp.poly(P.suave([(x - 28, y + 2), (x - 26, y - 22), (x, y - 32), (x + 27, y - 20), (x + 28, y + 2), (x + 18, y - 12), (x - 16, y - 12)]), fill=(40, 30, 28), outline=B, w=2)
    tp.line([(x - 9, y + 11), (x + 9, y + 11)], 5, (40, 30, 28))
    for d in (-9, 9):
        tp.arc(x + d, y + 2, 5, 200, 340, 3, B)
    tp.ellipse(x - 7, y + 14, x + 7, y + 17 + 6 * abs(math.sin(t * 6)), fill=(150, 40, 50))
    P.notas(tp, t, 200, 300, 236, 104, 4, (30, 100, 210), 0.8)
    q = P.ida_vuelta(t + 0.8, 0.9, 0.8)
    xp = 424 - 12 * smooth(q)
    yb = 352 - 3 * abs(math.sin(t * 5))
    B2 = (120, 124, 146)
    tp.poly(P.suave([(xp - 16, yb - 96), (xp + 16, yb - 96), (xp + 27, yb), (xp - 27, yb)], 3), fill=WHITE, outline=B, w=4)
    for d in (-1, 1):
        L = [(xp + d * 13, yb - 88), (xp + d * 34, yb - 92 - 10 * q), (xp + d * 40 - (6 if d > 0 else 0), yb - 120 - 8 * q)]
        L = [(min(446, a), b) for a, b in L]
        tp.line(L, 17, B)
        tp.line(L, 11, WHITE)
        tp.circle(min(442, L[2][0]), L[2][1], 7, fill=(244, 208, 180), outline=B, w=2)
    tp.circle(xp, yb - 114, 18, fill=(244, 208, 180), outline=B, w=3)
    tp.poly([(xp - 17, yb - 119)] + [(xp + 17 * math.cos(math.radians(a)), yb - 120 + 13 * math.sin(math.radians(a))) for a in range(190, 351, 16)] + [(xp + 17, yb - 119)], fill=WHITE, outline=B, w=3)
    for d in (-6, 6):
        tp.circle(xp + d, yb - 112, 2.2, fill=B)
    tp.arc(xp, yb - 108, 6, 15, 165, 3, B)
    tp.line([(xp, yb - 92), (xp, yb - 66)], 3, (230, 180, 60))
    tp.line([(xp - 6, yb - 74), (xp + 6, yb - 74)], 3, (230, 180, 60))
""",size=66,sfx="magia",tit="Tocó la guitarra con los pies… ¡para el Papa! 🎸🙏",alts=("El abrazo que dio la vuelta al mundo","Nació sin brazos y nunca paró de tocar"),
 desc="Tony Meléndez nació en Nicaragua sin brazos y aprendió a tocar la guitarra con los pies. El 15 de septiembre de 1987 cantó en Los Ángeles frente a Juan Pablo II, que bajó del escenario para abrazarlo y besarlo.",q="¿A vos qué es lo que más te cuesta en la guitarra?",tags="#tonymelendez #juanpabloii #fe #guitarra #curiosidadesdeguitarra")

v(451,"La percusionista que escucha con los pies","verde","folk",
 "¡No escucha, y es una de las mejores percusionistas del mundo! Evelyn Glennie perdió la audición a los doce años. Toca descalza, para sentir las vibraciones en los pies. En la academia de Londres primero la rechazaron… ¡y terminó ganando un Grammy! ¿Probaste sentir así tu guitarra?",
 ["NO ESCUCHA, Y","ES LA MEJOR EN","PERCUSIÓN"],"Evelyn","escucha","¡NO ESCUCHA!",
 [(None,91),("descalza",121),("Londres",107)],[(None,"señala"),("escucha","susto"),("Evelyn","explica"),("descalza","explica"),("Grammy","festeja"),("Probaste","señala")],
 [("Evelyn","descalza","EVELYN GLENNIE,","ESCOCESA"),("descalza","Londres","TOCA DESCALZA PARA","SENTIR EL SONIDO"),("Londres","Probaste","LA RECHAZARON…","¡Y GANÓ UN GRAMMY!")],
 ("Probaste","¿Probaste","sentirla así?"),"der","barrido","luces","""
    P.tit(tp, w, "OÍDOS EN LOS PIES", AC, m=39)
    B, piel = (30, 44, 40), (246, 212, 184)
    tp.rect(28, 80, 452, 362, fill=(226, 244, 226))
    tp.rect(28, 330, 452, 362, fill=(190, 140, 90))
    tp.line([(28, 330), (452, 330)], 4, B)
    b = t * 4.4
    f = b % 1
    s = int(b)
    nota = (0, 3, 5, 2, 7, 4, 6, 1)[s % 8]
    x = 240 + 10 * math.sin(t * 2.2)
    for d in (-1, 1):
        L = [(x + d * 9, 252), (x + d * 15, 292), (x + d * 13, 322)]
        tp.line(L, 17, B)
        tp.line(L, 11, (70, 60, 110))
        tp.ellipse(x + d * 16 - 14, 317, x + d * 16 + 14, 331, fill=piel, outline=B, w=3)
        for j in range(4):
            tp.circle(x + d * 16 - 8 + j * 5.4, 330, 3, fill=piel, outline=B, w=1.6)
    for j in range(4):
        u = (t * 1.3 + j / 4) % 1
        c = P.lerp3((250, 150, 40), (190, 140, 90), u)
        for d in (-1, 1):
            tp.arc(x, 346, 40 + 130 * u, 176 if d < 0 else -4, 184 if d < 0 else 4, 5, c)
    for j in range(5):
        u = (t * 0.9 + j / 5) % 1
        y = 322 - 170 * u
        r = 26 + 12 * math.sin(u * math.pi)
        tp.arc(x, y, r, 200, 340, 4, P.lerp3((250, 150, 40), (226, 244, 226), 0.15 + 0.75 * u))
    tp.poly(P.suave([(x - 24, 172), (x + 24, 172), (x + 32, 262), (x - 32, 262)], 4), fill=(70, 60, 110), outline=B, w=4)
    y = 136 + 2 * math.sin(t * 4)
    tp.poly(P.suave([(x - 27, y + 34), (x - 34, y - 4), (x - 20, y - 30), (x + 20, y - 30), (x + 34, y - 4), (x + 27, y + 34), (x, y + 24)]), fill=(196, 120, 60), outline=B, w=4)
    tp.circle(x, y, 23, fill=piel, outline=B, w=3)
    tp.poly(P.suave([(x - 23, y - 2), (x - 14, y - 22), (x + 14, y - 22), (x + 23, y - 2), (x, y - 12)]), fill=(196, 120, 60))
    for d in (-8, 8):
        tp.arc(x + d, y + 3, 5, 20, 160, 3, B)
    tp.arc(x, y + 9, 7, 15, 165, 3, (200, 60, 70))
    for i in range(8):
        bx = 74 + i * 47.4
        h = 60 - i * 4
        on = i == nota and f < 0.7
        dy = 4 * math.sin(t * 60) * (1 - f) if on else 0
        c = P.lerp3((176, 96, 50), (255, 206, 80), (1 - f) if on else 0)
        tp.rect(bx - 20, 244 + i * 2 + dy, bx + 20, 244 + i * 2 + 20 + dy, fill=c, outline=B, w=3, r=4)
        tp.rect(bx - 9, 268 + i * 2, bx + 9, 268 + i * 2 + h * 0.62, fill=(220, 224, 232), outline=B, w=3, r=5)
        if on:
            P.nota(tp, bx, 232 - 50 * f, 0.9 * (1 - f * 0.5), (240, 120, 30))
    tp.line([(46, 262), (434, 276)], 5, B)
    for i, d in enumerate((-1, 1)):
        act = (s + i) % 2 == 0
        tx = 74 + (nota if act else (0, 3, 5, 2, 7, 4, 6, 1)[(s + 1) % 8]) * 47.4
        ty = 240 - (0 if act and f < 0.25 else 34)
        sh = (x + d * 22, 186)
        ha = (sh[0] + (tx - sh[0]) * 0.55, ty - 34)
        tp.line([sh, (sh[0] + d * 14, 214), ha], 14, B)
        tp.line([sh, (sh[0] + d * 14, 214), ha], 9, piel)
        tp.line([ha, (tx, ty)], 5, B)
        tp.circle(tx, ty, 9, fill=(226, 60, 70), outline=B, w=3)
        tp.circle(*ha, 7, fill=piel, outline=B, w=2)
""",size=66,sfx="magia",tit="No escucha y es una de las mejores del mundo 🥁🦶",alts=("Los oídos en los pies","La rechazaron por ser sorda y ganó un Grammy"),
 desc="La escocesa Evelyn Glennie es sorda profunda desde los 12 años y toca descalza para sentir las vibraciones. La Royal Academy de Londres primero la rechazó. Fue la primera percusionista solista de tiempo completo y ganó premios Grammy.",q="¿Probaste tocar sintiendo la vibración, con los ojos cerrados?",tags="#evelynglennie #percusion #marimba #motivacion #curiosidadesdeguitarra")

v(452,"El médico que hacía tapping en 1965","oro","blues",
 "¡Un médico italiano hacía tapping antes que Van Halen! Vittorio Camardese tocaba por gusto. En mil novecientos sesenta y cinco mostró su truco en la televisión: golpeaba con las dos manos, ¡como un piano! Casi nadie se acordaba… hasta que el video apareció en internet. ¿Vos hacés tapping?",
 ["HACÍA TAPPING","TRECE AÑOS","ANTES QUE EDDIE"],"Vittorio","medico","¡UN MÉDICO!",
 [(None,120),("television",104),("internet",141)],[(None,"señala"),("medico","susto"),("Vittorio","explica"),("television","festeja"),("internet","explica"),("Vos","señala")],
 [("Vittorio","television","VITTORIO CAMARDESE,","MÉDICO EN ROMA"),("television","Casi","A DOS MANOS,","COMO UN PIANO"),("Casi","Vos","EL VIDEO REAPARECIÓ","EN INTERNET")],
 ("Vos","¿Vos hacés","tapping?"),"izq","persiana","notas","""
    P.tit(tp, w, "TAPPING EN BLANCO Y NEGRO", AC, m=29)
    B = (18, 14, 12)
    tp.line([(200, 104), (150, 76)], 5, (200, 204, 214))
    tp.line([(240, 104), (296, 74)], 5, (200, 204, 214))
    for x, y in ((150, 76), (296, 74)):
        tp.circle(x, y, 5, fill=(200, 204, 214))
    tp.rect(40, 100, 440, 344, fill=(146, 92, 48), outline=B, w=6, r=16)
    for i in range(6):
        tp.line([(52, 116 + i * 40), (428, 122 + i * 40)], 2, (124, 74, 36))
    for x in (90, 390):
        tp.line([(x, 344), (x + (8 if x > 200 else -8), 362)], 11, B)
    tp.rect(58, 116, 356, 328, fill=(206, 210, 214), outline=B, w=6, r=26)
    tp.rect(72, 194, 342, 268, fill=(70, 70, 76))
    for i in range(6):
        x = 88 + i * 46
        tp.line([(x, 194), (x, 268)], 5, (170, 172, 180))
    for x in (111, 203, 295):
        tp.circle(x, 231, 6, fill=(190, 192, 200))
    b = t * 5.2
    f = b % 1
    s = int(b)
    izq = ((108, 1), (156, 3), (108, 2), (200, 4))[(s // 2) % 4]
    der = ((250, 4), (296, 2), (330, 1), (270, 3))[(s // 2) % 4]
    for i in range(6):
        y = 201 + i * 12
        v_ = 2.4 * math.sin(t * 80 + i) * (1 - f) if i in (izq[1], der[1]) else 0
        tp.line([(72, y), (150, y + v_), (260, y - v_), (342, y)], 2 + i * 0.35, (236, 238, 242))
    for k, (cx, cu) in enumerate((izq, der)):
        act = s % 2 == k
        y = 201 + cu * 12
        up = 0 if act and f < 0.6 else 22
        d = -1 if k == 0 else 1
        col, sh = (232, 232, 234), (150, 152, 160)
        base = (cx + d * 6, 318) if k == 0 else (cx + d * 4, 126)
        if k == 0:
            tp.poly([(cx - 40, 326), (cx + 34, 326), (cx + 30, 292), (cx - 34, 292)], fill=col, outline=B, w=4)
            for j in range(4):
                fx = cx - 27 + j * 18
                ty = (y + up * 0.7) if j == 1 else 280
                tp.line([(fx, 300), (fx, ty)], 17, B)
                tp.line([(fx, 300), (fx, ty)], 11, col)
        else:
            tp.poly([(max(80, cx - 34), 119), (min(334, cx + 40), 119), (min(334, cx + 34), 156), (max(80, cx - 30), 156)], fill=col, outline=B, w=4)
            for j in range(4):
                fx = min(326, cx - 24 + j * 17)
                ty = (y - up * 0.7) if j == 2 else 176
                tp.line([(fx, 148), (fx, ty)], 17, B)
                tp.line([(fx, 148), (fx, ty)], 11, col)
        if act and f < 0.6:
            tp.circle(cx + (-9 if k == 0 else 10), y, 10 + 26 * f, outline=(255, 255, 255), w=4)
    y = 124 + (t * 70) % 200
    tp.line([(64, y), (350, y)], 3, (176, 180, 186))
    tp.circle(398, 150, 21, fill=(220, 190, 130), outline=B, w=4)
    tp.line([(398, 150), (398 + 15 * math.cos(-0.8), 150 + 15 * math.sin(-0.8))], 5, B)
    tp.circle(398, 206, 15, fill=(220, 190, 130), outline=B, w=4)
    tp.line([(398, 206), (398, 195)], 4, B)
    for i in range(6):
        tp.line([(378, 244 + i * 11), (418, 244 + i * 11)], 4, B)
    tp.rect(372, 308, 426, 330, fill=(255, 206, 80), outline=B, w=3, r=4)
    tp.text(399, 319, "1965", "arialblack", 16, B)
""",size=62,sfx="magia",tit="Un médico hacía tapping 13 años antes que Van Halen 🩺🎸",alts=("El tapping que nadie recordaba","A dos manos, en blanco y negro"),
 desc="Vittorio Camardese era médico en Roma y tocaba por gusto. En 1965, en el programa Chitarra, amore mio, de la RAI, mostró cómo tocaba golpeando las cuerdas con las dos manos. El primer disco de Van Halen salió en 1978.",q="¿Vos hacés tapping?",tags="#tapping #vittoriocamardese #vanhalen #guitarra #curiosidadesdeguitarra")

v(453,"El zumbido que quedó en el disco","turquesa","rock",
 "¡Este ruido fue un accidente, y quedó en el disco! En octubre de mil novecientos sesenta y cuatro, John Lennon apoyó la guitarra contra el amplificador… ¡y empezó a zumbar! Les encantó, lo repitieron a propósito, y así arranca I Feel Fine, de los Beatles. ¿La tuya se acopla?",
 ["EL ACCIDENTE","QUE QUEDÓ EN","UN NÚMERO UNO"],"octubre","accidente","¡ZUUUMB!",
 [(None,87),("encanto",117),("arranca",83)],[(None,"señala"),("accidente","susto"),("octubre","explica"),("encanto","festeja"),("arranca","explica"),("La tuya","señala")],
 [("octubre","encanto","LENNON APOYÓ","LA GUITARRA"),("encanto","arranca","LO REPITIERON","A PROPÓSITO"),("arranca","La tuya","I FEEL FINE,","AÑO 1964")],
 ("La tuya","¿La tuya","se acopla?"),"der","circulo","notas","""
    P.tit(tp, w, "¡UUUOOONNNG!", AC, m=41)
    B = (22, 40, 48)
    tp.rect(44, 82, 450, 362, fill=(236, 222, 200))
    for i in range(7):
        tp.line([(44 + i * 58, 82), (44 + i * 58, 316)], 2, (220, 202, 176))
    tp.rect(44, 314, 450, 362, fill=(176, 120, 76))
    tp.line([(44, 314), (450, 314)], 4, B)
    c = t % 4.2
    k = min(1, c / 2.6)
    v_ = 1.6 * k * math.sin(t * 70)
    tp.rect(232, 158, 420, 336, fill=(60, 54, 62), outline=B, w=6, r=10)
    tp.rect(232, 158, 420, 190, fill=(222, 190, 130), outline=B, w=5, r=8)
    for i in range(5):
        tp.circle(258 + i * 26, 174, 8, fill=(40, 40, 50), outline=B, w=2)
        tp.line([(258 + i * 26, 174), (258 + i * 26 + 5, 168)], 2.4, WHITE)
    tp.circle(400, 174, 6, fill=P.lerp3((120, 30, 30), (255, 70, 60), 0.5 + 0.5 * k))
    tp.rect(246, 200, 406, 326, fill=(150, 110, 76), outline=B, w=4, r=6)
    for i in range(12):
        tp.line([(250 + i * 13.4, 204), (250 + i * 13.4, 322)], 2, (126, 88, 58))
    for cx in (288, 364):
        r = 32 + 4 * k * math.sin(t * 40)
        tp.circle(cx, 262, r, outline=(110, 76, 50), w=5)
        tp.circle(cx, 262, 11, fill=(110, 76, 50))
    guitar(tp, 150 + v_, 288, 0.46, 24, "acustica")
    for j in range(6):
        u = (t * 1.2 + j / 6) % 1
        if u > k * 1.05:
            continue
        a = P.lerp3((222, 60, 60), (236, 222, 200), 1 - k * (1 - u))
        tp.arc(232, 262, 10 + 34 * u, 150, 210, 5 * k + 1, a)
    m = 14 * k
    pts = [(56 + i * 9.6, 122 + (4 + m) * math.sin(i * 0.9 - t * 16) * (0.25 + 0.75 * i / 40)) for i in range(41)]
    tp.line(pts, 6, AC)
    tp.circle(196, 212, 4, fill=B) if False else None
    for j in range(3):
        q = t * 2.4 + j * 2.094
        x, y = 226 + 34 * math.cos(q), 228 + 18 * math.sin(q)
    P.rayos(tp, 146 + v_, 292, 66, 66 + 20 * k, 12, (222, 60, 60), t * 0.5, 5) if k > 0.35 else None
""",size=66,sfx="boom",tit="El accidente que quedó en un número uno de los Beatles 🎸⚡",alts=("El zumbido más famoso del rock","Apoyó la guitarra… y nació una intro"),
 desc="El 18 de octubre de 1964, John Lennon apoyó su Gibson contra un amplificador y empezó a acoplarse. El sonido les gustó tanto que lo repitieron a propósito para la intro de I Feel Fine, uno de los primeros acoples grabados adrede en el pop.",q="¿A tu guitarra también le pasa?",tags="#thebeatles #johnlennon #feedback #guitarra #curiosidadesdeguitarra")

v(454,"Las mujeres que hacían las Gibson","naranja","lofi",
 "¡Estas guitarras famosas las hicieron mujeres, y casi nadie lo supo! En la Segunda Guerra Mundial, los hombres de Gibson fueron al frente. Más de doscientas mujeres tomaron su lugar, en Kalamazoo. La historia se conoció recién en dos mil trece, ¡gracias a un libro! ¿Te gustaría tener una?",
 ["GUITARRAS QUE","HICIERON MUJERES","EN PLENA GUERRA"],"Segunda","mujeres","¡MUJERES!",
 [(None,158),("doscientas",80),("libro",88)],[(None,"señala"),("mujeres","susto"),("Segunda","explica"),("doscientas","festeja"),("libro","explica"),("Te gustaria","señala")],
 [("Segunda","doscientas","LOS HOMBRES SE","FUERON AL FRENTE"),("doscientas","historia se","MÁS DE 200 MUJERES,","EN KALAMAZOO"),("historia se","Te gustaria","SE SUPO EN 2013,","POR UN LIBRO")],
 ("Te gustaria","¿Te gustaría","tener una?"),"izq","barrido","luces","""
    P.tit(tp, w, "TALLER EN MARCHA", AC, m=39)
    B = (54, 32, 22)
    tp.rect(28, 80, 452, 362, fill=(246, 222, 184))
    for i in range(3):
        x = 48 + i * 138
        tp.rect(x, 90, x + 108, 156, fill=(190, 226, 240), outline=B, w=5)
        tp.line([(x + 54, 90), (x + 54, 156)], 4, B)
        tp.line([(x, 123), (x + 108, 123)], 4, B)
    tp.rect(28, 306, 452, 324, fill=(120, 124, 140), outline=B, w=4)
    s = (t * 46) % 150
    for i in range(12):
        x = 28 + (i * 38 + t * 46) % 456 - 14
        if 40 < x < 440:
            tp.circle(x, 336, 9, fill=(170, 176, 190), outline=B, w=3)
            tp.line([(x, 336), (x + 7 * math.cos(t * 5), 336 + 7 * math.sin(t * 5))], 3, B)
    tp.rect(28, 346, 452, 362, fill=(176, 130, 90))
    for k, (x, ro, pa, pl) in enumerate(((94, (60, 110, 190), (220, 50, 60), (90, 50, 30)), (240, (90, 150, 100), (250, 190, 60), (40, 28, 26)), (386, (200, 90, 70), (70, 130, 210), (190, 130, 60)))):
        y = 182 + 2 * math.sin(t * 5 + k)
        tp.rect(x - 30, y + 24, x + 30, 306, fill=ro, outline=B, w=4, r=12)
        tp.rect(x - 18, y + 46, x + 18, 306, fill=(250, 244, 230), outline=B, w=3)
        tp.poly(P.suave([(x - 24, y + 12), (x - 28, y - 14), (x, y - 28), (x + 28, y - 14), (x + 24, y + 12)]), fill=pl, outline=B, w=3)
        tp.circle(x, y, 22, fill=((246, 212, 184), (130, 86, 60), (240, 200, 168))[k], outline=B, w=3)
        tp.poly(P.suave([(x - 24, y - 4), (x - 14, y - 26), (x + 14, y - 26), (x + 24, y - 4), (x, y - 13)]), fill=pa, outline=B, w=3)
        for d in (-1, 1):
            tp.poly([(x, y - 26), (x + d * 13, y - 36), (x + d * 11, y - 22)], fill=pa, outline=B, w=2)
        for d in (-7, 7):
            tp.circle(x + d, y + 3, 2.6, fill=B)
        tp.arc(x, y + 8, 6, 15, 165, 3, (190, 50, 60))
        m = 9 * math.sin(t * 12 + k * 2)
        for d in (-1, 1):
            L = [(x + d * 25, y + 36), (x + d * 36, y + 62), (x + d * 15 + (m if d > 0 else 0), y + 84)]
            tp.line(L, 13, B)
            tp.line(L, 8, ((246, 212, 184), (130, 86, 60), (240, 200, 168))[k])
    for i in range(-1, 4):
        x = i * 150 + s - 30
        if not 66 < x < 414:
            continue
        et = 0 if x < 170 else 1 if x < 316 else 2
        y = 284
        z = lambda a, b: (x + a, y + b)
        col = ((230, 190, 130), (222, 160, 90), (196, 100, 40))[et]
        cuerpo = P.suave([z(-44, 0), z(-34, -19), z(-14, -16), z(2, -15), z(16, 0), z(2, 15), z(-14, 16), z(-34, 19)])
        if et:
            tp.line([z(10, 0), z(62 if x + 62 < 446 else 446 - x, 0)], 9, B)
            tp.line([z(10, 0), z(60 if x + 60 < 446 else 444 - x, 0)], 5, (120, 72, 40))
        tp.poly(cuerpo, fill=col, outline=B, w=4)
        tp.circle(*z(-8, 0), 6, fill=B)
        if et == 2:
            tp.line([z(-30, 0), z(56 if x + 56 < 446 else 444 - x, 0)], 2, WHITE)
            P.rayos(tp, x - 26, y - 14, 5, 13, 6, WHITE, t * 3, 3)
""",size=60,sfx="boom",tit="Las guitarras que hicieron mujeres en plena guerra 🛠️🎸",alts=("Las chicas de Kalamazoo","El secreto de las Gibson de guerra"),
 desc="Entre 1942 y 1946, más de 200 mujeres trabajaron en la fábrica de Gibson en Kalamazoo, Michigan, mientras los hombres estaban en la guerra. Sus guitarras son de las más buscadas. La historia salió a la luz con el libro Kalamazoo Gals, de John Thomas, en 2013.",q="¿Te gustaría tener una?",tags="#gibson #kalamazoogals #historia #guitarra #curiosidadesdeguitarra")

v(455,"La guitarra que nadie encontró","violeta","lofi",
 "¡Hay una guitarra famosa que nadie pudo encontrar! En mil novecientos cincuenta y siete, Gibson registró tres modelos futuristas: la Flying V, la Explorer y la Moderne. De las dos primeras quedaron ejemplares, y valen una fortuna. De la Moderne original… ¡nunca apareció ninguna! ¿Vos qué creés? ¿Existe?",
 ["LA GUITARRA QUE","NADIE PUDO","ENCONTRAR"],"En mil","encontrar","¡SE BUSCA!",
 [(None,114),("Explorer",88),("original",122)],[(None,"señala"),("encontrar","susto"),("En mil","explica"),("Explorer","explica"),("nunca","susto"),("Vos","señala")],
 [("En mil","Explorer","TRES MODELOS","FUTURISTAS DE 1957"),("Explorer","original","FLYING V Y EXPLORER:","UNA FORTUNA"),("original","Vos","LA MODERNE ORIGINAL","NUNCA APARECIÓ")],
 ("Vos","¿Existe","o es un mito?"),"der","fundido","luces","""
    P.tit(tp, w, "¿DÓNDE ESTÁ?", AC, m=42)
    B = (22, 14, 40)
    tp.rect(34, 82, 446, 360, fill=(48, 34, 76))
    for i in range(9):
        tp.line([(34, 100 + i * 32), (446, 100 + i * 32)], 2, (58, 42, 90))
    def fv(z, c):
        tp.line([z(0, -20), z(0, -104)], 13, B)
        tp.line([z(0, -20), z(0, -102)], 8, (120, 76, 44))
        tp.poly([z(0, -124), z(9, -102), z(-9, -102)], fill=c, outline=B, w=2)
        tp.poly([z(0, -34), z(14, -26), z(44, 46), z(24, 50), z(0, 4), z(-24, 50), z(-44, 46), z(-14, -26)], fill=c, outline=B, w=4)
    def ex(z, c):
        tp.line([z(6, -20), z(6, -104)], 13, B)
        tp.line([z(6, -20), z(6, -102)], 8, (120, 76, 44))
        tp.poly([z(-2, -102), z(16, -102), z(20, -126), z(8, -120)], fill=c, outline=B, w=2)
        tp.poly([z(-10, -30), z(42, -36), z(30, 14), z(44, 40), z(-50, 50), z(-22, 0), z(-14, -18)], fill=c, outline=B, w=4)
    for k, (x, y, fn, n) in enumerate(((92, 164, fv, "FLYING V"), (92, 306, ex, "EXPLORER"))):
        tp.rect(42, y - 74, 146, y + 50, fill=(246, 240, 250), outline=B, w=4, r=8)
        fn(P.giro(x + 4, y + 2, 0.56, 0), ((226, 150, 60), (206, 120, 50))[k])
        tp.text(x + 2, y + 40, n, "arialblack", 14, B)
        tp.circle(136, y - 64, 13, fill=(60, 180, 100), outline=B, w=3)
        tp.line([(129, y - 64), (134, y - 58), (143, y - 70)], 4, WHITE)
    g = P.giro(300, 222, 1, -2 + 1.2 * math.sin(t * 1.6))
    tp.poly([g(-126, -128), g(126, -128), g(126, 128), g(-126, 128)], fill=(240, 214, 160), outline=(110, 70, 36), w=5)
    for a, b_ in ((-116, -118), (116, -118), (-116, 118), (116, 118)):
        tp.circle(*g(a, b_), 4, fill=(110, 70, 36))
    tp.text(300, 118, "SE BUSCA", "arialblack", 35, (110, 50, 30))
    z = P.giro(300, 246, 1.0, 0)
    mo = [z(-12, -30), z(8, -38), z(16, -24), z(48, -8), z(34, 6), z(30, 26), z(46, 54), z(-44, 54), z(-30, 22), z(-22, -4)]
    der = mo + [mo[0]]
    pts = []
    for (x0, y0), (x1, y1) in zip(der, der[1:]):
        m = max(2, int(math.hypot(x1 - x0, y1 - y0) / 5))
        pts += [(x0 + (x1 - x0) * i / m, y0 + (y1 - y0) * i / m) for i in range(m)]
    des = int(t * 9)
    for i in range(0, len(pts) - 1):
        if (i + des) % 4 < 2:
            tp.line([pts[i], pts[i + 1]], 5, (110, 50, 30))
    cu = [z(-4, -36 - i * 5) for i in range(13)]
    for i in range(0, 12):
        if (i + des) % 4 < 2:
            tp.line([cu[i], cu[i + 1]], 9, (110, 50, 30))
    tp.text(302, 262, "?", "arialblack", 50 + 5 * math.sin(t * 5), (200, 40, 60))
    tp.text(300, 334, "MODERNE, 1957", "arialblack", 21, (110, 50, 30))
    lx, ly = 300 + 74 * math.sin(t * 1.3), 226 + 40 * math.sin(t * 1.9)
    tp.circle(lx, ly, 33, outline=B, w=9)
    tp.circle(lx, ly, 33, outline=(200, 210, 230), w=5)
    tp.line([(lx + 24, ly + 24), (lx + 48, ly + 48)], 13, B)
    tp.line([(lx + 24, ly + 24), (lx + 48, ly + 48)], 8, AC)
""",size=66,sfx="magia",tit="La guitarra famosa que nadie pudo encontrar 🔍🎸",alts=("El modelo fantasma de Gibson","Se busca: Moderne de 1957"),
 desc="Gibson patentó en 1957 tres modelos futuristas: Flying V, Explorer y Moderne. De la Moderne no se verificó nunca un ejemplar original de la época. Recién en 1982 la empresa sacó una reedición.",q="¿Vos creés que existe alguna?",tags="#gibson #moderne #flyingv #guitarra #curiosidadesdeguitarra")
