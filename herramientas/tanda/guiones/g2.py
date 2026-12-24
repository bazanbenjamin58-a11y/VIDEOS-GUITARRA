v(346,"Las cuatro canciones de la Navidad","cian","vals",
 "¡La historia de la Navidad tiene cuatro canciones! La de María, cuando visita a Elisabet. La de Zacarías, que estuvo mudo y volvió a hablar. La de los ángeles, sobre los pastores. Y la de Simeón, que alza al bebé y dice: ahora puedo irme en paz. ¿Cuál leerías esta noche?",
 ["LA NAVIDAD","TIENE CUATRO","CANCIONES"],"La de Maria","canciones","¡CUATRO!",
 [(None,124),("La de los",94),("Y la de",95)],[(None,"señala"),("canciones","susto"),("La de Maria","explica"),("La de los","explica"),("Y la de","festeja"),("Cual","señala")],
 [("La de Maria","La de los","MARÍA Y","ZACARÍAS"),("La de los","Y la de","LOS ÁNGELES","Y LOS PASTORES"),("Y la de","Cual","SIMEÓN: ME VOY","EN PAZ")],
 ("Cual","¿Cuál leerías","esta noche?"),"izq","fundido","luces","""
    P.tit(tp, w, "LUCAS 1 Y 2", AC)
    oro = (255, 214, 120)
    for j in range(16):
        k = 0.5 + 0.5 * math.sin(t * 3 + j * 2.1)
        tp.circle(44 + (j * 101) % 396, 84 + (j * 29) % 36, 1.4 + 1.8 * k, fill=(220, 236, 255))
    x, y = 78, 200
    for i in range(8):
        q = i * math.pi / 4 + 0.06 * math.sin(t * 2)
        r = (64 if i % 2 == 0 else 34) * (1 + 0.08 * math.sin(t * 5 + i))
        tp.poly([(x + r * math.cos(q), y + r * math.sin(q)), (x + 13 * math.cos(q + 0.5), y + 13 * math.sin(q + 0.5)), (x + 13 * math.cos(q - 0.5), y + 13 * math.sin(q - 0.5))], fill=oro)
    tp.circle(x, y, 17, fill=(255, 246, 214))
    tp.poly([(30, 356), (30, 316), (78, 282), (126, 316), (126, 356)], fill=(110, 72, 46), outline=oro, w=4)
    tp.poly([(54, 356), (54, 324), (102, 324), (102, 356)], fill=(255, 226, 140))
    n = P.fase(t, TT, ("b", "c", "d"), 0.7)
    for i, (a, b) in enumerate((("MARÍA", "1:46"), ("ZACARÍAS", "1:68"), ("ÁNGELES", "2:14"), ("SIMEÓN", "2:29"))):
        y0 = 126 + i * 60
        on = i == n
        tp.rect(150, y0, 444, y0 + 50, fill=(44, 96, 120) if on else (30, 40, 58), outline=oro if on else (80, 110, 130), w=5 if on else 3, r=12)
        P.nota(tp, 172, y0 + 36, 0.55, oro if on else (120, 150, 170))
        tp.text(280, y0 + 25, a, "arialblack", 26, WHITE if on else (190, 206, 220))
        tp.text(406, y0 + 25, b, "arialblack", 20, oro)
""",size=74,sfx="magia",tit="La Navidad tiene cuatro canciones 🌟🎶",alts=("María, Zacarías, los ángeles y Simeón","La banda sonora de la primera Navidad"),
 desc="En los capítulos 1 y 2 de Lucas hay cuatro cánticos: el de María (1:46-55), el de Zacarías (1:68-79), el de los ángeles (2:14) y el de Simeón (2:29-32).",q="¿Cuál leerías esta noche?",tags="#navidad #biblia #lucas #musica #curiosidadesdeguitarra",tt={'b': 'La de Zacarias', 'c': 'La de los', 'd': 'Y la de'})

v(347,"La canción para el mejor amigo","lacre","folk",
 "¡David le escribió una canción a su mejor amigo, y mandó que todo su pueblo la aprendiera! Jonatán había muerto en la batalla, y David lloró cantando. Muchos la llaman El canto del arco, porque nombra el arco de Jonatán. ¿A qué amigo le escribirías una canción vos?",
 ["UNA CANCIÓN","PARA SU MEJOR","AMIGO"],"Jonatan","pueblo","¡TODO EL PUEBLO!",
 [(None,112),("Muchos",93),("porque",138)],[(None,"señala"),("pueblo","susto"),("Jonatan","explica"),("Muchos","explica"),("porque","festeja"),("A que","señala")],
 [("Jonatan","Muchos","DAVID LLORÓ","CANTANDO"),("Muchos","porque","EL CANTO","DEL ARCO"),("porque","A que","2 SAMUEL 1","POR JONATÁN")],
 ("A que","¿A qué amigo","le escribirías?"),"der","circulo","hojas","""
    P.tit(tp, w, "EL CANTO DEL ARCO", AC)
    cx, cy = 118, 218
    c = (t * 0.8) % 1
    a = 9 * math.exp(-3 * c) * math.sin(t * 42)
    pts = [(cx + 78 * math.sin(q) * 0.9 - 18, cy - 124 * math.cos(q)) for q in [i * math.pi / 24 for i in range(25)]]
    pts = [(x + (6 if i in (0, 24) else 0) - (10 * math.exp(-((i - 12) / 3.2) ** 2)), y) for i, (x, y) in enumerate(pts)]
    tp.line(pts, 15, TINTA)
    tp.line(pts, 9, (176, 104, 48))
    tp.line(pts[10:15], 17, (110, 50, 30))
    y0, y1 = pts[0][1], pts[-1][1]
    tp.line([(pts[0][0] + a * math.sin(math.pi * k / 16), y0 + (y1 - y0) * k / 16) for k in range(17)], 4, (200, 60, 50))
    for j in range(3):
        u = (t * 0.55 + j / 3) % 1
        P.nota(tp, 96 - 40 * u, 236 - 96 * u + 10 * math.sin(6 * u), 0.7, AC) if u < 0.9 else None
    P.monigote(tp, 268, 348, 1.4, (62, 110, 170), pelo=(120, 60, 26), brazos=(70, 40), pant=(62, 110, 170))
    P.monigote(tp, 368, 348, 1.4, (190, 150, 70), pelo=(40, 28, 22), brazos=(40, 80), pant=(190, 150, 70))
    P.corazon(tp, 318, 146 + 5 * math.sin(t * 4), 20 + 2 * math.sin(t * 8), (206, 56, 60))
    tp.text(254, 126, "DAVID", "arialblack", 19, TINTA)
    tp.text(394, 126, "JONATÁN", "arialblack", 19, TINTA)
""",size=66,sfx="chime",tit="La canción que David le escribió a su mejor amigo 🏹🎶",alts=("El canto del arco","Todo un pueblo aprendió esta canción"),
 desc="En 2 Samuel 1:17-27, David canta por Saúl y Jonatán, y ordena que se la enseñen a los hijos de Judá. Muchas traducciones la llaman El canto del arco.",q="¿A qué amigo le escribirías una canción?",tags="#biblia #david #jonatan #amistad #curiosidadesdeguitarra")

