v(416,"La canción que suena sola en el desierto","naranja","pop",
 "¡Alguien dejó sonando Africa, de Toto, en el medio del desierto! Un artista, Max Siedentopf, puso seis parlantes en el Namib, con energía solar, y un reproductor que solo tiene ese tema. ¿Dónde está? No lo quiso decir. ¿Qué canción dejarías sonando para siempre?",
 ["DEJÓ SONANDO UN","TEMA SIN PARAR","EN EL DESIERTO"],"artista","desierto","¡DESIERTO!",
 [(None,94),("solar",106),("Donde",123)],[(None,"señala"),("desierto","susto"),("artista","explica"),("solar","explica"),("Donde","festeja"),("Que cancion","señala")],
 [("artista","solar","MAX SIEDENTOPF:","6 PARLANTES"),("solar","Donde","ENERGÍA SOLAR Y","UN SOLO TEMA"),("Donde","Que cancion","EL LUGAR EXACTO ES","UN SECRETO")],
 ("Que cancion","¿Qué canción","dejarías vos?"),"izq","barrido","notas","""
    P.tit(tp, w, "REPETIR… PARA SIEMPRE", AC, m=35)
    B = (66, 34, 18)
    tp.rect(28, 80, 452, 362, fill=(255, 212, 140))
    tp.rect(28, 80, 452, 128, fill=(255, 190, 120))
    P.rayos(tp, 362, 138, 40, 54 + 5 * math.sin(t * 4), 14, (255, 242, 200), t, 6)
    tp.circle(362, 138, 34, fill=(255, 246, 214))
    D = lambda y, a, f, p, c: tp.poly([(28, 362)] + [(28 + i * 21.2, y + a * math.sin(i * f + p)) for i in range(21)] + [(452, 362)], fill=c)
    D(206, 20, 0.34, 0.4, (240, 160, 88))
    D(244, 16, 0.42, 2.2, (228, 138, 66))
    for j, (x, y, s) in enumerate(((92, 236, 0.8), (232, 218, 0.7), (344, 240, 0.8))):
        for k in range(3):
            u = (t * 0.9 + k / 3 + j * 0.2) % 1
            c = P.lerp3((255, 250, 230), (255, 206, 132), u)
            for a in ((200, 250), (290, 340)):
                tp.arc(x, y - 6, (26 + 38 * u) * s + 8, a[0], a[1], 4, c)
        b = 1 + 0.05 * math.sin(t * 13 + j)
        tp.rect(x - 15 * s, y + 24 * s, x + 15 * s, y + 92 * s, fill=(250, 246, 238), outline=B, w=3)
        tp.rect(x - 26 * s * b, y - 34 * s * b, x + 26 * s * b, y + 26 * s, fill=(46, 44, 56), outline=B, w=3, r=5)
        tp.circle(x, y + 4 * s, 16 * s * b, fill=(120, 124, 140), outline=(20, 20, 28), w=3)
        tp.circle(x, y - 21 * s, 7 * s, fill=(120, 124, 140))
    D(306, 10, 0.5, 1.0, (212, 118, 52))
    f = P.giro(108, 326, 1, -14)
    tp.line([(108, 330), (108, 356)], 7, B)
    tp.poly([f(-62, -24), f(62, -24), f(62, 24), f(-62, 24)], fill=(40, 84, 160), outline=B, w=4)
    for i in range(1, 4):
        tp.line([f(-62 + i * 31, -22), f(-62 + i * 31, 22)], 3, (150, 190, 240))
    tp.line([f(-60, 0), f(60, 0)], 3, (150, 190, 240))
    tp.line([(164, 330), (206, 338), (232, 334)], 5, B)
    tp.rect(230, 302, 420, 354, fill=(250, 246, 238), outline=B, w=5, r=10)
    tp.text(338, 322, "AFRICA", "arialblack", 23, AC)
    p = (t * 0.22) % 1
    tp.rect(300, 338, 404, 344, fill=(226, 214, 200), r=3)
    tp.rect(300, 338, 300 + 104 * p, 344, fill=AC, r=3)
    q = t * 160
    tp.arc(264, 328, 14, q, q + 290, 5, B)
    a = math.radians(q + 290)
    x, y = 264 + 14 * math.cos(a), 328 + 14 * math.sin(a)
    g = P.giro(x, y, 1, q + 290 + 90)
    tp.poly([g(9, 0), g(-5, -8), g(-5, 8)], fill=B)
""",size=66,sfx="magia",tit="Dejó sonando Africa en el desierto… para siempre 🏜️🎶",alts=("El tema que suena solo en el Namib","Seis parlantes, energía solar y un secreto"),
 desc="En 2018, el artista Max Siedentopf instaló en el desierto del Namib seis parlantes y un reproductor con un solo tema: Africa, de Toto, con energía solar. Nunca reveló el lugar exacto.",q="¿Qué canción dejarías sonando para siempre?",tags="#toto #africatoto #musica #guitarra #curiosidadesdeguitarra")

