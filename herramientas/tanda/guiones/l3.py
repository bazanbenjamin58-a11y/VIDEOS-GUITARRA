v(629,"La Marsellesa no es de Marsella","azul","epica",
 "¡La Marsellesa no es de Marsella! La escribió en una sola noche un capitán, Rouget de Lisle, en Estrasburgo, en la otra punta de Francia. Era una canción para el ejército del Rin. Pero unos voluntarios de Marsella entraron a París cantándola, y le quedó el nombre. ¿Y el autor? ¡Terminó preso por la misma revolución! ¿Qué himno te eriza la piel?",
 ["LA MARSELLESA","NO ES DE","MARSELLA"],"La escribio","de Marsella","¿¡Y DE DÓNDE ES!?",
 [(None,142),("ejercito",98),("el autor",151)],[(None,"señala"),("de Marsella","susto"),("La escribio","explica"),("Pero unos","festeja"),("el autor","susto"),("Que himno","señala")],
 [("La escribio","Pero unos","ESTRASBURGO, 1792:","EN UNA NOCHE"),("Pero unos","el autor","LA CANTARON LOS","DE MARSELLA"),("el autor","Que himno","EL AUTOR:","¡PRESO!")],
 ("Que himno","¿Qué himno","te emociona?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("v", "a"), 2.3)
    B = (26, 36, 80)
    P.tit(tp, w, ("NACIÓ EN ESTRASBURGO", "LLEGÓ CANTANDO A PARÍS", "¡MARCHE PRESO!")[k], AC, m=42)
    s = math.sin(t * 2.4)
    AZ, RO = (60, 90, 190), (214, 50, 60)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(60, 70, 120))
        tp.rect(300, 100, 428, 230, fill=(30, 36, 76), outline=(180, 140, 90), w=7)
        tp.circle(388, 136, 17, fill=(255, 240, 190))
        for i in range(5):
            tp.circle(316 + (i * 41) % 100, 118 + (i * 29) % 90, 2, fill=WHITE)
        tp.line([(364, 102), (364, 228)], 5, (180, 140, 90))
        tp.rect(28, 330, 452, 360, fill=(120, 80, 60))
        P.figura(tp, 152, 356, 1.12, AZ, pelo=(236, 230, 220), brazos=(24, 56), codos=(20, 46 + 8 * s), boca=0.7, falda=None, largo=False, pant=WHITE, borde=B)
        for d in (-1, 1):
            tp.ellipse(152 + d * 30 - 15, 356 - 142 * 1.12 - 8, 152 + d * 30 + 15, 356 - 142 * 1.12 + 8, fill=(255, 206, 70), outline=B, w=3)
        tp.line([(152, 356 - 142 * 1.12), (152, 356 - 70 * 1.12)], 5, RO)
        tp.rect(214, 282, 436, 300, fill=(170, 116, 70), outline=B, w=5, r=4)
        for x in (232, 418):
            tp.rect(x - 7, 300, x + 7, 356, fill=(170, 116, 70), outline=B, w=4)
        tp.poly([(250, 280), (340, 280), (352, 238), (262, 238)], fill=(255, 250, 236), outline=B, w=4)
        for i in range(4):
            tp.line([(264 - i * 2.4, 246 + i * 9), (346 - i * 2.4, 246 + i * 9)], 2, (140, 130, 150))
            P.nota(tp, 274 + i * 19, 264 - (i % 3) * 4, 0.4, B)
        tp.rect(392, 246, 406, 282, fill=(255, 250, 236), outline=B, w=3)
        tp.poly(P.suave([(399, 244), (391, 232), (399, 214 + 3 * s), (407, 232)]), fill=(255, 190, 70), outline=(230, 120, 40), w=2)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(180, 214, 244))
        for i in range(6):
            x = 28 + i * 71
            h = (150, 176, 140, 168, 156, 146)[i]
            tp.rect(x, 300 - h, x + 69, 302, fill=((236, 222, 200), (220, 206, 190))[i % 2], outline=B, w=3)
            tp.poly([(x - 1, 300 - h), (x + 10, 300 - h - 22), (x + 59, 300 - h - 22), (x + 70, 300 - h)], fill=(110, 120, 150), outline=B, w=3)
            for q in (14, 42):
                tp.rect(x + q, 300 - h + 18, x + q + 14, 300 - h + 46, fill=(120, 160, 200), outline=B, w=2)
        tp.rect(28, 300, 452, 360, fill=(200, 184, 170))
        q = 8 * math.sin(t * 5)
        for i, x in enumerate((84, 186, 288, 390)):
            P.figura(tp, x, 354 - 3 * abs(math.sin(t * 5 + i)), 0.94, AZ, pelo=((60, 40, 34), (150, 90, 50))[i % 2], brazos=(22, 150) if i == 0 else (28, 28), codos=(14, 10) if i == 0 else (90, 90), boca=0.9 if s > -0.4 else 0.4, falda=None, largo=False, pant=WHITE, paso_=q * (1 if i % 2 else -1), borde=B)
            y = 354 - 190 * 0.94
            tp.poly(P.suave([(x - 27, y + 8), (x - 26, y - 16), (x - 4, y - 32), (x + 18, y - 30), (x + 24, y - 14), (x + 27, y + 8)]), fill=RO, outline=B, w=4)
            tp.circle(x + 20, y - 4, 7, fill=AZ, outline=B, w=2)
        tp.line([(128, 344), (128, 96)], 6, B)
        o = 5 * s
        for i, c in enumerate((AZ, WHITE, RO)):
            tp.poly([(131 + i * 30, 98 + o * i * 0.4), (161 + i * 30, 98 + o * (i + 1) * 0.4), (161 + i * 30, 152 + o * (i + 1) * 0.4), (131 + i * 30, 152 + o * i * 0.4)], fill=c, outline=B, w=2)
        P.notas(tp, t, 250, 430, 118, 150, 4, B, 0.7)
    else:
        tp.rect(28, 82, 452, 360, fill=(110, 112, 130))
        for f_ in range(6):
            for i in range(6):
                tp.rect(28 + i * 74 - (f_ % 2) * 30 if i else 28, 84 + f_ * 46, min(452, 98 + i * 74 - (f_ % 2) * 30), 126 + f_ * 46, outline=(90, 92, 110), w=3)
        P.figura(tp, 240, 352, 1.12, AZ, pelo=(236, 230, 220), brazos=(44, 44), codos=(100, 100), boca=-0.9, falda=None, largo=False, pant=WHITE, borde=B)
        for d in (-1, 1):
            tp.ellipse(240 + d * 30 - 15, 352 - 142 * 1.12 - 8, 240 + d * 30 + 15, 352 - 142 * 1.12 + 8, fill=(255, 206, 70), outline=B, w=3)
        for i in range(7):
            x = 66 + i * 58
            tp.line([(x, 84), (x, 358)], 13, B)
            tp.line([(x, 84), (x, 358)], 7, (170, 176, 196))
        tp.rect(28, 100, 452, 116, fill=(170, 176, 196), outline=B, w=4)
        tp.rect(28, 326, 452, 342, fill=(170, 176, 196), outline=B, w=4)