v(348,"El rey que se sumó a una banda","naranja","folk",
 "¡El primer rey de Israel se cruzó con una banda, y terminó en el medio! Samuel se lo había avisado a Saúl: vas a ver profetas bajando del cerro, con arpa, pandero, flauta y salterio. Y pasó tal cual. Ese mismo día, dice la Biblia, Dios le cambió el corazón. ¿Vos te sumarías?",
 ["EL PRIMER REY","SE SUMÓ A UNA","BANDA"],"Samuel","banda","¡CON LA BANDA!",
 [(None,159),("Y paso",112),("Ese mismo",124)],[(None,"señala"),("banda","susto"),("Samuel","explica"),("Y paso","explica"),("Ese mismo","festeja"),("Vos","señala")],
 [("Samuel","Y paso","ARPA, PANDERO,","FLAUTA Y SALTERIO"),("Y paso","Ese mismo","SAÚL SE METIÓ","EN EL MEDIO"),("Ese mismo","Vos","DIOS LE CAMBIÓ","EL CORAZÓN")],
 ("Vos","¿Vos te","sumarías?"),"izq","barrido","hojas","""
    P.tit(tp, w, "BAJANDO DEL CERRO", AC)
    tp.poly([(24, 358), (24, 196), (110, 202), (456, 336), (456, 358)], fill=(206, 170, 106))
    tp.poly([(24, 358), (24, 216), (106, 222), (456, 350), (456, 358)], fill=(184, 144, 84))
    for x, y in ((70, 330), (150, 336), (232, 344)):
        tp.ellipse(x - 14, y - 7, x + 14, y + 7, fill=(150, 112, 64))

    def suelo(x):
        return 202 + (x - 110) * 134 / 346 if x > 110 else 198
    f = t * 5
    ropas = ((226, 90, 60), (90, 140, 200), (120, 170, 90), (180, 110, 180))
    for i in range(4):
        x = 84 + i * 70 + 8 * math.sin(t * 0.9)
        y = suelo(x) + 6 - 6 * abs(math.sin(f + i))
        P.monigote(tp, x, y, 0.8, ropas[i], pelo=(60, 40, 30), brazos=(70, 70) if i != 1 else (130 + 20 * math.sin(f * 2), 60), boca=0.4 * abs(math.sin(f + i)), pant=ropas[i])
        hx, hy = x + 24, y - 46
        if i == 0:
            tp.line([(hx - 10, hy - 22), (hx - 14, hy + 16), (hx + 12, hy + 16), (hx + 8, hy - 26)], 5, (190, 130, 40))
            for k in range(4):
                tp.line([(hx - 9 + k * 5, hy - 18), (hx - 9 + k * 5, hy + 14)], 2, (250, 240, 210))
        elif i == 1:
            tp.circle(hx - 52, hy - 34, 13, fill=(250, 240, 220), outline=(170, 90, 40), w=4)
        elif i == 2:
            tp.line([(x - 4, y - 74), (x + 34, y - 60)], 7, (240, 220, 160))
        else:
            tp.poly([(hx - 14, hy - 12), (hx + 14, hy - 12), (hx + 20, hy + 14), (hx - 20, hy + 14)], fill=(190, 130, 40), outline=TINTA, w=3)
            for k in range(4):
                tp.line([(hx - 9 + k * 6, hy - 10), (hx - 11 + k * 7, hy + 12)], 2, (250, 240, 210))
    x = 390
    P.monigote(tp, x, 340 - 9 * abs(math.sin(f)), 1.3, (120, 50, 140), pelo=(30, 24, 22), brazos=(150 + 14 * math.sin(f), 150 - 14 * math.sin(f)), boca=0.7, pant=(120, 50, 140))
    P.notas(tp, t, 236, 330, 168, 112, 3, AC, 0.7)
    tp.text(390, 128, "SAÚL", "arialblack", 24, TINTA)
""",size=68,sfx="magia",tit="El rey que se sumó a una banda en la calle 👑🎶",alts=("Bajaban del cerro con arpa y pandero","El día que a Saúl le cambió el corazón"),
 desc="En 1 Samuel 10:5-10, Samuel le avisa a Saúl que se va a cruzar con un grupo de profetas con salterio, pandero, flauta y arpa. Pasó ese mismo día, y Saúl se sumó a ellos.",q="¿Vos te sumarías?",tags="#biblia #saul #samuel #musica #curiosidadesdeguitarra")

