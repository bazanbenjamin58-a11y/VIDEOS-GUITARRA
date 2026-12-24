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

v(633,"La guitarra que apareció en YouTube","naranja","rock",
 "¡Le robaron la guitarra, y apareció cuarenta y cinco años después en YouTube! Randy Bachman la perdió en un hotel de Toronto, en mil novecientos setenta y seis. Un fan la buscó comparando las vetas de la madera, hasta que la vio en un video: ¡la tocaba un músico en Tokio! ¿Cómo la recuperó? Le dio otra igualita. ¿Cuál es tu guitarra más querida?",
 ["SE LA ROBARON","Y APARECIÓ","EN YOUTUBE"],"Randy","en YouTube","¿¡EN SERIO!?",
 [(None,99),("la tocaba",119),("Le dio",88)],[(None,"señala"),("en YouTube","susto"),("Randy","explica"),("Un fan","explica"),("Tokio","susto"),("Le dio","festeja"),("Cual es","señala")],
 [("Randy","Un fan","TORONTO, 1976:","¡SE LA ROBARON!"),("Un fan","Como la","UN FAN COMPARÓ","LAS VETAS"),("Como la","Cual es","LA CAMBIÓ POR","OTRA IGUALITA")],
 ("Cual es","¿Cuál es tu","más querida?"),"izq","persiana","notas","""
    k = P.fase(t, TT, ("f", "c"), 2.3)
    B = (64, 36, 24)
    P.tit(tp, w, ("¡NO ESTÁ!", "¿VES LAS VETAS?", "¡TRATO HECHO!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(246, 214, 170))
        tp.rect(28, 326, 452, 360, fill=(176, 96, 70))
        tp.rect(56, 104, 172, 328, fill=(150, 90, 56), outline=B, w=6)
        tp.rect(76, 122, 152, 200, outline=(110, 62, 40), w=5)
        tp.rect(76, 216, 152, 312, outline=(110, 62, 40), w=5)
        tp.circle(156, 220, 8, fill=(255, 214, 110), outline=B, w=3)
        tp.text(114, 160, "214", "arialblack", 26, (255, 226, 170))
        tp.line([(246, 332), (274, 196), (302, 332)], 8, B)
        tp.line([(256, 286), (292, 286)], 8, B)
        tp.line([(254, 208), (274, 196), (294, 208)], 8, B)
        tp.text(274, 142 + 5 * s, "¿?", "arialblack", 58, (214, 60, 40))
        P.figura(tp, 384, 350, 1.06, (90, 120, 90), pelo=(120, 78, 44), barba=(120, 78, 44), brazos=(156, 156), codos=(40, 40), boca=-0.8, falda=None, largo=False, pant=(70, 80, 120), borde=B)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(120, 190, 200))
        for i, (x, tx) in enumerate(((140, "1976"), (340, "TOKIO"))):
            tp.rect(x - 84, 100, x + 84, 292, fill=WHITE, outline=B, w=5, r=6)
            tp.rect(x - 72, 112, x + 72, 256, fill=(226, 130, 50), outline=B, w=3)
            for j in range(9):
                p_ = [(x - 70 + q * 14, 120 + j * 16 + 7 * math.sin(q * 0.7 + j * 0.9) + (6 if 4 < q < 8 else 0) * (1 if j < 5 else -1)) for q in range(11)]
                tp.line([a for a in p_ if a[1] < 252], 3, (176, 84, 30))
            tp.ellipse(x + 6, 172, x + 34, 192, fill=(150, 66, 26))
            tp.text(x, 276, tx, "arialblack", 23, B)
        r_ = P.tramo(t, TT, "f", 2.2, 2.6)
        x = 104 + 216 * smooth(min(1, r_ * 1.4))
        tp.line([(x + 34, 226), (x + 66, 262)], 16, B)
        tp.circle(x + 6, 194, 42, outline=B, w=12)
        tp.circle(x + 6, 194, 42, outline=(255, 214, 90), w=6)
        tp.text(240, 328, "¡ES ELLA!" if r_ > 0.7 else "COMPARANDO…", "arialblack", 32, (200, 50, 40) if r_ > 0.7 else B)
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 184))
        tp.circle(240, 170, 74, fill=(226, 60, 60))
        P.figura(tp, 92, 352, 1.02, (90, 120, 90), pelo=(120, 78, 44), barba=(120, 78, 44), brazos=(20, 66), codos=(20, 20), boca=0.8, falda=None, largo=False, pant=(70, 80, 120), borde=B)
        P.figura(tp, 388, 352, 1.02, (40, 40, 50), pelo=(24, 20, 26), brazos=(66, 20), codos=(20, 20), boca=0.8, falda=None, largo=False, pant=(50, 60, 90), borde=B)
        o = 5 * s
        guitar(tp, 200, 288 + o, 0.36, -12, "acustica")
        guitar(tp, 280, 288 - o, 0.36, 12, "acustica")
        tp.arc(240, 140, 34, 200, 340, 7, B)
        for d in (-1, 1):
            x, y = 240 + d * 32, 129
            tp.poly([(x - 12, y - 6), (x + 12, y - 6), (x + d * 3, y + 12)], fill=B)
""",size=74,sfx="buzz",tit="Se la robaron… ¡y apareció en YouTube! 😱🎸",alts=("45 años después la encontró un fan","La guitarra que viajó de Toronto a Tokio"),
 desc="A Randy Bachman (The Guess Who, Bachman-Turner Overdrive) le robaron su Gretsch 6120 de 1957 de un hotel de Toronto en 1976. Un fan canadiense la reconoció por las vetas de la madera en un video del músico japonés Takeshi. El 1 de julio de 2022, en Tokio, se la cambió por una gemela.",q="¿Cuál es tu guitarra más querida?",tags="#randybachman #gretsch #guitarra #historias #curiosidadesdeguitarra",tt={"f":"Un fan","c":"Cómo la"})

