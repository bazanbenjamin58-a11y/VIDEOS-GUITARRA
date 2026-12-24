v(472,"Cuando Dios no quiso escuchar las arpas","azul","epica",
 "¡Dios le dijo a su pueblo que no quería escuchar más sus arpas! En Amós cinco, la gente cantaba en el templo, y después estafaba a los pobres. Dios pidió otra música: que la justicia corra como un río. ¡Primero vivirlo, después cantarlo! ¿Qué canción te hace mejor persona?",
 ["DIOS DIJO: NO","QUIERO OÍR MÁS","SUS ARPAS"],"Amos","arpas","¡SILENCIO!",
 [(None,153),("pobres",137),("rio",133)],[(None,"señala"),("arpas","susto"),("Amos","explica"),("pobres","susto"),("justicia","festeja"),("Que cancion","señala")],
 [("Amos","pidio","AMÓS 5: CANTABAN","Y ESTAFABAN"),("pidio","Primero","QUE LA JUSTICIA","CORRA COMO UN RÍO"),("Primero","Que cancion","PRIMERO VIVIRLO,","DESPUÉS CANTARLO")],
 ("Que cancion","¿Qué canción te","hace mejor?"),"der","fundido","hojas","""
    c = (t % 6) / 6 if not TT else 0.5 + min(0.49, (t - TT["x"]) / 6) if t > TT["x"] else (t % 2.9) / 6
    b_ = c >= 0.5
    P.tit(tp, w, "ESTO NO…" if not b_ else "¡ESTO SÍ!", (200, 50, 50) if not b_ else (24, 120, 190), m=44)
    B = (30, 40, 66)
    if not b_:
        tp.rect(28, 80, 452, 362, fill=(236, 226, 206))
        for x in (44, 404):
            tp.rect(x, 96, x + 34, 340, fill=(214, 196, 164), outline=B, w=4)
            for d in (10, 20):
                tp.line([(x + d, 110), (x + d, 326)], 3, (190, 170, 136))
        tp.rect(28, 330, 452, 362, fill=(190, 164, 124))
        for k, x in enumerate((116, 178)):
            y = 350 - 2 * abs(math.sin(t * 5 + k))
            ro = ((150, 60, 80), (70, 110, 90))[k]
            tp.poly(P.suave([(x - 19, y - 92), (x + 19, y - 92), (x + 27, y - 8), (x - 27, y - 8)], 4), fill=ro, outline=B, w=4)
            tp.circle(x, y - 112, 21, fill=(226, 180, 140), outline=B, w=4)
            tp.poly(P.suave([(x - 22, y - 112), (x - 18, y - 132), (x + 16, y - 134), (x + 22, y - 112), (x, y - 121)]), fill=((60, 40, 30), (120, 80, 50))[k])
            for d in (-7, 7):
                tp.circle(x + d, y - 114, 2.8, fill=B)
            tp.ellipse(x - 6, y - 106, x + 6, y - 102 + 6 * abs(math.sin(t * 7 + k)), fill=(140, 40, 40), outline=B, w=2)
            ax, ay = x + 8, y - 54
            tp.line([(ax - 20, ay + 22), (ax - 20, ay - 24), (ax - 6, ay - 32)], 7, (214, 150, 60))
            tp.line([(ax - 20, ay + 22), (ax + 18, ay + 10), (ax + 14, ay - 28), (ax - 6, ay - 32)], 7, (214, 150, 60))
            for i in range(4):
                tp.line([(ax - 14 + i * 8, ay + 19 - i * 2), (ax - 13 + i * 7, ay - 28)], 2, B)
            q = 5 * math.sin(t * 9 + k)
            tp.line([(x + 17, y - 84), (x + 30, y - 60), (x + 12, y - 52 + q)], 11, B)
            tp.line([(x + 17, y - 84), (x + 30, y - 60), (x + 12, y - 52 + q)], 6, (226, 180, 140))
        for i in range(4):
            u = (t * 0.5 + i / 4) % 1
            x = 208 + 78 * u
            P.nota(tp, x, 230 - 40 * u + 9 * math.sin(u * 8 + i), 0.85 * (1 - 0.35 * u), P.lerp3((200, 120, 40), (190, 180, 160), u))
        g = 1 + 0.04 * math.sin(t * 6)
        x, y = 344, 206
        tp.circle(x, y, 60 * g, fill=WHITE, outline=(210, 50, 50), w=11)
        tp.poly([(x - 32, y - 12), (x - 16, y - 12), (x + 4, y - 30), (x + 4, y + 30), (x - 16, y + 12), (x - 32, y + 12)], fill=B)
        for s in (-1, 1):
            tp.line([(x + 14, y - 12 * s), (x + 34, y + 12 * s)], 8, (210, 50, 50))
    else:
        tp.rect(28, 80, 452, 362, fill=(186, 226, 250))
        tp.poly([(28, 230), (110, 150), (170, 206), (250, 130), (330, 206), (390, 160), (452, 222), (452, 300), (28, 300)], fill=(130, 160, 190))
        tp.poly([(28, 246), (150, 226), (250, 240), (360, 222), (452, 244), (452, 362), (28, 362)], fill=(140, 200, 110))
        rio = [(236, 222), (260, 222), (300, 262), (250, 292), (330, 330), (370, 362), (120, 362), (150, 326), (196, 292), (214, 258)]
        tp.poly(P.suave(rio, 5), fill=(70, 160, 230), outline=(40, 110, 180), w=4)
        for i in range(7):
            u = (t * 0.5 + i / 7) % 1
            y = 234 + 118 * u
            x = 246 + 16 * math.sin(u * 5 + 0.6) - 4 * u
            a = 8 + 44 * u
            tp.line([(x - a, y), (x - a * 0.4, y - 4), (x + a * 0.2, y + 1), (x + a * 0.7, y - 3)], 3, (220, 242, 255))
        bal = 5 * math.sin(t * 2.2) * max(0, 1 - (c - 0.5) * 2.4)
        z = P.giro(240, 150, 1, bal)
        tp.line([(240, 146), (240, 224)], 11, B)
        tp.line([(240, 148), (240, 222)], 6, (250, 200, 80))
        tp.poly([(210, 230), (270, 230), (258, 218), (222, 218)], fill=(250, 200, 80), outline=B, w=4)
        tp.line([z(-84, 0), z(84, 0)], 12, B)
        tp.line([z(-82, 0), z(82, 0)], 6, (250, 200, 80))
        tp.circle(240, 142, 10, fill=(250, 200, 80), outline=B, w=4)
        for d in (-1, 1):
            p = z(d * 82, 0)
            for e in (-1, 1):
                tp.line([p, (p[0] + e * 28, p[1] + 48)], 3, B)
            tp.poly(P.suave([(p[0] - 34, p[1] + 48), (p[0] + 34, p[1] + 48), (p[0] + 18, p[1] + 66), (p[0] - 18, p[1] + 66)]), fill=(250, 200, 80), outline=B, w=4)
            if d < 0:
                P.corazon(tp, p[0], p[1] + 32, 13, (230, 60, 80))
            else:
                P.nota(tp, p[0] - 4, p[1] + 42, 0.8, (60, 90, 170))
        P.monigote(tp, 72, 352, 0.72, (150, 60, 80), pelo=(60, 40, 30), brazos=(110, 40), boca=1)
        P.monigote(tp, 408, 352, 0.72, (70, 110, 90), pelo=(120, 80, 50), brazos=(40, 110), boca=1)
""",size=66,sfx="boom",tit="Dios dijo: no quiero oír más sus arpas 🤫⚖️",alts=("La canción que Dios sí quería escuchar","Amós y los músicos que cantaban de mentira"),
 desc="En Amós 5:23-24, Dios le dice al pueblo: «Quita de mí la multitud de tus cantares, pues no escucharé las salmodias de tus instrumentos. Pero corra el juicio como las aguas, y la justicia como impetuoso arroyo».",q="¿Qué canción te hace mejor persona?",tags="#amos #biblia #justicia #adoracion #curiosidadesdeguitarra",tt={'x': 'otra musica'})

