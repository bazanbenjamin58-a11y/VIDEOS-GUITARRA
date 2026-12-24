v(520,"El anciano que rechazó el palacio","lacre","folk",
 "¡Le ofrecieron vivir en el palacio, y dijo que no por sus oídos! Barzilai tenía ochenta años, y había ayudado a David en plena guerra. El rey lo invitó a Jerusalén, y él contestó: ¿acaso puedo oír todavía a los cantores? Y prefirió volver a su casa. ¿Qué canción no querés dejar de oír nunca?",
 ["RECHAZÓ EL","PALACIO POR","SUS OÍDOS"],"Barzilai","palacio","¡DIJO QUE NO!",
 [(None,164),("guerra",94),("prefirio",159)],[(None,"señala"),("palacio","susto"),("Barzilai","explica"),("Jerusalen","explica"),("cantores","festeja"),("cancion","señala")],
 [("Barzilai","El rey","BARZILAI, 80 AÑOS,","AMIGO DE DAVID"),("El rey","prefirio","¿OIRÉ TODAVÍA","A LOS CANTORES?"),("prefirio","cancion","2 SAMUEL 19:","VOLVIÓ A SU CASA")],
 ("cancion","¿Qué canción no","querés perder?"),"izq","fundido","hojas","""
    c = P.paso(t, TT, "x", dur=0.5)
    B = (52, 28, 22)
    P.tit(tp, w, "¡VUELVO A CASA!" if c > 0.5 else "¿LOS PUEDO OÍR?", (150, 40, 30), m=40)
    tp.rect(40, 82, 440, 360, fill=(252, 222, 170) if c <= 0.5 else (250, 196, 140))

    def viejo(x, y, s, mano, d=1):
        q = 2 * math.sin(t * 2.2)
        tp.line([(x - d * 44 * s, y), (x - d * 37 * s, y - 96 * s + q)], 8 * s, B)
        tp.line([(x - d * 43 * s, y - 2), (x - d * 37 * s, y - 95 * s + q)], 4 * s, (170, 110, 60))
        tp.poly(P.suave([(x - 32 * s, y - 2), (x - 27 * s, y - 80 * s), (x - 10 * s, y - 104 * s), (x + 12 * s, y - 104 * s), (x + 28 * s, y - 80 * s), (x + 33 * s, y - 2)]), fill=(86, 112, 156), outline=B, w=5)
        tp.poly([(x - 27 * s, y - 56 * s), (x + 29 * s, y - 56 * s), (x + 30 * s, y - 46 * s), (x - 28 * s, y - 46 * s)], fill=(224, 176, 80), outline=B, w=3)
        tp.line([(x - d * 22 * s, y - 84 * s), (x - d * 36 * s, y - 68 * s), (x - d * 37 * s, y - 88 * s + q)], 17 * s, B)
        tp.line([(x - d * 22 * s, y - 84 * s), (x - d * 36 * s, y - 68 * s), (x - d * 37 * s, y - 87 * s + q)], 10 * s, (86, 112, 156))
        tp.circle(x - d * 37 * s, y - 92 * s + q, 7 * s, fill=(222, 170, 130), outline=B, w=3)
        tp.circle(x, y - 128 * s + q, 25 * s, fill=(222, 170, 130), outline=B, w=4)
        tp.poly(P.suave([(x - 25 * s, y - 126 * s + q), (x - 21 * s, y - 100 * s + q), (x + d * 3 * s, y - 72 * s + q), (x + 21 * s, y - 100 * s + q), (x + 25 * s, y - 126 * s + q), (x + 9 * s, y - 115 * s + q), (x - 9 * s, y - 115 * s + q)]), fill=(240, 240, 240), outline=B, w=3)
        tp.poly(P.suave([(x - 28 * s, y - 134 * s + q), (x - 22 * s, y - 158 * s + q), (x + 22 * s, y - 158 * s + q), (x + 28 * s, y - 134 * s + q), (x, y - 142 * s + q)]), fill=(224, 176, 80), outline=B, w=4)
        for e in (-1, 1):
            tp.circle(x + e * 8 * s + d * 2, y - 127 * s + q, 2.8 * s, fill=B)
        if mano:
            tp.line([(x + d * 23 * s, y - 84 * s), (x + d * 48 * s, y - 100 * s), (x + d * 33 * s, y - 124 * s + q)], 17 * s, B)
            tp.line([(x + d * 23 * s, y - 84 * s), (x + d * 48 * s, y - 100 * s), (x + d * 34 * s, y - 123 * s + q)], 10 * s, (86, 112, 156))
            tp.arc(x + d * 27 * s, y - 126 * s + q, 13 * s, -80 if d > 0 else 100, 80 if d > 0 else 260, 7 * s, B)
            tp.arc(x + d * 27 * s, y - 126 * s + q, 13 * s, -80 if d > 0 else 100, 80 if d > 0 else 260, 4 * s, (222, 170, 130))
    if c <= 0.5:
        tp.rect(240, 336, 440, 360, fill=(204, 156, 116), outline=B, w=4)
        tp.rect(256, 312, 440, 338, fill=(224, 182, 140), outline=B, w=4)
        tp.rect(262, 150, 440, 314, fill=(176, 104, 76))
        tp.poly([(244, 144), (346, 94), (440, 134), (440, 154), (244, 154)], fill=(214, 120, 80), outline=B, w=4)
        for i, (x, ro) in enumerate(((300, (240, 236, 226)), (350, (196, 70, 60)), (398, (90, 140, 110)))):
            P.monigote(tp, x, 312, 0.86, ro, pelo=((60, 40, 30), (90, 56, 34), (34, 28, 30))[i], brazos=(30 + 10 * math.sin(t * 4 + i), 30 - 10 * math.sin(t * 4 + i)), boca=0.4 + 0.6 * abs(math.sin(t * 5 + i)))
        for i in range(4):
            x = 266 + i * 54
            tp.rect(x, 154, x + 17, 313, fill=(248, 236, 212), outline=B, w=3)
        for i in range(5):
            u = (t * 0.32 + i / 5) % 1
            P.nota(tp, 268 - 112 * u, 176 + 14 * math.sin(u * 7 + i) + (i % 3) * 14 - 10, 1.0 - 0.78 * u, P.lerp3((190, 50, 40), (246, 206, 156), u))
        viejo(104, 354, 1.32, True)
    else:
        tp.circle(360, 160, 38, fill=(255, 226, 130))
        tp.poly([(40, 262)] + [(40 + i * 10, 236 - 24 * math.sin(i * 0.17 + 0.4)) for i in range(41)] + [(440, 262)], fill=(196, 150, 104))
        tp.rect(40, 258, 440, 360, fill=(150, 168, 92))
        tp.poly([(120, 360), (232, 360), (322, 286), (302, 286)], fill=(232, 200, 150))
        tp.rect(278, 206, 386, 292, fill=(250, 232, 200), outline=B, w=5)
        tp.rect(268, 196, 396, 210, fill=(214, 160, 110), outline=B, w=4)
        tp.rect(300, 236, 328, 292, fill=(255, 210, 110), outline=B, w=4)
        tp.rect(346, 228, 370, 252, fill=(255, 210, 110), outline=B, w=3)
        tp.line([(418, 312), (412, 240)], 13, (120, 84, 54))
        for x, y, r in ((400, 226, 22), (424, 216, 13), (412, 200, 20)):
            tp.circle(x, y, r, fill=(116, 146, 92))
        u = min(1, (t - TT["x"]) / 5.0) if TT else (t % 1.8) / 5
        viejo(118 + 74 * u, 352 - 16 * u + 3 * abs(math.sin(t * 5)), 1.1 - 0.2 * u, False, -1)
        for i in range(2):
            z = (t * 0.4 + i * 0.5) % 1
            P.nota(tp, 314 + 14 * math.sin(z * 6 + i), 190 - 80 * z, 0.7, (190, 60, 40))
""",size=68,sfx="chime",tit="Le ofrecieron un palacio y dijo que no 👑👂",alts=("El anciano que extrañaba la música","A los 80, eligió su casa"),
 desc="En 2 Samuel 19, Barzilai, de ochenta años, rechaza vivir en el palacio de David. Entre sus razones, pregunta si todavía puede oír la voz de los cantores y las cantoras.",q="¿Qué canción no querés dejar de oír nunca?",tags="#biblia #reydavid #musica #samuel #curiosidadesdeguitarra",tt={"x":"prefirio"})

