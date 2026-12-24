v(310,"Piaf le prestó su escenario","violeta","vals",
 "¡Édith Piaf le prestó su escenario a un guitarrista argentino! Era mil novecientos cincuenta, en París. Atahualpa Yupanqui recién llegaba, y casi nadie lo conocía. Piaf lo escuchó tocar, y lo invitó a su propio recital. ¡Y Europa lo descubrió! ¿Cuál es tu tema preferido de él?",
 ["LA GRAN PIAF","LE PRESTÓ SU","ESCENARIO"],"Atahualpa","argentino","¡A UN ARGENTINO!",
 [(None,142),("Piaf lo",91),("Europa",97)],[(None,"señala"),("argentino","susto"),("Atahualpa","explica"),("Piaf lo","explica"),("Europa","festeja"),("Cual","señala")],
 [("Atahualpa","Piaf lo","ATAHUALPA YUPANQUI,","PARÍS, 1950"),("Piaf lo","Europa","PIAF LO ESCUCHÓ","Y LO INVITÓ"),("Europa","Cual","DE ARGENTINA","A TODA EUROPA")],
 ("Cual","¿Tu tema preferido","de Yupanqui?"),"izq","fundido","luces","""
    P.tit(tp, w, "PARÍS, 1950", AC)
    oro = (255, 206, 110)
    x = 122
    tp.poly([(x - 62, 354), (x - 40, 270), (x - 16, 176), (x - 4, 96), (x + 4, 96), (x + 16, 176), (x + 40, 270), (x + 62, 354), (x + 34, 354), (x + 22, 312), (x, 300), (x - 22, 312), (x - 34, 354)], fill=(120, 84, 120), outline=oro, w=4)
    for y, a in ((270, 46), (300, 54), (178, 21)):
        tp.rect(x - a, y - 6, x + a, y + 6, fill=oro, r=3)
    for y0, y1, a0, a1 in ((188, 226, 15, 24), (226, 264, 24, 37)):
        tp.line([(x - a0, y0), (x + a1, y1)], 3, oro)
        tp.line([(x + a0, y0), (x - a1, y1)], 3, oro)
    for j in range(16):
        k = 0.5 + 0.5 * math.sin(t * 9 + j * 2.7)
        y = 110 + j * 15
        a = 4 + (y - 96) * (0.13 if y < 180 else 0.2)
        tp.circle(x + a * (1 if j % 2 else -1), y, 1.5 + 4 * k, fill=(255, 246, 214))
    tp.poly([(330, 82), (362, 82), (444, 350), (248, 350)], fill=(74, 58, 96))
    tp.ellipse(246, 334, 446, 364, fill=(108, 88, 130))
    guitar(tp, 346, 278, 0.38, 3 + 5 * math.sin(t * 2.4), "criolla")
    P.notas(tp, t, 244, 300, 300, 110, 3, AC, 0.8)
""",size=70,sfx="magia",tit="La gran Piaf le prestó su escenario a un argentino 🇫🇷🎸",alts=("De la pampa a París","La noche que Europa descubrió a Yupanqui"),
 desc="En julio de 1950, Édith Piaf compartió su recital de París con Atahualpa Yupanqui, que recién llegaba a Francia. Desde esa noche, Europa empezó a escuchar su guitarra.",q="¿Cuál es tu tema preferido de Yupanqui?",tags="#guitarra #atahualpayupanqui #folklore #edithpiaf #curiosidadesdeguitarra")

v(311,"El himno que parecía aburrido","azul","folk",
 "¡León Gieco pensó que su canción más famosa era aburrida y monótona! La escribió en mil novecientos setenta y ocho, y casi no la graba. Charly García la escuchó, y le dijo que la grabara. Se llamaba Sólo le pido a Dios, ¡y la cantó el mundo entero! ¿La sabés tocar?",
 ["LE PARECIÓ","ABURRIDA Y FUE","UN HIMNO"],"La escribio","aburrida","¿ABURRIDA?",
 [(None,138),("Charly",87),("Solo le",121)],[(None,"señala"),("aburrida","susto"),("La escribio","explica"),("Charly","explica"),("la canto","festeja"),("La sabes","señala")],
 [("La escribio","Charly","LEÓN GIECO","CASI NO LA GRABA"),("Charly","Solo le","CHARLY GARCÍA:","GRABALA"),("Solo le","La sabes","SÓLO LE PIDO","A DIOS")],
 ("La sabes","¿La sabés","tocar?"),"der","circulo","notas","""
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "¡UN HIMNO!" if u > 0.5 else "¿ABURRIDA?", (36, 150, 70) if u > 0.5 else AC)
    P.carita(tp, 122, 216, 76, P.lerp3((170, 186, 210), (255, 210, 80), u), -0.7 + 1.7 * u)
    if u < 0.5:
        for j in range(3):
            k = (t * 0.6 + j / 3) % 1
            tp.text(186 + 34 * k + j * 4, 150 - 46 * k, "Z", "arialblack", 18 + 16 * k, (120, 140, 176))
    else:
        for s in (-1, 1):
            P.corazon(tp, 122 + s * 74, 126 + 6 * math.sin(t * 6 + s), 13, (232, 60, 80))
    tp.rect(238, 108, 448, 322, fill=(24, 32, 50), outline=TINTA, w=5, r=14)
    for i in range(13):
        a = 5 + (16 + 62 * u) * abs(math.sin(i * 1.3 + t * (3 + 5 * u))) * (0.15 + 0.85 * u)
        tp.rect(252 + i * 14.4, 200 - a, 261 + i * 14.4, 200 + a, fill=P.lerp3((110, 130, 160), (90, 220, 130), u), r=4)
    on = math.sin(t * 6) > -0.3
    tp.circle(272, 298, 11, fill=(236, 50, 60) if on else (90, 30, 40))
    tp.text(322, 298, "REC", "arialblack", 26, WHITE)
""",size=68,sfx="chime",tit="Le parecía aburrida… y fue un himno 🕊️🎸",alts=("Casi no graba su mejor canción","El consejo que le dieron a León Gieco"),
 desc="León Gieco contó que Sólo le pido a Dios le parecía aburrida y monótona, y que Charly García le insistió en que la grabara. Salió en 1978 y se cantó en todo el mundo.",q="¿La sabés tocar?",tags="#guitarra #leongieco #sololepidoadios #rocknacional #curiosidadesdeguitarra",tt={'x': 'Se llamaba'})