v(349,"La canción con final sorpresa","verde","folk",
 "¡Isaías empezó cantando una canción de amor, y terminó siendo un reto! Contaba de un amigo que cuidó su viña como nadie: sacó las piedras, plantó lo mejor, y esperó uvas ricas. ¡Pero salieron agrias! Recién al final reveló el secreto: la viña eran ellos. ¿Qué canción te hizo pensar así?",
 ["UNA CANCIÓN DE","AMOR QUE ERA","UN RETO"],"Contaba","reto","¡UN RETO!",
 [(None,139),("Pero salieron",130),("Recien",112)],[(None,"señala"),("reto","susto"),("Contaba","explica"),("Pero salieron","susto"),("Recien","festeja"),("Que cancion","señala")],
 [("Contaba","Pero salieron","CUIDÓ SU VIÑA","COMO NADIE"),("Pero salieron","Recien","ESPERABA DULCES,","SALIERON AGRIAS"),("Recien","Que cancion","ISAÍAS 5:","LA VIÑA ERAN ELLOS")],
 ("Que cancion","¿Qué canción te","hizo pensar así?"),"der","persiana","hojas","""
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "SALIÓ ESTO..." if u > 0.55 else "ESPERABA ESTO", AC)
    tp.line([(40, 108), (440, 100)], 13, (120, 78, 46))
    for x in (64, 416):
        tp.line([(x, 88), (x, 352)], 13, (150, 104, 62))
    x0 = 240
    tp.line([(x0, 104), (x0 + 6, 138)], 8, (120, 78, 46))
    dulce, agria = (130, 60, 170), (150, 190, 70)
    r = 21 - 7 * u
    filas = (5, 4, 4, 3, 2, 1)
    for f, n in enumerate(filas):
        for i in range(n):
            dx = (i - (n - 1) / 2) * r * 1.72 + 2 * math.sin(t * 2 + f)
            dy = 152 + f * r * 1.5
            c = P.lerp3(dulce, agria, u)
            tp.circle(x0 + dx, dy, r, fill=c, outline=TINTA, w=3)
            tp.circle(x0 + dx - r * 0.3, dy - r * 0.3, r * 0.24, fill=P.lerp3(c, (255, 255, 255), 0.6))
    for s in (-1, 1):
        x = x0 + s * 128
        b = 5 * math.sin(t * 1.8 + s)
        tp.poly(P.suave([(x, 108), (x + 30, 122 + b), (x + 54, 150 + b), (x + 30, 168 + b), (x + 24, 194 + b), (x, 180 + b), (x - 24, 194 + b), (x - 30, 168 + b), (x - 54, 150 + b), (x - 30, 122 + b)]), fill=P.lerp3((80, 170, 80), (170, 160, 70), u), outline=TINTA, w=4)
        tp.line([(x, 112), (x, 172 + b)], 3, P.lerp3((50, 120, 50), (120, 110, 40), u))
    P.carita(tp, 372, 292, 42, P.lerp3((255, 214, 80), (190, 210, 90), u), 1 - 2 * u)
    P.notas(tp, t, 90, 140, 340, 230, 2, AC, 0.8)
""",size=74,sfx="boom",tit="Empezó como canción de amor… y era un reto 🍇🎶",alts=("El primer final sorpresa","La canción de la viña"),
 desc="Isaías 5:1-7 es la canción de la viña: arranca como un canto para un amigo que cuidó su viña, y al final Isaías revela que la viña es el pueblo que lo está escuchando.",q="¿Qué canción te hizo pensar así?",tags="#biblia #isaias #cancion #musica #curiosidadesdeguitarra",tt={'x': 'Pero salieron'})

v(350,"La primera canción vuelve al final","oro","epica",
 "¡La primera canción de la Biblia vuelve a sonar en el último libro! En Éxodo quince, Moisés canta a la orilla del mar. Y en Apocalipsis quince cantan el cántico de Moisés, con arpas, ¡y al lado de otro mar! Mismo capítulo, misma canción. ¿Qué tema vas a cantar toda la vida?",
 ["LA MISMA CANCIÓN","AL PRINCIPIO Y","AL FINAL"],"En Exodo","ultimo","¡OTRA VEZ!",
 [(None,107),("En Exodo",163),("Y en",132)],[(None,"señala"),("ultimo","susto"),("En Exodo","explica"),("Y en","explica"),("Mismo","festeja"),("Que tema","señala")],
 [("En Exodo","Y en","ÉXODO 15: A LA","ORILLA DEL MAR"),("Y en","Mismo","APOCALIPSIS 15:","OTRO MAR, Y ARPAS"),("Mismo","Que tema","MISMO CAPÍTULO,","MISMA CANCIÓN")],
 ("Que tema","¿Qué tema vas a","cantar siempre?"),"izq","circulo","luces","""
    P.tit(tp, w, "CAPÍTULO 15", AC)
    tp.poly([(30, 118), (228, 106), (240, 116), (252, 106), (450, 118), (450, 340), (252, 330), (240, 342), (228, 330), (30, 340)], fill=(120, 64, 34), outline=AC, w=4)
    tp.poly([(42, 126), (228, 114), (238, 122), (238, 330), (228, 322), (42, 330)], fill=(250, 240, 214))
    tp.poly([(438, 126), (252, 114), (242, 122), (242, 330), (252, 322), (438, 330)], fill=(250, 240, 214))
    n = P.fase(t, TT, ("x",), 1.2)
    tp.text(138, 150, "ÉXODO", "arialblack", 25, (190, 70, 30) if n == 0 else (120, 90, 60))
    tp.text(342, 150, "APOCALIPSIS", "arialblack", 22, (190, 70, 30) if n else (120, 90, 60))
    for lado, x0, cols in ((0, 54, ((50, 130, 190), (90, 170, 220))), (1, 254, ((230, 130, 60), (110, 200, 220)))):
        for j, c in enumerate(cols):
            y = 262 + j * 22
            tp.poly([(x0, 316)] + [(x0 + i * 8.6, y + 7 * math.sin(i * 0.8 + t * (2.6 + j) + lado)) for i in range(21)] + [(x0 + 172, 316)], fill=c)
    P.monigote(tp, 138, 266, 0.66, (150, 80, 60), pelo=(230, 230, 230), brazos=(150 + 10 * math.sin(t * 5), 150 - 10 * math.sin(t * 5)), boca=0.6, pant=(150, 80, 60), borde=TINTA)
    for i in range(3):
        x, y = 294 + i * 48, 244 + 3 * math.sin(t * 3 + i)
        tp.line([(x - 13, y - 48), (x - 13, y), (x + 15, y), (x - 13, y - 48)], 6, (200, 140, 40))
        for k in range(3):
            tp.line([(x - 6 + k * 6, y - 34 + k * 10), (x - 6 + k * 6, y - 2)], 2, (110, 60, 30))
    P.notas(tp, t, 96, 390, 116, 84, 3, AC, 0.45)
""",size=62,sfx="magia",tit="La primera canción de la Biblia vuelve al final 🌊🎶",alts=("Éxodo 15 y Apocalipsis 15","El mismo capítulo y la misma canción"),
 desc="El cántico de Moisés suena en Éxodo 15, a la orilla del mar. En Apocalipsis 15:2-3 los vencedores vuelven a cantar el cántico de Moisés, con arpas, junto a un mar de vidrio.",q="¿Qué tema vas a cantar toda la vida?",tags="#biblia #moises #apocalipsis #musica #curiosidadesdeguitarra",tt={'x': 'Apocalipsis'})