v(521,"El director de coro de la Biblia","violeta","epica",
 "¡La Biblia dice quién dirigía el coro, y por qué lo eligieron! Se llamaba Quenanías, y era el jefe de los levitas en la música. Cuando David llevó el arca a Jerusalén, él estuvo a cargo del canto. ¿El motivo? ¡Porque entendía de eso! Está en Primero de Crónicas quince. ¿Cuánto practicás vos por semana?",
 ["EL DIRECTOR DE","CORO QUE ESTÁ","EN LA BIBLIA"],"Quenanias","coro","¡A CANTAR!",
 [(None,164),("David",153),("motivo",91)],[(None,"señala"),("coro","susto"),("Quenanias","explica"),("David","explica"),("entendia","festeja"),("practicas","señala")],
 [("Quenanias","Cuando","QUENANÍAS,","JEFE DE LEVITAS"),("Cuando","motivo","CON EL ARCA,","A JERUSALÉN"),("motivo","practicas","1 CRÓNICAS 15:22,","PORQUE SABÍA")],
 ("practicas","¿Cuánto practicás","por semana?"),"der","barrido","luces","""
    c = P.paso(t, TT, "x", dur=0.4)
    B = (22, 12, 40)
    P.tit(tp, w, "¡PORQUE SABÍA!" if c > 0.5 else "EL DIRECTOR", COLOR, m=42)
    tp.rect(34, 82, 446, 360, fill=(50, 32, 88))
    for i in range(5):
        x = 74 + i * 84
        tp.poly([(x - 8, 82), (x + 8, 82), (x + 40, 262), (x - 40, 262)], fill=(60, 40, 102))
    tp.rect(34, 258, 446, 360, fill=(84, 56, 118))
    # patrón de cuatro tiempos
    cx, cy = 322, 176
    pt = [(0, -70), (0, 58), (-78, 6), (78, 6), (0, -70)]
    cu = [26, -30, 34, 26]

    def pos(u):
        s = min(3, int(u))
        f = u - s
        (x0, y0), (x1, y1) = pt[s], pt[s + 1]
        L = math.hypot(x1 - x0, y1 - y0)
        b = cu[s] * math.sin(math.pi * f)
        return cx + x0 + (x1 - x0) * f + b * (y1 - y0) / L, cy + y0 + (y1 - y0) * f - b * (x1 - x0) / L
    for s in range(4):
        pts = [pos(s + q / 14 * 0.999) for q in range(15)]
        tp.line(pts, 6, (120, 92, 170))
    u = (t * 2.0) % 4
    s = int(u)
    f = u - s
    uu = s + smooth(f) * 0.999
    cola = [pos(max(s, uu - q * 0.03)) for q in range(10)]
    tp.line(cola, 9, COLOR)
    for i in range(4):
        x, y = cx + pt[i + 1][0], cy + pt[i + 1][1]
        on = (s == i and f > 0.75) or (s == (i + 1) % 4 and f < 0.25)
        tp.circle(x, y, 21 if on else 17, fill=COLOR if on else (74, 50, 120), outline=COLOR, w=4)
        tp.text(x, y, str(i + 1), "arialblack", 22 if on else 18, B if on else WHITE)
    dx, dy = pos(uu)
    tp.circle(dx, dy, 9, fill=(255, 236, 120), outline=B, w=3)
    # Quenanías
    x, y = 126, 322
    hx, hy = x + 62 + (dx - cx) * 0.34, y - 122 + (dy - cy) * 0.42
    tp.poly(P.suave([(x - 38, y), (x - 30, y - 92), (x - 12, y - 120), (x + 14, y - 120), (x + 31, y - 92), (x + 40, y)]), fill=(236, 232, 244), outline=B, w=5)
    tp.poly([(x - 8, y - 116), (x + 10, y - 116), (x + 14, y - 2), (x - 12, y - 2)], fill=(110, 70, 190), outline=B, w=3)
    tp.poly([(x - 32, y - 66), (x + 33, y - 66), (x + 34, y - 54), (x - 33, y - 54)], fill=(240, 190, 80), outline=B, w=3)
    hx2, hy2 = x - 60 - (dx - cx) * 0.26, y - 116 + (dy - cy) * 0.36
    for (a, b, d) in ((hx, hy, 1), (hx2, hy2, -1)):
        m_ = ((x + d * 26 + a) / 2 + d * 8, (y - 96 + b) / 2 + 14)
        tp.line([(x + d * 24, y - 98), m_, (a, b)], 21, B)
        tp.line([(x + d * 24, y - 98), m_, (a, b)], 13, (236, 232, 244))
        tp.circle(a, b, 9, fill=(214, 160, 118), outline=B, w=3)
    tp.line([(hx, hy), (hx + 20, hy - 30)], 5, (255, 236, 120))
    tp.circle(x, y - 146, 27, fill=(214, 160, 118), outline=B, w=4)
    tp.poly(P.suave([(x - 27, y - 146), (x - 20, y - 118), (x, y - 104), (x + 20, y - 118), (x + 27, y - 146), (x + 10, y - 134), (x - 10, y - 134)]), fill=(70, 48, 40), outline=B, w=3)
    tp.poly(P.suave([(x - 30, y - 150), (x - 26, y - 176), (x, y - 184), (x + 26, y - 176), (x + 30, y - 150), (x, y - 160)]), fill=(240, 190, 80), outline=B, w=4)
    for d in (-1, 1):
        tp.circle(x + d * 9 + 2, y - 145, 3, fill=B)
    # el coro, abajo
    g = abs(math.sin(math.pi * t * 2.0))
    for i in range(9):
        xx = 60 + i * 45
        yy = 326 + (5 if i % 2 else 0) - 3 * g
        tp.poly([(xx - 24, 360), (xx - 19, yy + 18), (xx + 19, yy + 18), (xx + 24, 360)], fill=(236, 232, 244), outline=B, w=3)
        tp.circle(xx, yy, 17, fill=((214, 160, 118), (180, 122, 84), (236, 190, 150))[i % 3], outline=B, w=3)
        tp.poly(P.suave([(xx - 18, yy - 2), (xx - 15, yy - 18), (xx, yy - 22), (xx + 15, yy - 18), (xx + 18, yy - 2), (xx, yy - 8)]), fill=((110, 70, 190), (240, 190, 80))[i % 2], outline=B, w=2)
        tp.ellipse(xx - 5, yy + 7 - 5 * g, xx + 5, yy + 7 + 4 * g + 1, fill=(120, 24, 50))
""",size=68,sfx="magia",tit="El director de coro que está en la Biblia 🎼",alts=("Lo eligieron porque sabía","Quenanías: el que dirigía el canto"),
 desc="Primero de Crónicas 15:22 cuenta que Quenanías, principal de los levitas en la música, dirigía el canto cuando David llevó el arca a Jerusalén, «porque era entendido en ello».",q="¿Cuánto practicás vos por semana?",tags="#biblia #coro #levitas #alabanza #curiosidadesdeguitarra",tt={"x":"motivo"})