v(634,"La mujer escondida detrás del guitarrista","azul","vals",
 "¡Detrás de este guitarrista hay una mujer escondida! Es El viejo guitarrista, de Picasso, que lo pintó con veintidós años. Le sacaron radiografías, y abajo aparecieron una mujer joven y hasta un animal: dos cuadros que tapó. ¿Y viste el detalle? Todo está pintado de azul… ¡menos la guitarra! Es lo único que tiene color. ¿Qué te hace sentir?",
 ["ATRÁS DE ESTE","GUITARRISTA HAY","UNA MUJER"],"Es El viejo","escondida","¿¡DÓNDE!?",
 [(None,114),("Le sacaron",111),("Y viste",80)],[(None,"señala"),("escondida","susto"),("Es El viejo","explica"),("Le sacaron","explica"),("mujer joven","susto"),("Y viste","explica"),("menos la","festeja"),("Que te","señala")],
 [("Es El viejo","Le sacaron","PICASSO,","22 AÑOS"),("Le sacaron","Y viste","RAYOS X: ABAJO","HABÍA UNA MUJER"),("Y viste","Que te","TODO AZUL MENOS","LA GUITARRA")],
 ("Que te","¿Qué te hace","sentir?"),"der","circulo","luces","""
    k = P.fase(t, TT, ("r", "d"), 2.3)
    B = (20, 34, 70)
    P.tit(tp, w, ("EL VIEJO GUITARRISTA", "¡HAY ALGUIEN ATRÁS!", "SOLO ELLA TIENE COLOR")[k], AC, m=42)
    s = math.sin(t * 2.0)

    def viejo(x, y, e, fondo, piel, ropa, lin, gui):
        z = lambda a, b: (x + a * e, y + b * e)
        tp.poly([z(-78, -118), z(78, -118), z(78, 118), z(-78, 118)], fill=fondo)
        tp.poly(P.suave([z(-56, 100), z(-60, 30), z(-52, -36), z(-20, -74), z(24, -66), z(50, -30), z(54, 30), z(40, 70), z(66, 104)]), fill=ropa, outline=lin, w=4 * e)
        tp.poly([z(-60, 112), z(-50, 74), z(10, 60), z(64, 92), z(66, 112)], fill=ropa, outline=lin, w=3 * e)
        q = P.giro(*z(4, 22), 0.44 * e, 0)
        g = P.giro(*z(2, 26), e, 52)
        for px_, py_, r in ((0, 14, 34), (0, -20, 26)):
            tp.circle(*g(px_, py_), r * e + 3 * e, fill=lin)
        tp.poly([g(-7, -110), g(7, -110), g(7, -30), g(-7, -30)], fill=gui[1], outline=lin, w=2.5 * e)
        for px_, py_, r in ((0, 14, 34), (0, -20, 26)):
            tp.circle(*g(px_, py_), r * e, fill=gui[0])
        tp.circle(*g(0, -10), 11 * e, fill=lin)
        for i in range(4):
            tp.line([g(-4 + i * 2.7, -106), g(-6 + i * 4, 28)], 1.4 * e, (240, 230, 210))
        tp.line([z(-46, -30), z(-62, 24), z(-16, 40 + 3 * s)], 15 * e, lin)
        tp.line([z(-46, -30), z(-62, 24), z(-16, 40 + 3 * s)], 10 * e, piel)
        tp.line([z(46, -26), z(68, -8), z(62, -36)], 14 * e, lin)
        tp.line([z(46, -26), z(68, -8), z(62, -36)], 9 * e, piel)
        c = P.giro(*z(-22, -72), e, -58)
        tp.ellipse(c(0, 0)[0] - 27 * e, c(0, 0)[1] - 22 * e, c(0, 0)[0] + 27 * e, c(0, 0)[1] + 22 * e, fill=piel, outline=lin, w=4 * e)
        tp.poly(P.suave([z(-10, -92), z(4, -80), z(6, -60), z(-6, -54), z(-4, -74), z(-16, -84)]), fill=(214, 224, 236), outline=lin, w=2.5 * e)
        tp.line([z(-40, -72), z(-32, -69)], 3 * e, lin)
        tp.poly(P.suave([z(-46, -62), z(-34, -50), z(-20, -52), z(-30, -34), z(-44, -44)]), fill=(214, 224, 236), outline=lin, w=2.5 * e)
    tp.rect(28, 82, 452, 360, fill=(232, 236, 244))
    if k == 0:
        tp.rect(140, 90, 340, 354, fill=(200, 160, 90), outline=B, w=6)
        viejo(240, 222, 1.02, (70, 120, 180), (150, 190, 220), (50, 86, 140), B, ((196, 130, 70), (150, 92, 50)))
        tp.text(396, 178, "PICASSO", "arialblack", 17, B)
        tp.text(396, 204, "1903-1904", "arialblack", 14, B)
        for i, x in enumerate((66, 104)):
            P.notas(tp, t + i, x - 20, x + 10, 160, 280, 2, (60, 110, 180), 0.8)
    elif k == 1:
        tp.rect(140, 90, 340, 354, fill=(40, 44, 60), outline=B, w=6)
        viejo(240, 222, 1.02, (30, 40, 62), (70, 86, 112), (46, 58, 84), (20, 26, 44), ((84, 96, 120), (70, 82, 106)))
        a = 0.5 + 0.5 * math.sin(t * 3)
        c = tuple(int(q) for q in P.lerp3((96, 116, 150), (214, 232, 250), a))
        tp.arc(262, 146, 32, 0, 360, 4, c)
        tp.line(P.suave([(228, 178), (226, 134), (244, 108), (280, 106), (300, 134), (300, 184)])[:-6], 5, c)
        for d in (-1, 1):
            tp.line([(262 + d * 12 - 5, 142), (262 + d * 12 + 5, 142)], 4, c)
        tp.arc(262, 152, 9, 20, 160, 3, c)
        tp.line([(262, 178), (262, 196), (220, 214), (212, 260)], 4, c)
        tp.line([(262, 196), (306, 214), (314, 260)], 4, c)
        for y in range(4):
            yy = 100 + ((y * 66 + t * 50) % 246)
            tp.line([(146, yy), (334, yy)], 2, (120, 220, 250))
        tp.text(396, 160, "RAYOS X", "arialblack", 20, AC)
        tp.line([(388, 184), (330, 166)], 6, AC)
        tp.poly([(334, 156), (316, 160), (330, 176)], fill=AC)
        tp.rect(40, 150, 126, 300, fill=(200, 206, 220), outline=B, w=5, r=8)
        tp.rect(52, 164, 114, 206, fill=(60, 200, 160), outline=B, w=3)
        for i in range(6):
            tp.circle(62 + (i % 3) * 21, 230 + (i // 3) * 24, 7, fill=((240, 90, 80), (255, 206, 90), (90, 170, 240))[i % 3], outline=B, w=2)
    else:
        tp.rect(140, 90, 340, 354, fill=(200, 160, 90), outline=B, w=6)
        viejo(240, 222, 1.02, (70, 120, 180), (150, 190, 220), (50, 86, 140), B, ((250, 150, 60), (190, 110, 50)))
        P.rayos(tp, 238, 250, 50, 62, 14, (255, 214, 90), t, 6)
        tp.line([(400, 146), (400, 224), (316, 246)], 8, AC)
        tp.poly([(322, 230), (296, 250), (326, 262)], fill=AC)
        tp.text(400, 124, "¡COLOR!", "arialblack", 20, AC)
        tp.text(84, 150, "TODO", "arialblack", 24, (60, 110, 180))
        tp.text(84, 182, "AZUL", "arialblack", 28, (60, 110, 180))
        P.corazon(tp, 84, 240 + 5 * s, 16, (60, 110, 180))
""",size=72,sfx="magia",tit="Atrás de este guitarrista… ¡hay una mujer escondida! 👁️🎨",alts=("El secreto que Picasso tapó con pintura","Lo único que tiene color es la guitarra"),
 desc="El viejo guitarrista, pintado por Pablo Picasso entre 1903 y 1904, está en el Art Institute of Chicago. Con rayos X y luz infrarroja aparecieron debajo una mujer joven, otra figura y un animal. En pleno período azul, la guitarra es lo único que sale de ese tono.",q="¿Qué te hace sentir?",tags="#picasso #elviejoguitarrista #arte #guitarra #curiosidadesdeguitarra",tt={"r":"Le sacaron","d":"Y viste"})