v(312,"La guitarra de siete cuerdas de Compay","naranja","bossa",
 "¡Inventó una guitarra de siete cuerdas, y el mundo lo descubrió a los ochenta y nueve! Compay Segundo juntó la guitarra con el tres cubano, y la llamó armónico. Tocó toda la vida en Cuba, hasta que llegó Buena Vista Social Club. ¿Vos qué cuerda le agregarías a la tuya?",
 ["INVENTÓ UNA","GUITARRA DE","7 CUERDAS"],"Compay","ochenta","¡A LOS 89!",
 [(None,92),("Toco",98),("hasta",91)],[(None,"señala"),("ochenta","susto"),("Compay","explica"),("Toco","explica"),("Buena","festeja"),("Vos","señala")],
 [("Compay","Toco","GUITARRA + TRES","= ARMÓNICO"),("Toco","hasta","UNA VIDA ENTERA","TOCANDO EN CUBA"),("hasta","Vos","BUENA VISTA","SOCIAL CLUB")],
 ("Vos","¿Qué cuerda","le agregarías?"),"izq","barrido","hojas","""
    P.tit(tp, w, "¡UNA MÁS!", AC)
    tp.rect(48, 92, 432, 356, fill=(198, 128, 66), outline=TINTA, w=5, r=18)
    for i in range(6):
        tp.line([(60, 116 + i * 44), (420, 120 + i * 44 + 4 * math.sin(i))], 2, (180, 112, 54))
    cx, cy = 240, 216
    for r, c in ((94, (120, 70, 34)), (88, (240, 206, 140)), (78, (120, 70, 34)), (70, (40, 24, 16))):
        tp.circle(cx, cy, r, fill=c)
    n = int(t * 3) % 7
    for i in range(7):
        x = 171 + i * 23
        nueva = i == 3
        a = 5 * (1 - (t * 3) % 1) if i == n else 0
        col = (255, 92, 40) if nueva else (250, 240, 214)
        tp.line([(x + a * math.sin(math.pi * k / 20) * math.sin(t * 50 + k * 0.6), 94 + 258 * k / 20) for k in range(21)], 6 if nueva else 4, col)
    tp.rect(150, 318, 330, 340, fill=(74, 42, 24), outline=TINTA, w=4, r=5)
    p = 1 + 0.1 * math.sin(t * 6)
    tp.circle(376, 140, 36 * p, fill=(255, 92, 40), outline=TINTA, w=5)
    tp.text(376, 140, "7", "arialblack", 42 * p, WHITE)
    tp.ellipse(60, 154, 168, 184, fill=(250, 240, 214), outline=TINTA, w=4)
    tp.poly([(82, 168), (86, 128), (100, 118), (114, 124), (128, 118), (142, 128), (146, 168)], fill=(250, 240, 214), outline=TINTA, w=4)
    tp.poly([(83, 166), (84, 152), (144, 152), (145, 166)], fill=(30, 30, 40))
""",size=74,sfx="magia",tit="Inventó una guitarra de 7 cuerdas 🇨🇺🎸",alts=("Famoso en todo el mundo a los 89","El armónico de Compay Segundo"),
 desc="Compay Segundo creó el armónico, una guitarra de siete cuerdas que mezcla la guitarra con el tres cubano. Tocó toda su vida, y la fama mundial le llegó con Buena Vista Social Club, cerca de los 90 años.",q="¿Qué cuerda le agregarías a tu guitarra?",tags="#guitarra #compaysegundo #buenavistasocialclub #cuba #curiosidadesdeguitarra")

