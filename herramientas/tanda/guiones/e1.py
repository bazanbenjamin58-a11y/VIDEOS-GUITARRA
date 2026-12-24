v(262,"El instrumento que se toca sin tocarlo","cian","epica",
 "¡Este instrumento se toca sin tocarlo! Se llama theremin, y lo inventó un ruso hace más de cien años. Una mano, cerca de la antena, maneja la nota, y la otra, el volumen. Neil Armstrong llevó un casete con su música… ¡a la Luna! ¿Te animarías a probarlo?",
 ["SE TOCA","SIN","TOCARLO"],"llama","tocarlo","¡SIN TOCARLO!",
 [(None,87),("antena",111),("Luna",125)],[(None,"señala"),("tocarlo","susto"),("llama","explica"),("antena","explica"),("Luna","festeja"),("animarias","señala")],
 [("llama","mano","SE LLAMA","THEREMIN"),("mano","Armstrong","UNA MANO: LA NOTA","LA OTRA: EL VOLUMEN"),("Armstrong","animarias","SU MÚSICA","VIAJÓ A LA LUNA")],
 ("animarias","¿Te animarías","a probarlo?"),"izq","circulo","luces","""
    P.tit(tp, w, "THEREMIN", COLOR)
    a = 0.5 + 0.5 * math.sin(t * 1.9)
    b = 0.5 + 0.5 * math.sin(t * 1.3 + 1)
    tp.rect(132, 236, 356, 316, fill=(140, 84, 44), outline=WHITE, w=4, r=8)
    tp.rect(148, 250, 262, 302, fill=(168, 104, 56), r=4)
    for i in range(3):
        tp.circle(284 + i * 24, 276, 8, fill=(255, 214, 110), outline=(60, 34, 20), w=2)
    for x in (160, 328):
        tp.line([(x, 316), (x - 4 + 8 * (x > 200), 356)], 9, (110, 64, 34))
    tp.line([(338, 238), (338, 88)], 9, (214, 220, 232))
    tp.circle(338, 86, 8, fill=(214, 220, 232))
    tp.line([(134, 262), (96, 262)], 7, (214, 220, 232))
    tp.ellipse(38, 246, 102, 278, outline=(214, 220, 232), w=7)
    for i in range(4):
        r = 26 + i * 17 + 8 * a
        tp.arc(338, 160, r, 100, 260, 4, P.lerp3(COLOR, (20, 24, 36), i / 4.5))
    def mano(x, y, s, ang):
        f = P.giro(x, y, s, ang)
        tp.poly([f(-17, 60), f(-20, 6), f(20, 6), f(17, 60)], fill=(240, 196, 158), outline=WHITE, w=3)
        for i, h_ in enumerate((-36, -44, -40, -28)):
            tp.line([f(-15 + i * 10, 8), f(-16 + i * 10.6, h_)], 10 * s, WHITE)
            tp.line([f(-15 + i * 10, 8), f(-16 + i * 10.6, h_)], 7 * s, (240, 196, 158))
        tp.line([f(18, 28), f(34, 4)], 9 * s, (240, 196, 158))
    mano(410 - 22 * a, 178, 0.95, -20 - 12 * a)
    mano(74, 206 - 34 * b, 0.95, 172)
    P.onda(tp, 116, 300, 148, 8 + 26 * b, t, (255, 214, 110), 6, 0.05 + 0.07 * a)
""",size=66,tit="Se toca sin tocarlo 👋🎶",alts=("El theremin, el instrumento sin contacto","La música que Armstrong llevó a la Luna"),
 desc="El theremin lo inventó Lev Termen hacia 1920. Las manos se mueven en el aire: una controla la nota y la otra el volumen. Neil Armstrong llevó en un casete un disco con theremin en el viaje del Apolo 11.",q="¿Te animarías a probarlo?",tags="#theremin #musica #luna #inventos #curiosidadesdeguitarra")

