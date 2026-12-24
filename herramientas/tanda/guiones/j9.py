v(496,"El logo de rock que costó 50 libras","rojo","rock",
 "¡El logo más famoso del rock costó cincuenta libras! En mil novecientos setenta, los Rolling Stones se lo pidieron a un estudiante de arte. Se inspiró en una diosa india, y en la boca de Mick Jagger. Después, un museo pagó cincuenta y un mil por el original. ¿Vos cuánto hubieras cobrado?",
 ["EL LOGO MÁS","FAMOSO COSTÓ","50 LIBRAS"],"Rolling","libras","¿50 NOMÁS?",
 [(None,83),("estudiante",99),("museo",107)],[(None,"señala"),("libras","susto"),("Rolling","explica"),("diosa","explica"),("museo","festeja"),("cobrado","señala")],
 [("Rolling","diosa","JOHN PASCHE,","ESTUDIANTE DE ARTE"),("diosa","museo","UNA DIOSA Y LA","BOCA DE JAGGER"),("museo","Vos","EN 2008, UN MUSEO","PAGÓ 51.000")],
 ("Vos","¿Cuánto","hubieras cobrado?"),"izq","persiana","luces","""
    k = P.fase(t, TT, ("dibu", "museo"), 2.0)
    B = (50, 30, 36)
    P.tit(tp, w, ("EL PEDIDO", "EL BOCETO", "38 AÑOS DESPUÉS")[k], AC, m=40)
    # hoja con el boceto: una cara burlona que se va dibujando
    f = P.giro(152, 224, 1, -5)
    tp.poly([f(-104, -132), f(104, -132), f(104, 132), f(-104, 132)], fill=(255, 255, 250), outline=B, w=5)
    for i in range(5):
        tp.circle(*f(-84 + i * 42, -132), 6, fill=(190, 190, 200), outline=B, w=2)
    u = 1.0 if k == 2 else (min(1, (t - TT["dibu"]) / 2.2) if TT and k == 1 else (t % 2.0) / 2.0 if k == 1 else 0.0)
    cx, cy = f(0, 0)
    pts = [(cx + 78 * math.cos(-1.57 + 6.283 * q / 40), cy + 78 * math.sin(-1.57 + 6.283 * q / 40)) for q in range(41)]
    m_ = max(2, int(40 * min(1, u * 2)) + 1)
    lap = pts[0]
    if u > 0:
        if u >= 0.5:
            tp.circle(cx, cy, 78, fill=(255, 214, 90))
        tp.line(pts[:m_], 6, B)
        lap = pts[m_ - 1]
    if u > 0.55:
        tp.circle(cx - 28, cy - 24, 9, fill=B)
        tp.arc(cx + 28, cy - 20, 14, 200, 340, 6, B)
    if u > 0.75:
        tp.arc(cx, cy - 2, 44, 20, 160, 7, B)
        lap = (cx + 30, cy + 34)
    if u > 0.9:
        L = 34 + 4 * math.sin(t * 6)
        tp.poly(P.suave([(cx - 4, cy + 38), (cx + 34, cy + 30), (cx + 38, cy + 30 + L), (cx + 20, cy + 42 + L), (cx + 2, cy + 36 + L)]), fill=(236, 80, 96), outline=B, w=5)
        tp.line([(cx + 17, cy + 40), (cx + 20, cy + 26 + L)], 3, (170, 40, 60))
    if k == 0:
        tp.text(cx, cy, "?", "arialblack", 110, (200, 200, 210))
        lap = (cx + 46 + 6 * math.sin(t * 5), cy + 50)
    if k < 2:
        a = P.giro(lap[0], lap[1], 1, 38 + 4 * math.sin(t * 9))
        tp.poly([a(0, 0), a(-8, -18), a(8, -18)], fill=(240, 210, 170), outline=B, w=3)
        tp.rect(0, 0, 0, 0, fill=B) if u < 0 else tp.poly([a(-8, -18), a(8, -18), a(8, -78), a(-8, -78)], fill=AC, outline=B, w=3)
    # etiquetas de precio
    for i, (yy, an, pr, col) in enumerate(((150, "1970", "50", (56, 116, 196)), (264, "2008", "51.000", (40, 140, 84)))):
        vis = i == 0 or k == 2
        g = P.giro(362, yy, 1 + (0.05 * math.sin(t * 6) if i == 1 and k == 2 else 0), 4 - 8 * i)
        tp.poly([g(-82, 0), g(-58, -42), g(82, -42), g(82, 42), g(-58, 42)], fill=col if vis else (224, 222, 226), outline=B, w=5)
        tp.circle(*g(-58, 0), 7, fill=WHITE, outline=B, w=3)
        tp.text(*g(14, -20), an, "arialblack", 22, (255, 226, 130) if vis else B)
        tp.text(*g(14, 14), "£ " + pr if vis else "£ ?", "arialblack", 31 if i else 38, WHITE if vis else (150, 150, 160))
    if k == 2:
        P.rayos(tp, 362, 264, 92, 98, 16, (250, 190, 60), t, 5)
""",size=68,sfx="magia",tit="El logo más famoso del rock costó 50 libras 👅🎸",alts=("Un estudiante dibujó la lengua más famosa","De 50 libras a 51.000"),
 desc="John Pasche era estudiante de arte en Londres cuando, en 1970, los Rolling Stones le encargaron el diseño. Cobró 50 libras. En 2008, el museo Victoria and Albert compró el dibujo original por unas 51.000.",q="¿Vos cuánto hubieras cobrado?",tags="#rollingstones #logo #diseño #rock #curiosidadesdeguitarra",tt={"dibu":"diosa","museo":"un museo"})