v(313,"El bandoneón nació para la iglesia","lacre","milonga",
 "¡El bandoneón, el alma del tango, nació para tocar música de iglesia! Lleva el nombre de Heinrich Band, un alemán de hace casi doscientos años. Servía para las iglesias que no podían pagar un órgano. Los inmigrantes lo trajeron a Buenos Aires, ¡y se volvió tanguero! ¿Lo juntarías con tu guitarra?",
 ["EL BANDONEÓN","NACIÓ PARA","LA IGLESIA"],"Lleva","iglesia","¡DE IGLESIA!",
 [(None,143),("Servia",108),("Los inmigrantes",100)],[(None,"señala"),("iglesia","susto"),("Lleva","explica"),("Servia","explica"),("tanguero","festeja"),("Lo juntarias","señala")],
 [("Lleva","Servia","HEINRICH BAND,","ALEMANIA"),("Servia","Los inmigrantes","PARA IGLESIAS","SIN ÓRGANO"),("Los inmigrantes","Lo juntarias","VINO EN BARCO","Y SE HIZO TANGUERO")],
 ("Lo juntarias","¿Lo juntarías","con tu guitarra?"),"der","persiana","notas","""
    P.tit(tp, w, "BANDONEÓN", AC)
    k = 0.5 + 0.5 * math.sin(t * 2.1)
    ab = 44 + 62 * k
    cx, cy, H = 240, 238, 82
    c = 6 * math.sin(t * 2.1 + 0.6)
    n = 9
    for i in range(n):
        x0, x1 = cx - ab + 2 * ab * i / n, cx - ab + 2 * ab * (i + 1) / n
        xm = (x0 + x1) / 2
        q0, q1 = math.sin(math.pi * i / n), math.sin(math.pi * (i + 1) / n)
        up = lambda q: cy - H + 10 - (12 + c) * q
        dn = lambda q: cy + H - 10 - (12 + c) * q
        tp.poly([(x0, up(q0) + 9), (xm, up((q0 + q1) / 2) - 7), (x1, up(q1) + 9), (x1, dn(q1) - 9), (xm, dn((q0 + q1) / 2) + 7), (x0, dn(q0) - 9)], fill=(150, 46, 40) if i % 2 else (124, 34, 34), outline=TINTA, w=3)
        tp.line([(xm, up((q0 + q1) / 2) - 5), (xm, dn((q0 + q1) / 2) + 5)], 3, (240, 200, 120))
    for s in (-1, 1):
        x = cx + s * (ab + 38)
        tp.rect(x - 40, cy - H, x + 40, cy + H, fill=(54, 34, 26), outline=TINTA, w=5, r=8)
        tp.rect(x - 32, cy - H + 8, x + 32, cy + H - 8, outline=(214, 170, 90), w=3, r=6)
        for i in range(3):
            for j in range(5):
                on = (int(t * 5) + i * 2 + j + (3 if s > 0 else 0)) % 7 == 0
                tp.circle(x - 18 + i * 18, cy - 44 + j * 22, 7 if on else 6, fill=(255, 200, 90) if on else (246, 240, 224))
    P.notas(tp, t, 90, 390, 146, 100, 3, AC, 0.6)
""",size=72,sfx="chime",tit="El bandoneón nació para tocar en la iglesia ⛪🎶",alts=("El alma del tango es alemana","De Alemania a Buenos Aires"),
 desc="El bandoneón lleva el nombre del alemán Heinrich Band, que lo vendía en la década de 1840 para música religiosa y popular, en especial para iglesias que no podían pagar un órgano. Los inmigrantes lo trajeron al Río de la Plata.",q="¿Lo juntarías con tu guitarra?",tags="#bandoneon #tango #historiadelamusica #guitarra #curiosidadesdeguitarra")

v(314,"El tambor que se escucha a cinco kilómetros","rojo","folk",
 "¿Por qué se llama bombo legüero? ¡Porque dicen que se escucha a una legua: cinco kilómetros! Se hace con un tronco ahuecado, y con cuero que todavía tiene pelo. Por eso suena tan grave y tan profundo. Sumale una guitarra, ¡y ya tenés una peña! ¿Tocaste alguna vez con bombo?",
 ["ESTE TAMBOR SE","ESCUCHA A CINCO","KILÓMETROS"],"Se hace","legua","¡UNA LEGUA!",
 [(None,138),("Por eso",93),("Sumale",110)],[(None,"señala"),("legua","susto"),("Se hace","explica"),("Por eso","explica"),("Sumale","festeja"),("Tocaste","señala")],
 [("Se hace","Por eso","TRONCO AHUECADO","Y CUERO CON PELO"),("Por eso","Sumale","SUENA GRAVE","Y PROFUNDO"),("Sumale","Tocaste","BOMBO + GUITARRA","= PEÑA")],
 ("Tocaste","¿Tocaste alguna","vez con bombo?"),"izq","circulo","luces","""
    P.tit(tp, w, "BOMBO LEGÜERO", AC, m=38)
    c = (t * 2.2) % 1
    g = max(0, 1 - c * 5)
    cx, cy = 150, 214
    for k in range(4):
        u = (t * 0.55 + k / 4) % 1
        r = 92 + 230 * u
        a = [math.radians(q) for q in range(-24, 25, 4)]
        tp.line([(cx + r * math.cos(q), cy + r * 0.62 * math.sin(q)) for q in a], 8, P.lerp3(AC, CARD, 0.15 + 0.85 * u))
    tp.rect(cx - 78, cy - 58, cx + 78, cy + 74, fill=(150, 96, 54), outline=TINTA, w=5, r=10)
    for i in range(7):
        x = cx - 70 + i * 23.4
        tp.line([(x, cy - 44), (x + 11.7, cy + 60), (x + 23.4 if i < 6 else x, cy - 44)], 4, (240, 224, 190))
    tp.rect(cx - 86, cy + 56, cx + 86, cy + 78, fill=(112, 66, 34), outline=TINTA, w=4, r=8)
    tp.ellipse(cx - 86, cy - 84 + 3 * g, cx + 86, cy - 32 + 3 * g, fill=(112, 66, 34), outline=TINTA, w=5)
    tp.ellipse(cx - 72, cy - 78 + 4 * g, cx + 72, cy - 40 + 4 * g, fill=(222, 196, 156), outline=TINTA, w=3)
    for i in range(12):
        q = i * math.pi / 6
        tp.line([(cx + 58 * math.cos(q), cy - 59 + 14 * math.sin(q)), (cx + 74 * math.cos(q), cy - 59 + 21 * math.sin(q))], 4, (160, 112, 74))
    b = 30 * math.sin(math.pi * c)
    tp.line([(cx + 92, cy - 96 - b), (cx + 24, cy - 64 - b * 0.5)], 9, (206, 160, 104))
    tp.circle(cx + 20, cy - 63 - b * 0.5, 15, fill=(236, 226, 206), outline=TINTA, w=4)
    tp.poly([(388, 236), (420, 210), (452, 236)], fill=AC, outline=TINTA, w=4)
    tp.rect(396, 234, 444, 270, fill=(255, 236, 200), outline=TINTA, w=4)
    tp.rect(413, 248, 427, 270, fill=(112, 66, 34))
    tp.line([(110, 322), (430, 322)], 6, TINTA)
    for x in (110, 430):
        tp.line([(x, 308), (x, 336)], 6, TINTA)
    tp.rect(206, 304, 334, 342, fill=CARD)
    tp.text(270, 323, "5 KM", "arialblack", 34, AC)
""",size=64,sfx="boom",tit="Este tambor se escucha a 5 kilómetros 🥁🇦🇷",alts=("Por qué se llama bombo legüero","El latido del folklore"),
 desc="El bombo legüero lleva ese nombre porque se dice que su sonido llega a una legua (unos 5 km). Se hace ahuecando un tronco y se le ponen cueros con pelo, por eso suena grave y profundo.",q="¿Tocaste alguna vez con bombo?",tags="#folklore #bomboleguero #guitarra #argentina #curiosidadesdeguitarra")