v(263,"Trompetas mudas durante 3000 años","oro","epica",
 "¡Tres mil años en silencio, y sonaron por la radio! En la tumba de Tutankamón había dos trompetas. En mil novecientos treinta y nueve, la BBC las hizo sonar en vivo para millones de personas. La de plata se había rajado, y la tuvieron que arreglar antes. ¿Vos las hubieras tocado?",
 ["3000 AÑOS","EN SILENCIO Y","SONARON"],"tumba","sonaron","¡SONARON!",
 [(None,118),("BBC",117),("plata",95)],[(None,"señala"),("sonaron","susto"),("tumba","explica"),("BBC","festeja"),("plata","explica"),("hubieras","señala")],
 [("tumba","BBC","LA TUMBA DE","TUTANKAMÓN"),("BBC","plata","1939: EN VIVO","POR LA BBC"),("plata","hubieras","LA DE PLATA","SE HABÍA RAJADO")],
 ("hubieras","¿Las hubieras","tocado?"),"der","persiana","luces","""
    P.tit(tp, w, "AL AIRE, 1939", COLOR)
    if int(t * 2) % 2:
        tp.circle(40, 46, 9, fill=(255, 70, 60))
    s = 1 + 0.02 * math.sin(t * 20)
    for y0, c1, c2, d in ((148, (246, 196, 70), (180, 124, 30), 0), (212, (214, 220, 230), (130, 140, 156), 1)):
        x0 = 40 + 3 * math.sin(t * 16 + d)
        tp.poly([(x0, y0 - 6), (x0 + 190, y0 - 10), (x0 + 262, y0 - 34 * s), (x0 + 262, y0 + 34 * s), (x0 + 190, y0 + 10), (x0, y0 + 6)], fill=c1, outline=c2, w=4)
        tp.ellipse(x0 + 252, y0 - 34 * s, x0 + 274, y0 + 34 * s, fill=c2, outline=c1, w=3)
        for q in (60, 126, 186):
            tp.line([(x0 + q, y0 - 9), (x0 + q, y0 + 9)], 6, c2)
        tp.rect(x0 - 8, y0 - 11, x0 + 4, y0 + 11, fill=c1, outline=c2, w=3, r=3)
        for j in range(3):
            u = (t * 1.3 + j / 3 + d * 0.2) % 1
            tp.arc(x0 + 262, y0, 22 + 64 * u, -40, 40, 7 * (1 - u) + 1, P.lerp3(COLOR, (30, 26, 20), u))
    tp.rect(108, 268, 372, 358, fill=(120, 70, 36), outline=(255, 226, 160), w=4, r=18)
    tp.circle(166, 313, 32, fill=(206, 166, 100), outline=(60, 34, 18), w=4)
    for i in range(5):
        tp.line([(140, 297 + i * 8), (192, 297 + i * 8)], 3, (120, 80, 40))
    tp.rect(214, 288, 350, 316, fill=(255, 232, 170), outline=(60, 34, 18), w=3, r=4)
    x = 282 + 56 * math.sin(t * 1.1)
    tp.line([(x, 290), (x, 314)], 4, (220, 50, 40))
    for x in (238, 282, 326):
        tp.circle(x, 337, 10, fill=(206, 166, 100), outline=(60, 34, 18), w=3)
""",size=66,tit="3000 años en silencio… y sonaron por la radio 📻🏺",alts=("Las trompetas de Tutankamón","El día que la BBC despertó a Tutankamón"),
 desc="El 16 de abril de 1939, la BBC transmitió desde El Cairo el sonido de las dos trompetas halladas en la tumba de Tutankamón, de más de 3000 años. La de plata se había dañado y hubo que repararla.",q="¿Vos las hubieras tocado?",tags="#tutankamon #egipto #trompeta #historia #curiosidadesdeguitarra")

v(264,"La flauta hecha con un hueso de buitre","naranja","folk",
 "¡Esta flauta tiene más de treinta y cinco mil años! La encontraron en una cueva de Alemania, y está hecha con el hueso del ala de un buitre. Tiene cinco agujeros, como para tapar con los dedos. Antes de la rueda y de la escritura, ¡ya hacíamos música! ¿Qué habrán tocado?",
 ["ESTA FLAUTA","TIENE","35.000 AÑOS"],"encontraron","mil años","¡35.000 AÑOS!",
 [(None,122),("hueso",85),("rueda",130)],[(None,"señala"),("mil años","susto"),("encontraron","explica"),("hueso","explica"),("rueda","festeja"),("habran","señala")],
 [("encontraron","cinco agujeros","UNA CUEVA","DE ALEMANIA"),("cinco agujeros","rueda","HUESO DE BUITRE","Y CINCO AGUJEROS"),("rueda","habran","ANTES DE LA RUEDA","Y LA ESCRITURA")],
 ("habran","¿Qué habrán","tocado?"),"izq","fundido","hojas","""
    P.tit(tp, w, "HUESO DE BUITRE", AC)
    f = P.giro(240, 160, 1, -8 + 2 * math.sin(t * 2))
    tp.poly([f(-196, -20), f(-176, -14), f(150, -15), f(178, -24), f(196, -14), f(190, 0), f(198, 16), f(176, 24), f(150, 15), f(-176, 14), f(-196, 20), f(-188, 0)], fill=(240, 226, 196), outline=TINTA, w=5)
    tp.line([f(-170, 7), f(146, 8)], 4, (206, 184, 144))
    n = int(t * 2.6) % 5
    for i in range(5):
        x = -104 + i * 54
        tp.circle(*f(x, -2), 10, fill=(70, 46, 30))
        if i <= n:
            tp.circle(*f(x, -5), 15, fill=AC, outline=TINTA, w=3)
    P.notas(tp, t, 60, 200, 140, 92, 3, COLOR, 0.8)
    tp.line([(50, 300), (430, 300)], 6, TINTA)
    k = (t * 0.45) % 1.3
    for x, a, b, q in ((64, "FLAUTA", "35.000 años", 0.05), (359, "RUEDA", "5.500", 0.84), (418, "HOY", "", 1.0)):
        on = k > q * 0.95
        tp.circle(x, 300, 13 if on else 9, fill=AC if on else (200, 190, 180), outline=TINTA, w=3)
        tp.text(82 if x < 100 else (336 if x < 400 else 424), 268, a, "arialblack", 21, TINTA if on else (170, 160, 150))
        if b:
            tp.text(100 if x < 100 else 352, 332, b, "arialblack", 21, AC if on else (170, 160, 150))
    x = 64 + 354 * min(1, k)
    tp.poly([(x - 9, 288), (x + 9, 288), (x, 302)], fill=ROJO)
""",size=64,tit="Una flauta de más de 35.000 años 🦴🎶",alts=("El hueso de buitre que hacía música","La flauta más vieja que la rueda"),
 desc="En la cueva de Hohle Fels, en Alemania, apareció una flauta de hueso de buitre con cinco agujeros. Tiene entre 35 y 40 mil años: es de los instrumentos más antiguos que se conocen.",q="¿Qué habrán tocado?",tags="#flauta #prehistoria #musica #historia #curiosidadesdeguitarra")

