v(432,"Lamento boliviano no es de los Enanitos","naranja","rock",
 "¡Lamento boliviano no es de los Enanitos Verdes! La escribieron Natalio Faingold y Dimi Bass para otra banda de Mendoza: Alcohol Etílico, en los años ochenta. Casi diez años después, los Enanitos hicieron su versión… ¡y la cantó todo el continente! ¿Vos conocías la original?",
 ["ESTE HIMNO DEL","ROCK NO ES DE","LOS ENANITOS"],"escribieron","Enanitos","¡NO ES DE ELLOS!",
 [(None,139),("Mendoza",96),("diez",103)],[(None,"señala"),("Enanitos","susto"),("escribieron","explica"),("Mendoza","explica"),("canto","festeja"),("Vos","señala")],
 [("escribieron","Mendoza","FAINGOLD Y BASS,","LOS AUTORES"),("Mendoza","diez","ALCOHOL ETÍLICO,","DE MENDOZA"),("diez","Vos","LOS ENANITOS,","AÑO 1994")],
 ("Vos","¿Conocías","la original?"),"izq","persiana","notas","""
    P.tit(tp, w, "LA MISMA CANCIÓN", AC, m=38)
    B = (58, 32, 20)
    tp.rect(28, 80, 452, 362, fill=(255, 214, 170))
    tp.circle(240, 176, 58, fill=(255, 240, 196))
    tp.poly([(28, 262), (90, 176), (128, 214), (196, 130), (240, 186), (290, 146), (352, 214), (396, 176), (452, 250), (452, 300), (28, 300)], fill=(176, 120, 140))
    for x, y in ((196, 130), (290, 146), (90, 176)):
        tp.poly([(x, y), (x - 20, y + 26), (x - 6, y + 20), (x + 4, y + 30), (x + 18, y + 23)], fill=WHITE)
    tp.rect(28, 262, 452, 362, fill=(150, 170, 90))
    for r, y in enumerate((276, 296)):
        for i in range(11):
            x = 46 + i * 39 + (18 if r else 0)
            if x < 440:
                tp.line([(x, y + 14), (x, y)], 4, (110, 72, 40))
                tp.circle(x, y - 4, 10, fill=(90, 140, 60))
                tp.circle(x + 4, y + 4, 4, fill=(120, 50, 130))
    u = P.paso(t, TT, "x", dur=0.5)
    for k, (cx, col, a, b, an) in enumerate(((132, (226, 70, 60), "ALCOHOL", "ETÍLICO", "AÑOS 80"), (348, (40, 150, 90), "ENANITOS", "VERDES", "1994"))):
        on = (u < 0.5) == (k == 0)
        s = 1.0 + (0.06 * abs(math.sin(t * 7)) if on else -0.06)
        y = 196 - (8 * abs(math.sin(t * 7)) if on else 0)
        tp.rect(cx - 82 * s, y - 62 * s, cx + 82 * s, y + 62 * s, fill=col, outline=B, w=5, r=12)
        tp.rect(cx - 70 * s, y - 52 * s, cx + 70 * s, y + 4 * s, fill=(255, 250, 238), outline=B, w=3, r=6)
        tp.text(cx, y - 37 * s, a, "arialblack", 19 * s, B)
        tp.text(cx, y - 13 * s, b, "arialblack", 19 * s, B)
        for d in (-1, 1):
            tp.circle(cx + d * 34 * s, y + 28 * s, 16 * s, fill=(250, 246, 236), outline=B, w=4)
            for j in range(3):
                q = (t * 6 if on else 0.4) + j * 2.094
                tp.line([(cx + d * 34 * s, y + 28 * s), (cx + d * 34 * s + 11 * s * math.cos(q), y + 28 * s + 11 * s * math.sin(q))], 4, B)
        tp.rect(cx - 52, 318, cx + 52, 350, fill=WHITE if not on else (255, 226, 90), outline=B, w=4, r=9)
        tp.text(cx, 334, an, "arialblack", 18, B)
        if on:
            P.notas(tp, t, cx - 60, cx + 60, y - 62, 92, 3, (200, 40, 50) if k == 0 else (20, 120, 70), 0.6)
    m = smooth(u)
    tp.line([(202, 334), (276, 334)], 6, B)
    tp.poly([(276, 322), (291, 334), (276, 346)], fill=B)
    tp.circle(206 + 62 * m, 334, 9, fill=(226, 70, 60), outline=B, w=3)
""",size=64,sfx="boom",tit="Lamento boliviano NO es de los Enanitos Verdes 🎸😮",alts=("La banda que la escribió primero","De Mendoza para todo el continente"),
 desc="Lamento boliviano la escribieron Natalio Faingold y Raúl «Dimi Bass» Gómez para Alcohol Etílico, una banda mendocina de los 80. Enanitos Verdes, también de Mendoza, la grabó en 1994 y la hizo famosa en todo el continente.",q="¿Conocías la original?",tags="#enanitosverdes #lamentoboliviano #rocknacional #guitarra #curiosidadesdeguitarra",tt={'x': 'Casi diez'})