v(315,"El instrumento que se toca de a dos","turquesa","folk",
 "¡Este instrumento no se puede tocar solo! El siku de los Andes viene en dos mitades: ira y arca. Cada músico tiene la mitad de las notas, y la melodía salta de uno al otro, como una charla. Si falta tu compañero, ¡no hay canción! ¿Con quién lo tocarías vos?",
 ["ESTE INSTRUMENTO","NO SE PUEDE","TOCAR SOLO"],"El siku","solo","¡DE A DOS!",
 [(None,79),("Cada",133),("Si falta",124)],[(None,"señala"),("solo","susto"),("El siku","explica"),("Cada","explica"),("Si falta","susto"),("Con quien","señala")],
 [("El siku","Cada","DOS MITADES:","IRA Y ARCA"),("Cada","Si falta","CADA UNO TIENE","LA MITAD"),("Si falta","Con quien","SIN COMPAÑERO","NO HAY CANCIÓN")],
 ("Con quien","¿Con quién","lo tocarías?"),"der","fundido","hojas","""
    P.tit(tp, w, "IRA Y ARCA", AC, m=40)
    v = t * 2.6
    n = int(v)
    f = v - n
    sec = (0, 1, 2, 3, 4, 3, 2, 1, 4, 5, 3, 1)
    caña, osc = (226, 184, 112), (150, 104, 52)

    def tubo(lado, i):
        if lado == 0:
            return 70 + i * 25
        return 286 + i * 25

    def largo(i):
        return 168 - i * 19
    for lado in (0, 1):
        for i in range(6 if lado == 0 else 7):
            x, L = tubo(lado, i), largo(i + (0.5 if lado else 0))
            on = n % 2 == lado and sec[(n // 2) % 12] == i
            tp.rect(x - 11, 162, x + 11, 162 + L, fill=(255, 150, 70) if on else caña, outline=TINTA, w=3, r=9)
            tp.ellipse(x - 11, 154, x + 11, 170, fill=osc, outline=TINTA, w=3)
        a, b = tubo(lado, 0) - 15, tubo(lado, 5 if lado == 0 else 6) + 15
        for y in (190, 206):
            tp.rect(a, y, b, y + 9, fill=(200, 50, 70) if y == 190 else AC, outline=TINTA, w=2)

    def boca(k):
        return tubo(k % 2, sec[(k // 2) % 12])
    xa, xb = boca(n), boca(n + 1)
    u = smooth(f)
    x, y = xa + (xb - xa) * u, 146 - 50 * math.sin(math.pi * u)
    tp.circle(x, y, 13, fill=(255, 92, 60), outline=TINTA, w=4)
    for d in (1, 2, 3):
        g = max(0, u - 0.09 * d)
        tp.circle(xa + (xb - xa) * g, 146 - 50 * math.sin(math.pi * g), 9 - 2 * d, fill=(255, 170, 130))
""",size=62,sfx="magia",tit="Este instrumento no se puede tocar solo 🎶🏔️",alts=("La melodía que se toca de a dos","El siku: una charla entre dos músicos"),
 desc="El siku andino se divide en dos partes, ira y arca, y cada una tiene la mitad de las notas. Dos músicos se alternan para armar la melodía: ninguno la puede tocar completa solo.",q="¿Con quién lo tocarías vos?",tags="#siku #musicaandina #folklore #musica #curiosidadesdeguitarra")