v(417,"El hit que fracasó dos veces","violeta","pop",
 "¡Take On Me fracasó dos veces antes de ser número uno! La primera versión de a-ha vendió apenas trescientos discos. La regrabaron, y nada. La tercera vez hicieron un video que mezclaba dibujos y actores… ¡y llegó a la cima! ¿Vos cuántas veces intentás antes de rendirte?",
 ["ESTE HIT FRACASÓ","DOS VECES ANTES","DE EXPLOTAR"],"primera","fracaso","¡FRACASÓ!",
 [(None,86),("regrabaron",141),("tercera",104)],[(None,"señala"),("fracaso","susto"),("primera","explica"),("regrabaron","explica"),("tercera","festeja"),("Vos","señala")],
 [("primera","regrabaron","PRIMER INTENTO:","300 DISCOS"),("regrabaron","tercera","SEGUNDO INTENTO:","NADA"),("tercera","Vos","EL VIDEO DIBUJADO:","¡NÚMERO 1!")],
 ("Vos","¿Cuántas veces","lo intentás?"),"der","persiana","luces","""
    c = t % 4.8
    if TT:
        c = min(t % 2.4, 1.19) if t < TT["b"] - 0.1 else min(1.3 + t - TT["b"], 2.09) if t < TT["c"] - 0.1 else min(2.2 + t - TT["c"], 4.7)
    n = 0 if c < 1.2 else 1 if c < 2.1 else 2
    P.tit(tp, w, "INTENTO %d" % (n + 1), AC)
    B, gr = (30, 28, 40), (120, 120, 128)
    tp.rect(30, 80, 450, 362, fill=(246, 244, 238))
    tp.rect(46, 96, 290, 346, outline=B, w=6)
    d = int(t * 8) % 3
    for i in range(13):
        x = 58 + i * 18 + d
        tp.line([(x, 104 + (i * 13) % 20), (max(54, x - 26), 150 + (i * 17) % 26)], 2, (196, 196, 202))
    for i in range(9):
        tp.line([(58 + i * 25 + d, 336), (76 + i * 25 + d, 322)], 2, (196, 196, 202))
    m = 0
    if n == 2:
        m = smooth(min(1, (c - 2.1) / 0.5))
    P.monigote(tp, 150 + d, 340, 1.5, (222, 222, 226), pelo=(110, 110, 118), piel=(244, 244, 244), brazos=(16, 88) if n == 2 else (14, 14), borde=(60, 60, 70), pant=(170, 170, 178))
    y0 = 340 - 82 * 1.5
    if n < 2:
        tp.text(372, 150, ("300", "NADA")[n], "arialblack", (56, 44)[n], B)
        tp.text(372, 194, ("DISCOS", "DE NADA")[n], "arialblack", (28, 25)[n], gr)
        k = min(1, (c - (0.35, 1.45)[n]) / 0.12)
        if k > 0:
            s = 44 * k
            for a in (-1, 1):
                tp.line([(372 - s, 278 - a * s), (372 + s, 278 + a * s)], 20, (222, 40, 60))
    else:
        x1 = 200 + 150 * m
        tp.line([(180, y0), (min(290, x1), y0 + 4)], 23, (60, 60, 70))
        tp.line([(180, y0), (min(290, x1), y0 + 4)], 16, (222, 222, 226))
        if x1 > 290:
            tp.line([(290, y0 + 4), (x1, y0 + 2)], 23, B)
            tp.line([(290, y0 + 4), (x1, y0 + 2)], 16, (60, 120, 220))
            tp.circle(x1 + 8, y0 + 2, 13, fill=(240, 194, 156), outline=B, w=4)
            for a, b in ((-60, -40), (-20, -44), (20, 44), (60, 40)):
                tp.line([(290 + a * 0.12, y0 + b * 0.5), (290 + a * 0.4, y0 + b * 1.1)], 5, AC)
        P.monigote(tp, 404, 346, 1.18, (236, 80, 130), pelo=(120, 70, 40), brazos=(82 * m + 10, 14), boca=0.5 * m)
        if c > 2.7:
            q = 1 + 0.08 * math.sin(t * 8)
            P.rayos(tp, 372, 140, 44 * q, 58 * q, 12, (255, 196, 60), t, 6)
            tp.circle(372, 140, 40 * q, fill=(255, 206, 70), outline=B, w=4)
            tp.text(372, 142, "N° 1", "arialblack", 27, B)
""",size=66,sfx="boom",tit="Este hit fracasó DOS veces antes de explotar 📈🎶",alts=("300 discos y después, número 1","El video dibujado que cambió todo"),
 desc="La primera versión de Take On Me, de a-ha, vendió unos 300 discos en el Reino Unido. La regrabaron y tampoco. Con el video que mezclaba lápiz y actores llegó al número 1 en Estados Unidos en octubre de 1985.",q="¿Cuántas veces lo intentás antes de rendirte?",tags="#aha #takeonme #musicade los80 #guitarra #curiosidadesdeguitarra".replace("musicade los80","musicadelos80"),tt={'b': 'regrabaron', 'c': 'tercera'})