v(473,"La receta de Santiago para cada ánimo","turquesa","pop",
 "¡La Biblia trae una receta para cada estado de ánimo! Santiago cinco lo resume en dos preguntas. ¿Estás triste? Orá. ¿Estás contento? Cantá. ¡Así de simple! Se lo escribió a gente que vivía lejos de su casa, y sufría. ¿Hoy a vos qué te toca, orar o cantar?",
 ["¿TRISTE O FELIZ?","LA BIBLIA TIENE","LA RECETA"],"Santiago","receta","¡TOMÁ NOTA!",
 [(None,102),("contento",121),("lejos",106)],[(None,"señala"),("receta","festeja"),("Santiago","explica"),("Canta","festeja"),("lejos","explica"),("Hoy","señala")],
 [("Santiago","contento","¿TRISTE? ORÁ.","SANTIAGO 5:13"),("contento","lejos","¿CONTENTO?","¡CANTÁ!"),("lejos","Hoy","PARA GENTE LEJOS","DE SU CASA")],
 ("Hoy","¿Orar","o cantar?"),"izq","persiana","notas","""
    B = (30, 40, 50)
    c = P.tramo(t, TT, "x", 2.1, 4.6) / 5
    f = smooth(min(1, max(0, (c - 0.42) / 0.1))) * (1 - smooth(min(1, max(0, (c - 0.92) / 0.08))))
    P.tit(tp, w, "1 POR DÍA", AC, m=40)
    x, y = 122, 176
    tp.rect(46, 92, 200, 268, fill=P.lerp3((206, 220, 240), (255, 240, 180), f), outline=B, w=4, r=18)
    if f > 0.5:
        P.rayos(tp, x, y, 56, 68, 14, (255, 200, 60), t, 6)
    else:
        for i in range(5):
            u = (t * 1.3 + i * 0.23) % 1
            yy = 110 + 146 * u
            tp.line([(66 + i * 28, yy), (62 + i * 28, yy + 12)], 4, (120, 160, 220))
    P.carita(tp, x, y, 46 + 2 * math.sin(t * 5), P.lerp3((150, 190, 240), (255, 214, 80), f), feliz=2 * f - 1)
    if f < 0.3:
        u = (t * 0.8) % 1
        gx, gy = x + 20, y + 4 + 34 * u
        tp.poly(P.suave([(gx, gy - 9), (gx - 6, gy + 2), (gx, gy + 8), (gx + 6, gy + 2)]), fill=(70, 140, 230), outline=B, w=2)
    tp.poly([(216, 92), (430, 84), (438, 346), (224, 356)], fill=(255, 254, 248), outline=B, w=5)
    tp.text(256, 118, "Rp/", "arialblack", 29, AC)
    tp.line([(292, 122), (416, 118)], 3, (190, 200, 206))
    tp.line([(234, 142), (420, 136)], 3, (190, 200, 206))
    a, b_ = min(1, max(0, c / 0.14)), min(1, max(0, (c - 0.46) / 0.14))
    for k, (y0, l1, l2, u, col) in enumerate(((172, "¿TRISTE?", "ORÁ", a, (60, 110, 190)), (246, "¿CONTENTO?", "CANTÁ", b_, (220, 120, 20)))):
        tp.text(326, y0, l1, "arialblack", 23, B)
        if u > 0.4:
            e = smooth(min(1, (u - 0.4) / 0.6))
            tp.rect(326 - 66 * e, y0 + 17, 326 + 66 * e, y0 + 51, fill=col, outline=B, w=3, r=9)
            if e > 0.8:
                tp.text(326, y0 + 34, l2, "arialblack", 25, WHITE)
    tp.line(P.suave([(262, 336), (276, 318), (290, 338), (304, 320), (322, 334), (344, 322)])[:28], 4, (60, 80, 150))
    tp.text(388, 330, "St 5:13", "arialblack", 17, B)
    if f > 0.5:
        P.notas(tp, t, 60, 190, 262, 110, 3, (220, 120, 20), 0.7)
    yy = 322 + 3 * math.sin(t * 3)
    for k, col in enumerate(((240, 90, 90), (90, 170, 230))):
        z = P.giro(84 + k * 78, yy, 1, -24 + 40 * k)
        tp.line([z(-22, 0), z(22, 0)], 32, B)
        tp.line([z(-22, 0), z(0, 0)], 25, col)
        tp.line([z(0, 0), z(22, 0)], 25, WHITE)
        tp.rect(z(-3, 0)[0] - 1, z(0, -11)[1], z(3, 0)[0], z(0, 11)[1], fill=WHITE)
        P.nota(tp, z(15, 7)[0], z(15, 7)[1], 0.34, B)
""",size=66,sfx="magia",tit="La Biblia trae una receta para cada ánimo 📝🎶",alts=("¿Triste? Orá. ¿Contento? Cantá.","La receta más corta de Santiago"),
 desc="Santiago 5:13 dice: «¿Está alguno entre vosotros afligido? Haga oración. ¿Está alguno alegre? Cante alabanzas». La carta está dirigida a creyentes que vivían dispersos, lejos de su tierra.",q="¿Hoy a vos qué te toca, orar o cantar?",tags="#santiago5 #biblia #orar #cantar #curiosidadesdeguitarra",tt={'x': 'Estas contento'})