v(316,"El instrumento de Benjamin Franklin","cian","vals",
 "¡Benjamin Franklin, el del pararrayos, también inventó un instrumento! Vio a un músico tocar copas con agua, y se le ocurrió apilar los vidrios en un eje que gira. Con el dedo mojado, suena como un fantasma. ¡Hasta Mozart escribió para él! ¿Probaste hacer sonar una copa?",
 ["FRANKLIN TAMBIÉN","INVENTÓ UN","INSTRUMENTO"],"Vio","instrumento","¡DE VIDRIO!",
 [(None,111),("Con el dedo",132),("Hasta",90)],[(None,"señala"),("instrumento","susto"),("Vio","explica"),("Con el dedo","explica"),("Hasta","festeja"),("Probaste","señala")],
 [("Vio","Con el dedo","COPAS DE VIDRIO","EN UN EJE QUE GIRA"),("Con el dedo","Hasta","SE TOCA CON EL","DEDO MOJADO"),("Hasta","Probaste","HASTA MOZART","ESCRIBIÓ PARA ÉL")],
 ("Probaste","¿Probaste hacer","sonar una copa?"),"izq","circulo","luces","""
    P.tit(tp, w, "ARMÓNICA DE VIDRIO", AC)
    cy = 226
    for x in (62, 418):
        tp.line([(x, cy), (x - 16, 356)], 9, (150, 104, 66))
        tp.line([(x, cy), (x + 16, 356)], 9, (150, 104, 66))
    tp.line([(44, cy), (436, cy)], 9, (196, 160, 90))
    N = 13
    act = int(t * 1.6) % N
    for i in range(N):
        x = 96 + i * 25
        ry = 92 - i * 4.6
        on = i == act
        tp.ellipse(x - 21, cy - ry, x + 21, cy + ry, fill=(150, 236, 255) if on else P.lerp3((60, 120, 150), (100, 170, 196), i / N), outline=(226, 250, 255) if on else (150, 210, 230), w=5 if on else 3)
        q = t * 5 + i * 0.7
        for d in (0, math.pi):
            if math.cos(q + d) > 0:
                tp.circle(x + 6, cy + ry * 0.8 * math.sin(q + d), 4, fill=WHITE)
    tp.line([(84, cy), (430, cy)], 5, (255, 214, 120))
    q = t * 5
    tp.line([(436, cy), (436 + 18 * math.cos(q), cy + 30 * math.sin(q))], 8, (196, 160, 90))
    x, y = 96 + act * 25, cy - (92 - act * 4.6)
    tp.poly([(x - 12, 84), (x - 13, y - 14), (x, y + 1), (x + 13, y - 14), (x + 12, 84)], fill=(236, 188, 150), outline=(20, 24, 34), w=4)
    for j in range(3):
        u = (t * 0.9 + j / 3) % 1
        tp.circle(x, y, 10 + 34 * u, outline=P.lerp3(AC, CARD, u), w=4)
""",size=54,sfx="magia",tit="El del pararrayos inventó un instrumento ⚡🎶",alts=("La armónica de vidrio","Mozart escribió para este invento"),
 desc="En 1761, Benjamin Franklin creó la armónica de vidrio después de ver un concierto con copas. Son recipientes de vidrio en un eje que gira, y se tocan con los dedos mojados. Mozart le escribió música.",q="¿Probaste hacer sonar una copa?",tags="#musica #benjaminfranklin #mozart #instrumentosraros #curiosidadesdeguitarra")

v(317,"El inventor que sobrevivía a todo","oro","blues",
 "¡El inventor del saxo casi no llega a grande! De chico, Adolphe Sax se cayó de un tercer piso, se tragó un alfiler, y hasta tomó ácido creyendo que era leche. Los vecinos le decían el fantasma. ¡Sobrevivió a todo, e inventó el saxofón! ¿Vos de qué te salvaste?",
 ["EL INVENTOR DEL","SAXO CASI NO","LLEGA A GRANDE"],"De chico","grande","¡CASI NO LLEGA!",
 [(None,98),("Los vecinos",145),("Sobrevivio",102)],[(None,"señala"),("grande","susto"),("De chico","explica"),("Los vecinos","susto"),("Sobrevivio","festeja"),("Vos","señala")],
 [("De chico","Los vecinos","SE CAYÓ DE UN","TERCER PISO"),("Los vecinos","Sobrevivio","LE DECÍAN","EL FANTASMA"),("Sobrevivio","Vos","E INVENTÓ","EL SAXOFÓN")],
 ("Vos","¿Vos de qué","te salvaste?"),"der","persiana","luces","""
    P.tit(tp, w, "ADOLPHE SAX", AC)
    b = 5 * math.sin(t * 2.6)
    ruta = ((96, 124, 8), (118, 104, 9), (142, 108, 10), (156, 130, 12), (166, 190, 15), (178, 262, 19), (196, 314, 23), (232, 330, 27), (264, 306, 31), (280, 256, 36), (290, 216, 43))
    pts = []
    for (x0, y0, r0), (x1, y1, r1) in zip(ruta, ruta[1:]):
        for k in range(8):
            u = k / 8
            pts.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + b, r0 + (r1 - r0) * u))
    pts.append((ruta[-1][0], ruta[-1][1] + b, ruta[-1][2]))
    for x, y, r in pts:
        tp.circle(x, y, r + 4, fill=(110, 70, 16))
    for x, y, r in pts:
        tp.circle(x, y, r, fill=(236, 178, 62))
    for x, y, r in pts[24:]:
        tp.circle(x - r * 0.35, y, r * 0.22, fill=(255, 226, 140))
    tp.ellipse(292 - 52, 206 + b - 20, 292 + 52, 206 + b + 18, fill=(96, 60, 14), outline=(255, 226, 140), w=6)
    for i in range(5):
        tp.circle(178 + i * 4.4, 176 + i * 31 + b, 10, fill=(255, 240, 200), outline=(110, 70, 16), w=4)
    tp.line([(80, 134 + b), (102, 120 + b)], 13, (30, 30, 36))
    P.notas(tp, t, 262, 330, 176, 92, 3, AC, 0.7)
    x, y = 396 + 14 * math.sin(t * 1.3), 226 + 14 * math.sin(t * 2.1)
    fan = [(x + 38 * math.cos(q), y - 16 + 42 * math.sin(q)) for q in [math.pi + i * math.pi / 12 for i in range(13)]]
    fan += [(x + 38 - i * 9.5, y + 52 + 8 * math.sin(i * 1.57 + t * 6)) for i in range(9)]
    tp.poly(fan, fill=(244, 246, 255), outline=(170, 176, 200), w=4)
    for s in (-1, 1):
        tp.ellipse(x + s * 14 - 6, y - 24, x + s * 14 + 6, y - 6, fill=(30, 30, 40))
    tp.ellipse(x - 7, y + 2, x + 7, y + 14, fill=(30, 30, 40))
""",size=62,sfx="boom",tit="El inventor del saxo sobrevivió a TODO 👻🎷",alts=("Los vecinos le decían el fantasma","La infancia imposible de Adolphe Sax"),
 desc="De chico, Adolphe Sax se cayó de un tercer piso, tomó agua con ácido creyendo que era leche, se tragó un alfiler y se quemó más de una vez. En su pueblo de Bélgica lo llamaban el pequeño Sax, el fantasma. De grande inventó el saxofón.",q="¿Vos de qué te salvaste?",tags="#saxofon #adolphesax #historiadelamusica #musica #curiosidadesdeguitarra")