v(418,"La primera canción de una computadora","cian","lofi",
 "¿Cuál fue la primera canción que cantó una computadora? ¡Una de una bicicleta! Daisy Bell, en mil novecientos sesenta y uno, en los laboratorios Bell. Arthur Clarke la escuchó, y la puso en la película dos mil uno: la canta HAL cuando lo apagan. ¿Te da ternura o miedo?",
 ["UNA MÁQUINA","CANTÓ ESTO","EN 1961"],"Daisy","bicicleta","¡UNA BICI!",
 [(None,111),("Arthur",104),("canta",78)],[(None,"señala"),("bicicleta","susto"),("Daisy","explica"),("Arthur","explica"),("canta","festeja"),("Te da","señala")],
 [("Daisy","Arthur","DAISY BELL,","AÑO 1961"),("Arthur","canta HAL","CLARKE LA ESCUCHÓ Y","LA LLEVÓ AL CINE"),("canta HAL","Te da","LA CANTA HAL","CUANDO LO APAGAN")],
 ("Te da","¿Te da ternura","o miedo?"),"izq","circulo","luces","""
    P.tit(tp, w, "DAISY, DAISY…", AC)
    B = (12, 14, 22)
    tp.rect(34, 88, 214, 354, fill=(206, 214, 222), outline=B, w=5, r=8)
    tp.rect(46, 100, 202, 186, fill=(40, 50, 70), outline=B, w=3, r=6)
    for x in (86, 162):
        tp.circle(x, 143, 32, fill=(232, 236, 242), outline=B, w=3)
        for j in range(3):
            q = t * 3 + j * 2.094
            tp.circle(x + 17 * math.cos(q), 143 + 17 * math.sin(q), 8, fill=(40, 50, 70))
        tp.circle(x, 143, 6, fill=(230, 80, 60))
    for r in range(4):
        for k in range(8):
            on = math.sin(t * 7 + r * 2.3 + k * 1.7) > 0.1
            tp.circle(58 + k * 19, 206 + r * 18, 6, fill=((255, 90, 70), (255, 206, 80), (90, 220, 130), (70, 200, 255))[r] if on else (120, 130, 146))
    tp.rect(52, 280, 196, 340, fill=B, r=8)
    for i in range(16):
        a = 4 + 20 * abs(math.sin(t * 9 + i * 0.9)) * abs(math.sin(t * 2.2))
        tp.line([(62 + i * 8.3, 310 - a), (62 + i * 8.3, 310 + a)], 5, AC)
    tp.poly([(214, 236), (246, 250), (214, 262)], fill=(255, 255, 255))
    tp.rect(238, 92, 448, 352, fill=WHITE, outline=B, w=4, r=20)
    tp.rect(250, 316, 436, 322, fill=(180, 200, 190))
    x0 = 0
    y = 284 + 2 * math.sin(t * 8)
    for x in (286, 400):
        tp.circle(x, y, 30, outline=B, w=6)
        for j in range(4):
            q = t * 6 + j * math.pi / 4
            tp.line([(x - 27 * math.cos(q), y - 27 * math.sin(q)), (x + 27 * math.cos(q), y + 27 * math.sin(q))], 2, (150, 160, 174))
    rojo = (230, 70, 80)
    tp.line([(286, y), (320, y), (306, y - 48), (286, y)], 6, rojo)
    tp.line([(320, y), (362, y), (354, y - 48), (306, y - 48)], 6, rojo)
    tp.line([(320, y), (354, y - 48), (388, y - 46), (400, y)], 6, rojo)
    tp.line([(362, y), (388, y - 46)], 6, rojo)
    for x in (304, 352):
        tp.line([(x, y - 48), (x - 3, y - 62)], 5, B)
        tp.line([(x - 14, y - 64), (x + 8, y - 64)], 8, B)
    tp.line([(388, y - 46), (384, y - 70), (370, y - 76)], 5, B)
    tp.poly([(388, y - 62), (430, y - 62), (424, y - 36), (394, y - 36)], fill=(214, 164, 100), outline=B, w=3)
    for j, (x, yy, r) in enumerate(((396, -76, 13), (420, -80, 14), (408, -98, 14))):
        for k in range(8):
            q = k * math.pi / 4 + t * 0.6 * (1 if j % 2 else -1)
            tp.circle(x + r * 0.72 * math.cos(q), y + yy + r * 0.72 * math.sin(q), r * 0.36, fill=(255, 255, 255), outline=(150, 160, 190), w=1.6)
        tp.circle(x, y + yy, r * 0.42, fill=(255, 196, 50))
    P.notas(tp, t, 262, 356, 196, 122, 3, (40, 130, 200), 0.8)
""",size=66,sfx="magia",tit="La primera canción que cantó una computadora 🤖🎶",alts=("De Daisy Bell a HAL 9000","1961: la máquina que aprendió a cantar"),
 desc="En 1961, una computadora IBM de los laboratorios Bell cantó Daisy Bell. Arthur C. Clarke la escuchó y por eso HAL 9000 la canta cuando lo desconectan en 2001: Odisea del espacio.",q="¿Te da ternura o miedo?",tags="#daisybell #2001odiseadelespacio #computadoras #musica #curiosidadesdeguitarra")

