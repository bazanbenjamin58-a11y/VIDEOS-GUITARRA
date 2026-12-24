v(596,"El rey de siete años","oro","epica",
 "¡Las trompetas anunciaron a un rey de siete años! A Joás lo tenían escondido en el templo desde bebé, porque su abuela Atalía se había quedado con el trono. Un día le pusieron la corona: sonaron las trompetas, y los cantores dirigían la fiesta. Atalía oyó el ruido, entró y gritó: ¡traición! Segunda de Crónicas, veintitrés. ¿La conocías?",
 ["UN REY DE","7 AÑOS, A PURA","TROMPETA"],"Joas","siete","¿¡SIETE AÑOS!?",
 [(None,153),("corona",164),("Cronicas",107)],[(None,"señala"),("siete","susto"),("Joas","explica"),("cantores","festeja"),("traicion","susto"),("La conocias","señala")],
 [("Joas","corona","JOÁS, ESCONDIDO","DESDE BEBÉ"),("corona","Atalia oyo","TROMPETAS Y","CANTORES"),("Atalia oyo","La conocias","«¡TRAICIÓN!»","2 CRÓNICAS 23")],
 ("La conocias","¿Conocías","esta historia?"),"izq","persiana","luces","""
    k = P.fase(t, TT, ("c", "a"), 2.3)
    B = (40, 28, 12)
    P.tit(tp, w, ("6 AÑOS ESCONDIDO", "¡VIVA EL REY!", "«¡TRAICIÓN!»")[k], AC, m=44)
    s = math.sin(t * 3)
    tp.rect(34, 82, 446, 360, fill=(120, 96, 70) if k == 0 else (240, 206, 140))
    tp.rect(34, 326, 446, 360, fill=(176, 140, 92) if k == 0 else (206, 160, 100), outline=B, w=4)
    for x in ((84, 396) if k else (96, 240, 384)):
        tp.rect(x - 26, 82, x + 26, 326, fill=(206, 172, 120) if k == 0 else (250, 230, 180), outline=B, w=5)
        tp.rect(x - 36, 82, x + 36, 104, fill=(224, 176, 84), outline=B, w=4)
        tp.rect(x - 36, 308, x + 36, 328, fill=(224, 176, 84), outline=B, w=4)
        for d in (-10, 10):
            tp.line([(x + d, 108), (x + d, 304)], 3, (176, 140, 92))
    if k == 0:
        o = 12 * max(0, math.sin(t * 2))
        P.monigote(tp, 292 + o, 350, 0.86, (230, 200, 120), pelo=(70, 44, 30), brazos=(70, 20), boca=0.2, borde=B)
        tp.rect(214, 104, 266, 308, fill=(206, 172, 120), outline=B, w=5)
        for d in (-10, 10):
            tp.line([(240 + d, 108), (240 + d, 304)], 3, (176, 140, 92))
        tp.rect(204, 308, 276, 328, fill=(224, 176, 84), outline=B, w=4)
        P.figura(tp, 166, 350, 0.94, (90, 110, 150), pelo=(60, 40, 30), brazos=(24, 60), codos=(20, 100), boca=0.1, falda="larga", panio=(230, 224, 210), faja=(214, 180, 110), borde=B)
        tp.text(326, 206, "SHHH…", "arialblack", 24, AC)
    else:
        P.monigote(tp, 240, 330, 1.12, (150, 50, 90), pelo=(70, 44, 30), brazos=(130, 130) if k == 1 else (30, 30), boca=0.9 if k == 1 else -0.4, borde=B)
        yc = 330 - 158 * 1.12 * 0.93
        tp.poly([(214, yc + 10), (208, yc - 22), (226, yc - 6), (240, yc - 28), (254, yc - 6), (272, yc - 22), (266, yc + 10)], fill=(255, 214, 70), outline=B, w=4)
        if k == 1:
            for d in (-1, 1):
                x = 240 + d * 122
                P.figura(tp, x, 352, 0.86, (60, 90, 150), pelo=(60, 40, 30), brazos=(-145, 176) if d < 0 else (176, -145), codos=(0, 0), falda="larga", largo=False, faja=(230, 190, 90), borde=B)
                P.trompeta(tp, x - d * 32, 352 - 156 * 0.86 - 58, 0.55, (255, 206, 70), B, ang=-62 if d < 0 else 242)
            P.notas(tp, t, 190, 290, 128, 180, 3, (190, 60, 50), 0.8)
        else:
            P.figura(tp, 386 + 4 * s, 356, 1.0, (130, 40, 90), pelo=(120, 116, 122), brazos=(112, 150 + 8 * s), codos=(24, 10), boca=0.95, falda="larga", panio=(90, 30, 70), corona=(255, 214, 70), faja=(255, 214, 70), borde=B)
            for i in range(3):
                tp.line([(300 - i * 5, 176 + i * 26), (276 - i * 12, 172 + i * 30)], 6, (200, 50, 40))
            P.figura(tp, 110, 354, 0.84, (60, 90, 150), pelo=(60, 40, 30), brazos=(30, 50), codos=(20, 40), boca=-0.3, falda="larga", largo=False, faja=(230, 190, 90), borde=B)
""",size=76,sfx="boom",tit="Un rey de 7 años, a pura trompeta 👑🎺",alts=("Estuvo escondido en el templo desde bebé","La coronación con música que terminó en «¡Traición!»"),
 desc="2 Crónicas 23: a Joás lo escondieron seis años en el templo para salvarlo de su abuela Atalía. A los siete lo coronaron, con trompetas y con los cantores dirigiendo la alabanza con sus instrumentos. Atalía entró al oír el ruido y gritó: «¡Traición! ¡Traición!».",q="¿Conocías esta historia?",tags="#biblia #2cronicas #musicaenlabiblia #trompetas #curiosidadesdeguitarra",tt={"c":"corona","a":"atalia oyo"})

v(597,"La playlist para viajar de la Biblia","turquesa","folk",
 "¡La Biblia trae una lista de canciones para viajar! Son quince salmos seguidos, del ciento veinte al ciento treinta y cuatro. Arriba dicen: cántico gradual, o sea, de las subidas. Según la tradición, los cantaban los peregrinos mientras subían a Jerusalén. Uno arranca así: alzaré mis ojos a los montes. ¿Qué suena en tus viajes?",
 ["LA PLAYLIST","DE VIAJE DE","LA BIBLIA"],"quince","viajar","¿¡PLAYLIST!?",
 [(None,106),("peregrinos",164),("alzare",94)],[(None,"señala"),("viajar","susto"),("quince","explica"),("peregrinos","festeja"),("alzare","explica"),("Que suena","señala")],
 [("quince","tradicion","15 SALMOS:","DEL 120 AL 134"),("tradicion","Uno arranca","CANTABAN SUBIENDO","A JERUSALÉN"),("Uno arranca","Que suena","«ALZARÉ MIS OJOS","A LOS MONTES»")],
 ("Que suena","¿Qué suena en","tus viajes?"),"der","barrido","hojas","""
    k = P.fase(t, TT, ("p", "z"), 2.3)
    B = (20, 50, 56)
    P.tit(tp, w, ("15 CANCIONES", "¡PARA ARRIBA!", "SALMO 121")[k], AC, m=50)
    s = math.sin(t * 2)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(120, 200, 200))
        P.rayos(tp, 245, 222, 112, 134, 18, (170, 226, 222), t, 9)
        tp.rect(158, 90, 332, 356, fill=(40, 46, 60), outline=B, w=5, r=22)
        tp.rect(168, 104, 322, 342, fill=(250, 248, 240), r=8)
        tp.rect(168, 104, 322, 140, fill=(0, 150, 150), r=8)
        tp.text(245, 122, "PARA EL CAMINO", "arialblack", 13.5, WHITE)
        a = int(t * 2.2) % 15
        ini = max(0, min(10, a - 2))
        for i in range(5):
            n = ini + i
            y = 162 + i * 39
            es = n == a
            tp.rect(174, y - 16, 316, y + 16, fill=(255, 226, 140) if es else (232, 240, 238), r=6)
            if es:
                for j in range(3):
                    h = 5 + 8 * abs(math.sin(t * 8 + j))
                    tp.line([(184 + j * 7, y + 9), (184 + j * 7, y + 9 - h)], 4.5, (0, 130, 130))
            else:
                tp.poly([(184, y - 8), (184, y + 8), (197, y)], fill=(130, 160, 160))
            tp.text(258, y, "SALMO %d" % (120 + n), "arialblack", 16, B)
        for d in (-1, 1):
            tp.arc(245, 236, 118, 200 if d < 0 else 320, 220 if d < 0 else 340, 6, (0, 150, 150))
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 220, 160) if k == 1 else (180, 214, 240))
        if k == 1:
            tp.circle(120, 134, 34, fill=(255, 240, 200))
            tp.poly([(44, 330), (150, 290), (270, 224), (330, 176), (446, 176), (446, 360), (44, 360)], fill=(200, 160, 104), outline=B, w=4)
            tp.rect(338, 132, 446, 178, fill=(244, 216, 160), outline=B, w=4)
            for i in range(5):
                tp.rect(338 + i * 24, 120, 350 + i * 24, 134, fill=(244, 216, 160), outline=B, w=3)
            tp.rect(376, 100, 416, 134, fill=(250, 230, 184), outline=B, w=4)
            tp.poly([(370, 102), (396, 84), (422, 102)], fill=(224, 176, 84), outline=B, w=3)
            tp.rect(384, 148, 408, 178, fill=(110, 80, 60), outline=B, w=3)
            for i in range(9):
                u = i / 9
                x = 64 + 270 * u
                tp.line([(x, 352 - 150 * u ** 1.3), (x + 24, 350 - 150 * u ** 1.3)], 5, (170, 130, 80))
            for i in range(4):
                u = (i / 4 + t * 0.05) % 1
                x = 84 + 226 * u
                y = 340 - 128 * u ** 1.35 - 3 * abs(math.sin(t * 6 + i))
                e = 0.74 - 0.26 * u
                P.monigote(tp, x, y, e, ((70, 110, 170), (190, 90, 60), (110, 140, 80), (150, 90, 150))[i], pelo=((60, 40, 30), (40, 30, 30), (130, 90, 50), (80, 50, 40))[i], brazos=(40, 140), boca=0.9, borde=B)
            P.notas(tp, t * 0.5, 70, 300, 124, 220, 4, (0, 130, 130), 0.9)
        else:
            tp.poly([(44, 300), (120, 176), (176, 236), (262, 118), (330, 210), (386, 156), (446, 250), (446, 360), (44, 360)], fill=(130, 156, 176), outline=B, w=4)
            for x, y in ((120, 176), (262, 118), (386, 156)):
                tp.poly([(x, y), (x - 18, y + 28), (x - 6, y + 22), (x + 4, y + 32), (x + 18, y + 26)], fill=WHITE, outline=B, w=3)
            tp.poly([(44, 316), (240, 290), (446, 316), (446, 360), (44, 360)], fill=(150, 180, 110), outline=B, w=4)
            P.figura(tp, 160, 352, 0.92, (190, 90, 60), pelo=(60, 40, 30), brazos=(130 + 6 * s, 130 - 6 * s), codos=(14, 14), boca=0.8, falda="larga", largo=False, faja=(240, 210, 130), barba=(60, 40, 30), borde=B)
            tp.line([(236, 352), (220, 230)], 9, B)
            tp.line([(236, 352), (220, 230)], 4, (190, 130, 70))
            P.notas(tp, t * 0.5, 250, 420, 250, 340, 4, (20, 90, 110), 1.0)
""",size=74,sfx="magia",tit="La playlist de viaje de la Biblia 🎒🎶",alts=("15 salmos para cantar subiendo a Jerusalén","¿Por qué algunos salmos dicen «cántico gradual»?"),
 desc="Los Salmos 120 a 134 llevan el título «cántico gradual», o canción de las subidas. Según la tradición, los peregrinos los cantaban en el camino a Jerusalén para las fiestas. El 121 empieza: «Alzaré mis ojos a los montes; ¿de dónde vendrá mi socorro?».",q="¿Qué suena en tus viajes?",tags="#salmos #biblia #playlist #musicaenlabiblia #curiosidadesdeguitarra",tt={"p":"tradicion","z":"uno arranca"})