v(433,"El profesor que escribió el himno del Mundial","cian","reggae",
 "¡El himno del Mundial lo escribió un profesor de catequesis! En dos mil veintiuno, Fernando Romero le cambió la letra a un tema de La Mosca. Lo cantó con amigos, se hizo viral, y la banda lo grabó. ¡Hasta Messi lo eligió! ¿Te lo sabés entero?",
 ["ESTE HIMNO LO","ESCRIBIÓ UN","PROFESOR"],"En dos mil","profesor","¡UN PROFE!",
 [(None,103),("amigos",115),("Messi",147)],[(None,"señala"),("profesor","susto"),("En dos mil","explica"),("amigos","explica"),("Messi","festeja"),("Te lo","señala")],
 [("En dos mil","amigos","FERNANDO ROMERO,","AÑO 2021"),("amigos","Messi","SE HIZO VIRAL Y","LA MOSCA LA GRABÓ"),("Messi","Te lo","LA FAVORITA","DE MESSI")],
 ("Te lo","¿Te lo sabés","entero?"),"der","circulo","luces","""
    P.tit(tp, w, "MUCHACHOS…", AC)
    B = (12, 14, 22)
    tp.rect(32, 82, 448, 362, fill=(36, 60, 104))
    for i in range(4):
        x = 86 + i * 103
        tp.poly([(x - 12, 82), (x + 12, 82), (x + 44, 210), (x - 44, 210)], fill=P.lerp3((36, 60, 104), (90, 130, 190), 0.4 + 0.3 * math.sin(t * 3 + i)))
        tp.rect(x - 22, 82, x + 22, 96, fill=(230, 240, 255), outline=B, w=3, r=4)
    ce, bl = (116, 190, 240), (250, 250, 252)
    pts = lambda dy: [(120 + i * 12, 118 + dy + 9 * math.sin(i * 0.5 - t * 6)) for i in range(21)]
    for k in range(3):
        tp.poly(pts(k * 30) + pts(k * 30 + 30)[::-1], fill=(ce, bl, ce)[k])
    x, y = 240, 163 + 9 * math.sin(10 * 0.5 - t * 6)
    P.rayos(tp, x, y, 9, 15, 12, (240, 180, 50), 0, 3)
    tp.circle(x, y, 9, fill=(255, 206, 70), outline=(200, 140, 30), w=2)
    tp.line([(118, 112), (118, 262)], 7, (190, 200, 214))
    for r, (yb, s, n) in enumerate(((286, 0.62, 9), (330, 0.8, 7), (384, 1.0, 6))):
        for i in range(n):
            x = 240 + (i - (n - 1) / 2) * 62 * s * 1.1
            if not 32 + 24 * s < x < 448 - 24 * s:
                continue
            k = r * 4 + i
            h = 10 * s * abs(math.sin(t * 6 + k * 0.9))
            y = yb - 74 * s - h
            if yb - 52 * s < 360:
                tp.poly([(x - 21 * s, min(360, yb - h)), (x - 19 * s, y + 22 * s), (x + 19 * s, y + 22 * s), (x + 21 * s, min(360, yb - h))], fill=bl, outline=B, w=3)
                for d in (-11, 5):
                    tp.poly([(x + d * s, min(359, yb - h - 2)), (x + d * s, y + 24 * s), (x + (d + 8) * s, y + 24 * s), (x + (d + 8) * s, min(359, yb - h - 2))], fill=ce)
            for d in (-1, 1):
                q = 0.3 * math.sin(t * 6 + k)
                tp.line([(x + d * 17 * s, y + 28 * s), (x + d * (30 + 6 * q) * s, y - 14 * s)], 9 * s, B)
                tp.line([(x + d * 17 * s, y + 28 * s), (x + d * (30 + 6 * q) * s, y - 14 * s)], 5.5 * s, (240, 194, 156))
            tp.circle(x, y, 19 * s, fill=(240, 194, 156), outline=B, w=3)
            tp.poly([(x - 19 * s, y - 4 * s), (x - 12 * s, y - 18 * s), (x + 8 * s, y - 20 * s), (x + 19 * s, y - 5 * s), (x, y - 9 * s)], fill=((60, 40, 32), (110, 70, 40), (30, 26, 30))[k % 3])
            tp.ellipse(x - 6 * s, y + 3 * s, x + 6 * s, y + (8 + 6 * abs(math.sin(t * 9 + k))) * s, fill=(150, 40, 50))
            for d in (-7, 7):
                tp.circle(x + d * s, y - 2 * s, 2.2 * s, fill=B)
    for i in range(16):
        u = (t * 0.35 + i * 0.137) % 1
        x = 44 + (i * 67) % 392 + 8 * math.sin(u * 9 + i)
        tp.rect(x, 100 + 236 * u, x + 7, 106 + 236 * u, fill=(ce, bl, (255, 206, 70))[i % 3])
""",size=66,sfx="boom",tit="Al himno del Mundial lo escribió un profe 🇦🇷🎶",alts=("El profesor detrás de Muchachos","De una reunión de amigos a Qatar"),
 desc="Fernando Romero, profesor de catequesis, le puso letra nueva a un tema de La Mosca Tsé-Tsé en 2021, después de la Copa América. El video se hizo viral, la banda la grabó y Messi dijo que era su favorita.",q="¿Te lo sabés entero?",tags="#muchachos #lamosca #messi #argentina #curiosidadesdeguitarra")

