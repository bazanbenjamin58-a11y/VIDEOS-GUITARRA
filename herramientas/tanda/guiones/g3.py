v(358,"El rey que volvió a prender la música","azul","epica",
 "¡Un rey de veinticinco años reabrió el templo, y volvió a prender la música! Se llamaba Ezequías. Su papá había cerrado las puertas, y las lámparas estaban apagadas. En el primer mes, él abrió todo, y puso músicos con címbalos, arpas y liras. ¡Y cantaron todos juntos! ¿Qué volverías a prender vos?",
 ["CERRARON LAS","PUERTAS Y ÉL","PRENDIÓ TODO"],"Se llamaba","musica","¡A PRENDER!",
 [(None,153),("Su papa",112),("En el primer",95)],[(None,"señala"),("musica","susto"),("Se llamaba","explica"),("Su papa","susto"),("Y cantaron","festeja"),("Que volverias","señala")],
 [("Se llamaba","Su papa","EZEQUÍAS:","REY A LOS 25"),("Su papa","En el primer","PUERTAS CERRADAS,","LÁMPARAS APAGADAS"),("En el primer","Que volverias","CÍMBALOS, ARPAS","Y LIRAS")],
 ("Que volverias","¿Qué volverías","a prender?"),"izq","fundido","luces","""
    u = P.paso(t, TT, "x", dur=0.9)
    P.tit(tp, w, "¡ABIERTO!" if u > 0.6 else "CERRADO", (210, 140, 20) if u > 0.6 else (110, 120, 140))
    piedra = P.lerp3((120, 128, 146), (240, 218, 170), u)
    osc = P.lerp3((80, 86, 104), (206, 176, 120), u)
    tp.poly([(60, 128), (240, 82), (420, 128)], fill=osc, outline=TINTA, w=5)
    tp.rect(60, 126, 420, 148, fill=piedra, outline=TINTA, w=4)
    tp.rect(48, 338, 432, 358, fill=osc, outline=TINTA, w=4)
    tp.rect(154, 148, 326, 338, fill=P.lerp3((40, 44, 58), (255, 226, 140), u))
    for x in (72, 116, 336, 380):
        tp.rect(x, 148, x + 28, 338, fill=piedra, outline=TINTA, w=4)
        tp.line([(x + 9, 156), (x + 9, 332)], 3, osc)
        tp.line([(x + 19, 156), (x + 19, 332)], 3, osc)
    if u > 0.3:
        b = 4 * math.sin(t * 7)
        P.monigote(tp, 206, 334, 0.92, (206, 80, 60), pelo=(40, 28, 22), brazos=(60, 60 + 8 * b), boca=0.6, pant=(206, 80, 60))
        P.monigote(tp, 272, 334, 0.92, (70, 120, 190), pelo=(110, 60, 30), brazos=(60 + 8 * b, 60), boca=0.6, pant=(70, 120, 190))
        P.notas(tp, t, 172, 308, 232, 170, 4, AC, 0.6)
    a = 86 * (1 - u)
    for s in (-1, 1):
        x0 = 154 if s < 0 else 326
        if a > 6:
            tp.poly([(x0, 148), (x0 - s * a, 148 + 10 * u), (x0 - s * a, 338 + 8 * u), (x0, 338)], fill=(150, 92, 50), outline=TINTA, w=4)
            tp.circle(x0 - s * a * 0.82, 246, 6, fill=(255, 206, 80), outline=TINTA, w=2)
    for x in (40, 440):
        tp.rect(x - 5, 240, x + 5, 338, fill=(150, 92, 50), outline=TINTA, w=2)
        tp.rect(x - 13, 230, x + 13, 244, fill=(150, 92, 50), outline=TINTA, w=3)
        if u > 0.2:
            h = 34 * u + 4 * math.sin(t * 11 + x)
            tp.poly(P.suave([(x, 230 - h), (x + 11, 222), (x, 232), (x - 11, 222)]), fill=(255, 150, 40))
            tp.poly(P.suave([(x, 230 - h * 0.6), (x + 6, 226), (x, 232), (x - 6, 226)]), fill=(255, 226, 110))
""",size=72,sfx="boom",tit="Encontró todo apagado… y prendió la música 🔥🎶",alts=("El rey de 25 años que abrió las puertas","Ezequías volvió a prender todo"),
 desc="En 2 Crónicas 28 y 29, Acaz había cerrado las puertas del templo. Su hijo Ezequías, rey a los 25 años, las abrió en el primer mes y organizó a los músicos con címbalos, arpas y liras.",q="¿Qué volverías a prender vos?",tags="#biblia #ezequias #adoracion #musica #curiosidadesdeguitarra",tt={'x': 'el abrio'})