v(351,"La banda de las veinticuatro arpas","violeta","epica",
 "¡En el Apocalipsis hay una banda con veinticuatro arpas! Juan ve a veinticuatro ancianos alrededor de un trono. Cada uno tiene un arpa, y una copa de oro llena de incienso. ¿Y qué es ese incienso? La Biblia lo dice: ¡son las oraciones de la gente! ¿Sabías que tu oración llega con música?",
 ["UNA BANDA CON","VEINTICUATRO","ARPAS"],"Juan","arpas","¡24 ARPAS!",
 [(None,153),("Cada uno",129),("La Biblia",94)],[(None,"señala"),("arpas","susto"),("Juan","explica"),("Cada uno","explica"),("son las","festeja"),("Sabias","señala")],
 [("Juan","Cada uno","24 ANCIANOS","Y UN TRONO"),("Cada uno","La Biblia","UN ARPA Y UNA","COPA DE ORO"),("La Biblia","Sabias","EL INCIENSO SON","LAS ORACIONES")],
 ("Sabias","¿Sabías que","llega con música?"),"der","fundido","luces","""
    P.tit(tp, w, "APOCALIPSIS 5:8", AC, m=42)
    cx, cy = 240, 222
    oro = (255, 210, 110)
    for i in range(12):
        q = i * math.pi / 6 + t * 0.25
        tp.line([(cx + 26 * math.cos(q), cy + 22 * math.sin(q)), (cx + 72 * math.cos(q), cy + 56 * math.sin(q))], 5, P.lerp3((90, 60, 130), oro, 0.5 + 0.5 * math.sin(t * 3 + i)))
    tp.circle(cx, cy, 27, fill=(255, 244, 206))
    tp.circle(cx, cy, 18, fill=WHITE)
    act = int(t * 8) % 24
    for i in range(24):
        q = i * math.pi / 12 - math.pi / 2
        fuera = i % 2
        x, y = cx + (184 if fuera else 128) * math.cos(q), cy + (116 if fuera else 82) * math.sin(q)
        on = i == act or i == (act + 12) % 24
        c = (255, 246, 214) if on else oro
        s = 1.12 if on else 0.92
        tp.line([(x - 9 * s, y - 17 * s), (x - 9 * s, y + 15 * s), (x + 12 * s, y + 15 * s), (x - 9 * s, y - 17 * s)], 5, c)
        for k in range(2):
            tp.line([(x - 3 * s + k * 6 * s, y - (4 - k * 9) * s), (x - 3 * s + k * 6 * s, y + 14 * s)], 2, AC if on else (200, 160, 200))
    for j in range(4):
        u = (t * 0.4 + j / 4) % 1
        tp.circle(cx + 10 * math.sin(u * 9 + j), cy - 30 - 62 * u, 3 + 5 * u, fill=P.lerp3((230, 210, 250), CARD, u))
""",size=70,sfx="chime",tit="En el Apocalipsis hay una banda de 24 arpas 🎶✨",alts=("Tu oración llega con música","24 ancianos, 24 arpas"),
 desc="En Apocalipsis 5:8, los veinticuatro ancianos tienen arpas y copas de oro llenas de incienso, y el texto aclara que son las oraciones de los santos.",q="¿Sabías que tu oración llega con música?",tags="#biblia #apocalipsis #arpa #oracion #curiosidadesdeguitarra")