v(419,"El concierto para 2.292 plantas","verde","vals",
 "¡El teatro estaba lleno, y el público eran plantas! En junio de dos mil veinte, el Liceu de Barcelona reabrió con un cuarteto de cuerdas… ¡para más de dos mil macetas! Una en cada butaca. Después las regalaron al personal de salud. ¿Qué tema le pondrías a tu planta?",
 ["TEATRO LLENO…","¡Y EL PÚBLICO","ERAN PLANTAS!"],"junio","plantas","¡PLANTAS!",
 [(None,91),("macetas",156),("regalaron",121)],[(None,"señala"),("plantas","susto"),("junio","explica"),("macetas","festeja"),("regalaron","explica"),("Que tema","señala")],
 [("junio","macetas","LICEU DE BARCELONA,","JUNIO DE 2020"),("macetas","regalaron","2.292 PLANTAS:","UNA POR BUTACA"),("regalaron","Que tema","DESPUÉS, PARA EL","PERSONAL DE SALUD")],
 ("Que tema","¿Qué tema le","pondrías?"),"der","fundido","hojas","""
    P.tit(tp, w, "PÚBLICO VERDE", AC)
    B = (40, 22, 24)
    tp.rect(28, 80, 452, 362, fill=(92, 26, 34))
    tp.rect(28, 80, 452, 172, fill=(255, 224, 160))
    for d in (0, 1):
        for i in range(4):
            x = 34 + i * 13 if d == 0 else 446 - i * 13
            tp.line([(x, 80), (x + (3 if d == 0 else -3) * math.sin(t + i), 172)], 13, (190, 40, 50) if i % 2 else (160, 28, 40))
    tp.rect(28, 168, 452, 182, fill=(196, 140, 70), outline=B, w=3)
    for j, x in enumerate((134, 200, 280, 346)):
        P.monigote(tp, x, 170, 0.56, (40, 40, 52), pelo=((60, 40, 30), (200, 150, 80), (30, 26, 30), (130, 70, 40))[j], brazos=(60, 74))
        m = 7 * math.sin(t * 5 + j)
        s = 1 if j < 3 else 1.5
        f = P.giro(x + 13, 130 if j < 3 else 138, 0.62 * s, -28 if j < 3 else -6)
        tp.poly(P.suave([f(-20, -9), f(-8, -7), (f(0, -5)), f(8, -8), f(20, -10), f(24, 0), f(20, 10), f(8, 8), f(0, 5), f(-8, 7), f(-20, 9), f(-25, 0)]), fill=(186, 96, 44), outline=B, w=2)
        tp.line([f(22, 0), f(46, 0)], 4, B)
        tp.line([(x - 8 + m, 118 if j < 3 else 134), (x + 34 + m, 142 if j < 3 else 146)], 2.4, (250, 246, 236))
    P.notas(tp, t, 96, 384, 126, 92, 4, (200, 60, 50), 0.42)
    for r, (y, s, n) in enumerate(((232, 0.72, 7), (290, 0.9, 6), (358, 1.1, 5))):
        for i in range(n):
            x = 240 + (i - (n - 1) / 2) * 68 * s * (1.1 if r else 1.06)
            if not 28 + 24 * s < x < 452 - 24 * s:
                continue
            tp.rect(x - 27 * s, y - 42 * s, x + 27 * s, y, fill=(214, 50, 60), outline=B, w=3, r=9 * s)
            tp.poly([(x - 15 * s, y - 36 * s), (x + 15 * s, y - 36 * s), (x + 11 * s, y - 10 * s), (x - 11 * s, y - 10 * s)], fill=(222, 130, 70), outline=B, w=3)
            v = 6 * s * math.sin(t * 2.6 + r + i * 0.5)
            tipo = (i * 3 + r * 2) % 3
            y1 = y - 36 * s
            if tipo == 0:
                for a in (-52, -26, 0, 26, 52):
                    q = math.radians(a - 90) + v * 0.02
                    xe, ye = x + 32 * s * math.cos(q) + v * 0.5, y1 + 32 * s * math.sin(q)
                    n0 = (-math.sin(q) * 6 * s, math.cos(q) * 6 * s)
                    xm, ym = (x + xe) / 2, (y1 + ye) / 2
                    tp.poly([(x, y1), (xm + n0[0], ym + n0[1]), (xe, ye), (xm - n0[0], ym - n0[1])], fill=(90, 190, 90) if a % 52 else (60, 150, 74))
            elif tipo == 1:
                tp.line([(x, y1), (x + v * 0.4, y1 - 22 * s)], 4 * s, (60, 130, 60))
                for a, b in ((-10, -14), (10, -18), (0, -30), (-12, -28), (12, -30)):
                    tp.circle(x + a * s + v * 0.6, y1 + b * s, 9 * s, fill=(120, 206, 90) if a > 0 else (80, 176, 80))
            else:
                tp.rect(x - 8 * s, y1 - 30 * s, x + 8 * s, y1 + 2, fill=(70, 160, 96), outline=(30, 90, 56), w=2, r=8 * s)
                for d in (-1, 1):
                    tp.line([(x + d * 7 * s, y1 - 10 * s), (x + d * 16 * s, y1 - 12 * s), (x + d * 16 * s, y1 - 22 * s)], 6 * s, (70, 160, 96))
                tp.circle(x, y1 - 32 * s, 5 * s, fill=(255, 130, 170))
""",size=66,sfx="magia",tit="Teatro lleno… ¡y el público eran plantas! 🪴🎻",alts=("El concierto para 2.292 macetas","La función más silenciosa del mundo"),
 desc="El 22 de junio de 2020, el Gran Teatre del Liceu de Barcelona reabrió con un cuarteto que tocó Crisantemi, de Puccini, para 2.292 plantas, una por butaca. Después las regalaron a trabajadores de la salud.",q="¿Qué tema le pondrías a tu planta?",tags="#plantas #concierto #musica #violin #curiosidadesdeguitarra")