v(474,"La ciudad que se quedó sin música","violeta","lofi",
 "¡En la Biblia, una ciudad se queda sin ninguna música! En Apocalipsis dieciocho cae Babilonia, que se creía intocable. Un ángel anuncia: nunca más se va a oír arpa, flauta ni trompeta en vos. ¡Así suena el final! ¿Aguantarías un día entero sin música?",
 ["LA CIUDAD QUE","SE QUEDÓ SIN","NADA DE MÚSICA"],"Apocalipsis","ninguna","¡APAGÓN!",
 [(None,154),("angel",112),("final",149)],[(None,"señala"),("ninguna","susto"),("Apocalipsis","explica"),("angel","explica"),("final","susto"),("Aguantarias","señala")],
 [("Apocalipsis","angel","APOCALIPSIS 18:","CAE BABILONIA"),("angel","Asi suena","NI ARPA, NI FLAUTA,","NI TROMPETA"),("Asi suena","Aguantarias","EL FINAL SUENA","A SILENCIO")],
 ("Aguantarias","¿Un día sin","música?"),"der","fundido","luces","""
    B = (18, 12, 30)
    c = P.tramo(t, TT, "x", 1.08, 6) / 6
    ap = min(1, max(0, (c - 0.18) / 0.5))
    fin = ap >= 1
    P.tit(tp, w, "BABILONIA: ON" if ap < 0.05 else ("APAGÁNDOSE…" if not fin else "BABILONIA: OFF"), AC if not fin else (150, 140, 170), m=41)
    tp.rect(34, 82, 446, 360, fill=P.lerp3((92, 44, 120), (28, 24, 44), ap))
    tp.circle(384, 124, 23, fill=P.lerp3((255, 236, 190), (120, 116, 140), ap))
    ed = ((40, 96, 150), (102, 72, 206), (164, 110, 176), (270, 96, 188), (330, 66, 226), (384, 58, 160))
    n = 0
    for k, (x, a, h) in enumerate(ed):
        y = 330 - h
        col = P.lerp3(((196, 110, 70), (70, 100, 180), (180, 90, 110), (200, 130, 70), (80, 110, 190), (170, 90, 90))[k], (52, 48, 70), ap)
        tp.rect(x, y, x + a, 332, fill=col, outline=B, w=4)
        for i in range(int(a // 22) + 1):
            xx = x + 2 + i * (a - 14) / max(1, int(a // 22))
            tp.rect(xx, y - 11, xx + 11, y + 2, fill=col, outline=B, w=3)
        if k == 2:
            tp.poly([(x + 28, 332), (x + 28, 262)] + [(x + 52 - 24 * math.cos(math.pi * j / 8), 262 - 24 * math.sin(math.pi * j / 8)) for j in range(9)] + [(x + 78, 262), (x + 78, 332)], fill=P.lerp3((255, 206, 100), (30, 26, 46), ap), outline=B, w=4)
        for r in range(int(h // 42)):
            for i in range(int(a // 30)):
                if k == 2 and r < 2:
                    continue
                on = ((n * 37) % 23) / 23 > ap
                n += 1
                wx, wy = x + 14 + i * 28, 312 - r * 38
                if wy - 22 > y + 12:
                    tp.rect(wx, wy - 22, wx + 14, wy, fill=(255, 222, 120) if on else (30, 26, 46), outline=B, w=2, r=3)
    tp.rect(34, 330, 446, 360, fill=P.lerp3((110, 64, 90), (34, 30, 50), ap))
    for i in range(7):
        x = 62 + i * 58
        if ap < i / 8:
            u = (t * 0.4 + i * 0.31) % 1
            e = min(1, u * 5, (1 - u) * 5)
            if e > 0.2:
                P.nota(tp, x, 210 - 80 * u, 0.8 * e, ((255, 206, 90), (255, 140, 200), (140, 220, 255))[i % 3])
        else:
            z = P.giro(x, 352, 0.62, 78)
            tp.ellipse(z(0, 0)[0] - 7, z(0, 0)[1] - 5, z(0, 0)[0] + 7, z(0, 0)[1] + 5, fill=(110, 104, 130))
            tp.line([z(8, 0), z(8, -36)], 4, (110, 104, 130))
    sw = 238
    tp.rect(sw - 25, 92, sw + 25, 152, fill=(236, 232, 244), outline=B, w=4, r=8)
    d = -9 if ap < 0.02 else 9
    tp.rect(sw - 10, 104, sw + 10, 140, fill=(120, 116, 136), outline=B, w=3, r=5)
    tp.rect(sw - 8, 122 + d - 8, sw + 8, 122 + d + 8, fill=(120, 230, 140) if ap < 0.02 else (230, 90, 100), outline=B, w=3, r=4)
    if fin:
        k = int(t * 2) % 4
        for i in range(k):
            tp.circle(214 + i * 24, 190, 6, fill=(170, 160, 190))
""",size=66,sfx="boom",tit="La ciudad que se quedó sin nada de música 🌃🔇",alts=("Así suena el final en Apocalipsis","Ni arpa, ni flauta, ni trompeta"),
 desc="Apocalipsis 18:22 anuncia la caída de Babilonia así: «Voz de arpistas, de músicos, de flautistas y de trompeteros no se oirá más en ti». El silencio es la señal de que todo terminó.",q="¿Aguantarías un día entero sin música?",tags="#apocalipsis #babilonia #biblia #silencio #curiosidadesdeguitarra",tt={'x': 'nunca mas'})