v(352,"El salmo que escribió un pastor de verdad","verde","folk",
 "¡El salmo más famoso lo escribió alguien que cuidaba ovejas de verdad! Antes de ser rey, David era pastor. Enfrentó a un león, y a un oso, para salvar a su rebaño. Por eso, cuando canta el Señor es mi pastor, sabe lo que dice. ¿Qué parte del salmo veintitrés te sabés?",
 ["EL SALMO MÁS","FAMOSO ES DE","UN PASTOR"],"Antes","verdad","¡DE VERDAD!",
 [(None,138),("Enfrento",133),("Por eso",164)],[(None,"señala"),("verdad","susto"),("Antes","explica"),("Enfrento","susto"),("Por eso","festeja"),("Que parte","señala")],
 [("Antes","Enfrento","DAVID CUIDABA","OVEJAS"),("Enfrento","Por eso","ENFRENTÓ A UN","LEÓN Y A UN OSO"),("Por eso","Que parte","EL SEÑOR ES","MI PASTOR")],
 ("Que parte","¿Qué parte del","salmo te sabés?"),"izq","barrido","hojas","""
    P.tit(tp, w, "SALMO 23", AC)
    tp.poly([(24, 356), (24, 262)] + [(24 + i * 14.4, 262 - 22 * math.sin(i * 0.2)) for i in range(31)] + [(456, 356)], fill=(140, 206, 110))
    tp.poly([(24, 356), (24, 304)] + [(24 + i * 14.4, 304 + 12 * math.sin(i * 0.26 + 1)) for i in range(31)] + [(456, 356)], fill=(110, 182, 88))

    def oveja(x, y, s, f):
        b = 3 * abs(math.sin(t * 3 + f))
        y -= b
        for d in (-13, -4, 8, 16):
            tp.line([(x + d * s, y + 14 * s), (x + d * s, y + 30 * s + b)], 5 * s, (60, 50, 50))
        for dx, dy, r in ((-16, 2, 13), (-6, -9, 14), (8, -9, 14), (18, 2, 13), (8, 10, 13), (-7, 10, 13)):
            tp.circle(x + dx * s, y + dy * s, (r + 3) * s, fill=TINTA)
        for dx, dy, r in ((-16, 2, 13), (-6, -9, 14), (8, -9, 14), (18, 2, 13), (8, 10, 13), (-7, 10, 13), (0, 0, 14)):
            tp.circle(x + dx * s, y + dy * s, r * s, fill=(250, 250, 246))
        tp.ellipse(x + 20 * s, y - 16 * s, x + 42 * s, y + 8 * s, fill=(60, 50, 50))
        tp.circle(x + 34 * s, y - 6 * s, 2.6 * s, fill=WHITE)
    oveja(82, 300, 1.05, 0)
    oveja(186, 322, 1.2, 1.4)
    P.monigote(tp, 292, 344, 1.5, (190, 120, 60), pelo=(130, 66, 26), brazos=(60, 96), pant=(190, 120, 60))
    tp.line([(352, 344), (346, 164), (358, 142), (378, 142), (386, 160)], 9, TINTA)
    tp.line([(352, 344), (346, 164), (358, 142), (378, 142), (386, 160)], 5, (170, 110, 50))
    k = 0.5 + 0.5 * math.sin(t * 1.6)
    for i, (x, y, c) in enumerate(((424, 180, (200, 140, 50)), (424, 300, (110, 74, 50)))):
        x -= 8 * k
        for s in (-1, 1):
            tp.circle(x + s * 17, y - 20, 9, fill=c, outline=TINTA, w=3)
        if i == 0:
            for q in range(12):
                tp.circle(x + 27 * math.cos(q * math.pi / 6), y + 27 * math.sin(q * math.pi / 6), 9, fill=(150, 84, 30))
        tp.circle(x, y, 25, fill=c, outline=TINTA, w=3)
        for s in (-1, 1):
            tp.line([(x + s * 14, y - 11), (x + s * 5, y - 6)], 4, TINTA)
            tp.circle(x + s * 8, y - 2, 3.4, fill=TINTA)
        tp.poly([(x - 9, y + 9), (x - 4, y + 15), (x, y + 9), (x + 4, y + 15), (x + 9, y + 9)], fill=WHITE, outline=TINTA, w=2)
    P.notas(tp, t, 120, 240, 214, 110, 3, AC, 0.8)
""",size=70,sfx="magia",tit="El salmo más famoso lo escribió un pastor de verdad 🐑🎶",alts=("David sabía de qué hablaba","Un león, un oso y el salmo 23"),
 desc="Antes de ser rey, David cuidaba las ovejas de su papá y enfrentó a un león y a un oso para salvar al rebaño (1 Samuel 17:34-36). Por eso el salmo 23 habla de un pastor.",q="¿Qué parte del salmo 23 te sabés?",tags="#biblia #salmo23 #david #musica #curiosidadesdeguitarra")

v(353,"Los salmos traían título de melodía","rojo","folk",
 "¡Algunos salmos te dicen con qué melodía cantarlos! El veintidós va con La cierva de la aurora. El cincuenta y seis, con La paloma silenciosa. Y el sesenta y nueve, con Los lirios. Eran temas que todos conocían. ¡Y hoy nadie sabe cómo sonaban! ¿Qué melodía les pondrías vos?",
 ["ESTOS SALMOS","TRAEN NOMBRE DE","MELODÍA"],"El veintidos","melodia","¡LO DICE AHÍ!",
 [(None,107),("Eran",138),("Y hoy",113)],[(None,"señala"),("melodia","susto"),("El veintidos","explica"),("Eran","explica"),("Y hoy","susto"),("Que melodia les","señala")],
 [("El veintidos","Eran","SALMOS 22, 56","Y 69"),("Eran","Y hoy","HITS QUE TODOS","CONOCÍAN"),("Y hoy","Que melodia les","NADIE SABE","CÓMO SONABAN")],
 ("Que melodia les","¿Qué melodía","les pondrías?"),"der","persiana","notas","""
    P.tit(tp, w, "LISTA DE TEMAS", AC, m=40)
    n = P.fase(t, TT, ("b", "c"), 1.25)
    f = (t * 0.8) % 1
    for i, (a, b) in enumerate((("LA CIERVA DE LA AURORA", "SALMO 22"), ("LA PALOMA SILENCIOSA", "SALMO 56"), ("LOS LIRIOS", "SALMO 69"))):
        y = 90 + i * 76
        on = i == n
        tp.rect(46, y, 448, y + 66, fill=(255, 236, 226) if on else (250, 248, 244), outline=AC if on else (200, 190, 190), w=5 if on else 3, r=12)
        x0, yc = 82, y + 33
        tp.circle(x0, yc, 25, fill=((255, 190, 120), (190, 214, 240), (240, 200, 230))[i], outline=TINTA, w=3)
        if i == 0:
            tp.ellipse(x0 - 12, yc - 2, x0 + 10, yc + 10, fill=(170, 100, 50))
            tp.line([(x0 + 7, yc + 2), (x0 + 12, yc - 9)], 6, (170, 100, 50))
            for d in (-9, -4, 4, 8):
                tp.line([(x0 + d, yc + 6), (x0 + d + 3 * math.sin(t * 9 + d), yc + 18)], 3, (170, 100, 50))
        elif i == 1:
            a = 8 * math.sin(t * 8)
            tp.ellipse(x0 - 11, yc - 4, x0 + 11, yc + 8, fill=WHITE)
            tp.circle(x0 + 11, yc - 5, 5, fill=WHITE)
            tp.poly([(x0 - 6, yc), (x0 - 14, yc - 13 - a), (x0 + 4, yc - 2)], fill=WHITE)
        else:
            for q in range(6):
                g = q * math.pi / 3 + 0.3 * math.sin(t)
                tp.ellipse(x0 + 10 * math.cos(g) - 6, yc + 10 * math.sin(g) - 6, x0 + 10 * math.cos(g) + 6, yc + 10 * math.sin(g) + 6, fill=WHITE)
            tp.circle(x0, yc, 5, fill=(255, 200, 60))
        tp.text(262, y + 23, a if isinstance(a, str) else ("LOS LIRIOS" if i == 2 else "LA PALOMA SILENCIOSA"), "arialblack", 18, TINTA)
        tp.rect(122, y + 42, 402, y + 49, fill=(220, 206, 206), r=3)
        if on:
            tp.rect(122, y + 42, 122 + 280 * f, y + 49, fill=AC, r=3)
            tp.circle(122 + 280 * f, y + 45.5, 8, fill=AC)
        tp.text(428, y + 45, str((22, 56, 69)[i]), "arialblack", 18, AC)
    tp.text(248, 338, "SONIDO: ?" if int(t * 3) % 2 else "SONIDO: ...", "arialblack", 26, TINTA)
""",size=70,sfx="chime",tit="Los salmos te dicen con qué melodía cantarlos 📜🎶",alts=("Hits de hace casi tres mil años","La paloma silenciosa y otros temas perdidos"),
 desc="Los títulos de algunos salmos nombran la melodía con la que se cantaban: La cierva de la aurora (22), La paloma silenciosa (56), Los lirios (69). Las melodías se perdieron.",q="¿Qué melodía les pondrías vos?",tags="#biblia #salmos #melodia #musica #curiosidadesdeguitarra",tt={'b': 'cincuenta y seis', 'c': 'sesenta y nueve'})

