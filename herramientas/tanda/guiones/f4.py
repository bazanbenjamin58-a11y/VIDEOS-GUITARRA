v(322,"La banda del Titanic","cian","vals",
 "¡Siguieron tocando mientras el Titanic se hundía! Eran ocho músicos, dirigidos por el violinista Wallace Hartley. Tocaron en cubierta para calmar a la gente, y ninguno se salvó. El violín de Hartley apareció en un altillo, en dos mil seis. ¡Lo subastaron por novecientas mil libras! ¿Vos hubieras seguido tocando?",
 ["EL TITANIC SE","HUNDÍA Y ELLOS","TOCABAN IGUAL"],"Eran","hundia","¡SIGUIERON!",
 [(None,136),("Tocaron en",131),("violin de",114)],[(None,"señala"),("hundia","susto"),("Eran","explica"),("Tocaron en","explica"),("Lo subastaron","festeja"),("Vos","señala")],
 [("Eran","Tocaron en","OCHO MÚSICOS Y","WALLACE HARTLEY"),("Tocaron en","violin de","TOCABAN PARA","CALMAR A LA GENTE"),("violin de","Vos","SU VIOLÍN APARECIÓ","EN UN ALTILLO")],
 ("Vos","¿Hubieras seguido","tocando?"),"der","fundido","luces","""
    P.tit(tp, w, "ABRIL DE 1912", AC)
    for j in range(18):
        k = 0.5 + 0.5 * math.sin(t * 3 + j * 1.9)
        tp.circle(44 + (j * 97) % 396, 88 + (j * 41) % 110, 1.4 + 1.8 * k, fill=(220, 236, 255))
    a = -9 - 7 * (0.5 - 0.5 * math.cos(t * 0.8))
    f = P.giro(226, 240 + 10 * math.sin(t * 0.8), 1, a)
    for i in range(4):
        x = -86 + i * 48
        tp.poly([f(x, -84), f(x + 24, -84), f(x + 28, -40), f(x - 2, -40)], fill=(226, 150, 60), outline=(20, 24, 34), w=3)
        tp.poly([f(x, -84), f(x + 24, -84), f(x + 25, -70), f(x - 1, -70)], fill=(30, 34, 46))
        for j in range(2):
            u = (t * 0.5 + j / 2 + i * 0.2) % 1
            px, py = f(x + 12, -92)
            if py - 40 * u > 72:
                tp.circle(px + 16 * u, py - 40 * u, 5 + 9 * u, fill=P.lerp3((120, 130, 150), CARD, u))
    tp.poly([f(-128, -42), f(118, -42), f(126, -8), f(-134, -8)], fill=(238, 240, 246), outline=(20, 24, 34), w=3)
    tp.poly([f(-172, -8), f(160, -8), f(140, 46), f(-150, 46)], fill=(44, 50, 70), outline=(150, 160, 184), w=4)
    tp.line([f(-170, -4), f(158, -4)], 5, (226, 180, 80))
    for i in range(11):
        tp.circle(*f(-116 + i * 22, -26), 5, fill=(255, 220, 110))
        tp.circle(*f(-128 + i * 25, 14), 5, fill=(255, 220, 110))
    P.notas(tp, t, 330, 420, 200, 116, 2, WHITE, 0.7)
    P.notas(tp, t + 0.8, 50, 90, 200, 116, 2, WHITE, 0.7)
    for j, c in enumerate(((52, 110, 170), (34, 80, 138), (20, 54, 104))):
        yb = 268 + j * 26
        tp.poly([(24, 358)] + [(24 + i * 14.4, yb + 6 * math.sin(i * 0.6 + t * (1.6 + 0.5 * j) + j * 2)) for i in range(31)] + [(456, 358)], fill=c)
""",size=66,sfx="boom",tit="El Titanic se hundía… y ellos seguían tocando 🎻🚢",alts=("Los ocho músicos del Titanic","El violín que apareció en un altillo"),
 desc="Los ocho músicos del Titanic, con Wallace Hartley al frente, tocaron para calmar a los pasajeros mientras el barco se hundía. Ninguno sobrevivió. El violín de Hartley apareció en un altillo en 2006 y se subastó en 2013 por £900.000.",q="¿Vos hubieras seguido tocando?",tags="#titanic #violin #historiasreales #musica #curiosidadesdeguitarra")