v(598,"La madera más rara terminó en arpas","naranja","vals",
 "¡La madera más rara del reino terminó en instrumentos! Los barcos se la trajeron a Salomón junto con oro y piedras preciosas. Él la usó para las barandas del templo, y también para hacer arpas y salterios para los cantores. Dice la Biblia que nunca se había visto una madera así. Primera de Reyes, diez. ¿De qué madera es tu guitarra?",
 ["LA MADERA","MÁS RARA","¡SE HIZO ARPAS!"],"barcos","rara","¡QUÉ MADERA!",
 [(None,153),("barcos",163),("arpas",80)],[(None,"señala"),("rara","susto"),("barcos","explica"),("arpas","festeja"),("Reyes","explica"),("tu guitarra","señala")],
 [("barcos","arpas","LLEGÓ EN BARCO,","CON ORO Y PIEDRAS"),("arpas","Dice","ARPAS PARA","LOS CANTORES"),("Dice","tu guitarra","1 REYES 10:12:","ERA SÁNDALO")],
 ("tu guitarra","¿Y la madera","de la tuya?"),"izq","circulo","hojas","""
    k = P.fase(t, TT, ("a", "d"), 2.3)
    B = (58, 32, 20)
    P.tit(tp, w, ("CARGA: SÁNDALO", "DEL TRONCO AL ARPA", "¡UNA SOLA VEZ!")[k], AC, m=44)
    s = math.sin(t * 2)
    MD, MC = (170, 80, 50), (224, 130, 84)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(170, 220, 236))
        tp.circle(388, 130, 30, fill=(255, 230, 130))
        y = 3 * s
        tp.line([(230, 270 + y), (230, 98 + y)], 13, B)
        tp.line([(230, 270 + y), (230, 98 + y)], 6, (180, 120, 70))
        tp.poly(P.suave([(140, 118 + y), (320, 118 + y), (336 + 6 * s, 170 + y), (322, 226 + y), (138, 226 + y), (150 + 6 * s, 170 + y)]), fill=(255, 244, 220), outline=B, w=5)
        for i in range(3):
            tp.line([(158 + i * 60, 124 + y), (158 + i * 60 + 6, 220 + y)], 8, (214, 90, 60))
        for i in range(3):
            tp.circle(122 + i * 25, 262 + y, 14, fill=MC, outline=B, w=4)
            tp.circle(122 + i * 25, 262 + y, 6, outline=MD, w=2.4)
        for i in range(2):
            tp.circle(134 + i * 25, 240 + y, 14, fill=MC, outline=B, w=4)
            tp.circle(134 + i * 25, 240 + y, 6, outline=MD, w=2.4)
        tp.rect(268, 240 + y, 334, 276 + y, fill=(150, 90, 50), outline=B, w=4, r=4)
        for i in range(5):
            tp.circle(277 + i * 12, 238 + y - 3 * (i % 2), 7, fill=((255, 210, 70), (90, 190, 220), (255, 210, 70), (230, 80, 100), (255, 210, 70))[i], outline=B, w=2.4)
        tp.poly([(70, 268 + y), (396, 268 + y), (414, 236 + y), (428, 240 + y), (380, 326 + y), (112, 326 + y), (60, 246 + y), (72, 240 + y)], fill=(176, 108, 62), outline=B, w=5)
        tp.line([(84, 292 + y), (398, 292 + y)], 3, (140, 80, 46))
        for j in range(2):
            pts = [(28 + i * 21.2, 318 + j * 18 + 5 * math.sin(i * 0.9 + t * 2.4 + j)) for i in range(21)]
            tp.poly(pts + [(452, 360), (28, 360)], fill=(80, 160, 200) if j == 0 else (60, 136, 184))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 220, 170))
        tp.rect(28, 326, 452, 360, fill=(200, 150, 100), outline=B, w=4)
        ma = P.figura(tp, 116, 350, 1.0, (80, 130, 140), pelo=(60, 40, 30), brazos=(24, 72 + 12 * math.sin(t * 6)), codos=(20, 30), boca=0.4, falda="larga", largo=False, faja=(230, 200, 130), barba=(60, 40, 30), borde=B)
        hx, hy = ma[1]
        tp.rect(200, 288, 434, 306, fill=(176, 116, 70), outline=B, w=4)
        for x in (222, 412):
            tp.line([(x, 306), (x, 340)], 11, B)
        P.lira(tp, 290, 262, 1.02, MC, B, ang=2 * s, t=t)
        z = P.giro(hx, hy, 1, 70)
        tp.line([z(0, 10), z(0, -16)], 12, B)
        tp.line([z(0, 10), z(0, -16)], 6, (190, 120, 60))
        tp.poly([z(-6, -16), z(6, -16), z(4, -40), z(-4, -40)], fill=(220, 226, 236), outline=B, w=3)
        for i in range(6):
            u = (t * 0.9 + i / 6) % 1
            x, y = 226 - 30 * u + 9 * i, 262 + 62 * u
            tp.arc(x, y, 7, 30 + i * 40, 280 + i * 40, 4, MD)
    else:
        tp.rect(28, 82, 452, 360, fill=(120, 60, 60))
        P.rayos(tp, 240, 224, 96, 126, 22, (170, 90, 70), t, 11)
        for i, (x, y, e) in enumerate(((112, 250, 0.7), (368, 250, 0.7), (240, 226, 1.06))):
            P.lira(tp, x, y + 3 * math.sin(t * 2 + i), e, MC, B, ang=(i - 0.5) * 8 if i < 2 else 0, t=t)
        tp.rect(66, 324, 414, 352, fill=(255, 236, 190), outline=B, w=4, r=5)
        tp.text(240, 338, "SÁNDALO DE OFIR", "arialblack", 18, (150, 60, 40))
""",size=74,sfx="chime",tit="La madera más rara del reino… ¡se hizo arpas! 🪵🎶",alts=("El luthier más exigente de la Biblia","Llegó en barco, con oro y piedras preciosas"),
 desc="1 Reyes 10:11-12 cuenta que la flota trajo de Ofir mucha madera de sándalo, además de oro y piedras preciosas. Con ella, Salomón mandó a hacer barandas para el templo, y arpas y salterios para los cantores. «Nunca vino semejante madera de sándalo, ni se ha visto hasta hoy».",q="¿De qué madera es tu guitarra?",tags="#biblia #salomon #luthier #arpa #curiosidadesdeguitarra",tt={"a":"arpas","d":"dice la biblia"})