v(497,"La senda peatonal que es monumento","azul","pop",
 "¡Esta senda peatonal está protegida como un monumento! Es la de Abbey Road, en Londres. En mil novecientos sesenta y nueve, un policía frenó el tránsito, el fotógrafo se subió a una escalera, ¡y cruzaron los Beatles! Fueron seis fotos, en diez minutos. Hoy no se puede tocar sin permiso. ¿Te sacarías la foto?",
 ["ESTA SENDA ES","UN MONUMENTO","HISTÓRICO"],"Abbey","protegida","¡CLIC!",
 [(None,147),("policia",106),("cruzaron",147)],[(None,"señala"),("protegida","susto"),("Abbey","explica"),("policia","explica"),("cruzaron","festeja"),("sacarias","señala")],
 [("Abbey","policia","ABBEY ROAD,","LONDRES"),("policia","Fueron","8 DE AGOSTO","DE 1969"),("Fueron","sacarias","PROTEGIDA","DESDE 2010")],
 ("sacarias","¿Te sacarías","la foto ahí?"),"der","barrido","hojas","""
    B = (26, 34, 58)
    n = P.fase(t, TT, ("cruza", "seis"), 1.6)
    P.tit(tp, w, ("ALTO EL TRÁNSITO", "¡CRUCEN!", "6 FOTOS, 10 MINUTOS")[n], AC, m=38)
    tp.rect(34, 82, 446, 230, fill=(170, 214, 240))
    for x, r in ((78, 42), (132, 34), (396, 46), (344, 34)):
        tp.circle(x + 2 * math.sin(t * 1.4 + x), 140, r, fill=(96, 170, 104))
    tp.poly([(196, 230), (284, 230), (446, 360), (34, 360)], fill=(112, 116, 128))
    tp.poly([(34, 230), (196, 230), (34, 360)], fill=(176, 200, 150))
    tp.poly([(446, 230), (284, 230), (446, 360)], fill=(176, 200, 150))
    # auto frenado al fondo
    tp.rect(216, 190, 266, 222, fill=(236, 90, 70), outline=B, w=4, r=8)
    tp.rect(224, 178, 258, 198, fill=(200, 232, 250), outline=B, w=3, r=5)
    for x in (224, 258):
        tp.circle(x, 208, 5, fill=(255, 240, 150), outline=B, w=2)
    # la senda
    for i in range(9):
        x = 60 + i * 41
        tp.poly([(x, 306), (x + 25, 306), (x + 22, 338), (x - 6, 338)], fill=(250, 250, 252))
    # los cuatro, caminando
    cols = (((246, 246, 250), (110, 70, 40)), ((40, 44, 60), (40, 30, 26)), ((70, 80, 110), (60, 40, 30)), ((70, 110, 170), (90, 60, 40)))
    av = 0 if n == 0 else (min(1, (t - TT["cruza"]) / 2.6) if TT else (t % 1.6) / 1.6)
    if n == 2:
        av = 1
    for i, (ro, pe) in enumerate(cols):
        x = 84 + i * 80 + 0 - 0 * av
        ox = -330 * (1 - smooth(av))
        x = x + ox
        if x < 48:
            continue
        s = math.sin(t * 9 + i * 1.2) if n == 1 or n == 2 else 0
        y = 324
        for d in (-1, 1):
            tp.line([(x, y - 42), (x + d * (4 + 13 * abs(s)), y - 4)], 11, B)
            tp.line([(x, y - 42), (x + d * (4 + 13 * abs(s)), y - 5)], 7, ro)
        tp.poly([(x - 15, y - 88), (x + 15, y - 88), (x + 16, y - 36), (x - 16, y - 36)], fill=ro, outline=B, w=4)
        tp.line([(x, y - 80), (x + 16 * s, y - 46)], 8, B)
        tp.line([(x, y - 80), (x + 16 * s, y - 47)], 5, P.lerp3(ro, B, 0.15))
        tp.circle(x, y - 102, 15, fill=(240, 202, 170), outline=B, w=3)
        tp.poly(P.suave([(x - 17, y - 94), (x - 17, y - 110), (x, y - 120), (x + 17, y - 110), (x + 17, y - 94), (x + 9, y - 107), (x - 9, y - 107)]), fill=pe)
    # el policía frena
    if n == 0:
        P.monigote(tp, 330, 336, 0.95, (36, 48, 92), pelo=(36, 48, 92), brazos=(150 + 6 * math.sin(t * 5), 20), pant=(30, 36, 66))
        tp.poly(P.suave([(311, 238), (314, 218), (330, 208), (346, 218), (349, 238)]), fill=(36, 48, 92), outline=B, w=3)
        tp.circle(330, 226, 5, fill=(250, 210, 90))
        g = P.giro(140, 262, 1, 0)
        tp.line([g(-22, 60), g(-8, -30)], 6, (200, 140, 70))
        tp.line([g(22, 60), g(8, -30)], 6, (200, 140, 70))
        for q in range(4):
            tp.line([g(-20 + q * 3, 46 - q * 20), g(20 - q * 3, 46 - q * 20)], 5, (200, 140, 70))
    if n == 2:
        fl = (t * 1.7) % 1
        k = min(6, 1 + int((t - (TT["seis"] if TT else 3.2)) * 1.7)) if TT else 1 + int(t * 1.7) % 6
        if fl < 0.16 and k < 7:
            P.rayos(tp, 240, 128, 26, 60, 12, WHITE, t, 8)
        tp.rect(186, 98, 294, 156, fill=(40, 44, 60), outline=B, w=4, r=9)
        tp.text(240, 127, "%d / 6" % k, "arialblack", 33, (255, 220, 100))
""",size=65,sfx="chime",tit="Esta senda peatonal es monumento histórico 🚶🎸",alts=("La foto más copiada de la música","Los Beatles y la senda que no se puede tocar"),
 desc="El 8 de agosto de 1969, Iain Macmillan sacó seis fotos de los Beatles cruzando Abbey Road, en unos diez minutos. En diciembre de 2010, el gobierno británico protegió esa senda peatonal por su valor cultural.",q="¿Te sacarías la foto ahí?",tags="#thebeatles #abbeyroad #londres #musica #curiosidadesdeguitarra",tt={"cruza":"cruzaron","seis":"seis fotos"})