v(323,"Una página que dura 18 horas","lacre","vals",
 "¡Esta partitura es de una sola página, y dura más de dieciocho horas! Erik Satie anotó que había que repetirla ochocientas cuarenta veces. En Nueva York, en mil novecientos sesenta y tres, varios pianistas se turnaron toda la noche. ¡Y te devolvían plata si aguantabas! ¿Vos cuánto aguantarías?",
 ["UNA SOLA PÁGINA","QUE DURA","18 HORAS"],"Erik","horas","¡18 HORAS!",
 [(None,90),("En Nueva",147),("Y te",91)],[(None,"señala"),("horas","susto"),("Erik","explica"),("En Nueva","explica"),("Y te","festeja"),("Vos","señala")],
 [("Erik","En Nueva","ERIK SATIE:","REPETIR 840 VECES"),("En Nueva","Y te","PIANISTAS","POR TURNOS"),("Y te","Vos","5 CENTAVOS","CADA 20 MINUTOS")],
 ("Vos","¿Vos cuánto","aguantarías?"),"izq","circulo","notas","""
    P.tit(tp, w, "REPETIR 840 VECES", AC)
    tp.rect(126, 84, 354, 266, fill=(255, 250, 232), outline=TINTA, w=4, r=6)
    for s in range(3):
        for k in range(5):
            y = 104 + s * 54 + k * 7
            tp.line([(140, y), (340, y)], 2, (140, 110, 80))
        for i in range(8):
            tp.circle(160 + i * 23, 104 + s * 54 + (i * 5 + s * 3) % 7 * 4, 5, fill=TINTA)
    u = (t * 0.8) % 1
    s = int(t * 2.4) % 3
    x = 140 + 200 * ((t * 2.4) % 1)
    tp.line([(x, 98 + s * 54), (x, 138 + s * 54)], 5, AC)
    q0 = -t * 4
    pts = [(404 + 30 * math.cos(q0 + i * 0.27), 170 + 30 * math.sin(q0 + i * 0.27)) for i in range(18)]
    tp.line(pts, 9, AC)
    fx, fy = pts[-1]
    d = q0 + 17 * 0.27 + math.pi / 2
    f = P.giro(fx, fy, 1, math.degrees(d))
    tp.poly([f(18, 0), f(-6, -15), f(-6, 15)], fill=AC)
    k = P.lerp3((255, 208, 90), (110, 120, 170), 0.5 + 0.5 * math.sin(t * 1.2))
    tp.circle(76, 170, 32, fill=k, outline=TINTA, w=4)
    if math.sin(t * 1.2) > 0:
        tp.circle(90, 158, 26, fill=CARD)
    P.teclado(tp, 60, 284, 330, 352, 12, (int(t * 5) % 12, (int(t * 5) + 4) % 12), (255, 170, 80))
    n = 1 + int(t * 53) % 840
    tp.rect(342, 292, 446, 344, fill=TINTA, r=10)
    tp.text(394, 318, str(n), "arialblack", 36, (255, 214, 130))
""",size=66,sfx="chime",tit="Una sola página… que dura 18 horas 😴🎹",alts=("La partitura que se repite 840 veces","Te devolvían plata si aguantabas"),
 desc="Vexations, de Erik Satie, entra en una página, pero una nota sugiere repetirla 840 veces. En Nueva York, en 1963, la tocaron por turnos durante más de 18 horas, y devolvían 5 centavos por cada 20 minutos que te quedabas.",q="¿Vos cuánto aguantarías?",tags="#piano #eriksatie #musicaclasica #musica #curiosidadesdeguitarra")

v(324,"La guitarra que se derrite","violeta","epica",
 "¡Esta guitarra es de hielo, y se desafina con tu aliento! En el norte de Suecia, Tim Linhart arma instrumentos de hielo, y los hacen sonar adentro de un iglú. Con el calor del público, la afinación se va moviendo. Y cuando llega la primavera, ¡se derriten! ¿La tocarías con guantes?",
 ["ESTA GUITARRA","ES DE HIELO","DE VERDAD"],"En el norte","aliento","¡DE HIELO!",
 [(None,135),("Con el calor",101),("Y cuando",133)],[(None,"señala"),("aliento","susto"),("En el norte","explica"),("Con el calor","explica"),("se derriten","susto"),("La tocarias","señala")],
 [("En el norte","Con el calor","TIM LINHART,","SUECIA"),("Con el calor","Y cuando","EL PÚBLICO","LA DESAFINA"),("Y cuando","La tocarias","EN PRIMAVERA","SE DERRITE")],
 ("La tocarias","¿La tocarías","con guantes?"),"der","persiana","luces","""
    P.tit(tp, w, "¡SE DERRITE!", AC)
    hielo, claro, osc = (150, 212, 244), (226, 246, 255), (78, 146, 196)
    x, y = 236, 262
    tp.rect(x - 15, 92, x + 15, 206, fill=hielo, outline=claro, w=4, r=5)
    tp.poly([(x - 24, 78), (x + 24, 78), (x + 18, 114), (x - 18, 114)], fill=hielo, outline=claro, w=4)
    for r2, c in ((5, claro), (0, hielo)):
        tp.circle(x, y + 26, 66 + r2, fill=c)
        tp.circle(x, y - 38, 49 + r2, fill=c)
    tp.circle(x, y + 26, 66, fill=hielo)
    tp.circle(x, y - 38, 49, fill=hielo)
    tp.circle(x, y - 14, 24, fill=osc, outline=claro, w=4)
    tp.rect(x - 32, y + 38, x + 32, y + 52, fill=osc, outline=claro, w=3, r=4)
    for i in range(6):
        tp.line([(x - 11 + i * 4.4 + 1.6 * math.sin(t * 46 + i + k) * math.sin(math.pi * k / 10), 100 + 200 * k / 10) for k in range(11)], 2, WHITE)
    for a, b, c, d in ((-48, 6, -30, 34), (-40, -52, -26, -30), (34, 54, 50, 32)):
        tp.line([(x + a, y + b), (x + c, y + d)], 6, claro)
    for j in range(7):
        gx = x - 54 + j * 18
        borde = y + 26 + math.sqrt(max(0, 66 ** 2 - (gx - x) ** 2))
        u = (t * 0.7 + j * 0.37) % 1
        largo = 10 + 12 * math.sin(math.pi * min(1, u * 2))
        if borde + largo < 352:
            tp.line([(gx, borde - 4), (gx, borde + largo)], 7, hielo)
    for j in range(5):
        u = (t * 0.9 + j / 5) % 1
        gx = 96 + (j * 71) % 290
        if u < 0.9:
            tp.circle(gx, 300 + 50 * u * u, 5, fill=hielo)
    tp.ellipse(x - 120, 344, x + 120, 362, fill=osc)
    for j in range(9):
        u = (t * 0.16 + j * 0.23) % 1
        fx, fy = 46 + (j * 113) % 392 + 10 * math.sin(t * 1.4 + j), 82 + 250 * u
        if abs(fx - x) > 78:
            for k in range(3):
                q = k * math.pi / 3 + t * 0.6 + j
                tp.line([(fx - 9 * math.cos(q), fy - 9 * math.sin(q)), (fx + 9 * math.cos(q), fy + 9 * math.sin(q))], 3, claro)
""",size=70,sfx="magia",tit="Esta guitarra es de hielo… y se derrite 🧊🎸",alts=("Tocan adentro de un iglú","La guitarra que se desafina con tu aliento"),
 desc="En Luleå, Suecia, Tim Linhart construye guitarras, violines y tambores de hielo para conciertos adentro de un iglú. El calor y el aliento del público van cambiando la afinación, y en primavera los instrumentos se derriten.",q="¿La tocarías con guantes?",tags="#guitarra #hielo #suecia #instrumentosraros #curiosidadesdeguitarra")