v(265,"La canción que dura un segundo","lima","rock",
 "¡La canción más corta del mundo dura un segundo! Se llama You Suffer, es de Napalm Death, y está en el libro Guinness. En uno coma tres segundos entran cuatro palabras y un golpe de guitarra. En lo que dura este video… ¡entraría más de diez veces! ¿Te la sacás?",
 ["ESTA CANCIÓN","DURA","UN SEGUNDO"],"llama","segundo","¡YA TERMINÓ!",
 [(None,103),("Guinness",96),("video",82)],[(None,"señala"),("segundo","susto"),("llama","explica"),("Guinness","explica"),("video","festeja"),("sacas","señala")],
 [("llama","coma","YOU SUFFER,","NAPALM DEATH"),("coma","video","CUATRO PALABRAS","Y UN GOLPE"),("video","sacas","EN ESTE VIDEO ENTRA","MÁS DE 10 VECES")],
 ("sacas","¿Te la","sacás?"),"der","barrido","luces","""
    n = int(t / 1.316) + 1
    u = (t / 1.316) % 1
    P.tit(tp, w, "1,3 SEGUNDOS", COLOR)
    P.rayos(tp, 150, 216, 108, 116 + 8 * (1 - u), 16, COLOR, 0, 6)
    tp.rect(138, 88, 162, 108, fill=(200, 206, 216), outline=WHITE, w=3, r=4)
    tp.circle(150, 216, 100, fill=(240, 244, 238), outline=COLOR, w=9)
    pts = [(150, 216)] + [(150 + 84 * math.sin(q * u * 2 * math.pi / 24), 216 - 84 * math.cos(q * u * 2 * math.pi / 24)) for q in range(25)]
    tp.poly(pts, fill=(190, 240, 110))
    for i in range(12):
        a = i * math.pi / 6
        tp.line([(150 + 76 * math.sin(a), 216 - 76 * math.cos(a)), (150 + 88 * math.sin(a), 216 - 88 * math.cos(a))], 4, (40, 50, 40))
    a = u * 2 * math.pi
    tp.line([(150, 216), (150 + 76 * math.sin(a), 216 - 76 * math.cos(a))], 8, ROJO)
    tp.circle(150, 216, 10, fill=ROJO)
    z = 1 + 0.35 * max(0, 1 - u * 5)
    tp.text(362, 150, "YA SONÓ", "arialblack", 29, WHITE)
    tp.text(362, 218, str(n), "arialblack", 84 * z, COLOR)
    tp.text(362, 284, "VEZ" if n == 1 else "VECES", "arialblack", 29, WHITE)
    P.vibra(tp, 40, 440, 340, 13 * math.exp(-u * 4), t, 6, COLOR)
""",size=66,sfx="boom",tit="Esta canción dura un segundo ⏱️🤘",alts=("La canción más corta del mundo","1,3 segundos y está en el Guinness"),
 desc="You Suffer, de Napalm Death, dura 1,316 segundos y figura en el Guinness como la canción grabada más corta. La letra entera tiene cuatro palabras.",q="¿Te la sacás?",tags="#guitarra #napalmdeath #recordguinness #metal #curiosidadesdeguitarra")