v(522,"Los músicos que vivían en el templo","azul","lofi",
 "¡Estos músicos vivían en el templo, y su único trabajo era cantar! Eran levitas, jefes de familia, y tenían sus habitaciones ahí adentro. Los libraban de cualquier otra tarea, porque de día y de noche les tocaba la música. Lo cuenta Primero de Crónicas nueve. ¿Vos agarrarías el turno de la madrugada?",
 ["VIVÍAN EN EL","TEMPLO SOLO","PARA CANTAR"],"levitas","unico","¡SOLO CANTAR!",
 [(None,153),("dia",162),("Primero",124)],[(None,"señala"),("unico","susto"),("levitas","explica"),("libraban","explica"),("noche","festeja"),("agarrarias","señala")],
 [("levitas","libraban","LEVITAS, JEFES","DE FAMILIA"),("libraban","Lo cuenta","LIBRES DE TODA","OTRA TAREA"),("Lo cuenta","agarrarias","1 CRÓNICAS 9:33,","DE DÍA Y DE NOCHE")],
 ("agarrarias","¿Turno de la","madrugada?"),"izq","persiana","notas","""
    B = (26, 34, 58)
    an = t * 1.05 + 1.2
    luz = max(0, min(1, 0.5 + 1.6 * math.sin(an)))
    P.tit(tp, w, "DE DÍA…" if luz > 0.5 else "…Y DE NOCHE", AC, m=44)
    tp.rect(28, 82, 452, 362, fill=P.lerp3((30, 36, 84), (150, 212, 246), luz))
    if luz < 0.6:
        for i in range(24):
            tp.circle(36 + (i * 71) % 408, 90 + (i * 37) % 130, 1.6 + (i + int(t * 3)) % 3 * 0.5, fill=P.lerp3((250, 250, 220), (150, 212, 246), luz))
    for q, col in ((0, (255, 214, 80)), (math.pi, (236, 236, 226))):
        x, y = 240 - 176 * math.cos(an + q), 296 - 178 * math.sin(an + q)
        if y < 270:
            if q == 0:
                tp.circle(x, max(108, y), 22, fill=col)
            else:
                tp.circle(x, max(106, y), 20, fill=col)
                tp.circle(x + 8, max(100, y - 6), 15, fill=P.lerp3((30, 36, 84), (150, 212, 246), luz))
    tp.rect(28, 330, 452, 362, fill=P.lerp3((90, 84, 110), (222, 198, 160), luz))
    # el templo con las habitaciones
    pie = P.lerp3((150, 140, 160), (250, 238, 212), luz)
    tp.rect(66, 200, 414, 340, fill=pie, outline=B, w=5)
    tp.rect(56, 188, 424, 204, fill=P.lerp3((130, 120, 140), (232, 212, 174), luz), outline=B, w=4)
    tp.rect(176, 132, 304, 340, fill=pie, outline=B, w=5)
    tp.rect(166, 120, 314, 138, fill=P.lerp3((130, 120, 140), (232, 212, 174), luz), outline=B, w=4)
    for i in range(8):
        tp.rect(170 + i * 18, 108, 180 + i * 18, 121, fill=(240, 190, 80), outline=B, w=2)
    tp.rect(206, 214, 274, 340, fill=(150, 92, 50), outline=B, w=4)
    tp.line([(240, 216), (240, 338)], 3, B)
    for d in (-1, 1):
        tp.circle(240 + d * 9, 282, 4, fill=(250, 210, 90))
    tp.rect(190, 146, 290, 200, fill=(255, 220, 120), outline=B, w=4)
    P_ = ((104, 262), (150, 262), (330, 262), (376, 262), (214, 178), (266, 178))
    for i, (x, y) in enumerate(P_):
        if y > 200:
            tp.poly([(x - 18, y + 38), (x - 18, y - 16)] + [(x - 18 * math.cos(math.pi * q / 8), y - 16 - 18 * math.sin(math.pi * q / 8)) for q in range(9)] + [(x + 18, y + 38)], fill=(255, 220, 120), outline=B, w=4)
        g = abs(math.sin(t * 4.4 + i * 0.9))
        yy = y + 6 - 2 * g
        tp.poly([(x - 14, y + 36 if y > 200 else 198), (x - 11, yy + 12), (x + 11, yy + 12), (x + 14, y + 36 if y > 200 else 198)], fill=((240, 240, 246), (90, 140, 210), (200, 90, 80))[i % 3])
        tp.circle(x, yy, 11, fill=((214, 160, 118), (236, 190, 150), (170, 114, 78))[(i + 1) % 3], outline=B, w=3)
        tp.poly(P.suave([(x - 12, yy - 1), (x - 9, yy - 12), (x + 9, yy - 12), (x + 12, yy - 1), (x, yy - 5)]), fill=((70, 100, 180), (230, 230, 236), (120, 70, 50))[i % 3])
        tp.ellipse(x - 3.4, yy + 4 - 3 * g, x + 3.4, yy + 5 + 3 * g, fill=(120, 24, 40))
        u = (t * 0.6 + i * 0.37) % 1
        if u < 0.92:
            P.nota(tp, x + (10 if x > 240 else -10) + 7 * math.sin(u * 7), y - 30 - 58 * u, 0.62, P.lerp3((255, 226, 130), AC, luz))
""",size=68,sfx="magia",tit="Vivían en el templo solo para cantar 🌞🌙🎶",alts=("El único trabajo de estos músicos","Música de día y de noche, en la Biblia"),
 desc="1 Crónicas 9:33 habla de los cantores, jefes de familias levitas, que vivían en las habitaciones del templo, libres de otros servicios, porque de día y de noche estaban ocupados en esa tarea.",q="¿Vos agarrarías el turno de la madrugada?",tags="#biblia #templo #levitas #alabanza #curiosidadesdeguitarra")