v(599,"Lo recuerdan por cantar","azul","vals",
 "¡David venció a un gigante, y la Biblia lo despide por otra cosa! Fue pastor, soldado y rey. Pero en sus últimas palabras lo presentan así: el ungido de Dios, el dulce cantor de Israel. No dice el que volteó a Goliat, ni el gran conquistador. ¡Dice el que canta! Segunda de Samuel, veintitrés uno. ¿Y vos por qué querés que te recuerden?",
 ["VENCIÓ A UN","GIGANTE, PERO LO","RECUERDAN POR…"],"pastor","gigante","¡GOLIAT!",
 [(None,94),("ungido",164),("que canta",159)],[(None,"señala"),("gigante","susto"),("pastor","explica"),("ungido","explica"),("que canta","festeja"),("Y vos","señala")],
 [("pastor","ungido","PASTOR, SOLDADO","Y REY"),("ungido","No dice","«EL DULCE CANTOR","DE ISRAEL»"),("No dice","Y vos","2 SAMUEL 23:1:","EL QUE CANTA")],
 ("Y vos","¿Por qué querés","que te recuerden?"),"der","fundido","notas","""
    k = P.fase(t, TT, ("d", "n"), 2.3)
    B = (26, 34, 60)
    P.tit(tp, w, ("¿GUERRERO? ¿REY?", "«EL DULCE CANTOR»", "SU MEJOR TÍTULO")[k], AC, m=44)
    s = math.sin(t * 2)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(250, 220, 170))
        tp.poly([(28, 300), (160, 260), (300, 290), (452, 256), (452, 360), (28, 360)], fill=(206, 170, 110), outline=B, w=4)
        P.monigote(tp, 96, 346, 0.92, (190, 120, 70), pelo=(150, 80, 40), brazos=(20, 130 + 14 * s), boca=0.4, borde=B)
        a = t * 9
        hx, hy = 138, 236
        tp.line([(hx, hy), (hx + 34 * math.cos(a), hy + 18 * math.sin(a))], 4, B)
        tp.circle(hx + 34 * math.cos(a), hy + 18 * math.sin(a), 7, fill=(150, 156, 170), outline=B, w=2.6)
        P.figura(tp, 330, 352, 1.24, (120, 126, 146), pelo=(60, 40, 36), brazos=(40, 128 + 5 * s), codos=(20, 6), boca=-0.9, falda="corta", largo=False, pant=(150, 110, 80), barba=(60, 40, 36), faja=(190, 140, 70), borde=B)
        tp.poly([(296, 112), (298, 92), (330, 82), (362, 92), (364, 112)], fill=(214, 160, 80), outline=B, w=4)
        tp.line([(416, 350), (402, 96)], 11, B)
        tp.line([(416, 350), (402, 96)], 5, (170, 110, 60))
    else:
        tp.rect(28, 82, 452, 360, fill=(70, 80, 150) if k == 1 else (90, 60, 110))
        for i in range(14):
            tp.circle(40 + (i * 91) % 400, 92 + (i * 43) % 110, 2.4, fill=(255, 240, 200))
        P.rayos(tp, 170, 210, 98, 116, 18, (120, 130, 200) if k == 1 else (150, 110, 160), t, 9)
        tp.rect(28, 330, 452, 360, fill=(150, 110, 80), outline=B, w=4)
        P.figura(tp, 170, 350, 1.12, (150, 50, 80), pelo=(226, 224, 220), brazos=(30, 56), codos=(80, 60), boca=0.7, falda="larga", largo=False, faja=(255, 214, 90), barba=(226, 224, 220), corona=(255, 214, 90), borde=B)
        P.lira(tp, 214, 262, 0.66, (224, 160, 80), B, ang=10 + 2 * s, t=t)
        if k == 1:
            P.notas(tp, t, 280, 430, 128, 320, 6, (255, 226, 130), 1.0)
        else:
            for i, (tx, ok) in enumerate((("MATAGIGANTES", 0), ("GRAN REY", 0), ("EL QUE CANTA", 1))):
                y = 136 + i * 66
                tp.rect(286, y - 24, 446, y + 24, fill=(255, 236, 150) if ok else (226, 226, 236), outline=B, w=4, r=8)
                tp.text(366, y, tx, "arialblack", 16.5, B if ok else (120, 120, 140))
                if not ok:
                    tp.line([(296, y), (436, y)], 5, (210, 50, 60))
""",size=62,sfx="boom",tit="Venció a un gigante, y lo recuerdan por cantar 🎶👑",alts=("El dulce cantor de Israel","Pastor, soldado, rey… y músico"),
 desc="2 Samuel 23:1 presenta las últimas palabras de David así: «el ungido del Dios de Jacob, el dulce cantor de Israel». Ni el que venció a Goliat ni el gran conquistador: el que canta.",q="¿Y vos por qué querés que te recuerden?",tags="#david #biblia #musicaenlabiblia #salmos #curiosidadesdeguitarra",tt={"d":"dulce cantor","n":"no dice"})