v(318,"El autotune salió del petróleo","verde","pop",
 "¡El autotune lo inventó un ingeniero que buscaba petróleo! Andy Hildebrand usaba ondas de sonido para ver debajo de la tierra. En una comida, una mujer le pidió en broma una máquina para cantar afinada. ¡Y se dio cuenta de que la matemática era casi la misma! ¿Autotune sí, o no?",
 ["EL AUTOTUNE","SALIÓ DE BUSCAR","PETRÓLEO"],"Andy","petroleo","¡PETRÓLEO!",
 [(None,130),("En una",102),("se dio",87)],[(None,"señala"),("petroleo","susto"),("Andy","explica"),("En una","explica"),("se dio","festeja"),("Autotune si","señala")],
 [("Andy","En una","SONIDO PARA VER","BAJO LA TIERRA"),("En una","se dio","UN CHISTE","EN UNA COMIDA"),("se dio","Autotune si","1997: NACE","EL AUTO-TUNE")],
 ("Autotune si","¿Autotune","sí, o no?"),"izq","barrido","luces","""
    P.tit(tp, w, "DEL PETRÓLEO AL POP", AC)
    for y0, y1, c in ((232, 270, (196, 150, 96)), (270, 306, (166, 116, 70)), (306, 338, (126, 84, 52)), (338, 364, (92, 60, 42))):
        tp.rect(24, y0, 456, y1, fill=c)
    tp.ellipse(56, 318, 236, 358, fill=(24, 22, 28))
    tp.rect(24, 226, 456, 236, fill=(110, 176, 80))
    a = 0.24 * math.sin(t * 2.6)
    px, py = 142, 138
    tp.poly([(118, 228), (138, 140), (146, 140), (166, 228)], fill=(90, 100, 116), outline=TINTA, w=4)

    def g(dx, dy):
        return (px + dx * math.cos(a) - dy * math.sin(a), py + dx * math.sin(a) + dy * math.cos(a))
    tp.poly([g(-66, -8), g(58, -8), g(58, 8), g(-66, 8)], fill=(214, 60, 50), outline=TINTA, w=4)
    tp.poly([g(-94, -24), g(-64, -20), g(-64, 20), g(-92, 26), g(-84, 0)], fill=(214, 60, 50), outline=TINTA, w=4)
    tp.poly([g(48, 0), g(82, -6), g(82, 30), g(48, 26)], fill=(90, 100, 116), outline=TINTA, w=4)
    hx, hy = g(-90, 22)
    tp.line([(hx, hy), (54, 236)], 5, TINTA)
    tp.line([(54, 236), (92, 330)], 7, (150, 156, 170))
    for j in range(4):
        u = (t * 0.7 + j / 4) % 1
        r = 14 + 96 * u
        tp.line([(330 + r * math.cos(q), 238 + r * math.sin(q)) for q in [math.radians(d) for d in range(24, 157, 11)]], 5, P.lerp3((255, 236, 160), (126, 84, 52), u))
    k = P.paso(t, TT, "x", dur=0.7)
    pts = [(250 + i * 5, 150 + (1 - k) * (20 * math.sin(i * 0.5 + t * 6) + 12 * math.sin(i * 1.23 - t * 4)) + k * 24 * (1 if (i // 8) % 2 else -1)) for i in range(41)]
    tp.line(pts, 8, P.lerp3((226, 80, 60), AC, k))
    tp.text(350, 206, "AFINADO" if k > 0.6 else "DESAFINADO", "arialblack", 22, TINTA)
""",size=59,sfx="chime",tit="El autotune salió de buscar petróleo 🛢️🎤",alts=("Un chiste en una comida lo cambió todo","La matemática que afina a los cantantes"),
 desc="Andy Hildebrand procesaba ondas sísmicas para la industria petrolera. En una comida, alguien le dijo en broma que hiciera una caja para cantar afinado, y se dio cuenta de que podía usar una matemática parecida. Auto-Tune salió en 1997.",q="¿Autotune sí, o no?",tags="#autotune #produccionmusical #musica #cantar #curiosidadesdeguitarra",tt={'x': 'afinada'})