""",size=68,sfx="boom",tit="La Marsellesa… ¡no es de Marsella! 🇫🇷😱",alts=("Un himno, una noche y un autor preso","El himno francés nació en la otra punta"),
 desc="Claude Joseph Rouget de Lisle, capitán de ingenieros, la compuso en Estrasburgo la noche del 25 al 26 de abril de 1792 como Canto de guerra para el ejército del Rin. Se hizo famosa en boca de los voluntarios de Marsella que llegaron a París ese verano. En 1793 él terminó preso.",q="¿Qué himno te eriza la piel?",tags="#lamarsellesa #himnos #francia #historiadelamusica #curiosidadesdeguitarra",tt={"v":"Pero unos","a":"el autor"})

v(630,"El Adagio de Albinoni no es de Albinoni","lacre","vals",
 "¡El Adagio de Albinoni no es de Albinoni! Lo escribió un musicólogo italiano, Remo Giazotto, y lo publicó en mil novecientos cincuenta y ocho, cuando Albinoni llevaba doscientos años muerto. Decía que lo había armado con un pedacito de partitura encontrado en Dresde. ¿Dónde está ese pedacito? ¡Nadie lo vio jamás! ¿Vos le creés?",
 ["EL ADAGIO","DE ALBINONI NO","ES DE ALBINONI"],"Lo escribio","de Albinoni","¿¡Y DE QUIÉN ES!?",
 [(None,90),("Decia que",107),("Donde esta",114)],[(None,"señala"),("de Albinoni","susto"),("Lo escribio","explica"),("muerto","susto"),("Decia que","explica"),("Nadie lo vio","susto"),("Vos le","señala")],
 [("Lo escribio","Decia que","REMO GIAZOTTO,","AÑO 1958"),("Decia que","Donde esta","¿UN PEDACITO","DE PARTITURA?"),("Donde esta","Vos le","JAMÁS LO","MOSTRÓ")],
 ("Vos le","¿Vos le","creés?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("d", "n"), 2.3)
    B = (70, 34, 24)
    P.tit(tp, w, ("DOS SIGLOS DESPUÉS", "SOLO UN PEDACITO", "¿Y DÓNDE ESTÁ?")[k], AC, m=44)
    s = math.sin(t * 2.2)
    tp.rect(40, 82, 440, 360, fill=(236, 218, 190))
    if k == 0:
        for d, x, nom, fe, c in ((0, 132, "ALBINONI", "MURIÓ EN 1751", (90, 120, 170)), (1, 348, "GIAZOTTO", "PUBLICÓ EN 1958", (70, 70, 80))):
            tp.rect(x - 74, 96, x + 74, 268, fill=(170, 116, 66), outline=B, w=5, r=4)
            tp.rect(x - 60, 110, x + 60, 254, fill=(214, 226, 226) if d else (226, 206, 170), outline=B, w=4)
            tp.poly(P.suave([(x - 52, 252), (x - 44, 218), (x, 204), (x + 44, 218), (x + 52, 252)]), fill=c, outline=B, w=4)
            if not d:
                for q in (-1, 1):
                    for j in range(4):
                        tp.circle(x + q * (30 + (j % 2) * 4), 150 + j * 17, 12, fill=(250, 246, 238), outline=B, w=3)
            tp.circle(x, 172, 31, fill=(244, 206, 170), outline=B, w=4)
            if d:
                tp.poly(P.suave([(x - 32, 168), (x - 30, 146), (x, 134), (x + 30, 146), (x + 32, 168), (x + 14, 152), (x - 14, 152)]), fill=(60, 44, 40), outline=B, w=3)
                for q in (-1, 1):
                    tp.circle(x + q * 11, 172, 9, outline=B, w=3)
            else:
                tp.poly(P.suave([(x - 34, 166), (x - 34, 142), (x, 128), (x + 34, 142), (x + 34, 166), (x + 14, 150), (x - 14, 150)]), fill=(250, 246, 238), outline=B, w=3)
            for q in (-1, 1):
                tp.circle(x + q * 11, 172, 3.4, fill=B)
            tp.arc(x, 180, 9, 20, 160, 3, B)
            tp.text(x, 292, nom, "arialblack", 23, AC)
            tp.text(x, 318, fe, "arialblack", 15.5, B)
        tp.line([(216, 182), (262, 182)], 7, AC)
        tp.poly([(258, 170), (276, 182), (258, 194)], fill=AC)
        tp.text(240, 342, "+ 207 AÑOS", "arialblack", 20, B)
    elif k == 1:
        x, y = 170, 218
        z = P.giro(x, y, 1, -5 + 2 * s)
        tp.poly([z(-92, -70), z(60, -76), z(74, -40), z(58, -14), z(80, 16), z(62, 44), z(70, 66), z(-20, 74), z(-44, 60), z(-90, 72)], fill=(255, 244, 214), outline=B, w=5)
        for i in range(5):
            tp.line([z(-78, -26 + i * 11), z(54, -26 + i * 11)], 2, (170, 140, 120))
        for i in range(5):
            a, b = z(-62 + i * 27, 8 - (i % 3) * 9)
            P.nota(tp, a, b, 0.72, B)
        X, Y = 330 + 8 * s, 230
        tp.line([(X + 44, Y + 46), (X + 86, Y + 94)], 18, B)
        tp.line([(X + 44, Y + 46), (X + 85, Y + 93)], 10, (170, 100, 60))
        tp.circle(X, Y, 62, fill=(226, 244, 250), outline=B, w=9)
        for i in range(5):
            tp.line([(X - 46, Y - 18 + i * 10), (X + 46, Y - 18 + i * 10)], 2.4, (170, 140, 120))
        P.nota(tp, X - 10, Y + 18, 1.2, B)
        tp.text(240, 336, "¿DRESDE, 1945?", "arialblack", 24, AC)
        P.notas(tp, t, 250, 420, 118, 152, 3, (190, 90, 60), 0.7)
    else:
        tp.rect(66, 118, 262, 318, fill=(190, 140, 84), outline=B, w=6, r=5)
        for j in range(3):
            y = 128 + j * 62
            ab = 26 if j == 1 else 0
            tp.rect(80 - ab * 0.3, y + ab * 0.3, 248 + ab * 0.3, y + 52 + ab * 0.3, fill=(214, 164, 104), outline=B, w=5, r=4)
            tp.rect(148, y + 22 + ab * 0.3, 180, y + 32 + ab * 0.3, fill=(250, 214, 110), outline=B, w=3, r=3)
        P.figura(tp, 350, 352, 1.08, (70, 70, 80), pelo=(60, 44, 40), brazos=(62 + 4 * s, 62 + 4 * s), codos=(82, 82), boca=0.0, falda=None, largo=False, pant=(60, 56, 66), lentes=True, borde=B)
        for i, (x, y) in enumerate(((290, 130), (416, 124))):
            tp.text(x, y + 6 * math.sin(t * 3 + i), "?", "arialblack", 54, AC)
        for i in range(4):
            u = (t * 0.3 + i / 4) % 1
            tp.circle(90 + i * 48 + 8 * math.sin(t + i), 114 - 24 * u, 3, fill=(170, 140, 110))
""",size=70,sfx="buzz",tit="El Adagio de Albinoni… ¡no es de Albinoni! 🤯🎻",alts=("El clásico barroco que se escribió en el siglo veinte","La partitura que nadie vio jamás"),
 desc="El Adagio en sol menor se publicó en 1958 firmado por Remo Giazotto, biógrafo de Tomaso Albinoni (1671-1751). Dijo que partía de un fragmento hallado en Dresde, pero nunca lo mostró, y la biblioteca no tiene registro. Hoy se considera obra de Giazotto.",q="¿Vos le creés?",tags="#adagio #albinoni #musicaclasica #misterios #curiosidadesdeguitarra",tt={"d":"Decía que","n":"Dónde está"})

