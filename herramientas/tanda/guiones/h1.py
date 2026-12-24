v(381,"Cuánto aguanta tu oído","naranja","rock",
 "¡Un ensayo a todo volumen te puede dañar el oído en quince minutos! A ochenta y cinco decibeles, aguanta ocho horas. Pero cada tres decibeles más, ¡el tiempo se corta a la mitad! A cien, ya son quince minutos. Unos tapones baratos lo solucionan. ¿Te quedaron zumbando los oídos alguna vez?",
 ["TU OÍDO AGUANTA","SOLO QUINCE","MINUTOS"],"A ochenta","oido","¡OJO!",
 [(None,96),("Pero cada",103),("Unos tapones",87)],[(None,"señala"),("oido","susto"),("A ochenta","explica"),("Pero cada","explica"),("Unos tapones","festeja"),("Te quedaron","señala")],
 [("A ochenta","Pero cada","85 DECIBELES:","8 HORAS"),("Pero cada","A cien","+3 DECIBELES:","LA MITAD"),("A cien","Te quedaron","100 DECIBELES:","15 MINUTOS")],
 ("Te quedaron","¿Te zumbaron","los oídos?"),"izq","barrido","luces","""
    P.tit(tp, w, "¿CUÁNTO AGUANTA?", AC, m=40)
    n = int(t * 1.2) % 6 if not TT else 5 if t < TT["b"] or t >= TT["d"] else 0 if t < TT["c"] else min(4, 1 + int(4 * (t - TT["c"]) / (TT["d"] - TT["c"])))
    f = (t * 1.2) % 1
    for i, (d, h, s) in enumerate(((85, 480, "8 HORAS"), (88, 240, "4 HORAS"), (91, 120, "2 HORAS"), (94, 60, "1 HORA"), (97, 30, "30 MIN"), (100, 15, "15 MIN"))):
        y = 92 + i * 44
        on = i == n
        c = P.lerp3((80, 190, 90), (230, 50, 50), i / 5)
        L = 34 + 176 * (h / 480) ** 0.62
        tp.rect(40, y, 136, y + 36, fill=c if on else P.lerp3(c, WHITE, 0.45), outline=TINTA, w=4 if on else 3, r=7)
        tp.text(88, y + 18, "%d dB" % d, "arialblack", 21, WHITE if on else TINTA)
        tp.rect(146, y + 3, 146 + L, y + 33, fill=c if on else P.lerp3(c, WHITE, 0.45), outline=TINTA, w=3, r=6)
        tp.text(146 + L + 56, y + 18, s, "arialblack", 20 if on else 17, TINTA)
    a = 3 + 1.2 * n
    x = 416 + a * math.sin(t * 46) * 0.6
    y = 296 - 0 * n
    tp.poly(P.suave([(x - 22, y - 46), (x + 8, y - 60), (x + 30, y - 30), (x + 24, y + 4), (x + 8, y + 24), (x + 2, y + 46), (x - 18, y + 48), (x - 24, y + 20)]), fill=(240, 196, 160), outline=TINTA, w=4)
    tp.line([(x - 8, y - 34), (x + 8, y - 38), (x + 14, y - 18), (x + 4, y - 2), (x - 4, y + 14)], 5, (200, 140, 104))
""",size=68,sfx="boom",tit="Tu oído aguanta solo 15 minutos así 🔊👂",alts=("Cada 3 decibeles, la mitad","Los tapones no son de flojo"),
 desc="Según el NIOSH de Estados Unidos, a 85 dB el límite recomendado es de 8 horas, y cada 3 dB más el tiempo se reduce a la mitad: a 100 dB son unos 15 minutos.",q="¿Te quedaron zumbando los oídos alguna vez?",tags="#salud #oidos #musicos #guitarra #curiosidadesdeguitarra",tt={'b': 'ochenta y cinco', 'c': 'cada tres', 'd': 'A cien'})