v(475,"La orquesta que tocaba detrás de una reja","oro","vals",
 "¡La mejor orquesta de Venecia tocaba escondida detrás de una reja! Eran chicas criadas en un hogar para huérfanos, la Pietà. Su profe de violín era un cura pelirrojo: Antonio Vivaldi. Iba gente de toda Europa a escucharlas, ¡sin poder verles la cara! ¿Qué instrumento hubieras tocado vos ahí?",
 ["LA MEJOR","ORQUESTA TOCABA","TRAS UNA REJA"],"Eran","escondida","¡ESCONDIDAS!",
 [(None,108),("Vivaldi",91),("Europa",142)],[(None,"señala"),("escondida","susto"),("Eran","explica"),("Vivaldi","explica"),("Europa","festeja"),("Que instrumento","señala")],
 [("Eran","profe","HOGAR DE LA PIETÀ,","VENECIA"),("profe","Iba gente","VIVALDI, EL CURA","PELIRROJO"),("Iba gente","Que instrumento","LAS ESCUCHABAN","SIN VERLAS")],
 ("Que instrumento","¿Qué hubieras","tocado vos?"),"izq","persiana","notas","""
    P.tit(tp, w, "CONCIERTO SECRETO", AC, m=37)
    B = (24, 18, 14)
    tp.rect(34, 82, 446, 360, fill=(96, 64, 50))
    tp.rect(110, 92, 436, 262, fill=(40, 26, 30), outline=(214, 160, 70), w=7, r=6)
    tp.rect(116, 98, 430, 256, fill=P.lerp3((70, 44, 40), (96, 62, 46), 0.5 + 0.5 * math.sin(t * 2)))
    for k in range(4):
        x = 154 + k * 78
        y = 236 - 2 * abs(math.sin(t * 4 + k))
        ro = ((190, 60, 70), (190, 60, 70), (190, 60, 70), (190, 60, 70))[k]
        tp.poly(P.suave([(x - 20, y - 54), (x + 20, y - 54), (x + 29, y + 18), (x - 29, y + 18)], 4), fill=ro, outline=B, w=4)
        tp.poly([(x - 12, y - 54), (x + 12, y - 54), (x, y - 36)], fill=WHITE)
        tp.circle(x, y - 74, 20, fill=(240, 200, 166), outline=B, w=4)
        pe = ((60, 40, 30), (190, 130, 60), (40, 28, 26), (130, 80, 46))[k]
        tp.poly(P.suave([(x - 22, y - 66), (x - 21, y - 90), (x, y - 99), (x + 21, y - 90), (x + 22, y - 66), (x + 13, y - 82), (x - 11, y - 84)]), fill=pe, outline=B, w=2)
        tp.circle(x, y - 100, 9, fill=pe, outline=B, w=2)
        for d in (-7, 7):
            tp.arc(x + d, y - 74, 4, 200, 340, 3, B)
        tp.arc(x, y - 67, 6, 20, 160, 3, B)
        z = P.giro(x + 13, y - 46, 0.62, -58)
        tp.line([z(0, -14), z(0, -58)], 9, B)
        tp.poly(P.suave([z(-9, -20), z(-17, -8), z(-9, 4), z(-20, 20), z(0, 34), z(20, 20), z(9, 4), z(17, -8), z(9, -20)]), fill=(196, 110, 50), outline=B, w=3)
        q = 13 * math.sin(t * 6 + k * 0.4)
        a, b_ = z(-46 + q, 6), z(46 + q, -4)
        tp.line([a, b_], 4, (240, 226, 196))
        tp.circle(*a, 7, fill=(240, 200, 166), outline=B, w=2)
    for i in range(9):
        x = 116 + i * 39.2
        tp.line([(x, 98), (x, 256)], 6, (214, 160, 70))
        if i < 8:
            for y in (138, 216):
                tp.circle(x + 19.6, y, 11, outline=(214, 160, 70), w=4)
    for y in (138, 178, 216):
        tp.line([(116, y), (430, y)], 5, (214, 160, 70))
    tp.rect(34, 332, 446, 360, fill=(70, 44, 36))
    x, y = 74, 236
    a = 26 * math.sin(t * 4)
    tp.poly(P.suave([(x - 22, y + 24), (x + 22, y + 24), (x + 32, 354), (x - 36, 354)], 4), fill=(38, 34, 44), outline=B, w=4)
    tp.poly([(x - 9, y + 26), (x + 9, y + 26), (x + 6, y + 46), (x - 6, y + 46)], fill=WHITE, outline=B, w=2)
    tp.poly(P.suave([(x - 27, y + 18), (x - 30, y - 12), (x - 14, y - 32), (x + 14, y - 32), (x + 28, y - 12), (x + 26, y + 18), (x + 14, y + 6), (x - 14, y + 6)]), fill=(214, 84, 36), outline=B, w=3)
    tp.circle(x + 2, y, 20, fill=(244, 206, 174), outline=B, w=3)
    tp.poly(P.suave([(x - 20, y - 2), (x - 12, y - 22), (x + 12, y - 23), (x + 23, y - 6), (x + 4, y - 12)]), fill=(214, 84, 36))
    for d in (-4, 10):
        tp.circle(x + d, y, 2.8, fill=B)
    tp.arc(x + 4, y + 7, 6, 10, 160, 3, B)
    L = [(x + 18, y + 40), (x + 46, y + 44 - a * 0.4), (x + 62, y + 12 - a)]
    tp.line(L, 14, B)
    tp.line(L, 9, (38, 34, 44))
    tp.circle(*L[2], 8, fill=(244, 206, 174), outline=B, w=3)
    tp.line([L[2], (L[2][0] + 16, L[2][1] - 26)], 4, (250, 240, 214))
    for k in range(5):
        x = 176 + k * 58
        pl = ((230, 226, 220), (120, 80, 50), (230, 226, 220), (60, 40, 32), (200, 160, 90))[k]
        y = 336 - 2 * abs(math.sin(t * 3 + k))
        tp.poly([(x - 23, 358), (x - 18, y + 4), (x + 18, y + 4), (x + 23, 358)], fill=((70, 100, 160), (150, 70, 100), (90, 130, 90), (190, 130, 60), (110, 80, 150))[k], outline=B, w=3)
        tp.circle(x, y - 12, 18, fill=pl, outline=B, w=3)
        for d in (-1, 1):
            tp.circle(x + d * 17, y - 8, 6, fill=pl, outline=B, w=2)
    P.notas(tp, t, 150, 420, 320, 268, 4, (255, 214, 110), 0.62)
""",size=66,sfx="magia",tit="La mejor orquesta de Venecia tocaba tras una reja 🎻🤫",alts=("Las chicas huérfanas que tocaban para toda Europa","El profe de violín que era un cura pelirrojo"),
 desc="En el Ospedale della Pietà, un hogar para huérfanos de Venecia, las chicas aprendían música y tocaban detrás de una reja. Antonio Vivaldi, sacerdote y pelirrojo, fue su profesor de violín desde 1703 y les escribió muchísimas obras.",q="¿Qué instrumento hubieras tocado vos ahí?",tags="#vivaldi #venecia #violin #musicaclasica #curiosidadesdeguitarra")