v(631,"Una sola toma y quince minutos","naranja","rock",
 "¡El arpegio que todos aprendemos se grabó de una sola vez! Los Animals venían tocando La casa del sol naciente en cada show de su gira. Entraron al estudio, probaron el sonido, y listo: una toma, unos quince minutos. ¿El problema? Duraba más de cuatro minutos, y las radios pasaban temas de tres. ¡Fue número uno igual! ¿Lo sabés tocar?",
 ["ESTE ARPEGIO","SE GRABÓ EN","UNA SOLA TOMA"],"Los Animals","sola vez","¡A LA PRIMERA!",
 [(None,87),("listo",96),("El problema",117)],[(None,"señala"),("sola vez","susto"),("Los Animals","explica"),("listo","festeja"),("El problema","susto"),("Fue numero","festeja"),("Lo sabes","señala")],
 [("Los Animals","El problema","THE ANIMALS, 1964:","15 MINUTOS"),("El problema","Fue numero","DURABA MÁS","DE 4 MINUTOS"),("Fue numero","Lo sabes","¡NÚMERO 1","IGUAL!")],
 ("Lo sabes","¿Lo sabés","tocar?"),"der","persiana","notas","""
    k = P.fase(t, TT, ("p", "u"), 2.3)
    B = (64, 36, 24)
    P.tit(tp, w, ("TOMA 1… ¡Y LISTO!", "¡MUY LARGA, NENE!", "¡NÚMERO UNO!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 184))
        n = 6
        for i in range(n):
            y = 128 + i * 25
            g = (t * 5) % 10
            j = int(g)
            sec = (5, 3, 2, 1, 0, 1, 2, 3, 3, 3)
            on = sec[j % 8] == i
            tp.line([(52, y), (428, y)], 2.4 + i * 0.7, (150, 100, 60)) if not on else P.vibra(tp, 52, 428, y, 6 * (1 - g % 1), t, 3 + i * 0.7, (240, 110, 40))
        g = (t * 5) % 8
        for j, i in enumerate((5, 3, 2, 1, 0, 1, 2, 3)):
            x = 82 + j * 46
            y = 128 + i * 25
            on = int(g) == j
            tp.circle(x, y, 13 if on else 10, fill=(240, 110, 40) if on else (255, 206, 130), outline=B, w=3)
        for i, nm in enumerate(("Am", "C", "D", "F")):
            x = 90 + i * 100
            on = int(t * 5 / 8) % 4 == i
            tp.rect(x - 36, 288, x + 36, 336, fill=(240, 110, 40) if on else (255, 246, 230), outline=B, w=5, r=10)
            tp.text(x, 312, nm, "arialblack", 28, WHITE if on else B)
        tp.text(240, 104, "ARPEGIO EN SEIS", "arialblack", 18, B)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 184))
        for i, (tx, m_, c) in enumerate((("LO NORMAL", 3.0, (110, 190, 120)), ("LA CASA…", 4.5, (240, 90, 60)))):
            y = 138 + i * 78
            tp.text(48, y - 26, tx, "arialblack", 18, B, anchor="lm")
            tp.rect(46, y - 12, 434, y + 26, fill=WHITE, outline=B, w=4, r=8)
            q = m_ / 4.7
            tp.rect(50, y - 8, 50 + 380 * q * min(1, P.tramo(t, TT, "p", 1.0, 2.2) * 1.6 + 0.02), y + 22, fill=c, r=6)
            tp.text(424, y - 26, ("3:00", "4:30")[i], "arialblack", 20, c, anchor="rm")
        tp.rect(150, 262, 330, 350, fill=(170, 100, 60), outline=B, w=6, r=12)
        tp.circle(196, 308, 28, fill=(70, 48, 40), outline=B, w=4)
        for i in range(3):
            tp.arc(196, 308, 8 + i * 8, 0, 360, 2, (150, 110, 80))
        tp.rect(238, 280, 314, 306, fill=(255, 240, 190), outline=B, w=3, r=3)
        tp.line([(264 + 10 * s, 283), (264 + 10 * s, 303)], 4, (220, 50, 40))
        for x in (254, 298):
            tp.circle(x, 328, 10, fill=(255, 206, 110), outline=B, w=3)
        tp.text(388, 300 + 4 * s, "¡UFA!", "arialblack", 28, (210, 60, 40))
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 190, 110))
        P.rayos(tp, 240, 212, 106, 128, 22, (255, 230, 150), t, 11)
        tp.circle(240, 212, 92, fill=(255, 220, 90), outline=B, w=6)
        tp.text(240, 208, "1", "arialblack", 116, B)
        for i, x in enumerate((64, 114, 366, 416)):
            P.monigote(tp, x, 352 - 7 * abs(math.sin(t * 5 + i)), 0.86, ((70, 110, 180), (200, 70, 70), (90, 160, 110), (150, 90, 170))[i], pelo=((60, 40, 30), (120, 70, 40))[i % 2], brazos=(150, 150), boca=0.9, borde=B)
        tp.text(240, 340, "LONDRES, 1964", "arialblack", 18, B)
""",size=72,sfx="chime",tit="El arpegio que se grabó de una sola vez 🎸⏱️",alts=("Quince minutos de estudio y número uno","La casa del sol naciente, a la primera toma"),
 desc="The Animals grabaron The House of the Rising Sun en mayo de 1964, en Londres, en una sola toma y en unos 15 minutos: la tenían aceitada de tocarla en vivo. Duraba más de cuatro minutos, algo raro para la radio de la época, y fue número uno en el Reino Unido y en Estados Unidos.",q="¿Lo sabés tocar?",tags="#theanimals #houseoftherisingsun #arpegio #guitarraprincipiantes #curiosidadesdeguitarra",tt={"p":"El problema","u":"Fue número"})