v(266,"Por qué se te pone la piel de gallina","violeta","lofi",
 "¿Se te pone la piel de gallina con una canción? ¡Es tu cerebro premiándote! En la universidad McGill midieron que libera dopamina, la misma sustancia que con una comida rica. ¡Y empieza antes de la mejor parte, porque la está esperando! ¿Con qué tema te pasa siempre?",
 ["¿PIEL DE GALLINA","CON UN TEMA? ES","TU CEREBRO"],"McGill","cerebro","¡ES TU CEREBRO!",
 [(None,99),("McGill",111),("antes",127)],[(None,"señala"),("cerebro","susto"),("McGill","explica"),("comida","festeja"),("antes","explica"),("Con que","señala")],
 [("McGill","comida","TU CEREBRO","LIBERA DOPAMINA"),("comida","antes","IGUAL QUE CON","UNA COMIDA RICA"),("antes","Con que","EMPIEZA ANTES DE","LA MEJOR PARTE")],
 ("Con que","¿Con qué tema","te pasa?"),"izq","persiana","notas","""
    P.tit(tp, w, "DOPAMINA", COLOR)
    u = (t * 0.33) % 1
    def cur(q):
        return 0.12 + 0.34 * smooth(min(1, max(0, (q - 0.18) / 0.3))) + 0.54 * math.exp(-((q - 0.66) / 0.1) ** 2)
    e = cur(u)
    x, y = 130, 196
    c = P.lerp3((226, 150, 180), (255, 214, 110), min(1, e * 1.2))
    if e > 0.6:
        P.rayos(tp, x, y, 100, 116 + 10 * e, 16, (255, 224, 120), t, 6)
    for a, b, r in ((-46, -22, 36), (-14, -44, 38), (28, -40, 38), (56, -10, 34), (40, 22, 32), (-30, 16, 40), (6, 10, 44), (-60, 8, 26)):
        tp.circle(x + a, y + b, r + 4, fill=WHITE)
    tp.poly([(x + 14, y + 36), (x + 48, y + 34), (x + 38, y + 84), (x + 20, y + 84)], fill=c, outline=WHITE, w=4)
    for a, b, r in ((-46, -22, 36), (-14, -44, 38), (28, -40, 38), (56, -10, 34), (40, 22, 32), (-30, 16, 40), (6, 10, 44), (-60, 8, 26)):
        tp.circle(x + a, y + b, r, fill=c)
    d = tuple(int(v * 0.72) for v in c)
    for p in ([(-70, -14), (-48, -26), (-34, -12), (-16, -24)], [(-10, -70), (0, -50), (22, -56), (32, -36)], [(-40, 26), (-20, 14), (0, 26), (22, 12)], [(40, -12), (58, -22), (72, -8)], [(0, -16), (18, -8), (34, -18)]):
        tp.line([(x + a, y + b) for a, b in p], 5, d)
    tp.line([(250, 292), (450, 292)], 4, WHITE)
    tp.line([(250, 292), (250, 104)], 4, WHITE)
    xs = 250 + 0.66 * 196
    tp.rect(xs - 24, 106, xs + 24, 290, fill=(74, 48, 108))
    pts = [(250 + 196 * q / 40, 290 - 170 * cur(q / 40)) for q in range(41)]
    tp.line(pts, 4, (120, 96, 160))
    tp.line(pts[:max(2, int(u * 40) + 1)], 8, (255, 224, 120))
    tp.circle(250 + 196 * u, 290 - 170 * e, 12, fill=(255, 224, 120), outline=WHITE, w=3)
    tp.text(xs - 26, 320, "LA MEJOR PARTE", "arialblack", 18, WHITE)
""",size=58,tit="¿Piel de gallina con una canción? Es tu cerebro 🧠✨",alts=("La ciencia de los escalofríos","Dopamina en cada estribillo"),
 desc="Un estudio de la Universidad McGill (2011) midió que, cuando una canción nos da escalofríos, el cerebro libera dopamina, incluso antes del momento más fuerte, porque lo está anticipando.",q="¿Con qué tema te pasa siempre?",tags="#musica #cerebro #dopamina #ciencia #curiosidadesdeguitarra")

v(267,"La memoria que más resiste","azul","vals",
 "¡Puede olvidarse de un nombre, y acordarse de una canción entera! En el Alzheimer, la zona del cerebro que guarda la música conocida es de las últimas en dañarse. Lo vieron investigadores en dos mil quince. Por eso, a veces, una canción trae de vuelta a alguien. ¿Qué tema no vas a olvidar nunca?",
 ["SE OLVIDA DE TODO","MENOS DE LAS","CANCIONES"],"Alzheimer","entera","¡LA CANCIÓN QUEDA!",
 [(None,90),("investigadores",111),("Por eso",85)],[(None,"señala"),("entera","festeja"),("Alzheimer","explica"),("investigadores","explica"),("trae","festeja"),("Que tema","señala")],
 [("Alzheimer","investigadores","LA MÚSICA ES DE LO","ÚLTIMO QUE SE BORRA"),("investigadores","Por eso","UN ESTUDIO","DE 2015"),("Por eso","Que tema","UNA CANCIÓN TRAE","DE VUELTA A ALGUIEN")],
 ("Que tema","¿Qué tema no vas","a olvidar nunca?"),"der","fundido","notas","""
    P.tit(tp, w, "LO QUE QUEDA", AC)
    u = (t * 0.24) % 1
    for j, (s, x, y, a) in enumerate((("NOMBRES", 116, 120, -5), ("FECHAS", 356, 128, 5), ("LUGARES", 120, 318, 4), ("CARAS", 368, 312, -5))):
        k = min(1, max(0, (u - 0.1 - j * 0.16) * 5))
        c = P.lerp3(TINTA, (232, 236, 244), k)
        f = P.giro(x, y, 1, a)
        tp.poly([f(-78, -25), f(78, -25), f(78, 25), f(-78, 25)], fill=P.lerp3((214, 226, 250), (250, 251, 254), k), outline=P.lerp3(TINTA, (222, 228, 238), k), w=4)
        tp.text(x, y, s, "arialblack", 25, c)
    z = 1 + 0.06 * math.sin(t * 6)
    P.rayos(tp, 240, 218, 66 * z, 84 * z, 14, (255, 200, 70), t, 6)
    P.corazon(tp, 240, 212, 50 * z, (230, 60, 80))
    P.nota(tp, 230, 228, 0.9 * z, WHITE)
""",size=56,sfx="chime",tit="Se olvida de todo… menos de las canciones 🎶❤️",alts=("La memoria musical resiste","Una canción que trae de vuelta a alguien"),
 desc="Un estudio de 2015 publicado en la revista Brain vio que la zona donde se guarda la música conocida es de las que mejor se conservan en el Alzheimer. Por eso, a veces, una canción logra lo que no logran las palabras.",q="¿Qué tema no vas a olvidar nunca?",tags="#musica #alzheimer #memoria #guitarra #curiosidadesdeguitarra")