v(319,"La canción más antigua estaba en una piedra","pizarra","epica",
 "¡La canción completa más antigua del mundo estaba en una piedra, y la usaban para apoyar macetas! Tiene casi dos mil años. Un griego, Seikilos, la mandó grabar en una columna. Dice: mientras vivas, brillá, y no estés triste por nada. ¿Qué frase dejarías grabada vos?",
 ["LA CANCIÓN MÁS","ANTIGUA ESTABA","BAJO UNA MACETA"],"Tiene","macetas","¡UNA MACETA!",
 [(None,129),("Un griego",107),("Dice",105)],[(None,"señala"),("macetas","susto"),("Tiene","explica"),("Un griego","explica"),("Dice","festeja"),("Que frase","señala")],
 [("Tiene","Dice","LA COLUMNA","DE SEIKILOS"),("Dice","y no","MIENTRAS VIVAS,","BRILLÁ"),("y no","Que frase","NO ESTÉS TRISTE","POR NADA")],
 ("Que frase","¿Qué frase","dejarías vos?"),"der","fundido","hojas","""
    P.tit(tp, w, "CASI 2000 AÑOS", AC)
    x = 240
    s = 5 * math.sin(t * 1.9)
    tp.line([(x, 132), (x - 4 + s, 104)], 6, (120, 200, 110))
    for i in range(6):
        q = i * math.pi / 3 + 0.2 * math.sin(t)
        tp.circle(x - 4 + s + 13 * math.cos(q), 98 + 13 * math.sin(q), 8, fill=(255, 130, 120))
    tp.circle(x - 4 + s, 98, 8, fill=(255, 214, 90))
    for d in (-1, 1):
        tp.ellipse(x + d * 16 - 14, 116, x + d * 16 + 14, 130, fill=(120, 200, 110))
    tp.poly([(x - 34, 130), (x + 34, 130), (x + 25, 168), (x - 25, 168)], fill=(206, 104, 62), outline=(120, 56, 30), w=4)
    tp.rect(x - 38, 124, x + 38, 138, fill=(222, 122, 78), outline=(120, 56, 30), w=4, r=4)
    tp.rect(x - 92, 168, x + 92, 186, fill=(214, 208, 192), outline=(120, 116, 104), w=4, r=4)
    tp.rect(x - 78, 186, x + 78, 362, fill=(196, 190, 174), outline=(120, 116, 104), w=4)
    tp.rect(x - 78, 188, x - 60, 360, fill=(222, 218, 204))
    ls = ("ΟΣΟΝ ΖΗΣ", "ΦΑΙΝΟΥ", "ΜΗΔΕΝ ΟΛΩΣ", "ΣΥ ΛΥΠΟΥ")
    n = int(t * 1.3) % 5
    for i, l in enumerate(ls):
        tp.text(x + 6, 212 + i * 38, l, "arialblack", min(27, 134 / (0.72 * len(l))), (200, 84, 20) if i == n else (104, 98, 86))
    P.notas(tp, t, 58, 118, 330, 120, 3, AC, 0.9)
    P.notas(tp, t + 1.1, 362, 420, 330, 120, 3, AC, 0.9)
""",size=60,sfx="magia",tit="La canción más antigua estaba bajo una maceta 🏺🎶",alts=("Una canción de casi 2000 años","Mientras vivas, brillá"),
 desc="El epitafio de Seikilos, grabado en una columna de los siglos I o II, es la composición completa con notación más antigua que se conserva. Apareció en Turquía en 1883 y llegó a usarse como pedestal de macetas. Hoy está en Copenhague.",q="¿Qué frase dejarías grabada vos?",tags="#historiadelamusica #seikilos #grecia #musica #curiosidadesdeguitarra")

v(320,"Un violín millonario en el taxi","azul","pop",
 "¡Se olvidó un violín de cuatro millones de dólares en un taxi! Pasó en Estados Unidos, en dos mil ocho. El chofer, Mohamed Khalil, lo encontró y lo devolvió. Para agradecerle, Philippe Quint les tocó media hora a los taxistas, ¡en plena parada! ¿Vos qué te olvidaste en un viaje?",
 ["SE OLVIDÓ EN UN","TAXI UN VIOLÍN","DE 4 MILLONES"],"Paso","taxi","¡EN UN TAXI!",
 [(None,147),("El chofer",106),("Para",100)],[(None,"señala"),("taxi","susto"),("Paso","explica"),("El chofer","festeja"),("Para","explica"),("Vos","señala")],
 [("Paso","El chofer","UN STRADIVARIUS","PERDIDO EN 2008"),("El chofer","Para","MOHAMED KHALIL","LO DEVOLVIÓ"),("Para","Vos","UN CONCIERTO","PARA LOS TAXISTAS")],
 ("Vos","¿Qué te olvidaste","en un viaje?"),"izq","barrido","luces","""
    P.tit(tp, w, "US$ 4 MILLONES", AC)
    for i in range(9):
        x = (i * 62 - t * 60) % 558 - 60
        a = 44 + (i * 37) % 3 * 5
        y = 118 + (i * 53) % 72
        x0, x1 = max(24, x), min(456, x + a)
        if x1 - x0 > 8:
            tp.rect(x0, y, x1, 300, fill=(206, 220, 242))
            for k in range(3):
                for j in range(2):
                    vx = x + 9 + j * 20
                    if 28 < vx < 440:
                        tp.rect(vx, y + 14 + k * 26, vx + 11, y + 28 + k * 26, fill=(255, 226, 130))
    tp.rect(24, 312, 456, 360, fill=(70, 78, 96))
    for i in range(8):
        x = (i * 62 - t * 260) % 496 - 30
        if 28 < x < 420:
            tp.rect(x, 333, x + 32, 340, fill=(255, 226, 130))
    b = 2.5 * math.sin(t * 17)
    amar = (255, 200, 40)
    tp.poly([(146, 236 + b), (184, 172 + b), (314, 172 + b), (352, 236 + b)], fill=amar, outline=TINTA, w=5)
    tp.poly([(166, 232 + b), (194, 184 + b), (242, 184 + b), (242, 232 + b)], fill=(190, 226, 246), outline=TINTA, w=4)
    tp.poly([(254, 232 + b), (254, 184 + b), (306, 184 + b), (332, 232 + b)], fill=(190, 226, 246), outline=TINTA, w=4)
    f = P.giro(212, 214 + b, 0.62, 62)
    tp.line([f(0, -20), f(0, -78)], 6, (70, 40, 24))
    for a, y, r in ((0, -8, 19), (0, 24, 24)):
        tp.circle(*f(a, y), r * 0.62 + 2, fill=TINTA)
    for a, y, r in ((0, -8, 19), (0, 24, 24)):
        tp.circle(*f(a, y), r * 0.62, fill=(200, 92, 34))
    tp.line([f(0, 34), f(0, -60)], 3, (250, 240, 214))
    tp.rect(100, 234 + b, 400, 304 + b, fill=amar, outline=TINTA, w=5, r=18)
    for i in range(17):
        for k in range(2):
            if (i + k) % 2 == 0:
                tp.rect(108 + i * 17, 256 + k * 9 + b, 125 + i * 17, 265 + k * 9 + b, fill=(30, 32, 40))
    tp.rect(214, 150 + b, 286, 174 + b, fill=WHITE, outline=TINTA, w=4, r=5)
    tp.text(250, 162 + b, "TAXI", "arialblack", 19, TINTA)
    tp.circle(394, 262 + b, 9, fill=(255, 250, 210), outline=TINTA, w=3)
    for x in (166, 334):
        tp.circle(x, 308, 31, fill=(34, 36, 46), outline=TINTA, w=4)
        tp.circle(x, 308, 15, fill=(206, 212, 224))
        for j in range(3):
            q = t * 9 + j * 2 * math.pi / 3
            tp.line([(x, 308), (x + 14 * math.cos(q), 308 + 14 * math.sin(q))], 4, (110, 118, 134))
""",size=62,sfx="boom",tit="Se olvidó un violín de 4 millones en un taxi 🚕🎻",alts=("El taxista que devolvió un Stradivarius","Un concierto para los taxistas"),
 desc="En abril de 2008, el violinista Philippe Quint se olvidó un Stradivarius de unos US$ 4 millones en un taxi de Newark. El chofer, Mohamed Khalil, se lo devolvió, y Quint les regaló un concierto de media hora a los taxistas.",q="¿Qué te olvidaste vos en un viaje?",tags="#violin #stradivarius #historiasreales #musica #curiosidadesdeguitarra")