v(600,"El manto que sonaba al caminar","violeta","vals",
 "¡El sumo sacerdote sonaba al caminar! En el borde del manto llevaba campanillas de oro: una campanilla, una granada, otra campanilla, otra granada, todo alrededor. Éxodo veintiocho dice que se tenía que oír cuando entraba al santuario, y cuando salía. ¿Y la soga atada al pie? ¡Eso no está en la Biblia! ¿Te lo habían contado?",
 ["ESTE MANTO","SONABA AL","CAMINAR"],"borde","sonaba","¡TILÍN TILÍN!",
 [(None,153),("Exodo",94),("soga",107)],[(None,"señala"),("sonaba","susto"),("borde","explica"),("Exodo","explica"),("no esta","festeja"),("Te lo habian","señala")],
 [("borde","Exodo","CAMPANILLAS","DE ORO"),("Exodo","soga","ÉXODO 28: SE OÍA","AL ENTRAR Y SALIR"),("soga","Te lo habian","¿LA SOGA EN EL PIE?","NO ESTÁ ESCRITA")],
 ("Te lo habian","¿Te lo habían","contado?"),"izq","persiana","luces","""
    k = P.fase(t, TT, ("g", "s"), 2.3)
    B = (28, 16, 44)
    P.tit(tp, w, ("TILÍN, TILÍN…", "ORO Y GRANADA", "ESTO NO ESTÁ")[k], AC, m=46)
    s = math.sin(t * 4)
    AZ, ORO = (60, 90, 190), (255, 210, 70)
    def camp(x, y, e, on=True):
        g = P.giro(x, y, e, 12 * math.sin(t * 7 + x * 0.05) if on else 0)
        tp.circle(*g(0, 22), 5 * e, fill=(190, 140, 40), outline=B, w=2.4 * e)
        tp.poly([g(-5, -14), g(5, -14), g(10, 6), g(16, 18), g(-16, 18), g(-10, 6)], fill=ORO, outline=B, w=3 * e)
    def gran(x, y, e, c):
        tp.circle(x, y + 4 * e, 14 * e, fill=c, outline=B, w=3 * e)
        tp.poly([(x - 7 * e, y - 8 * e), (x - 9 * e, y - 19 * e), (x - 2 * e, y - 13 * e), (x, y - 21 * e), (x + 2 * e, y - 13 * e), (x + 9 * e, y - 19 * e), (x + 7 * e, y - 8 * e)], fill=c, outline=B, w=2.4 * e)
    if k == 1:
        tp.rect(34, 82, 446, 360, fill=(110, 80, 130))
        pl = [34 + i * 41.2 for i in range(11)]
        tp.poly([(34, 82), (446, 82)] + [(x, 232 + 7 * math.sin(i * 1.6 + t * 2)) for i, x in list(enumerate(pl))[::-1]], fill=AZ, outline=B, w=5)
        for i in range(1, 10, 2):
            tp.line([(pl[i], 86), (pl[i] + 4 * s, 222)], 4, (44, 70, 160))
        tp.poly([(34, 206), (446, 206), (446, 226), (34, 226)], fill=ORO, outline=B, w=3)
        for i in range(6):
            x = 68 + i * 70
            if i % 2 == 0:
                tp.line([(x, 230), (x, 262)], 5, ORO)
                camp(x, 284, 1.5)
            else:
                tp.line([(x, 230), (x, 256)], 5, ORO)
                gran(x, 286, 1.6, ((200, 40, 70), (150, 60, 190), (70, 110, 220))[i // 2])
        return
    tp.rect(34, 82, 446, 360, fill=(120, 84, 110) if k == 0 else (96, 80, 120))
    for x in (74, 406):
        tp.rect(x - 24, 82, x + 24, 330, fill=(206, 170, 120), outline=B, w=4)
    tp.rect(34, 328, 446, 360, fill=(190, 150, 100), outline=B, w=4)
    x0 = 240 + (14 * math.sin(t * 1.4) if k == 0 else -40)
    P.figura(tp, x0, 350, 1.2, AZ, pelo=(236, 232, 226), brazos=(34 + 4 * s, 34 - 4 * s), codos=(30, 30), boca=0.3, falda="larga", largo=False, faja=ORO, barba=(236, 232, 226), borde=B)
    y = 350 - 205 * 1.2
    tp.poly([(x0 - 36, y + 26), (x0 - 40, y + 2), (x0 - 20, y - 10), (x0 + 20, y - 10), (x0 + 40, y + 2), (x0 + 36, y + 26)], fill=(250, 246, 236), outline=B, w=4)
    tp.rect(x0 - 24, y + 14, x0 + 24, y + 26, fill=ORO, outline=B, w=3)
    tp.rect(x0 - 24, y + 88, x0 + 24, y + 124, fill=ORO, outline=B, w=3.4, r=3)
    for i in range(12):
        tp.rect(x0 - 20 + (i % 4) * 11, y + 91 + (i // 4) * 11, x0 - 13 + (i % 4) * 11, y + 98 + (i // 4) * 11, fill=((220, 50, 60), (60, 160, 90), (90, 200, 230), (150, 70, 200), (255, 150, 50))[(i * 3) % 5])
    for i in range(5):
        xx = x0 - 44 + i * 22
        if i % 2 == 0:
            camp(xx, 334, 0.62)
        else:
            gran(xx, 335, 0.62, (200, 40, 70))
    if k == 0:
        for i, (a, b_) in enumerate(((-96, 262), (98, 282), (-84, 206), (90, 214))):
            if math.sin(t * 5 + i * 1.6) > -0.2:
                tp.text(x0 + a, b_, "TILÍN", "arialblack", 15 + 3 * (i % 2), ORO)
    else:
        so = [(x0 + 12, 344), (x0 + 60, 350), (x0 + 96, 338), (x0 + 136, 350), (438, 344)]
        tp.line(so, 15, B)
        tp.line(so, 9, (250, 226, 160))
        tp.circle(350, 208, 82, fill=(250, 240, 220), outline=B, w=6)
        tp.poly([(334, 134), (364, 134), (366, 206), (404, 226), (404, 244), (328, 244), (332, 206)], fill=(238, 194, 158), outline=B, w=5)
        for d in (0, 11, 22):
            tp.line([(326, 182 + d), (372, 178 + d)], 11, B)
            tp.line([(327, 182 + d), (371, 178 + d)], 6, (214, 170, 110))
        so = [(372, 200), (398, 192), (420, 206)]
        tp.line(so, 11, B)
        tp.line(so, 6, (214, 170, 110))
        q = 1 + 0.05 * s
        tp.circle(350, 208, 82, outline=B, w=22)
        tp.line([(350 - 55 * q, 208 - 55 * q), (350 + 55 * q, 208 + 55 * q)], 20, B)
        tp.circle(350, 208, 82, outline=(240, 60, 70), w=13)
        tp.line([(350 - 57 * q, 208 - 57 * q), (350 + 57 * q, 208 + 57 * q)], 12, (240, 60, 70))
""",size=78,sfx="chime",tit="El manto que sonaba al caminar 🔔✨",alts=("Campanillas de oro en el borde de la ropa","¿Y la soga en el pie? No está en la Biblia"),
 desc="Éxodo 28:33-35: el manto del sumo sacerdote llevaba en el borde campanillas de oro y granadas de tela, intercaladas, para que se oyera su sonido al entrar al santuario y al salir. La historia de la soga atada al pie es una leyenda posterior: no aparece en la Biblia.",q="¿Te lo habían contado?",tags="#exodo #biblia #sumosacerdote #campanillas #curiosidadesdeguitarra",tt={"g":"una campanilla","s":"soga"})

v(601,"El salmo para cuando no podés dormir","cian","lofi",
 "¡Hay un salmo para cuando no podés dormir! Es el cuarenta y dos. El que lo escribió está lejos de su casa, y cuenta que llora de día y de noche. Hasta se habla a sí mismo: ¿por qué te abatís, alma mía? Y justo en el medio aparece esto: de noche, su cántico estará conmigo. ¿Qué canción te acompaña a vos?",
 ["PARA CUANDO","NO PODÉS","DORMIR"],"cuarenta","dormir","¡LAS 3 AM!",
 [(None,99),("lejos",124),("justo",89)],[(None,"señala"),("dormir","susto"),("cuarenta","explica"),("habla a si","explica"),("cantico","festeja"),("te acompaña","señala")],
 [("cuarenta","Hasta","SALMO 42, LEJOS","DE SU CASA"),("Hasta","justo","SE HABLABA","A SÍ MISMO"),("justo","te acompaña","«DE NOCHE SU","CÁNTICO»")],
 ("te acompaña","¿Qué canción","te acompaña?"),"der","fundido","luces","""
    k = P.fase(t, TT, ("h", "j"), 2.3)
    B = (12, 18, 30)
    P.tit(tp, w, ("3 DE LA MAÑANA…", "¿QUÉ TE PASA, ALMA?", "Y DE NOCHE, CANTA")[k], AC, m=42)
    s = math.sin(t * 2)
    tp.rect(34, 82, 446, 360, fill=(36, 50, 92))
    if k == 1:
        for d, ex in ((-1, 0), (1, 1)):
            x = 240 + d * 96
            if ex:
                tp.rect(x - 78, 98, x + 78, 350, fill=(130, 190, 220), outline=B, w=6, r=16)
                tp.line([(x - 60, 330), (x + 50, 116)], 7, (170, 214, 236))
            P.figura(tp, x, 352 if not ex else 344, 1.0 if not ex else 0.94, (90, 130, 190), pelo=(60, 40, 34), brazos=(30, 84 + 8 * s) if not ex else (84 + 8 * s, 30), codos=(30, 40) if not ex else (40, 30), boca=(0.5 if s > 0 else 0.1) if not ex else (-0.6), falda=None, largo=False, pant=(70, 80, 110), borde=B)
        for i in range(2):
            u = (t * 0.7 + i * 0.5) % 1
            tp.ellipse(326 + i * 20 - 4, 176 + 34 * u, 326 + i * 20 + 4, 186 + 34 * u, fill=(90, 200, 255), outline=B, w=2)
        return
    tp.rect(268, 98, 428, 214, fill=(20, 26, 60), outline=B, w=6)
    for i in range(9):
        tp.circle(280 + (i * 57) % 140, 108 + (i * 31) % 92, 2 + abs(math.sin(t * 2 + i)), fill=(255, 250, 220))
    tp.circle(392, 132, 19, fill=(255, 244, 200))
    tp.circle(384, 127, 16, fill=(20, 26, 60))
    tp.line([(348, 100), (348, 212)], 6, B)
    if k == 0:
        tp.rect(66, 112, 186, 164, fill=(24, 30, 40), outline=B, w=5, r=8)
        tp.text(126, 138, "03:0%d" % (int(t * 0.8) % 10), "arialblack", 31, (255, 90, 80))
    tp.rect(34, 336, 446, 360, fill=(70, 60, 90))
    tp.rect(60, 226, 82, 344, fill=(150, 96, 62), outline=B, w=5)
    tp.rect(404, 270, 424, 344, fill=(150, 96, 62), outline=B, w=5)
    tp.rect(76, 292, 412, 326, fill=(230, 236, 246), outline=B, w=5, r=8)
    tp.ellipse(84, 254, 168, 302, fill=(250, 250, 255), outline=B, w=4)
    hx, hy = 138, 254 + (0 if k else 2 * s)
    tp.circle(hx, hy, 28, fill=(238, 194, 158), outline=B, w=4)
    tp.arc(hx, hy - 2, 25, 170, 370, 12, (60, 40, 34))
    for d in (-1, 1):
        if k == 0:
            tp.circle(hx + d * 10, hy + 2, 6.5, fill=WHITE, outline=B, w=2.4)
            tp.circle(hx + d * 10 + 2 * s, hy + 3, 2.6, fill=B)
        else:
            tp.arc(hx + d * 10, hy + 2, 5, 10, 170, 3, B)
    tp.arc(hx, hy + (18 if k == 0 else 10), 6, 200 if k == 0 else 10, 340 if k == 0 else 170, 3, B)
    tp.poly([(150, 288), (200, 268 + 2 * s), (300, 274), (404, 284), (410, 330), (146, 330)], fill=(60, 120, 200), outline=B, w=5)
    for i in range(4):
        tp.line([(196 + i * 54, 272), (190 + i * 54, 328)], 6, (90, 150, 224))
    if k == 0:
        for i in range(3):
            x, y = 182 + 26 * i, 236 - 16 * i
            tp.text(x, y, "?", "arialblack", 20 + 6 * i, AC)
    else:
        P.notas(tp, t * 0.45, 70, 410, 120, 262, 7, (255, 226, 130), 1.0)
""",size=74,sfx="chime",tit="Un salmo para cuando no podés dormir 🌙🎶",alts=("«De noche su cántico estará conmigo»","El salmo de los que se quedan despiertos"),
 desc="El Salmo 42 lo canta alguien que está lejos y triste: «Fueron mis lágrimas mi pan de día y de noche». Se pregunta «¿Por qué te abates, oh alma mía?», y en el medio dice: «Y de noche su cántico estará conmigo».",q="¿Qué canción te acompaña a vos?",tags="#salmo42 #salmos #biblia #musicaenlabiblia #curiosidadesdeguitarra",tt={"h":"se habla","j":"justo en el medio"})