v(325,"La orquesta que se hace sopa","verde","pop",
 "¡Esta orquesta toca con verduras, y al final hacen sopa! Es de Viena, y arrancó en mil novecientos noventa y ocho. Compran todo fresco para cada concierto: flautas de zanahoria, tambores de zapallo, trompetas de morrón. Lo que sobra va a la olla, ¡y convidan al público! ¿Qué verdura tocarías vos?",
 ["TOCAN CON","VERDURAS Y","HACEN SOPA"],"Es de","sopa","¡A LA OLLA!",
 [(None,137),("Compran",91),("Lo que",110)],[(None,"señala"),("sopa","susto"),("Es de","explica"),("Compran","explica"),("Lo que","festeja"),("Que verdura","señala")],
 [("Es de","Compran","ORQUESTA DE VIENA,","DESDE 1998"),("Compran","Lo que","FLAUTA DE ZANAHORIA,","TAMBOR DE ZAPALLO"),("Lo que","Que verdura","LO QUE SOBRA","SE HACE SOPA")],
 ("Que verdura","¿Qué verdura","tocarías vos?"),"izq","barrido","hojas","""
    P.tit(tp, w, "¡QUÉ RICA BANDA!", AC)
    f = P.giro(116, 150, 1, -16 + 4 * math.sin(t * 3))
    for a in (-22, 0, 22):
        q = math.radians(180 + a)
        tp.line([f(-66, 0), f(-66 + 34 * math.cos(q), 34 * math.sin(q))], 9, (70, 160, 60))
    tp.poly([f(-70, -19), f(-52, -23), f(82, -6), f(88, 0), f(82, 6), f(-52, 23), f(-70, 19)], fill=(255, 140, 40), outline=TINTA, w=4)
    n = int(t * 5) % 4
    for i in range(4):
        tp.circle(*f(-30 + i * 25, 0), 6.5, fill=(255, 226, 170) if i == n else (120, 56, 14))
    cx, cy = 356, 164
    g = max(0, 1 - ((t * 2.4) % 1) * 5)
    for dx, rx in ((-34, 28), (34, 28), (-17, 30), (17, 30), (0, 28)):
        tp.ellipse(cx + dx - rx, cy - 44 + 4 * g, cx + dx + rx, cy + 46, fill=(240, 130, 36), outline=TINTA, w=4)
    tp.rect(cx - 7, cy - 62 + 4 * g, cx + 7, cy - 38 + 4 * g, fill=(90, 130, 50), outline=TINTA, w=3, r=3)
    b = 26 * abs(math.sin(t * 2.4 * math.pi))
    for s in (-1, 1):
        tp.line([(cx + s * 78, cy - 58 - b), (cx + s * 34, cy - 40 - b * 0.4)], 8, (110, 180, 70))
    tp.poly([(150, 262), (330, 262), (316, 350), (164, 350)], fill=(70, 78, 96), outline=TINTA, w=5)
    tp.ellipse(146, 246, 334, 280, fill=(226, 120, 40), outline=TINTA, w=5)
    for j in range(5):
        u = (t * 1.1 + j / 5) % 1
        tp.circle(178 + j * 31, 264 - 3 * u, 3 + 6 * u, outline=(255, 214, 150), w=3)
    for s in (-1, 1):
        tp.line([(240 + s * 90, 290), (240 + s * 112, 290), (240 + s * 112, 312), (240 + s * 86, 312)], 7, TINTA)
    for j, c in enumerate(((70, 170, 70), (220, 50, 60), (255, 140, 40))):
        u = (t * 0.6 + j / 3) % 1
        x = 70 + j * 20 + (200 - j * 20) * u if j != 1 else 420 - 170 * u
        y = 300 - (118 if j != 1 else 52) * math.sin(math.pi * min(1, u * 1.1)) * (1 if u < 0.9 else 0) - 30 * u
        if u < 0.88:
            q = P.giro(x, y, 1, 360 * u)
            tp.poly([q(-13, -13), q(13, -13), q(13, 13), q(-13, 13)], fill=c, outline=TINTA, w=3)
""",size=74,sfx="chime",tit="Tocan con verduras… y al final hacen sopa 🥕🎶",alts=("La orquesta de Viena que se come","Flauta de zanahoria, tambor de zapallo"),
 desc="La Vegetable Orchestra de Viena existe desde 1998. Para cada concierto compran verduras frescas y arman los instrumentos ese mismo día. Con lo que sobra hacen sopa y la comparten con el público.",q="¿Qué verdura tocarías vos?",tags="#orquestadeverduras #viena #instrumentosraros #musica #curiosidadesdeguitarra")