v(523,"El sonido que hizo temblar un campamento","oro","epica",
 "¡Este sonido hizo temblar a un pueblo entero! Al pie del monte Sinaí hubo truenos, relámpagos, humo, y el toque de una bocina fortísima. Y en vez de ir apagándose, ¡iba aumentando cada vez más! Moisés hablaba, y Dios le respondía. Está en Éxodo diecinueve. ¿Qué sonido te pone la piel de gallina?",
 ["EL SONIDO QUE","HIZO TEMBLAR","A UN PUEBLO"],"Sinai","temblar","¡TEMBLÓ!",
 [(None,94),("humo",124),("Moises",155)],[(None,"señala"),("temblar","susto"),("Sinai","explica"),("bocina","explica"),("aumentando","festeja"),("gallina","señala")],
 [("Sinai","en vez","EL MONTE SINAÍ,","HUMO Y TRUENOS"),("en vez","Moises","EL TOQUE CRECÍA","CADA VEZ MÁS"),("Moises","gallina","ÉXODO 19,","VERSÍCULOS 16 A 19")],
 ("gallina","¿Qué sonido te","pone la piel así?"),"der","circulo","luces","""
    B = (30, 18, 12)
    if TT:
        k = 0.18 * max(0, min(1, (t - TT["b"]) / 0.6)) + 0.82 * max(0, min(1, (t - TT["x"] + 0.2) / 2.6))
    else:
        k = (t % 4.5) / 4.5
    P.tit(tp, w, "¡MÁS FUERTE!" if k > 0.45 else "EL MONTE SINAÍ", AC, m=44)
    tp.rect(34, 82, 446, 360, fill=(46, 34, 62))
    tre = 3.2 * k
    ox, oy = tre * math.sin(t * 41), tre * math.sin(t * 53)
    # el sonido, en anillos
    for i in range(6):
        u = (t * (0.5 + 0.5 * k) + i / 6) % 1
        r = 40 + 200 * u
        g = (3 + 9 * k) * (1 - u)
        if g > 1.4:
            pts = [(236 + r * math.cos(a), 150 + r * 0.72 * math.sin(a)) for a in [math.pi * (0.02 + 0.96 * q / 26) + math.pi for q in range(27)]]
            for d in (-1, 1):
                q = [(a, b) for a, b in pts if b > 86 and 38 < a < 442 and (a - 236) * d >= 0]
                if len(q) > 1:
                    tp.line(q, g, P.lerp3((120, 84, 70), (255, 206, 90), min(1, 0.25 + k) * (1 - u * 0.6)))
    # montaña
    mo = [(60, 330), (104, 262), (142, 238), (176, 178), (206, 150), (262, 146), (292, 184), (330, 222), (366, 268), (424, 330)]
    tp.poly([(a + ox, b + oy) for a, b in mo], fill=(116, 76, 62), outline=B, w=5)
    tp.poly([(206 + ox, 150 + oy), (262 + ox, 146 + oy), (254 + ox, 206 + oy), (272 + ox, 262 + oy), (232 + ox, 226 + oy), (214 + ox, 270 + oy), (212 + ox, 196 + oy)], fill=(150, 98, 74))
    for i in range(5):
        a = 13 + 9 * abs(math.sin(t * 7 + i * 1.7)) + 12 * k
        x = 206 + i * 14 + ox
        tp.poly([(x - 9, 152 + oy), (x + 3 * math.sin(t * 9 + i), 152 - a + oy), (x + 9, 152 + oy)], fill=((255, 170, 60), (255, 214, 90))[i % 2])
    # humo
    for i in range(9):
        u = (t * 0.22 + i / 9) % 1
        x = 234 + (i % 3 - 1) * 26 + 90 * u * math.sin(i * 2.1 + 0.6)
        y = 142 - 34 * u
        r = 15 + 23 * u
        tp.circle(max(34 + r, min(446 - r, x)), max(84 + r, y), r, fill=P.lerp3((132, 118, 132), (74, 60, 88), u))
    # relámpagos
    z = (t * 1.7) % 1
    if z < 0.2:
        d = -1 if int(t * 1.7) % 2 else 1
        x = 240 + d * 142
        tp.poly([(x, 92), (x - 20, 150), (x - 4, 150), (x - 22, 208), (x + 22, 138), (x + 4, 138), (x + 18, 92)], fill=(255, 244, 170), outline=B, w=3)
    # campamento
    tp.rect(34, 322, 446, 360, fill=(170, 122, 78))
    for i, x in enumerate((74, 142, 338, 406)):
        q = tre * 1.4 * math.sin(t * 47 + i)
        tp.poly([(x - 31, 344), (x + q, 298 + (4 if i % 2 else 0)), (x + 31, 344)], fill=((206, 176, 130), (188, 150, 108))[i % 2], outline=B, w=4)
        tp.poly([(x - 8, 344), (x + q * 0.6, 318), (x + 8, 344)], fill=(70, 46, 34))
    for i in range(5):
        x = 188 + i * 26 + tre * 1.5 * math.sin(t * 44 + i * 2)
        y = 346 - (4 * k * abs(math.sin(t * 13 + i)))
        tp.rect(x - 8, y - 20, x + 8, y, fill=((90, 130, 180), (200, 90, 70), (230, 200, 150))[i % 3], outline=B, w=2, r=4)
        tp.circle(x, y - 27, 7, fill=(214, 160, 118), outline=B, w=2)
    # volumen
    for i in range(8):
        on = i < 1 + 7.2 * k
        tp.rect(418 - 0, 306 - i * 24, 438, 322 - i * 24, fill=((110, 210, 120) if i < 4 else (250, 200, 70) if i < 6 else (240, 80, 60)) if on else (72, 56, 84), outline=B, w=2)
""",size=68,sfx="boom",tit="El sonido que hizo temblar a un pueblo 🌋📯",alts=("No se apagaba: cada vez sonaba más fuerte","La bocina del monte Sinaí"),
 desc="Éxodo 19 cuenta que en el Sinaí hubo truenos, relámpagos, una nube espesa y un sonido de bocina muy fuerte, que «iba aumentando en extremo». Todo el pueblo tembló.",q="¿Qué sonido te pone la piel de gallina?",tags="#biblia #exodo #moises #shofar #curiosidadesdeguitarra",tt={"b":"bocina","x":"aumentando"})