v(602,"La canción nueva, nueve veces","lima","pop",
 "¡La Biblia nombra una canción nueva nueve veces! Seis en los salmos, una en Isaías y dos en el Apocalipsis: cantad cántico nuevo. ¿Por qué nueva? El salmo noventa y ocho lo explica: porque hizo maravillas. O sea, si pasó algo nuevo, ¡que haya canción nueva! ¿Y vos, seguís con los mismos tres temas? ¿Cuándo sacaste el último?",
 ["NUEVE VECES","PIDE UNA","CANCIÓN NUEVA"],"salmos","nueve","¡NUEVE!",
 [(None,164),("Por que nueva",87),("mismos",96)],[(None,"señala"),("nueve","susto"),("salmos","explica"),("maravillas","festeja"),("mismos","explica"),("Cuando","señala")],
 [("salmos","Por que nueva","6 SALMOS, ISAÍAS","Y APOCALIPSIS"),("Por que nueva","Y vos","«PORQUE HA HECHO","MARAVILLAS»"),("Y vos","Cuando","¿OTRA VEZ LOS","MISMOS 3?")],
 ("Cuando","¿Cuándo sacaste","el último?"),"izq","circulo","notas","""
    k = P.fase(t, TT, ("p", "m"), 2.6)
    B = (18, 30, 16)
    s = math.sin(t * 2.4)
    if k == 0:
        n = min(9, int((t - (TT["a"] - 0.2 if TT else 0)) * (2.4 if TT else 4.4)) + 1) if (not TT or t > TT["a"] - 0.2) else 0
        P.tit(tp, w, "CÁNTICO NUEVO × %d" % n if n else "¿CUÁNTAS VECES?", AC, m=40)
        L = ("SALMO 33", "SALMO 40", "SALMO 96", "SALMO 98", "SALMO 144", "SALMO 149", "ISAÍAS 42", "APOC. 5", "APOC. 14")
        for i, l in enumerate(L):
            x, y = 104 + (i % 3) * 136, 128 + (i // 3) * 88
            ya = i < n
            e = 1.1 if i == n - 1 else 1
            tp.rect(x - 60 * e, y - 36 * e, x + 60 * e, y + 36 * e, fill=((255, 246, 200), (200, 240, 255), (255, 214, 226))[0 if i < 6 else 1 if i == 6 else 2] if ya else (54, 74, 50), outline=B, w=4, r=9)
            if ya:
                tp.text(x, y - 17, l, "arialblack", 17 * e, B)
                tp.text(x, y + 12, "NUEVO", "arialblack", 18 * e, (60, 140, 40))
            else:
                tp.text(x, y, "?", "arialblack", 36, (110, 140, 100))
        return
    P.tit(tp, w, "¡PASÓ ALGO NUEVO!" if k == 1 else "¡OTRA VEZ NO!", AC, m=42)
    tp.rect(34, 82, 446, 360, fill=(255, 224, 130) if k == 1 else (150, 170, 190))
    if k == 1:
        P.rayos(tp, 240, 214, 100, 128, 22, (255, 246, 200), t, 11)
        tp.rect(34, 330, 446, 360, fill=(140, 190, 100), outline=B, w=4)
        P.figura(tp, 226, 352, 1.12, (80, 170, 90), pelo=(70, 46, 36), guita="criolla", boca=0.9, falda=None, largo=False, pant=(70, 80, 120), borde=B)
        P.notas(tp, t * 0.6, 60, 160, 130, 300, 4, (206, 70, 60), 1.1)
        P.notas(tp, t * 0.6 + 1, 330, 420, 200, 320, 3, (60, 110, 190), 1.1)
    else:
        tp.rect(34, 330, 446, 360, fill=(120, 130, 150), outline=B, w=4)
        P.figura(tp, 128, 352, 1.0, (120, 130, 150), pelo=(70, 46, 36), guita="criolla", boca=-0.3, falda=None, largo=False, pant=(70, 80, 120), borde=B)
        for i in range(3):
            y = 124 + i * 56
            tp.rect(254, y - 22, 436, y + 22, fill=(250, 250, 240), outline=B, w=4, r=6)
            tp.text(345, y, ("TEMA DE SIEMPRE", "EL OTRO", "EL MISMO")[i], "arialblack", (15, 19, 19)[i], B)
        y = 124 + 3 * 56 + 4
        tp.rect(254, y - 24, 436, y + 24, fill=(255, 226, 90) if s > 0 else (255, 240, 170), outline=B, w=5, r=6)
        tp.text(345, y, "¿Y EL CUARTO?", "arialblack", 18, (190, 50, 40))
""",size=74,sfx="magia",tit="La Biblia pide una canción nueva… ¡nueve veces! 🆕🎶",alts=("¿Seguís con los mismos tres temas?","Cántico nuevo: por qué se repite tanto"),
 desc="«Cántico nuevo» aparece en los Salmos 33, 40, 96, 98, 144 y 149, en Isaías 42 y dos veces en el Apocalipsis (5 y 14). El Salmo 98 dice por qué: «Cantad a Jehová cántico nuevo, porque ha hecho maravillas».",q="¿Cuándo sacaste el último tema?",tags="#canticonuevo #salmos #biblia #guitarra #curiosidadesdeguitarra",tt={"a":"seis en los","p":"por que nueva","m":"los mismos"})

v(603,"La canción que perdió la letra","lacre","vals",
 "¡Esta canción se cantó por generaciones, y perdimos la letra! Cuando el rey Josías murió en una batalla, el profeta Jeremías le hizo un lamento. Cantores y cantoras lo repitieron tanto, que se volvió costumbre en todo Israel. Segunda de Crónicas dice que quedó anotado en un libro, ¡pero no nos llegó! ¿Qué canción no querés que se pierda?",
 ["SE CANTÓ POR","GENERACIONES","¡Y SE PERDIÓ!"],"Josias","perdimos","¿Y LA LETRA?",
 [(None,95),("cantoras",164),("anotado",107)],[(None,"señala"),("perdimos","susto"),("Josias","explica"),("cantoras","explica"),("no nos llego","susto"),("Que cancion","señala")],
 [("Josias","cantoras","JEREMÍAS LLORÓ","AL REY JOSÍAS"),("cantoras","Segunda","TODO ISRAEL","LA REPETÍA"),("Segunda","Que cancion","2 CRÓNICAS 35:","LETRA PERDIDA")],
 ("Que cancion","¿Cuál no querés","que se pierda?"),"der","persiana","luces","""
    k = P.fase(t, TT, ("c", "l"), 2.3)
    B = (64, 38, 24)
    P.tit(tp, w, ("EL LAMENTO", "DE BOCA EN BOCA", "¿Y LA LETRA?")[k], AC, m=48)
    s = math.sin(t * 2)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(150, 130, 150))
        tp.poly([(40, 300), (150, 262), (290, 288), (440, 250), (440, 360), (40, 360)], fill=(120, 100, 110), outline=B, w=4)
        P.figura(tp, 156, 352, 1.08, (110, 80, 70), pelo=(210, 206, 200), brazos=(30, 56), codos=(80, 60), boca=-0.8, falda="larga", largo=False, faja=(170, 140, 100), barba=(210, 206, 200), panio=(90, 70, 80), borde=B)
        P.lira(tp, 206, 270, 0.6, (190, 130, 80), B, ang=8 + 2 * s, t=t)
        for i in range(2):
            u = (t * 0.6 + i * 0.5) % 1
            tp.ellipse(145 + i * 24 - 4, 174 + 40 * u, 145 + i * 24 + 4, 185 + 40 * u, fill=(110, 190, 240), outline=B, w=2)
        x, y = 352, 268
        tp.circle(x, y, 54, fill=(200, 150, 80), outline=B, w=6)
        tp.circle(x, y, 37, fill=(150, 60, 60), outline=B, w=4)
        tp.poly([(x - 21, y + 12), (x - 25, y - 14), (x - 9, y), (x, y - 20), (x + 9, y), (x + 25, y - 14), (x + 21, y + 12)], fill=(255, 214, 80), outline=B, w=3)
        tp.line([(x + 66, 336), (x + 20, 164)], 11, B)
        tp.line([(x + 66, 336), (x + 20, 164)], 5, (170, 120, 80))
        tp.poly([(x + 10, 170), (x + 14, 134), (x + 31, 165)], fill=(210, 216, 226), outline=B, w=4)
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(250, 220, 160))
        tp.rect(40, 326, 440, 360, fill=(214, 170, 110), outline=B, w=4)
        L = (((120, 90, 80), (210, 206, 200), 1.0), ((170, 80, 90), (120, 80, 60), 0.94), ((80, 120, 150), (60, 40, 30), 0.86), ((200, 150, 70), (90, 60, 40), 0.72))
        for i, (ro, pe, e) in enumerate(L):
            x = 90 + i * 100
            P.figura(tp, x, 350, e, ro, pelo=pe, brazos=(24, 60 + 8 * math.sin(t * 2 + i)), codos=(20, 40), boca=0.4 + 0.5 * abs(math.sin(t * 4 - i)), falda="larga", largo=bool(i % 2), barba=pe if i == 0 else None, faja=(240, 214, 150), borde=B)
        for i in range(3):
            u = (t * 0.6) % 1
            x = 104 + i * 100 + 78 * u
            P.nota(tp, x, 150 + 20 * i * 0.6 - 24 * math.sin(math.pi * u), 0.9, (170, 60, 50))
    else:
        tp.rect(40, 82, 440, 360, fill=(110, 80, 70))
        for i in range(3):
            tp.rect(48, 112 + i * 90, 432, 124 + i * 90, fill=(150, 104, 76), outline=B, w=3)
        z = P.giro(240, 222, 1, -4 + 2 * s)
        tp.poly([z(-150, -78), z(0, -66), z(0, 92), z(-150, 80)], fill=(250, 236, 200), outline=B, w=5)
        tp.poly([z(150, -78), z(0, -66), z(0, 92), z(150, 80)], fill=(250, 236, 200), outline=B, w=5)
        tp.text(*z(-76, -46), "LAMENTOS", "arialblack", 18, (150, 50, 40))
        for i in range(5):
            tp.line([z(-132, -18 + i * 18), z(-22 - 12 * (i % 2), -14 + i * 18)], 3, (170, 140, 110))
        tp.poly([z(20, -40), z(56, -52), z(84, -38), z(128, -48), z(130, 56), z(96, 66), z(70, 54), z(24, 66)], fill=(110, 80, 70), outline=B, w=3)
        tp.text(*z(76, 8), "?", "arialblack", 78 + 6 * s, (255, 214, 110))
""",size=70,sfx="chime",tit="La cantaron por generaciones… ¡y perdimos la letra! 📜🥀",alts=("El lamento de Jeremías por el rey Josías","Una canción de la Biblia que no nos llegó"),
 desc="2 Crónicas 35:25: Jeremías compuso un lamento por el rey Josías, y los cantores y las cantoras lo siguieron recitando hasta volverlo costumbre en Israel. Dice que estaba escrito en el libro de Lamentos, pero esa letra dedicada a Josías no nos llegó.",q="¿Qué canción no querés que se pierda?",tags="#jeremias #biblia #josias #musicaenlabiblia #curiosidadesdeguitarra",tt={"c":"cantores y cantoras","l":"segunda de"})