v(635,"La canción sin letra que prohibieron","rojo","rock",
 "¡Prohibieron esta canción, y no tiene ni una palabra! Se llama Rumble, es de Link Wray, y es pura guitarra. ¿Qué tenía de malo? En la calle, rumble quería decir pelea de pandillas, y varias radios tuvieron miedo de que armara lío. ¿Y ese sonido roto? Cuentan que agujereó el parlante con un lápiz. ¡Fue un éxito igual! ¿Qué tema subís al máximo?",
 ["LA PROHIBIERON","Y NO TIENE","NI UNA PALABRA"],"Se llama","ni una","¿¡POR QUÉ!?",
 [(None,117),("En la calle",106),("Y ese sonido",96)],[(None,"señala"),("ni una","susto"),("Se llama","explica"),("pelea","susto"),("Y ese sonido","explica"),("Fue un exito","festeja"),("Que tema","señala")],
 [("Se llama","En la calle","RUMBLE, 1958:","PURA GUITARRA"),("En la calle","Y ese sonido","RUMBLE = PELEA","DE PANDILLAS"),("Y ese sonido","Que tema","CON UN LÁPIZ","EN EL PARLANTE")],
 ("Que tema","¿Qué tema","subís al máximo?"),"der","barrido","luces","""
    k = P.fase(t, TT, ("p", "l"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("SIN LETRA… ¡PROHIBIDA!", "¿¿PELEA??", "UN LÁPIZ Y LISTO")[k], AC, m=42)
    s = math.sin(t * 2.6)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 224, 196))
        P.figura(tp, 134, 352, 1.08, (40, 40, 48), pelo=(28, 22, 24), brazos=(20, 20), codos=(20, 20), boca=0.0, falda=None, largo=False, pant=(60, 66, 90), guita="electrica", lentes=True, borde=B)
        x, y = 350, 226
        tp.poly(P.suave([(x - 74, y - 40), (x - 40, y - 76), (x + 40, y - 76), (x + 74, y - 40), (x + 74, y + 34), (x + 34, y + 62), (x - 34, y + 62), (x - 74, y + 34)]), fill=WHITE, outline=B, w=5)
        tp.poly([(x - 60, y + 40), (x - 92, y + 70), (x - 36, y + 58)], fill=WHITE, outline=B, w=5)
        tp.poly([(x - 60, y + 34), (x - 40, y + 54), (x - 30, y + 46), (x - 50, y + 26)], fill=WHITE)
        for i in range(3):
            tp.circle(x - 34 + i * 34, y - 8 + 6 * math.sin(t * 4 + i), 9, fill=(170, 160, 170))
        tp.circle(x, y - 6, 60, outline=(220, 40, 50), w=11)
        tp.line([(x - 42, y - 48), (x + 42, y + 36)], 11, (220, 40, 50))
        tp.text(x, 326, "0 PALABRAS", "arialblack", 25, B)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(120, 100, 130))
        tp.rect(44, 318, 446, 360, fill=(80, 70, 90))
        for f_ in range(5):
            for i in range(6):
                tp.rect(max(44, 46 + i * 70 - (f_ % 2) * 34), 86 + f_ * 46, min(446, 112 + i * 70 - (f_ % 2) * 34), 128 + f_ * 46, outline=(98, 80, 108), w=3)
        for d, c in ((-1, (40, 40, 50)), (1, (170, 50, 60))):
            for i in range(3):
                x = 245 + d * (56 + i * 53) + d * 4 * s
                P.monigote(tp, x, 352 - (i % 2) * 8, 0.94, c, pelo=((40, 28, 28), (120, 74, 44), (24, 20, 24))[i], brazos=(34, 70) if d < 0 else (70, 34), boca=-0.7, borde=B)
        tp.poly([(245 + (52 if i % 2 else 86) * 1.6 * math.cos(i * math.pi / 9), 146 + (30 if i % 2 else 50) * math.sin(i * math.pi / 9) * 1.1) for i in range(18)], fill=(255, 214, 70), outline=B, w=5)
        tp.text(245, 146, "RUMBLE", "arialblack", 28 + 2 * s, (200, 40, 40))
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 224, 196))
        tp.rect(70, 100, 318, 352, fill=(60, 50, 60), outline=B, w=7, r=10)
        tp.circle(194, 232, 98, fill=(200, 180, 160), outline=B, w=6)
        tp.circle(194, 232, 78, fill=(150, 130, 116), outline=B, w=3)
        tp.circle(194, 232, 28, fill=(80, 66, 66), outline=B, w=4)
        n = int(P.tramo(t, TT, "l", 2.4, 3.0) * 7.99)
        H = ((238, 176), (252, 238), (232, 290), (150, 180), (136, 238), (168, 298), (204, 160), (120, 200))
        for x, y in H[:n + 1]:
            tp.circle(x, y, 8, fill=(26, 18, 24))
            tp.line([(x - 12, y - 7), (x - 7, y - 3)], 2.4, (90, 72, 66))
            tp.line([(x + 7, y + 4), (x + 13, y + 9)], 2.4, (90, 72, 66))
        x, y = H[min(n, 7)]
        r = P.giro(x, y, 1, -38 + 4 * s)
        tp.poly([r(0, 0), r(20, -11), r(130, -11), r(130, 11), r(20, 11)], fill=(255, 190, 60), outline=B, w=4)
        tp.poly([r(0, 0), r(20, -11), r(20, 11)], fill=(250, 226, 190), outline=B, w=3)
        tp.rect(330, 262, 434, 350, fill=(255, 246, 230), outline=B, w=4, r=8)
        P.onda(tp, 338, 426, 306, 26, t, (220, 40, 50), 5, 0.11, 13)
""",size=72,sfx="boom",tit="La prohibieron… ¡y no tiene ni una palabra! 🚫🎸",alts=("El instrumental que asustó a las radios","Un lápiz, un parlante y un éxito"),
 desc="Rumble, de Link Wray and His Ray Men, salió en 1958. Varias radios de Estados Unidos, entre ellas de Nueva York y Boston, no la pasaban porque «rumble» era una pelea entre pandillas. Se cuenta que Wray agujereó el parlante con un lápiz para ensuciar el sonido.",q="¿Qué tema subís al máximo?",tags="#linkwray #rumble #rock #distorsion #curiosidadesdeguitarra",tt={"p":"En la calle","l":"Y ese sonido"})