v(359,"La ropa que sonaba al caminar","oro","vals",
 "¡En la Biblia hay una ropa que suena! El manto del sumo sacerdote llevaba campanitas de oro en todo el borde. Iban intercaladas: una campanita, una granada de colores, una campanita, una granada. Cuando entraba al lugar santo, ¡se lo escuchaba caminar! ¿Qué sonido te avisa que llegó alguien que querés?",
 ["UNA ROPA QUE","SUENA CUANDO","CAMINÁS"],"El manto","suena","¡TILÍN!",
 [(None,95),("Iban",118),("Cuando",153)],[(None,"señala"),("suena","susto"),("El manto","explica"),("Iban","explica"),("se lo","festeja"),("Que sonido","señala")],
 [("El manto","Iban","CAMPANITAS","DE ORO"),("Iban","Cuando","CAMPANA, GRANADA,","CAMPANA, GRANADA"),("Cuando","Que sonido","CADA PASO","SONABA")],
 ("Que sonido","¿Qué sonido te","avisa que llegó?"),"der","circulo","notas","""
    P.tit(tp, w, "ÉXODO 28:33", AC)
    b = math.sin(t * 5)
    x = 240
    y = 6 * abs(b)
    for s in (-1, 1):
        tp.rect(x + s * 26 - 13, 318 - (10 * b * s if b * s > 0 else 0), x + s * 26 + 13, 352 - (10 * b * s if b * s > 0 else 0), fill=(226, 178, 140), outline=(20, 18, 14), w=4, r=8)
    tunica = [(x - 40, 164 - y), (x + 40, 164 - y), (x + 96 + 8 * b, 306 - y), (x - 96 + 8 * b, 306 - y)]
    tp.poly(tunica, fill=(50, 90, 190), outline=(20, 18, 14), w=5)
    for s in (-1, 1):
        tp.poly([(x + s * 36, 168 - y), (x + s * 52, 172 - y), (x + s * 96, 244 - y + 8 * b * s), (x + s * 72, 256 - y + 8 * b * s)], fill=(50, 90, 190), outline=(20, 18, 14), w=4)
        tp.circle(x + s * 88, 256 - y + 8 * b * s, 13, fill=(236, 188, 150), outline=(20, 18, 14), w=3)
    tp.rect(x - 32, 186 - y, x + 32, 240 - y, fill=(240, 196, 90), outline=(20, 18, 14), w=4, r=4)
    for i in range(12):
        c = ((220, 50, 60), (60, 180, 110), (70, 130, 230), (250, 240, 220), (160, 80, 190), (255, 150, 50))[(i * 5) % 6]
        tp.rect(x - 26 + (i % 3) * 18, 191 - y + (i // 3) * 12, x - 12 + (i % 3) * 18, 200 - y + (i // 3) * 12, fill=c, r=2)
    tp.circle(x, 128 - y, 36, fill=(236, 188, 150), outline=(20, 18, 14), w=5)
    tp.poly([(x - 30, 140 - y), (x + 30, 140 - y), (x + 18, 178 - y), (x, 188 - y), (x - 18, 178 - y)], fill=(230, 230, 226), outline=(20, 18, 14), w=3)
    tp.poly([(x - 40, 112 - y), (x - 32, 84 - y), (x + 32, 84 - y), (x + 40, 112 - y)], fill=(250, 246, 236), outline=(20, 18, 14), w=4)
    tp.rect(x - 28, 102 - y, x + 28, 112 - y, fill=(255, 206, 80))
    for s in (-1, 1):
        tp.circle(x + s * 13, 126 - y, 4.6, fill=(20, 18, 14))
    N = 11
    for i in range(N):
        u = i / (N - 1)
        px = x - 92 + 8 * b + 184 * u
        py = 312 - y + 4 * math.sin(i + t * 9)
        if i % 2 == 0:
            d = 5 * math.sin(t * 11 + i)
            tp.poly([(px - 4 + d * 0.3, py - 8), (px + 4 + d * 0.3, py - 8), (px + 11 + d, py + 13), (px - 11 + d, py + 13)], fill=(255, 206, 80), outline=(20, 18, 14), w=2)
            tp.circle(px + d * 1.3, py + 16, 4, fill=(190, 120, 20))
        else:
            tp.circle(px, py + 3, 9, fill=(214, 50, 70), outline=(20, 18, 14), w=2)
            tp.poly([(px - 4, py + 10), (px, py + 18), (px + 4, py + 10)], fill=(214, 50, 70))
    for s in (-1, 1):
        for k in range(3):
            v = (t * 1.6 + k / 3) % 1
            q = [math.radians(a) for a in range(-26, 27, 13)]
            tp.line([(x + s * (118 + 72 * v) * math.cos(a), 300 + (118 + 72 * v) * 0.8 * math.sin(a)) for a in q], 5, P.lerp3(AC, CARD, v))
""",size=70,sfx="chime",tit="La ropa de la Biblia que sonaba al caminar 🔔👣",alts=("Campanitas de oro en el borde","Cada paso era una melodía"),
 desc="Éxodo 28:33-35 describe el manto del sumo sacerdote: en el borde llevaba granadas de colores y campanitas de oro, intercaladas, que se escuchaban cuando entraba y salía del lugar santo.",q="¿Qué sonido te avisa que llegó alguien que querés?",tags="#biblia #exodo #campanas #musica #curiosidadesdeguitarra")