v(434,"La canción de la bandera es de una ópera","azul","vals",
 "¡La canción que cantabas en la escuela salió de una ópera! Aurora se estrenó en el Teatro Colón en mil novecientos ocho… ¡y en italiano! La parte de la bandera gustó tanto que pidieron repetirla. En mil novecientos cuarenta y cinco la pasaron al español. ¿Te la acordás?",
 ["LA CANTABAS EN","LA ESCUELA… ¡Y","ES DE UNA ÓPERA!"],"Aurora","opera","¡UNA ÓPERA!",
 [(None,91),("bandera",138),("cuarenta",115)],[(None,"señala"),("opera","susto"),("Aurora","explica"),("bandera","festeja"),("cuarenta","explica"),("Te la","señala")],
 [("Aurora","bandera","TEATRO COLÓN, 1908:","EN ITALIANO"),("bandera","cuarenta","EL PÚBLICO PIDIÓ","REPETIRLA"),("cuarenta","Te la","EN 1945, POR FIN,","EN ESPAÑOL")],
 ("Te la","¿Te la","acordás?"),"izq","fundido","notas","""
    P.tit(tp, w, "ALTA EN EL CIELO", AC, m=39)
    B = (30, 40, 70)
    u = P.paso(t, TT, "x", dur=0.4)
    ce, bl = (120, 190, 236), (252, 252, 254)
    if u < 0.5:
        tp.rect(28, 80, 452, 362, fill=(120, 34, 44))
        tp.rect(86, 80, 394, 300, fill=(255, 220, 150))
        P.rayos(tp, 240, 190, 56, 100, 16, (255, 236, 190), t * 0.4, 12)
        for d in (0, 1):
            for i in range(5):
                x = 36 + i * 14 if d == 0 else 444 - i * 14
                tp.line([(x, 80), (x + (6 if d == 0 else -6) * math.sin(t * 1.6 + i * 0.6), 304)], 15, (200, 44, 54) if i % 2 else (164, 30, 44))
        for i in range(8):
            x = 54 + i * 53
            tp.poly(P.suave([(x - 27, 80), (x + 27, 80), (x + 18, 100), (x, 108), (x - 18, 100)]), fill=(214, 160, 60), outline=B, w=2)
        tp.rect(28, 298, 452, 318, fill=(176, 116, 60), outline=B, w=4)
        for i in range(9):
            x = 52 + i * 47
            tp.circle(x, 340, 13, fill=(70, 40, 44))
            tp.rect(x - 19, 350, x + 19, 362, fill=(70, 40, 44), r=5)
        m = 5 * math.sin(t * 3)
        P.monigote(tp, 240, 300, 1.36, (50, 70, 130), pelo=(70, 46, 34), brazos=(112 + m, 150 + m), boca=0.75 + 0.25 * math.sin(t * 7), pant=(240, 236, 226))
        for d in (-1, 1):
            tp.circle(240 + d * 30, 196, 8, fill=(255, 206, 70), outline=B, w=3)
        tp.rect(140, 262, 340, 290, fill=(255, 250, 238), outline=B, w=4, r=8)
        tp.text(240, 276, "«ALTA PEL CIELO…»", "arialblack", 17, B)
        P.notas(tp, t, 300, 386, 200, 126, 3, (190, 40, 60), 0.75)
    else:
        tp.rect(28, 80, 452, 362, fill=(150, 210, 246))
        for x, y, s in ((90, 128, 1), (330, 108, 0.8), (410, 170, 0.7)):
            xx = 60 + (x + t * 12) % 360
            for a, b, r in ((-20, 4, 13), (0, 0, 18), (20, 4, 13)):
                tp.circle(xx + a * s, y + b * s, r * s, fill=bl)
        tp.rect(28, 316, 452, 362, fill=(150, 200, 120))
        tp.rect(262, 236, 446, 330, fill=(250, 236, 210), outline=B, w=5)
        tp.poly([(252, 238), (354, 196), (456 - 4, 238)], fill=(206, 90, 60), outline=B, w=5)
        tp.text(354, 222, "ESCUELA", "arialblack", 14, bl)
        tp.rect(338, 282, 370, 330, fill=(120, 76, 50), outline=B, w=4)
        for x in (280, 392):
            tp.rect(x, 256, x + 36, 284, fill=(150, 210, 246), outline=B, w=4)
        tp.line([(196, 330), (196, 92)], 8, (200, 208, 220))
        tp.circle(196, 90, 8, fill=(255, 206, 70), outline=B, w=2)
        F = lambda dy: [(200 + i * 9, 100 + dy + 7 * math.sin(i * 0.6 - t * 7) * min(1, i / 4)) for i in range(15)]
        for k in range(3):
            tp.poly(F(k * 25) + F(k * 25 + 25)[::-1], fill=(ce, bl, ce)[k])
        tp.line(F(0), 3, (70, 130, 190))
        tp.line(F(75), 3, (70, 130, 190))
        x, y = F(37)[7]
        tp.circle(x, y, 8, fill=(255, 206, 70), outline=(200, 140, 30), w=2)
        for i in range(4):
            x = 56 + i * 40
            P.monigote(tp, x, 354 - 3 * abs(math.sin(t * 4 + i)), 0.72, (250, 250, 252), pelo=((60, 40, 32), (150, 90, 40), (30, 26, 30), (110, 60, 40))[i], boca=0.8 * abs(math.sin(t * 6 + i)), pant=(250, 250, 252))
        P.notas(tp, t, 60, 170, 250, 110, 3, (30, 90, 200), 0.75)
""",size=64,sfx="magia",tit="La cantabas en la escuela… ¡y es de una ópera! 🇦🇷🎭",alts=("Aurora se cantaba en italiano","El aria que hicieron repetir en el Colón"),
 desc="Aurora, la canción a la bandera argentina, es un aria de la ópera del mismo nombre de Héctor Panizza, estrenada el 5 de septiembre de 1908 en el Teatro Colón, en italiano. La versión en español llegó en 1945.",q="¿Te la acordás entera?",tags="#aurora #bandera #opera #teatrocolon #curiosidadesdeguitarra",tt={'x': 'cuarenta y cinco'})