v(326,"Las ballenas tienen hits","azul","lofi",
 "¡Las ballenas también tienen temas de moda! Unos científicos las escucharon once años en el Pacífico. Una canción nueva aparecía en Australia, y en un par de años ya la cantaban a miles de kilómetros, en la Polinesia. ¡Y la vieja pasaba de moda! ¿Qué tema tenés pegado vos?",
 ["LAS BALLENAS","TAMBIÉN TIENEN","HITS DE MODA"],"Unos","moda","¡DE MODA!",
 [(None,127),("Una cancion",131),("Y la vieja",100)],[(None,"señala"),("moda","susto"),("Unos","explica"),("Una cancion","explica"),("Y la vieja","festeja"),("Que tema","señala")],
 [("Unos","Una cancion","ONCE AÑOS","ESCUCHÁNDOLAS"),("Una cancion","Y la vieja","DE AUSTRALIA","A LA POLINESIA"),("Y la vieja","Que tema","LA CANCIÓN VIEJA","PASABA DE MODA")],
 ("Que tema","¿Qué tema","tenés pegado?"),"der","circulo","notas","""
    P.tit(tp, w, "EL TEMA DEL AÑO", AC)
    for j in range(5):
        tp.rect(24, 84 + j * 56, 456, 140 + j * 56, fill=P.lerp3((150, 214, 246), (24, 74, 150), j / 4))
    c = (t * 0.42) % 1
    hit = (255, 120, 60)

    def ballena(x, y, s, col, f):
        b = 5 * math.sin(t * 2 + f)
        y += b
        tp.poly([(x + 78 * s, y - 2 * s), (x + 112 * s, y - 30 * s - 2 * b), (x + 134 * s, y - 36 * s - 2 * b), (x + 122 * s, y - 14 * s - b), (x + 138 * s, y + 6 * s - b), (x + 112 * s, y + 2 * s), (x + 74 * s, y + 20 * s)], fill=col)
        tp.poly([(x + 92 * s * math.cos(q), y + (34 if math.sin(q) < 0 else 30) * s * math.sin(q)) for q in [i * math.pi / 20 for i in range(41)]], fill=col)
        tp.poly([(x - 88 * s, y + 6 * s)] + [(x + (-86 + i * 13) * s, y + (12 + 18 * math.sin(math.pi * i / 11)) * s) for i in range(12)] + [(x + 58 * s, y + 6 * s)], fill=(230, 240, 250))
        for k in range(4):
            tp.line([(x + (-66 + k * 24) * s, y + 12 * s), (x + (-58 + k * 24) * s, y + 26 * s)], 2.4, (150, 176, 204))
        tp.poly([(x - 8 * s, y + 14 * s), (x + 22 * s, y + 44 * s + b), (x + 34 * s, y + 40 * s + b), (x + 20 * s, y + 12 * s)], fill=P.lerp3(col, (0, 0, 0), 0.25))
        tp.circle(x - 58 * s, y - 2 * s, 4.4 * s, fill=(16, 24, 44))
    B = ((108, 156, 0.62), (214, 238, 0.74), (318, 316, 0.62))
    for i, (x, y, s) in enumerate(B):
        k = max(0, min(1, (c - 0.28 * i) * 9))
        if c > 0.93:
            k *= 1 - (c - 0.93) / 0.07
        ballena(x, y, s, P.lerp3((58, 84, 130), hit, k), i * 1.7)
        if k > 0.5:
            P.nota(tp, x - 84 * s, y - 46 * s + 4 * math.sin(t * 6 + i), 0.62, WHITE)
            P.nota(tp, x - 40 * s, y - 56 * s + 4 * math.sin(t * 6 + i + 2), 0.5, WHITE)
""",size=62,sfx="magia",tit="Las ballenas también tienen hits de moda 🐋🎶",alts=("El tema del año… bajo el agua","De Australia a la Polinesia"),
 desc="Un estudio de 2011 siguió 11 años los cantos de las ballenas jorobadas en el Pacífico Sur. Las canciones nuevas aparecían en el este de Australia y en unos dos años llegaban a la Polinesia Francesa, reemplazando a las anteriores.",q="¿Qué tema tenés pegado vos?",tags="#ballenas #cienciaymusica #musica #datoscuriosos #curiosidadesdeguitarra")

v(327,"Por qué odiás tu voz grabada","naranja","lofi",
 "¿Por qué tu voz grabada te suena horrible? Porque cuando hablás, también te escuchás por los huesos de la cabeza, y eso le suma graves. El celular graba solo lo que viaja por el aire. O sea: así te escuchan los demás. ¡Y ya están acostumbrados! ¿Te bancás tu voz grabada?",
 ["¿POR QUÉ ODIÁS","TU VOZ","GRABADA?"],"Porque","horrible","¿ESE SOY YO?",
 [(None,99),("El celular",87),("O sea",120)],[(None,"señala"),("horrible","susto"),("Porque","explica"),("El celular","explica"),("O sea","festeja"),("Te bancas","señala")],
 [("Porque","El celular","TE ESCUCHÁS POR","LOS HUESOS"),("El celular","O sea","EL CELULAR GRABA","SOLO EL AIRE"),("O sea","Te bancas","ASÍ TE ESCUCHAN","LOS DEMÁS")],
 ("Te bancas","¿Te bancás tu","voz grabada?"),"izq","persiana","notas","""
    P.tit(tp, w, "HUESO + AIRE", AC)
    cx, cy = 136, 186
    for k in range(3):
        u = (t * 1.3 + k / 3) % 1
        tp.circle(cx, cy, 70 + 26 * u, outline=P.lerp3((255, 140, 50), CARD, u), w=8)
    tp.circle(cx, cy, 68, fill=(236, 188, 150), outline=TINTA, w=5)
    tp.poly([(cx + 69 * math.cos(q), cy + 69 * math.sin(q)) for q in [math.pi * 1.04 + i * math.pi * 0.92 / 16 for i in range(17)]] + [(cx + 30, cy - 30), (cx - 24, cy - 36)], fill=(52, 34, 26))
    for s in (-1, 1):
        tp.circle(cx + s * 24, cy - 6, 6, fill=TINTA)
        tp.ellipse(cx + s * 70 - 10, cy - 12, cx + s * 70 + 10, cy + 18, fill=(224, 170, 130), outline=TINTA, w=4)
    m = 5 + 11 * abs(math.sin(t * 8))
    tp.ellipse(cx - 16, cy + 32 - m, cx + 16, cy + 32 + m, fill=(120, 30, 40), outline=TINTA, w=3)
    tp.rect(296, 98, 402, 278, fill=(30, 32, 44), outline=TINTA, w=5, r=16)
    tp.rect(306, 116, 392, 254, fill=(255, 236, 208), r=5)
    tp.circle(349, 266, 6, fill=(120, 126, 146))
    P.onda(tp, 312, 386, 184, 17, t, (226, 60, 60), 5, 0.17)
    tp.circle(324, 134, 7, fill=(226, 60, 60) if math.sin(t * 7) > -0.2 else (246, 190, 170))
    for x0, hs, n in ((76, (1.0, 0.72, 0.5), "VOS"), (290, (0.26, 0.64, 0.5), "CELU")):
        for i, k in enumerate(hs):
            a = 66 * k * (0.86 + 0.14 * math.sin(t * 9 + i * 1.7 + x0))
            tp.rect(x0 + i * 26, 352 - a, x0 + 20 + i * 26, 352, fill=((255, 120, 40), (255, 176, 66), (255, 214, 130))[i], outline=TINTA, w=3, r=3)
        tp.text(x0 + 112, 336, n, "arialblack", 26, TINTA)
""",size=70,sfx="boom",tit="¿Por qué odiás tu voz grabada? 😬🎙️",alts=("Te escuchás por los huesos","Así te escuchan los demás"),
 desc="Cuando hablás, tu voz te llega por el aire y también por los huesos de la cabeza, que refuerzan los graves. La grabación solo tiene la parte del aire, y por eso te suena más finita y rara.",q="¿Te bancás tu voz grabada?",tags="#voz #cantar #musica #datoscuriosos #curiosidadesdeguitarra")