v(636,"El tanque de agua que hizo un éxito","turquesa","rock",
 "¡Este guitarrista grababa con un tanque de agua! El estudio de Duane Eddy, en Phoenix, no tenía eco. Entonces fueron a un desarmadero, gritaron adentro de varios tanques, y compraron el que mejor sonaba. De un lado, un parlante; del otro, un micrófono. ¿El problema? ¡Cada mañana había que echar a los pájaros! ¿Dónde suena mejor tu guitarra?",
 ["GRABABA CON","UN TANQUE","DE AGUA"],"El estudio","tanque","¿¡CON QUÉ!?",
 [(None,130),("De un lado",87),("El problema",110)],[(None,"señala"),("tanque","susto"),("El estudio","explica"),("gritaron","festeja"),("De un lado","explica"),("Cada manana","susto"),("Donde suena","señala")],
 [("El estudio","De un lado","GRITARON EN","CADA TANQUE"),("De un lado","El problema","PARLANTE, TANQUE","Y MICRÓFONO"),("El problema","Donde suena","¡FUERA,","PÁJAROS!")],
 ("Donde suena","¿Dónde suena","mejor?"),"izq","persiana","notas","""
    k = P.fase(t, TT, ("l", "p"), 2.3)
    B = (20, 50, 56)
    P.tit(tp, w, ("¡HOLAAA!", "ECO GRATIS", "¡FUERA DE ACÁ!")[k], AC, m=46)
    s = math.sin(t * 2.6)
    ME, MO = (168, 180, 190), (130, 142, 154)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 220, 170))
        tp.rect(44, 316, 446, 360, fill=(226, 176, 120))
        tp.rect(250, 158, 440, 320, fill=ME, outline=B, w=6, r=30)
        for x in (300, 345, 390):
            tp.line([(x, 162), (x, 316)], 4, MO)
        tp.ellipse(236, 176, 304, 304, fill=(50, 56, 66), outline=B, w=6)
        P.figura(tp, 118, 352, 1.02, (200, 80, 60), pelo=(110, 70, 40), brazos=(26, 40), codos=(66, 90), boca=0.95 if s > -0.4 else 0.6, falda=None, largo=False, pant=(60, 80, 130), borde=B)
        for i in range(3):
            u = (t * 0.6 + i / 3) % 1
            tp.arc(160 + 60 * u, 206 + 20 * u, 14 + 24 * u, -50, 50, 6, (230, 90, 50))
        for i, (x, y, z) in enumerate(((330, 116, 30), (392, 130, 22), (426, 148, 15))):
            tp.text(x, y + 3 * math.sin(t * 3 + i), "HOLA", "arialblack", z, ((230, 90, 50), (240, 140, 100), (250, 180, 140))[i])
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(190, 226, 226))
        tp.rect(44, 322, 446, 360, fill=(160, 170, 170))
        tp.rect(128, 134, 362, 316, fill=ME, outline=B, w=7, r=70)
        tp.rect(146, 152, 344, 298, fill=(60, 74, 86), outline=B, w=4, r=56)
        for i in range(6):
            u = (t * 0.35 + i / 6) % 1
            x = 162 + 166 * u
            y = 224 + 52 * math.sin(u * math.pi * 5)
            tp.circle(x, y, 6 + 4 * (1 - u), fill=(255, 214, 90))
        for d in (0, 1):
            tp.line([(162 + q * 8.3, 224 + 52 * math.sin(q / 20 * math.pi * 5) * (1 if d == 0 else -1)) for q in range(21)], 3, (120, 200, 210))
        tp.rect(54, 176, 124, 280, fill=(80, 60, 60), outline=B, w=5, r=6)
        tp.circle(89, 206, 15, fill=(200, 190, 180), outline=B, w=4)
        tp.circle(89, 250, 23 + 1.5 * math.sin(t * 20), fill=(200, 190, 180), outline=B, w=4)
        tp.circle(89, 250, 9, fill=B)
        tp.line([(408, 246), (408, 320)], 7, B)
        tp.rect(376, 206, 420, 246, fill=(214, 220, 226), outline=B, w=5, r=18)
        for i in range(3):
            tp.line([(386 + i * 11, 212), (386 + i * 11, 240)], 3, MO)
        tp.text(245, 108, "7.500 LITROS", "arialblack", 23, B)
    else:
        tp.rect(44, 82, 446, 360, fill=(250, 226, 170))
        tp.circle(396, 124, 26, fill=(255, 206, 90))
        tp.rect(44, 316, 446, 360, fill=(226, 176, 120))
        tp.rect(230, 196, 430, 322, fill=ME, outline=B, w=6, r=36)
        for x in (290, 340, 386):
            tp.line([(x, 200), (x, 318)], 4, MO)
        for i in range(5):
            u = (t * 0.45 + i / 5) % 1
            x = 262 + i * 34 + 30 * u * (1 if i % 2 else -1)
            y = 190 - 84 * u
            f_ = 10 * math.sin(t * 16 + i)
            c = ((70, 130, 200), (230, 100, 80), (90, 90, 110))[i % 3]
            tp.poly([(x - 14, y - 2), (x - 28, y - 8), (x - 26, y + 5)], fill=c, outline=B, w=2.5)
            tp.ellipse(x - 16, y - 10, x + 12, y + 10, fill=c, outline=B, w=3)
            tp.circle(x + 12, y - 8, 9, fill=c, outline=B, w=3)
            tp.circle(x + 15, y - 10, 2.2, fill=WHITE)
            tp.poly([(x + 20, y - 11), (x + 30, y - 7), (x + 20, y - 4)], fill=(255, 190, 60), outline=B, w=2)
            tp.poly([(x - 9, y - 3), (x + 5, y - 3), (x - 4, y - 17 - f_)], fill=tuple(int(q_ + (255 - q_) * 0.35) for q_ in c), outline=B, w=2.5)
        q = 10 * s
        P.figura(tp, 118, 352, 1.02, (200, 80, 60), pelo=(110, 70, 40), brazos=(60, 112 + q), codos=(40, 0), boca=0.9, falda=None, largo=False, pant=(60, 80, 130), borde=B)
        a = math.radians(-28 - q)
        x0, y0 = 118 + 66, 352 - 160
        x1, y1 = x0 + 70 * math.cos(a), y0 + 70 * math.sin(a)
        tp.line([(x0 - 20, y0 + 10), (x1, y1)], 8, (150, 96, 56))
        z = P.giro(x1, y1, 1, math.degrees(a) + 90)
        tp.poly([z(-9, 6), z(9, 6), z(20, -30), z(-20, -30)], fill=(250, 206, 110), outline=B, w=3)
""",size=80,sfx="chime",tit="Grababa con… ¡un tanque de agua! 🛢️🎸",alts=("Gritaron adentro de cada tanque hasta encontrar el eco","El eco que había que limpiar de pájaros"),
 desc="El estudio de Phoenix donde grababa Duane Eddy no tenía cámara de eco. El productor Lee Hazlewood compró en un desarmadero un tanque de 2000 galones (unos 7500 litros), le puso un parlante en una punta y un micrófono en la otra. Así suena Rebel Rouser, de 1958. Eddy contaba que a la mañana había que espantar a los pájaros.",q="¿Dónde suena mejor tu guitarra?",tags="#duaneeddy #eco #reverb #twang #curiosidadesdeguitarra",tt={"l":"De un lado","p":"El problema"})