v(354,"El salmo que es una canción de casamiento","lacre","vals",
 "¡Hay un salmo que es una canción de casamiento! Es el cuarenta y cinco, y el título dice: Canción de amores. Se escribió para la boda de un rey. Arranca así: mi lengua es pluma de escritor veloz. ¡Al autor le salían las palabras a borbotones! ¿Qué tema sonó en tu casamiento?",
 ["UN SALMO QUE ES","CANCIÓN DE","CASAMIENTO"],"Es el","casamiento","¡DE BODA!",
 [(None,95),("Se escribio",164),("Al autor",107)],[(None,"señala"),("casamiento","susto"),("Es el","explica"),("Se escribio","explica"),("Al autor","festeja"),("Que tema","señala")],
 [("Es el","Se escribio","SALMO 45:","CANCIÓN DE AMORES"),("Se escribio","Al autor","PARA LA BODA","DE UN REY"),("Al autor","Que tema","PLUMA DE","ESCRITOR VELOZ")],
 ("Que tema","¿Qué tema sonó","en tu casamiento?"),"izq","circulo","luces","""
    P.tit(tp, w, "CANCIÓN DE AMORES", AC)
    tp.rect(66, 108, 254, 326, fill=(252, 246, 230), outline=(196, 160, 110), w=3)
    P.rollo(tp, 52, 100, 268, 334, [], TINTA, 20)
    n = (t * 7) % 34
    px, py = 84, 148
    for i in range(6):
        k = max(0, min(1, (n - i * 5) / 5))
        y = 148 + i * 28
        if k > 0:
            L = 150 - (i * 41) % 44
            tp.line([(84 + j * 4, y + 3 * math.sin(j * 1.3 + i)) for j in range(max(2, int(L * k / 4)))], 4, (130, 70, 50))
            px, py = 84 + L * k, y
    tp.poly([(px, py), (px + 10, py - 26), (px + 18, py - 20)], fill=TINTA)
    tp.poly(P.suave([(px + 12, py - 22), (px + 22, py - 62), (px + 54, py - 96), (px + 60, py - 74), (px + 46, py - 40), (px + 20, py - 18)]), fill=(250, 246, 240), outline=TINTA, w=3)
    tp.line([(px + 14, py - 22), (px + 52, py - 86)], 3, (170, 150, 140))
    g = 0.5 + 0.5 * math.sin(t * 1.7)
    for s in (-1, 1):
        x = 366 + s * (20 + 7 * g)
        tp.circle(x, 178, 41, outline=TINTA, w=17)
        tp.circle(x, 178, 38, outline=(236, 180, 60), w=11)
    x = 366 + 27
    tp.poly([(x - 10, 140), (x + 10, 140), (x + 21, 122), (x + 12, 110), (x - 12, 110), (x - 21, 122)], fill=(150, 220, 246), outline=TINTA, w=3)
    P.monigote(tp, 336, 350, 0.92, (60, 60, 90), pelo=(40, 28, 22), brazos=(30, 60), pant=(60, 60, 90))
    tp.poly([(366, 352), (390, 288), (414, 288), (438, 352)], fill=WHITE, outline=TINTA, w=3)
    P.monigote(tp, 402, 350, 0.92, WHITE, pelo=(110, 56, 30), brazos=(60, 30), pant=WHITE)
    tp.poly([(324, 232), (326, 218), (333, 226), (340, 214), (346, 226), (353, 218), (354, 234)], fill=(255, 206, 70), outline=TINTA, w=2)
    P.corazon(tp, 368, 246 + 3 * math.sin(t * 5), 10, (206, 56, 60))
""",size=66,sfx="magia",tit="Hay un salmo que es una canción de casamiento 💍🎶",alts=("Canción de amores: el salmo 45","La boda de un rey, en la Biblia"),
 desc="El salmo 45 lleva por título Canción de amores y celebra la boda de un rey. El autor dice que su lengua es como la pluma de un escritor veloz.",q="¿Qué tema sonó en tu casamiento?",tags="#biblia #salmo45 #casamiento #musica #curiosidadesdeguitarra")