v(476,"Lutero tocaba el laúd","lacre","folk",
 "¡El que cambió la iglesia para siempre era músico! Martín Lutero tocaba la flauta y el laúd, un primo de la guitarra. Antes cantaba el coro, y él quiso que cantara toda la gente en su idioma. Escribió casi cuarenta himnos, como Castillo fuerte. ¿Se canta en tu iglesia?",
 ["EL QUE CAMBIÓ","LA IGLESIA","TOCABA EL LAÚD"],"Lutero","musico","¡ERA MÚSICO!",
 [(None,157),("coro",81),("Castillo",132)],[(None,"señala"),("musico","susto"),("Lutero","explica"),("coro","explica"),("Escribio","festeja"),("Se canta","señala")],
 [("Lutero","coro","MARTÍN LUTERO,","LAÚD Y FLAUTA"),("coro","Escribio","QUE CANTE TODA LA","GENTE, EN SU IDIOMA"),("Escribio","Se canta","CASI 40 HIMNOS:","«CASTILLO FUERTE»")],
 ("Se canta","¿Se canta fuerte","en tu iglesia?"),"der","persiana","luces","""
    P.tit(tp, w, "95 TESIS Y 6 CUERDAS", AC, m=31)
    B = (58, 32, 18)
    tp.rect(40, 84, 440, 356, fill=(206, 196, 178))
    for r in range(6):
        for i in range(6):
            x = 40 + i * 72 - (36 if r % 2 else 0)
            tp.rect(max(40, x), 84 + r * 46, min(440, x + 72), min(356, 130 + r * 46), outline=(184, 172, 152), w=2)
    tp.poly([(238, 350), (238, 176)] + [(238 + 86 * (1 - math.cos(math.pi * k / 12)), 176 - 82 * math.sin(math.pi * k / 12)) for k in range(13)] + [(410, 350)], fill=(150, 96, 56), outline=B, w=6)
    tp.line([(324, 96), (324, 350)], 4, B)
    for y in (166, 300):
        for d in (-1, 1):
            tp.line([(324 + d * 80, y), (324 + d * 30, y)], 9, (70, 66, 70))
    for d in (-1, 1):
        tp.circle(324 + d * 14, 246, 7, fill=(230, 180, 80), outline=B, w=3)
    u = min(1, (t % 4) / 0.5)
    y0 = 186 - 30 * (1 - smooth(u))
    tp.poly([(270, y0), (380, y0 + 2), (376, y0 + 96), (272, y0 + 94)], fill=(255, 250, 232), outline=B, w=4)
    tp.circle(325, y0 + 8, 5, fill=(90, 90, 96), outline=B, w=2)
    for j in range(2):
        for i in range(5):
            tp.line([(280, y0 + 24 + j * 38 + i * 5), (368, y0 + 25 + j * 38 + i * 5)], 1.6, (120, 90, 70))
        for i in range(4):
            on = int(t * 3) % 8 == i + j * 4
            x, y = 290 + i * 21, y0 + 24 + j * 38 + ((i * 7 + j * 5) % 4) * 5
            tp.circle(x, y, 4.6, fill=AC if on else B)
            tp.line([(x + 4, y), (x + 4, y - 16)], 2.4, AC if on else B)
    m = math.sin(t * 6)
    x, y = 138, 176 + abs(m)
    tp.poly(P.suave([(x - 38, y + 30), (x + 38, y + 30), (x + 56, 350), (x - 58, 350)], 4), fill=(44, 40, 46), outline=B, w=5)
    tp.poly([(x - 14, y + 26), (x + 14, y + 26), (x + 8, y + 42), (x - 8, y + 42)], fill=WHITE, outline=B, w=2)
    tp.circle(x, y, 32, fill=(240, 200, 166), outline=B, w=4)
    tp.poly(P.suave([(x - 33, y + 8), (x - 34, y - 12), (x - 20, y - 16), (x - 24, y + 14)]), fill=(90, 60, 42), outline=B, w=2)
    tp.poly(P.suave([(x + 33, y + 8), (x + 34, y - 12), (x + 20, y - 16), (x + 24, y + 14)]), fill=(90, 60, 42), outline=B, w=2)
    tp.poly(P.suave([(x - 42, y - 14), (x - 36, y - 40), (x, y - 50), (x + 36, y - 40), (x + 42, y - 14), (x, y - 20)]), fill=(44, 40, 46), outline=B, w=4)
    for d in (-11, 11):
        tp.circle(x + d, y - 2, 3.4, fill=B)
        tp.line([(x + d - 6, y - 11), (x + d + 6, y - 11)], 3, (90, 60, 42))
    tp.ellipse(x - 8, y + 11, x + 8, y + 14 + 7 * abs(math.sin(t * 5)), fill=(150, 50, 46), outline=B, w=2)
    z = P.giro(x + 2, y + 100, 1.0, 62)
    tp.poly([z(-9, -40), z(9, -40), z(8, -112), z(-8, -112)], fill=(110, 70, 44), outline=B, w=3)
    tp.poly([z(-8, -112), z(8, -112), z(36, -138), z(24, -148)], fill=(110, 70, 44), outline=B, w=3)
    tp.poly(P.suave([z(-8, -46), z(-34, -16), z(-44, 18), z(-32, 48), z(0, 60), z(32, 48), z(44, 18), z(34, -16), z(8, -46)], 5), fill=(226, 170, 96), outline=B, w=5)
    tp.circle(*z(0, 6), 14, fill=(120, 70, 40), outline=B, w=3)
    for i in range(6):
        v_ = 1.5 * math.sin(t * 40 + i) if i % 2 == int(t * 6) % 2 else 0
        tp.line([z(-6 + i * 2.4 + v_, 44), z(-5 + i * 2, -110)], 1.4, B)
    tp.line([z(-14, 44), z(14, 44)], 6, (110, 70, 44))
    hx, hy = z(4 + 9 * m, 18)
    tp.line([(x - 40, y + 60), (x - 46, y + 104), (hx, hy)], 21, B)
    tp.line([(x - 40, y + 60), (x - 46, y + 104), (hx, hy)], 15, (44, 40, 46))
    tp.circle(hx, hy, 11, fill=(240, 200, 166), outline=B, w=3)
    gx, gy = z(2, -82)
    tp.line([(x + 40, y + 52), (x + 62, y + 76), (gx, gy)], 20, B)
    tp.line([(x + 40, y + 52), (x + 62, y + 76), (gx, gy)], 14, (44, 40, 46))
    tp.circle(gx, gy, 11, fill=(240, 200, 166), outline=B, w=3)
    P.notas(tp, t, 52, 100, 200, 104, 3, AC, 0.75)
""",size=66,sfx="magia",tit="El que cambió la iglesia tocaba el laúd 🎶⛪",alts=("Lutero también era músico","El reformador que puso a cantar a todos"),
 desc="Martín Lutero tocaba el laúd y la flauta, y quería que toda la congregación cantara en su propio idioma. Escribió casi cuarenta himnos; el más famoso, «Castillo fuerte es nuestro Dios», nace del Salmo 46.",q="¿Se canta fuerte en tu iglesia?",tags="#lutero #reforma #himnos #iglesia #curiosidadesdeguitarra")