v(360,"El buen oído de Moisés","rojo","folk",
 "¡Josué escuchó un canto, y creyó que era una guerra! Bajaba del monte con Moisés, y sentía gritos en el campamento. Pero Moisés tenía mejor oído. Le dijo: no son gritos de victoria, ni de derrota. Lo que escucho es gente cantando. ¡Y así era! ¿Alguna vez escuchaste cualquier cosa?",
 ["CONFUNDIÓ UN","CANTO CON UNA","GUERRA"],"Bajaba","guerra","¿GUERRA?",
 [(None,79),("Pero Moises",123),("Lo que",124)],[(None,"señala"),("guerra","susto"),("Bajaba","explica"),("Pero Moises","explica"),("Y asi","festeja"),("Alguna","señala")],
 [("Bajaba","Pero Moises","JOSUÉ: ¡HAY","GUERRA ABAJO!"),("Pero Moises","Lo que","NI VICTORIA,","NI DERROTA"),("Lo que","Alguna","ES GENTE","CANTANDO")],
 ("Alguna","¿Alguna vez","escuchaste mal?"),"izq","persiana","luces","""
    P.tit(tp, w, "¿QUÉ SE ESCUCHA?", AC, m=37)
    tp.poly([(44, 356), (44, 236), (92, 176), (150, 206), (226, 300), (300, 356)], fill=(170, 130, 96), outline=TINTA, w=4)
    tp.poly([(92, 176), (150, 206), (186, 250), (120, 236)], fill=(196, 158, 122))
    P.monigote(tp, 96, 214, 0.98, (80, 120, 180), pelo=(236, 236, 236), brazos=(40, 70), pant=(80, 120, 180))
    P.monigote(tp, 172, 262, 0.98, (190, 80, 60), pelo=(40, 28, 22), brazos=(150, 150), boca=0.5, pant=(190, 80, 60))
    for i, x in enumerate((330, 402)):
        tp.poly([(x - 34, 352), (x, 296), (x + 34, 352)], fill=((240, 214, 160), (226, 190, 130))[i], outline=TINTA, w=4)
        tp.poly([(x - 9, 352), (x, 326), (x + 9, 352)], fill=TINTA)
    P.notas(tp, t, 316, 430, 286, 210, 4, AC, 0.7)
    k = P.fase(t, TT, ("x",), 1.3)
    if k == 0:
        tp.rect(214, 92, 366, 160, fill=WHITE, outline=TINTA, w=4, r=18)
        tp.poly([(226, 156), (250, 156), (208, 182)], fill=WHITE)
        tp.line([(226, 159), (208, 182), (250, 159)], 4, TINTA)
        for s in (-1, 1):
            tp.line([(290 - s * 26, 146), (290 + s * 24, 106)], 7, (120, 126, 146))
            tp.line([(290 - s * 26 - 9, 136 - 0), (290 - s * 12, 148)], 6, (150, 96, 40))
    else:
        tp.rect(150, 92, 302, 160, fill=WHITE, outline=TINTA, w=4, r=18)
        tp.poly([(162, 156), (186, 156), (134, 172)], fill=WHITE)
        tp.line([(162, 159), (134, 172), (186, 159)], 4, TINTA)
        for j in range(3):
            P.nota(tp, 188 + j * 40, 144 + 4 * math.sin(t * 6 + j), 0.68, AC)
""",size=74,sfx="boom",tit="Josué confundió un canto con una guerra 👂🎶",alts=("El oído de Moisés no fallaba","No era una batalla: estaban cantando"),
 desc="En Éxodo 32:17-18, Josué escucha el clamor del pueblo y piensa que hay pelea en el campamento. Moisés le contesta que no son gritos de fuertes ni de débiles, sino voces que cantan.",q="¿Alguna vez escuchaste cualquier cosa?",tags="#biblia #moises #josue #oidomusical #curiosidadesdeguitarra",tt={'x': 'gente cantando'})

v(361,"La canción que puso celoso a un rey","violeta","rock",
 "¡Una canción pegadiza casi le cuesta la vida a David! Volvían de la batalla, y las mujeres salieron a cantar con panderos: Saúl mató a sus miles, y David a sus diez miles. Al rey no le gustó nada el ranking. Desde ese día, lo miró con celos. ¿Con quién te comparan a vos?",
 ["EL ESTRIBILLO","QUE PUSO CELOSO","AL REY"],"Volvian","David","¡UPA!",
 [(None,164),("Al rey",95),("Desde",132)],[(None,"señala"),("David","susto"),("Volvian","explica"),("Al rey","susto"),("Desde","explica"),("Con quien","señala")],
 [("Volvian","Al rey","SAÚL SUS MILES,","DAVID DIEZ MILES"),("Al rey","Desde","AL REY NO LE","GUSTÓ EL RANKING"),("Desde","Con quien","1 SAMUEL 18:","CELOS DESDE ESE DÍA")],
 ("Con quien","¿Con quién","te comparan?"),"der","barrido","luces","""
    P.tit(tp, w, "EL RANKING", AC)
    u1, u2 = (P.paso(t, TT, "s", dur=0.7), P.paso(t, TT, "d", dur=1.3)) if TT else (min(1, (t % 4.5) / 1.2), min(1, max(0, (t % 4.5) - 1.2) / 1.3))
    for x, alto, n, col, nom, u in ((118, 70, 1000, (120, 130, 190), "SAÚL", u1), (246, 176, 10000, (255, 190, 70), "DAVID", u2)):
        h = max(alto * smooth(u), 40 + 4 * math.sin(t * 4 + x))
        tp.rect(x - 42, 338 - h, x + 42, 338, fill=col, outline=WHITE, w=4, r=5)
        tp.text(x, 318, nom, "arialblack", 22, (30, 20, 50))
        nn = int(n * smooth(u))
        tp.text(x, 338 - h - 20, "?" if u <= 0 else "%d.%03d" % divmod(nn, 1000) if nn > 999 else "%d" % nn, "arialblack", 26, WHITE)
    tp.line([(60, 341), (304, 341)], 6, WHITE)
    enojo = P.paso(t, TT, "e", dur=0.6) if TT else smooth(u2)
    cx, cy = 378, 222 + 2 * math.sin(t * 22) * enojo
    tp.circle(cx, cy, 58, fill=P.lerp3((238, 194, 158), (236, 110, 90), enojo), outline=(20, 14, 34), w=5)
    tp.poly([(cx - 50, cy - 38), (cx - 56, cy - 92), (cx - 28, cy - 64), (cx, cy - 100), (cx + 28, cy - 64), (cx + 56, cy - 92), (cx + 50, cy - 38)], fill=(255, 210, 80), outline=(20, 14, 34), w=4)
    for d in (-28, 0, 28):
        tp.circle(cx + d, cy - 52, 5, fill=(226, 60, 80))
    for s in (-1, 1):
        tp.circle(cx + s * 20 - 6 * enojo, cy - 4, 6, fill=(20, 14, 34))
        tp.line([(cx + s * 36, cy - 26 - 8 * enojo), (cx + s * 8, cy - 26 + 10 * enojo)], 6, (20, 14, 34))
    tp.line([(cx + 22 * math.cos(q), cy + 36 - 13 * enojo * math.sin(q)) for q in [i * math.pi / 8 for i in range(9)]], 5, (20, 14, 34))
    tp.poly([(cx - 32, cy + 44), (cx + 32, cy + 44), (cx + 14, cy + 76), (cx, cy + 82), (cx - 14, cy + 76)], fill=(60, 40, 34), outline=(20, 14, 34), w=3)
    if enojo > 0.6:
        for s in (-1, 1):
            for j in range(2):
                v = (t * 1.3 + j / 2) % 1
                tp.circle(cx + s * (62 + 16 * v), cy - 18 - 26 * v, 4 + 6 * v, fill=P.lerp3(WHITE, CARD, v))
""",size=62,sfx="boom",tit="El estribillo que puso celoso a un rey 👑😠",alts=("Saúl mil, David diez mil","La canción más peligrosa de la Biblia"),
 desc="En 1 Samuel 18:6-9, las mujeres reciben a los que vuelven de la batalla cantando que Saúl mató a sus miles y David a sus diez miles. Desde ese día Saúl no miró con buenos ojos a David.",q="¿Con quién te comparan a vos?",tags="#biblia #david #saul #cancion #curiosidadesdeguitarra",tt={'s': 'sus miles', 'd': 'diez miles', 'e': 'Al rey'})