v(355,"El salmo que no es de David","pizarra","folk",
 "¡Este salmo es de Moisés, no de David! Es el noventa, y muchos lo consideran el más antiguo de todos. Moisés vio pasar una generación entera por el desierto. Por eso escribió: enseñanos a contar nuestros días, para ganar sabiduría. ¡Contar los días, no las horas! ¿Vos qué hiciste hoy que valga?",
 ["ESTE SALMO NO","ES DE DAVID:","ES DE MOISÉS"],"Es el","Moises","¡DE MOISÉS!",
 [(None,94),("Moises vio",163),("Por eso",113)],[(None,"señala"),("Moises","susto"),("Es el","explica"),("Moises vio","explica"),("Contar los","festeja"),("Vos","señala")],
 [("Es el","Moises vio","SALMO 90: EL","MÁS ANTIGUO"),("Moises vio","Por eso","CUARENTA AÑOS","EN EL DESIERTO"),("Por eso","Vos","ENSEÑANOS A CONTAR","NUESTROS DÍAS")],
 ("Vos","¿Qué hiciste hoy","que valga?"),"der","fundido","notas","""
    P.tit(tp, w, "SALMO 90", AC)
    c = (t * 0.3) % 1
    x, y = 122, 214
    for s in (-1, 1):
        tp.rect(x - 66, y + s * 118 - 10, x + 66, y + s * 118 + 10, fill=(180, 116, 60), outline=(24, 34, 28), w=4, r=5)
    tp.poly([(x - 52, y - 108), (x + 52, y - 108), (x + 50, y - 60), (x + 8, y), (x + 50, y + 60), (x + 52, y + 108), (x - 52, y + 108), (x - 50, y + 60), (x - 8, y), (x - 50, y - 60)], fill=(92, 128, 118), outline=(230, 240, 236), w=5)
    h = 74 * (1 - c)
    k = (y - 16 - h)
    a0 = 8 + 40 * min(1, (h + 6) / 62)
    if h > 4:
        tp.poly([(x - a0, k), (x + a0, k), (x + 7, y - 6), (x - 7, y - 6)], fill=(240, 196, 100))
    hh = 66 * c + 6
    tp.poly([(x - 45, y + 102), (x + 45, y + 102), (x + 12, y + 102 - hh), (x - 12, y + 102 - hh)], fill=(240, 196, 100))
    tp.line([(x + 1.5 * math.sin(t * 30), y - 6), (x, y + 100 - hh)], 4, (240, 196, 100))
    d = int(t * 3)
    for i in range(28):
        gx, gy = 218 + (i % 7) * 33, 96 + (i // 7) * 40
        lleno = i <= d % 28
        tp.rect(gx, gy, gx + 27, gy + 32, fill=(240, 236, 220) if not lleno else P.lerp3((255, 170, 90), (240, 236, 220), 0.15), outline=(24, 34, 28), w=3, r=4)
        if lleno:
            P.corazon(tp, gx + 13.5, gy + 15, 7, (206, 56, 60))
    tp.text(330, 292, "DÍA %d" % (1 + d % 28), "arialblack", 36, TIZA)
    tp.text(330, 330, "QUE CUENTE", "arialblack", 26, AC)
""",size=66,sfx="boom",tit="El salmo que NO es de David ⏳🎶",alts=("Lo escribió Moisés","Enseñanos a contar nuestros días"),
 desc="El salmo 90 se titula Oración de Moisés, varón de Dios, y muchos lo consideran el más antiguo del libro. Su versículo 12 pide: enseñanos a contar nuestros días.",q="¿Qué hiciste hoy que valga?",tags="#biblia #moises #salmo90 #sabiduria #curiosidadesdeguitarra")

v(356,"La playlist de los peregrinos","naranja","folk",
 "¡La Biblia tiene una playlist para viajar! Son quince salmos seguidos, del ciento veinte al ciento treinta y cuatro. Se cree que la gente los cantaba caminando a Jerusalén, para las fiestas. Son cortitos, y fáciles de aprender. ¡Ideales para la ruta! ¿Qué canción no puede faltar en tus viajes?",
 ["LA BIBLIA TIENE","UNA PLAYLIST","DE VIAJE"],"Son quince","viajar","¡DE VIAJE!",
 [(None,106),("Se cree",164),("Ideales",82)],[(None,"señala"),("viajar","susto"),("Son quince","explica"),("Se cree","explica"),("Ideales","festeja"),("Que cancion","señala")],
 [("Son quince","Se cree","DEL SALMO 120","AL 134"),("Se cree","Ideales","CAMINANDO A","JERUSALÉN"),("Ideales","Que cancion","CORTITOS Y","FÁCILES")],
 ("Que cancion","¿Qué canción no","puede faltar?"),"izq","barrido","hojas","""
    P.tit(tp, w, "CANTOS PARA SUBIR", AC)
    n = int(t * 2.4) % 15
    f = smooth((t * 2.4) % 1)
    paso = lambda i: (40 + i * 25, 340 - i * 11)
    for i in range(15):
        x, y = paso(i)
        tp.rect(x, y, x + 25, 358, fill=(255, 200, 120) if i == n else P.lerp3((226, 160, 90), (246, 214, 160), i / 14), outline=TINTA, w=3)
    x0 = 402
    tp.rect(x0 - 28, 118, x0 + 46, 186, fill=(250, 226, 170), outline=TINTA, w=4)
    for d in (-28, -4, 20):
        tp.rect(x0 + d, 106, x0 + d + 16, 120, fill=(250, 226, 170), outline=TINTA, w=3)
    tp.poly([(x0 - 2, 186), (x0 - 2, 156), (x0 + 9, 144), (x0 + 20, 156), (x0 + 20, 186)], fill=(150, 90, 50), outline=TINTA, w=3)
    for d in range(3):
        k = max(0, n + f - d * 1.5)
        x, y = 40 + k * 25 + 12, 340 - k * 11
        if d < 1 or k > 0:
            P.monigote(tp, x, y - 7 * math.sin(math.pi * f), 0.74, ((206, 70, 60), (70, 130, 190), (110, 170, 90))[d], pelo=((60, 36, 24), (30, 24, 22), (150, 90, 40))[d], brazos=(50 + 30 * math.sin(t * 7 + d), 50 - 30 * math.sin(t * 7 + d)), boca=0.5, pant=((206, 70, 60), (70, 130, 190), (110, 170, 90))[d])
    tp.rect(44, 92, 238, 150, fill=TINTA, r=12)
    tp.text(141, 121, "SALMO %d" % (120 + n), "arialblack", 26, (255, 220, 130))
    P.notas(tp, t, 268, 346, 170, 100, 3, AC, 0.7)
""",size=68,sfx="chime",tit="La Biblia tiene una playlist para viajar 🚶🎶",alts=("Quince salmos para la ruta","Lo que cantaban camino a Jerusalén"),
 desc="Los salmos 120 al 134 llevan el título de cánticos graduales o de los peregrinos. Se cree que se cantaban al subir a Jerusalén para las fiestas.",q="¿Qué canción no puede faltar en tus viajes?",tags="#biblia #salmos #playlist #viaje #curiosidadesdeguitarra")