v(268,"Vos sí tenés oído","verde","pop",
 "¡Dejá de decir que no tenés oído! La sordera musical de verdad la tienen una o dos personas de cada cien. Si te das cuenta cuando alguien desafina, tu oído funciona. Lo que falta es práctica: cantá una nota, y buscala en la guitarra. ¿Probás ahora?",
 ["DEJÁ DE DECIR","QUE NO TENÉS","OÍDO"],"sordera","oido","¡SÍ TENÉS!",
 [(None,99),("sordera",111),("falta",86)],[(None,"señala"),("oido","susto"),("sordera","explica"),("desafina","festeja"),("falta","explica"),("Probas","señala")],
 [("sordera","desafina","SOLO 1 O 2","DE CADA 100"),("desafina","falta","SI TE DAS CUENTA,","TU OÍDO ANDA"),("falta","Probas","CANTÁ UNA NOTA","Y BUSCALA")],
 ("Probas","¿Probás","ahora?"),"izq","barrido","notas","""
    P.tit(tp, w, "98 DE CADA 100", AC)
    n = min(100, int((t % 4.2) * 46))
    for i in range(100):
        x, y = 60 + (i % 10) * 40, 96 + (i // 10) * 27.5
        mal = i in (37, 74)
        c = (206, 212, 208) if i >= n else ((170, 176, 174) if mal else (AC, COLOR, (240, 170, 50), (60, 140, 220))[(i * 7) % 4])
        b = 2.4 * math.sin(t * 6 + i * 0.7) if i < n and not mal else 0
        tp.circle(x, y - 6 - b, 6, fill=c)
        tp.rect(x - 9, y + 1 - b, x + 9, y + 13 - b, fill=c, r=6)
        if mal and i < n:
            tp.line([(x + 9, y - 13), (x + 17, y - 5)], 3, ROJO)
            tp.line([(x + 17, y - 13), (x + 9, y - 5)], 3, ROJO)
""",size=66,tit="Dejá de decir que no tenés oído 👂🎸",alts=("El oído musical se entrena","Solo 1 o 2 de cada 100 no lo tienen"),
 desc="La amusia congénita, la verdadera sordera musical, afecta a cerca del 1,5 % de las personas. Si notás cuando alguien desafina, tu oído funciona: lo que falta es entrenarlo.",q="¿Probás ahora?",tags="#guitarra #oidomusical #aprenderguitarra #practica #curiosidadesdeguitarra")

v(269,"Arrancar a los 70 también sirve","turquesa","milonga",
 "¿Arrancar a los setenta? ¡Tu cerebro te lo agradece! En Ginebra, personas de sesenta y dos a setenta y ocho años estudiaron música durante seis meses, sin haber tocado nunca. ¿El resultado? Mejoraron la memoria. Nunca es tarde para agarrar la guitarra. ¿A qué edad arrancaste vos?",
 ["ARRANCÓ","A LOS 70 Y SU","CEREBRO MEJORÓ"],"Ginebra","agradece","¡NUNCA ES TARDE!",
 [(None,90),("Ginebra",111),("tarde",120)],[(None,"señala"),("agradece","festeja"),("Ginebra","explica"),("resultado","explica"),("memoria","festeja"),("A que edad","señala")],
 [("Ginebra","resultado","DE 62 A 78 AÑOS","SIN HABER TOCADO"),("resultado","tarde","EN 6 MESES,","MEJOR MEMORIA"),("tarde","A que edad","NUNCA ES TARDE","PARA EMPEZAR")],
 ("A que edad","¿A qué edad","arrancaste vos?"),"der","circulo","notas","""
    P.tit(tp, w, "PRIMERA CLASE", AC)
    m = 5 * math.sin(t * 6)
    P.monigote(tp, 150, 352, 1.62, (200, 90, 70), pelo=(236, 236, 240), brazos=(38, 46 + m), boca=0.2, pant=(60, 80, 120))
    guitar(tp, 138, 258, 0.3, 64, "criolla")
    for d in (-1, 1):
        tp.circle(150 + d * 11, 154, 10, outline=TINTA, w=3)
    P.notas(tp, t, 210, 262, 190, 100, 2, AC, 0.8)
    for i, (s, v_) in enumerate((("MES 1", 0.34), ("MES 3", 0.62), ("MES 6", 0.95))):
        y = 134 + i * 78
        k = smooth(min(1, max(0, (t % 4) * 1.4 - i * 0.7)))
        tp.text(330, y - 18, s, "arialblack", 21, TINTA)
        tp.rect(272, y, 448, y + 24, fill=(222, 236, 234), outline=TINTA, w=3, r=8)
        if k > 0.05:
            tp.rect(272, y, 272 + 176 * v_ * k, y + 24, fill=AC, outline=TINTA, w=3, r=8)
    tp.text(360, 340, "MEMORIA", "arialblack", 26, AC)
""",size=60,tit="Arrancar a los 70 también sirve 👵🎸",alts=("Nunca es tarde para la guitarra","Música, cerebro y seis meses de clases"),
 desc="Un estudio de la Universidad de Ginebra (2023) siguió a personas de 62 a 78 años que nunca habían tocado. Después de seis meses de actividades musicales mejoró su memoria de trabajo.",q="¿A qué edad arrancaste vos?",tags="#guitarra #aprenderguitarra #cerebro #nuncaestarde #curiosidadesdeguitarra")