v(420,"La música que te hace gastar","naranja","bossa",
 "¡El supermercado te cambia la velocidad con la música! Un investigador, Ronald Milliman, lo probó en mil novecientos ochenta y dos: con música lenta, la gente caminaba más despacio… ¡y compraba más! Con música rápida, salía antes. La próxima vez, prestá atención. ¿Qué música suena en el tuyo?",
 ["ESTA MÚSICA TE","HACE GASTAR MÁS","EN EL SÚPER"],"investigador","musica","¡OJO!",
 [(None,137),("lenta",102),("rapida",134)],[(None,"señala"),("musica","susto"),("investigador","explica"),("lenta","explica"),("rapida","festeja"),("Que musica","señala")],
 [("investigador","lenta","UN EXPERIMENTO","DE 1982"),("lenta","rapida","MÚSICA LENTA:","CAMINÁS Y COMPRÁS MÁS"),("rapida","Que musica","MÚSICA RÁPIDA:","SALÍS ANTES")],
 ("Que musica","¿Qué suena","en tu súper?"),"izq","barrido","notas","""
    c, x_ = t if TT else t % 5.6, TT.get("x", 3.4)
    len_ = c < x_
    P.tit(tp, w, "MÚSICA LENTA" if len_ else "MÚSICA RÁPIDA", AC if len_ else (200, 40, 50))
    B = (54, 30, 20)
    tp.rect(28, 80, 452, 362, fill=(255, 240, 214))
    vel = 42 if len_ else 250
    s = c * 42 if len_ else x_ * 42 + (c - x_) * 250
    for r, y in enumerate((158, 224)):
        for i in range(12):
            x = 28 + (i * 44 - s * 0.7) % 528 - 50
            if 34 < x < 418:
                a = (i * 7 + r * 3) % 5
                col = ((226, 70, 60), (60, 140, 210), (90, 180, 90), (250, 190, 60), (170, 100, 200))[a]
                if a % 2:
                    tp.rect(x, y - 36, x + 28, y - 2, fill=col, outline=B, w=3, r=3)
                    tp.rect(x + 5, y - 26, x + 23, y - 14, fill=WHITE)
                else:
                    tp.rect(x + 3, y - 30, x + 25, y - 2, fill=col, outline=B, w=3, r=7)
                    tp.rect(x + 9, y - 40, x + 19, y - 28, fill=col, outline=B, w=3)
        tp.rect(28, y - 2, 452, y + 8, fill=(196, 140, 84))
    tp.rect(28, 330, 452, 362, fill=(214, 206, 196))
    for i in range(6):
        x = 28 + (i * 88 - s) % 528 - 60
        a, b = max(30, x), min(450, x + 40)
        if b > a:
            tp.line([(a, 348), (b, 348)], 4, (180, 170, 158))
    b = 2 * math.sin(t * (5 if len_ else 22))
    P.monigote(tp, 128, 354, 1.02, (70, 130, 200), brazos=(20 + 10 * b, 72))
    x0 = 178
    n = min(9, int(c / 3.2 * 9) + 1) if len_ else 2
    for i in range(n):
        a, r = i % 4, i // 4
        col = ((226, 70, 60), (90, 180, 90), (250, 190, 60), (60, 140, 210), (170, 100, 200))[i % 5]
        x, y = x0 + 40 + a * 30 + (12 if r % 2 else 0), 288 - r * 28 + b
        if i % 3 == 0:
            tp.circle(x + 6, y, 15, fill=col, outline=B, w=3)
        else:
            tp.rect(x - 9, y - 16, x + 19, y + 14, fill=col, outline=B, w=3, r=3)
    tp.line([(x0 - 8, 262 + b), (x0 + 16, 262 + b), (x0 + 34, 324 + b), (x0 + 142, 324 + b)], 7, B)
    tp.poly([(x0 + 18, 268 + b), (x0 + 172, 276 + b), (x0 + 152, 318 + b), (x0 + 32, 318 + b)], outline=B, w=6)
    for i in range(1, 6):
        tp.line([(x0 + 18 + i * 25, 270 + b), (x0 + 32 + i * 20, 316 + b)], 3, B)
    tp.line([(x0 + 26, 292 + b), (x0 + 160, 296 + b)], 3, B)
    for x in (x0 + 48, x0 + 134):
        tp.circle(x, 342, 11, fill=(60, 60, 70), outline=B, w=3)
    tp.rect(388, 84, 446, 122, fill=(60, 58, 72), outline=B, w=3, r=6)
    tp.circle(417, 103, 14 + b * 0.6, fill=(170, 174, 190), outline=(20, 20, 28), w=3)
    for j in range(3 if not len_ else 2):
        u = (t * (0.35 if len_ else 1.3) + j / 3) % 1
        P.nota(tp, 376 - 90 * u, 118 + 16 * math.sin(u * 6 + j), 0.62, P.lerp3(AC if len_ else (200, 40, 50), (255, 240, 214), u))
    tp.rect(362, 254, 450, 314, fill=WHITE, outline=B, w=4, r=8)
    tp.text(406, 271, "TOTAL", "arialblack", 15, B)
    tp.text(406, 296, "$%d" % (n * 13), "arialblack", 27, (200, 40, 50) if len_ else (40, 150, 70))
""",size=66,sfx="boom",tit="Esta música te hace gastar más en el súper 🛒🎶",alts=("Por qué el supermercado pone música lenta","El experimento que cambió los súper"),
 desc="En 1982, Ronald Milliman comparó música lenta y rápida durante nueve semanas en un supermercado. Con la lenta, la gente caminaba más despacio y las ventas subían.",q="¿Qué música suena en tu súper?",tags="#musica #supermercado #psicologia #marketing #curiosidadesdeguitarra",tt={'x': 'Con musica rapida'})