v(362,"El jueguito que citó Jesús","turquesa","folk",
 "¡Jesús citó una cancioncita que cantaban los chicos en la plaza! Decía así: les tocamos la flauta, y no bailaron; les cantamos algo triste, y no lloraron. La usó para hablar de la gente a la que nada le viene bien. ¡Ni la fiesta, ni el lamento! ¿A quién le mandarías este video?",
 ["JESÚS CITÓ UNA","CANCIONCITA DE","CHICOS"],"Decia","plaza","¡EN LA PLAZA!",
 [(None,137),("La uso",164),("Ni la",159)],[(None,"señala"),("plaza","susto"),("Decia","explica"),("La uso","explica"),("Ni la","festeja"),("A quien","señala")],
 [("Decia","les cantamos","TOCAMOS FLAUTA","Y NO BAILARON"),("les cantamos","La uso","ALGO TRISTE,","Y NO LLORARON"),("La uso","A quien","NADA LES","VIENE BIEN")],
 ("A quien","¿A quién se lo","mandarías?"),"izq","circulo","hojas","""
    k = int(P.paso(t, TT, "x") > 0.5)
    P.tit(tp, w, "¿Y SI ES TRISTE?" if k else "¿BAILAMOS?", AC, m=40)
    tp.rect(46, 326, 452, 352, fill=(230, 214, 180), outline=TINTA, w=3)
    for i in range(6):
        tp.line([(70 + i * 68, 328), (58 + i * 68, 350)], 2, (190, 170, 130))
    b = 9 * abs(math.sin(t * 6)) if not k else 0
    P.monigote(tp, 116, 338 - b, 1.12, (240, 130, 60), pelo=(60, 36, 24), brazos=(74, 30 if not k else 40), boca=0, pant=(60, 110, 160))
    if not k:
        tp.line([(108, 222 - b), (168, 236 - b)], 9, TINTA)
        tp.line([(108, 222 - b), (168, 236 - b)], 5, (240, 220, 160))
    P.monigote(tp, 206, 338 - (10 * abs(math.cos(t * 6)) if not k else 0), 1.0, (120, 180, 90), pelo=(130, 70, 30), brazos=(150 + 14 * math.sin(t * 9), 150 - 14 * math.sin(t * 9)) if not k else (24, 24), boca=0.6 if not k else 0, pant=(120, 180, 90))
    P.notas(tp, t, 96, 236, 192, 96, 4, AC if not k else (110, 130, 170), 0.75)
    if k:
        for x, d in ((116, 0), (206, 0.5)):
            v = (t * 1.2 + d) % 1
            for s in (-1, 1):
                tp.ellipse(x + s * 9 - 3, 226 + 40 * v, x + s * 9 + 3, 235 + 40 * v, fill=(90, 160, 240))
    for i, x in enumerate((330, 408)):
        P.monigote(tp, x, 338, 1.12, ((150, 156, 176), (176, 160, 150))[i], pelo=((90, 60, 40), (30, 24, 22))[i], brazos=(26, 26), boca=0, pant=(110, 116, 136))
        y = 338 - 136 * 1.12
        tp.rect(x - 34, 262, x + 34, 278, fill=((130, 136, 156), (156, 140, 130))[i], outline=TINTA, w=3, r=7)
    tp.rect(296, 96, 446, 158, fill=WHITE, outline=TINTA, w=4, r=16)
    tp.poly([(356, 156), (380, 156), (366, 176)], fill=WHITE)
    tp.line([(356, 159), (366, 176), (380, 159)], 4, TINTA)
    tp.text(371, 127, "BLEH..." if k else "NAH...", "arialblack", 28, TINTA)
""",size=66,sfx="magia",tit="Jesús citó una cancioncita de chicos 👧🎶",alts=("Les tocamos flauta y no bailaron","Para los que nada les viene bien"),
 desc="En Mateo 11:16-17, Jesús compara a su generación con chicos en la plaza que se quejan: les tocamos la flauta y no bailaron, les cantamos lamentos y no lloraron.",q="¿A quién le mandarías este video?",tags="#biblia #jesus #mateo #musica #curiosidadesdeguitarra",tt={'x': 'les cantamos'})