v(498,"La canción argentina que escuchó el Papa","naranja","pop",
 "¡Esta canción argentina la escuchó el Papa! Color esperanza salió en dos mil uno, en plena crisis. Diego Torres la hizo con Coti y Cachorro López. Dos años después la cantó en Madrid, frente a Juan Pablo Segundo y cientos de miles de jóvenes. ¡Todos cantando! ¿A vos cuándo te levantó?",
 ["ESTA CANCIÓN","ARGENTINA LA","ESCUCHÓ EL PAPA"],"Color","argentina","¡TODOS!",
 [(None,103),("crisis",147),("Madrid",103)],[(None,"señala"),("argentina","susto"),("Color","explica"),("Diego","explica"),("todos","festeja"),("levanto","señala")],
 [("Color","Diego","COLOR ESPERANZA,","AÑO 2001"),("Diego","Dos años","DIEGO TORRES, COTI Y","CACHORRO LÓPEZ"),("Dos años","vos","MADRID,","3 DE MAYO DE 2003")],
 ("vos","¿Cuándo te","levantó a vos?"),"izq","fundido","luces","""
    c = P.paso(t, TT, "x", dur=1.4)
    B = (48, 34, 30)
    P.tit(tp, w, "DEL GRIS AL COLOR", P.lerp3((150, 150, 156), AC, c), m=40)
    G = lambda col: P.lerp3((lambda v_: (v_, v_, v_ + 4))(int(0.3 * col[0] + 0.55 * col[1] + 0.12 * col[2])), col, c)
    tp.rect(34, 82, 446, 360, fill=G((255, 196, 120)))
    for i, col in enumerate(((236, 90, 80), (250, 170, 60), (250, 220, 90), (110, 200, 120), (90, 170, 230), (160, 110, 210))):
        r = 196 - i * 17
        tp.arc(240, 292, r * (0.55 + 0.45 * smooth(c)), 180, 360, 18, G(col))
    tp.rect(34, 288, 446, 360, fill=G((120, 90, 130)))
    tp.rect(96, 268, 384, 300, fill=G((150, 96, 60)), outline=B, w=4)
    # cantante
    P.monigote(tp, 196, 272, 1.0, G((70, 110, 180)), pelo=(40, 28, 24), piel=(236, 190, 156), brazos=(140 + 16 * math.sin(t * 4) * c, 62), boca=0.5 + 0.5 * abs(math.sin(t * 7)), pant=G((60, 60, 80)))
    tp.line([(221, 214), (212, 196)], 8, B)
    tp.circle(210, 192, 7, fill=(90, 94, 110), outline=B, w=2)
    # el Papa, sentado y de blanco
    x, y = 318, 268
    tp.rect(x - 32, y - 92, x + 32, y, fill=G((170, 60, 50)), outline=B, w=4, r=10)
    tp.poly(P.suave([(x - 20, y - 58), (x + 20, y - 58), (x + 30, y - 4), (x - 30, y - 4)]), fill=(250, 250, 248), outline=B, w=4)
    tp.circle(x, y - 72, 16, fill=(240, 206, 180), outline=B, w=3)
    tp.poly(P.suave([(x - 15, y - 78), (x - 8, y - 90), (x + 8, y - 90), (x + 15, y - 78)]), fill=(250, 250, 248), outline=B, w=3)
    for s in (-1, 1):
        tp.arc(x + s * 6, y - 71, 4, 200, 340, 2, B)
    tp.arc(x, y - 70, 7, 30, 150, 3, B)
    tp.line([(x, y - 48), (x, y - 26)], 4, G((220, 180, 70)))
    tp.line([(x - 7, y - 40), (x + 7, y - 40)], 4, G((220, 180, 70)))
    # la gente con banderas
    for i in range(10):
        px = 56 + i * 41
        py = 352 + 5 * (i % 2)
        a = 34 + 12 * math.sin(t * 4 + i * 0.8)
        col = G(((236, 90, 80), (90, 170, 230), (250, 220, 90), (110, 200, 120), (250, 250, 250))[i % 5])
        ox = 10 * math.sin(t * 4 + i * 0.8)
        tp.line([(px + 8, py - 8), (px + 14 + ox * 0.5, py - 20 - a)], 4, B)
        tp.poly([(px + 14 + ox * 0.5, py - 20 - a), (px + 42 + ox * 0.5, py - 14 - a + 4 * math.sin(t * 8 + i)), (px + 13 + ox * 0.5, py - 2 - a)], fill=col, outline=B, w=2) if px < 400 else None
        tp.circle(px, py - 14, 12, fill=(44, 34, 46))
        tp.rect(px - 16, py - 4, px + 16, 360, fill=(44, 34, 46), r=6)
    P.notas(tp, t, 60, 140, 240, 110, 3, G((230, 70, 70)), 0.8)
""",size=66,sfx="magia",tit="La canción argentina que escuchó el Papa 🎶🇦🇷",alts=("De la crisis a cantarle al Papa","Color esperanza y un millón de voces"),
 desc="«Color esperanza», de Coti Sorokin, Cachorro López y Diego Torres, salió en 2001. El 3 de mayo de 2003, Diego Torres la cantó en el aeródromo de Cuatro Vientos, en Madrid, ante Juan Pablo II y una multitud de jóvenes.",q="¿En qué momento te levantó a vos?",tags="#coloresperanza #diegotorres #juanpabloii #musicaargentina #curiosidadesdeguitarra",tt={"x":"canto en Madrid"})