v(270,"Le dijo que no a Elvis","rojo","folk",
 "¡Le dijo que no a Elvis! Dolly Parton había escrito I Will Always Love You, y él la quería grabar. Pero su manager pedía la mitad de los derechos. Dolly lloró toda la noche, y no aceptó. Años después la cantó Whitney Houston, ¡y dio la vuelta al mundo! ¿Vos qué hubieras hecho?",
 ["ELVIS LE PIDIÓ","SU CANCIÓN Y","DIJO QUE NO"],"Parton","Elvis","¡NO!",
 [(None,130),("manager",82),("Whitney",91)],[(None,"señala"),("Elvis","susto"),("Parton","explica"),("manager","explica"),("lloro","susto"),("Whitney","festeja"),("hubieras","señala")],
 [("Parton","manager","DOLLY PARTON","LA HABÍA ESCRITO"),("manager","Whitney","PEDÍAN LA MITAD","DE LOS DERECHOS"),("Whitney","hubieras","WHITNEY HOUSTON","LA HIZO ETERNA")],
 ("hubieras","¿Vos qué hubieras","hecho?"),"izq","persiana","luces","""
    P.tit(tp, w, "EL CONTRATO", TINTA)
    f = P.giro(170, 222, 1, -4)
    tp.poly([f(-112, -138), f(112, -138), f(112, 138), f(-112, 138)], fill=(255, 253, 244), outline=TINTA, w=5)
    tp.text(*f(0, -112), "DERECHOS", "arialblack", 25, TINTA)
    g = f(0, -30)
    pts = [g] + [(g[0] + 56 * math.sin(math.pi * q / 16), g[1] - 56 * math.cos(math.pi * q / 16)) for q in range(17)]
    tp.circle(g[0], g[1], 58, fill=(255, 210, 120), outline=TINTA, w=4)
    tp.poly(pts, fill=ROJO)
    tp.text(g[0] + 27, g[1], "50%", "arialblack", 22, WHITE)
    for i in range(3):
        tp.line([f(-86, 54 + i * 20), f(86 - i * 30, 54 + i * 20)], 5, (206, 196, 180))
    tp.line([f(-80, 122), f(20, 122)], 3, TINTA)
    u = (t * 0.5) % 1.6
    if u > 0.25:
        z = 1 + 1.4 * max(0, 1 - (u - 0.25) * 8)
        P.cartel(tp, 176, 262, 150 * z, 74 * z, "NO", (255, 253, 244), ROJO, -14, 58 * z, ROJO)
    P.disco(tp, 372, 170, 66, (255, 206, 90), t, 0.55)
    y = 262 + 44 * ((t * 0.8) % 1)
    P.carita(tp, 372, 304, 42, (255, 214, 120), -0.5)
    for d in (-1, 1):
        a = 372 + d * 18
        b = 304 + 44 * ((t * 0.9 + (d > 0) * 0.5) % 1)
        tp.poly([(a, b - 12), (a + 7, b + 2), (a, b + 9), (a - 7, b + 2)], fill=(90, 170, 240))
""",size=62,sfx="boom",tit="Elvis le pidió su canción y dijo que no 🙅‍♀️🎶",alts=("La decisión más difícil de Dolly Parton","El no que valió una fortuna"),
 desc="Elvis quiso grabar I Will Always Love You, pero su manager exigía la mitad de los derechos de autor. Dolly Parton contó que lloró toda la noche y no aceptó. En 1992, la versión de Whitney Houston dio la vuelta al mundo.",q="¿Vos qué hubieras hecho?",tags="#dollyparton #elvis #whitneyhouston #canciones #curiosidadesdeguitarra")