v(357,"El que despertaba al sol con el arpa","azul","folk",
 "¡A David no lo despertaba el sol: él despertaba al sol! En el salmo cincuenta y siete está escondido en una cueva, porque el rey Saúl lo quiere matar. Y en vez de quejarse, dice: despierten, arpa y lira, ¡haré despertar al nuevo día! ¿A qué hora tocás mejor vos?",
 ["DAVID NO USABA","DESPERTADOR:","USABA EL ARPA"],"En el salmo","sol","¡ARRIBA, SOL!",
 [(None,122),("Y en",159),("hare",106)],[(None,"señala"),("sol","susto"),("En el salmo","explica"),("Y en","explica"),("hare","festeja"),("A que","señala")],
 [("En el salmo","Y en","ESCONDIDO EN","UNA CUEVA"),("Y en","hare","DESPIERTEN,","ARPA Y LIRA"),("hare","A que","SALMO 57:","DESPIERTO AL DÍA")],
 ("A que","¿A qué hora","tocás mejor?"),"der","circulo","luces","""
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "¡BUEN DÍA!" if u > 0.7 else "¡ARRIBA, SOL!", AC)
    tp.rect(24, 84, 456, 300, fill=P.lerp3((60, 70, 120), (176, 224, 250), u))
    if u < 0.6:
        for j in range(9):
            tp.circle(60 + (j * 89) % 380, 100 + (j * 37) % 90, 2 + 1.4 * math.sin(t * 5 + j), fill=P.lerp3((255, 250, 220), (176, 224, 250), u))
    x, y = 334, 292 - 122 * u
    P.rayos(tp, x, y, 58, 58 + 22 * u, 14, (255, 200, 60), t, 7) if u > 0.25 else None
    tp.circle(x, y, 52, fill=(255, 210, 74), outline=TINTA, w=5)
    for s in (-1, 1):
        if u > 0.6:
            tp.circle(x + s * 17, y - 8, 6, fill=TINTA)
        else:
            tp.line([(x + s * 17 - 9, y - 9), (x + s * 17, y - 4), (x + s * 17 + 9, y - 9)], 5, TINTA)
    if u > 0.6:
        tp.line([(x + 18 * math.cos(q), y + 10 + 13 * math.sin(q)) for q in [i * math.pi / 8 for i in range(9)]], 5, TINTA)
    else:
        tp.ellipse(x - 7, y + 10, x + 7, y + 24, fill=TINTA)
        for j in range(3):
            k = (t * 0.6 + j / 3) % 1
            tp.text(x + 52 + 26 * k, y - 62 - 40 * k, "Z", "arialblack", 18 + 12 * k, WHITE)
    if u < 0.75:
        tp.poly([(x - 46, y - 32), (x + 40, y - 38), (x + 64, y - 74), (x - 4, y - 74)], fill=(90, 120, 200), outline=TINTA, w=4)
        tp.circle(x + 66, y - 74, 10, fill=WHITE, outline=TINTA, w=3)
    tp.poly([(24, 356), (24, 268)] + [(24 + i * 14.4, 270 + 10 * math.sin(i * 0.4)) for i in range(31)] + [(456, 356)], fill=(110, 176, 96))
    P.monigote(tp, 104, 346, 1.35, (200, 110, 60), pelo=(130, 66, 26), brazos=(50, 84 + 12 * math.sin(t * 7)), boca=0.4, pant=(200, 110, 60))
    hx, hy = 172, 262
    tp.line([(hx - 22, hy - 58), (hx - 26, hy + 34), (hx + 34, hy + 34), (hx + 26, hy - 20), (hx + 2, hy - 34), (hx - 22, hy - 58)], 9, TINTA)
    tp.line([(hx - 22, hy - 58), (hx - 26, hy + 34), (hx + 34, hy + 34), (hx + 26, hy - 20), (hx + 2, hy - 34), (hx - 22, hy - 58)], 5, (236, 180, 60))
    for k in range(5):
        a = 2.5 * math.sin(t * 40 + k)
        tp.line([(hx - 14 + k * 9, hy - 40 + k * 6), (hx - 14 + k * 9 + a, hy), (hx - 14 + k * 9, hy + 31)], 2, TINTA)
    P.notas(tp, t, 190, 270, 200, 120, 2, WHITE, 0.8)
""",size=68,sfx="magia",tit="David no usaba despertador: usaba el arpa ☀️🎶",alts=("El que despertaba al sol","Cantó escondido en una cueva"),
 desc="El título del salmo 57 dice que David lo escribió cuando huía de Saúl, en una cueva. En el versículo 8 le pide a la lira y al arpa que despierten, porque él va a despertar al nuevo día.",q="¿A qué hora tocás mejor vos?",tags="#biblia #david #salmo57 #arpa #curiosidadesdeguitarra",tt={'x': 'hare despertar'})