v(435,"La marcha que se vendió por monedas","lacre","epica",
 "¡Escribió una de las marchas más famosas del país, y la vendió por monedas! Cayetano Silva era uruguayo, tocaba el violín, y en mil novecientos uno compuso San Lorenzo, en Venado Tuerto. Hoy suena en todos los actos… ¡y él murió en la pobreza! ¿La cantaste en la escuela?",
 ["VENDIÓ SU","MARCHA FAMOSA","POR MONEDAS"],"Cayetano","monedas","¡POR MONEDAS!",
 [(None,138),("compuso",98),("actos",147)],[(None,"señala"),("monedas","susto"),("Cayetano","explica"),("compuso","explica"),("actos","festeja"),("cantaste","señala")],
 [("Cayetano","compuso","CAYETANO SILVA,","VIOLINISTA URUGUAYO"),("compuso","actos","VENADO TUERTO,","SANTA FE, 1901"),("actos","cantaste","MURIÓ POBRE,","EN 1920")],
 ("cantaste","¿La cantaste en","la escuela?"),"der","persiana","luces","""
    P.tit(tp, w, "MARCHA SAN LORENZO", AC, m=37)
    B = (58, 32, 18)
    tp.rect(40, 84, 440, 356, fill=(250, 236, 200), outline=(150, 110, 60), w=3)
    tp.poly([(42, 208), (90, 200), (140, 197), (190, 201), (240, 204), (290, 198), (340, 195), (390, 199), (438, 206), (438, 236), (42, 236)], fill=(170, 190, 120))
    tp.rect(42, 232, 438, 300, fill=(222, 196, 140))
    s = (t * 34) % 74
    for i in range(7):
        x = 24 + i * 74 - s + 37
        if not 66 < x < 414:
            continue
        k = i + int(t * 34 // 74)
        p = math.sin(t * 9 + k * math.pi)
        for d in (-1, 1):
            tp.line([(x, 262), (x + d * 9 * p, 292)], 9, (36, 50, 96))
            tp.line([(x + d * 9 * p, 292), (x + d * 9 * p + 5, 293)], 8, B)
        tp.rect(x - 15, 216, x + 15, 266, fill=(30, 60, 130), outline=B, w=3, r=6)
        for d in (226, 240, 254):
            tp.line([(x - 9, d), (x + 9, d)], 3, (240, 200, 90))
        tp.circle(x, 200, 14, fill=(236, 190, 150), outline=B, w=3)
        tp.rect(x - 13, 168, x + 13, 192, fill=(30, 60, 130), outline=B, w=3, r=3)
        tp.line([(x, 168), (x, 156)], 6, (206, 40, 50))
        if k % 3 == 0:
            tp.line([(x + 6, 206), (x + 40, 200)], 7, (222, 170, 60))
            tp.poly([(x + 38, 192), (x + 54, 184), (x + 54, 216), (x + 38, 208)], fill=(240, 190, 80), outline=B, w=2)
        elif k % 3 == 1:
            tp.ellipse(x + 2, 232, x + 38, 262, fill=(250, 244, 230), outline=B, w=3)
            tp.line([(x + 34, 214), (x + 22, 232 + 6 * abs(p))], 4, B)
        else:
            tp.line([(x + 6, 208), (x + 34, 206)], 5, (60, 44, 40))
    P.notas(tp, t, 70, 400, 160, 92, 5, AC, 0.62)
    tp.rect(42, 298, 438, 354, fill=(150, 98, 54), outline=B, w=4)
    tp.rect(58, 306, 214, 346, fill=(255, 250, 236), outline=B, w=3, r=4)
    for i in range(4):
        tp.line([(66, 314 + i * 8), (206, 314 + i * 8)], 2, (150, 130, 100))
    for i in range(6):
        x, y = 78 + i * 23, 334 - (i * 5 % 4) * 6
        tp.ellipse(x - 5, y - 4, x + 5, y + 4, fill=B)
        tp.line([(x + 5, y), (x + 5, y - 17)], 2.4, B)
    tp.line([(226, 326), (262, 326)], 6, (250, 236, 200))
    tp.poly([(262, 315), (278, 326), (262, 337)], fill=(250, 236, 200))
    for i in range(5):
        u = (t * 0.9 - i * 0.16) % 2.2
        y = 338 - 62 * max(0, 1 - u / 0.3) if u < 0.3 else 338
        tp.ellipse(290 + i * 27, y - 13, 316 + i * 27, y + 7, fill=(240, 196, 80), outline=B, w=3)
        tp.text(303 + i * 27, y - 3, "$", "arialblack", 14, B)
""",size=66,sfx="boom",tit="Compuso una marcha famosa y la vendió por monedas 🥁",alts=("El violinista detrás de la Marcha de San Lorenzo","Venado Tuerto, 1901"),
 desc="Cayetano Silva nació en San Carlos, Uruguay, y compuso la Marcha de San Lorenzo en Venado Tuerto en 1901. La letra de Carlos Benielli llegó en 1907. Silva vendió los derechos por monedas y murió pobre en Rosario, en 1920.",q="¿La cantaste en la escuela?",tags="#marchadesanlorenzo #venadotuerto #argentina #historia #curiosidadesdeguitarra")