v(382,"Cantar y tocar sin trabarte","verde","pop",
 "¿Te trabás cuando querés cantar y tocar a la vez? Es normal: ¡son dos trabajos distintos! Primero, tocá el ritmo hasta que salga solo, mirando la tele. Después, tarareá arriba, sin letra. Recién al final sumá las palabras. ¡De a una capa, como una torta! ¿Qué canción querés cantar tocando?",
 ["¿TE TRABÁS AL","CANTAR Y TOCAR","A LA VEZ?"],"Es normal","trabas","¡UY!",
 [(None,93),("Primero",120),("Recien",91)],[(None,"señala"),("trabas","susto"),("Es normal","explica"),("Primero","explica"),("De a una","festeja"),("Que cancion","señala")],
 [("Es normal","Despues","1. EL RITMO,","SIN PENSAR"),("Despues","Recien","2. TARAREÁ,","SIN LETRA"),("Recien","Que cancion","3. SUMÁ LAS","PALABRAS")],
 ("Que cancion","¿Qué canción","querés cantar?"),"der","circulo","hojas","""
    P.tit(tp, w, "DE A UNA CAPA", AC)
    listo = not TT or t < TT["a"] - 0.25
    capas = (((160, 96, 60), "1  RITMO"), ((250, 176, 90), "2  TARAREO"), ((255, 226, 236), "3  LETRA"))
    tp.ellipse(76, 326, 404, 358, fill=(206, 214, 220), outline=TINTA, w=4)
    tp.rect(222, 344, 258, 358, fill=(206, 214, 220))
    for i, (c, s) in enumerate(capas):
        u = 1 if listo else max(0, min(1, (t - TT["abc"[i]] + 0.1) / 0.35))
        if u <= 0:
            continue
        a = 138 - i * 20
        y = 330 - i * 62 - 130 * (1 - smooth(u)) * (1 if i else 1)
        if y - 62 < 78:
            y = 140
        tp.rect(240 - a, y - 58, 240 + a, y, fill=c, outline=TINTA, w=5, r=10)
        for k in range(int(a * 2 // 24)):
            tp.circle(240 - a + 14 + k * 24, y - 55, 8, fill=(255, 250, 244))
        tp.text(240, y - 25, s, "arialblack", 28, TINTA if i else WHITE)
    if listo or t > TT["c"] + 0.3:
        y = 330 - 3 * 62 + 4
        for d in (-34, 0, 34):
            tp.rect(240 + d - 5, y - 30, 240 + d + 5, y, fill=((226, 60, 80), (70, 140, 220), (90, 180, 90))[(d + 34) // 34], outline=TINTA, w=2)
            h = 13 + 3 * math.sin(t * 14 + d)
            tp.poly(P.suave([(240 + d, y - 32 - h), (240 + d + 6, y - 36), (240 + d, y - 29), (240 + d - 6, y - 36)]), fill=(255, 190, 50))
        P.notas(tp, t, 60, 108, 240, 110, 2, AC, 0.8)
        P.notas(tp, t + 0.7, 380, 430, 240, 110, 2, AC, 0.8)
""",size=70,sfx="magia",tit="¿Te trabás al cantar y tocar a la vez? 🎤🎸",alts=("De a una capa, como una torta","El orden que nadie te cuenta"),
 desc="Para cantar y tocar: primero el ritmo en automático, después tararear la melodía arriba y recién al final sumar la letra. Si algo se traba, volvé una capa atrás.",q="¿Qué canción querés cantar tocando?",tags="#guitarra #cantar #aprenderguitarra #trucosdeguitarra #curiosidadesdeguitarra",tt={'a': 'Primero', 'b': 'Despues', 'c': 'Recien'})

v(383,"El truco para que tu solo suene gordo","lacre","bossa",
 "¡Con dos dedos, tu melodía suena el doble de gorda! Elegí una nota en la quinta cuerda. La misma nota, más aguda, está dos cuerdas abajo, y dos trastes adelante. Tapá la del medio con el índice, y mové esa forma por todo el mástil. ¡Suena a jazz al instante! ¿Qué melodía probás?",
 ["DOS DEDOS Y TU","MELODÍA SUENA","EL DOBLE"],"Elegi","gorda","¡EL DOBLE!",
 [(None,88),("Tapa",102),("Suena a jazz",91)],[(None,"señala"),("gorda","susto"),("Elegi","explica"),("Tapa","explica"),("Suena a jazz","festeja"),("Que melodia","señala")],
 [("Elegi","Tapa","2 CUERDAS ABAJO,","2 TRASTES ADELANTE"),("Tapa","Suena a jazz","TAPÁ LA","DEL MEDIO"),("Suena a jazz","Que melodia","SE LLAMAN","OCTAVAS")],
 ("Que melodia","¿Qué melodía","probás?"),"izq","persiana","notas","""
    P.tit(tp, w, "MISMA NOTA x 2", AC)
    v = (t * 0.9) % 6
    pasos = (3, 5, 7, 5, 8, 3)
    a, b = pasos[int(v)], pasos[(int(v) + 1) % 6]
    k = smooth(min(1, max(0, (v % 1 - 0.55) / 0.45)))
    tr = a + (b - a) * k
    x0, x1, y0, dy, N = 42, 440, 116, 34, 11
    dx = (x1 - x0) / N
    tp.rect(x0, y0 - 16, x1, y0 + 5 * dy + 16, fill=(105, 65, 40), outline=TINTA, w=4, r=6)
    for i in range(N + 1):
        tp.line([(x0 + i * dx, y0 - 14), (x0 + i * dx, y0 + 5 * dy + 14)], 8 if i == 0 else 4, (225, 225, 230))
    for fr in (3, 5, 7, 9):
        tp.circle(x0 + (fr - 0.5) * dx, y0 + 2.5 * dy, 6, fill=(230, 214, 180))
    for s in range(6):
        on = s in (2, 4) and k == 0
        tp.line([(x0 + q * (x1 - x0) / 20, y0 + s * dy + (3 * math.sin(math.pi * q / 20) * math.sin(t * 50 + q) if on else 0)) for q in range(21)], 2 + s * 0.6, (255, 214, 130) if on else (220, 200, 160))
    p5 = (x0 + (tr - 0.5) * dx, y0 + 4 * dy)
    p3 = (x0 + (tr + 1.5) * dx, y0 + 2 * dy)
    tp.line([p5, p3], 7, (255, 206, 120))
    xm, ym = (p5[0] + p3[0]) / 2, (p5[1] + p3[1]) / 2
    for s in (-1, 1):
        tp.line([(xm - 9, ym - 9 * s), (xm + 9, ym + 9 * s)], 6, (250, 244, 230))
    for (x, y), l in ((p5, "1"), (p3, "4")):
        tp.circle(x, y, 18, fill=(206, 60, 50), outline=WHITE, w=4)
        tp.text(x, y, l, "arialblack", 20, WHITE)
    tp.text(240, 336, "TRASTE %d  +  TRASTE %d" % (a, a + 2), "arialblack", 27, TINTA)
""",size=70,sfx="magia",tit="El truco para que tu melodía suene el doble de gorda 🎷🎸",alts=("Octavas: la misma nota dos veces","Dos dedos y sonás a jazz"),
 desc="Una octava con raíz en la 5ª cuerda: la misma nota aparece en la 3ª cuerda, dos trastes más adelante. La 4ª se tapa con el índice y la forma se corre entera por el mástil.",q="¿Qué melodía probás primero?",tags="#guitarra #octavas #jazz #aprenderguitarra #curiosidadesdeguitarra")