v(604,"El título más agrandado de la Biblia","rojo","bossa",
 "¡Esta canción se llama a sí misma la mejor de todas! En hebreo, cuando algo es lo máximo, se repite: rey de reyes, santo de los santos. Entonces, Cantar de los Cantares quiere decir: la mejor canción que existe. Y es de amor: ella y él se van cantando por turnos. ¿Cuál es tu cantar de los cantares?",
 ["LA CANCIÓN MÁS","AGRANDADA DE","LA BIBLIA"],"hebreo","mejor","¡QUÉ HUMILDE!",
 [(None,97),("Entonces",91),("de amor",159)],[(None,"señala"),("mejor","susto"),("hebreo","explica"),("Entonces","explica"),("de amor","festeja"),("Cual es","señala")],
 [("hebreo","Entonces","REY DE REYES =","EL MÁS GRANDE"),("Entonces","de amor","CANTAR DE CANTARES","= LA MEJOR"),("de amor","Cual es","ES UN DÚO","DE AMOR")],
 ("Cual es","¿Cuál es","la tuya?"),"izq","fundido","notas","""
    k = P.fase(t, TT, ("e", "d"), 2.3)
    B = (60, 20, 26)
    P.tit(tp, w, ("SE REPITE = LO MÁXIMO", "¡LA N.º 1!", "ELLA Y ÉL")[k], AC, m=44)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(250, 226, 200))
        for i, (a, b_) in enumerate((("REY", "DE REYES"), ("SANTO", "DE LOS SANTOS"), ("CANTAR", "DE LOS CANTARES"))):
            y = 130 + i * 92
            e = 1 + 0.05 * math.sin(t * 4 - i)
            tp.rect(58, y - 38, 432, y + 38, fill=((255, 214, 110), (200, 220, 250), (255, 180, 170))[i], outline=B, w=5, r=12)
            tp.text(74, y, a, "arialblack", 31 * e, B, anchor="lm")
            tp.text(418, y, b_, "arialblack", (26, 20, 17.5)[i], (170, 40, 50), anchor="rm")
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(150, 40, 60))
        P.rayos(tp, 245, 206, 100, 128, 22, (200, 80, 80), t, 12)
        tp.rect(150, 326, 340, 352, fill=(120, 70, 50), outline=B, w=5, r=4)
        tp.rect(222, 282, 268, 328, fill=(240, 180, 60), outline=B, w=5)
        for d in (-1, 1):
            tp.arc(245 + d * 74, 176, 32, 250 if d > 0 else 70, 110 if d > 0 else 290, 17, B)
            tp.arc(245 + d * 74, 176, 32, 250 if d > 0 else 70, 110 if d > 0 else 290, 9, (255, 206, 80))
        tp.poly([(172, 116), (318, 116), (310, 200), (284, 256), (264, 286), (226, 286), (206, 256), (180, 200)], fill=(255, 206, 80), outline=B, w=6)
        tp.rect(164, 104, 326, 126, fill=(255, 226, 130), outline=B, w=5, r=6)
        P.nota(tp, 238, 232, 2.1, (150, 40, 60))
        for i in range(5):
            u = (t * 0.7 + i / 5) % 1
            tp.text(70 + i * 88, 110 + 190 * u, "*", "arialblack", 30, (255, 236, 160))
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 196, 180))
        tp.poly([(44, 300), (180, 276), (320, 296), (446, 270), (446, 360), (44, 360)], fill=(150, 180, 110), outline=B, w=4)
        q = math.sin(t * 2)
        P.figura(tp, 134, 352, 1.02, (200, 70, 100), pelo=(50, 34, 34), brazos=(24, 74 + 8 * q), codos=(20, 26), boca=0.9 if q > 0 else 0.1, falda="larga", largo=True, faja=(255, 220, 150), borde=B)
        P.figura(tp, 354, 352, 1.06, (80, 110, 160), pelo=(60, 40, 30), brazos=(74 - 8 * q, 24), codos=(26, 20), boca=0.9 if q <= 0 else 0.1, falda="larga", largo=False, barba=(60, 40, 30), faja=(240, 210, 130), borde=B)
        for i in range(5):
            u = (t * 0.45 + i / 5) % 1
            x = 180 + 130 * u if q > 0 else 310 - 130 * u
            P.corazon(tp, x, 176 - 46 * math.sin(math.pi * u), 11 + 5 * math.sin(math.pi * u), (230, 50, 80))
""",size=70,sfx="magia",tit="La canción que se llama a sí misma «la mejor» 🏆❤️",alts=("¿Qué quiere decir Cantar de los Cantares?","Rey de reyes, cantar de cantares: el truco del hebreo"),
 desc="En hebreo, repetir así una palabra es una forma de decir «el máximo»: rey de reyes, santo de los santos. Por eso Cantar de los Cantares significa algo como «la mejor de las canciones». Es poesía de amor, con voces que se responden.",q="¿Cuál es tu cantar de los cantares?",tags="#cantardeloscantares #biblia #amor #musicaenlabiblia #curiosidadesdeguitarra",tt={"e":"entonces","d":"es de amor"})