v(421,"La ruta que toca música… desafinada","azul","folk",
 "¡En California hay una ruta que toca música con las ruedas! Según la distancia entre ranuras, cambia la nota: al pasar, suena la obertura de Guillermo Tell. Pero los que la hicieron midieron mal las ranuras… ¡y suena desafinada! Todos van a escucharla. ¿La recorrerías con la ventanilla baja?",
 ["ESTA RUTA TOCA","MÚSICA CON LAS","RUEDAS DEL AUTO"],"distancia","ruedas","¡CANTA SOLA!",
 [(None,106),("Guillermo",94),("midieron",130)],[(None,"señala"),("ruedas","susto"),("distancia","explica"),("Guillermo","festeja"),("midieron","explica"),("recorrerias","señala")],
 [("distancia","Guillermo","LAS RANURAS DEL","ASFALTO DAN LA NOTA"),("Guillermo","midieron","SUENA LA OBERTURA DE","GUILLERMO TELL"),("midieron","recorrerias","MIDIERON MAL:","¡DESAFINADA!")],
 ("recorrerias","¿La","recorrerías?"),"der","circulo","notas","""
    P.tit(tp, w, "RUTA DESAFINADA", AC, m=40)
    B = (26, 32, 50)
    tp.rect(28, 80, 452, 362, fill=(255, 222, 170))
    tp.circle(120, 150, 32, fill=(255, 246, 210))
    s = t * 190
    M = lambda y, a, f, v, c: tp.poly([(28, 300)] + [(28 + i * 10.6, y - a * abs(math.sin((i * 10.6 + s * v) * f))) for i in range(41)] + [(452, 300)], fill=c)
    M(230, 62, 0.012, 0.10, (232, 158, 112))
    M(256, 40, 0.017, 0.22, (206, 118, 84))
    tp.rect(28, 256, 452, 362, fill=(226, 176, 112))
    for i in range(3):
        x = 28 + (i * 190 - s * 0.6) % 570 - 60
        if 46 < x < 430:
            tp.line([(x, 268), (x, 222)], 14, (70, 140, 80))
            tp.line([(x - 15, 236), (x - 15, 250), (x, 250)], 9, (70, 140, 80))
            tp.line([(x + 15, 230), (x + 15, 244), (x, 244)], 9, (70, 140, 80))
    tp.rect(28, 276, 452, 356, fill=(78, 82, 98))
    tp.line([(28, 280), (452, 280)], 4, (240, 240, 232))
    tp.line([(28, 352), (452, 352)], 4, (240, 240, 232))
    x = -(s % 424)
    k = 0
    while x < 452:
        g = (11, 17, 23, 14, 20, 9)[k % 6]
        for j in range(int(70 / g) + 1):
            xx = x + j * g
            if 32 < xx < 448:
                tp.line([(xx, 318), (xx - 0, 348)], 3.4, (168, 174, 192))
        x += 70.67
        k += 1
    b = 1.8 * math.sin(t * 34)
    y = 300 + b
    tp.poly(P.suave([(132, y + 20), (126, y - 10), (156, y - 24), (182, y - 28), (206, y - 62), (290, y - 62), (318, y - 28), (362, y - 20), (372, y + 4), (368, y + 20)]), fill=(222, 56, 60), outline=B, w=5)
    tp.poly([(198, y - 30), (214, y - 54), (246, y - 54), (246, y - 30)], fill=(176, 220, 246), outline=B, w=4)
    tp.poly([(256, y - 30), (256, y - 54), (284, y - 54), (304, y - 30)], fill=(176, 220, 246), outline=B, w=4)
    tp.circle(278, y - 38, 10, fill=(240, 194, 156))
    tp.circle(360, y - 6, 8, fill=(255, 238, 160), outline=B, w=3)
    for x in (178, 322):
        tp.circle(x, 324, 23, fill=(40, 42, 54), outline=B, w=3)
        tp.circle(x, 324, 11, fill=(214, 220, 230))
        for j in range(3):
            q = t * 15 + j * 2.094
            tp.line([(x, 324), (x + 10 * math.cos(q), 324 + 10 * math.sin(q))], 3, (90, 96, 112))
    for j in range(4):
        u = (t * 0.62 + j / 4) % 1
        x, y = 156 - 104 * u + 6 * math.sin(u * 12 + j), 300 - 186 * u
        e = min(1, u * 5, (1 - u) * 5) * 0.85
        mal = j % 2
        if e > 0.1 and x > 44:
            P.nota(tp, x, y, e, (222, 56, 60) if mal else (30, 90, 200))
            if mal:
                tp.text(x + 28 * e, y - 40 * e, "#?!"[int(t * 5 + j) % 3], "arialblack", 21 * e, (222, 56, 60))
    tp.rect(306, 92, 442, 132, fill=(40, 130, 90), outline=WHITE, w=4, r=7)
    tp.text(374, 112, "PISÁ LA NOTA", "arialblack", 14.5, WHITE)
""",size=66,sfx="boom",tit="La ruta que toca música… ¡desafinada! 🚗🎶",alts=("Midieron mal y quedó desafinada","Guillermo Tell con las ruedas del auto"),
 desc="En Lancaster, California, hay un camino con ranuras que suenan como la obertura de Guillermo Tell al pasar en auto. Lo hicieron en 2008 para una publicidad, y un error en la distancia entre ranuras la dejó desafinada.",q="¿La recorrerías con la ventanilla baja?",tags="#rutamusical #california #musica #autos #curiosidadesdeguitarra")