v(632,"La canción de la servilleta","violeta","folk",
 "¡Esta canción nació en una servilleta, mirando un recital! Lori Lieberman, de unos veinte años, fue a escuchar a Don McLean, y sintió que le estaba cantando su propia vida. Anotó lo que sentía en una servilleta, y dos autores lo hicieron canción: Killing me softly. Roberta Flack la escuchó en un avión, ¡y la hizo número uno! ¿Qué canción cuenta tu vida?",
 ["NACIÓ EN UNA","SERVILLETA, EN","UN RECITAL"],"Lori","servilleta","¿¡EN SERIO!?",
 [(None,102),("Roberta",78),("numero uno",91)],[(None,"señala"),("servilleta","susto"),("Lori","explica"),("propia vida","susto"),("dos autores","explica"),("Roberta","explica"),("numero uno","festeja"),("Que cancion","señala")],
 [("Lori","dos autores","LORI LIEBERMAN,","1971"),("dos autores","Roberta","KILLING ME","SOFTLY"),("Roberta","Que cancion","ROBERTA FLACK","LA OYÓ EN UN AVIÓN")],
 ("Que cancion","¿Qué canción","cuenta tu vida?"),"izq","fundido","luces","""
    k = P.fase(t, TT, ("a", "r"), 2.3)
    P.tit(tp, w, ("¡ESA SOY YO!", "EN UNA SERVILLETA", "¡SUBILE EL VOLUMEN!")[k], AC, m=44)
    s = math.sin(t * 2.2)
    B = (24, 14, 44)
    if k == 0:
        tp.poly([(150, 84), (196, 84), (250, 268), (90, 268)], fill=(70, 52, 110))
        tp.rect(66, 264, 278, 288, fill=(120, 84, 70), outline=B, w=4)
        P.figura(tp, 166, 268, 0.82, (90, 130, 200), pelo=(70, 46, 36), boca=0.8 if s > -0.3 else 0.3, falda=None, largo=False, pant=(60, 60, 90), guita="acustica", borde=B)
        P.figura(tp, 360, 356, 1.06, (230, 110, 170), pelo=(130, 80, 50), brazos=(60, 60), codos=(100, 100), boca=0.4, borde=B)
        for i in range(4):
            u = (t * 0.4 + i / 4) % 1
            P.nota(tp, 210 + 110 * u, 176 - 34 * math.sin(math.pi * u) + 26 * u, 0.8, (255, 214, 120))
        P.corazon(tp, 360, 122 + 5 * s, 15, (255, 100, 130))
        for i in range(5):
            tp.circle(52 + i * 48, 330, 18, fill=((90, 60, 50), (150, 110, 70), (60, 44, 50))[i % 3], outline=B, w=4)
    elif k == 1:
        z = P.giro(226, 214, 1, -7)
        tp.poly([z(-130, -112), z(130, -112), z(130, 112), z(-130, 112)], fill=(255, 252, 246), outline=(200, 190, 220), w=5)
        for i in range(12):
            for d in (-1, 1):
                tp.circle(*z(-121 + i * 22, d * 103), 2.6, fill=(220, 210, 236))
        n = P.tramo(t, TT, "a", 3.0, 3.4) * 4
        for i, (tx, z_) in enumerate((("CANTABA MI VIDA", 21), ("CON SUS PALABRAS", 20), ("Y YO, AHÍ,", 24), ("SIN RESPIRAR", 23))):
            if n > i:
                tp.text(*z(0, -72 + i * 44), tx, "arialblack", z_, (90, 60, 150))
        i = min(3, int(n))
        q = z(-90 + 180 * (n % 1 if n < 4 else 1), -52 + i * 44)
        r = P.giro(q[0], q[1], 1, -52)
        tp.poly([r(0, 0), r(16, -9), r(104, -9), r(104, 9), r(16, 9)], fill=(255, 190, 70), outline=B, w=4)
        tp.poly([r(0, 0), r(16, -9), r(16, 9)], fill=(250, 226, 190), outline=B, w=3)
        tp.circle(396, 318, 34, fill=(250, 246, 255), outline=(200, 190, 220), w=5)
        tp.circle(396, 318, 24, fill=(120, 74, 50))
        tp.arc(434, 318, 14, -80, 80, 7, (250, 246, 255))
    else:
        tp.rect(34, 82, 446, 360, fill=(214, 226, 240))
        for i, x in enumerate((92, 372)):
            tp.rect(x - 34, 104, x + 34, 196, fill=(120, 190, 240), outline=(150, 160, 190), w=8, r=30)
            for dx, r in ((-10, 9), (4, 13), (16, 9)):
                tp.circle(x + dx + 6 * math.sin(t + i), 158, r, fill=WHITE)
        tp.rect(136, 206, 330, 360, fill=(90, 70, 140), outline=B, w=6, r=22)
        P.figura(tp, 234, 352, 1.14, (240, 120, 80), pelo=(40, 28, 32), piel=(150, 98, 70), brazos=(20, 20), codos=(8, 8), boca=0.5, ojos=False, borde=B, gira=0.3 * s)
        for i in range(9):
            a = math.radians(180 + i * 22.5)
            tp.circle(234 + 37 * math.cos(a), 352 - 180 * 1.14 + 33 * math.sin(a), 15, fill=(40, 28, 32))
        for d in (-1, 1):
            tp.ellipse(234 + d * 36 - 10, 352 - 172 * 1.14 - 16, 234 + d * 36 + 10, 352 - 172 * 1.14 + 16, fill=(255, 206, 70), outline=B, w=4)
        tp.arc(234, 352 - 176 * 1.14, 46, 190, 350, 8, (255, 206, 70))
        tp.rect(34, 312, 446, 360, fill=(120, 96, 180))
        for x in (52, 184, 316):
            tp.rect(x, 296, x + 112, 360, fill=(120, 96, 180), outline=B, w=5, r=12)
        P.notas(tp, t, 280, 340, 110, 180, 3, (120, 70, 180), 0.9)
        P.notas(tp, t + 1, 130, 180, 110, 180, 3, (120, 70, 180), 0.9)
""",size=74,sfx="magia",tit="Esta canción nació en… ¡una servilleta! 📝🎤",alts=("Fue a un recital y salió con un clásico","Killing me softly: la historia real"),
 desc="En noviembre de 1971, Lori Lieberman vio a Don McLean en el Troubadour de Los Ángeles y anotó en una servilleta lo que sentía. Con esas notas, Norman Gimbel y Charles Fox escribieron Killing Me Softly with His Song. Roberta Flack la descubrió en un avión y la llevó al número uno en 1973.",q="¿Qué canción cuenta tu vida?",tags="#killingmesoftly #robertaflack #donmclean #loriliebermann #curiosidadesdeguitarra",tt={"a":"Anotó","r":"Roberta"})