v(499,"El recital a 303 metros bajo el mar","cian","folk",
 "¡Este recital fue a trescientos tres metros bajo el mar! Katie Melua cantó adentro de una plataforma de gas, en Noruega. Las patas son huecas y llegan hasta el fondo: bajaron por una, en un ascensor. ¡Tarda como nueve minutos! Antes, todos hicieron un curso de supervivencia. ¿Bajarías a tocar ahí?",
 ["UN RECITAL A","303 METROS","BAJO EL MAR"],"Katie","trescientos","¡GLUP!",
 [(None,127),("plataforma",100),("ascensor",127)],[(None,"señala"),("trescientos","susto"),("Katie","explica"),("patas","explica"),("supervivencia","festeja"),("Bajarias","señala")],
 [("Katie","patas","KATIE MELUA,","NORUEGA, 2006"),("patas","Antes","UNA PATA HUECA","CON ASCENSOR"),("Antes","Bajarias","EL RECITAL MÁS","PROFUNDO DEL MUNDO")],
 ("Bajarias","¿Bajarías a","tocar ahí?"),"der","circulo","luces","""
    B = (8, 22, 40)
    if TT:
        u = min(1, max(0, (t - TT["baja"]) / 3.4))
    else:
        u = min(1, (t % 5) / 3.4)
    u = smooth(u)
    P.tit(tp, w, "%d METROS" % int(303 * u), AC, m=46)
    tp.rect(34, 82, 446, 360, fill=(30, 120, 170))
    tp.rect(34, 82, 446, 142, fill=(150, 214, 240))
    for i in range(5):
        tp.rect(34, 142 + i * 44, 446, 188 + i * 44 if i < 4 else 360, fill=P.lerp3((30, 130, 180), (10, 36, 74), i / 4))
    pts = [(34 + k * 10.3, 142 + 4 * math.sin(k * 0.8 + t * 3)) for k in range(41)]
    tp.line(pts, 5, (220, 244, 255))
    # plataforma
    for x in (196, 236, 276):
        tp.rect(x - 13, 138, x + 13, 344, fill=(170, 176, 186), outline=B, w=4)
    tp.rect(300, 138, 352, 344, fill=(200, 206, 214), outline=B, w=4)
    tp.rect(308, 146, 344, 344, fill=(26, 34, 54))
    tp.rect(174, 118, 366, 144, fill=(250, 190, 60), outline=B, w=4, r=4)
    tp.rect(190, 96, 238, 120, fill=(240, 240, 244), outline=B, w=3)
    tp.line([(268, 118), (300, 88), (332, 118)], 5, B)
    tp.line([(300, 88), (352, 92)], 5, B)
    tp.poly([(34, 344), (446, 344), (446, 360), (34, 360)], fill=(120, 104, 80))
    # el ascensor baja
    y = 150 + 146 * u
    tp.line([(326, 146), (326, y)], 3, (180, 190, 200))
    tp.rect(310, y, 342, y + 46, fill=(255, 226, 130), outline=B, w=4, r=3)
    tp.circle(326, y + 16, 7, fill=(240, 202, 170), outline=B, w=2)
    tp.rect(319, y + 23, 333, y + 42, fill=(210, 60, 90), outline=B, w=2, r=3)
    # regla de profundidad
    for i in range(4):
        yy = 142 + i * 66.7
        tp.line([(408, yy), (440, yy)], 3, WHITE)
        tp.text(386, yy + (8 if i == 0 else 0), str(i * 100), "arialblack", 17, WHITE)
    tp.poly([(402, y + 23), (416, y + 15), (416, y + 31)], fill=(255, 226, 130), outline=B, w=2)
    # peces
    for i, (yy, v_, col) in enumerate(((212, 26, (255, 160, 80)), (262, 20, (250, 220, 100)), (316, 32, (240, 120, 150)))):
        x = 50 + (t * v_ + i * 47) % 116
        c = 4 * math.sin(t * 10 + i)
        tp.poly([(x - 14, yy), (x - 27, yy - 9 + c), (x - 27, yy + 9 + c)], fill=col, outline=B, w=2)
        tp.ellipse(x - 17, yy - 9, x + 15, yy + 9, fill=col, outline=B, w=3)
        tp.circle(x + 7, yy - 2, 2.4, fill=B)
    for i in range(5):
        b = (t * 0.35 + i * 0.2) % 1
        tp.arc(60 + i * 26, 340 - 180 * b, 4 + 2 * (i % 2), 0, 360, 2, (190, 230, 250))
    if u > 0.98:
        for i in range(3):
            q = (t * 0.8 + i / 3) % 1
            P.nota(tp, 330 + 16 * math.sin(q * 7 + i), 300 - 120 * q, 0.62, (255, 226, 130))
""",size=68,sfx="boom",tit="Un recital a 303 metros bajo el mar 🌊🎤",alts=("El recital más profundo del mundo","Cantó adentro de la pata de una plataforma"),
 desc="En octubre de 2006, Katie Melua cantó en el fondo de una de las patas huecas de la plataforma Troll A, en Noruega, a 303 metros bajo el nivel del mar. Fue récord Guinness.",q="¿Bajarías a tocar ahí?",tags="#katiemelua #recordguinness #mar #recital #curiosidadesdeguitarra",tt={"baja":"bajaron"})