v(363,"El que escuchó la fiesta desde afuera","naranja","folk",
 "¡La parábola del hijo pródigo tiene música! Cuando el menor vuelve a casa, el papá arma una fiesta. El mayor viene del campo, y antes de ver nada, escucha la música y los bailes. Se enoja, y no quiere entrar. ¡Y el papá sale a buscarlo también a él! ¿Vos entrarías a la fiesta?",
 ["EL HIJO PRÓDIGO","TIENE MÚSICA:","¿LA ESCUCHASTE?"],"Cuando","musica","¡HAY FIESTA!",
 [(None,110),("El mayor",139),("Y el papa",162)],[(None,"señala"),("musica","susto"),("Cuando","explica"),("El mayor","explica"),("Y el papa","festeja"),("Vos","señala")],
 [("Cuando","El mayor","VOLVIÓ EL","HIJO MENOR"),("El mayor","Y el papa","ESCUCHA LA MÚSICA","Y NO ENTRA"),("Y el papa","Vos","EL PAPÁ LO SALE","A BUSCAR")],
 ("Vos","¿Vos entrarías","a la fiesta?"),"der","fundido","luces","""
    P.tit(tp, w, "LUCAS 15:25", AC)
    tp.rect(24, 84, 456, 330, fill=(58, 60, 110))
    for j in range(10):
        tp.circle(46 + (j * 97) % 396, 98 + (j * 31) % 60, 2 + math.sin(t * 4 + j), fill=(255, 246, 210))
    tp.rect(24, 326, 456, 356, fill=(90, 130, 80))
    b = 2.5 * math.sin(t * 8)
    tp.poly([(40, 330), (40, 184), (154, 122 - b), (268, 184), (268, 330)], fill=(236, 206, 150), outline=TINTA, w=5)
    tp.poly([(28, 190), (154, 112 - b), (280, 190), (268, 200), (154, 132 - b), (40, 200)], fill=(190, 90, 60), outline=TINTA, w=4)
    c = ((255, 220, 110), (255, 170, 110), (170, 226, 140))[int(t * 4) % 3]
    tp.rect(64, 212, 178, 290, fill=c, outline=TINTA, w=5)
    for i, x in enumerate((88, 120, 152)):
        y = 292 - 9 * abs(math.sin(t * 6 + i))
        tp.circle(x, y - 48, 11, fill=(60, 40, 60))
        tp.poly([(x - 13, 288), (x - 10, y - 36), (x + 10, y - 36), (x + 13, 288)], fill=(60, 40, 60))
        for s in (-1, 1):
            tp.line([(x + s * 8, y - 32), (x + s * 17, y - 56 - 6 * math.sin(t * 9 + i * s))], 5, (60, 40, 60))
    tp.rect(202, 224, 246, 330, fill=(255, 230, 140), outline=TINTA, w=4)
    P.notas(tp, t, 200, 330, 190, 96, 4, (255, 214, 110), 0.8)
    d = P.ida_vuelta(t, 0.8, 1.0)
    P.monigote(tp, 276 + 40 * d, 344, 1.0, (120, 70, 150), pelo=(236, 236, 236), brazos=(50, 100), boca=0.3, pant=(120, 70, 150))
    P.monigote(tp, 410, 344, 1.1, (90, 140, 90), pelo=(60, 36, 24), brazos=(26, 26), pant=(90, 100, 120))
    tp.rect(376, 268, 444, 284, fill=(70, 116, 72), outline=TINTA, w=3, r=7)
""",size=66,sfx="magia",tit="La parábola del hijo pródigo tiene música 🎉🎶",alts=("El hermano que no quería entrar","Escuchó la fiesta desde afuera"),
 desc="En Lucas 15:25, el hijo mayor vuelve del campo y, al acercarse a la casa, escucha la música y los bailes. Se enoja y no quiere entrar, y el papá sale a pedirle que entre.",q="¿Vos entrarías a la fiesta?",tags="#biblia #hijoprodigo #lucas15 #musica #curiosidadesdeguitarra")

v(364,"La música que hacía temblar la tierra","cian","epica",
 "¡Tocaron tan fuerte que parecía que la tierra se partía! Fue el día que hicieron rey a Salomón. Sonó la trompeta, y la gente salió atrás de él, tocando flautas. El ruido llegó hasta otra fiesta: la del hermano que quería el trono. ¡Y se fueron todos corriendo! ¿Tu recital más ruidoso?",
 ["TOCARON TAN","FUERTE QUE","TEMBLÓ TODO"],"Fue el","partia","¡TIEMBLA!",
 [(None,164),("Sono",153),("El ruido",112)],[(None,"señala"),("partia","susto"),("Fue el","explica"),("Sono","festeja"),("El ruido","explica"),("Tu recital","señala")],
 [("Fue el","Sono","SALOMÓN,","EL NUEVO REY"),("Sono","El ruido","TROMPETA Y","MUCHAS FLAUTAS"),("El ruido","Tu recital","ARRUINÓ LA","OTRA FIESTA")],
 ("Tu recital","¿Tu recital más","ruidoso?"),"izq","barrido","luces","""
    P.tit(tp, w, "1 REYES 1:40", AC)
    g = 0.5 + 0.5 * math.sin(t * 2.2)
    s0 = 3.4 * math.sin(t * 34) * (0.4 + 0.6 * g)
    y0 = 306 + s0
    tp.poly([(24, 356), (24, y0), (206, y0), (222, y0 + 18), (212, y0 + 32), (228, 356)], fill=(150, 104, 66))
    tp.poly([(456, 356), (456, y0), (274, y0), (258, y0 + 16), (270, y0 + 30), (252, 356)], fill=(150, 104, 66))
    tp.poly([(206, y0), (222, y0 + 18), (212, y0 + 32), (228, 356), (252, 356), (270, y0 + 30), (258, y0 + 16), (274, y0)], fill=(16, 10, 14))
    tp.line([(24, y0), (206, y0)], 7, (120, 180, 90))
    tp.line([(274, y0), (456, y0)], 7, (120, 180, 90))
    for i in range(5):
        x = 48 + i * 34
        y = y0 - 7 * abs(math.sin(t * 7 + i))
        P.monigote(tp, x, y, 0.7, ((226, 90, 60), (90, 150, 220), (240, 180, 60), (130, 190, 110), (190, 110, 200))[i], pelo=((40, 28, 22), (120, 60, 30))[i % 2], brazos=(70, 70), pant=((226, 90, 60), (90, 150, 220), (240, 180, 60), (130, 190, 110), (190, 110, 200))[i])
        tp.line([(x - 4, y - 63), (x + 28, y - 50)], 6, (255, 230, 160))
    x = 356
    y = y0 - 4 * abs(math.sin(t * 7))
    tp.poly([(x - 60, y - 18), (x - 54, y - 56), (x + 34, y - 60), (x + 56, y - 92), (x + 78, y - 84), (x + 84, y - 66), (x + 58, y - 56), (x + 44, y - 18)], fill=(150, 130, 120), outline=(12, 14, 20), w=4)
    for d in (-50, -34, 20, 36):
        tp.line([(x + d, y - 22), (x + d + 5 * math.sin(t * 9 + d), y0)], 9, (130, 110, 100))
    for d in (-1, 1):
        tp.line([(x + 60 + d * 4, y - 88), (x + 58 + d * 8, y - 112)], 7, (150, 130, 120))
    P.monigote(tp, x - 8, y - 32, 1.0, (130, 60, 170), pelo=(60, 36, 24), brazos=(40, 130), boca=0.3, pant=(130, 60, 170))
    tp.poly([(x - 27, y - 156), (x - 30, y - 182), (x - 18, y - 170), (x - 8, y - 188), (x + 2, y - 170), (x + 14, y - 182), (x + 11, y - 156)], fill=(255, 210, 80), outline=(12, 14, 20), w=3)
    P.notas(tp, t, 50, 230, 206, 92, 5, AC, 0.7)
    for j in range(3):
        v = (t * 1.4 + j / 3) % 1
        tp.line([(240 + (20 + 60 * v) * math.cos(q), y0 - 4 - (20 + 60 * v) * math.sin(q)) for q in [math.radians(a) for a in range(30, 151, 15)]], 5, P.lerp3((255, 210, 120), CARD, v))
""",size=70,sfx="boom",tit="Tocaron tan fuerte que tembló la tierra 🌍🎶",alts=("El recital que arruinó otra fiesta","Salomón y la multitud de flautas"),
 desc="En 1 Reyes 1:39-41, ungen rey a Salomón, suena la trompeta y todo el pueblo lo sigue tocando flautas, con tanto ruido que parecía que la tierra se partía. Adonías lo escuchó en plena fiesta.",q="¿Cuál fue tu recital más ruidoso?",tags="#biblia #salomon #reyes #musica #curiosidadesdeguitarra")