v(524,"Lo que decían los cascabeles de los caballos","turquesa","folk",
 "¡La Biblia dice qué iban a tener escrito los cascabeles de los caballos! El profeta Zacarías imaginó un día en que iban a llevar grabado: Santidad al Señor. ¡Son las mismas palabras que el sumo sacerdote usaba en la frente, en una lámina de oro! Lo más común, tan especial como lo sagrado. ¿Qué le grabarías a tu guitarra?",
 ["¿QUÉ DECÍAN LOS","CASCABELES DE","LOS CABALLOS?"],"Zacarias","cascabeles","¡TILÍN!",
 [(None,94),("grabado",164),("sumo",153)],[(None,"señala"),("cascabeles","susto"),("Zacarias","explica"),("mismas","festeja"),("comun","explica"),("grabarias","señala")],
 [("Zacarias","mismas","ZACARÍAS 14:20,","EN LOS CASCABELES"),("mismas","comun","IGUAL QUE EL","SUMO SACERDOTE"),("comun","grabarias","LO COMÚN TAMBIÉN","ES ESPECIAL")],
 ("grabarias","¿Qué grabarías","en tu guitarra?"),"izq","circulo","hojas","""
    c = P.paso(t, TT, "x", dur=0.5)
    B = (38, 30, 30)
    P.tit(tp, w, "SANTIDAD AL SEÑOR", AC, m=36)
    tp.rect(42, 82, 446, 360, fill=(206, 236, 232))
    oro, os_ = (246, 196, 76), (206, 146, 40)

    def cascabel(x, y, r, a):
        f = P.giro(x, y, 1, a)
        tp.arc(*f(0, r * 0.12), r * 0.32, 180 + a, 360 + a, 5, B)
        cc = f(0, r * 1.18)
        tp.circle(cc[0], cc[1], r, fill=oro, outline=B, w=4)
        tp.line([f(-r * 0.86, r * 1.3), f(r * 0.86, r * 1.3)], 4, os_)
        tp.line([f(0, r * 1.36), f(0, r * 2.0)], 5, B)
        tp.circle(*f(0, r * 1.5), r * 0.17, fill=B)
        tp.circle(*f(-r * 0.36, r * 0.8), r * 0.18, fill=(255, 236, 170))
    if c <= 0.5:
        m = 3 * math.sin(t * 3)
        h = lambda a, b: (a + 34, b + (m if b < 270 else 0))
        cu = (166, 104, 62)
        tp.poly(P.suave([h(250, 100), h(330, 150), h(372, 250), h(388, 354), h(330, 330), h(318, 240), h(274, 150)]), fill=(70, 44, 36), outline=B, w=4)
        tp.poly([h(262, 122), h(278, 84), h(290, 128)], fill=(140, 84, 50), outline=B, w=4)
        tp.poly(P.suave([h(224, 122), h(262, 112), h(296, 144), h(326, 220), h(342, 300), h(346, 356), h(212, 356), h(228, 306), h(222, 256), h(190, 268), h(158, 288), h(124, 288), h(108, 264), h(118, 236), h(168, 176)]), fill=cu, outline=B, w=5)
        tp.poly([h(226, 126), h(236, 82), h(254, 122)], fill=cu, outline=B, w=4)
        tp.poly(P.suave([h(230, 108), h(258, 104), h(246, 138), h(214, 168), h(218, 138)]), fill=(70, 44, 36), outline=B, w=3)
        tp.poly(P.suave([h(106, 262), h(118, 238), h(140, 246), h(150, 272), h(134, 288), h(114, 284)]), fill=(196, 140, 104))
        tp.ellipse(h(0, 0)[0] + 120, h(0, 250)[1], h(0, 0)[0] + 130, h(0, 262)[1], fill=B)
        tp.line([h(118, 280), h(148, 274)], 4, B)
        par = (t % 3.4) > 3.2
        ex, ey = h(204, 172)
        if par:
            tp.line([(ex - 8, ey), (ex + 8, ey)], 4, B)
        else:
            tp.ellipse(ex - 8, ey - 8, ex + 8, ey + 8, fill=B)
            tp.circle(ex - 3, ey - 3, 2.6, fill=WHITE)
        for a, b in ((h(156, 188), h(188, 266)), (h(214, 126), h(230, 252)), (h(174, 214), h(222, 212))):
            tp.line([a, b], 10, B)
            tp.line([a, b], 5, (200, 60, 60))
        ba = [(232 + i * 22 + 34, 292 + 20 * math.sin(math.pi * i / 5) - i * 3) for i in range(6)]
        tp.line(ba, 13, B)
        tp.line(ba, 7, (200, 60, 60))
        for i, (x, y) in enumerate(ba[:-1]):
            cascabel(x + 11, y + 4, 13, 16 * math.sin(t * 7 + i * 0.9))
        # el cascabel de cerca
        z = P.giro(114, 128, 1, 7 * math.sin(t * 3.4))
        cx, cy = z(0, 62)
        tp.arc(*z(0, 8), 13, 180, 360, 7, B)
        tp.circle(cx, cy, 57, fill=oro, outline=B, w=5)
        tp.line([z(-56, 74), z(56, 74)], 5, os_)
        tp.line([z(0, 80), z(0, 114)], 7, B)
        tp.circle(*z(0, 86), 7, fill=B)
        tp.text(*z(0, 40), "SANTIDAD", "arialblack", 14, B)
        tp.text(*z(0, 58), "AL SEÑOR", "arialblack", 14.5, B)
        for d in (-1, 1):
            for r in (0, 11):
                tp.arc(cx, cy, 66 + r, -18 + (180 if d < 0 else 0), 18 + (180 if d < 0 else 0), 4, AC)
    else:
        x, y = 244, 236 + 2 * math.sin(t * 2)
        P.rayos(tp, x, y - 43, 102, 116, 20, (250, 200, 80), t, 6)
        tp.poly([(x - 128, 360), (x - 104, 322), (x - 40, 304), (x + 40, 304), (x + 104, 322), (x + 128, 360)], fill=(60, 110, 190), outline=B, w=5)
        tp.circle(x, y, 80, fill=(214, 160, 118), outline=B, w=5)
        tp.poly(P.suave([(x - 80, y + 2), (x - 66, y + 74), (x, y + 116), (x + 66, y + 74), (x + 80, y + 2), (x + 34, y + 38), (x - 34, y + 38)]), fill=(80, 58, 50), outline=B, w=4)
        tp.poly(P.suave([(x - 24, y + 52), (x, y + 47), (x + 24, y + 52), (x, y + 64)]), fill=(200, 100, 90), outline=B, w=3)
        for d in (-1, 1):
            tp.ellipse(x + d * 30 - 9, y - 6, x + d * 30 + 9, y + 14, fill=WHITE, outline=B, w=3)
            tp.circle(x + d * 30, y + 4, 5, fill=B)
            tp.line([(x + d * 16, y - 12), (x + d * 44, y - 14)], 6, (80, 58, 50))
        tp.poly(P.suave([(x - 88, y - 26), (x - 84, y - 92), (x, y - 118), (x + 84, y - 92), (x + 88, y - 26), (x, y - 36)]), fill=(246, 244, 238), outline=B, w=5)
        for i in range(3):
            tp.arc(x, y + 60 + i * 26, 142 + i * 10, 236, 304, 3, (206, 204, 210))
        tp.rect(x - 86, y - 62, x + 86, y - 24, fill=oro, outline=B, w=5, r=5)
        tp.text(x, y - 43, "SANTIDAD AL SEÑOR", "arialblack", 14, B)
""",size=64,sfx="chime",tit="¿Qué decían los cascabeles de los caballos? 🐴🔔",alts=("Dos palabras en un cascabel","Lo que imaginó el profeta Zacarías"),
 desc="Zacarías 14:20 dice que en aquel día las campanillas de los caballos llevarán grabado «Santidad a Jehová», lo mismo que decía la lámina de oro del sumo sacerdote (Éxodo 28:36).",q="¿Qué le grabarías a tu guitarra?",tags="#biblia #zacarias #campanas #fe #curiosidadesdeguitarra",tt={"x":"mismas palabras"})