v(384,"Tu guitarra se puede rajar sola","turquesa","lofi",
 "¡Tu guitarra se puede rajar sola, sin que nadie la toque! La madera respira: si el aire está muy seco, pierde agua, se achica, y se abre. Lo ideal es entre cuarenta y cinco y cincuenta y cinco por ciento de humedad. Guardala en el estuche, lejos de la estufa. ¿Dónde duerme la tuya?",
 ["TU GUITARRA SE","PUEDE RAJAR","SOLA"],"La madera","rajar","¡CRAC!",
 [(None,80),("Lo ideal",111),("Guardala",114)],[(None,"señala"),("rajar","susto"),("La madera","explica"),("Lo ideal","explica"),("Guardala","festeja"),("Donde","señala")],
 [("La madera","Lo ideal","AIRE SECO =","MADERA QUE SE ABRE"),("Lo ideal","Guardala","ENTRE 45 Y 55 %","DE HUMEDAD"),("Guardala","Donde","EN EL ESTUCHE,","LEJOS DE LA ESTUFA")],
 ("Donde","¿Dónde duerme","la tuya?"),"der","fundido","hojas","""
    u = P.paso(t, TT, "x", "y")
    P.tit(tp, w, "AIRE SECO" if u > 0.5 else "AIRE JUSTO", (226, 90, 40) if u > 0.5 else AC, m=42)
    guitar(tp, 150, 284, 0.38, 0, "criolla")
    if u > 0.35:
        k = min(1, (u - 0.35) / 0.5)
        pts = [(150, 308), (145, 319), (154, 328), (148, 338)]
        n = max(2, int(1 + 3 * k))
        tp.line(pts[:n], 7, (70, 34, 14))
        for s in (-1, 1):
            tp.line([(150 + s * 62, 274), (150 + s * 80, 264)], 6, (226, 90, 40))
            tp.line([(150 + s * 64, 304), (150 + s * 84, 306)], 6, (226, 90, 40))
    cx, cy, r = 346, 206, 92
    tp.circle(cx, cy, r, fill=WHITE, outline=TINTA, w=6)
    for i in range(20):
        q0, q1 = math.radians(150 + i * 12), math.radians(150 + (i + 1) * 12)
        h = i * 5
        c = (240, 150, 70) if h < 40 else (90, 200, 110) if h < 60 else (80, 150, 230)
        tp.poly([(cx + 62 * math.cos(q0), cy + 62 * math.sin(q0)), (cx + 82 * math.cos(q0), cy + 82 * math.sin(q0)), (cx + 82 * math.cos(q1), cy + 82 * math.sin(q1)), (cx + 62 * math.cos(q1), cy + 62 * math.sin(q1))], fill=c)
    val = 50 - 32 * u + 1.5 * math.sin(t * 5)
    q = math.radians(150 + val * 2.4)
    tp.line([(cx - 12 * math.cos(q), cy - 12 * math.sin(q)), (cx + 66 * math.cos(q), cy + 66 * math.sin(q))], 7, (226, 50, 50))
    tp.circle(cx, cy, 10, fill=TINTA)
    tp.text(cx, cy + 50, "%d %%" % round(val), "arialblack", 28, TINTA)
    for j in range(4):
        k = (t * 0.7 + j / 4) % 1
        x = 256 + j * 60
        if u < 0.5:
            yy = 312 + 30 * k
            tp.poly(P.suave([(x, yy - 13), (x + 9, yy + 3), (x, yy + 11), (x - 9, yy + 3)]), fill=(80, 160, 240))
        else:
            tp.line([(x + 6 * math.sin(k * 6 + q2), 346 - 34 * k - 8 * q2) for q2 in range(3)], 6, (240, 130, 60))
""",size=68,sfx="boom",tit="Tu guitarra se puede rajar SOLA 💥🎸",alts=("La madera también tiene sed","Dónde NO dejar la guitarra"),
 desc="La madera pierde agua en ambientes secos y se puede abrir. Los fabricantes suelen recomendar entre 45 % y 55 % de humedad. El estuche cerrado, lejos de estufas y aires, es el mejor lugar.",q="¿Dónde duerme la tuya?",tags="#guitarra #cuidados #guitarraacustica #luthier #curiosidadesdeguitarra",tt={'x': 'muy seco', 'y': 'Lo ideal'})