v(436,"El duelo de guitarras que creó un día","rojo","milonga",
 "¡Hubo un duelo de guitarras que todavía se festeja! En Paysandú, Gabino Ezeiza y Juan de Nava se enfrentaron improvisando versos. Gabino le cantó a la ciudad, ¡y se ganó a todos! Por eso el veintitrés de julio es el Día del Payador. ¿Te animás a improvisar?",
 ["EL DUELO DE","GUITARRAS QUE","HIZO HISTORIA"],"Paysandu","duelo","¡DUELO!",
 [(None,93),("improvisando",138),("julio",143)],[(None,"señala"),("duelo","susto"),("Paysandu","explica"),("improvisando","explica"),("ciudad","festeja"),("Te animas","señala")],
 [("Paysandu","improvisando","EZEIZA VS. DE NAVA,","PAYSANDÚ, 1884"),("improvisando","julio","VERSOS INVENTADOS","EN EL MOMENTO"),("julio","Te animas","23 DE JULIO:","DÍA DEL PAYADOR")],
 ("Te animas","¿Te animás a","improvisar?"),"izq","barrido","notas","""
    P.tit(tp, w, "PAYADA EN PAYSANDÚ", AC, m=34)
    B = (52, 26, 22)
    tp.rect(44, 82, 450, 362, fill=(255, 226, 170))
    tp.rect(44, 82, 450, 150, fill=(120, 66, 60))
    for i in range(1, 8):
        tp.line([(44 + i * 52, 82), (44 + i * 52, 150)], 3, (92, 48, 46))
    for i in range(6):
        x = 74 + i * 68
        tp.line([(x, 82), (x, 96)], 3, B)
        tp.circle(x, 106, 11, fill=P.lerp3((255, 206, 90), (255, 244, 200), 0.5 + 0.5 * math.sin(t * 4 + i)), outline=B, w=3)
    tp.rect(44, 304, 450, 362, fill=(176, 112, 66))
    tp.line([(44, 304), (450, 304)], 5, B)
    turno = int(t / 1.5) % 2
    e = (t / 1.5) % 1
    for k, (x, pn, pl, piel, d) in enumerate(((130, (40, 44, 70), (30, 24, 26), (120, 78, 54), 1), (364, (150, 50, 44), (90, 56, 34), (236, 190, 150), -1))):
        on = turno == k
        b = 5 * abs(math.sin(t * 8)) if on else 0
        y = 344 - b
        tp.rect(x - 32, 306, x + 32, 322, fill=(120, 76, 44), outline=B, w=3)
        for a in (-24, 24):
            tp.line([(x + a, 322), (x + a * 1.2, 358)], 6, B)
        tp.line([(x - 12, 304 - b * 0.4), (x + d * 34, 312), (x + d * 34, 350)], 15, B)
        tp.line([(x - 12, 304 - b * 0.4), (x + d * 34, 312), (x + d * 34, 350)], 9, (60, 60, 76))
        tp.rect(x - 24, 236 - b, x + 24, 308 - b, fill=pn, outline=B, w=4, r=10)
        tp.poly([(x - 12, 238 - b), (x + 12, 238 - b), (x, 258 - b)], fill=(250, 246, 236))
        tp.circle(x, 212 - b, 23, fill=piel, outline=B, w=4)
        tp.poly([(x - 40, 202 - b), (x + 40, 202 - b), (x + 34, 192 - b), (x - 34, 192 - b)], fill=pl, outline=B, w=3)
        tp.poly([(x - 21, 193 - b), (x - 17, 172 - b), (x + 17, 172 - b), (x + 21, 193 - b)], fill=pl, outline=B, w=3)
        for a in (-8, 8):
            tp.circle(x + a, 210 - b, 3, fill=B)
        if on:
            tp.ellipse(x - 7, 218 - b, x + 7, 224 - b + 7 * abs(math.sin(t * 11)), fill=(150, 40, 50))
        else:
            tp.line([(x - 6, 222), (x + 6, 222)], 3, B)
        guitar(tp, x - d * 6, 282 - b, 0.27, 66 * d, "criolla")
        tp.line([(x - d * 20, 254 - b), (x - d * 30, 280 - b), (x - d * 6, 282 - b + (5 * math.sin(t * 16) if on else 0))], 8, pn)
        tp.circle(x - d * 6, 282 - b + (5 * math.sin(t * 16) if on else 0), 7, fill=piel, outline=B, w=2)
        if on:
            s = min(1, e * 7)
            cx, cy = x + d * 58, 166
            tp.rect(cx - 56 * s, cy - 26 * s, cx + 56 * s, cy + 22 * s, fill=(255, 252, 244), outline=B, w=4, r=14)
            tp.poly([(x + d * 28, cy + 14 * s), (x + d * 48, cy + 16 * s), (x + d * 24, cy + 34 * s)], fill=(255, 252, 244), outline=None)
            if s > 0.9:
                n = int(e * 5)
                for r in range(3):
                    L = (76, 60, 84)[r] * min(1, max(0, e * 4 - r))
                    if L > 4:
                        tp.line([(cx - 42, cy - 14 + r * 12), (cx - 42 + L, cy - 14 + r * 12)], 5, AC if r == 2 else (120, 96, 90))
    tp.circle(247, 244, 26, fill=AC, outline=B, w=4)
    tp.text(247, 245, "VS", "arialblack", 23, WHITE)
""",size=64,sfx="boom",tit="El duelo de guitarras que se convirtió en un día 🎸⚔️",alts=("Gabino Ezeiza contra Juan de Nava","La payada que ganó una ciudad"),
 desc="El 23 de julio de 1884, en Paysandú, el payador argentino Gabino Ezeiza se midió con el uruguayo Juan de Nava. Improvisó su saludo a la ciudad, «Heroico Paysandú», y por eso ese día es el Día del Payador en Argentina.",q="¿Te animás a improvisar?",tags="#payador #gabinoezeiza #folklore #guitarra #curiosidadesdeguitarra")