v(525,"Si ellos callaran, gritarían las piedras","verde","folk",
 "¡Quisieron callar a una multitud que cantaba, y mirá la respuesta! Jesús entraba a Jerusalén, y la gente alababa a los gritos. Unos fariseos le pidieron que los hiciera callar. Y él les dijo: si estos se callan, ¡van a gritar las piedras! Está en Lucas diecinueve. ¿Vos cantás fuerte, o bajito?",
 ["LOS QUISIERON","CALLAR Y MIRÁ","LA RESPUESTA"],"Jesus","callar","¡SHHH!",
 [(None,164),("fariseos",95),("piedras",159)],[(None,"señala"),("callar","susto"),("Jesus","explica"),("fariseos","explica"),("piedras","festeja"),("cantas","señala")],
 [("Jesus","fariseos","LA ENTRADA","A JERUSALÉN"),("fariseos","si estos","PEDÍAN SILENCIO:","¡QUE SE CALLEN!"),("si estos","cantas","LUCAS 19:40,","¡LAS PIEDRAS!")],
 ("cantas","¿Cantás fuerte","o bajito?"),"der","barrido","hojas","""
    c = P.paso(t, TT, "x", dur=0.35)
    B = (36, 40, 34)
    P.tit(tp, w, "¡GRITAN LAS PIEDRAS!" if c > 0.5 else "¡QUE SE CALLEN!", AC, m=33 if c > 0.5 else 42)
    tp.rect(28, 82, 452, 362, fill=(196, 230, 246))
    # ciudad
    tp.rect(28, 168, 452, 236, fill=(238, 208, 160))
    for i in range(12):
        tp.rect(30 + i * 36, 156, 48 + i * 36, 170, fill=(238, 208, 160))
    for x, h_ in ((96, 40), (212, 58), (326, 46), (410, 34)):
        tp.rect(x - 22, 168 - h_, x + 22, 236, fill=(250, 226, 184))
        tp.poly([(x - 22, 168 - h_)] + [(x - 22 * math.cos(math.pi * q / 8), 168 - h_ - 16 * math.sin(math.pi * q / 8)) for q in range(9)], fill=(224, 170, 110))
        tp.rect(x - 6, 184 - h_, x + 6, 202 - h_, fill=(150, 110, 80))
    tp.rect(28, 232, 452, 362, fill=(214, 188, 130))
    if c <= 0.5:
        for i in range(6):
            x = 60 + i * 47
            y = 300 + (i % 2) * 18
            q = 14 * math.sin(t * 5 + i)
            a = 150 + q
            P.monigote(tp, x, y, 0.82, ((200, 80, 70), (80, 130, 190), (230, 170, 70), (120, 90, 160), (90, 160, 110), (220, 120, 90))[i], pelo=((60, 40, 30), (34, 28, 30), (110, 74, 44))[i % 3], piel=((214, 160, 118), (236, 190, 150))[i % 2], brazos=(30, a), boca=0.3 + 0.7 * abs(math.sin(t * 6 + i)))
            r_ = math.radians(a)
            hx, hy = x + 0.82 * (18 + 36 * math.sin(r_)), y - 0.82 * 84 + 0.82 * 36 * math.cos(r_)
            f = P.giro(hx, hy, 0.62, 10 + q)
            tp.line([f(0, 6), f(0, -64)], 4, (90, 130, 60))
            for e in range(5):
                for d in (-1, 1):
                    tp.poly([f(0, -18 - e * 10), f(d * 26, -34 - e * 9), f(d * 24, -26 - e * 9)], fill=(100, 170, 80))
        P.notas(tp, t, 60, 290, 190, 111, 4, AC, 0.8)
        # el que pide silencio
        x, y = 388, 352
        tp.poly(P.suave([(x - 40, y), (x - 34, y - 88), (x - 10, y - 116), (x + 12, y - 116), (x + 34, y - 88), (x + 42, y)]), fill=(74, 84, 120), outline=B, w=5)
        for d in (-26, 26):
            tp.line([(x + d, y - 70), (x + d * 1.2, y - 4)], 4, (240, 240, 246))
        tp.circle(x, y - 142, 30, fill=(226, 176, 136), outline=B, w=4)
        tp.poly(P.suave([(x - 29, y - 140), (x - 22, y - 106), (x, y - 88), (x + 22, y - 106), (x + 29, y - 140), (x + 12, y - 124), (x - 12, y - 124)]), fill=(120, 116, 120), outline=B, w=3)
        tp.poly(P.suave([(x - 36, y - 146), (x - 30, y - 178), (x + 30, y - 178), (x + 36, y - 146), (x, y - 156)]), fill=(240, 240, 246), outline=B, w=4)
        for d in (-1, 1):
            tp.line([(x + d * 5, y - 146), (x + d * 19, y - 153)], 5, B)
            tp.circle(x + d * 11 - 3, y - 139, 3.4, fill=B)
        s = 3 * math.sin(t * 9)
        tp.line([(x - 30, y - 92), (x - 52, y - 82), (x - 12, y - 112 + s)], 20, B)
        tp.line([(x - 30, y - 92), (x - 52, y - 82), (x - 13, y - 111 + s)], 13, (74, 84, 120))
        tp.line([(x - 10, y - 112 + s), (x - 3, y - 134 + s)], 10, B)
        tp.line([(x - 10, y - 112 + s), (x - 3, y - 133 + s)], 6, (226, 176, 136))
        zz = 1 + 0.06 * math.sin(t * 8)
        tp.rect(236, 94, 348, 136, fill=WHITE, outline=B, w=4, r=12)
        tp.text(292, 115, "¡SHHH!", "arialblack", 22 * zz, (200, 50, 50))
    else:
        for i, (x, y, r) in enumerate(((92, 300, 44), (190, 322, 34), (286, 292, 50), (388, 316, 42), (142, 250, 26), (344, 246, 24), (238, 246, 20))):
            g = abs(math.sin(t * 7 + i * 1.3))
            j = 4 * abs(math.sin(t * 7 + i * 1.3))
            yy = y - j
            tp.ellipse(x - r * 0.95, y + r * 0.62, x + r * 0.95, y + r * 0.92, fill=(184, 156, 104))
            tp.poly(P.suave([(x - r, yy + r * 0.62), (x - r * 0.98, yy - r * 0.1), (x - r * 0.46, yy - r * 0.76), (x + r * 0.3, yy - r * 0.86), (x + r * 0.92, yy - r * 0.26), (x + r * 1.0, yy + r * 0.62)]), fill=((170, 172, 180), (150, 144, 140), (190, 178, 160))[i % 3], outline=B, w=4)
            tp.line([(x - r * 0.62, yy - r * 0.36), (x - r * 0.34, yy - r * 0.56)], 3, (220, 222, 226))
            for d in (-1, 1):
                tp.circle(x + d * r * 0.3, yy - r * 0.18, max(2.6, r * 0.09), fill=B)
            tp.ellipse(x - r * 0.24, yy + r * 0.24 - r * 0.2 * g, x + r * 0.24, yy + r * 0.26 + r * 0.24 * g, fill=(120, 30, 40), outline=B, w=2)
        P.notas(tp, t, 50, 430, 230, 96, 7, AC, 0.95)
""",size=68,sfx="boom",tit="Los quisieron callar… y mirá la respuesta 🪨🎶",alts=("Si ellos callan, gritan las piedras","La frase más fuerte de la entrada a Jerusalén"),
 desc="En Lucas 19:37-40, la multitud alaba a gritos mientras Jesús llega a Jerusalén. Unos fariseos le piden que reprenda a sus discípulos, y él responde que, si estos callaran, las piedras clamarían.",q="¿Vos cantás fuerte, o bajito?",tags="#biblia #jesus #lucas #alabanza #curiosidadesdeguitarra",tt={"x":"piedras"})