v(385,"La nota que convierte todo en blues","cian","blues",
 "¡Una sola nota convierte cualquier solo en blues! Tocá la pentatónica de La menor, en el traste cinco. En la quinta cuerda usás el cinco y el siete. Ahora metele el seis en el medio, de pasada. ¡Esa es la nota azul! No te quedes ahí: pasala rápido, como si quemara. ¿La escuchaste?",
 ["UNA SOLA NOTA","Y TODO SUENA","A BLUES"],"Toca","blues","¡BLUES!",
 [(None,161),("Ahora",88),("No te quedes",82)],[(None,"señala"),("blues","susto"),("Toca","explica"),("Ahora","explica"),("Esa es","festeja"),("La escuchaste","señala")],
 [("Toca","Ahora","PENTATÓNICA","DE LA MENOR"),("Ahora","No te quedes","5ª CUERDA:","5, 6 Y 7"),("No te quedes","La escuchaste","PASALA RÁPIDO,","QUEMA")],
 ("La escuchaste","¿La","escuchaste?"),"izq","barrido","luces","""
    P.tit(tp, w, "LA NOTA AZUL", (90, 170, 255))
    gris = (120, 130, 150)
    v = (t * 3.4) % 8
    n = int(v)
    f = v - n
    sec = ((5, 7), (5, 6), (5, 5), (6, 8), (5, 5), (5, 6), (5, 7), (4, 5))
    base = [(6, 5), (6, 8), (5, 5), (5, 7), (4, 5), (4, 7), (3, 5), (3, 7), (2, 5), (2, 8), (1, 5), (1, 8)]
    x0, x1, y0, dy = 45, w - 25, 112, 36
    dx = (x1 - x0) / 4
    P.mastil(tp, w, [], WHITE, primero=5, trastes=4, y0=y0, dy=dy, x0=x0)
    for s, fr in base:
        tp.circle(x0 + (fr - 5 + 0.5) * dx, y0 + (s - 1) * dy, 14, fill=(236, 200, 120), outline=(60, 34, 20), w=3)
    g = 0.5 + 0.5 * math.sin(t * 8)
    for r, c in ((25 + 5 * g, (40, 80, 190)), (18 + 2 * g, (70, 150, 255))):
        tp.circle(x0 + 1.5 * dx, y0 + 4 * dy, r, fill=c)
    tp.circle(x0 + 1.5 * dx, y0 + 4 * dy, 9, fill=(210, 234, 255))
    s, fr = sec[n]
    tp.circle(x0 + (fr - 5 + 0.5) * dx, y0 + (s - 1) * dy, 22 + 12 * f, outline=P.lerp3(WHITE, (105, 65, 40), f), w=5)
""",size=74,sfx="magia",tit="Una sola nota y todo suena a blues 💙🎸",alts=("La nota azul está en el traste 6","Pasala rápido, como si quemara"),
 desc="En la pentatónica de LA menor en el traste 5, la blue note está en la 5ª cuerda, traste 6 (RE sostenido), entre el 5 y el 7. Se usa de paso, para crear tensión.",q="¿La escuchaste?",tags="#guitarra #blues #pentatonica #improvisar #curiosidadesdeguitarra")

v(386,"La letra de Guantanamera es un poema","rojo","bossa",
 "¡Las estrofas de Guantanamera las escribió un poeta, y nunca las escuchó cantadas! Son de los Versos sencillos de José Martí, de mil ochocientos noventa y uno. Más de sesenta años después, el músico Julián Orbón las juntó con la melodía cubana. ¡Y Pete Seeger la llevó al mundo! ¿Te sabés la primera estrofa?",
 ["EL POETA NUNCA","ESCUCHÓ SU","CANCIÓN"],"Son de","cantadas","¡NUNCA!",
 [(None,98),("Mas de",107),("Y Pete",103)],[(None,"señala"),("cantadas","susto"),("Son de","explica"),("Mas de","explica"),("Y Pete","festeja"),("Te sabes","señala")],
 [("Son de","Mas de","VERSOS SENCILLOS,","JOSÉ MARTÍ, 1891"),("Mas de","Y Pete","JULIÁN ORBÓN","LAS HIZO CANCIÓN"),("Y Pete","Te sabes","PETE SEEGER LA","LLEVÓ AL MUNDO")],
 ("Te sabes","¿Te sabés la","primera estrofa?"),"der","circulo","hojas","""
    P.tit(tp, w, "POEMA DE 1891", AC, m=40)
    b = 3 * math.sin(t * 2)
    tp.line([(80, 352), (74, 280), (84, 206), (104, 146)], 21, (150, 104, 62))
    for i in range(6):
        tp.line([(66 + i * 5, 330 - i * 32), (92 + i * 4, 326 - i * 32)], 3, (112, 74, 40))
    for i in range(7):
        q = math.radians(-170 + i * 27)
        c = (60, 160, 90) if i % 2 else (40, 130, 74)
        x1, y1 = 106 + 88 * math.cos(q), 146 + 66 * math.sin(q) + 26 + b
        x1, y1 = max(50, x1), max(82, y1)
        xm, ym = 106 + 48 * math.cos(q), 146 + 48 * math.sin(q)
        tp.poly(P.suave([(104, 146), (xm, ym - 9), (x1, y1), (xm, ym + 9)]), fill=c)
    P.libro(tp, 300, 214, 0.92, (["YO SOY", "UN HOMBRE", "SINCERO"], ["DE DONDE", "CRECE", "LA PALMA"]), (150, 50, 50), size=21)
    x, y = 392, 322
    tp.line([(x, y + 32), (x - 3, y + 6)], 5, (70, 150, 80))
    for i in range(6):
        q = i * math.pi / 3 + 0.12 * math.sin(t * 2)
        tp.circle(x + 13 * math.cos(q), y + 11 * math.sin(q), 12, fill=(252, 252, 250), outline=(200, 190, 200), w=2)
    tp.circle(x, y, 9, fill=(250, 244, 236), outline=(200, 190, 200), w=2)
    P.notas(tp, t, 176, 250, 340, 300, 2, AC, 0.6)
""",size=70,sfx="chime",tit="El poeta que nunca escuchó su canción más famosa 🇨🇺🎶",alts=("Guantanamera es un poema de 1891","De José Martí a Pete Seeger"),
 desc="Las estrofas de Guantanamera salen de los Versos sencillos de José Martí (1891), que murió en 1895. Julián Orbón las unió a la melodía a fines de los años 50, y Pete Seeger la hizo famosa en todo el mundo.",q="¿Te sabés la primera estrofa?",tags="#guantanamera #josemarti #cuba #guitarra #curiosidadesdeguitarra")