v(422,"El Walkman era para dos","turquesa","pop",
 "¡El primer Walkman tenía dos entradas para auriculares! A Akio Morita, de Sony, le parecía de mala educación escuchar música solo. Por eso agregó un botón naranja: al apretarlo, bajaba la música y podían charlar. ¡Pero la gente prefirió escuchar sola! ¿Con quién compartías auriculares?",
 ["EL WALKMAN ERA","PARA ESCUCHAR","¡DE A DOS!"],"Morita","dos","¡PARA DOS!",
 [(None,141),("boton",97),("gente",134)],[(None,"señala"),("dos","susto"),("Morita","explica"),("boton","festeja"),("gente","explica"),("Con quien","señala")],
 [("Morita","boton","ESCUCHAR SOLO ERA","MALA EDUCACIÓN"),("boton","gente","BOTÓN NARANJA:","PARA CHARLAR"),("gente","Con quien","LA GENTE PREFIRIÓ","ESCUCHAR SOLA")],
 ("Con quien","¿Con quién los","compartías?"),"izq","persiana","notas","""
    P.tit(tp, w, "DOS ENTRADAS", AC, m=40)
    B, az = (18, 40, 48), (52, 92, 170)
    ch = t % 4 > 2.3
    for d, col, pel in ((-1, (236, 120, 90), (60, 40, 32)), (1, (120, 90, 190), (196, 130, 60))):
        x = 245 + d * 146
        m = 0 if ch else 3 * math.sin(t * 8)
        y = 356 - 116 * 1.2
        P.monigote(tp, x + m, 356, 1.2, col, pelo=pel, brazos=(18, 18), boca=(0.9 * abs(math.sin(t * 9 + d)) if ch and (int(t * 1.5) % 2 == (d > 0)) else 0))
        tp.arc(x + m, y - 2, 30, 190, 350, 7, B)
        for s in (-1, 1):
            tp.circle(x + m + s * 26, y + 4, 10, fill=(255, 140, 50), outline=B, w=3)
        tp.line([(x + m - d * 26, y + 14), (245 + d * 96, 262), (245 + d * 66, 176), (245 + d * 24, 92), (245 + d * 24, 108)], 4, B)
        if ch:
            tp.rect(x - 34, 94, x + 34, 140, fill=WHITE, outline=B, w=4, r=14)
            tp.poly([(x - 8, 138), (x + 10, 138), (x + 2, 160)], fill=WHITE)
            for k in range(3):
                tp.circle(x - 17 + k * 17, 117 - 4 * abs(math.sin(t * 7 + k)), 5, fill=B)
        else:
            P.nota(tp, x - 12 + 4 * math.sin(t * 5 + d), 140 - 6 * abs(math.sin(t * 4)), 0.8, AC)
    tp.rect(175, 104, 315, 352, fill=az, outline=B, w=5, r=12)
    tp.rect(175, 104, 315, 146, fill=(206, 214, 224), outline=B, w=5, r=12)
    for d in (-1, 1):
        tp.rect(245 + d * 24 - 8, 92, 245 + d * 24 + 8, 110, fill=(255, 206, 80), outline=B, w=3, r=3)
    k = 4 if ch else 0
    tp.rect(186, 116 + k, 210, 134 + k, fill=(255, 130, 30), outline=B, w=3, r=4)
    if ch:
        P.rayos(tp, 198, 128, 20, 32, 8, (255, 130, 30), t, 5)
    for j in range(3):
        tp.rect(228 + j * 27, 118, 248 + j * 27, 132, fill=(120, 130, 146), outline=B, w=3, r=3)
    tp.rect(188, 162, 302, 316, fill=(226, 234, 240), outline=B, w=4, r=8)
    tp.rect(198, 186, 292, 292, fill=(250, 244, 226), outline=B, w=3, r=5)
    tp.rect(204, 192, 286, 210, fill=(236, 110, 90))
    for x in (222, 268):
        tp.circle(x, 246, 15, fill=(40, 46, 60))
        for j in range(3):
            q = (0.6 if ch else 1) * t * 4 + j * 2.094
            tp.line([(x, 246), (x + 12 * math.cos(q), 246 + 12 * math.sin(q))], 4, WHITE)
    tp.rect(216, 272, 274, 288, fill=(170, 180, 190), outline=B, w=2)
    tp.text(245, 334, "1979", "arialblack", 22, WHITE)
""",size=66,sfx="boom",tit="El primer Walkman era para DOS personas 🎧🎧",alts=("El botón naranja que nadie usó","Escuchar solo era de mala educación"),
 desc="El primer Walkman, de 1979, tenía dos entradas de auriculares y un botón naranja que bajaba la música para charlar. A Akio Morita, cofundador de Sony, le parecía descortés escuchar solo. La gente lo usó… sola.",q="¿Con quién compartías auriculares?",tags="#walkman #sony #cassette #musica #curiosidadesdeguitarra")