v(328,"Dos cerebros en la misma onda","lima","lofi",
 "¡Cuando dos guitarristas tocan juntos, sus cerebros se sincronizan! Lo midieron en Alemania, con cascos de electrodos, mientras tocaban a dúo la misma melodía. Las ondas cerebrales se alineaban, sobre todo al arrancar y en las partes más difíciles. ¡Eso es estar en la misma onda! ¿Con quién tocás vos?",
 ["DOS GUITARRAS","JUNTAS: DOS","CEREBROS IGUALES"],"Lo midieron","cerebros","¡EN SERIO!",
 [(None,111),("Las ondas",113),("Eso es",93)],[(None,"señala"),("cerebros","susto"),("Lo midieron","explica"),("Las ondas","explica"),("Eso es","festeja"),("Con quien","señala")],
 [("Lo midieron","Las ondas","CASCOS CON","ELECTRODOS"),("Las ondas","Eso es","LAS ONDAS","SE ALINEAN"),("Eso es","Con quien","EN LA MISMA ONDA,","DE VERDAD")],
 ("Con quien","¿Con quién","tocás vos?"),"der","circulo","luces","""
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "¡EN LA MISMA ONDA!" if u > 0.9 else "CADA UNO POR SU LADO", AC, m=36)
    for s, x, piel, pelo in ((-1, 112, (236, 188, 150), (60, 38, 28)), (1, 368, (176, 124, 90), (30, 22, 20))):
        y = 160 + 3 * math.sin(t * 6)
        tp.circle(x, y, 54, fill=piel, outline=(12, 18, 14), w=5)
        tp.poly([(x + 55 * math.cos(q), y + 55 * math.sin(q)) for q in [math.pi * 1.02 + i * math.pi * 0.96 / 14 for i in range(15)]] + [(x + 40, y - 14), (x - 40, y - 14)], fill=(60, 74, 66), outline=(12, 18, 14), w=4)
        for i in range(6):
            q = math.pi * (1.12 + i * 0.152)
            on = math.sin(t * 10 + i * 1.3 + (0 if u > 0.9 else x)) > 0.2
            tp.circle(x + 49 * math.cos(q), y + 49 * math.sin(q), 8, fill=AC if on else (110, 130, 116), outline=(12, 18, 14), w=3)
        for d in (-1, 1):
            tp.circle(x + d * 18, y + 8, 5, fill=(12, 18, 14))
        tp.line([(x - 13, y + 26), (x, y + 31), (x + 13, y + 26)], 5, (12, 18, 14))
        guitar(tp, x + s * -52, 178, 0.17, s * -24, "acustica" if s < 0 else "electrica")
    F = 0.052
    for k, c, f0 in ((0, (255, 170, 70), 0), (1, (90, 210, 255), 2.6)):
        y = 262 + 46 * k * (1 - u * 0.62)
        pts = [(50 + i * 5, y + 24 * math.sin(i * 5 * F * (1 + (0.5 * k + 0.12) * (1 - u)) - t * 7 + f0 * (1 - u))) for i in range(77)]
        tp.line(pts, 8, c)
""",size=58,sfx="magia",tit="Dos guitarristas, un mismo cerebro 🧠🎸",alts=("Tocar juntos sincroniza los cerebros","Estar en la misma onda, literal"),
 desc="Investigadores del Instituto Max Planck midieron la actividad cerebral de parejas de guitarristas tocando a dúo. Las ondas se sincronizaban más al arrancar y en los momentos que pedían más coordinación.",q="¿Con quién tocás vos?",tags="#guitarra #cerebro #cienciaymusica #tocarjuntos #curiosidadesdeguitarra",tt={'x': 'alineaban'})