v(387,"El bajo perdido de McCartney","oro","rock",
 "¡El bajo de Paul McCartney estuvo perdido cincuenta y un años! Lo compró en Hamburgo, por unas treinta libras, y grabó los primeros éxitos de los Beatles. Se lo robaron en mil novecientos setenta y dos. Hicieron una campaña para buscarlo, ¡y apareció en un altillo inglés! ¿Qué perdiste vos y querés recuperar?",
 ["PERDIDO DURANTE","CINCUENTA Y UN","AÑOS"],"Lo compro","anos","¡51 AÑOS!",
 [(None,114),("Lo compro",145),("Hicieron",117)],[(None,"señala"),("anos","susto"),("Lo compro","explica"),("Se lo robaron","susto"),("y aparecio","festeja"),("Que perdiste","señala")],
 [("Lo compro","Se lo robaron","HAMBURGO, 1961:","30 LIBRAS"),("Se lo robaron","Hicieron","ROBADO EN","1972"),("Hicieron","Que perdiste","APARECIÓ EN","UN ALTILLO")],
 ("Que perdiste","¿Qué querés","recuperar vos?"),"izq","persiana","luces","""
    P.tit(tp, w, "¿DÓNDE ESTÁ?", AC)
    a = 1972 + int(min(1, (t % 4.4) / 3.0) * 51)
    if TT:
        a = 1961 if t < TT["r"] - 0.1 else 1972 + int(51 * max(0, min(1, (t - TT["r"] - 0.9) / max(0.5, TT["f"] - TT["r"] - 1.0))))
    listo = a >= 2023
    tp.poly([(24, 356), (24, 190), (240, 84), (456, 190), (456, 356)], fill=(74, 50, 34))
    for x0, x1 in ((24, 240), (456, 240)):
        tp.line([(x0, 190), (x1, 84)], 9, (120, 82, 52))
    for i in range(6):
        tp.line([(60 + i * 72, 356), (60 + i * 72, 188 - (36 * (2.5 - abs(i - 2.5))) + 16)], 3, (96, 64, 42))
    tp.rect(24, 340, 456, 358, fill=(120, 82, 52))
    if listo or int(t * 3) % 2:
        tp.poly([(212, 90), (268, 90), (352, 342), (140, 342)], fill=(150, 118, 70) if listo else (100, 74, 48))
    f = P.giro(244, 262, 0.98, 24 + (4 * math.sin(t * 5) if listo else 0))
    tp.line([f(0, -40), f(0, -150)], 21, (30, 20, 12))
    tp.line([f(0, -40), f(0, -148)], 14, (90, 54, 32))
    tp.poly([f(-13, -146), f(13, -146), f(17, -186), f(-17, -186)], fill=(40, 26, 18), outline=(30, 20, 12), w=3)
    for s in (-1, 1):
        for k in (156, 174):
            tp.circle(*f(s * 21, -k), 5, fill=(226, 214, 180))
    cuerpo = P.suave([f(x, y) for x, y in ((0, -56), (40, -52), (46, -26), (30, -4), (44, 10), (56, 40), (34, 72), (0, 78), (-34, 72), (-56, 40), (-44, 10), (-30, -4), (-46, -26), (-40, -52))])
    tp.poly(cuerpo, fill=(206, 116, 44), outline=(30, 20, 12), w=6)
    tp.poly(P.suave([f(x * 0.7, y * 0.74 + 2) for x, y in ((0, -56), (40, -52), (46, -26), (30, -4), (44, 10), (56, 40), (34, 72), (0, 78), (-34, 72), (-56, 40), (-44, 10), (-30, -4), (-46, -26), (-40, -52))]), fill=(240, 170, 80))
    for y in (-28, 14):
        tp.poly([f(-16, y), f(16, y), f(16, y + 13), f(-16, y + 13)], fill=(30, 26, 24), outline=(200, 200, 206), w=2)
    tp.poly([f(-15, 40), f(15, 40), f(15, 48), f(-15, 48)], fill=(60, 34, 20))
    for i in range(4):
        tp.line([f(-6 + i * 4, 44), f(-6 + i * 4, -148)], 2, (240, 236, 220))
    if not listo:
        for j in range(7):
            k = (t * 0.2 + j * 0.31) % 1
            tp.circle(110 + (j * 53) % 270, 150 + 170 * k, 3, fill=(190, 170, 140))
        for s, x in ((-1, 58), (1, 422)):
            for k in range(4):
                tp.line([(x - s * 34, 200), (x + s * (10 - k * 10), 214 + k * 14)], 2, (200, 196, 190))
    tp.rect(48, 292, 154, 336, fill=(24, 18, 12), outline=AC, w=4, r=8)
    tp.text(101, 314, str(a), "arialblack", 32, (120, 240, 140) if listo else AC)
""",size=62,sfx="boom",tit="El bajo de McCartney estuvo perdido 51 años 🎸🔎",alts=("De Hamburgo a un altillo","La búsqueda del bajo más famoso"),
 desc="El Höfner 500/1 que Paul McCartney compró en Hamburgo en 1961 fue robado en 1972. En 2023 la campaña The Lost Bass Project ayudó a encontrarlo en un altillo del sur de Inglaterra, y volvió con su dueño.",q="¿Qué perdiste vos y querés recuperar?",tags="#beatles #paulmccartney #bajo #hofner #curiosidadesdeguitarra",tt={'r': 'mil novecientos', 'f': 'y aparecio'})