v(605,"No ayudes a los trompetazos","naranja","folk",
 "¡Jesús dijo que no hay que ayudar a los trompetazos! Está en Mateo seis: cuando des limosna, no hagas tocar trompeta delante de vos, como los hipócritas, que quieren que los aplaudan. ¿Tocaban una de verdad? No quedó registro: para muchos estudiosos es una exageración, y se entiende perfecto. ¿Conocés a alguien así?",
 ["AYUDAR, SÍ.","¡A LOS","TROMPETAZOS, NO!"],"Mateo","trompetazos","¡TATATÁÁÁ!",
 [(None,164),("de verdad",107),("se entiende",98)],[(None,"señala"),("trompetazos","susto"),("Mateo","explica"),("aplaudan","explica"),("se entiende","festeja"),("Conoces","señala")],
 [("Mateo","aplaudan","MATEO 6:2:","SIN TROMPETA"),("aplaudan","No quedo","LO HACÍAN POR","EL APLAUSO"),("No quedo","Conoces","¿EN SERIO O","EXAGERACIÓN?")],
 ("Conoces","¿Conocés a","alguien así?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("d", "x"), 2.6)
    B = (58, 32, 20)
    P.tit(tp, w, ("¡TATATÁÁÁ!", "¿APLAUSOS?", "ASÍ, CALLADITO")[k], AC, m=50)
    s = math.sin(t * 3)
    tp.rect(28, 82, 452, 360, fill=(250, 214, 150) if k < 2 else (180, 214, 220))
    for i in range(4):
        tp.rect(34 + i * 106, 118 + 16 * (i % 2), 128 + i * 106, 326, fill=((236, 196, 140), (222, 178, 124))[i % 2] if k < 2 else ((160, 194, 200), (146, 182, 190))[i % 2], outline=B, w=3)
        tp.rect(64 + i * 106, 150 + 16 * (i % 2), 92 + i * 106, 186 + 16 * (i % 2), fill=(150, 110, 80) if k < 2 else (110, 140, 150), outline=B, w=3, r=12)
    tp.rect(28, 322, 452, 360, fill=(214, 170, 110) if k < 2 else (150, 170, 170), outline=B, w=4)
    P.monigote(tp, 408, 352, 0.82, (150, 130, 110), pelo=(110, 96, 90), brazos=(66, 20), boca=0.5 if k == 2 else 0.0, borde=B)
    if k < 2:
        P.figura(tp, 256, 352, 1.08, (130, 60, 130), pelo=(60, 40, 34), brazos=(120 if k else 40, 78), codos=(20, 14), boca=0.8, falda="larga", largo=False, faja=(255, 214, 90), barba=(60, 40, 34), panio=(240, 230, 214), borde=B)
        tp.circle(352, 246 + 3 * s, 10, fill=(255, 214, 80), outline=B, w=3)
        P.figura(tp, 96, 352, 0.96, (70, 120, 170), pelo=(60, 40, 34), brazos=(-145, 176), codos=(0, 0), falda="larga", largo=False, faja=(230, 200, 120), borde=B)
        P.trompeta(tp, 96 + 38, 352 - 154 * 0.96 - 50, 0.54, (255, 206, 70), B, ang=-52)
        if k == 0:
            for i in range(3):
                tp.arc(176, 98 + 34, 20 + 14 * i + 4 * s, 290, 350, 6, (210, 60, 50))
        else:
            for i, (x, y) in enumerate(((330, 112), (402, 140), (356, 176))):
                tp.text(x, y, "¡CLAP!", "arialblack", 17 + 6 * abs(math.sin(t * 6 + i)), (210, 60, 50))
    else:
        P.figura(tp, 286, 352, 1.0, (90, 140, 110), pelo=(60, 40, 34), brazos=(20, 74), codos=(14, 10), boca=0.5, falda="larga", largo=False, faja=(230, 200, 120), barba=(60, 40, 34), borde=B)
        tp.circle(368, 262, 10, fill=(255, 214, 80), outline=B, w=3)
        P.trompeta(tp, 126, 316, 0.7, (255, 206, 70), B, ang=-6)
        q = 1 + 0.04 * s
        tp.circle(130, 306, 62 * q, outline=B, w=19)
        tp.line([(130 - 42 * q, 306 - 42 * q), (130 + 42 * q, 306 + 42 * q)], 17, B)
        tp.circle(130, 306, 62 * q, outline=(230, 50, 50), w=11)
        tp.line([(130 - 43 * q, 306 - 43 * q), (130 + 43 * q, 306 + 43 * q)], 10, (230, 50, 50))
""",size=70,sfx="boom",tit="No ayudes a los trompetazos 🎺🙈",alts=("Jesús y los que hacían sonar la trompeta","¿Ayudás por ayudar, o por el aplauso?"),
 desc="Mateo 6:2: «Cuando, pues, des limosna, no hagas tocar trompeta delante de ti, como hacen los hipócritas […] para ser alabados por los hombres». No hay registro de que alguien lo hiciera literalmente: para muchos estudiosos es una exageración para que se entienda.",q="¿Conocés a alguien así?",tags="#mateo6 #biblia #trompeta #musicaenlabiblia #curiosidadesdeguitarra",tt={"d":"aplaudan","x":"exageracion"})

v(606,"Mejor un reto que una canción","pizarra","rock",
 "¡La Biblia prefiere un reto antes que una canción! Eclesiastés siete cinco dice: mejor es oír el reto del sabio, que la canción de los necios. Una te acaricia el oído; el otro te hace crecer. Preguntale a alguien que toque mejor que vos: ¿qué tengo que corregir? Duele un minuto, ¡y te ahorra un año! ¿A quién le preguntarías?",
 ["MEJOR UN RETO","QUE UNA","CANCIÓN"],"Eclesiastes","reto","¿¡UN RETO!?",
 [(None,87),("acaricia",96),("Preguntale",90)],[(None,"señala"),("reto","susto"),("Eclesiastes","explica"),("Preguntale","explica"),("ahorra","festeja"),("A quien","señala")],
 [("Eclesiastes","Una te","ECLESIASTÉS 7:5","LO DICE ASÍ"),("Una te","Preguntale","EL ELOGIO GUSTA,","EL RETO ENSEÑA"),("Preguntale","A quien","¿QUÉ TENGO QUE","CORREGIR?")],
 ("A quien","¿A quién le","preguntarías?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("u", "p"), 2.3)
    B = (30, 44, 40)
    P.tit(tp, w, ("¿CUÁL PREFERÍS?", "¿CUÁL SIRVE MÁS?", "ANOTÁ Y MEJORÁ")[k], AC, m=44)
    s = math.sin(t * 2.4)
    if k < 2:
        for i, (tx, col) in enumerate((("¡SOS UN GENIO!", (250, 180, 190)), ("ESTÁS APURADO", (170, 220, 250)))):
            x = 134 + i * 212
            z = P.giro(x, 118, 1 + (0.05 * s if i else -0.05 * s), 3 - 6 * i)
            tp.poly([z(-96, -26), z(96, -26), z(96, 24), z(14, 24), z(0, 44), z(-10, 24), z(-96, 24)], fill=col, outline=TIZA, w=4)
            tp.text(*z(0, -1), tx, "arialblack", 18, B)
            P.figura(tp, x, 352, 0.84, ((200, 90, 110), (90, 130, 190))[i], pelo=((90, 60, 40), (220, 218, 214))[i], brazos=(128, 128) if i == 0 else (30, 100 + 8 * s), codos=(20, 20), boca=0.9 if i == 0 else 0.3, falda=None, largo=False, pant=(80, 84, 100), barba=None if i == 0 else (220, 218, 214), lentes=bool(i), borde=(20, 30, 28))
        if k == 1:
            h = 30 + 66 * min(1, ((t - TT["u"]) if TT else t % 2.3) / 1.2)
            tp.line([(240, 336), (240, 336 - h)], 15, VERDE)
            tp.poly([(218, 340 - h), (262, 340 - h), (240, 312 - h)], fill=VERDE)
    else:
        P.figura(tp, 120, 354, 1.0, (90, 170, 120), pelo=(90, 60, 40), guita="criolla", boca=0.3, falda=None, largo=False, pant=(80, 84, 100), borde=(20, 30, 28))
        tp.rect(236, 92, 452, 352, fill=(250, 246, 230), outline=TIZA, w=4, r=6)
        tp.text(344, 116, "A CORREGIR", "arialblack", 21, (190, 60, 50))
        n = min(4, int(((t - TT["p"]) if TT else t % 2.3) * 1.9))
        for i, tx in enumerate(("EL TEMPO", "EL SI MENOR", "LA MUÑECA", "¡AFINAR!")):
            y = 156 + i * 50
            tp.rect(252, y - 14, 280, y + 14, fill=WHITE, outline=B, w=4, r=4)
            tp.text(294, y, tx, "arialblack", 17.5, B, anchor="lm")
            if i < n:
                tp.line([(257, y), (265, y + 9), (283, y - 15)], 6, (40, 160, 80))
""",size=72,sfx="chime",tit="Mejor un reto que una canción 🎸📖",alts=("El consejo de la Biblia para tocar mejor","Duele un minuto y te ahorra un año"),
 desc="Eclesiastés 7:5: «Mejor es oír la reprensión del sabio que la canción de los necios». Con la guitarra pasa lo mismo: el elogio gusta, pero una corrección a tiempo te ahorra meses.",q="¿A quién le preguntarías?",tags="#eclesiastes #biblia #aprenderguitarra #consejos #curiosidadesdeguitarra",tt={"u":"una te acaricia","p":"preguntale"})

v(607,"El coro de una sola palabra","verde","folk",
 "¡El coro más corto de la Biblia tiene una sola palabra! Cuando David llevó el arca a Jerusalén, los músicos cantaron un salmo larguísimo. ¿Y el pueblo? Al final contestó todo junto: ¡amén! En hebreo es como decir: así es, estoy de acuerdo. Primera de Crónicas dieciséis. ¿Vos sos de los que cantan todo, o de los que dicen amén?",
 ["EL CORO DE","UNA SOLA","PALABRA"],"David","palabra","¿¡UNA SOLA!?",
 [(None,164),("larguisimo",94),("hebreo",107)],[(None,"señala"),("palabra","susto"),("David","explica"),("amen","festeja"),("hebreo","explica"),("Vos sos","señala")],
 [("David","Al final","UN SALMO","LARGUÍSIMO"),("Al final","Primera","TODOS JUNTOS:","¡AMÉN!"),("Primera","Vos sos","1 CRÓNICAS 16:36,","LO CUENTA")],
 ("Vos sos","¿Cantás todo o","decís amén?"),"izq","persiana","luces","""
    k = P.fase(t, TT, ("a", "h"), 2.3)
    B = (28, 40, 40)
    P.tit(tp, w, ("¿YA TERMINÓ?", "¡AMÉÉÉN!", "AMÉN = «ASÍ ES»")[k], AC, m=46)
    s = math.sin(t * 3)
    if k == 2:
        tp.rect(28, 82, 452, 360, fill=(250, 236, 200))
        P.rayos(tp, 240, 222, 104, 134, 20, (240, 214, 150), t, 11)
        z = P.giro(240, 222, 1 + 0.03 * s, -3)
        tp.poly([z(-150, -84), z(150, -84), z(150, 84), z(-150, 84)], fill=(60, 140, 90), outline=B, w=6)
        tp.text(*z(0, -34), "AMÉN", "arialblack", 60, (255, 236, 150))
        tp.text(*z(0, 28), "«ASÍ ES»", "arialblack", 29, WHITE)
        tp.text(*z(0, 62), "ESTOY DE ACUERDO", "arialblack", 18, (200, 240, 210))
        return
    tp.rect(28, 82, 452, 360, fill=(250, 220, 160))
    tp.poly([(28, 250), (140, 214), (300, 240), (452, 206), (452, 360), (28, 360)], fill=(222, 184, 120), outline=B, w=4)
    if k == 0:
        P.figura(tp, 104, 318, 0.98, (70, 120, 180), pelo=(60, 40, 30), brazos=(30, 56), codos=(80, 60), boca=0.4 + 0.5 * abs(s), falda="larga", largo=False, faja=(240, 214, 130), barba=(60, 40, 30), borde=B)
        P.lira(tp, 144, 238, 0.56, (214, 150, 80), B, ang=8, t=t)
        n = 7
        for i in range(n):
            u = (t * 0.25 + i / n) % 1
            x, y = 176 + 250 * u, 150 + 26 * math.sin(u * 9 + t)
            P.nota(tp, x, y + 10, 0.9, ((206, 70, 60), (60, 110, 170), (40, 130, 80))[i % 3])
        for i in range(5):
            x = 216 + i * 50
            P.monigote(tp, x, 356, 0.7, ((190, 90, 70), (90, 140, 110), (150, 100, 160), (220, 170, 80), (100, 120, 170))[i], pelo=((60, 40, 30), (110, 80, 50), (40, 30, 30))[i % 3], brazos=(18, 18), boca=0.0 if i != 2 else 0.9, borde=B)
        tp.text(330, 218, "Z…", "arialblack", 24 + 3 * s, (120, 100, 90))
    else:
        for f_ in range(3):
            for i in range(8 - f_ % 2):
                x, y = 60 + (f_ % 2) * 26 + i * 52, 236 + f_ * 58
                P.monigote(tp, x, y - 5 * abs(math.sin(t * 6 + i * 0.4)), 0.7, ((190, 90, 70), (90, 140, 110), (150, 100, 160), (220, 170, 80), (100, 120, 170))[(i + f_) % 5], pelo=((60, 40, 30), (110, 80, 50), (40, 30, 30))[(i + f_) % 3], brazos=(150, 150), boca=0.95, borde=B)
        z = P.giro(240, 128, 1 + 0.08 * abs(math.sin(t * 6)), -3)
        tp.poly([z(-104, -30), z(104, -30), z(104, 30), z(-104, 30)], fill=(255, 226, 100), outline=B, w=5)
        tp.text(*z(0, 0), "¡AMÉN!", "arialblack", 42, (190, 50, 40))
""",size=76,sfx="boom",tit="El coro más corto de la Biblia: una palabra 🙌🎶",alts=("El público que cantaba solo «¡Amén!»","¿Cantás todo o decís amén?"),
 desc="1 Crónicas 16: cuando David llevó el arca a Jerusalén, Asaf y sus compañeros cantaron un salmo larguísimo. Al terminar, «dijo todo el pueblo, Amén, y alabó a Jehová» (versículo 36). Amén viene del hebreo y expresa acuerdo: «así es», «así sea».",q="¿Cantás todo o decís amén?",tags="#amen #biblia #1cronicas #musicaenlabiblia #curiosidadesdeguitarra",tt={"a":"contesto","h":"en hebreo"})

v(608,"Seis hijos, y todos en la banda","turquesa","milonga",
 "¡Este papá tenía seis hijos, y los seis tocaban con él! Se llamaba Jedutún, y era músico del rey David. Primera de Crónicas veinticinco los nombra uno por uno, y cuenta que el papá dirigía con el arpa. Su nombre quedó arriba de tres salmos: el treinta y nueve, el sesenta y dos y el setenta y siete. ¿Quién más toca en tu familia?",
 ["SEIS HIJOS,","¡Y TODOS EN","LA BANDA!"],"Jedutun","seis","¡QUÉ RUIDO!",
 [(None,153),("dirigia",159),("tres salmos",107)],[(None,"señala"),("seis","susto"),("Jedutun","explica"),("dirigia","festeja"),("tres salmos","explica"),("Quien mas","señala")],
 [("Jedutun","Primera","JEDUTÚN, MÚSICO","DE DAVID"),("Primera","Su nombre","SEIS HIJOS CON","PAPÁ AL ARPA"),("Su nombre","Quien mas","ESTÁ EN LOS","SALMOS 39, 62 Y 77")],
 ("Quien mas","¿Quién toca","en tu familia?"),"der","circulo","hojas","""
    k = P.fase(t, TT, ("u", "s"), 2.4)
    B = (20, 50, 56)
    P.tit(tp, w, ("LA FAMILIA JEDUTÚN", "UNO POR UNO", "TRES SALMOS")[k], AC, m=46)
    s = math.sin(t * 3)
    if k == 2:
        tp.rect(44, 82, 446, 360, fill=(190, 226, 226))
        for i, n in enumerate((39, 62, 77)):
            x, y = 112 + i * 133, 222 + 5 * math.sin(t * 2.4 + i)
            tp.rect(x - 56, y - 104, x + 56, y + 104, fill=(252, 244, 220), outline=B, w=5, r=8)
            tp.text(x, y - 74, "SALMO", "arialblack", 21, B)
            tp.text(x, y - 26, str(n), "arialblack", 54, (0, 140, 140))
            tp.line([(x - 40, y + 12), (x + 40, y + 12)], 3, (180, 160, 130))
            tp.text(x, y + 36, "PARA", "arialblack", 14, B)
            tp.text(x, y + 60, "JEDUTÚN", "arialblack", 18, (190, 70, 50))
        return
    tp.rect(44, 82, 446, 360, fill=(250, 222, 170))
    tp.rect(44, 326, 446, 360, fill=(210, 166, 110), outline=B, w=4)
    N = ("GEDALÍAS", "ZERI", "JESAÍAS", "HASABÍAS", "MATATÍAS", "SIMEI")
    a = int(((t - TT["u"]) if TT and k else t % 2.4) * 2.6) if k else -1
    if not TT and k:
        a = int((t % 2.4) * 2.6)
    C = ((200, 90, 70), (90, 140, 180), (110, 150, 90), (170, 110, 170), (220, 160, 70), (100, 110, 160))
    P.figura(tp, 112, 352, 1.06, (150, 70, 60), pelo=(200, 196, 190), brazos=(30, 56), codos=(80, 60), boca=0.8, falda="larga", largo=False, faja=(240, 214, 130), barba=(200, 196, 190), borde=B)
    P.lira(tp, 156, 266, 0.56, (214, 150, 80), B, ang=8 + 2 * s, t=t)
    for i in range(6):
        x, y = 222 + (i % 3) * 84, 238 + (i // 3) * 114
        es = i == a
        dy = 8 * abs(math.sin(t * 7)) if es else 0
        P.monigote(tp, x, y - dy, 0.72, C[i], pelo=((60, 40, 30), (90, 60, 40), (40, 30, 30))[i % 3], brazos=(40, 70 + 8 * s), boca=0.9 if es else 0.4, borde=B)
        P.lira(tp, x + 25, y - 50 - dy, 0.34, (230, 170, 90), B, ang=6, t=t + i)
        if es:
            tp.rect(x - 42, y - 146, x + 42, y - 118, fill=(255, 226, 110), outline=B, w=3, r=5)
            tp.text(x, y - 132, N[i], "arialblack", 14, B)
""",size=74,sfx="boom",tit="Seis hijos… ¡y todos en la banda de papá! 👨‍👦‍👦🎶",alts=("La familia más musical de la Biblia","El papá que dirigía con el arpa"),
 desc="1 Crónicas 25:3 nombra a los seis hijos de Jedutún (Gedalías, Zeri, Jesaías, Hasabías, Matatías y Simei), «bajo la dirección de su padre Jedutún, el cual profetizaba con arpa». Su nombre aparece en el título de los Salmos 39, 62 y 77.",q="¿Quién más toca en tu familia?",tags="#jedutun #biblia #familia #musicaenlabiblia #curiosidadesdeguitarra",tt={"u":"uno por uno","s":"tres salmos"})