v(637,"La guitarra que nació de una mentira","verde","blues",
 "¡Esta guitarra a lunares nació de una mentira! Buddy Guy se iba a Chicago, y su mamá estaba enferma. Para animarla, le prometió volver en un Cadillac a lunares. Era mentira, y ella murió antes de que él se lo confesara. ¿Qué hizo entonces? Le pidió a Fender una guitarra a lunares, ¡y la toca en su honor! ¿A quién le dedicás tu música?",
 ["ESTA GUITARRA","NACIÓ DE UNA","MENTIRA"],"Buddy","mentira","¿¡CÓMO!?",
 [(None,80),("Para animarla",106),("Que hizo",161)],[(None,"señala"),("mentira","susto"),("Buddy","explica"),("Cadillac","festeja"),("murio","susto"),("Que hizo","explica"),("en su honor","festeja"),("A quien","señala")],
 [("Buddy","Para animarla","BUDDY GUY","SE IBA DE CASA"),("Para animarla","Que hizo","PROMETIÓ UN AUTO","A LUNARES"),("Que hizo","A quien","LUNARES","PARA MAMÁ")],
 ("A quien","¿A quién le","dedicás tu música?"),"izq","fundido","notas","""
    k = P.fase(t, TT, ("c", "f"), 2.3)
    B = (24, 60, 44)
    P.tit(tp, w, ("CHAU, MAMÁ…", "¡VUELVO EN ESTE!", "PARA VOS, MAMÁ")[k], AC, m=46)
    s = math.sin(t * 2.2)
    PI = (150, 98, 70)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(246, 230, 200))
        tp.rect(28, 330, 452, 360, fill=(170, 120, 80))
        tp.rect(46, 176, 62, 342, fill=(150, 96, 56), outline=B, w=4)
        tp.rect(52, 266, 280, 312, fill=(250, 246, 238), outline=B, w=5, r=8)
        tp.rect(268, 236, 284, 342, fill=(150, 96, 56), outline=B, w=4)
        tp.rect(70, 216, 136, 266, fill=WHITE, outline=B, w=4, r=14)
        tp.circle(112, 218, 29, fill=PI, outline=B, w=4)
        tp.poly(P.suave([(84, 222), (80, 196), (104, 184), (134, 190), (142, 214), (124, 200), (100, 204)]), fill=(120, 110, 110), outline=B, w=3)
        for d in (-1, 1):
            tp.circle(114 + d * 10, 218, 3.4, fill=B)
        tp.arc(114, 224, 9, 20, 160, 3, B)
        tp.poly(P.suave([(118, 262), (170, 238), (230, 246), (270, 264), (272, 306), (120, 306)]), fill=(120, 170, 210), outline=B, w=4)
        for i in range(4):
            tp.line([(146 + i * 32, 256), (146 + i * 32, 304)], 3, (160, 200, 232))
        P.figura(tp, 352, 352, 1.1, (90, 130, 190), pelo=(24, 20, 24), piel=PI, brazos=(62, 18), codos=(30, 6), boca=0.5, falda=None, largo=False, pant=(70, 70, 90), sombrero=(110, 74, 48), borde=B)
        tp.rect(392, 292, 446, 338, fill=(160, 100, 60), outline=B, w=4, r=5)
        tp.arc(419, 292, 12, 180, 360, 5, B)
        P.corazon(tp, 236, 150 + 5 * s, 17, (230, 80, 90))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(170, 220, 244))
        tp.circle(394, 128, 26, fill=(255, 214, 90))
        tp.rect(28, 300, 452, 360, fill=(120, 124, 134))
        for i in range(5):
            x = 40 + (i * 96 - t * 120) % 440
            if x < 400:
                tp.rect(x, 330, x + 48, 337, fill=(250, 226, 120))
        o = 3 * math.sin(t * 14)
        tp.poly(P.suave([(150, 214 + o), (178, 166 + o), (270, 162 + o), (306, 212 + o)]), fill=(200, 232, 244), outline=B, w=5)
        tp.poly([(58, 218 + o), (96, 212 + o), (150, 214 + o), (308, 212 + o), (410, 222 + o), (424, 246 + o), (424, 290 + o), (54, 290 + o), (50, 246 + o)], fill=(24, 24, 32), outline=B, w=6)
        tp.poly([(50, 246 + o), (44, 196 + o), (66, 214 + o), (104, 216 + o)], fill=(24, 24, 32), outline=B, w=5)
        for i in range(11):
            for j in range(3):
                x, y = 78 + i * 33 + (j % 2) * 16, 231 + j * 22 + o
                if x < 416:
                    tp.circle(x, y, 6.6, fill=WHITE)
        tp.circle(228, 192 + o, 23, fill=PI, outline=B, w=4)
        tp.poly(P.suave([(206, 184 + o), (212, 166 + o), (244, 166 + o), (250, 184 + o)]), fill=(24, 20, 24))
        for d in (-1, 1):
            tp.circle(232 + d * 8, 192 + o, 2.8, fill=B)
        tp.arc(233, 197 + o, 8, 10, 170, 3, B)
        for x in (124, 346):
            tp.circle(x, 296 + o * 0.4, 31, fill=(40, 40, 46), outline=B, w=5)
            tp.circle(x, 296 + o * 0.4, 15, fill=(214, 220, 228), outline=B, w=3)
        tp.circle(418, 246 + o, 9, fill=(255, 240, 180), outline=B, w=3)
    else:
        tp.rect(28, 82, 452, 360, fill=(30, 62, 78))
        tp.poly([(210, 82), (270, 82), (360, 356), (120, 356)], fill=(52, 96, 110))
        tp.ellipse(110, 330, 370, 366, fill=(76, 126, 130))
        P.figura(tp, 222, 350, 1.12, (240, 240, 244), pelo=(24, 20, 24), piel=PI, brazos=(20, 20), codos=(20, 20), boca=0.9 if s > -0.3 else 0.4, falda=None, largo=False, pant=(60, 66, 90), guita="electrica", sombrero=(230, 230, 236), borde=B)
        T_ = P.giro(222 + 4 * 1.12, 350 - 88 * 1.12, 0.37 * 1.12, 66)
        for px_, py_, r in ((-10, 40, 90), (30, 35, 82), (0, -25, 66), (-52, -85, 31), (42, -72, 27)):
            tp.circle(*T_(px_, py_), r * 0.41, fill=(24, 24, 32))
        for a, b in ((-60, 30), (-34, -40), (-70, 78), (-20, 104), (30, 104), (74, 72), (90, 24), (50, -62), (-52, -92), (-8, 56), (40, 40), (4, 10), (-34, 84), (44, -10)):
            tp.circle(*T_(a, b), 5.4, fill=WHITE)
        for i in range(6):
            u = (i - 2.5) / 2.5
            tp.line([T_(u * 8, -100), T_(u * 18, 66)], 1.2, (214, 220, 226))
        P.corazon(tp, 384, 132 + 6 * s, 20, (240, 90, 100))
        P.notas(tp, t, 60, 140, 120, 200, 3, (255, 220, 120), 0.9)
""",size=76,sfx="magia",tit="Esta guitarra nació de… ¡una mentira! 🖤⚪🎸",alts=("El Cadillac a lunares que nunca existió","Lunares para mamá"),
 desc="Buddy Guy contó que, al irse de Luisiana a Chicago, le prometió a su madre, que había sufrido un derrame, volver en un Cadillac a lunares. Sabía que no era cierto, y ella murió en 1968 sin que se lo aclarara. En su homenaje le pidió a Fender una Stratocaster a lunares, que es su marca hasta hoy.",q="¿A quién le dedicás tu música?",tags="#buddyguy #blues #stratocaster #fender #curiosidadesdeguitarra",tt={"c":"Para animarla","f":"Qué hizo"})