v(388,"El sonido que salió por un micrófono caído","pizarra","rock",
 "¡Uno de los sonidos de guitarra más buscados salió de unos micrófonos mal puestos! Dire Straits grababa Money for Nothing. El productor, Neil Dorfsman, no había terminado de acomodarlos, y uno apuntaba al piso. Iba a corregirlo, y le gritaron: ¡no toques nada! Después intentaron copiarlo, y nunca pudieron. ¿Qué error te salió genial?",
 ["EL MEJOR SONIDO","SALIÓ POR","ACCIDENTE"],"Dire","mal","¡AL PISO!",
 [(None,87),("Iba a",117),("Despues",96)],[(None,"señala"),("mal","susto"),("Dire","explica"),("Iba a","susto"),("Despues","explica"),("Que error","señala")],
 [("Dire","Iba a","MONEY FOR","NOTHING"),("Iba a","Despues","¡NO TOQUES","NADA!"),("Despues","Que error","NUNCA PUDIERON","REPETIRLO")],
 ("Que error","¿Qué error te","salió genial?"),"der","barrido","luces","""
    P.tit(tp, w, "¡NO TOQUES NADA!", AC, m=42)
    g = abs(math.sin(t * 7))
    tp.rect(52, 116, 236, 330, fill=(40, 40, 46), outline=TIZA, w=5, r=12)
    tp.rect(64, 128, 224, 164, fill=(200, 176, 120), r=4)
    for i in range(6):
        tp.circle(80 + i * 25, 146, 8, fill=(40, 40, 46))
        q = -2.2 + i * 0.7
        tp.line([(80 + i * 25, 146), (80 + i * 25 + 7 * math.cos(q), 146 + 7 * math.sin(q))], 3, WHITE)
    for dx in (-40, 40):
        tp.circle(144 + dx, 248, 37, fill=(24, 24, 28), outline=(120, 120, 128), w=3)
        tp.circle(144 + dx, 248, 24 + 3 * g, fill=(56, 56, 62))
        tp.circle(144 + dx, 248, 10 + 2 * g, fill=(130, 130, 138))
    tp.line([(48, 340), (440, 340)], 6, (190, 150, 100))
    for k in range(4):
        r = 24 + (t * 90 + k * 42) % 168
        if 236 + r < 420:
            tp.line([(236 + r * math.cos(q) * 0.96, 248 + r * math.sin(q) * 0.7) for q in [math.radians(a) for a in range(-32, 33, 8)]], 5, P.lerp3(AC, CARD, r / 192))
    tp.line([(402, 340), (402, 176), (346, 206)], 8, (170, 176, 190))
    tp.poly([(374, 344), (430, 344), (420, 330), (384, 330)], fill=(170, 176, 190))
    f = P.giro(346, 206, 1, 200 + 3 * math.sin(t * 2.3))
    tp.line([f(0, 0), f(0, -46)], 21, (60, 64, 76))
    tp.circle(*f(0, -56), 20, fill=(150, 156, 170), outline=(24, 34, 28), w=4)
    for d in (-8, 0, 8):
        tp.line([f(-14, -56 + d), f(14, -56 + d)], 2, (90, 96, 110))
    k = 0.5 + 0.5 * math.sin(t * 6)
    x, y = f(0, -92)
    tp.poly([(x - 11, y - 6 + 6 * k), (x + 11, y - 6 + 6 * k), (x, y + 12 + 6 * k)], fill=(255, 100, 90))
""",size=66,sfx="chime",tit="El mejor sonido salió por accidente 🎙️😅",alts=("¡No toques nada!","Nunca pudieron repetirlo"),
 desc="El productor Neil Dorfsman contó que el sonido de Money for Nothing fue un accidente: los micrófonos habían quedado a medio poner, uno apuntando al piso. Nunca logró repetirlo.",q="¿Qué error te salió genial?",tags="#guitarra #direstraits #moneyfornothing #rock #curiosidadesdeguitarra")