v(437,"La voz que no querían en el coro","violeta","pop",
 "¡A Shakira la rechazaron del coro de la escuela! El profesor decía que su voz tenía demasiado vibrato, y los compañeros, ¡que sonaba como una cabra! Ella siguió cantando igual. Hoy vendió millones de discos… con esa misma voz. ¿Y a vos? ¿Alguna vez te dijeron que no servías?",
 ["LE DIJERON QUE","CANTABA COMO","UNA CABRA"],"profesor","rechazaron","¡RECHAZADA!",
 [(None,107),("cabra",110),("millones",103)],[(None,"señala"),("rechazaron","susto"),("profesor","explica"),("cabra","explica"),("millones","festeja"),("Alguna vez","señala")],
 [("profesor","cabra","DEMASIADO VIBRATO,","SEGÚN EL PROFESOR"),("cabra","millones","LOS COMPAÑEROS:","«PARECE UNA CABRA»"),("millones","Alguna vez","MILLONES DE DISCOS","CON ESA MISMA VOZ")],
 ("Alguna vez","¿Te dijeron que","no servías?"),"der","circulo","luces","""
    c = P.tramo(t, TT, "x", 2.7, 5, True)
    a = c < 2.7
    P.tit(tp, w, "¿SUENA A CABRA?" if a else "¡SUENA A ÉXITO!", AC, m=38)
    B = (22, 14, 40)
    if a:
        tp.rect(34, 84, 446, 360, fill=(246, 226, 200))
        tp.rect(34, 306, 446, 360, fill=(200, 140, 90))
        tp.rect(52, 96, 250, 176, fill=(40, 96, 80), outline=(150, 100, 60), w=6)
        for i in range(3):
            tp.line([(66, 116 + i * 16), (236, 116 + i * 16)], 2, (180, 220, 200))
        for i in range(5):
            P.nota(tp, 84 + i * 34, 150 - (i * 7 % 3) * 12, 0.45, (230, 244, 236))
        for i in range(4):
            P.monigote(tp, 78 + i * 46, 350, 0.86, (70, 90, 160), pelo=((60, 40, 30), (200, 150, 70), (30, 26, 30), (130, 80, 40))[i], boca=0, pant=(60, 60, 76))
            x, y = 78 + i * 46, 350 - 116 * 0.86
            for d in (-1, 1):
                tp.line([(x + d * 7, y + 40), (x + d * 24, y + 30), (x + d * 19, y + 4)], 7, B)
                tp.line([(x + d * 7, y + 40), (x + d * 24, y + 30), (x + d * 19, y + 4)], 4, (240, 194, 156))
        x, y = 372, 240 + 3 * math.sin(t * 18)
        tp.poly(P.suave([(x - 40, 352), (x - 30, y + 44), (x + 30, y + 44), (x + 40, 352)], 3), fill=(236, 80, 130), outline=B, w=4)
        for d in (-1, 1):
            tp.poly(P.suave([(x + d * 10, y - 30), (x + d * 22, y - 66), (x + d * 46, y - 74), (x + d * 34, y - 56), (x + d * 24, y - 26)]), fill=(190, 160, 120), outline=B, w=4)
            tp.poly(P.suave([(x + d * 28, y - 14), (x + d * 58, y - 18), (x + d * 62, y - 2), (x + d * 34, y + 4)]), fill=(250, 244, 234), outline=B, w=4)
        tp.poly(P.suave([(x - 30, y - 26), (x, y - 38), (x + 30, y - 26), (x + 30, y + 10), (x + 18, y + 42), (x - 18, y + 42), (x - 30, y + 10)]), fill=(250, 244, 234), outline=B, w=4)
        for d in (-1, 1):
            tp.ellipse(x + d * 16 - 8, y - 14, x + d * 16 + 8, y - 2, fill=(255, 206, 80), outline=B, w=2)
            tp.rect(x + d * 16 - 5, y - 10, x + d * 16 + 5, y - 6, fill=B)
        o = 7 + 6 * abs(math.sin(t * 18))
        tp.ellipse(x - 14, y + 14, x + 14, y + 16 + o * 1.4, fill=(150, 40, 70), outline=B, w=3)
        tp.poly([(x - 8, y + 44), (x + 8, y + 44), (x, y + 72)], fill=(230, 220, 206), outline=B, w=3)
        s = 1 + 0.05 * math.sin(t * 18)
        tp.rect(264, 98, 340, 138, fill=WHITE, outline=B, w=4, r=12)
        tp.poly([(320, 136), (338, 136), (344, 156)], fill=WHITE)
        tp.text(302, 118, "¡BEEE!", "arialblack", 15 * s, (200, 40, 90))
    else:
        tp.rect(34, 84, 446, 360, fill=(44, 26, 84))
        P.rayos(tp, 240, 214, 90, 210 if False else 128, 18, (110, 60, 170), t * 0.6, 14)
        q = t * 0.9
        tp.circle(240, 214, 104, fill=(255, 206, 80), outline=B, w=5)
        for r in (92, 80, 68):
            tp.circle(240, 214, r, outline=(222, 160, 40), w=3)
        for j in range(2):
            aa = q + j * math.pi
            tp.poly([(240 + 46 * math.cos(aa), 214 + 46 * math.sin(aa)), (240 + 96 * math.cos(aa - 0.16), 214 + 96 * math.sin(aa - 0.16)), (240 + 96 * math.cos(aa + 0.16), 214 + 96 * math.sin(aa + 0.16))], fill=(255, 240, 180))
        tp.circle(240, 214, 38, fill=(236, 80, 130), outline=B, w=4)
        tp.circle(240, 214, 7, fill=(44, 26, 84))
        for i in range(12):
            u = (t * 0.5 + i / 12) % 1
            x = 60 + (i * 97) % 360
            tp.circle(x, 344 - 240 * u, 3 + 2 * (i % 2), fill=(255, 226, 130) if i % 2 else AC)
        P.notas(tp, t, 60, 130, 310, 120, 3, AC, 0.8)
        P.notas(tp, t + 0.7, 350, 420, 310, 120, 3, (120, 220, 255), 0.8)
        tp.rect(128, 318, 352, 352, fill=(236, 80, 130), outline=WHITE, w=3, r=10)
        tp.text(240, 335, "MISMA VOZ", "arialblack", 23, WHITE)
""",size=66,sfx="boom",tit="Le decían que cantaba como una cabra 🐐🎤",alts=("La rechazaron del coro… y mirá ahora","Shakira y el coro que se la perdió"),
 desc="De chica, a Shakira no la dejaron entrar en el coro del colegio: su voz sonaba demasiado fuerte y con mucho vibrato, y le decían que parecía una cabra. Después vendió decenas de millones de discos con esa voz.",q="¿Alguna vez te dijeron que no servías para la música?",tags="#shakira #voz #musica #motivacion #curiosidadesdeguitarra",tt={'x': 'Hoy vendio'})