v(477,"La canción que suena cada Año Nuevo","cian","folk",
 "¡Esta canción suena cada Año Nuevo, y casi nadie sabe qué dice! Auld Lang Syne quiere decir: por los viejos tiempos. El poeta Robert Burns la anotó en mil setecientos ochenta y ocho, en Escocia, escuchando cantar a un viejito. ¿Por qué amigo vas a brindar vos esta vez?",
 ["SUENA CADA AÑO","NUEVO Y NADIE","SABE QUÉ DICE"],"Auld","dice","¡A LAS DOCE!",
 [(None,89),("Burns",101),("brindar",128)],[(None,"señala"),("dice","susto"),("Auld","explica"),("Burns","explica"),("viejito","festeja"),("Por que","señala")],
 [("Auld","poeta","AULD LANG SYNE =","«LOS VIEJOS TIEMPOS»"),("poeta","escuchando","ROBERT BURNS,","ESCOCIA, 1788"),("escuchando","Por que","SE LA CANTÓ","UN VIEJITO")],
 ("Por que","¿Por quién vas","a brindar?"),"izq","circulo","luces","""
    B = (12, 18, 34)
    c = (t % 6) / 6
    ya = c > 0.42
    P.tit(tp, w, "3… 2… 1…" if not ya else "¡FELIZ AÑO!", AC if not ya else (255, 214, 90), m=43)
    tp.rect(34, 82, 446, 360, fill=(20, 28, 66))
    for i in range(16):
        tp.circle(46 + (i * 97) % 390, 92 + (i * 53) % 120, 1.7, fill=(200, 214, 255))
    if ya:
        for k, (x, y, col) in enumerate(((92, 128, (255, 120, 130)), (384, 132, (120, 230, 255)), (318, 108, (255, 214, 90)), (150, 112, (170, 240, 140)))):
            u = ((t * 0.8 + k * 0.27) % 1)
            r = 6 + 24 * smooth(min(1, u * 1.6))
            cc = P.lerp3(col, (20, 28, 66), max(0, u - 0.5) * 1.9)
            for j in range(10):
                q = j * math.pi / 5 + k
                tp.line([(x + r * 0.5 * math.cos(q), y + r * 0.5 * math.sin(q)), (x + r * math.cos(q), y + r * math.sin(q))], 4, cc)
    x, y = 240, 172
    tp.rect(x - 70, y - 62, x + 70, 300, fill=(70, 80, 130), outline=B, w=4)
    tp.poly([(x - 78, y - 60), (x + 78, y - 60), (x, y - 88)], fill=(96, 108, 160), outline=B, w=4)
    tp.circle(x, y, 53, fill=(255, 244, 214), outline=B, w=6)
    for i in range(12):
        q = math.radians(i * 30 - 90)
        tp.line([(x + 41 * math.cos(q), y + 41 * math.sin(q)), (x + 47 * math.cos(q), y + 47 * math.sin(q))], 5 if i % 3 == 0 else 3, B)
    mi = -30 + 30 * min(1, c / 0.42) if not ya else 0
    q = math.radians(mi - 90)
    tp.line([(x, y), (x + 36 * math.cos(q), y + 36 * math.sin(q))], 6, B)
    q = math.radians(mi / 12 - 90)
    tp.line([(x, y), (x + 24 * math.cos(q), y + 24 * math.sin(q))], 8, B)
    tp.circle(x, y, 6, fill=(230, 70, 80))
    tp.rect(34, 334, 446, 360, fill=(50, 60, 110))
    b = math.sin(t * 3.4)
    ps = [70, 138, 206, 274, 342, 410]
    for k, x in enumerate(ps):
        yy = 354 - 3 * abs(math.sin(t * 3.4 + k * 0.5))
        x += 5 * b
        ro = ((230, 90, 90), (90, 190, 140), (250, 190, 70), (120, 150, 240), (230, 130, 190), (100, 200, 220))[k]
        if k < 5:
            x2 = ps[k + 1] + 5 * b
            up = 270 + 7 * math.sin(t * 6.8 + k)
            tp.line([(x + 16, yy - 58), ((x + x2) / 2, up + 34), (x2 - 16, yy - 58)], 14, B)
            tp.line([(x + 16, yy - 58), ((x + x2) / 2, up + 34)], 9, ro)
        if k > 0:
            x0 = ps[k - 1] + 5 * b
            up = 270 + 7 * math.sin(t * 6.8 + k - 1)
            tp.line([((x + x0) / 2, up + 34), (x - 16, yy - 58)], 9, ro)
    for k, x in enumerate(ps):
        yy = 354 - 3 * abs(math.sin(t * 3.4 + k * 0.5))
        x += 5 * b
        ro = ((230, 90, 90), (90, 190, 140), (250, 190, 70), (120, 150, 240), (230, 130, 190), (100, 200, 220))[k]
        pe = ((60, 40, 30), (230, 226, 220), (120, 70, 40), (40, 28, 26), (200, 150, 70), (90, 56, 40))[k]
        tp.poly(P.suave([(x - 19, yy - 66), (x + 19, yy - 66), (x + 21, yy), (x - 21, yy)], 4), fill=ro, outline=B, w=3)
        tp.circle(x, yy - 82, 18, fill=(240, 200, 166), outline=B, w=3)
        tp.poly(P.suave([(x - 19, yy - 82), (x - 14, yy - 100), (x + 14, yy - 100), (x + 19, yy - 82), (x, yy - 91)]), fill=pe)
        tp.poly([(x - 12, yy - 98), (x + 12, yy - 98), (x + 2, yy - 124)], fill=((255, 214, 90), (255, 120, 150), (120, 230, 255))[k % 3], outline=B, w=2)
        for d in (-6, 6):
            tp.circle(x + d, yy - 83, 2.4, fill=B)
        tp.ellipse(x - 5, yy - 76, x + 5, yy - 73 + 5 * abs(math.sin(t * 5 + k)), fill=(150, 50, 60))
""",size=66,sfx="magia",tit="Suena cada Año Nuevo y casi nadie sabe qué dice 🎆🥂",alts=("Por los viejos tiempos: la canción de las doce","El viejito que le cantó a un poeta"),
 desc="Auld Lang Syne significa algo así como «por los viejos tiempos». Robert Burns la mandó a publicar en 1788 y contó que la había anotado escuchando cantar a un anciano. Desde 1929, la orquesta de Guy Lombardo la hizo un clásico de Año Nuevo en la radio.",q="¿Por qué amigo vas a brindar vos esta vez?",tags="#añonuevo #auldlangsyne #findeaño #musica #curiosidadesdeguitarra")