v(389,"El instrumento que se llama madera","lacre","folk",
 "¡El laúd se llama, literalmente, la madera! Viene del árabe: al ud. Dicen que es por la tapa, porque otros instrumentos la tenían de cuero. Llegó a España hace más de mil años, y de ahí a toda Europa. ¡Al es la, y ud es madera! ¿Qué nombre le pondrías a tu guitarra?",
 ["SU NOMBRE","SIGNIFICA:","LA MADERA"],"Viene","madera","¡LA MADERA!",
 [(None,123),("Llego",156),("Al es",107)],[(None,"señala"),("madera","susto"),("Viene","explica"),("Llego","explica"),("Al es","festeja"),("Que nombre","señala")],
 [("Viene","Llego","DEL ÁRABE:","AL + UD"),("Llego","Al es","DE ESPAÑA A","TODA EUROPA"),("Al es","Que nombre","AL = LA","UD = MADERA")],
 ("Que nombre","¿Qué nombre le","pondrías?"),"izq","fundido","hojas","""
    P.tit(tp, w, "AL + UD = LAÚD", AC, m=42)
    cx, cy = 100, 236
    for r, c in ((66, (110, 70, 40)), (58, (226, 180, 116)), (46, (206, 154, 92)), (42, (226, 180, 116)), (31, (206, 154, 92)), (27, (226, 180, 116)), (16, (206, 154, 92)), (12, (226, 180, 116)), (4, (150, 100, 56))):
        tp.circle(cx + (66 - r) * 0.12, cy, r, fill=c)
    k = (t * 0.8) % 1
    for j in range(3):
        on = int(t * 4) % 3 == j
        x = 178 + j * 19
        tp.poly([(x, cy - 13), (x + 16, cy), (x, cy + 13)], fill=AC if on else (214, 176, 130))
    f = P.giro(336, 268, 0.92, 30 + 3 * math.sin(t * 2))
    tp.line([f(0, -60), f(0, -158)], 24, TINTA)
    tp.line([f(0, -60), f(0, -156)], 17, (110, 66, 36))
    tp.poly([f(-10, -154), f(10, -154), f(-44, -196), f(-60, -186)], fill=(110, 66, 36), outline=TINTA, w=3)
    for i in range(4):
        tp.line([f(-18 - i * 9, -172 - i * 5), f(-6 - i * 9, -186 - i * 5)], 4, TINTA)
    tp.poly(P.suave([f(0, -84), f(34, -58), f(62, -6), f(58, 46), f(28, 76), f(0, 82), f(-28, 76), f(-58, 46), f(-62, -6), f(-34, -58)]), fill=(226, 170, 100), outline=TINTA, w=6)
    tp.circle(*f(0, 0), 25, fill=(70, 40, 24), outline=(120, 70, 36), w=4)
    for q in range(6):
        a = q * math.pi / 3
        tp.circle(*f(12 * math.cos(a), 12 * math.sin(a)), 7, outline=(226, 170, 100), w=2)
    tp.poly([f(-28, 48), f(28, 48), f(28, 57), f(-28, 57)], fill=(70, 40, 24))
    for i in range(5):
        a = 2 * math.sin(t * 40 + i)
        tp.line([f(-12 + i * 6 + a * math.sin(math.pi * q / 8), 52 - q * 25) for q in range(9)], 2, (250, 240, 214))
    P.notas(tp, t, 236, 290, 176, 100, 2, AC, 0.8)
""",size=72,sfx="magia",tit="El laúd se llama, literalmente, LA MADERA 🪵🎶",alts=("La palabra árabe que escondió Europa","Al es la, ud es madera"),
 desc="Laúd viene del árabe al-ʿūd, que suele traducirse como la madera, por su tapa de madera frente a otros instrumentos con tapa de cuero. Hay especialistas que proponen otros orígenes.",q="¿Qué nombre le pondrías a tu guitarra?",tags="#laud #etimologia #historiadelamusica #guitarra #curiosidadesdeguitarra")

v(390,"Un cuarteto arriba de cuatro helicópteros","azul","epica",
 "¡Hay un cuarteto de cuerdas que se toca volando! Karlheinz Stockhausen lo soñó, y lo escribió. Cada músico sube a su propio helicóptero, y tocan juntos en el aire, con el ruido de las hélices como un instrumento más. Se estrenó en Ámsterdam, en mil novecientos noventa y cinco. ¿Vos te subirías a tocar?",
 ["UN CUARTETO QUE","SE TOCA EN","HELICÓPTERO"],"Karlheinz","volando","¡VOLANDO!",
 [(None,109),("Cada musico",89),("Se estreno",91)],[(None,"señala"),("volando","susto"),("Karlheinz","explica"),("Cada musico","explica"),("Se estreno","festeja"),("Vos","señala")],
 [("Karlheinz","Cada musico","STOCKHAUSEN","LO SOÑÓ"),("Cada musico","Se estreno","UN MÚSICO POR","HELICÓPTERO"),("Se estreno","Vos","ÁMSTERDAM,","1995")],
 ("Vos","¿Vos te subirías","a tocar?"),"der","circulo","luces","""
    P.tit(tp, w, "CUARTETO AÉREO", AC, m=42)
    tp.rect(24, 84, 456, 356, fill=(176, 220, 248))
    for j in range(5):
        x = 500 - (j * 113 + t * 46) % 560
        y = 122 + (j * 61) % 200
        for dx, r in ((-16, 10), (0, 15), (17, 11)):
            if 40 < x + dx < 440:
                tp.circle(x + dx, y, r, fill=(236, 246, 255))
    cols = ((226, 80, 70), (250, 180, 50), (80, 170, 100), (120, 100, 210))
    for i, (bx, by) in enumerate(((132, 158), (344, 142), (138, 288), (350, 276))):
        x, y = bx + 7 * math.sin(t * 1.4 + i * 1.9), by + 8 * math.sin(t * 2 + i * 1.3)
        tp.poly([(x + 28, y - 12), (x + 88, y - 7), (x + 88, y + 3), (x + 28, y + 12)], fill=cols[i], outline=TINTA, w=3)
        tp.poly([(x + 78, y - 8), (x + 92, y - 26), (x + 98, y - 26), (x + 92, y + 4)], fill=cols[i], outline=TINTA, w=3)
        q = t * 24 + i
        tp.line([(x + 92 - 11 * math.cos(q), y - 8 - 11 * math.sin(q)), (x + 92 + 11 * math.cos(q), y - 8 + 11 * math.sin(q))], 4, TINTA)
        tp.ellipse(x - 46, y - 32, x + 42, y + 30, fill=cols[i], outline=TINTA, w=4)
        tp.poly(P.suave([(x - 41, y - 4), (x - 28, y - 24), (x + 4, y - 26), (x + 12, y + 2), (x - 22, y + 10)]), fill=(230, 244, 255), outline=TINTA, w=3)
        tp.circle(x - 14, y - 9, 9, fill=(236, 190, 154), outline=TINTA, w=2)
        g = P.giro(x - 25, y + 2, 0.36, -70)
        for yy, r in ((-8, 17), (18, 22)):
            tp.circle(*g(0, yy), r * 0.36 + 1, fill=(150, 80, 30))
        tp.line([g(0, -10), g(0, -60)], 3, (90, 50, 24))
        tp.line([(x - 4, y - 32), (x - 4, y - 42)], 6, TINTA)
        a = 64 * math.cos(t * 21 + i * 2)
        tp.line([(x - 4 - a, y - 43), (x - 4 + a, y - 43)], 6, (60, 66, 84))
        for s in (-22, 18):
            tp.line([(x + s, y + 28), (x + s, y + 40)], 4, TINTA)
        tp.line([(x - 42, y + 41), (x + 36, y + 41)], 5, TINTA)
        P.nota(tp, x - 58, y + 8 + 4 * math.sin(t * 6 + i), 0.5, TINTA)
""",size=62,sfx="boom",tit="Un cuarteto arriba de 4 helicópteros 🚁🎻",alts=("La obra que nació en un sueño","Cuatro músicos volando a la vez"),
 desc="El Helikopter-Streichquartett de Karlheinz Stockhausen pone a cada músico del cuarteto en un helicóptero distinto. Se estrenó en Ámsterdam el 26 de junio de 1995 con el Cuarteto Arditti.",q="¿Vos te subirías a tocar?",tags="#stockhausen #cuarteto #helicoptero #musica #curiosidadesdeguitarra")