v(271,"La batalla que se ganó con trompetas","lacre","epica",
 "¡Ganó una batalla con trompetas! Gedeón tenía apenas trescientos hombres contra un ejército enorme. De noche rodearon el campamento, tocaron todos juntos, y rompieron cántaros con antorchas adentro. El enemigo se asustó tanto que salió corriendo. Está en Jueces siete. ¿La conocías?",
 ["GANÓ UNA","BATALLA CON","TROMPETAS"],"Gedeon","trompetas","¡CON TROMPETAS!",
 [(None,124),("rompieron",112),("Jueces",94)],[(None,"señala"),("trompetas","susto"),("Gedeon","explica"),("rompieron","festeja"),("enemigo","susto"),("Jueces","explica"),("conocias","señala")],
 [("Gedeon","rodearon","300 HOMBRES CONTRA","UN EJÉRCITO"),("rodearon","enemigo","TROMPETAS, CÁNTAROS","Y ANTORCHAS"),("enemigo","conocias","JUECES 7:","SALIERON CORRIENDO")],
 ("conocias","¿La","conocías?"),"der","barrido","luces","""
    P.tit(tp, w, "¡A LA CUENTA DE TRES!", TINTA)
    k = (t * 0.55) % 1.5
    rot = k > 0.62
    x, y = 336, 244
    if rot:
        P.rayos(tp, x, y - 14, 74, 104 + 8 * math.sin(t * 14), 16, (240, 150, 40), t, 7)
        z = min(1, (k - 0.62) * 5)
        for i, (a, b, g) in enumerate(((-62, -44, 20), (64, -36, -30), (-70, 36, 60), (72, 42, 10), (-26, 78, 100), (30, 84, 40))):
            f = P.giro(x + a * z, y + b * z + 26 * z * z, 0.8, g + 90 * z)
            tp.poly([f(-20, -14), f(16, -18), f(22, 10), f(-8, 18)], fill=(190, 106, 62), outline=TINTA, w=4)
        tp.line([(x, y + 86), (x, y + 10)], 15, (110, 68, 38))
        g = 8 * math.sin(t * 13)
        tp.poly([(x - 28, y + 14), (x - 34, y - 20), (x - 12 + g, y - 78), (x + 4, y - 40), (x + 18 + g, y - 64), (x + 34, y - 16), (x + 26, y + 14)], fill=(246, 140, 34), outline=TINTA, w=4)
        tp.poly([(x - 13, y + 12), (x - 15, y - 12), (x + g * 0.5, y - 42), (x + 15, y - 10), (x + 12, y + 12)], fill=(255, 226, 110))
    else:
        s = 1.5 * math.sin(t * 40) * (k > 0.45)
        tp.poly([(x - 24 + s, y - 84), (x + 24 + s, y - 84), (x + 20 + s, y - 58), (x + 56 + s, y - 14), (x + 50 + s, y + 48), (x + 24 + s, y + 88), (x - 24 + s, y + 88), (x - 50 + s, y + 48), (x - 56 + s, y - 14), (x - 20 + s, y - 58)], fill=(196, 112, 66), outline=TINTA, w=5)
        tp.rect(x - 30 + s, y - 94, x + 30 + s, y - 80, fill=(214, 134, 84), outline=TINTA, w=4, r=5)
        tp.line([(x - 48 + s, y - 8), (x - 24 + s, y + 4), (x + s, y - 8), (x + 24 + s, y + 4), (x + 48 + s, y - 8)], 5, (120, 60, 34))
        if k > 0.4:
            tp.line([(x + 6, y - 70), (x - 8, y - 30), (x + 10, y - 4), (x - 6, y + 40)], 4, (255, 210, 110))
    for j in range(3):
        a = 2 * math.sin(t * 18 + j)
        P.trompeta(tp, 96 + j * 24, 130 + j * 76 + a, 0.62, (240, 186, 70), TINTA, -12 + 4 * math.sin(t * 5 + j))
""",size=64,tit="Ganó una batalla con trompetas 🎺🔥",alts=("Gedeón, 300 hombres y un plan ruidoso","Cántaros, antorchas y trompetas"),
 desc="En Jueces 7, Gedeón ataca de noche con 300 hombres: cada uno con una trompeta y una antorcha escondida en un cántaro. Al tocar y romper los cántaros, el campamento enemigo entró en pánico y huyó.",q="¿La conocías?",tags="#biblia #gedeon #trompeta #historiasbiblicas #curiosidadesdeguitarra")