v(638,"El piano hecho con un bombardero","cian","lofi",
 "¡Este piano nació con pedazos de un bombardero! En la Segunda Guerra, Harold Rhodes les enseñaba música a soldados heridos que no podían levantarse. ¿Cómo metés un piano en una cama? Usó caños de aluminio de las alas de un avión, y armó uno chiquito, para la falda. De esa idea salió el Rhodes, ¡el del jazz y el soul! ¿Conocías su sonido?",
 ["ESTE PIANO","NACIÓ DE UN","BOMBARDERO"],"En la Segunda","bombardero","¿¡DE UN AVIÓN!?",
 [(None,109),("Uso canos",111),("De esa idea",87)],[(None,"señala"),("bombardero","susto"),("En la Segunda","explica"),("Como metes","susto"),("Uso canos","explica"),("chiquito","festeja"),("De esa idea","festeja"),("Conocias","señala")],
 [("En la Segunda","Uso canos","HAROLD RHODES","Y LOS HERIDOS"),("Uso canos","De esa idea","CAÑOS DE LAS ALAS","DE UN AVIÓN"),("De esa idea","Conocias","ASÍ NACIÓ","EL RHODES")],
 ("Conocias","¿Conocías","su sonido?"),"der","circulo","luces","""
    k = P.fase(t, TT, ("a", "r"), 2.3)
    P.tit(tp, w, ("CLASE EN LA CAMA", "DEL ALA AL PIANO", "FENDER RHODES")[k], AC, m=46)
    s = math.sin(t * 2.4)
    B = (12, 22, 40)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(206, 226, 226))
        tp.rect(34, 326, 446, 360, fill=(150, 176, 180))
        tp.rect(330, 104, 420, 176, fill=WHITE, outline=B, w=4)
        tp.rect(366, 116, 384, 164, fill=(230, 70, 80))
        tp.rect(351, 131, 399, 149, fill=(230, 70, 80))
        tp.rect(52, 180, 66, 344, fill=(180, 190, 200), outline=B, w=4)
        tp.rect(58, 280, 340, 318, fill=(236, 240, 246), outline=B, w=5, r=8)
        tp.rect(330, 236, 344, 344, fill=(180, 190, 200), outline=B, w=4)
        tp.rect(66, 208, 124, 282, fill=WHITE, outline=B, w=4, r=14)
        tp.poly(P.suave([(92, 282), (98, 246), (130, 236), (166, 250), (176, 284)]), fill=(120, 160, 200), outline=B, w=4)
        tp.circle(124, 206, 30, fill=(244, 206, 170), outline=B, w=4)
        tp.poly(P.suave([(94, 200), (96, 178), (124, 168), (152, 178), (154, 200), (124, 190)]), fill=WHITE, outline=B, w=3)
        for d in (-1, 1):
            tp.circle(128 + d * 10, 208, 3.4, fill=B)
        tp.arc(128, 214, 9, 10, 170, 3, B)
        tp.poly(P.suave([(150, 292), (190, 268), (270, 268), (326, 280), (326, 312), (150, 312)]), fill=(90, 140, 150), outline=B, w=4)
        tp.rect(166, 236, 300, 272, fill=(150, 90, 60), outline=B, w=5, r=5)
        n = int(t * 4) % 9
        for i in range(9):
            tp.rect(172 + i * 13.6, 246, 184 + i * 13.6, 268, fill=(255, 214, 90) if i == n else WHITE, outline=B, w=2)
        for d, x in ((0, 192), (1, 232)):
            tp.line([(150, 256 - 4 * d), (x + 6 * s, 246)], 13, B)
            tp.line([(150, 256 - 4 * d), (x + 6 * s, 246)], 8, (120, 160, 200))
            tp.circle(x + 6 * s, 246, 8, fill=(244, 206, 170), outline=B, w=3)
        P.notas(tp, t, 190, 300, 126, 214, 4, (20, 130, 160), 0.9)
        P.figura(tp, 392, 352, 0.96, (110, 120, 80), pelo=(90, 60, 40), brazos=(50, 20), codos=(30, 10), boca=0.6, falda=None, largo=False, pant=(90, 96, 70), borde=B)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(90, 150, 210))
        for x, y in ((90, 330), (380, 110), (420, 318)):
            for dx, r in ((-20, 13), (0, 19), (22, 12)):
                tp.circle(x + dx if 34 + r < x + dx < 446 - r else x, y, r, fill=(214, 232, 246))
        o = 4 * s
        VE, VO = (120, 134, 96), (92, 106, 74)
        tp.poly([(206, 160 + o), (254, 160 + o), (218, 92 + o), (182, 92 + o)], fill=VO, outline=B, w=4)
        tp.poly([(372, 150 + o), (404, 104 + o), (424, 104 + o), (414, 156 + o)], fill=VO, outline=B, w=4)
        tp.poly(P.suave([(64, 172 + o), (84, 146 + o), (150, 134 + o), (300, 138 + o), (408, 154 + o), (420, 166 + o), (300, 194 + o), (150, 202 + o), (84, 196 + o)]), fill=VE, outline=B, w=5)
        tp.poly(P.suave([(64, 172 + o), (82, 148 + o), (104, 144 + o), (104, 198 + o), (84, 196 + o)]), fill=(190, 226, 240), outline=B, w=4)
        tp.poly([(166, 178 + o), (246, 176 + o), (210, 262 + o), (160, 262 + o)], fill=VE, outline=B, w=5)
        for x in (150, 196):
            tp.line([(x - 10, 214 + o - 18 * math.cos(t * 30)), (x - 10, 214 + o + 18 * math.cos(t * 30))], 5, (230, 236, 240))
        tp.circle(300, 166 + o, 14, fill=WHITE, outline=B, w=3)
        tp.poly([(300 + (6 if i % 2 else 13) * math.sin(i * math.pi / 5), 166 + o - (6 if i % 2 else 13) * math.cos(i * math.pi / 5)) for i in range(10)], fill=(50, 90, 170))
        r_ = P.tramo(t, TT, "a", 2.2, 2.8)
        tp.poly([(236, 262), (252, 262), (252, 284), (262, 284), (244, 302), (226, 284), (236, 284)], fill=(255, 214, 90), outline=B, w=3)
        for i in range(8):
            h = 48 - i * 4
            if r_ * 9 > i:
                tp.rect(268 + i * 20, 330 - h, 282 + i * 20, 330, fill=(222, 230, 238), outline=B, w=3, r=4)
        tp.rect(258, 330, 434, 342, fill=(150, 90, 60), outline=B, w=3)
    else:
        tp.rect(34, 82, 446, 360, fill=(46, 40, 74))
        P.figura(tp, 240, 358, 1.06, (250, 160, 70), pelo=(40, 28, 30), piel=(150, 98, 70), brazos=(34, 34), codos=(56, 56), boca=0.6, lentes=True, ojos=False, falda=None, largo=False, pant=(50, 50, 70), borde=B, gira=0.25 * s)
        tp.rect(82, 256, 398, 326, fill=(26, 26, 32), outline=(190, 200, 214), w=5, r=10)
        tp.rect(82, 246, 398, 268, fill=(40, 40, 48), outline=(190, 200, 214), w=4, r=6)
        tp.text(240, 258, "Rhodes", "arialblack", 16, (226, 232, 240))
        n = int(t * 5) % 16
        for i in range(16):
            tp.rect(94 + i * 18.3, 278, 111 + i * 18.3, 318, fill=(120, 230, 250) if i in (n, (n + 4) % 16) else WHITE, outline=B, w=2)
        for i in range(15):
            if i % 7 not in (2, 6):
                tp.rect(105 + i * 18.3, 278, 116 + i * 18.3, 301, fill=B)
        tp.line([(112, 328), (98, 358)], 7, (190, 200, 214))
        tp.line([(368, 328), (382, 358)], 7, (190, 200, 214))
        P.notas(tp, t, 70, 160, 110, 220, 4, (120, 230, 250), 1.0)
        P.notas(tp, t + 1.2, 320, 420, 110, 220, 4, (255, 170, 220), 1.0)
""",size=80,sfx="chime",tit="Este piano nació de… ¡un bombardero! ✈️🎹",alts=("Del ala de un avión a la cama de un hospital","El piano del jazz empezó en la guerra"),
 desc="Durante la Segunda Guerra Mundial, Harold Rhodes daba clases a soldados convalecientes y diseñó un piano de falda con tubos de aluminio de bombarderos B-17: se llamó Xylette. Después de la guerra siguió con el Pre-Piano, y de ahí salió el Fender Rhodes que suena en el jazz, el soul y el funk.",q="¿Conocías su sonido?",tags="#rhodes #piano #jazz #soul #curiosidadesdeguitarra",tt={"a":"Usó ca","r":"De esa idea"})