v(365,"Reían y lloraban con la misma canción","pizarra","vals",
 "¡En el mismo recital, la mitad lloraba y la mitad festejaba! Pusieron los cimientos del templo nuevo, y los músicos empezaron a cantar. Los más viejos, que habían visto el primer templo, lloraban fuerte. Los demás gritaban de alegría. ¡Y nadie distinguía un ruido del otro! ¿Qué canción te hace llorar y sonreír?",
 ["UNOS LLORABAN Y","OTROS REÍAN","CANTANDO"],"Pusieron","festejaba","¡A LA VEZ!",
 [(None,153),("Los mas",150),("Los demas",112)],[(None,"señala"),("festejaba","susto"),("Pusieron","explica"),("Los mas","explica"),("Los demas","festeja"),("Que cancion","señala")],
 [("Pusieron","Los mas","EL TEMPLO NUEVO,","EN ESDRAS 3"),("Los mas","Los demas","VIERON EL PRIMERO","Y LLORABAN"),("Los demas","Que cancion","LLANTO Y RISA,","TODO JUNTO")],
 ("Que cancion","¿Cuál te hace","llorar y sonreír?"),"der","persiana","notas","""
    P.tit(tp, w, "ESDRAS 3:13", AC)
    P.carita(tp, 128, 170, 68, (130, 176, 230), -1)
    P.carita(tp, 352, 170, 68, (255, 206, 90), 1)
    for s in (-1, 1):
        for j in range(2):
            v = (t * 0.9 + j / 2 + (0.25 if s > 0 else 0)) % 1
            tp.ellipse(128 + s * 24 - 7, 160 + 74 * v, 128 + s * 24 + 7, 180 + 74 * v, fill=(206, 232, 255))
    P.rayos(tp, 352, 170, 78, 92, 12, (255, 206, 90), t, 5)
    tp.text(240, 172, "+", "arialblack", 56, TIZA)
    for i in range(9):
        x = 44 + i * 44
        tp.rect(x, 316, x + 40, 344, fill=(206, 196, 170) if i % 2 else (222, 212, 188), outline=(24, 34, 28), w=3)
    for i in range(8):
        x = 66 + i * 44
        tp.rect(x, 286, x + 40, 314, fill=(222, 212, 188) if i % 2 else (206, 196, 170), outline=(24, 34, 28), w=3)
    pts = [(40 + i * 5, 264 + 11 * math.sin(i * 0.42 - t * 8) * math.sin(i * 0.11 + t)) for i in range(81)]
    n = 40 + int(20 * math.sin(t * 1.5))
    tp.line(pts[:n + 1], 6, (130, 176, 230))
    tp.line(pts[n:], 6, (255, 206, 90))
""",size=62,sfx="magia",tit="Unos lloraban y otros reían… con la misma canción 😭😄",alts=("El recital de las dos emociones","Nadie distinguía el llanto de la risa"),
 desc="En Esdras 3:10-13, al poner los cimientos del templo, los más viejos lloraban recordando el primero y muchos otros gritaban de alegría, y no se podía distinguir un sonido del otro.",q="¿Qué canción te hace llorar y sonreír?",tags="#biblia #esdras #musica #emociones #curiosidadesdeguitarra")