v(391,"El baño donde se afinó la bossa nova","violeta","bossa",
 "¡João Gilberto se encerraba horas a tocar en el baño de su hermana! Los azulejos le daban un eco perfecto. Ahí fue puliendo su manera: cantar bajito, con la guitarra haciendo el ritmo del samba. ¡Y el mundo la conoció como bossa nova! ¿En qué lugar de tu casa suena mejor?",
 ["SE ENCERRABA A","TOCAR HORAS EN","EL BAÑO"],"Los azulejos","baño","¡EN EL BAÑO!",
 [(None,92),("Los azulejos",115),("Y el mundo",89)],[(None,"señala"),("baño","susto"),("Los azulejos","explica"),("Ahi fue","explica"),("Y el mundo","festeja"),("En que","señala")],
 [("Los azulejos","Ahi fue","AZULEJOS =","ECO PERFECTO"),("Ahi fue","Y el mundo","CANTAR BAJITO,","RITMO DE SAMBA"),("Y el mundo","En que","NACE LA","BOSSA NOVA")],
 ("En que","¿En qué lugar","suena mejor?"),"izq","persiana","luces","""
    P.tit(tp, w, "ECO DE AZULEJOS", AC, m=42)
    for i in range(12):
        for j in range(6):
            x, y = 24 + i * 36, 84 + j * 36
            r = math.hypot(x + 18 - 230, y + 18 - 230)
            k = 0.5 + 0.5 * math.sin(r * 0.05 - t * 5)
            tp.rect(x + 1, y + 1, x + 35, y + 35, fill=P.lerp3((90, 150, 190), (150, 214, 236), k))
    tp.rect(24, 300, 456, 356, fill=(70, 60, 96))
    tp.poly(P.suave([(270, 262), (300, 252), (420, 252), (448, 262), (436, 318), (408, 336), (308, 336), (284, 318)]), fill=(250, 250, 252), outline=(40, 30, 60), w=5)
    for x in (308, 410):
        tp.line([(x, 336), (x - 4, 350)], 9, (220, 180, 80))
    tp.line([(424, 252), (424, 214), (400, 214), (400, 226)], 8, (206, 212, 224))
    for j in range(5):
        k = (t * 0.5 + j / 5) % 1
        tp.circle(296 + j * 28 + 5 * math.sin(k * 6), 254 - 48 * k, 6 + (j % 3) * 3, outline=WHITE, w=3)
    b = 2 * math.sin(t * 4)
    P.monigote(tp, 150, 344, 1.4, (240, 236, 226), pelo=(40, 28, 22), brazos=(66, 60), boca=0.25, pant=(60, 70, 110))
    guitar(tp, 156, 272 + b * 0.3, 0.3, 64, "criolla")
    for k in range(3):
        r = 40 + (t * 46 + k * 40) % 120
        tp.line([(172 + r * math.cos(q), 190 + r * 0.8 * math.sin(q)) for q in [math.radians(a) for a in range(-52, -7, 9)]], 5, P.lerp3(WHITE, (120, 180, 212), r / 160))
""",size=70,sfx="magia",tit="Se encerraba en el baño… y salió la bossa nova 🛁🎸",alts=("El eco de los azulejos","João Gilberto y el baño de su hermana"),
 desc="A mediados de los años 50, João Gilberto pasó un tiempo en la casa de su hermana, en Diamantina, y practicaba horas en el baño, por la acústica. Ahí fue puliendo el estilo que después se conoció como bossa nova.",q="¿En qué lugar de tu casa suena mejor la guitarra?",tags="#guitarra #joaogilberto #bossanova #brasil #curiosidadesdeguitarra")