v(423,"El sonido de cine que salió al azar","oro","epica",
 "¡El sonido más famoso del cine nació de números al azar! James Moorer programó treinta voces de computadora que arrancan desordenadas, y terminan en un acorde gigante. Una vez perdieron la grabación, quiso hacerla de nuevo… ¡y no le salió igual! ¿Lo escuchaste en el cine?",
 ["EL SONIDO MÁS","FUERTE DEL CINE","SALIÓ AL AZAR"],"James","azar","¡AL AZAR!",
 [(None,104),("terminan",113),("perdieron",111)],[(None,"señala"),("azar","susto"),("James","explica"),("terminan","festeja"),("perdieron","explica"),("escuchaste","señala")],
 [("James","terminan","SE LLAMA DEEP NOTE:","EL SONIDO DE THX"),("terminan","perdieron","30 VOCES TERMINAN EN","UN ACORDE GIGANTE"),("perdieron","escuchaste","SE PERDIÓ, Y NO LE","SALIÓ IGUAL")],
 ("escuchaste","¿Lo escuchaste","en el cine?"),"der","fundido","luces","""
    P.tit(tp, w, "DEL CAOS AL ACORDE", AC, m=38)
    B = (14, 12, 16)
    c = (t % 4.4) / 4.4
    p = min(1, c / 0.8)
    if TT:
        c, p = 0.5, 0.12 + 0.3 * t / TT["x"] if t < TT["x"] - 0.1 else min(1, 0.42 + (t - TT["x"] + 0.1) * 0.5) if t < TT["y"] else min(1, (t - TT["y"]) / 2.2)
    tp.rect(34, 80, 446, 300, fill=(20, 18, 34), outline=(120, 100, 60), w=5)
    N, X0, X1 = 26, 44, 436
    for i in range(N):
        a0 = 190 + 74 * math.sin(i * 2.4) * (0.5 + 0.5 * math.sin(i * 1.3))
        y1 = 98 + (i * 7 % 9) * 23
        pts = []
        for k in range(50):
            u = k / 49
            if u > p:
                break
            e = smooth(min(1, max(0, (u - 0.42) / 0.34)))
            y = a0 + (15 * math.sin(u * 17 + i * 1.7) + 11 * math.sin(u * 31 + i * 2.9)) * (1 - e)
            pts.append((X0 + (X1 - X0) * u, max(88, min(292, y * (1 - e) + y1 * e))))
        if len(pts) > 1:
            col = ((255, 208, 96), (255, 150, 80), (120, 190, 255), (240, 120, 160))[i % 4]
            if p >= 0.8:
                g = 4.6 + 2 * abs(math.sin(t * 10 + i))
            else:
                g = 3
            tp.line(pts, g, col)
    for f, (y, s, n) in enumerate(((336, 0.9, 8), (364, 1.0, 7))):
        for i in range(n):
            x = 240 + (i - (n - 1) / 2) * 54
            if 52 < x < 428:
                b = 2.2 * math.sin(t * 40 + i) if p >= 0.8 and c < 0.97 else 0
                tp.circle(x + b, y - 34 * s, 12 * s, fill=(88, 70, 60) if f == 0 else (60, 48, 44))
                tp.rect(x - 22 * s, y - 24 * s, x + 22 * s, min(364, y + 6), fill=(130, 34, 44) if f == 0 else (170, 44, 54), outline=B, w=3, r=8)
""",size=66,sfx="boom",tit="El sonido más fuerte del cine salió al azar 🎬🔊",alts=("30 voces y un acorde gigante","El sonido que no se pudo repetir"),
 desc="Se llama Deep Note y lo programó James A. Moorer en 1982 para THX: 30 voces que arrancan con alturas al azar y se ordenan en un acorde enorme. Cuando tuvo que regenerarlo, el azar no le dio el mismo resultado.",q="¿Lo escuchaste en el cine?",tags="#thx #cine #deepnote #musica #curiosidadesdeguitarra",tt={'x': 'terminan', 'y': 'perdieron'})