v(500,"La canción que llegó desde Marte","violeta","pop",
 "¡Esta canción se transmitió desde Marte! En dos mil doce, el robot Curiosity la mandó a la Tierra. La escribió Will I Am, con una orquesta de verdad. Ojo: en Marte no sonó nada, porque el robot no tiene parlantes. ¡Viajó como datos, millones de kilómetros! ¿Qué tema mandarías vos al espacio?",
 ["ESTA CANCIÓN","LLEGÓ DESDE","MARTE"],"Curiosity","Marte","¿HOLA, TIERRA?",
 [(None,125),("orquesta",87),("Viajo",78)],[(None,"señala"),("Marte","susto"),("Curiosity","explica"),("Ojo","explica"),("Viajo","festeja"),("mandarias","señala")],
 [("Curiosity","Ojo","EL ROBOT CURIOSITY,","AÑO 2012"),("Ojo","Viajo","SIN PARLANTES:","NO SONÓ ALLÁ"),("Viajo","mandarias","VIAJÓ COMO DATOS","HASTA LA TIERRA")],
 ("mandarias","¿Qué tema","mandarías vos?"),"izq","circulo","luces","""
    B = (14, 10, 30)
    k = P.paso(t, TT, "x", dur=0.4)
    tp.text(130, 46, "MARTE", "arialblack", 44, (255, 150, 100))
    tp.text(346, 46, "TIERRA", "arialblack", 44, (120, 200, 255))
    q = 5 * math.sin(t * 6)
    tp.line([(216 + q, 46), (240 + q, 46)], 7, WHITE)
    tp.poly([(238 + q, 34), (256 + q, 46), (238 + q, 58)], fill=WHITE)
    tp.rect(34, 82, 446, 360, fill=(20, 14, 46))
    for i in range(26):
        g = 0.5 + 0.5 * math.sin(t * 3 + i * 1.9)
        tp.circle(46 + (i * 97) % 392, 92 + (i * 61) % 200, 1.4 + 1.6 * g, fill=(230, 224, 255))
    # suelo de Marte
    tp.poly([(34 + k_ * 10.3, 292 + 8 * math.sin(k_ * 0.33) + 4 * math.sin(k_ * 0.9)) for k_ in range(41)] + [(446, 360), (34, 360)], fill=(206, 96, 56))
    for x, y, r in ((70, 336, 13), (300, 336, 17), (400, 326, 10)):
        tp.ellipse(x - r, y - r * 0.4, x + r, y + r * 0.4, fill=(160, 66, 40))
    # la Tierra
    ex, ey = 386, 138
    tp.circle(ex, ey, 42, fill=(70, 150, 230), outline=WHITE, w=3)
    d = 6 * math.sin(t * 0.8)
    tp.poly(P.suave([(ex - 24 + d, ey - 24), (ex - 2 + d, ey - 28), (ex + 4 + d, ey - 8), (ex - 10 + d, ey + 4), (ex - 24 + d, ey - 6)]), fill=(110, 200, 120))
    tp.poly(P.suave([(ex + 4 + d, ey + 6), (ex + 22 + d, ey + 2), (ex + 20 + d, ey + 20), (ex + 8 + d, ey + 28)]), fill=(110, 200, 120))
    # el robot
    x, y = 136 + 6 * math.sin(t * 1.2), 304
    for i in range(3):
        wx = x - 44 + i * 44
        tp.circle(wx, y + 12, 15, fill=(60, 60, 76), outline=B, w=4)
        for q in range(4):
            a = t * 2 + q * 1.57
            tp.line([(wx, y + 12), (wx + 11 * math.cos(a), y + 12 + 11 * math.sin(a))], 3, (180, 186, 200))
    tp.line([(x - 48, y - 6), (x + 46, y - 6)], 6, (180, 186, 200))
    tp.rect(x - 46, y - 44, x + 40, y - 12, fill=(236, 238, 244), outline=B, w=4, r=5)
    tp.rect(x - 38, y - 37, x - 8, y - 20, fill=(200, 160, 70), outline=B, w=2)
    tp.line([(x + 24, y - 44), (x + 24, y - 88)], 8, B)
    tp.line([(x + 24, y - 44), (x + 24, y - 88)], 4, (200, 206, 216))
    tp.rect(x + 4, y - 112, x + 48, y - 84, fill=(236, 238, 244), outline=B, w=4, r=6)
    tp.circle(x + 36, y - 98, 8, fill=(80, 190, 240), outline=B, w=3)
    tp.circle(x + 17, y - 98, 4, fill=(80, 90, 110))
    # antena
    a = P.giro(x - 26, y - 60, 1, 34)
    tp.line([(x - 28, y - 44), a(0, 0)], 5, (200, 206, 216))
    tp.poly(P.suave([a(-22, -10), a(0, 4), a(22, -10), a(14, -4), a(-14, -4)]), fill=(236, 238, 244), outline=B, w=3)
    # la canción viaja como unos y ceros
    p0, p1, p2 = (x - 10, y - 88), (230, 70), (ex - 46, ey + 6)
    for i in range(11):
        u = (t * 0.32 + i / 11) % 1
        px = (1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * p1[0] + u * u * p2[0]
        py = (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * p1[1] + u * u * p2[1]
        if i % 4 == 0 and u > 0.86:
            P.nota(tp, px, py, 0.55, COLOR)
        else:
            tp.text(px, py, "01"[(i * 7 // 3) % 2], "arialblack", 21, COLOR if i % 2 else WHITE)
    if TT and k > 0.5 and t < TT["x"] + 3.2:
        q = P.giro(256, 270, 1, 0)
        tp.poly([q(-26, -12), q(-12, -12), q(4, -26), q(4, 26), q(-12, 12), q(-26, 12)], fill=(200, 200, 216), outline=B, w=4)
        tp.line([q(-34, -32), q(24, 30)], 9, B)
        tp.line([q(-34, -32), q(24, 30)], 5, (250, 90, 100))
""",size=70,sfx="buzz",tit="Esta canción llegó desde Marte 🔴🎶",alts=("El primer tema transmitido desde otro planeta","Un robot mandó una canción desde Marte"),
 desc="El 28 de agosto de 2012, el robot Curiosity de la NASA transmitió desde Marte «Reach for the Stars», de will.i.am: la primera canción enviada a la Tierra desde otro planeta.",q="¿Qué tema mandarías vos al espacio?",tags="#marte #nasa #curiosity #musica #curiosidadesdeguitarra",tt={"x":"no tiene parlantes"})