v(329,"El sonido de Windows se hizo en una Mac","cian","lofi",
 "¡El sonido de Windows noventa y cinco se hizo en una Mac! Microsoft le pidió al músico Brian Eno algo optimista, futurista y emotivo, ¡de unos tres segundos! Él compuso ochenta y cuatro versiones. Y años después confesó que nunca usó una PC, porque no le gustan. ¿Te acordás cómo sonaba?",
 ["EL SONIDO DE","WINDOWS SE HIZO","EN UNA MAC"],"Microsoft","Mac","¡EN UNA MAC!",
 [(None,141),("El compuso",87),("Y anos",119)],[(None,"señala"),("Mac","susto"),("Microsoft","explica"),("El compuso","explica"),("Y anos","festeja"),("Te acordas","señala")],
 [("Microsoft","El compuso","OPTIMISTA, FUTURISTA","Y EN 3 SEGUNDOS"),("El compuso","Y anos","BRIAN ENO HIZO","84 VERSIONES"),("Y anos","Te acordas","NUNCA USÓ","UNA PC")],
 ("Te acordas","¿Te acordás","cómo sonaba?"),"izq","fundido","luces","""
    c = (t % 4.0) / 4.0
    P.tit(tp, w, "VERSIÓN %d DE 84" % (1 + int(t * 6.5) % 84), AC)
    beige, som = (222, 212, 188), (176, 166, 142)
    tp.rect(108, 86, 372, 292, fill=beige, outline=(12, 14, 20), w=5, r=16)
    tp.rect(130, 104, 350, 260, fill=(70, 160, 226), outline=som, w=6, r=8)
    for j in range(3):
        x = 156 + (j * 86 + t * 16) % 240
        y = 132 + j * 25
        for dx, r in ((-20, 11), (0, 17), (20, 12)):
            if 142 < x + dx < 338:
                tp.circle(x + dx, y, min(r, x + dx - 133, 347 - x - dx), fill=WHITE)
    tp.rect(156, 222, 324, 242, fill=(20, 40, 70), outline=WHITE, w=3, r=6)
    n = int(11 * min(1, c * 1.35))
    for i in range(n):
        tp.rect(161 + i * 14.6, 227, 172 + i * 14.6, 237, fill=(140, 240, 120), r=2)
    tp.circle(346, 276, 6, fill=(120, 240, 120) if math.sin(t * 8) > 0 else (60, 110, 60))
    tp.poly([(196, 292), (284, 292), (300, 318), (180, 318)], fill=som, outline=(12, 14, 20), w=4)
    tp.rect(84, 318, 396, 356, fill=beige, outline=(12, 14, 20), w=5, r=8)
    for i in range(12):
        for k in range(2):
            on = (int(t * 9) * 7 + k * 5) % 12 == i
            tp.rect(98 + i * 24, 325 + k * 14, 117 + i * 24, 335 + k * 14, fill=AC if on else (244, 238, 222), r=2)
    if c > 0.74:
        k = (c - 0.74) / 0.26
        for j in range(3):
            r = 40 + 130 * k - j * 24
            if r > 20:
                for s in (-1, 1):
                    tp.line([(240 + s * (120 + r * 0.5 * math.cos(q)), 184 + r * 0.7 * math.sin(q)) for q in [math.radians(d) for d in range(-40, 41, 10)]], 6, P.lerp3(AC, CARD, k))
""",size=62,sfx="magia",tit="El sonido de Windows 95 se hizo… ¡en una Mac! 💻🎶",alts=("84 versiones para 3 segundos","El músico que odiaba las PC"),
 desc="Microsoft le pidió a Brian Eno un sonido inspirador, optimista, futurista y sentimental para Windows 95, de unos 3 segundos. Entregó 84 versiones, y en una entrevista contó que lo hizo en una Mac porque no le gustan las PC.",q="¿Te acordás cómo sonaba?",tags="#windows95 #brianeno #nostalgia #musica #curiosidadesdeguitarra")

v(330,"La madre del MP3","oro","pop",
 "¡El MP3 se ajustó con la voz de una cantante! Karlheinz Brandenburg, uno de sus creadores, lo probaba con Tom's Diner, de Suzanne Vega, que es a capela. Al principio sonaba horrible. Lo corrigió una y otra vez, hasta que la voz sonó natural. ¡Por eso le dicen la madre del MP3! ¿Usabas MP3?",
 ["EL MP3 SE HIZO","CON LA VOZ DE","UNA CANTANTE"],"Karlheinz","cantante","¡CON SU VOZ!",
 [(None,111),("Al principio",141),("Por eso",102)],[(None,"señala"),("cantante","susto"),("Karlheinz","explica"),("Al principio","explica"),("Por eso","festeja"),("Usabas","señala")],
 [("Karlheinz","Al principio","LO PROBABAN CON","TOM'S DINER"),("Al principio","Por eso","AL PRINCIPIO","SONABA HORRIBLE"),("Por eso","Usabas","SUZANNE VEGA:","MADRE DEL MP3")],
 ("Usabas","¿Usabas","MP3?"),"der","persiana","luces","""
    P.tit(tp, w, "¡A COMPRIMIR!", AC)
    u = P.ida_vuelta(t, 0.7, 0.7)
    ax, ay = 156 - 62 * u, 92 - 62 * u
    cx, cy = 240, 226
    te = 3 * math.sin(t * 60) if 0.05 < u < 0.95 else 0
    tp.rect(cx - ax + te, cy - ay, cx + ax + te, cy + ay, fill=P.lerp3((66, 110, 190), (236, 120, 50), u), outline=WHITE, w=5, r=12)
    if u < 0.6:
        n = 19
        for i in range(n):
            x = cx - ax + 20 + i * (2 * ax - 40) / (n - 1)
            a = (ay - 18) * (0.25 + 0.75 * abs(math.sin(i * 1.1 + t * 5)))
            tp.line([(x + te, cy - a), (x + te, cy + a)], 7, (220, 234, 255))
    else:
        tp.text(cx + te, cy, "MP3", "arialblack", 44, WHITE)
    for s in (-1, 1):
        y = cy + s * (ay + 14)
        tp.rect(cx - 128, y - 11, cx + 128, y + 11, fill=(120, 126, 142), outline=(12, 14, 20), w=4, r=5)
        x = cx + s * (ax + 14)
        tp.rect(x - 11, cy - 58, x + 11, cy + 58, fill=(120, 126, 142), outline=(12, 14, 20), w=4, r=5)
    for s in (-1, 1):
        tp.line([(cx, cy + s * (ay + 25)), (cx, cy + s * 134)], 13, (170, 176, 192))
        if ax + 25 < 196:
            tp.line([(cx + s * (ax + 25), cy), (cx + s * 200, cy)], 13, (170, 176, 192))
    if u > 0.85:
        P.notas(tp, t, 74, 406, 160, 92, 4, AC, 0.7)
""",size=64,sfx="chime",tit="El MP3 se ajustó con la voz de una cantante 🎧🎤",alts=("La madre del MP3","Tom's Diner y el formato que cambió todo"),
 desc="Para mejorar la compresión del MP3, Karlheinz Brandenburg usó Tom's Diner, de Suzanne Vega, cantada sin instrumentos. Las primeras pruebas distorsionaban la voz. Por eso a ella la apodaron la madre del MP3.",q="¿Usabas MP3?",tags="#mp3 #suzannevega #nostalgia #musica #curiosidadesdeguitarra")