v(438,"Las canciones que se bordaban","turquesa","folk",
 "¡La autora de Gracias a la vida también expuso en el Louvre! Violeta Parra, chilena, llevó a París sus arpilleras: telas bordadas con historias. Ella decía que eran canciones que se pintan. ¡Y fue la primera latinoamericana con una muestra propia ahí! ¿Cantás y también dibujás?",
 ["ESTA CANTORA","LLEGÓ AL LOUVRE","¡BORDANDO!"],"Violeta","Louvre","¡EN EL LOUVRE!",
 [(None,142),("canciones",79),("primera",107)],[(None,"señala"),("Louvre","susto"),("Violeta","explica"),("canciones","explica"),("primera","festeja"),("Cantas","señala")],
 [("Violeta","canciones","VIOLETA PARRA Y","SUS ARPILLERAS"),("canciones","primera","«CANCIONES QUE","SE PINTAN»"),("primera","Cantas","PARÍS, 1964:","LA PRIMERA")],
 ("Cantas","¿Cantás y","también dibujás?"),"izq","fundido","hojas","""
    P.tit(tp, w, "BORDAR UNA CANCIÓN", AC, m=36)
    B = (46, 30, 30)
    tp.rect(44, 82, 450, 362, fill=(246, 236, 224))
    tp.rect(44, 330, 450, 362, fill=(190, 140, 96))
    tp.rect(66, 92, 410, 316, fill=(222, 170, 70), outline=B, w=5, r=4)
    tp.rect(82, 108, 394, 300, fill=(206, 178, 140))
    for i in range(16):
        tp.line([(84 + i * 20, 110), (84 + i * 20, 298)], 1.4, (190, 160, 122))
    for i in range(10):
        tp.line([(84, 114 + i * 20), (392, 114 + i * 20)], 1.4, (190, 160, 122))
    c = t % 6
    k = min(1, 0.25 + 0.75 * t / TT["x"]) if TT else min(1, c / 4.2)
    def hilo(pts, a, b, col, g=6):
        q = min(1, max(0, (k - a) / (b - a)))
        n = max(2, int(len(pts) * q))
        if q <= 0:
            return None
        for i in range(0, n - 1):
            if i % 3 != 2:
                tp.line([pts[i], pts[i + 1]], g, col)
        return pts[n - 1] if q < 1 else None
    def R(pts, n=6):
        out = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            m = max(2, int(math.hypot(x1 - x0, y1 - y0) / n))
            out += [(x0 + (x1 - x0) * i / m, y0 + (y1 - y0) * i / m) for i in range(m)]
        return out + [pts[-1]]
    def C(cx, cy, r, a0=0, a1=360):
        return [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(a0, a1 + 1, 8)]
    ag = None
    for pts, a, b, col, g in (
        (R(C(344, 150, 24)), 0.0, 0.10, (240, 170, 40), 8),
        (R([(344 + 34, 150), (344 + 46, 150)]) + R([(344 + 24, 174), (344 + 33, 183)]) + R([(344, 184), (344, 196)]) + R([(344 - 24, 174), (344 - 33, 183)]) + R([(344 - 34, 150), (344 - 46, 150)]), 0.10, 0.18, (240, 170, 40), 6),
        (R(C(172, 160, 24)), 0.18, 0.28, (90, 40, 60), 8),
        (R([(150, 188), (128, 282), (216, 282), (194, 188), (150, 188)]), 0.28, 0.46, (190, 40, 110), 8),
        (R(P.suave([(150, 200), (128, 226), (166, 246)])[:14]) + R([(166, 246), (196, 240)]), 0.46, 0.54, (90, 40, 60), 7),
        (R(C(212, 246, 21)) + R(C(236, 236, 15)), 0.54, 0.68, (170, 90, 30), 8),
        (R([(248, 230), (312, 202)]), 0.68, 0.76, (110, 60, 30), 9),
        (R([(296, 292), (296, 256)]) + R(C(296, 244, 11)) + R([(340, 292), (340, 252)]) + R(C(340, 240, 11)) + R([(376, 292), (376, 262)]) + R(C(376, 250, 11)), 0.76, 1.0, (40, 130, 130), 7)):
        p = hilo(pts, a, b, col, g)
        if p:
            ag = (p, col)
    if k > 0.3:
        for d in (-7, 7):
            tp.circle(172 + d, 158, 3, fill=B)
    if ag:
        (x, y), col = ag
        tp.line([(x, y), (x + 22, y - 12), (x + 46, y - 38)], 2.6, col)
        tp.line([(x - 2, y + 2), (x + 38, y - 34)], 5, (120, 130, 146))
        tp.line([(x - 2, y + 2), (x + 38, y - 34)], 2.4, WHITE)
    else:
        P.notas(tp, t, 236, 330, 200, 120, 3, (190, 40, 110), 0.7)
    tp.rect(150, 322, 330, 352, fill=(255, 252, 244), outline=B, w=4, r=5)
    tp.text(240, 337, "PARÍS, 1964", "arialblack", 20, B)
""",size=66,sfx="magia",tit="De escribir Gracias a la vida… ¡a exponer en el Louvre! 🧵🎶",alts=("Las canciones que se bordaban","La cantora que conquistó París con hilo y aguja"),
 desc="En 1964, Violeta Parra expuso sus arpilleras, óleos y esculturas en el Museo de Artes Decorativas, en el Palacio del Louvre: fue la primera artista latinoamericana con una exposición individual ahí.",q="¿Además de cantar o tocar, dibujás?",tags="#violetaparra #graciasalavida #chile #folklore #curiosidadesdeguitarra",tt={'x': 'primera'})