v(478,"La canción de cuna que calma a los más chiquitos","turquesa","bossa",
 "¡Una canción de cuna ayuda a los bebés que nacen antes de tiempo! En once hospitales, musicoterapeutas les cantaron en vivo, bien bajito, la canción que elegían los papás. El corazón de los bebés bajó de ritmo, ¡y los papás también se calmaron! ¿Qué canción te cantaban a vos?",
 ["ESTA CANCIÓN","CALMA AL BEBÉ","MÁS CHIQUITO"],"hospitales","cuna","¡SHHH!",
 [(None,102),("papás",120),("calmaron",101)],[(None,"señala"),("cuna","festeja"),("hospitales","explica"),("papas","explica"),("calmaron","festeja"),("Que cancion","señala")],
 [("hospitales","corazon","MÚSICA EN VIVO","EN 11 HOSPITALES"),("corazon","papas tambien","EL CORAZÓN","SE CALMA"),("papas tambien","Que cancion","¡Y LOS PAPÁS","TAMBIÉN!")],
 ("Que cancion","¿Qué canción","te cantaban?"),"der","fundido","notas","""
    P.tit(tp, w, "BAJITO, BAJITO…", AC, m=38)
    B = (30, 40, 56)
    c = (t % 8) / 8
    tp.rect(44, 82, 450, 362, fill=(222, 240, 246))
    tp.rect(44, 322, 450, 362, fill=(180, 208, 216))
    tp.rect(214, 274, 432, 298, fill=(236, 240, 246), outline=B, w=4, r=5)
    for x in (232, 414):
        tp.line([(x, 298), (x, 340)], 8, (150, 160, 176))
        tp.circle(x, 344, 8, fill=(70, 80, 96), outline=B, w=3)
    re = 2.4 * math.sin(t * 1.7)
    tp.poly([(226, 274), (226, 190)] + [(226 + 97 * (1 - math.cos(math.pi * k / 12)), 190 - 44 * math.sin(math.pi * k / 12)) for k in range(13)] + [(420, 274)], fill=(244, 252, 255), outline=(120, 170, 196), w=6)
    tp.rect(238, 256, 408, 273, fill=(255, 224, 170), outline=B, w=3, r=6)
    tp.poly(P.suave([(292, 258), (296, 234 - re), (340, 224 - re), (386, 236 - re * 0.5), (398, 258)], 5), fill=(150, 210, 190), outline=B, w=4)
    for i in range(3):
        P.corazon(tp, 322 + i * 24, 244 - re * 0.6 + (i % 2) * 4, 5, WHITE)
    tp.circle(270, 236, 25, fill=(246, 206, 176), outline=B, w=4)
    tp.poly(P.suave([(245, 234), (248, 212), (270, 206), (292, 214), (294, 232), (270, 222)]), fill=(120, 190, 230), outline=B, w=3)
    tp.circle(270, 205, 6, fill=WHITE, outline=B, w=2)
    for d in (-8, 8):
        tp.arc(270 + d, 236, 4.5, 20, 160, 3, B)
    tp.arc(270, 246, 5, 20, 160, 3, B)
    for d in (-16, 16):
        tp.circle(270 + d, 244, 4, fill=(250, 170, 160))
    tp.circle(354, 206, 15, fill=(222, 240, 246), outline=(120, 170, 196), w=4)
    tp.rect(306, 90, 440, 136, fill=(24, 40, 56), outline=B, w=4, r=8)
    f = 1.5 - 0.55 * c
    pts = []
    for i in range(44):
        q = ((t * 1.1 * f) - (43 - i) * 0.045 * f) % 1
        pts.append((314 + i * 1.9, 113 - 15 * math.exp(-((q - 0.3) / 0.06) ** 2) + 6 * math.exp(-((q - 0.43) / 0.06) ** 2)))
    tp.line(pts, 3, (110, 240, 170))
    e = 1 + 0.2 * math.exp(-((((t * 1.1 * f) % 1) - 0.3) / 0.12) ** 2)
    P.corazon(tp, 418, 113, 10 * e, (255, 100, 120))
    x, y = 122, 190 + 1.5 * math.sin(t * 2)
    for d in (-14, 14):
        tp.line([(x + d, 316), (x + d, 354)], 19, B)
        tp.line([(x + d, 316), (x + d, 352)], 13, (60, 80, 120))
    tp.poly(P.suave([(x - 34, y + 32), (x + 34, y + 32), (x + 36, 326), (x - 36, 326)], 4), fill=(240, 130, 110), outline=B, w=5)
    tp.circle(x, y, 32, fill=(240, 196, 160), outline=B, w=4)
    tp.poly(P.suave([(x - 34, y + 18), (x - 34, y - 14), (x - 12, y - 38), (x + 18, y - 36), (x + 34, y - 12), (x + 20, y - 18), (x - 14, y - 16), (x - 24, y + 20)]), fill=(100, 60, 42), outline=B, w=3)
    for d in (-8, 14):
        tp.arc(x + d, y + 1, 5, 200, 340, 3, B)
    tp.ellipse(x - 2, y + 11, x + 9, y + 15 + 4 * abs(math.sin(t * 2.4)), fill=(160, 60, 60), outline=B, w=2)
    guitar(tp, x + 2, y + 92, 0.27, 36, "criolla")
    m = 6 * math.sin(t * 5)
    L = [(x - 32, y + 48), (x - 38, y + 84), (x + 2, y + 86 + m)]
    tp.line(L, 17, B)
    tp.line(L, 11, (240, 130, 110))
    tp.circle(*L[2], 9, fill=(240, 196, 160), outline=B, w=3)
    for i in range(4):
        u = (t * 0.28 + i / 4) % 1
        e = min(1, u * 6, (1 - u) * 4)
        if e > 0.2:
            P.nota(tp, 172 + 74 * u, 176 - 34 * math.sin(math.pi * u) + 14 * u, 0.62 * e, (240, 130, 110))
""",size=62,sfx="magia",tit="La canción que calma a los bebés más chiquitos 👶🎶",alts=("Cantarles bajito les baja el ritmo del corazón","Once hospitales, una canción de cuna"),
 desc="Un estudio publicado en Pediatrics en 2013, con 272 bebés prematuros de once hospitales, vio que la música en vivo, sobre todo la canción elegida por los padres, bajaba el ritmo del corazón de los bebés y el estrés de las familias. Siempre con musicoterapeutas.",q="¿Qué canción te cantaban a vos?",tags="#bebes #cancionesdecuna #musicoterapia #musica #curiosidadesdeguitarra")