v(501,"El músico que tocó una bicicleta","turquesa","rock",
 "¡Este músico tocó una bicicleta en la tele! Tenía veintidós años y no lo conocía nadie: era Frank Zappa. Les pegaba a los rayos con palillos, los frotaba con un arco, ¡y soplaba el manubrio! El público se reía. Después fue una leyenda de la guitarra. ¿Qué cosa rara tocarías vos?",
 ["TOCÓ UNA","BICICLETA","EN LA TELE"],"Zappa","bicicleta","¡RING RING!",
 [(None,91),("rayos",96),("leyenda",87)],[(None,"señala"),("bicicleta","susto"),("Zappa","explica"),("rayos","explica"),("leyenda","festeja"),("tocarias","señala")],
 [("Zappa","pegaba","FRANK ZAPPA,","1963, A LOS 22 AÑOS"),("pegaba","Despues","RAYOS, ARCO Y","MANUBRIO"),("Despues","tocarias","DESPUÉS, LEYENDA","DE LA GUITARRA")],
 ("tocarias","¿Qué cosa rara","tocarías vos?"),"der","persiana","notas","""
    k = P.fase(t, TT, ("pega", "frota", "sopla"), 1.5)
    B = (24, 46, 52)
    P.tit(tp, w, ("SOLO DE BICICLETA", "CON PALILLOS", "CON ARCO", "¡SOPLANDO!")[k], AC, m=36)
    A, C = (136, 278), (350, 278)
    R = 66
    for j, (x, y) in enumerate((A, C)):
        tp.circle(x, y, R, fill=(236, 246, 246), outline=B, w=9)
        giro_ = t * (1.6 if k == 0 else 0.4)
        for q in range(12):
            a = giro_ + q * math.pi / 6
            v_ = 0
            if j == 0 and k in (1, 2) and q in (2, 3, 4):
                v_ = 3.4 * math.sin(t * 50 + q)
            mx, my = x + R * 0.5 * math.cos(a) - v_ * math.sin(a), y + R * 0.5 * math.sin(a) + v_ * math.cos(a)
            tp.line([(x, y), (mx, my), (x + (R - 5) * math.cos(a), y + (R - 5) * math.sin(a))], 2, (110, 140, 150))
        tp.circle(x, y, 9, fill=AC, outline=B, w=3)
    # cuadro
    S, H, Pd = (206, 178), (316, 172), (226, 284)
    for a, b in ((A, S), (S, Pd), (Pd, A), (S, H), (H, Pd), (H, C)):
        tp.line([a, b], 13, B)
        tp.line([a, b], 7, (236, 90, 70))
    tp.circle(*Pd, 17, fill=(200, 206, 212), outline=B, w=4)
    tp.line([S, (200, 158)], 8, B)
    tp.poly(P.suave([(172, 154), (204, 146), (232, 152), (222, 164), (188, 164)]), fill=(60, 50, 50), outline=B, w=3)
    tp.line([H, (310, 142), (346, 134)], 10, B)
    tp.line([(310, 142), (346, 134)], 6, (200, 206, 212))
    tp.rect(342, 125, 366, 141, fill=(60, 50, 50), outline=B, w=3, r=4)
    if k == 1:
        for s, d in ((0, 0), (1, 1.57)):
            g = abs(math.sin(t * 9 + d))
            px, py = A[0] - 30 + s * 40, A[1] - 26 - 26 * g
            tp.line([(px, py), (px - 34 + s * 30, py - 78)], 9, B)
            tp.line([(px, py), (px - 34 + s * 30, py - 78)], 6, (226, 180, 110))
            tp.circle(px, py, 6, fill=(226, 180, 110), outline=B, w=2)
            if g < 0.3:
                P.rayos(tp, px, py + 6, 12, 26, 8, (250, 180, 60), t, 4)
    elif k == 2:
        o = 34 * math.sin(t * 4)
        a, b = (A[0] - 96 + o * 0.6, A[1] - 76 + o * 0.5), (A[0] + 74 + o * 0.6, A[1] + 12 + o * 0.5)
        a = (max(44, a[0]), a[1])
        tp.line([a, b], 9, B)
        tp.line([a, b], 5, (170, 100, 50))
        tp.line([(a[0] + 2, a[1] + 10), (b[0] - 4, b[1] + 8)], 3, WHITE)
        P.onda(tp, 60, 210, 346, 9, t, AC, 4)
    elif k == 3:
        x, y = 408, 128
        tp.circle(x, y, 26, fill=(240, 202, 170), outline=B, w=4)
        tp.poly(P.suave([(x + 26, y + 6), (x + 28, y - 18), (x + 6, y - 32), (x - 20, y - 24), (x - 6, y - 16), (x + 14, y - 10)]), fill=(40, 30, 28), outline=B, w=3)
        tp.circle(x - 10, y - 4, 3.4, fill=B)
        tp.circle(x - 24, y + 8, 6 + 1.5 * math.sin(t * 12), fill=(210, 120, 110), outline=B, w=3)
        tp.poly([(x - 20, y + 0), (x - 8, y + 1), (x - 20, y + 3)], fill=(40, 30, 28))
        for q in range(4):
            u = (t * 1.1 + q / 4) % 1
            P.nota(tp, 300 - 150 * u, 134 - 26 * math.sin(u * 5 + q), 0.75, P.lerp3(AC, (190, 230, 230), u))
    if k in (0, 1):
        P.notas(tp, t, 250, 420, 200, 106, 4, AC, 0.8)
    if k == 2:
        P.notas(tp, t, 90, 180, 200, 106, 3, AC, 0.8)
""",size=72,sfx="chime",tit="Este músico tocó una bicicleta en la tele 🚲🎶",alts=("Frank Zappa y su solo de bicicleta","A los 22 años tocó una bicicleta en vivo"),
 desc="En 1963, Frank Zappa fue al programa de Steve Allen, en la televisión de Estados Unidos, a tocar una bicicleta con palillos y un arco, y soplando el manubrio. Tenía 22 años.",q="¿Qué cosa rara tocarías vos?",tags="#frankzappa #bicicleta #rock #television #curiosidadesdeguitarra",tt={"pega":"pegaba","frota":"frotaba","sopla":"soplaba"})