v(439,"El que escribió rancheras silbando","verde","vals",
 "¡El autor de El Rey no tocaba ningún instrumento! José Alfredo Jiménez tampoco sabía de música: silbaba la melodía, y el arreglador Rubén Fuentes la pasaba a los mariachis. ¡Así nacieron las rancheras más cantadas de la historia! ¿Se te ocurren melodías? ¡Grabalas silbando! ¿Cuál es tu ranchera favorita?",
 ["ESCRIBIÓ EL REY","SIN TOCAR NADA:","¡SILBANDO!"],"Alfredo","ningun","¡NINGUNO!",
 [(None,116),("arreglador",87),("nacieron",156)],[(None,"señala"),("ningun","susto"),("Alfredo","explica"),("arreglador","explica"),("nacieron","festeja"),("Cual es","señala")],
 [("Alfredo","arreglador","ÉL SILBABA","LA MELODÍA"),("arreglador","nacieron","RUBÉN FUENTES LA","ESCRIBÍA"),("nacieron","Cual es","¿SE TE OCURRE ALGO?","¡GRABALO!")],
 ("Cual es","¿Cuál es tu","favorita?"),"der","barrido","notas","""
    P.tit(tp, w, "DEL SILBIDO AL MARIACHI", AC, m=33)
    B = (32, 40, 30)
    tp.rect(28, 80, 452, 362, fill=(255, 236, 190))
    for i in range(14):
        x = 36 + i * 31.6
        col = ((226, 60, 60), (40, 160, 90), (250, 180, 50), (60, 130, 210))[i % 4]
        m = 3 * math.sin(t * 3 + i)
        tp.poly([(x - 13, 86), (x + 13, 86), (x + 13 + m, 110), (x + 6 + m, 104), (x + m, 112), (x - 6 + m, 104), (x - 13 + m, 110)], fill=col)
    tp.line([(28, 86), (452, 86)], 3, B)
    tp.rect(28, 316, 452, 362, fill=(210, 150, 90))
    x, y = 98, 196
    P.monigote(tp, x, 352, 1.32, (40, 44, 56), pelo=(40, 30, 28), brazos=(16, 24))
    y = 352 - 116 * 1.32
    tp.poly([(x - 54, y - 10), (x + 54, y - 10), (x + 40, y - 24), (x - 40, y - 24)], fill=(226, 190, 120), outline=B, w=4)
    tp.poly(P.suave([(x - 24, y - 22), (x - 14, y - 54), (x + 14, y - 54), (x + 24, y - 22)], 4), fill=(226, 190, 120), outline=B, w=4)
    tp.line([(x - 22, y - 28), (x + 22, y - 28)], 6, (206, 50, 50))
    r = 5 + 1.6 * math.sin(t * 9)
    tp.circle(x + 6, y + 13, r + 3, fill=(200, 110, 90), outline=B, w=2)
    tp.circle(x + 6, y + 13, r * 0.6, fill=B)
    pts = [(x + 26 + i * 4.6, y + 8 - 16 * math.sin(i * 0.4 - t * 5) * min(1, i / 6)) for i in range(27)]
    c = (t * 0.55) % 1
    tp.line(pts, 4, (120, 190, 130))
    for j in range(3):
        u = (c + j / 3) % 1
        p = pts[min(26, int(u * 26))]
        P.nota(tp, p[0], p[1] + 6, 0.62, AC)
    tp.rect(262, 162, 330, 238, fill=WHITE, outline=B, w=4, r=5)
    for i in range(5):
        tp.line([(270, 178 + i * 10), (322, 178 + i * 10)], 2, (150, 160, 150))
    for i in range(4):
        if (t * 0.9) % 1.6 > i * 0.3:
            xx, yy = 280 + i * 12, 208 - (i * 7 % 4) * 8
            tp.ellipse(xx - 5, yy - 4, xx + 5, yy + 4, fill=B)
            tp.line([(xx + 5, yy), (xx + 5, yy - 16)], 2.4, B)
    tp.line([(338, 200), (356, 200)], 6, B)
    tp.poly([(356, 189), (372, 200), (356, 211)], fill=B)
    for i, (mx, ins) in enumerate(((232, 0), (312, 1), (396, 2))):
        b = 4 * abs(math.sin(t * 5 + i))
        yb = 356 - b
        P.monigote(tp, mx, yb, 0.92, (150, 34, 50), pelo=(30, 26, 28), brazos=(56, 72), pant=(130, 26, 42), boca=0.6 * abs(math.sin(t * 6 + i)))
        yh = yb - 116 * 0.92
        tp.poly([(mx - 38, yh - 8), (mx + 38, yh - 8), (mx + 28, yh - 18), (mx - 28, yh - 18)], fill=(150, 34, 50), outline=B, w=3)
        tp.poly([(mx - 15, yh - 16), (mx - 9, yh - 34), (mx + 9, yh - 34), (mx + 15, yh - 16)], fill=(150, 34, 50), outline=B, w=3)
        tp.line([(mx - 28, yh - 12), (mx + 28, yh - 12)], 3, (250, 200, 80))
        tp.line([(mx, yh + 26), (mx, yh + 60)], 4, (250, 200, 80))
        if ins == 0:
            guitar(tp, mx + 2, yh + 50, 0.17, 62, "criolla")
        elif ins == 1:
            tp.line([(mx + 4, yh + 12), (mx + 44, yh + 6)], 6, (240, 190, 70))
            tp.poly([(mx + 40, yh - 6), (mx + 56, yh - 14), (mx + 56, yh + 24), (mx + 40, yh + 16)], fill=(250, 200, 80), outline=B, w=2)
        else:
            f = P.giro(mx + 22, yh + 22, 0.62, -30)
            tp.poly(P.suave([f(-22, -10), f(-8, -7), f(8, -9), f(22, -10), f(26, 0), f(22, 10), f(8, 9), f(-8, 7), f(-22, 10), f(-26, 0)]), fill=(186, 96, 44), outline=B, w=2)
            tp.line([f(24, 0), f(50, 0)], 4, B)
            m = 8 * math.sin(t * 9)
            tp.line([(mx + 2 + m, yh + 2), (mx + 38 + m, yh + 38)], 2.6, B)
""",size=62,sfx="magia",tit="Escribió El Rey sin tocar ningún instrumento 🤠🎶",alts=("El hombre que componía silbando","De un silbido al mariachi"),
 desc="José Alfredo Jiménez, autor de El Rey y Si nos dejan, no tocaba ningún instrumento ni sabía de teoría musical. Le silbaba las melodías al arreglador Rubén Fuentes, que las escribía para el mariachi.",q="¿Cuál es tu ranchera favorita?",tags="#josealfredojimenez #ranchera #mariachi #composicion #curiosidadesdeguitarra")