v(366,"Le dieron quince años y prometió tocar","verde","folk",
 "¡Le quedaban días de vida, y le regalaron quince años! El rey Ezequías se estaba muriendo. Lloró, oró, y Dios le dio quince años más. ¿Y qué hizo? Escribió una canción, y prometió tocarla con cuerdas todos los días de su vida. ¿Qué harías con quince años extra?",
 ["LE REGALARON","15 AÑOS Y","ELIGIÓ TOCAR"],"El rey","quince","¡15 MÁS!",
 [(None,132),("Lloro",101),("Escribio",153)],[(None,"señala"),("quince","susto"),("El rey","explica"),("Lloro","susto"),("Escribio","festeja"),("Que harias","señala")],
 [("El rey","Lloro","EZEQUÍAS SE","ESTABA MURIENDO"),("Lloro","Escribio","DIOS LE DIO","15 AÑOS MÁS"),("Escribio","Que harias","ISAÍAS 38: CANTAR","CON CUERDAS")],
 ("Que harias","¿Qué harías con","15 años extra?"),"izq","circulo","luces","""
    P.tit(tp, w, "¡TIEMPO EXTRA!", AC)
    u = P.paso(t, TT, "q", dur=1.6) if TT else min(1, (t % 4.2) / 2.4)
    n = int(15 * smooth(u))
    cx, cy = 152, 222
    tp.circle(cx, cy, 104, fill=WHITE, outline=TINTA, w=7)
    for i in range(15):
        a0, a1 = -math.pi / 2 + i * 2 * math.pi / 15 + 0.03, -math.pi / 2 + (i + 1) * 2 * math.pi / 15 - 0.03
        c = P.lerp3((110, 210, 120), (255, 200, 70), i / 14) if i < n else (226, 236, 226)
        tp.poly([(cx + 60 * math.cos(a0), cy + 60 * math.sin(a0)), (cx + 94 * math.cos(a0), cy + 94 * math.sin(a0)), (cx + 95 * math.cos((a0 + a1) / 2), cy + 95 * math.sin((a0 + a1) / 2)), (cx + 94 * math.cos(a1), cy + 94 * math.sin(a1)), (cx + 60 * math.cos(a1), cy + 60 * math.sin(a1))], fill=c)
    tp.text(cx, cy - 6, "+%d" % n, "arialblack", 44, AC)
    tp.text(cx, cy + 30, "AÑOS", "arialblack", 20, TINTA)
    x, y = 354, 330
    a = 4 * math.sin(t * 6)
    P.monigote(tp, x - 20, y + 20, 1.36, (150, 60, 90), pelo=(90, 60, 40), brazos=(60, 74 + a * 2), boca=0.5, pant=(150, 60, 90))
    tp.poly([(x - 45, y - 153), (x - 48, y - 182), (x - 34, y - 168), (x - 20, y - 188), (x - 6, y - 168), (x + 8, y - 182), (x + 5, y - 153)], fill=(255, 206, 70), outline=TINTA, w=3)
    hx, hy = x + 42, y - 66
    for g, c in ((10, TINTA), (5, (226, 170, 60))):
        tp.line([(hx - 26, hy - 34), (hx - 24, hy + 12), (hx - 12, hy + 30), (hx + 16, hy + 30), (hx + 28, hy + 12), (hx + 30, hy - 34)], g, c)
        tp.line([(hx - 32, hy - 26), (hx + 36, hy - 26)], g, c)
    for k in range(5):
        d = 2 * math.sin(t * 40 + k)
        tp.line([(hx - 14 + k * 8, hy - 24), (hx - 14 + k * 8 + d, hy), (hx - 11 + k * 6.5, hy + 28)], 2, TINTA)
    P.notas(tp, t, 404, 440, 216, 112, 2, AC, 0.8)
""",size=70,sfx="chime",tit="Le regalaron 15 años… y eligió tocar ⏳🎶",alts=("La promesa de un rey que se moría","Tiempo extra para cantar"),
 desc="En Isaías 38, el rey Ezequías se enferma de muerte, ora, y Dios le agrega quince años de vida. Entonces escribe una canción y promete cantar con instrumentos de cuerda todos los días de su vida (38:20).",q="¿Qué harías con 15 años extra?",tags="#biblia #ezequias #isaias #musica #curiosidadesdeguitarra",tt={'q': 'regalaron'})

v(367,"El salmo que salió de adentro de un pez","azul","lofi",
 "¡Un salmo salió de adentro de un pez! Jonás escapó en barco, lo tiraron al mar, y se lo tragó un pez enorme. Estuvo tres días ahí adentro. Y en esa oscuridad, oró como en los salmos: me rodearon las aguas, y vos me sacaste. ¿Cuál fue el lugar más raro donde cantaste?",
 ["UN SALMO SALIÓ","DE ADENTRO DE","UN PEZ"],"Jonas","pez","¡DE UN PEZ!",
 [(None,127),("Estuvo",122),("me rodearon",131)],[(None,"señala"),("pez","susto"),("Jonas","explica"),("Estuvo","susto"),("me rodearon","festeja"),("Cual fue","señala")],
 [("Jonas","Estuvo","ESCAPÓ Y TERMINÓ","EN EL MAR"),("Estuvo","me rodearon","TRES DÍAS","ADENTRO DEL PEZ"),("me rodearon","Cual fue","JONÁS 2: ME","SACASTE DE AHÍ")],
 ("Cual fue","¿El lugar más raro","donde cantaste?"),"der","persiana","luces","""
    P.tit(tp, w, "JONÁS 2", AC)
    for j in range(5):
        tp.rect(24, 84 + j * 55, 456, 140 + j * 55, fill=P.lerp3((110, 190, 236), (16, 60, 130), j / 4))
    b = 7 * math.sin(t * 1.5)
    x, y = 224, 222 + b
    cola = 14 * math.sin(t * 3)
    tp.poly(P.suave([(x + 132, y), (x + 176, y - 30 + cola), (x + 212, y - 66 + cola), (x + 200, y - 10 + cola), (x + 212, y + 48 + cola), (x + 172, y + 24 + cola)]), fill=(60, 96, 150), outline=TINTA, w=4)
    tp.poly(P.suave([(x - 176, y + 6), (x - 140, y - 72), (x - 40, y - 100), (x + 70, y - 78), (x + 146, y - 16), (x + 146, y + 18), (x + 60, y + 72), (x - 50, y + 94), (x - 146, y + 66)]), fill=(76, 116, 176), outline=TINTA, w=5)
    tp.poly(P.suave([(x - 168, y + 20), (x - 60, y + 40), (x + 60, y + 40), (x + 120, y + 26), (x + 56, y + 68), (x - 50, y + 89), (x - 140, y + 64)]), fill=(200, 220, 240))
    tp.circle(x - 122, y - 26, 13, fill=WHITE, outline=TINTA, w=4)
    tp.circle(x - 125, y - 25, 6, fill=TINTA)
    tp.line([(x - 174, y + 14), (x - 130, y + 28), (x - 92, y + 24)], 6, TINTA)
    tp.poly(P.suave([(x - 70, y - 40), (x + 10, y - 66), (x + 78, y - 38), (x + 84, y + 16), (x + 10, y + 46), (x - 66, y + 22)]), fill=(40, 26, 44), outline=TINTA, w=4)
    g = 0.5 + 0.5 * math.sin(t * 7)
    tp.circle(x + 44, y - 22, 26, fill=(110, 70, 50))
    tp.circle(x + 44, y - 22, 14 + 3 * g, fill=(255, 200, 90))
    P.monigote(tp, x - 14, y + 38, 0.6, (200, 110, 60), pelo=(60, 36, 24), brazos=(140 + 10 * math.sin(t * 5), 140 - 10 * math.sin(t * 5)), boca=0.7, pant=(200, 110, 60))
    for j in range(4):
        v = (t * 0.45 + j / 4) % 1
        P.nota(tp, x + 30 + 26 * math.sin(v * 6 + j) - 60 * v, y - 70 - 0 * v - 54 * v, 0.6 * (1 - 0.4 * v), WHITE) if y - 70 - 54 * v - 32 > 84 else None
    for j in range(7):
        v = (t * 0.35 + j * 0.37) % 1
        tp.circle(48 + (j * 71) % 380, 350 - 250 * v, 4 + (j % 3) * 2, outline=(200, 230, 250), w=3)
""",size=70,sfx="boom",tit="Un salmo que salió de adentro de un pez 🐟🎶",alts=("El lugar más raro para cantar","La canción de Jonás"),
 desc="En Jonás 2, desde adentro del pez, Jonás hace una oración en forma de salmo: me rodearon las aguas, y vos sacaste mi vida de la fosa.",q="¿Cuál fue el lugar más raro donde cantaste?",tags="#biblia #jonas #salmo #musica #curiosidadesdeguitarra")