v(321,"El genio que nadie reconoció","cian","vals",
 "¡Uno de los mejores violinistas del mundo tocó en el subte, y casi nadie paró! Era Joshua Bell, con gorra, y con un violín de tres millones y medio de dólares. En cuarenta y cinco minutos pasaron más de mil personas. Juntó treinta y dos dólares. ¿Vos te hubieras frenado?",
 ["UN GENIO TOCÓ","EN EL SUBTE Y","CASI NADIE PARÓ"],"Era Joshua","nadie","¡NADIE!",
 [(None,134),("En cuarenta",147),("Junto",91)],[(None,"señala"),("nadie","susto"),("Era Joshua","explica"),("En cuarenta","explica"),("Junto","susto"),("Vos","señala")],
 [("Era Joshua","En cuarenta","JOSHUA BELL,","WASHINGTON, 2007"),("En cuarenta","Junto","MÁS DE 1.000","PERSONAS APURADAS"),("Junto","Vos","JUNTÓ APENAS","32 DÓLARES")],
 ("Vos","¿Vos te hubieras","frenado?"),"der","persiana","notas","""
    P.tit(tp, w, "Y NADIE PARABA", AC)
    tp.rect(24, 330, 456, 356, fill=(52, 58, 74))
    for i in range(7):
        tp.line([(30 + i * 62, 330), (22 + i * 62 + 8, 356)], 3, (80, 88, 108))
    for j in range(4):
        d = 1 if j % 2 else -1
        x = ((j * 131 + t * d * (92 + 26 * j)) % 500) - 10
        if 44 < x < 436:
            p = 26 * math.sin(t * 9 + j * 2)
            P.monigote(tp, x, 340, 1.0, (74, 82, 104), pelo=(56, 62, 80), piel=(110, 118, 142), brazos=(p, -p), borde=(34, 38, 52), espalda=True)
    x = 236
    ar = 24 * math.sin(t * 5.5)
    P.monigote(tp, x, 350, 1.5, (40, 90, 200), pelo=(60, 40, 30), brazos=(96, 88), borde=(12, 14, 20))
    tp.poly([(x - 32, 168), (x - 28, 148), (x, 140), (x + 28, 148), (x + 32, 168)], fill=(226, 60, 60), outline=(12, 14, 20), w=4)
    tp.line([(x - 8, 169), (x + 44, 171)], 9, (180, 40, 44))
    f = P.giro(x + 48, 204, 0.8, 74)
    tp.line([f(0, -20), f(0, -84)], 7, (70, 40, 24))
    for r2, c in ((3, (12, 14, 20)), (0, (206, 100, 40))):
        for y, r in ((-8, 19), (24, 25)):
            tp.circle(*f(0, y), r * 0.8 + r2, fill=c)
    tp.line([f(0, 34), f(0, -70)], 3, (250, 240, 214))
    bx, by = x + 66 + ar * 0.3, 206 + ar
    tp.line([(bx - 20, by - 56), (bx + 14, by + 52)], 5, (240, 220, 180))
    tp.rect(312, 312, 416, 340, fill=(90, 54, 34), outline=(12, 14, 20), w=4, r=12)
    n = int(32 * min(1, t / (TT["x"] + 0.3))) if TT else int((t * 7) % 33)
    tp.text(364, 292, "US$ %d" % n, "arialblack", 30, (120, 230, 130))
    u = (t * 1.1) % 1
    if n < 32:
        tp.circle(364, 262 + 56 * u, 8, fill=(255, 210, 90))
    P.notas(tp, t, 60, 170, 190, 96, 3, AC, 0.7)
""",size=62,sfx="chime",tit="Un genio tocó en el subte… y casi nadie paró 🚇🎻",alts=("32 dólares para un violín de millones","El experimento de Joshua Bell"),
 desc="El 12 de enero de 2007, Joshua Bell tocó de incógnito unos 45 minutos en una estación de Washington, con un Stradivarius de US$ 3,5 millones. Pasaron más de mil personas, pararon muy pocas y juntó unos 32 dólares.",q="¿Vos te hubieras frenado?",tags="#violin #joshuabell #stradivarius #musica #curiosidadesdeguitarra",tt={'x': 'treinta y dos'})