v(526,"Les llevaban la comida para que no pararan","naranja","folk",
 "¡A estos músicos les preparaban la comida para que no dejaran su puesto! Fue en la gran Pascua del rey Josías. El templo estaba lleno, y los cantores, los hijos de Asaf, seguían en su lugar. No tuvieron que moverse: sus compañeros se ocuparon de todo. Segundo de Crónicas treinta y cinco. ¿Quién te ceba mate cuando tocás?",
 ["LES LLEVABAN","LA COMIDA PARA","QUE NO PARARAN"],"Pascua","comida","¡NO PAREN!",
 [(None,153),("templo",164),("companeros",162)],[(None,"señala"),("comida","susto"),("Pascua","explica"),("cantores","explica"),("companeros","festeja"),("ceba","señala")],
 [("Pascua","cantores","LA PASCUA DEL","REY JOSÍAS"),("cantores","companeros","LOS HIJOS DE ASAF,","EN SU PUESTO"),("companeros","ceba","2 CRÓNICAS 35:15,","¡TODO SERVIDO!")],
 ("ceba","¿Quién te ceba","mate al tocar?"),"izq","persiana","notas","""
    c = P.paso(t, TT, "x", dur=0.5)
    B = (56, 32, 20)
    P.tit(tp, w, "¡TODO SERVIDO!" if c > 0.5 else "¡NO PAREN!", AC, m=43)
    tp.rect(28, 82, 452, 362, fill=(255, 230, 188))
    for i in range(5):
        x = 44 + i * 98
        tp.rect(x - 14, 96, x + 14, 300, fill=(250, 214, 160), outline=(214, 160, 100), w=3)
        tp.rect(x - 20, 88, x + 20, 100, fill=(240, 190, 80), outline=(200, 140, 60), w=3)
    tp.rect(28, 296, 452, 362, fill=(214, 160, 112))
    tp.rect(28, 296, 452, 304, fill=(190, 134, 88))
    ropa = ((244, 240, 230), (110, 150, 200), (220, 110, 90))
    for i, x in enumerate((92, 222, 352)):
        y = 330
        s = math.sin(t * 6 + i * 1.4)
        q = 2.5 * math.sin(t * 3 + i)
        tp.poly(P.suave([(x - 36, y), (x - 30, y - 82), (x - 12, y - 106), (x + 12, y - 106), (x + 30, y - 82), (x + 36, y)]), fill=ropa[i], outline=B, w=5)
        tp.circle(x + q, y - 130, 24, fill=((214, 160, 118), (236, 190, 150), (180, 122, 84))[i], outline=B, w=4)
        tp.poly(P.suave([(x - 24 + q, y - 130), (x - 17 + q, y - 106), (x + q, y - 95), (x + 17 + q, y - 106), (x + 24 + q, y - 130), (x + 9 + q, y - 120), (x - 9 + q, y - 120)]), fill=((70, 48, 40), (120, 80, 50), (30, 26, 28))[i], outline=B, w=2)
        tp.poly(P.suave([(x - 27 + q, y - 134), (x - 23 + q, y - 156), (x + q, y - 163), (x + 23 + q, y - 156), (x + 27 + q, y - 134), (x + q, y - 143)]), fill=((200, 70, 60), (240, 190, 80), (90, 140, 110))[i], outline=B, w=4)
        for d in (-1, 1):
            tp.circle(x + d * 8 + q, y - 130, 2.8, fill=B)
        g = abs(math.sin(t * 5 + i))
        tp.ellipse(x - 5 + q, y - 114 - 3 * g, x + 5 + q, y - 112 + 4 * g, fill=(130, 30, 40))
        if i == 1:
            for d in (-1, 1):
                a = 12 + 12 * abs(s)
                tp.line([(x + d * 26, y - 84), (x + d * 42, y - 62), (x + d * a, y - 62)], 17, B)
                tp.line([(x + d * 26, y - 84), (x + d * 42, y - 62), (x + d * a, y - 62)], 10, ropa[i])
                tp.ellipse(x + d * a - 5, y - 84, x + d * a + 5, y - 40, fill=(250, 206, 80), outline=B, w=3)
            if abs(s) < 0.3:
                P.rayos(tp, x, y - 62, 28, 38, 8, AC, t, 4)
        else:
            f = P.giro(x + 2, y - 52, 0.9, -6 + 3 * s)
            tp.line([f(-26, -34), f(-22, 14), f(0, 28), f(22, 14), f(26, -34)], 13, B)
            tp.line([f(-26, -34), f(-22, 14), f(0, 28), f(22, 14), f(26, -34)], 7, (190, 120, 60))
            tp.line([f(-32, -34), f(32, -34)], 11, B)
            tp.line([f(-31, -34), f(31, -34)], 5, (230, 170, 80))
            for e in range(5):
                am = 2 * math.sin(t * 40 + e) if abs(s) > 0.5 else 0
                tp.line([f(-14 + e * 7, -30), f(-14 + e * 7 + am, -4), f(-10 + e * 5, 20)], 2.4, WHITE if i else (250, 240, 200))
            for d in (-1, 1):
                hh = f(d * 12 + 8 * s * d, -6)
                tp.line([(x + d * 26, y - 84), (x + d * 40, y - 58), hh], 16, B)
                tp.line([(x + d * 26, y - 84), (x + d * 40, y - 58), hh], 9, ropa[i])
                tp.circle(hh[0], hh[1], 7, fill=((214, 160, 118), (236, 190, 150), (180, 122, 84))[i], outline=B, w=3)
        P.nota(tp, x + 38 + 6 * math.sin(t * 2 + i), 168 - 50 * ((t * 0.6 + i * 0.33) % 1), 0.75, AC)
        # la bandeja que llega
        if TT:
            u = max(0, min(1, (t - TT["x"] + 0.3 - i * 0.5) / 0.6))
        else:
            u = max(0, min(1, c * 1.6 - i * 0.25))
        if u > 0.01:
            bx, by = x + (1 - smooth(u)) * 70, 342
            if bx < 408:
                tp.ellipse(bx - 40, by - 4, bx + 40, by + 13, fill=(200, 132, 70), outline=B, w=4)
                tp.poly(P.suave([(bx - 30, by + 2), (bx - 26, by - 13), (bx - 10, by - 17), (bx + 4, by - 11), (bx + 6, by + 2)]), fill=(236, 180, 100), outline=B, w=3)
                for e in range(3):
                    tp.line([(bx - 21 + e * 8, by - 12), (bx - 18 + e * 8, by - 4)], 2.4, (190, 124, 60))
                for (a, b) in ((14, -2), (24, -2), (19, -10), (28, -9), (23, -17)):
                    tp.circle(bx + a, by + b, 5.4, fill=(130, 70, 150), outline=B, w=2)
""",size=66,sfx="magia",tit="Les llevaban la comida para que no pararan 🍞🎶",alts=("Los músicos mejor atendidos de la Biblia","Nadie se movió de su puesto"),
 desc="En la Pascua del rey Josías (2 Crónicas 35:15), los cantores, hijos de Asaf, estaban en su puesto y no tuvieron que dejarlo, porque sus hermanos levitas les prepararon todo.",q="¿Quién te ceba mate cuando tocás?",tags="#biblia #pascua #levitas #alabanza #curiosidadesdeguitarra",tt={"x":"companeros"})