v(272,"El recital arriba de la muralla","naranja","epica",
 "¡Este recital fue arriba de una muralla! Cuando terminaron de reconstruir los muros de Jerusalén, Nehemías armó dos coros enormes, y los mandó a caminar por encima, uno para cada lado, con arpas y címbalos. Se juntaron en el templo, ¡y la alegría se oía desde lejos! ¿Dónde tocarías vos?",
 ["UN RECITAL","ARRIBA DE UNA","MURALLA"],"terminaron","muralla","¡ALLÁ ARRIBA!",
 [(None,112),("coros",164),("templo",153)],[(None,"señala"),("muralla","susto"),("terminaron","explica"),("coros","explica"),("templo","festeja"),("Donde","señala")],
 [("terminaron","coros","NEHEMÍAS TERMINÓ","LOS MUROS"),("coros","templo","DOS COROS, UNO","PARA CADA LADO"),("templo","Donde","NEHEMÍAS 12:43:","SE OÍA DESDE LEJOS")],
 ("Donde","¿Dónde","tocarías vos?"),"izq","circulo","hojas","""
    P.tit(tp, w, "NEHEMÍAS 12", AC)
    k = (t * 0.2) % 1
    pz, pb = (232, 196, 140), (186, 140, 88)
    for i in range(10):
        tp.rect(24 + i * 44, 232, 48 + i * 44, 256, fill=pz, outline=TINTA, w=4)
    tp.rect(22, 254, 458, 360, fill=pz, outline=TINTA, w=5)
    for j in range(4):
        for i in range(8):
            x = 26 + i * 56 + (j % 2) * 28
            if x + 50 < 456:
                tp.rect(x, 262 + j * 24, x + 50, 282 + j * 24, outline=pb, w=3, r=3)
    tp.rect(196, 288, 284, 360, fill=(110, 70, 40), outline=TINTA, w=5, r=30)
    tp.rect(196, 326, 284, 360, fill=(110, 70, 40))
    ro = ((226, 80, 70), (60, 140, 210), (250, 190, 60), (110, 180, 100), (170, 100, 190))
    for s in (-1, 1):
        for i in range(5):
            d = 40 + i * 38 + 60 * (1 - k) - 34 * k
            x = 240 + s * d
            if 30 < x < 450 and d > 16:
                b = 5 * abs(math.sin(t * 7 + i))
                P.monigote(tp, x, 236 - b, 0.58, ro[(i + (s > 0) * 2) % 5], pelo=((40, 26, 20), (90, 58, 34), (24, 18, 16))[i % 3], brazos=(120, 150) if i % 2 else (70, 60), boca=0.6 * abs(math.sin(t * 6 + i)))
    P.notas(tp, t, 60, 430, 140, 84, 4, AC, 0.6)
""",size=62,tit="Un recital arriba de una muralla 🏰🎶",alts=("Los dos coros de Nehemías","La alegría que se oía desde lejos"),
 desc="En Nehemías 12, para celebrar la reconstrucción de los muros de Jerusalén, dos grandes coros caminaron por encima de la muralla en direcciones opuestas, con címbalos, salterios y arpas, y se encontraron en el templo.",q="¿Dónde tocarías vos?",tags="#biblia #nehemias #coro #historiasbiblicas #curiosidadesdeguitarra")

v(273,"El director que casi tira todo","pizarra","folk",
 "¡Doce salmos llevan la firma de Asaf! Era el director de música del templo, y tocaba los címbalos. En uno cuenta que casi tira todo, porque veía que a los malos les iba bien. ¡Y lo hizo canción! Es el salmo setenta y tres. ¿Vos escribís lo que te pasa?",
 ["EL MÚSICO QUE","CASI TIRA","TODO"],"director","Asaf","¡CASI ABANDONA!",
 [(None,153),("tira",89),("salmo setenta",81)],[(None,"señala"),("Asaf","susto"),("director","explica"),("tira","susto"),("cancion","festeja"),("setenta","explica"),("escribis","señala")],
 [("director","tira","ASAF: CÍMBALOS","Y DIRECCIÓN"),("tira","cancion","A LOS MALOS","LES IBA BIEN"),("cancion","escribis","SALMO 73: LO","CONVIRTIÓ EN CANCIÓN")],
 ("escribis","¿Vos escribís","lo que te pasa?"),"der","persiana","notas","""
    P.tit(tp, w, "SALMOS 50 Y 73 AL 83", COLOR)
    a = abs(math.sin(t * 2.6))
    ch = a < 0.24
    d = 12 + 86 * a
    if ch:
        P.rayos(tp, 240, 190, 94, 114, 18, COLOR, t, 7)
    for s in (-1, 1):
        x = 240 + s * d
        tp.ellipse(x - 22, 104, x + 22, 276, fill=(240, 190, 70), outline=(255, 236, 170), w=5)
        tp.ellipse(x - 13 + s * 4, 146, x + 13 + s * 4, 234, fill=(214, 158, 46))
        tp.ellipse(x + s * 10 - 10, 172, x + s * 10 + 10, 208, fill=(250, 214, 110), outline=(180, 126, 30), w=3)
        tp.line([(x + s * 16, 190), (x + s * 54, 214)], 16, (120, 66, 38))
        tp.circle(x + s * 56, 216, 15, fill=(236, 188, 150), outline=TIZA, w=3)
    u = (t * 0.45) % 1
    n = int(u * 13)
    for i in range(12):
        x = 58 + i * 33
        on = i < n
        tp.rect(x - 13, 312, x + 13, 346, fill=COLOR if on else (58, 88, 72), outline=TIZA, w=3, r=4)
        for j in range(3):
            tp.line([(x - 7, 321 + j * 8), (x + 7, 321 + j * 8)], 2, (60, 50, 30) if on else (110, 140, 122))
""",size=66,sfx="chime",tit="El músico que casi tira todo 😮‍💨🎶",alts=("Asaf, el de los doce salmos","Cuando el enojo se hace canción"),
 desc="Asaf dirigía la música en tiempos de David y tocaba los címbalos (1 Crónicas 16:5). Doce salmos llevan su nombre: el 50 y del 73 al 83. En el 73 confiesa que casi abandona al ver que a los malos les iba bien.",q="¿Vos escribís lo que te pasa?",tags="#biblia #salmos #asaf #adoracion #curiosidadesdeguitarra")