v(368,"La canción de una mamá que volvió mil años después","lacre","vals",
 "¡Una canción de la Biblia volvió mil años después! Ana no podía tener hijos. Lloró tanto orando, que creyeron que estaba borracha. Cuando nació Samuel, cantó: Dios levanta del polvo al pobre. Siglos más tarde, María cantó casi lo mismo, esperando a Jesús. ¿Qué canción te pasó tu mamá a vos?",
 ["ESTA CANCIÓN","VOLVIÓ MIL AÑOS","DESPUÉS"],"Ana","despues","¡MIL AÑOS!",
 [(None,164),("Cuando nacio",138),("Siglos",94)],[(None,"señala"),("despues","susto"),("Ana","explica"),("Cuando nacio","festeja"),("Siglos","explica"),("Que cancion","señala")],
 [("Ana","Cuando nacio","ANA NO PODÍA","TENER HIJOS"),("Cuando nacio","Siglos","1 SAMUEL 2:","CANTÓ POR SU HIJO"),("Siglos","Que cancion","LUCAS 1: MARÍA,","CASI LO MISMO")],
 ("Que cancion","¿Qué canción te","pasó tu mamá?"),"izq","fundido","luces","""
    P.tit(tp, w, "DE ANA A MARÍA", AC)
    for i, (x, ropa, velo, nom) in enumerate(((112, (190, 110, 70), (226, 180, 130), "ANA"), (368, (90, 130, 200), (200, 220, 246), "MARÍA"))):
        m = 3 * math.sin(t * 2 + i)
        tp.poly(P.suave([(x - 58, 340), (x - 50, 230), (x - 36, 170), (x, 150), (x + 36, 170), (x + 50, 230), (x + 58, 340)]), fill=velo, outline=TINTA, w=4)
        tp.poly([(x - 34, 338), (x - 28, 236), (x + 28, 236), (x + 34, 338)], fill=ropa)
        tp.circle(x + m * 0.3, 206, 31, fill=(236, 190, 154), outline=TINTA, w=3)
        tp.poly([(x - 31, 200), (x - 22, 178), (x, 171), (x + 22, 178), (x + 31, 200), (x + 12, 187), (x - 12, 187)], fill=(90, 54, 34))
        for s in (-1, 1):
            tp.line([(x + s * 11 - 5 + m * 0.3, 206), (x + s * 11 + m * 0.3, 210), (x + s * 11 + 5 + m * 0.3, 206)], 3, TINTA)
        tp.ellipse(x - 6, 218, x + 6, 218 + 5 + 5 * abs(math.sin(t * 5 + i)), fill=(170, 60, 60))
        if i == 0:
            tp.ellipse(x - 30 + m, 262, x + 34 + m, 304, fill=WHITE, outline=TINTA, w=4)
            tp.circle(x - 14 + m, 276, 14, fill=(240, 200, 170), outline=TINTA, w=3)
        else:
            tp.circle(x, 284, 26, fill=(110, 150, 216), outline=TINTA, w=3)
            P.corazon(tp, x, 284, 9 + 2 * math.sin(t * 7), (226, 60, 80))
        tp.text(x, 124, nom, "arialblack", 26, TINTA)
    tp.line([(180 + i * 5, 182 - 44 * math.sin(math.pi * i / 24)) for i in range(25)], 5, (206, 170, 120))
    for j in range(4):
        v = (t * 0.45 + j / 4) % 1
        P.nota(tp, 176 + 122 * v, 186 - 44 * math.sin(math.pi * v), 0.66, AC)
    tp.text(240, 246, "1.000", "arialblack", 34, AC)
    tp.text(240, 280, "AÑOS", "arialblack", 24, TINTA)
""",size=64,sfx="magia",tit="Una canción de mamá que volvió mil años después 👶🎶",alts=("De Ana a María","Las dos canciones más parecidas de la Biblia"),
 desc="El canto de Ana está en 1 Samuel 2:1-10, y el de María en Lucas 1:46-55. Los separan unos mil años y comparten ideas casi idénticas: Dios levanta a los humildes y da de comer a los que tienen hambre.",q="¿Qué canción te pasó tu mamá?",tags="#biblia #ana #maria #mama #curiosidadesdeguitarra")