v(331,"La guitarra que Dylan olvidó en un avión","rojo","folk",
 "¡Bob Dylan se olvidó una guitarra histórica en un avión! Era la eléctrica que enchufó en Newport, en mil novecientos sesenta y cinco, cuando parte del público lo abucheó. La familia del piloto la guardó casi cincuenta años. Se subastó en dos mil trece, ¡en casi un millón de dólares! ¿Aplauso o abucheo?",
 ["DYLAN SE OLVIDÓ","SU GUITARRA EN","UN AVIÓN"],"Era","avion","¡OLVIDADA!",
 [(None,109),("La familia",114),("Se subasto",91)],[(None,"señala"),("avion","susto"),("Era","explica"),("La familia","explica"),("Se subasto","festeja"),("Aplauso","señala")],
 [("Era","La familia","NEWPORT, 1965:","LO ABUCHEARON"),("La familia","Se subasto","GUARDADA CASI","50 AÑOS"),("Se subasto","Aplauso","US$ 965.000","EN 2013")],
 ("Aplauso","¿Aplauso","o abucheo?"),"izq","barrido","luces","""
    P.tit(tp, w, "OBJETO PERDIDO", AC, m=38)
    for j in range(4):
        x = 460 - (j * 127 + t * 70) % 470
        y = 96 + (j * 47) % 74
        if 66 < x < 424:
            for dx, r in ((-18, 10), (0, 15), (18, 11)):
                tp.circle(x + dx, y, r, fill=(196, 220, 240))
    b = 5 * math.sin(t * 2)
    x, y = 214, 146 + b
    tp.poly([(x - 128, y - 8), (x - 154, y - 52), (x - 126, y - 52), (x - 92, y - 12)], fill=AC, outline=TINTA, w=4)
    tp.poly([(x - 138, y - 6), (x - 60, y - 24), (x + 80, y - 26), (x + 122, y - 14), (x + 146, y + 4), (x + 118, y + 20), (x - 70, y + 24)], fill=WHITE, outline=TINTA, w=5)
    tp.poly([(x + 88, y - 24), (x + 118, y - 14), (x + 126, y - 6), (x + 90, y - 6)], fill=(150, 206, 240), outline=TINTA, w=3)
    for i in range(6):
        tp.circle(x - 54 + i * 24, y - 5, 7, fill=(150, 206, 240), outline=TINTA, w=3)
    tp.poly([(x - 12, y + 8), (x + 44, y + 8), (x - 6, y + 56), (x - 38, y + 56)], fill=(214, 218, 228), outline=TINTA, w=4)
    q = t * 30
    tp.line([(x + 150, y + 4 - 30 * math.cos(q)), (x + 150, y + 4 + 30 * math.cos(q))], 6, (120, 126, 142))
    guitar(tp, 156, 306, 0.3, 82 + 3 * math.sin(t * 2.3), "electrica")
    f = P.giro(356, 306, 1, 12 * math.sin(t * 2.6))
    tp.line([(300, 298), f(-34, 0)], 4, TINTA)
    tp.poly([f(-46, 0), f(-32, -24), f(82, -24), f(82, 24), f(-32, 24)], fill=(255, 220, 120), outline=TINTA, w=4)
    tp.circle(*f(-30, 0), 5, fill=TINTA)
    tp.text(*f(29, 0), "¿DE QUIÉN?", "arialblack", 15, TINTA)
""",size=64,sfx="boom",tit="Dylan se olvidó su guitarra en un avión ✈️🎸",alts=("La guitarra del abucheo más famoso","Casi 50 años guardada en una casa"),
 desc="Bob Dylan dejó en un avión privado la Stratocaster que había tocado en Newport 1965, cuando se pasó a la eléctrica y parte del público lo abucheó. La familia del piloto la guardó, y en 2013 se subastó en US$ 965.000.",q="¿Vos lo aplaudías o lo abucheabas?",tags="#guitarra #bobdylan #stratocaster #newport #curiosidadesdeguitarra")