v(479,"El disco de mil canciones de 30 segundos","lima","rock",
 "¡Una banda sacó un disco con mil canciones, y todas duran treinta segundos! Los Pocket Gods, de Inglaterra, estaban protestando: en internet, un tema se paga recién cuando lo escuchás treinta segundos, dure lo que dure. ¿Para qué hacerlo más largo? ¿Vos escuchás los temas enteros, o los pasás?",
 ["GRABARON 1.000","CANCIONES DE","30 SEGUNDOS"],"Pocket","mil","¡MIL TEMAS!",
 [(None,99),("internet",119),("largo",87)],[(None,"señala"),("mil","susto"),("Pocket","explica"),("internet","explica"),("largo","festeja"),("Vos","señala")],
 [("Pocket","internet","THE POCKET GODS,","AÑO 2022"),("internet","Para que","A LOS 30 SEGUNDOS,","SE PAGA"),("Para que","Vos","¿PARA QUÉ HACERLO","MÁS LARGO?")],
 ("Vos","¿Enteros o","los pasás?"),"izq","barrido","notas","""
    P.tit(tp, w, "¡CORTÁ A LOS 30!", AC, m=41)
    B = (18, 26, 16)
    c = (t % 3) / 3
    s = min(30, int(c * 33))
    tp.rect(32, 82, 448, 362, fill=(44, 62, 46))
    P.rayos(tp, 150, 216, 104, 116, 24, (70, 100, 66), t * 0.6, 7)
    x, y = 150, 222
    tp.circle(x, y, 92, fill=(236, 240, 232), outline=B, w=8)
    tp.rect(x - 13, y - 116, x + 13, y - 92, fill=(170, 180, 170), outline=B, w=4, r=4)
    z = P.giro(x, y, 1, 42)
    tp.line([z(0, -92), z(0, -110)], 13, (170, 180, 170))
    if s > 0:
        pts = [(x, y)] + [(x + 74 * math.sin(math.radians(a)), y - 74 * math.cos(math.radians(a))) for a in range(0, int(s * 6) + 1, 6)]
        if len(pts) > 2:
            tp.poly(pts, fill=(170, 230, 90) if s < 30 else (255, 206, 70))
    for i in range(12):
        q = math.radians(i * 30)
        tp.line([(x + 76 * math.sin(q), y - 76 * math.cos(q)), (x + 84 * math.sin(q), y - 84 * math.cos(q))], 5 if i % 3 == 0 else 3, B)
    q = math.radians(min(180, c * 33 * 6))
    tp.line([(x, y), (x + 66 * math.sin(q), y - 66 * math.cos(q))], 6, (220, 60, 50))
    tp.circle(x, y, 9, fill=B)
    tp.rect(x - 34, y + 22, x + 34, y + 58, fill=B, r=7)
    tp.text(x, y + 40, "0:%02d" % s, "arialblack", 23, AC if s < 30 else (255, 214, 90))
    n = 1 + int(t / 3) + int(t * 7) % 3
    tp.rect(264, 98, 440, 346, fill=(24, 34, 26), outline=(120, 170, 90), w=4, r=12)
    base = int(t / 3)
    off = 40 * smooth(min(1, max(0, (c - 0.9) / 0.1)))
    for i in range(7):
        yy = 122 + i * 40 - off
        if yy < 112 or yy > 332:
            continue
        num = 995 + (base + i) % 6 if False else (base * 1 + i + 1)
        act = (i == 0 and c < 0.95) or (i == 1 and c >= 0.95)
        tp.rect(274, yy - 16, 430, yy + 16, fill=(60, 90, 50) if act else (34, 48, 36), r=6)
        tp.text(296, yy, "%d" % (num % 1000 + 0), "arialblack", 16, AC if act else (150, 170, 140))
        tp.line([(318, yy - 5), (318 + 38 + (num * 17) % 26, yy - 5)], 5, WHITE if act else (130, 146, 124))
        if act:
            tp.line([(318, yy + 7), (384, yy + 7)], 4, (30, 44, 30))
            tp.line([(318, yy + 7), (318 + 66 * min(1, c / 0.92), yy + 7)], 4, AC)
        tp.text(408, yy, "0:30", "arialblack", 14, (255, 214, 90) if act else (150, 170, 140))
    if s >= 30:
        for k in range(3):
            u = min(1, (c - 0.91) / 0.09)
            tp.circle(x + 40 + 34 * k, y - 104 + 12 * abs(k - 1) - 10 * math.sin(u * math.pi), 13, fill=(255, 206, 70), outline=B, w=3)
            tp.text(x + 40 + 34 * k, y - 104 + 12 * abs(k - 1) - 10 * math.sin(u * math.pi), "$", "arialblack", 16, B)
""",size=66,sfx="boom",tit="Grabaron mil canciones de 30 segundos ⏱️🎶",alts=("La protesta musical más corta… y más larga","¿Por qué los temas son cada vez más cortos?"),
 desc="En 2022, la banda inglesa The Pocket Gods sacó un disco con mil canciones de unos 30 segundos, para protestar por lo poco que pagan las plataformas: una reproducción se cuenta recién a los 30 segundos, dure lo que dure el tema.",q="¿Vos escuchás los temas enteros o los pasás?",tags="#musica #streaming #indie #sabiasque #curiosidadesdeguitarra")