v(639,"El baile contra la araña","naranja","folk",
 "¡Este baile era el remedio para la picadura de una araña! En Tarento, al sur de Italia, creían que si te picaba la tarántula tenías que bailar hasta sudar el veneno. Llamaban a los músicos, y le daban al violín y al pandero hasta que el picado reaccionaba. ¿Curaba? No, era una creencia. Pero de ahí salió la tarantela. ¿La bailaste en un casamiento?",
 ["SE BAILABA PARA","CURAR UNA","PICADURA"],"En Tarento","una arana","¿¡BAILANDO!?",
 [(None,100),("Llamaban",98),("Curaba",157)],[(None,"señala"),("una arana","susto"),("En Tarento","explica"),("sudar","susto"),("Llamaban","festeja"),("Curaba","explica"),("la tarantela","festeja"),("La bailaste","señala")],
 [("En Tarento","Llamaban","TARENTO: SUDAR","EL VENENO"),("Llamaban","Curaba","VIOLÍN Y PANDERO","HASTA CURARSE"),("Curaba","La bailaste","NO CURABA, PERO","¡QUÉ BAILE!")],
 ("La bailaste","¿La bailaste","alguna vez?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("m", "c"), 2.3)
    B = (64, 36, 24)
    P.tit(tp, w, ("¡AY! ¡ME PICÓ!", "¡MÁS RÁPIDO!", "¡LA TARANTELA!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(190, 226, 240))
        tp.circle(400, 120, 24, fill=(255, 214, 90))
        tp.rect(28, 290, 452, 360, fill=(230, 200, 110))
        for i in range(14):
            x = 38 + i * 31
            tp.line([(x, 300), (x + 4 * s, 268)], 4, (200, 160, 70))
            tp.ellipse(x + 4 * s - 5, 254, x + 4 * s + 5, 274, fill=(240, 206, 100), outline=(180, 130, 60), w=2)
        P.figura(tp, 346, 350 - 10 * abs(math.sin(t * 6)), 1.04, (236, 240, 244), pelo=(60, 40, 34), brazos=(140, 140), codos=(20, 20), boca=1.0, falda=None, largo=False, pant=(90, 110, 150), sombrero=(230, 190, 110), borde=B)
        x, y = 156, 296 + 3 * math.sin(t * 5)
        for d in (-1, 1):
            for i in range(4):
                a = (-62 + i * 34) + 5 * math.sin(t * 9 + i)
                r1 = math.radians(a)
                k1 = (x + d * (24 + 40 * math.cos(r1)), y - 20 + 46 * math.sin(r1) - 14)
                k2 = (x + d * (24 + 74 * math.cos(r1)), y + 36 + i * 5)
                tp.line([(x + d * 14, y - 4), k1, k2], 9, B)
                tp.line([(x + d * 14, y - 4), k1, k2], 4, (150, 96, 60))
        tp.ellipse(x - 38, y - 66, x + 38, y - 6, fill=(120, 74, 50), outline=B, w=5)
        for i in range(3):
            tp.arc(x, y - 30 - i * 11, 18 - i * 3, 200, 340, 4, (190, 130, 80))
        tp.circle(x, y + 4, 24, fill=(140, 90, 60), outline=B, w=5)
        for d in (-1, 1):
            tp.circle(x + d * 9, y - 1, 6.5, fill=WHITE, outline=B, w=2)
            tp.circle(x + d * 9 + 2, y - 1, 2.8, fill=B)
            tp.poly([(x + d * 4, y + 16), (x + d * 10, y + 14), (x + d * 7, y + 27)], fill=WHITE, outline=B, w=2)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 214, 160))
        tp.rect(28, 326, 452, 360, fill=(200, 130, 84))
        for i in range(3):
            tp.rect(56 + i * 140, 100, 146 + i * 140, 186, fill=(236, 186, 124), outline=(200, 140, 90), w=4)
        P.figura(tp, 94, 352, 0.98, (90, 60, 80), pelo=(50, 36, 34), brazos=(-60, 60), codos=(-30, 60), boca=0.6, falda=None, largo=False, pant=(60, 60, 80), borde=B)
        z = P.giro(128, 212, 1, -64)
        tp.ellipse(112, 196, 146, 230, fill=(170, 90, 50), outline=B, w=4)
        tp.line([(140, 208), (178, 190)], 7, B)
        o = 16 * math.sin(t * 12)
        tp.line([(108 + o, 178 + o * 0.5), (150 + o, 240 + o * 0.5)], 4, (250, 240, 214))
        P.figura(tp, 388, 352, 0.98, (190, 60, 60), pelo=(70, 44, 36), brazos=(150, 40), codos=(-10, 100), boca=0.8, borde=B)
        x, y = 336, 150 + 4 * math.sin(t * 12)
        tp.circle(x, y, 27, fill=(255, 240, 210), outline=B, w=5)
        for i in range(8):
            a = i * math.pi / 4 + t
            tp.circle(x + 27 * math.cos(a), y + 27 * math.sin(a), 5, fill=(255, 206, 70), outline=B, w=2)
        a = t * 5
        P.figura(tp, 240, 350 - 12 * abs(math.sin(t * 7)), 1.0, (236, 240, 244), pelo=(60, 40, 34), brazos=(120 + 24 * math.sin(a), 120 - 24 * math.sin(a)), codos=(30, 30), boca=0.9, falda=None, largo=False, pant=(90, 110, 150), paso_=9 * math.sin(a), borde=B)
        for i in range(5):
            u = (t * 0.9 + i / 5) % 1
            d = -1 if i % 2 else 1
            tp.poly(P.suave([(240 + d * (36 + 34 * u), 146 - 26 * u + 40 * u * u - 8), (240 + d * (36 + 34 * u) + 5, 146 - 26 * u + 40 * u * u + 2), (240 + d * (36 + 34 * u), 146 - 26 * u + 40 * u * u + 7), (240 + d * (36 + 34 * u) - 5, 146 - 26 * u + 40 * u * u + 2)]), fill=(90, 170, 230))
    else:
        tp.rect(28, 82, 452, 360, fill=(70, 70, 120))
        for i in range(9):
            x = 40 + i * 51
            y = 112 + 14 * math.sin(i * 0.8 + 0.4)
            if i:
                tp.line([(x - 51, 112 + 14 * math.sin((i - 1) * 0.8 + 0.4)), (x, y)], 3, B)
            tp.circle(x, y + 9, 8, fill=(255, 230, 140) if int(t * 3 + i) % 2 else (250, 190, 90), outline=B, w=2)
        tp.rect(28, 322, 452, 360, fill=(190, 120, 80))
        a = t * 5
        for j, x in enumerate((126, 330)):
            q = 10 * math.sin(a + j)
            y = 350 - 8 * abs(math.sin(a + j))
            P.figura(tp, x - 38, y, 0.92, ((250, 250, 252), (90, 160, 130))[j], pelo=((120, 70, 40), (50, 36, 34))[j], brazos=(150, 74), codos=(10, 0), boca=0.9, paso_=q, borde=B, falda="larga" if j == 0 else "corta")
            P.figura(tp, x + 42, y, 0.92, ((40, 40, 54), (200, 80, 70))[j], pelo=((40, 28, 28), (150, 100, 60))[j], brazos=(74, 150), codos=(0, 10), boca=0.9, falda=None, largo=False, pant=((40, 40, 54), (70, 80, 120))[j], paso_=-q, borde=B)
        P.notas(tp, t, 224, 242, 146, 196, 2, (255, 220, 120), 0.7)
""",size=70,sfx="boom",tit="Se bailaba para curar… ¡la picadura de una araña! 🕷️💃",alts=("Sudar el veneno a puro violín","El origen insólito de la tarantela"),
 desc="El tarantismo fue una creencia del sur de Italia, sobre todo de la zona de Tarento, entre los siglos dieciséis y diecisiete: la picadura de la tarántula se curaba bailando sin parar. Los médicos nunca encontraron base científica. De esa música nació la tarantela; el baile de curación hoy se conoce como pizzica.",q="¿La bailaste en un casamiento?",tags="#tarantela #italia #baile #historiadelamusica #curiosidadesdeguitarra",tt={"m":"Llamaban","c":"Curaba"})

v(640,"El león que se vendió por diez chelines","pizarra","reggae",
 "¡Vendió este éxito por diez chelines! Solomon Linda la grabó en Sudáfrica, en mil novecientos treinta y nueve. Se llamaba Mbube, que en zulú es león. En Estados Unidos entendieron cualquier cosa, y cantaron uimoué, uimoué. ¿Te suena? ¡El león duerme esta noche! Linda murió sin cobrar regalías, pero su familia hizo juicio, y arreglaron en dos mil seis. ¿La cantaste alguna vez?",
 ["VENDIÓ ESTE","ÉXITO POR DIEZ","CHELINES"],"Solomon","diez chelines","¿¡TAN POCO!?",
 [(None,94),("En Estados",117),("Linda murio",107)],[(None,"señala"),("diez chelines","susto"),("Solomon","explica"),("En Estados","susto"),("El leon duerme","festeja"),("Linda murio","explica"),("arreglaron","festeja"),("La cantaste","señala")],
 [("Solomon","En Estados","SOLOMON LINDA,","1939"),("En Estados","Linda murio","MBUBE SE VOLVIÓ","WIMOWEH"),("Linda murio","La cantaste","2006: LA FAMILIA","LLEGÓ A UN ACUERDO")],
 ("La cantaste","¿La cantaste","alguna vez?"),"der","persiana","hojas","""
    k = P.fase(t, TT, ("e", "l"), 2.3)
    B = TIZA
    P.tit(tp, w, ("MBUBE = LEÓN", "¿¿WIMOWEH??", "SU NOMBRE, POR FIN")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def leon(x, y, e, dor=False):
        n = 12
        for i in range(n):
            a = i * 2 * math.pi / n + 0.05 * s
            tp.circle(x + 50 * e * math.cos(a), y + 47 * e * math.sin(a), 21 * e, fill=(196, 100, 44), outline=TIZA, w=3)
        tp.circle(x, y, 53 * e, fill=(196, 100, 44))
        for d in (-1, 1):
            tp.circle(x + d * 35 * e, y - 35 * e, 14 * e, fill=(246, 184, 90), outline=TIZA, w=3)
        tp.circle(x, y, 43 * e, fill=(250, 196, 104), outline=TIZA, w=4)
        tp.ellipse(x - 22 * e, y + 4 * e, x + 22 * e, y + 35 * e, fill=(255, 232, 190))
        for d in (-1, 1):
            if dor:
                tp.arc(x + d * 17 * e, y - 11 * e, 8 * e, 10, 170, 4, (50, 34, 30))
            else:
                tp.circle(x + d * 17 * e, y - 9 * e, 5 * e, fill=(50, 34, 30))
        tp.poly([(x - 10 * e, y + 3 * e), (x + 10 * e, y + 3 * e), (x, y + 14 * e)], fill=(90, 50, 40))
        tp.line([(x, y + 13 * e), (x, y + 21 * e)], 3, (90, 50, 40))
        if dor:
            tp.arc(x, y + 17 * e, 8 * e, 20, 160, 3, (90, 50, 40))
        else:
            tp.ellipse(x - 9 * e, y + 20 * e, x + 9 * e, y + (24 + 7 * abs(s)) * e, fill=(170, 60, 60), outline=(90, 50, 40), w=2)
    PI = (120, 78, 56)
    if k == 0:
        leon(128, 200, 1.18)
        for i, x in enumerate((262, 330, 398)):
            P.figura(tp, x, 352, 0.86, ((230, 230, 236), (250, 206, 90), (230, 230, 236))[i], pelo=(40, 30, 32), piel=PI, brazos=(26, 26), codos=(30, 30), boca=0.95 if math.sin(t * 4 + i * 0.8) > -0.2 else 0.3, falda=None, largo=False, pant=(90, 100, 140), borde=B)
        tp.text(330, 128, "MBUBE…", "arialblack", 30 + 2 * s, (255, 206, 90))
        tp.text(128, 330, "SUDÁFRICA", "arialblack", 23, TIZA)
    elif k == 1:
        r_ = P.tramo(t, TT, "e", 2.4, 3.0)
        tp.text(240, 122, "UYIMBUBE", "arialblack", 40, (255, 206, 90))
        tp.text(240, 156, "«SOS UN LEÓN»", "arialblack", 20, TIZA)
        x = 240
        tp.line([(x, 176), (x, 214)], 7, TIZA)
        tp.poly([(x - 13, 208), (x + 13, 208), (x, 226)], fill=TIZA)
        tp.text(330, 200, "¿QUÉ DICE?", "arialblack", 18, (255, 150, 130))
        if r_ > 0.35:
            tp.text(240, 254, "WIMOWEH", "arialblack", 46 + 2 * s, (120, 226, 170))
        leon(104, 312, 0.52, True)
        for i in range(3):
            tp.text(158 + i * 22, 322 - i * 11 + 2 * s, "Z", "arialblack", 18 + i * 5, (180, 210, 255))
        P.notas(tp, t, 270, 420, 300, 345, 4, (255, 206, 90), 0.8)
    else:
        tp.rect(66, 96, 262, 350, fill=(246, 240, 224), outline=TIZA, w=4, r=4)
        tp.text(164, 124, "AUTOR:", "arialblack", 22, (60, 60, 70))
        r_ = P.tramo(t, TT, "l", 1.8, 2.6)
        tp.text(164, 160, "SOLOMON", "arialblack", 27, (40, 130, 90) if r_ > 0.4 else (200, 194, 184))
        tp.text(164, 192, "LINDA", "arialblack", 27, (40, 130, 90) if r_ > 0.4 else (200, 194, 184))
        for i in range(4):
            tp.line([(88, 222 + i * 20), (240, 222 + i * 20)], 3, (190, 184, 170))
        tp.circle(206, 316, 23, fill=(214, 60, 60))
        tp.text(206, 316, "2006", "arialblack", 14, WHITE)
        for i, (x, h) in enumerate(((312, 0.98), (392, 0.94))):
            P.figura(tp, x, 352, h, ((220, 90, 130), (90, 150, 210))[i], pelo=(36, 28, 32), piel=PI, brazos=((40, 150), (150, 40))[i], codos=(10, 10), boca=0.9, borde=B, panio=((250, 206, 90), None)[i])
""",size=72,sfx="buzz",tit="Vendió este éxito por… ¡diez chelines! 🦁💰",alts=("Entendieron mal la letra y fue un éxito mundial","El verdadero autor del león que duerme"),
 desc="Solomon Linda grabó Mbube («león» en zulú) en 1939 y cedió los derechos a la discográfica Gallo por diez chelines. De «uyimbube» salió el Wimoweh de The Weavers, y de ahí The Lion Sleeps Tonight. Linda murió en 1962 sin cobrar regalías. En 2006 sus herederos llegaron a un acuerdo que lo reconoce como coautor.",q="¿La cantaste alguna vez?",tags="#ellonduerme #wimoweh #solomonlinda #sudafrica #curiosidadesdeguitarra",tt={"e":"En Estados","l":"Linda muri"})