v(332,"Aserejé es un rap mal escuchado","naranja","pop",
 "¡El estribillo de Aserejé es un rap mal escuchado! En la canción, Diego pide su tema preferido: Rapper's Delight, un clásico de mil novecientos setenta y nueve. Y lo canta como le suena: I said a hip hop, the hippie… ¡aserejé, ja, dejé! ¿Qué canción cantás vos en inventado?",
 ["ASEREJÉ ES","UN RAP MAL","ESCUCHADO"],"En la cancion","rap","¡ES UN RAP!",
 [(None,156),("un clasico",83),("Y lo canta",128)],[(None,"señala"),("rap","susto"),("En la cancion","explica"),("un clasico","explica"),("Y lo canta","festeja"),("Que cancion","señala")],
 [("En la cancion","un clasico","DIEGO PIDE SU","TEMA PREFERIDO"),("un clasico","Y lo canta","RAPPER'S DELIGHT,","1979"),("Y lo canta","Que cancion","I SAID A HIP HOP =","ASEREJÉ")],
 ("Que cancion","¿Qué canción cantás","en inventado?"),"der","circulo","luces","""
    P.tit(tp, w, "LO QUE ENTENDIÓ DIEGO", AC)
    a = 4 * math.sin(t * 6)
    tp.rect(36, 92 + a * 0.4, 218, 166 + a * 0.4, fill=(48, 44, 62), outline=TINTA, w=4, r=18)
    tp.poly([(70, 164 + a * 0.4), (98, 164 + a * 0.4), (72, 190)], fill=(48, 44, 62))
    tp.text(127, 116 + a * 0.4, "I SAID A", "arialblack", 23, (255, 214, 130))
    tp.text(127, 144 + a * 0.4, "HIP HOP...", "arialblack", 23, (255, 214, 130))
    k = 1 + 0.05 * math.sin(t * 9)
    tp.rect(262, 88 - a, 446, 170 - a, fill=(255, 176, 66), outline=TINTA, w=4, r=18)
    tp.poly([(382, 168 - a), (410, 168 - a), (408, 194)], fill=(255, 176, 66))
    tp.text(354, 129 - a, "¡ASEREJÉ!", "arialblack", 27 * k, (120, 30, 40))
    tp.line([(224, 128), (242, 128)], 7, AC)
    tp.poly([(240, 116), (257, 128), (240, 140)], fill=AC)
    f = t * 5.2
    for i, (x, c, pe) in enumerate(((112, (226, 60, 70), (60, 34, 24)), (240, (255, 196, 40), (30, 22, 20)), (368, (226, 60, 70), (110, 66, 36)))):
        b = 7 * abs(math.sin(f + i * 0.5))
        s = math.sin(f + i * 0.5)
        P.monigote(tp, x + 9 * s, 358 - b, 1.06, c, pelo=pe, brazos=(95 + 60 * s, 95 - 60 * s), boca=0.4 + 0.4 * abs(s), pant=(40, 60, 120))
""",size=74,sfx="magia",tit="Aserejé es un rap mal escuchado 🕺🎤",alts=("Lo que en realidad canta Diego","Rapper's Delight en versión inventada"),
 desc="El estribillo de Aserejé imita cómo le suena a Diego el comienzo de Rapper's Delight, de The Sugarhill Gang (1979): I said a hip hop, the hippie… Las Ketchup lo contaron en varias entrevistas.",q="¿Qué canción cantás vos en inventado?",tags="#asereje #lasketchup #hiphop #nostalgia #curiosidadesdeguitarra")

v(333,"El Himno duraba veinte minutos","azul","epica",
 "¡El Himno Nacional Argentino duraba veinte minutos! Se aprobó en mil ochocientos trece, con letra de Vicente López y Planes, y música de Blas Parera. Tenía muchísimas estrofas. En mil novecientos veinticuatro lo acortaron a unos tres minutos y medio: el que cantamos hoy. ¿Te lo aguantarías entero, parado?",
 ["EL HIMNO","DURABA VEINTE","MINUTOS"],"Se aprobo","veinte","¡20 MINUTOS!",
 [(None,98),("Tenia",107),("En mil novecientos",103)],[(None,"señala"),("veinte","susto"),("Se aprobo","explica"),("Tenia","explica"),("lo acortaron","festeja"),("Te lo aguantarias","señala")],
 [("Se aprobo","Tenia","1813: LÓPEZ Y PLANES","Y BLAS PARERA"),("Tenia","lo acortaron","MUCHÍSIMAS","ESTROFAS"),("lo acortaron","Te lo aguantarias","1924: QUEDÓ EN","3 MINUTOS Y MEDIO")],
 ("Te lo aguantarias","¿Te lo aguantarías","entero?"),"izq","fundido","luces","""
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "VERSIÓN DE HOY" if u > 0.9 else "VERSIÓN ORIGINAL", AC)
    tp.line([(98, 88), (98, 262)], 9, (150, 120, 80))
    tp.circle(98, 86, 9, fill=(255, 206, 80), outline=TINTA, w=3)
    N = 26
    dx = 280 / N

    def y(i, k):
        return 98 + 48 * k + 10 * math.sin(i * 0.42 - t * 5) * (i / N) ** 0.6
    for k, c in enumerate(((116, 192, 240), WHITE, (116, 192, 240))):
        tp.poly([(102 + i * dx, y(i, k)) for i in range(N + 1)] + [(102 + i * dx, y(i, k + 1)) for i in range(N, -1, -1)], fill=c)
    tp.line([(102 + i * dx, y(i, 0)) for i in range(N + 1)] + [(102 + i * dx, y(i, 3)) for i in range(N, -1, -1)] + [(102, y(0, 0))], 3, TINTA)
    sx, sy = 242, y(13, 1.5)
    P.rayos(tp, sx, sy, 15, 23, 14, (246, 178, 40), 0, 4)
    tp.circle(sx, sy, 14, fill=(255, 206, 80), outline=(214, 140, 20), w=3)
    m = 20 - 16.5 * u
    tp.rect(52, 288, 428, 318, fill=(222, 230, 242), outline=TINTA, w=4, r=12)
    tp.rect(56, 292, 56 + 368 * m / 20, 314, fill=P.lerp3((230, 90, 60), (40, 170, 90), u), r=9)
    tp.text(240, 342, "%d:%02d MINUTOS" % (int(m), int(m * 60) % 60), "arialblack", 30, TINTA)
""",size=58,sfx="boom",tit="El Himno Argentino duraba 20 minutos 🇦🇷⏱️",alts=("La versión que nadie canta","Lo acortaron en 1924"),
 desc="La Marcha Patriótica de 1813, con letra de Vicente López y Planes y música de Blas Parera, duraba unos 20 minutos. En 1924 quedó la versión de unos tres minutos y medio que cantamos hoy.",q="¿Te lo aguantarías entero, parado?",tags="#himnonacionalargentino #argentina #historia #musica #curiosidadesdeguitarra",tt={'x': 'acortaron'})