v(527,"El Salmo 151 existe","pizarra","folk",
 "¡El Salmo ciento cincuenta y uno existe! La mayoría de las Biblias llega hasta el ciento cincuenta, pero la antigua traducción griega trae uno más. Ahí David cuenta que era el más chico de la casa, y que con sus manos se fabricó un instrumento. ¡Y apareció en una cueva del mar Muerto! ¿Te harías tu propia guitarra?",
 ["EL SALMO 151","EXISTE Y HABLA","DE UN LUTHIER"],"La mayoria","existe","¡151!",
 [(None,107),("David",159),("cueva",122)],[(None,"señala"),("existe","susto"),("La mayoria","explica"),("David","explica"),("cueva","festeja"),("harias","señala")],
 [("La mayoria","David","ESTÁ EN LA ANTIGUA","BIBLIA GRIEGA"),("David","aparecio","«MIS MANOS HICIERON","UN INSTRUMENTO»"),("aparecio","harias","Y EN UNA CUEVA","DEL MAR MUERTO")],
 ("harias","¿Te harías tu","propia guitarra?"),"der","fundido","notas","""
    k = P.fase(t, TT, ("dav", "cue"), 1.8)
    OS = (30, 58, 46)
    P.tit(tp, w, ("¿150? ¡151!", "HECHO A MANO", "EN UNA CUEVA")[k], COLOR, m=44)
    mad, mad2 = (206, 140, 78), (236, 180, 110)
    if k == 0:
        # rollo con la numeración que pasa de 150 a 151
        tp.rect(96, 104, 384, 346, fill=(244, 232, 200), outline=OS, w=4)
        for y in (104, 346):
            tp.rect(80, y - 13, 400, y + 13, fill=mad, outline=OS, w=4, r=12)
            for x in (70, 410):
                tp.circle(x, y, 12, fill=mad2, outline=OS, w=4)
        u = P.paso(t, TT, "gri", dur=0.6) if TT else smooth(min(1, (t % 1.8) / 0.9))
        for i, n in enumerate(("149", "150", "151")):
            y = 160 + i * 56
            if i == 2:
                if u > 0.02:
                    z = 1 + 0.08 * math.sin(t * 7)
                    tp.rect(118, y - 24, 118 + 244 * u, y + 24, fill=(230, 110, 50), r=8)
                    if u > 0.8:
                        tp.text(182, y, "151", "arialblack", 36 * z, WHITE)
                        for e in range(3):
                            tp.line([(236, y - 12 + e * 12), (330 + 12 * ((e * 2) % 3) / 2, y - 12 + e * 12)], 5, (255, 224, 190))
            else:
                tp.text(182, y, n, "arialblack", 32, (110, 80, 50))
                for e in range(3):
                    tp.line([(236, y - 12 + e * 12), (324 + 14 * ((e + i) % 3) / 2, y - 12 + e * 12)], 4, (176, 150, 110))
    elif k == 1:
        # David arma la lira pieza por pieza
        v_ = ((t - TT["dav"]) / max(1.0, TT["cue"] - TT["dav"]) * 1.25) if TT else (t % 1.8) / 1.5
        v_ = max(0, min(1, v_))
        tp.rect(40, 326, 440, 346, fill=mad, outline=OS, w=4)
        for x in (76, 404):
            tp.rect(x - 9, 346, x + 9, 362, fill=(150, 98, 54), outline=OS, w=3)
        cx, cy = 300, 324

        def pz(i):
            return smooth(max(0, min(1, v_ * 5.2 - i)))
        a = pz(0)
        tp.poly([(cx + p * 1.2, cy + q * 1.2 - 130 * (1 - a)) for p, q in P.suave([(-58, 0), (-66, -42), (-30, -62), (30, -62), (66, -42), (58, 0)])], fill=mad2, outline=OS, w=5) if a > 0 else None
        for i, d in ((1, -1), (2, 1)):
            a = pz(i)
            if a > 0:
                o = 120 * (1 - a) * d
                pts = [(cx + d * 48 + o, cy - 66), (cx + d * 82 + o, cy - 130), (cx + d * 62 + o, cy - 204)]
                tp.line(P.suave(pts + pts[::-1])[:13], 20, OS)
                tp.line(P.suave(pts + pts[::-1])[:13], 12, mad)
        a = pz(3)
        if a > 0:
            y = cy - 200 - 60 * (1 - a)
            tp.line([(cx - 84, y), (cx + 84, y)], 19, OS)
            tp.line([(cx - 82, y), (cx + 82, y)], 11, mad2)
        a = pz(4)
        for i in range(7):
            if a * 7 > i:
                am = 3 * math.sin(t * 38 + i)
                x = cx - 45 + i * 15
                tp.line([(x, cy - 198), ((x + cx - 27 + i * 9) / 2 + am, cy - 120), (cx - 27 + i * 9, cy - 42)], 3, WHITE)
        if v_ > 0.95:
            P.notas(tp, t, 380, 430, 200, 100, 3, COLOR, 0.8)
        # David, chico
        x, y = 112, 326
        g = abs(math.sin(t * 8)) if v_ < 0.95 else 0
        P.monigote(tp, x, y, 1.14, (220, 110, 80), pelo=(150, 78, 40), brazos=(24, 86 - 46 * g), boca=0, pant=(150, 98, 54))
        q = math.radians(86 - 46 * g)
        hx, hy = x + 1.14 * (18 + 36 * math.sin(q)), y - 1.14 * 84 + 1.14 * 36 * math.cos(q)
        f = P.giro(hx, hy, 1, 40 - 50 * g)
        tp.line([f(0, 4), f(0, -40)], 9, OS)
        tp.line([f(0, 4), f(0, -40)], 5, mad2)
        tp.poly([f(-16, -50), f(16, -50), f(16, -34), f(-16, -34)], fill=(190, 196, 206), outline=OS, w=3)
    else:
        # la cueva con las vasijas
        tp.poly(P.suave([(60, 346), (74, 220), (130, 128), (240, 100), (350, 128), (406, 220), (420, 346)]), fill=(150, 112, 78), outline=TIZA, w=4)
        tp.poly(P.suave([(112, 344), (124, 246), (170, 172), (240, 150), (310, 172), (356, 246), (368, 344)]), fill=(44, 34, 34), outline=TIZA, w=3)
        lx = 240 + 60 * math.sin(t * 1.6)
        tp.poly([(240, 164), (lx - 66, 342), (lx + 66, 342)], fill=(92, 74, 52))
        for i, (x, s) in enumerate(((166, 0.86), (316, 0.9), (240, 1.12))):
            y = 342
            tp.poly(P.suave([(x - 22 * s, y), (x - 36 * s, y - 44 * s), (x - 24 * s, y - 88 * s), (x - 15 * s, y - 98 * s), (x + 15 * s, y - 98 * s), (x + 24 * s, y - 88 * s), (x + 36 * s, y - 44 * s), (x + 22 * s, y)]), fill=(206, 130, 84), outline=OS, w=4)
            tp.line([(x - 31 * s, y - 62 * s), (x + 31 * s, y - 62 * s)], 5, (236, 176, 120))
            if i == 2:
                sb = 26 + 8 * math.sin(t * 2.4)
                tp.rect(x - 14, y - 110 - sb, x + 14, y - 100, fill=(244, 232, 200), outline=OS, w=3)
                for e in range(3):
                    tp.line([(x - 8, y - 104 - sb + e * 9), (x + 8, y - 104 - sb + e * 9)], 2.4, (150, 116, 80))
                P.rayos(tp, x, y - 126, 40, 54, 12, COLOR, t, 5)
            else:
                tp.ellipse(x - 18 * s, y - 106 * s, x + 18 * s, y - 92 * s, fill=(180, 104, 66), outline=OS, w=3)
""",size=66,sfx="magia",tit="El Salmo 151 existe 📜🎸",alts=("El salmo donde David se hace su instrumento","El salmo que casi ninguna Biblia trae"),
 desc="La Septuaginta, la antigua traducción griega, incluye un Salmo 151, que las iglesias ortodoxas conservan. En él David dice que sus manos hicieron un instrumento. En las cuevas de Qumrán apareció una versión en hebreo.",q="¿Te harías tu propia guitarra?",tags="#biblia #salmos #luthier #reydavid #curiosidadesdeguitarra",tt={"gri":"griega","dav":"David","cue":"cueva"})