v(502,"El grito del rock que nació lavando platos","verde","rock",
 "¡El grito más famoso del rock nació lavando platos! Little Richard trabajaba en la cocina de una terminal. Para no contestarle mal al jefe, inventaba sonidos con la boca. Uno imitaba una batería, ¡y así empieza Tutti Frutti, de mil novecientos cincuenta y cinco! ¿Dónde se te ocurren a vos las ideas?",
 ["EL GRITO DEL","ROCK NACIÓ","LAVANDO PLATOS"],"Little","platos","¡AUUU!",
 [(None,102),("terminal",97),("Tutti",91)],[(None,"señala"),("platos","susto"),("Little","explica"),("jefe","explica"),("Tutti","festeja"),("ocurren","señala")],
 [("Little","Para no","LITTLE RICHARD,","LAVAPLATOS"),("Para no","Tutti","EN VEZ DE CONTESTAR,","INVENTABA SONIDOS"),("Tutti","ocurren","TUTTI FRUTTI,","1955")],
 ("ocurren","¿Dónde se te","ocurren las ideas?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("son", "tutti"), 2.2)
    B = (24, 46, 32)
    P.tit(tp, w, ("PLATOS Y MÁS PLATOS", "SONIDOS CON LA BOCA", "¡UN HIT!")[k], AC, m=34)
    tp.rect(28, 82, 452, 360, fill=(222, 240, 226))
    for i in range(9):
        for j in range(3):
            tp.rect(30 + i * 47, 84 + j * 46, 74 + i * 47, 127 + j * 46, fill=(240, 250, 242) if (i + j) % 2 else (206, 230, 212), r=3)
    # estante con ollas que saltan
    tp.rect(276, 176, 444, 188, fill=(170, 120, 70), outline=B, w=4)
    s = abs(math.sin(t * 9)) if k else 0
    for i, (x, r, h, col) in enumerate(((308, 24, 34, (206, 80, 60)), (362, 28, 42, (120, 130, 146)), (416, 22, 30, (230, 170, 60)))):
        dy = 9 * abs(math.sin(t * 9 + i * 1.1)) if k else 0
        tp.rect(x - r, 174 - h - dy, x + r, 174 - dy, fill=col, outline=B, w=4, r=6)
        tp.line([(x + r, 170 - h - dy + 8), (x + r + 9, 170 - h - dy + 8)], 6, B)
        tp.rect(x - r - 3, 170 - h - dy * 2.2 - 4, x + r + 3, 178 - h - dy * 2.2 - 4, fill=P.lerp3(col, WHITE, 0.3), outline=B, w=3, r=3)
        tp.circle(x, 164 - h - dy * 2.2, 5, fill=B)
    # pileta
    tp.rect(40, 286, 440, 360, fill=(180, 190, 200), outline=B, w=5, r=8)
    tp.rect(60, 296, 284, 344, fill=(130, 200, 230), outline=B, w=4, r=8)
    for i in range(9):
        tp.circle(74 + i * 25, 296 + 4 * math.sin(t * 3 + i), 14 + 3 * (i % 2), fill=WHITE, outline=(190, 220, 235), w=2)
    # platos apilados
    n = 7 if k == 0 else 7
    for i in range(n):
        x = 366 + 3 * math.sin(i * 1.7 + (t * 3 if k else 0))
        tp.ellipse(x - 46, 284 - i * 11, x + 46, 300 - i * 11, fill=(250, 250, 252), outline=B, w=3)
    # Little Richard
    bo = 0.15 if k == 0 else 0.5 + 0.5 * abs(math.sin(t * 9))
    x, y = 168, 296
    tp.poly([(x - 36, y), (x - 30, y - 76), (x + 30, y - 76), (x + 36, y)], fill=(250, 250, 250), outline=B, w=4)
    tp.poly([(x - 20, y), (x - 16, y - 52), (x + 16, y - 52), (x + 20, y)], fill=(90, 170, 110), outline=B, w=3)
    mo = 12 * math.sin(t * 7)
    for d in (-1, 1):
        tp.line([(x + d * 30, y - 68), (x + d * 48, y - 32), (x + d * 26 + mo, y - 6)], 13, B)
        tp.line([(x + d * 30, y - 68), (x + d * 48, y - 32), (x + d * 26 + mo, y - 6)], 8, (150, 98, 66))
    tp.ellipse(x - 34 + mo, y - 26, x + 34 + mo, y + 8, fill=(250, 250, 252), outline=B, w=4)
    tp.ellipse(x - 18 + mo, y - 18, x + 18 + mo, y, fill=(228, 236, 240))
    tp.circle(x, y - 104, 30, fill=(150, 98, 66), outline=B, w=4)
    tp.poly(P.suave([(x - 31, y - 100), (x - 36, y - 134), (x - 14, y - 160), (x + 18, y - 160), (x + 37, y - 134), (x + 31, y - 100), (x + 22, y - 122), (x - 22, y - 122)]), fill=(28, 22, 26), outline=B, w=3)
    for d in (-1, 1):
        tp.circle(x + d * 11, y - 106, 3.6, fill=B)
        tp.line([(x + d * 5, y - 117), (x + d * 17, y - 119 - 3 * bo)], 4, B)
    tp.line([(x - 11, y - 95), (x + 11, y - 95)], 3, B)
    tp.ellipse(x - 9, y - 91, x + 9, y - 89 + 15 * bo, fill=(120, 30, 40), outline=B, w=3)
    if k:
        P.notas(tp, t, 60, 118, 270, 100, 4, AC, 0.9)
        P.rayos(tp, x, y - 104, 48, 58, 12, (250, 180, 60), t, 5)
""",size=68,sfx="boom",tit="El grito del rock que nació lavando platos 🍽️🎹",alts=("Little Richard inventó un hit en la cocina","De la pileta de la cocina al rock and roll"),
 desc="Little Richard contó que lavaba platos en la terminal de micros de Macon, en Georgia, y que ahí nació el grito de «Tutti Frutti», su primer éxito, grabado en 1955.",q="¿Dónde se te ocurren a vos las ideas?",tags="#littlerichard #tuttifrutti #rockandroll #historia #curiosidadesdeguitarra",tt={"son":"inventaba","tutti":"Tutti"})

v(503,"La mano que abarcaba doce teclas","lacre","vals",
 "¡Este pianista llegaba a doce teclas blancas con una sola mano! Era Serguéi Rajmáninov. Vos, con suerte, llegás a ocho o nueve. Por eso sus acordes son gigantes. ¿Y si tenés la mano chica? Tocá las notas de a una, bien rápido: se llama arpegiar. ¡En la guitarra también sirve! ¿Hasta dónde llega tu mano?",
 ["UNA SOLA MANO","ABARCABA","12 TECLAS"],"Serguei","doce","¡DOCE!",
 [(None,90),("acordes",91),("guitarra",88)],[(None,"señala"),("doce","susto"),("Serguei","explica"),("chica","explica"),("sirve","festeja"),("llega tu","señala")],
 [("Serguei","chica","RAJMÁNINOV:","12 TECLAS BLANCAS"),("chica","guitarra","¿MANO CHICA?","ARPEGIÁ"),("guitarra","Hasta","EN LA GUITARRA","TAMBIÉN SIRVE")],
 ("Hasta","¿Hasta dónde","llega tu mano?"),"der","fundido","hojas","""
    k = P.fase(t, TT, ("vos", "arp"), 2.2)
    B = (52, 26, 22)
    P.tit(tp, w, ("ÉL: 12 TECLAS", "VOS: 8 O 9", "UNA POR UNA")[k], (150, 40, 30), m=42)
    tp.rect(40, 82, 440, 360, fill=(250, 238, 214))
    n = 14
    x0, x1, y0, y1 = 48, 432, 226, 352
    a_ = (x1 - x0) / n
    if TT:
        e = P.paso(t, TT, "vos", dur=0.6)
    else:
        e = 0.0 if k == 0 else 1.0
    fin = 11 - 3 * smooth(e)
    acorde = (0, 4, 7, 9, 11) if k == 0 else (0, 2, 4, 6, 8)
    act = acorde if k < 2 else (acorde[int(t * 7) % 5],)
    for i in range(n):
        on = (i - 1) in act
        tp.rect(x0 + i * a_, y0, x0 + (i + 1) * a_ - 2, y1 + 0, fill=(250, 190, 90) if on else (255, 255, 252), outline=B, w=3, r=4)
    for i in range(n - 1):
        if i % 7 in (0, 1, 3, 4, 5):
            xx = x0 + (i + 1) * a_ - 1
            tp.rect(xx - 8, y0, xx + 8, y0 + 74, fill=(40, 28, 30), r=3)
    # la mano: palma y cinco dedos abiertos
    izq = x0 + 1.5 * a_
    der = izq + fin * a_
    cx = (izq + der) / 2
    py = 142
    ab = (der - izq) / 2
    P_ = [(izq, 258)] + [(izq + (der - izq) * u_, 246 - 8 * math.sin(math.pi * u_)) for u_ in (0.3, 0.52, 0.75)] + [(der, 258)]
    bas = [(cx - 40, py + 26), (cx - 26, py + 34), (cx - 4, py + 38), (cx + 18, py + 34), (cx + 38, py + 24)]
    piel = (240, 202, 166)
    tp.rect(cx - 30, 84, cx + 30, py + 10, fill=(60, 60, 84), outline=B, w=5)
    tp.rect(cx - 34, 106, cx + 34, 122, fill=(250, 250, 250), outline=B, w=4, r=4)
    for c_, g_ in ((B, 27), (piel, 19)):
        for i in range(5):
            up = 0
            if k == 2 and i != int(t * 7) % 5:
                up = -14
            q = P_[i]
            mx = (bas[i][0] + q[0]) / 2 + (-12 if i == 0 else 12 if i == 4 else 0)
            my = (bas[i][1] + q[1]) / 2 - 14
            tp.line([bas[i], (mx, my + up * 0.5), (q[0], q[1] + up)], g_, c_)
            tp.circle(q[0], q[1] + up, g_ / 2, fill=c_)
        tp.poly(P.suave([(cx - 46, py - 6), (cx + 46, py - 6), (cx + 48, py + 34), (cx, py + 48), (cx - 48, py + 34)]), fill=c_) if c_ == piel else tp.poly(P.suave([(cx - 50, py - 10), (cx + 50, py - 10), (cx + 52, py + 37), (cx, py + 53), (cx - 52, py + 37)]), fill=c_)
    # medida
    tp.line([(izq, 330), (der, 330)], 5, (190, 50, 40))
    for q, s in ((izq, 1), (der, -1)):
        tp.poly([(q - s * 2, 330), (q + s * 13, 322), (q + s * 13, 338)], fill=(190, 50, 40))
    tp.rect(cx - 25, 314, cx + 25, 346, fill=(190, 50, 40), outline=B, w=3, r=7)
    tp.text(cx, 330, str(int(round(fin)) + 1), "arialblack", 25, WHITE)
    if k == 2:
        P.notas(tp, t, 60, 130, 210, 100, 3, (190, 50, 40), 0.8)
        P.notas(tp, t + 0.5, 340, 420, 210, 100, 3, (190, 50, 40), 0.8)
""",size=66,sfx="chime",tit="Una sola mano, doce teclas 🖐️🎹",alts=("La mano más grande del piano","¿Mano chica? Este truco lo arregla"),
 desc="Se cuenta que Serguéi Rajmáninov podía abarcar una duodécima, o sea doce teclas blancas, con una mano. Si tu mano no llega, arpegiá: tocá las notas del acorde una atrás de la otra.",q="¿Hasta dónde llega tu mano?",tags="#rachmaninoff #piano #manos #acordes #curiosidadesdeguitarra",tt={"vos":"Vos","arp":"Toca las"})
