v(609,"El príncipe disfrazado de abejorro","lima","epica",
 "¡Este tema suena a insecto porque es un príncipe disfrazado! El vuelo del moscardón sale de una ópera rusa de mil novecientos. Un cisne mágico convierte al príncipe en abejorro, para que cruce el mar escondido en un barco y vea a su padre. Hoy los guitarristas lo usan para ver quién toca más rápido. ¿Te animás a tocarlo?",
 ["ESTE TEMA","ES UN PRÍNCIPE","DISFRAZADO"],"El vuelo","disfrazado","¡BZZZZ!",
 [(None,91),("Un cisne",131),("Hoy los",88)],[(None,"señala"),("disfrazado","susto"),("El vuelo","explica"),("convierte","explica"),("Hoy los","festeja"),("Te animas","señala")],
 [("El vuelo","Un cisne","EL MOSCARDÓN:","ÓPERA DE 1900"),("Un cisne","Hoy los","PRÍNCIPE, ABEJORRO","Y POLIZÓN"),("Hoy los","Te animas","EN GUITARRA:","PURA VELOCIDAD")],
 ("Te animas","¿Te animás","a tocarlo?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("c", "h"), 2.3)
    B = (170, 240, 90)
    P.tit(tp, w, ("EL PRÍNCIPE GVIDÓN", "¡ABRACADABRA!", "¿A CUÁNTO LO TOCÁS?")[k], AC, m=46)
    s = math.sin(t * 2)

    def abejorro(x, y, e, corona=True):
        for d in (-1, 1):
            a = 14 * math.sin(t * 40 + d)
            tp.ellipse(x - 4 * e + d * 8 * e - 15 * e, y - 44 * e + a * 0.3 * e, x - 4 * e + d * 8 * e + 15 * e, y - 8 * e, fill=(214, 236, 255), outline=(20, 24, 40), w=3)
        tp.ellipse(x - 34 * e, y - 20 * e, x + 28 * e, y + 22 * e, fill=(255, 206, 60), outline=(20, 24, 40), w=4)
        for dx in (-18, -2, 14):
            h = 19 - abs(dx + 3) * 0.32
            tp.line([(x + dx * e, y + 1 * e - h * e), (x + dx * e, y + 1 * e + h * e)], 8 * e, (30, 30, 44))
        tp.circle(x + 34 * e, y - 2 * e, 17 * e, fill=(255, 226, 150), outline=(20, 24, 40), w=4)
        for d in (-1, 1):
            tp.circle(x + 36 * e + d * 6 * e, y - 4 * e, 2.8 * e, fill=(20, 24, 40))
        tp.arc(x + 36 * e, y + 1 * e, 6 * e, 20, 160, 3, (20, 24, 40))
        tp.poly([(x - 34 * e, y - 5 * e), (x - 48 * e, y + 1 * e), (x - 34 * e, y + 7 * e)], fill=(230, 230, 240), outline=(20, 24, 40), w=3)
        if corona:
            tp.poly([(x + 20 * e, y - 15 * e), (x + 17 * e, y - 36 * e), (x + 27 * e, y - 26 * e), (x + 34 * e, y - 40 * e), (x + 41 * e, y - 26 * e), (x + 51 * e, y - 36 * e), (x + 48 * e, y - 15 * e)], fill=(255, 224, 90), outline=(20, 24, 40), w=3)
    if k < 2:
        tp.rect(34, 82, 446, 360, fill=(40, 70, 130))
        for i in range(12):
            tp.circle(48 + (i * 83) % 388, 94 + (i * 41) % 90, 2.4, fill=(255, 246, 200))
        tp.circle(392, 122, 24, fill=(255, 244, 200))
        for f_ in range(3):
            pts = [(34, 360)] + [(34 + 412 * i / 24, 268 + f_ * 28 + 6 * math.sin(i * 0.9 + t * (2 + f_) + f_ * 2)) for i in range(25)] + [(446, 360)]
            tp.poly(pts, fill=((60, 120, 190), (46, 100, 170), (34, 80, 150))[f_])
        x, y = 118, 262 + 4 * s
        tp.poly(P.suave([(x - 62, y), (x - 80, y - 34), (x - 40, y - 26), (x + 16, y - 28), (x + 42, y - 6), (x + 22, y + 26), (x - 34, y + 26)]), fill=WHITE, outline=(20, 24, 40), w=5)
        tp.line(P.suave([(x + 26, y - 6), (x + 46, y - 34), (x + 28, y - 66), (x + 42, y - 94)])[:-6], 21, (20, 24, 40))
        tp.line(P.suave([(x + 26, y - 6), (x + 46, y - 34), (x + 28, y - 66), (x + 42, y - 94)])[:-6], 13, WHITE)
        tp.poly([(x + 58, y - 100), (x + 84, y - 90), (x + 58, y - 84)], fill=(255, 150, 60), outline=(20, 24, 40), w=3)
        tp.circle(x + 46, y - 94, 15, fill=WHITE, outline=(20, 24, 40), w=4)
        tp.circle(x + 51, y - 97, 3, fill=(20, 24, 40))
        if k == 0:
            tp.ellipse(236, 318, 424, 362, fill=(120, 170, 90), outline=(20, 24, 40), w=4)
            P.figura(tp, 330, 344, 0.94, (210, 60, 80), pelo=(170, 110, 50), brazos=(24, 62 + 10 * s), codos=(30, 30), boca=0.4, falda=None, largo=False, pant=(70, 80, 150), faja=(255, 214, 90), corona=(255, 214, 90), borde=(20, 24, 40))
        else:
            for i in range(9):
                u = (t * 0.7 + i / 9) % 1
                a = i * 2.4 + t * 2
                tp.text(204 + 118 * u, 176 + 26 * u + 30 * math.sin(a) * (1 - u), "*", "arialblack", 26 + 12 * math.sin(a), (255, 240, 130))
            abejorro(332 + 8 * math.sin(t * 3), 196 + 14 * math.sin(t * 4.3), 1.35)
            for i in range(3):
                tp.text(258 - 20 * i, 262 + 12 * i, "Z", "arialblack", 30 - 6 * i, (190, 240, 120))
    else:
        for i in range(13):
            a = math.radians(200 + i * 11.7)
            c = (90, 220, 120) if i < 6 else (255, 206, 70) if i < 10 else (255, 90, 90)
            tp.line([(240 + 146 * math.cos(a), 262 + 146 * math.sin(a)), (240 + 172 * math.cos(a), 262 + 172 * math.sin(a))], 9, c)
        u = min(1.0, P.tramo(t, TT, "h", 2.2, 3.0))
        a = math.radians(200 + 138 * u + 3 * math.sin(t * 24))
        guitar(tp, 236, 300, 0.42, 78, "electrica")
        tp.line([(240, 262), (240 + 138 * math.cos(a), 262 + 138 * math.sin(a))], 7, (255, 90, 90))
        tp.circle(240, 262, 14, fill=(255, 90, 90), outline=(20, 24, 40), w=4)
        q = t * 2.4
        abejorro(240 + 128 * math.cos(q), 190 + 46 * math.sin(q * 2), 0.8, False)
""",size=72,sfx="magia",tit="El vuelo del moscardón es… ¡un príncipe disfrazado! 🐝👑",alts=("Un cisne, un barco y un príncipe con alas","Por qué el moscardón suena tan rápido"),
 desc="El vuelo del moscardón es un interludio de la ópera El zar Saltán, de Rimski-Kórsakov (1900). La princesa cisne convierte al príncipe Gvidón en abejorro para que viaje escondido en el barco de su padre. Con los años se volvió la prueba de velocidad preferida de los guitarristas.",q="¿Te animás a tocarlo?",tags="#elvuelodelmoscardon #rimskykorsakov #guitarrista #shred #curiosidadesdeguitarra",tt={"c":"convierte","h":"Hoy los"})

v(610,"Se enteró en el estreno","cian","epica",
 "¡A este compositor le borraron toda la música, y se enteró en el estreno! Stanley Kubrick le había encargado la banda sonora de Dos mil uno, odisea del espacio. Pero para montar la película había puesto discos de música clásica, y se enamoró de ellos. Por eso las naves bailan El Danubio azul. ¿Qué película te marcó por su música?",
 ["LE BORRARON","TODA LA MÚSICA","¡Y NADIE AVISÓ!"],"Kubrick","estreno","¿¡Y MI MÚSICA!?",
 [(None,104),("montar",87),("las naves",78)],[(None,"señala"),("estreno","susto"),("Kubrick","explica"),("montar","explica"),("las naves","festeja"),("Que pelicula","señala")],
 [("Kubrick","montar","ALEX NORTH","COMPUSO TODO"),("montar","las naves","KUBRICK SE QUEDÓ","CON LOS DISCOS"),("las naves","Que pelicula","EL VALS DE","LAS NAVES")],
 ("Que pelicula","¿Qué película","te marcó?"),"izq","fundido","luces","""
    k = P.fase(t, TT, ("d", "n"), 2.3)
    B = (12, 20, 40)
    P.tit(tp, w, ("LA MÚSICA DE NORTH", "¡GANARON LOS DISCOS!", "VALS EN EL ESPACIO")[k], AC, m=44)
    s = math.sin(t * 2)
    if k == 0:
        for f_ in range(3):
            y = 184 + f_ * 57
            tp.rect(46, y - 25, 434, y + 25, fill=(236, 246, 252), outline=(110, 220, 250), w=4, r=4)
            for i in range(5):
                tp.line([(56, y - 14 + i * 7), (424, y - 14 + i * 7)], 2, (120, 140, 170))
            for i in range(9):
                u = (i / 9 + t * 0.05) % 1
                P.nota(tp, 66 + 336 * u, y + 11 + 6 * math.sin(i * 1.9 + f_), 0.5, (30, 60, 110))
        tp.rect(150, 90, 330, 142, fill=(30, 60, 100), outline=(110, 220, 250), w=5, r=8)
        tp.text(240, 116, "40 MINUTOS", "arialblack", 23, WHITE)
        tp.text(240, 347, "¡LISTOS PARA LA PELÍCULA!", "arialblack", 19, (255, 214, 90))
    elif k == 1:
        P.disco(tp, 152, 196, 88, (70, 130, 230), t, vueltas=0.5)
        tp.rect(262, 104, 430, 288, fill=(70, 130, 230), outline=WHITE, w=5, r=4)
        for i in range(4):
            tp.line(P.suave([(266, 160 + i * 28 + 5 * math.sin(t * 2 + i)), (304, 148 + i * 28), (346, 168 + i * 28), (388, 150 + i * 28), (426, 162 + i * 28)])[:-6], 6, (170, 214, 255))
        tp.text(346, 130, "EL DANUBIO", "arialblack", 21, WHITE)
        tp.text(346, 268, "AZUL", "arialblack", 28, WHITE)
        y = 330
        tp.rect(110, y - 24, 370, y + 24, fill=(40, 56, 84), outline=(120, 140, 170), w=4, r=6)
        tp.text(222, y, "MÚSICA DE NORTH", "arialblack", 17, (150, 170, 200))
        tp.line([(118, y), (326, y)], 6, (255, 80, 90))
        tp.text(348, y, "✗", "arialblack", 34, (255, 80, 90))
    else:
        for i in range(22):
            tp.circle(46 + (i * 97) % 390, 92 + (i * 53) % 260, 1.6 + 1.4 * abs(math.sin(t * 2 + i)), fill=(230, 240, 255))
        tp.circle(102, 296, 60, fill=(60, 130, 220), outline=(150, 210, 255), w=4)
        tp.poly(P.suave([(66, 270), (98, 258), (126, 280), (104, 306), (72, 300)]), fill=(90, 190, 130))
        a = t * 26
        z = P.giro(312, 190, 1, a)
        for r, c in ((88, (214, 224, 240)), (70, (14, 22, 44))):
            tp.circle(312, 190, r, fill=c, outline=(120, 220, 250), w=4)
        for i in range(4):
            tp.line([z(16 * math.cos(i * math.pi / 2), 16 * math.sin(i * math.pi / 2)), z(74 * math.cos(i * math.pi / 2), 74 * math.sin(i * math.pi / 2))], 13, (214, 224, 240))
        for i in range(12):
            tp.circle(*z(79 * math.cos(i * math.pi / 6), 79 * math.sin(i * math.pi / 6)), 4, fill=(255, 214, 90) if i % 2 else (80, 190, 240))
        tp.circle(312, 190, 24, fill=(214, 224, 240), outline=(120, 220, 250), w=4)
        u = (t * 0.16) % 1
        q = P.giro(160 + 106 * u, 250 - 44 * u, 0.9, -24 + 5 * s)
        tp.poly([q(56, 0), q(20, -12), q(-40, -14), q(-54, -34), q(-60, 0), q(-54, 14), q(20, 12)], fill=WHITE, outline=(120, 220, 250), w=4)
        for i in range(4):
            tp.circle(*q(18 - i * 14, -2), 3.4, fill=(40, 90, 160))
        P.notas(tp, t, 60, 200, 124, 210, 4, (255, 214, 90), 0.9)
""",size=70,sfx="boom",tit="Le borraron la música de 2001… y se enteró en el estreno 😱🚀",alts=("Las naves de Kubrick bailan un vals por esto","Compuso la banda sonora que nadie escuchó"),
 desc="Alex North compuso unos 40 minutos de música para 2001: odisea del espacio (1968). Stanley Kubrick prefirió quedarse con los discos clásicos que había usado de guía al montar la película, como El Danubio azul, y North se enteró al verla estrenada. Su partitura se grabó recién en 1993.",q="¿Qué película te marcó por su música?",tags="#2001odiseadelespacio #kubrick #alexnorth #bandasonora #curiosidadesdeguitarra",tt={"d":"habia puesto","n":"las naves"})

v(611,"La rana en el bolsillo de Grieg","verde","vals",
 "¡Este compositor salía al escenario con una rana en el bolsillo! Era una ranita de la suerte, y la frotaba antes de cada concierto. Es Edvard Grieg, el noruego de En la gruta del rey de la montaña. En su casa, que hoy es un museo, todavía están la rana, un chanchito y un trol. ¿Vos tenés algún amuleto para tocar?",
 ["TOCABA CON","UNA RANA EN","EL BOLSILLO"],"Era una","bolsillo","¿¡UNA RANA!?",
 [(None,91),("Edvard Grieg",123),("En su casa",101)],[(None,"señala"),("bolsillo","susto"),("Era una","explica"),("Edvard Grieg","explica"),("En su casa","festeja"),("Vos tenes","señala")],
 [("Era una","Edvard Grieg","SU RANITA","DE LA SUERTE"),("Edvard Grieg","En su casa","EDVARD GRIEG,","DE NORUEGA"),("En su casa","Vos tenes","SIGUEN AHÍ:","RANA, CHANCHO Y TROL")],
 ("Vos tenes","¿Tenés algún","amuleto?"),"izq","persiana","notas","""
    k = P.fase(t, TT, ("e", "c"), 2.3)
    B = (30, 54, 44)
    P.tit(tp, w, ("UNA CARICIA Y A TOCAR", "EDVARD GRIEG", "SUS TRES AMULETOS")[k], AC, m=44)
    s = math.sin(t * 2.4)

    def rana(x, y, e, sal=0.0):
        y -= sal
        V, V2 = (110, 200, 90), (190, 236, 150)
        for d in (-1, 1):
            tp.ellipse(x + d * 40 * e - 26 * e, y - 40 * e, x + d * 40 * e + 26 * e, y, fill=V, outline=B, w=5)
            for j in (-1, 0, 1):
                tp.circle(x + d * 50 * e + j * 11 * e, y, 6 * e, fill=V, outline=B, w=3)
        tp.ellipse(x - 44 * e, y - 84 * e, x + 44 * e, y - 2 * e, fill=V, outline=B, w=5)
        tp.ellipse(x - 28 * e, y - 46 * e, x + 28 * e, y - 6 * e, fill=V2)
        for d in (-1, 1):
            tp.circle(x + d * 24 * e, y - 84 * e, 17 * e, fill=V, outline=B, w=5)
            tp.circle(x + d * 24 * e, y - 86 * e, 10 * e, fill=WHITE)
            tp.circle(x + d * 24 * e + 2 * s, y - 85 * e, 5 * e, fill=B)
        tp.arc(x, y - 66 * e, 22 * e, 20, 160, 5, B)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(214, 236, 214))
        tp.rect(28, 226, 452, 360, fill=(60, 70, 96))
        for i in range(9):
            tp.line([(28 + i * 53, 228), (28 + i * 53, 358)], 2, (74, 86, 114))
        rana(240, 300 - 8 * s, 1.42)
        tp.rect(120, 258, 360, 350, fill=(74, 86, 116), outline=B, w=6, r=14)
        for i in range(11):
            tp.line([(134 + i * 20, 270), (145 + i * 20, 270)], 3, (190, 200, 224))
        x, y = 318 + 16 * s, 150 + 6 * abs(s)
        tp.line([(x + 110, y - 40), (x + 34, y - 10)], 42, B)
        tp.line([(x + 110, y - 40), (x + 34, y - 10)], 32, (60, 70, 96))
        for j in range(4):
            tp.line([(x + 22 - j * 2, y - 24 + j * 12), (x - 26 + j * 3, y - 14 + j * 14)], 17, B)
        for j in range(4):
            tp.line([(x + 22 - j * 2, y - 24 + j * 12), (x - 26 + j * 3, y - 14 + j * 14)], 11, (244, 206, 170))
        tp.circle(x + 24, y - 6, 24, fill=(244, 206, 170), outline=B, w=4)
        tp.circle(x + 20, y - 6, 19, fill=(244, 206, 170))
        for i in range(3):
            u = (t * 0.6 + i / 3) % 1
            P.corazon(tp, 110 - 24 * math.sin(i * 2), 220 - 90 * u, 9 + 5 * u, (230, 90, 110))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(170, 220, 240))
        tp.poly([(28, 250), (100, 128), (164, 226), (250, 104), (340, 230), (398, 150), (452, 226), (452, 300), (28, 300)], fill=(120, 150, 180), outline=B, w=4)
        for x, y in ((100, 128), (250, 104), (398, 150)):
            tp.poly([(x, y), (x + 22, y + 34), (x + 8, y + 28), (x - 4, y + 38), (x - 20, y + 32)], fill=WHITE)
        tp.rect(28, 290, 452, 360, fill=(90, 160, 200))
        for i in range(8):
            x = 40 + (i * 57 + t * 12) % 396
            tp.line([(x, 306 + (i % 3) * 16), (x + 26, 306 + (i % 3) * 16)], 4, (170, 214, 236))
        tp.ellipse(130, 326, 350, 372, fill=(96, 150, 90), outline=B, w=4)
        P.figura(tp, 240, 346, 1.08, (60, 70, 96), pelo=(236, 232, 226), brazos=(92 + 12 * s, 92 - 12 * s), codos=(36, 36), boca=0.0, falda=None, largo=False, pant=(50, 56, 76), borde=B, barba=None)
        tp.line(P.suave([(218, 178), (229, 172), (240, 177), (251, 172), (262, 178)])[:-6], 11, B)
        tp.line(P.suave([(218, 178), (229, 172), (240, 177), (251, 172), (262, 178)])[:-6], 7, (236, 232, 226))
        P.notas(tp, t, 60, 150, 130, 270, 4, (30, 90, 70), 0.95)
        P.notas(tp, t + 1.3, 330, 420, 130, 270, 4, (30, 90, 70), 0.95)
    else:
        tp.rect(28, 82, 452, 360, fill=(236, 226, 200))
        for x0, x1 in ((40, 170), (176, 304), (310, 440)):
            tp.rect(x0, 118, x1, 330, fill=(206, 226, 214), outline=(170, 120, 70), w=7, r=6)
        tp.rect(34, 322, 446, 346, fill=(170, 120, 70), outline=B, w=4, r=4)
        rana(105, 312, 0.98, 10 * abs(s))
        x, y = 240, 276
        for d in (-1, 1):
            tp.rect(x + d * 24 - 9, y + 12, x + d * 24 + 9, y + 38, fill=(246, 160, 170), outline=B, w=4, r=4)
        tp.ellipse(x - 50, y - 48, x + 50, y + 28, fill=(250, 176, 184), outline=B, w=5)
        for d in (-1, 1):
            tp.poly([(x + d * 14, y - 46), (x + d * 38, y - 66), (x + d * 38, y - 34)], fill=(246, 150, 164), outline=B, w=4)
            tp.circle(x + d * 18, y - 20, 4, fill=B)
        tp.ellipse(x - 17, y - 12, x + 17, y + 12, fill=(246, 150, 164), outline=B, w=4)
        for d in (-1, 1):
            tp.circle(x + d * 6, y, 3, fill=B)
        tp.line([(x + 10, y + 8), (x + 34, y + 18 + 2 * s)], 4, (40, 120, 60))
        for a in range(4):
            q = math.radians(45 + a * 90)
            tp.circle(x + 38 + 6 * math.cos(q), y + 20 + 2 * s + 6 * math.sin(q), 6, fill=(70, 180, 90), outline=B, w=2)
        x, y = 375, 314
        tp.poly(P.suave([(x - 44, y), (x - 40, y - 70), (x, y - 88), (x + 40, y - 70), (x + 44, y)]), fill=(150, 110, 70), outline=B, w=5)
        tp.poly(P.suave([(x - 30, y - 76), (x - 44, y - 124), (x - 14, y - 150), (x + 14, y - 150), (x + 44, y - 124), (x + 30, y - 76)]), fill=(196, 160, 120), outline=B, w=5)
        for j in range(7):
            q = math.radians(200 + j * 23)
            tp.line([(x + 34 * math.cos(q), y - 122 + 26 * math.sin(q)), (x + 50 * math.cos(q + 0.1 * s), y - 122 + 46 * math.sin(q + 0.1 * s))], 8, (90, 60, 40))
        for d in (-1, 1):
            tp.circle(x + d * 15, y - 122, 8, fill=WHITE, outline=B, w=3)
            tp.circle(x + d * 15, y - 122, 3.4, fill=B)
        tp.ellipse(x - 11, y - 116, x + 11, y - 92, fill=(226, 150, 120), outline=B, w=4)
        tp.arc(x, y - 96, 18, 25, 155, 4, B)
""",size=74,sfx="chime",tit="Tocaba con una rana en el bolsillo 🐸🎹",alts=("El amuleto de Grieg antes de cada concierto","Una rana, un chanchito y un trol"),
 desc="Edvard Grieg (1843-1907), el compositor noruego de Peer Gynt, viajaba con tres amuletos: una rana, un chanchito y un trol. Cuentan que frotaba la rana antes de salir a tocar. Los tres se conservan en Troldhaugen, su casa museo en Bergen.",q="¿Vos tenés algún amuleto para tocar?",tags="#grieg #peergynt #musicaclasica #noruega #curiosidadesdeguitarra",tt={"e":"Edvard Grieg","c":"En su casa"})

v(612,"Murió sin saber que era un éxito","lacre","milonga",
 "¡Murió creyendo que su obra era un fracaso, y hoy la canta el mundo! En mil ochocientos setenta y cinco, Georges Bizet estrenó Carmen en París. El público quedó helado, y la prensa la destrozó. Tres meses después, Bizet murió con treinta y seis años. A los pocos meses, Viena la ovacionó, y no paró más. ¿Qué aria reconocés?",
 ["MURIÓ","CREYENDO QUE","HABÍA FRACASADO"],"En mil","fracaso","¡QUÉ INJUSTO!",
 [(None,142),("Tres meses",101),("Viena",91)],[(None,"señala"),("fracaso","susto"),("En mil","explica"),("Tres meses","explica"),("Viena","festeja"),("Que aria","señala")],
 [("En mil","Tres meses","CARMEN, 1875:","SILENCIO Y CRÍTICAS"),("Tres meses","Viena","BIZET MURIÓ","A LOS 36"),("Viena","Que aria","¡OVACIÓN!","Y NO PARÓ MÁS")],
 ("Que aria","¿Qué aria","reconocés?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("m", "v"), 2.3)
    B = (64, 24, 24)
    P.tit(tp, w, ("PARÍS, 1875", "NUNCA LO SUPO", "¡TORERO, AH, TORERO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def carmen(x, y, e, boca):
        for i in range(4):
            a = 26 * math.sin(t * 2.4 + i * 0.4)
            tp.ellipse(x - (64 - i * 9) * e + a * 0.3, y - (30 + i * 22) * e, x + (64 - i * 9) * e + a * 0.3, y - (2 + i * 22) * e, fill=(214, 40, 50) if i % 2 == 0 else (40, 30, 40), outline=B, w=4)
        P.figura(tp, x, y, e, (214, 40, 50), pelo=(40, 26, 28), brazos=(150 + 8 * s, 64), codos=(24, 74), boca=boca, falda=None, pant=(214, 40, 50), borde=B)
        for i in range(4):
            tp.ellipse(x - (60 - i * 9) * e + 6 * s, y - (28 + i * 21) * e, x + (60 - i * 9) * e + 6 * s, y - (2 + i * 21) * e, fill=(214, 40, 50) if i % 2 == 0 else (54, 34, 44), outline=B, w=4)
        for j in range(5):
            q = j * 1.257
            tp.circle(x + 25 * e + 8 * e * math.cos(q), y - 193 * e + 8 * e * math.sin(q), 7 * e, fill=(240, 60, 70), outline=B, w=2)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(96, 40, 46))
        tp.poly([(240, 90), (150, 330), (330, 330)], fill=(180, 110, 90))
        carmen(240, 316, 0.98, 0.7)
        tp.rect(40, 312, 440, 360, fill=(50, 26, 32))
        for i in range(7):
            x = 66 + i * 58
            tp.circle(x, 334, 20, fill=((90, 60, 50), (170, 160, 150), (60, 44, 44))[i % 3], outline=B, w=4)
        for i, (x, y, tx) in enumerate(((96, 122, "¡MALA!"), (384, 122, "PUAJ"), (92, 214, "…"), (392, 214, "¡NO!"))):
            tp.rect(x - 48, y - 20, x + 48, y + 20, fill=(250, 240, 220), outline=B, w=4, r=8)
            tp.text(x, y, tx, "arialblack", 21, (170, 40, 40))
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(206, 196, 190))
        tp.rect(76, 104, 262, 322, fill=(140, 92, 54), outline=B, w=6, r=4)
        tp.rect(94, 122, 244, 304, fill=(236, 220, 190), outline=B, w=4)
        P.monigote(tp, 169, 340, 1.5, (50, 46, 60), pelo=(110, 70, 40), brazos=(14, 14), borde=B) if False else None
        tp.poly(P.suave([(112, 304), (122, 252), (169, 236), (216, 252), (226, 304)]), fill=(50, 46, 60), outline=B, w=4)
        tp.circle(169, 200, 42, fill=(240, 200, 166), outline=B, w=4)
        tp.poly(P.suave([(126, 206), (140, 256), (169, 270), (198, 256), (212, 206), (190, 222), (148, 222)]), fill=(120, 76, 44), outline=B, w=4)
        tp.poly(P.suave([(124, 196), (128, 158), (169, 146), (210, 158), (214, 196), (196, 176), (142, 176)]), fill=(120, 76, 44), outline=B, w=4)
        for d in (-1, 1):
            tp.circle(169 + d * 15, 198, 11, outline=B, w=4)
            tp.circle(169 + d * 15, 198, 3.6, fill=B)
        tp.line([(165, 198), (173, 198)], 3, B)
        tp.poly([(244, 104), (262, 104), (262, 170), (190, 104)], fill=(40, 36, 44))
        tp.text(352, 140, "GEORGES", "arialblack", 24, B)
        tp.text(352, 172, "BIZET", "arialblack", 34, (170, 40, 40))
        tp.text(352, 222, "1838", "arialblack", 26, B)
        tp.line([(320, 244), (384, 244)], 4, B)
        tp.text(352, 266, "1875", "arialblack", 26, B)
        P.notas(tp, t * 0.6, 292, 412, 300, 340, 4, (150, 120, 110), 0.8)
    else:
        tp.rect(40, 82, 440, 360, fill=(240, 170, 90))
        P.rayos(tp, 240, 226, 104, 126, 18, (255, 224, 140), t, 9)
        carmen(240, 340, 1.12, 0.9)
        for i in range(10):
            u = (t * 0.5 + i / 10) % 1
            x, y = 54 + (i * 43) % 380, 104 + 226 * u
            if abs(x - 240) > 60:
                for j in range(4):
                    q = j * 1.57 + t
                    tp.circle(x + 6 * math.cos(q), y + 6 * math.sin(q), 6, fill=(230, 40, 60), outline=B, w=1.6)
        for x in (92, 388):
            tp.text(x, 346, "¡BRAVO!", "arialblack", 20 + 2 * s, B)
""",size=72,sfx="boom",tit="Murió creyendo que Carmen era un fracaso 💔🌹",alts=("La ópera que triunfó cuando ya no estaba","Tres meses entre el papelón y la leyenda"),
 desc="Georges Bizet estrenó Carmen en París el 3 de marzo de 1875, con críticas durísimas. Murió tres meses después, a los 36 años. Ese mismo otoño europeo, Viena la recibió con entusiasmo, y hoy es una de las óperas más representadas del mundo.",q="¿Qué aria reconocés?",tags="#carmen #bizet #opera #historiadelamusica #curiosidadesdeguitarra",tt={"m":"Tres meses","v":"Viena"})

v(613,"Por qué le decían Camarón","turquesa","milonga",
 "¡El cantaor más famoso del flamenco se llama como un bicho del mar! José Monge era un chico gitano de San Fernando, en Cádiz: flaquito, rubio y de piel muy blanca. Su tío lo miró y dijo: ¡parecés un camarón! Y como a San Fernando le dicen La Isla, quedó Camarón de la Isla. ¿A vos qué apodo te pusieron?",
 ["¿POR QUÉ","LE DECÍAN","CAMARÓN?"],"José","bicho del mar","¿¡UN CAMARÓN!?",
 [(None,156),("Su tio",100),("quedo",92)],[(None,"señala"),("bicho del mar","susto"),("José","explica"),("Su tio","festeja"),("quedo","festeja"),("que apodo","señala")],
 [("José","Su tio","FLAQUITO, RUBIO","Y MUY BLANCO"),("Su tio","Y como","SU TÍO:","¡CAMARÓN!"),("Y como","que apodo","LA ISLA ES","SAN FERNANDO")],
 ("que apodo","¿Qué apodo","te pusieron?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("c", "i"), 2.3)
    B = (24, 60, 70)
    P.tit(tp, w, ("JOSÉ, DE CÁDIZ", "¡PARECÉS UN CAMARÓN!", "CAMARÓN DE LA ISLA")[k], AC, m=54 if k == 2 else 44)
    s = math.sin(t * 2.4)

    def chico(x, y, e, boca, br=(26, 26), co=(66, 66)):
        P.figura(tp, x, y, e, (250, 246, 240), pelo=(240, 196, 90), piel=(252, 224, 200), brazos=br, codos=co, boca=boca, falda=None, largo=False, pant=(50, 60, 80), borde=B)
        for i in range(7):
            q = math.radians(200 + i * 24)
            tp.circle(x + 27 * e * math.cos(q), y - 186 * e + 20 * e * math.sin(q), 9 * e, fill=(240, 196, 90), outline=B, w=3)

    def camaron(x, y, e, a=0):
        z = P.giro(x, y, e, a)
        for j in range(3):
            tp.line(P.suave([z(46, -28), z(78, -58 - j * 9 + 5 * s), z(112, -46 - j * 18), z(132, -8 - j * 30 + 6 * s)])[:-6], 4, B)
        for j in range(5):
            tp.line([z(26 - j * 15, 18), z(20 - j * 18 + 3 * math.sin(t * 5 + j), 44)], 5, B)
        tp.poly(P.suave([z(58, -26), z(44, -48), z(6, -52), z(-38, -34), z(-62, 6), z(-58, 44), z(-34, 40), z(-26, 16), z(0, 14), z(38, 12)]), fill=(255, 132, 100), outline=B, w=5)
        for j in range(4):
            q = 1.9 + j * 0.42
            tp.line([z(-6 + 50 * math.cos(q) - 6, 4 - 52 * math.sin(q)), z(-6 + 20 * math.cos(q), 6 - 12 * math.sin(q))], 4, B)
        for d in (-1, 1):
            tp.poly([z(-48, 40), z(-48 + d * 24, 66), z(-48 + d * 4, 72)], fill=(255, 160, 120), outline=B, w=4)
        tp.circle(*z(40, -30), 6 * e, fill=B)
        tp.circle(*z(42, -32), 2 * e, fill=WHITE)
    tp.rect(44, 82, 446, 360, fill=(170, 226, 240) if k < 2 else (255, 206, 130))
    if k < 2:
        for i, x in enumerate((60, 146, 300, 380)):
            h = (96, 70, 84, 62)[i]
            tp.rect(x, 262 - h, x + 76, 264, fill=WHITE, outline=B, w=3)
            tp.rect(x + 14, 262 - h + 20, x + 32, 262 - h + 42, fill=(70, 150, 190), outline=B, w=3)
            tp.rect(x + 46, 262 - h + 20, x + 64, 262 - h + 42, fill=(70, 150, 190), outline=B, w=3)
        tp.rect(44, 262, 446, 360, fill=(240, 214, 160))
    if k == 0:
        chico(168, 348, 1.0, 0.7)
        for i, tx in enumerate(("FLAQUITO", "RUBIO", "BLANCO")):
            on = P.fase(t, TT, ("f", "r", "l"), 0.8)
            q = 214 + i * 46
            v_ = on > i if TT else on >= i
            tp.rect(262, q - 19, 432, q + 19, fill=(255, 214, 90) if v_ else WHITE, outline=B, w=4, r=10)
            tp.text(347, q, tx, "arialblack", 24, B)
        P.notas(tp, t, 266, 430, 130, 184, 3, (30, 110, 130), 0.75)
    elif k == 1:
        P.figura(tp, 122, 350, 1.06, (90, 110, 80), pelo=(50, 40, 44), piel=(216, 160, 116), brazos=(22, 88 + 6 * s), codos=(14, 4), boca=0.9, falda=None, largo=False, pant=(70, 60, 60), sombrero=(60, 50, 50), borde=B)
        chico(238, 352, 0.76, 0.5, (20, 20), (20, 20))
        tp.ellipse(262, 92, 442, 246, fill=WHITE, outline=B, w=5)
        for r, x, y in ((11, 282, 246), (6, 264, 262)):
            tp.circle(x, y, r, fill=WHITE, outline=B, w=4)
        camaron(338, 178, 0.74, 4 * s)
    else:
        tp.rect(44, 258, 446, 360, fill=(70, 170, 200))
        for i in range(9):
            x = 50 + (i * 53 + t * 14) % 380
            tp.line([(x, 276 + (i % 4) * 22), (x + 20, 276 + (i % 4) * 22)], 4, (170, 226, 240))
        tp.ellipse(104, 306, 386, 372, fill=(246, 220, 160), outline=B, w=4) if False else tp.poly(P.suave([(96, 352), (150, 320), (245, 308), (340, 320), (394, 352)]), fill=(246, 220, 160), outline=B, w=4)
        tp.circle(385, 134, 32, fill=(255, 170, 80))
        chico(216, 344, 1.12, 0.9 if s > -0.4 else 0.4, (60 + 6 * s, 26), (70, 66))
        camaron(116, 214, 0.62, -8 + 5 * s)
        guitar(tp, 344, 300, 0.4, -14 + 2 * s, "criolla")
        P.notas(tp, t, 270, 420, 170, 260, 3, (190, 60, 50), 0.9)
""",size=78,sfx="magia",tit="¿Por qué le decían Camarón? 🦐🎤",alts=("El apodo se lo puso su tío","Flaquito, rubio y muy blanco: así nació el nombre"),
 desc="José Monge Cruz (1950-1992) nació en San Fernando, Cádiz, ciudad conocida como La Isla. Un tío le puso Camarón por lo flaco, lo rubio y lo blanco de su piel. Con ese nombre se convirtió en una de las voces más importantes del flamenco.",q="¿A vos qué apodo te pusieron?",tags="#camaron #flamenco #cadiz #guitarraflamenca #curiosidadesdeguitarra",tt={"f":"flaquito","r":"rubio","l":"muy blanca","c":"parecés un","i":"San Fernando le"})

v(614,"Se olvidó la letra y ganó un Grammy","oro","blues",
 "¡Se olvidó la letra delante de todos, y ganó un Grammy! Berlín, mil novecientos sesenta. Ella Fitzgerald canta Mack the Knife y, en la mitad, se queda en blanco. ¿Frenó? ¡Ni loca! Empezó a inventar versos sobre su propio olvido, imitó a Louis Armstrong, y siguió hasta el final. El público deliraba. ¿Qué hacés vos cuando te olvidás?",
 ["OLVIDÓ","LA LETRA Y","GANÓ UN GRAMMY"],"Berlin","letra","¿CÓMO SEGUÍA?",
 [(None,91),("Empezo",82),("El publico",103)],[(None,"señala"),("letra","susto"),("Berlin","explica"),("Ni loca","festeja"),("Empezo","explica"),("El publico","festeja"),("te olvidas","señala")],
 [("Berlin","Freno","ELLA FITZGERALD:","EN BLANCO"),("Freno","El publico","INVENTÓ VERSOS","EN EL MOMENTO"),("El publico","te olvidas","2 PREMIOS","GRAMMY")],
 ("te olvidas","¿Qué hacés","si te olvidás?"),"der","persiana","luces","""
    k = P.fase(t, TT, ("b", "p"), 2.3)
    B = (20, 16, 26)
    P.tit(tp, w, ("¿¿CÓMO SEGUÍA??", "¡LO INVENTO!", "¡QUÉ NOCHE, ELLA!")[k], AC, m=46)
    s = math.sin(t * 2.6)
    tp.poly([(150, 84), (210, 84), (300, 340), (60, 340)], fill=(70, 58, 40))
    tp.ellipse(56, 322, 304, 362, fill=(120, 96, 50))
    P.figura(tp, 178, 346, 1.12, (90, 130, 220), pelo=(40, 28, 32), piel=(150, 98, 70), brazos=((60, 60), (70 + 14 * s, 26), (110 + 10 * s, 110 - 10 * s))[k], codos=((96, 96), (60, 74), (30, 30))[k], boca=(0.2, 0.9 if s > -0.4 else 0.4, 0.9)[k], falda="larga", largo=False, borde=B, gira=0 if k else 0.4 * s)
    for i in range(6):
        q = math.radians(196 + i * 30)
        tp.circle(178 + 29 * math.cos(q), 346 - 188 * 1.12 + 20 * math.sin(q), 11, fill=(40, 28, 32))
    for i in range(3):
        tp.circle(178 + (i - 1) * 13, 346 - 134 * 1.12 + 3 * (1 - abs(i - 1)), 4, fill=WHITE)
    for d in (-1, 1):
        tp.circle(178 + d * 30, 346 - 166 * 1.12, 4.4, fill=(255, 224, 120))
    if k == 0:
        for i, (x, y) in enumerate(((326, 140), (392, 196), (320, 254), (404, 300))):
            tp.text(x, y + 6 * math.sin(t * 3 + i), "?", "arialblack", 60 + 12 * math.sin(t * 2.6 + i), (255, 206, 70) if i % 2 else WHITE)
        tp.text(76, 150, "…", "arialblack", 54, WHITE)
    elif k == 1:
        fr = ("¿Y AHORA", "QUÉ VIENE?", "¡NO ME", "ACUERDO!")
        tp.ellipse(262, 104, 444, 300, fill=WHITE, outline=AC, w=5)
        tp.poly([(284, 246), (238, 196), (272, 206)], fill=WHITE)
        for i, x in enumerate(fr):
            tp.text(353, 150 + i * 35, x, "arialblack", 21, B if i < 2 else (200, 60, 60))
        for i in range(4):
            u = (t * 0.5 + i / 4) % 1
            P.nota(tp, 290 + 40 * i, 346 - 30 * u, 0.7, (255, 206, 70))
    else:
        for i, x in enumerate((318, 402)):
            y = 236 - 5 * abs(math.sin(t * 3 + i))
            tp.rect(x - 34, y + 74, x + 34, y + 96, fill=(120, 80, 50), outline=AC, w=3, r=4)
            tp.rect(x - 22, y + 54, x + 22, y + 74, fill=(214, 160, 60), outline=B, w=3)
            tp.poly([(x - 9, y + 54), (x + 9, y + 54), (x + 16, y + 20), (x - 16, y + 20)], fill=(240, 190, 80), outline=B, w=3)
            tp.poly([(x - 14, y + 22), (x + 14, y + 22), (x + 34, y - 42), (x - 34, y - 42)], fill=(255, 214, 100), outline=B, w=4)
            tp.ellipse(x - 34, y - 54, x + 34, y - 30, fill=(150, 104, 40), outline=B, w=4)
            tp.line([(x + 14, y + 16), (x + 30, y + 26)], 5, (240, 190, 80))
        for i in range(12):
            u = (t * 0.4 + i / 12) % 1
            tp.rect(52 + (i * 71) % 380, 92 + 250 * u, 60 + (i * 71) % 380, 100 + 250 * u, fill=((255, 120, 110), (120, 210, 240), (255, 224, 120))[i % 3])
        tp.text(360, 122, "GRAMMY", "arialblack", 28, WHITE)
""",size=70,sfx="buzz",tit="Se olvidó la letra en vivo… ¡y ganó un Grammy! 🎤🏆",alts=("La mejor manera de equivocarse","Ella Fitzgerald se quedó en blanco y siguió igual"),
 desc="El 13 de febrero de 1960, en Berlín, Ella Fitzgerald se olvidó la letra de Mack the Knife y siguió improvisando versos sobre su propio olvido. El disco en vivo, Ella in Berlin, le dio dos premios Grammy.",q="¿Qué hacés vos cuando te olvidás la letra?",tags="#ellafitzgerald #jazz #macktheknife #improvisacion #curiosidadesdeguitarra",tt={"b":"inventar","p":"El publico"})

v(615,"Cindy Lou se llamaba Peggy Sue","rojo","rock",
 "¡Este clásico del rock and roll iba a tener el nombre de otra! Buddy Holly lo había escrito como Cindy Lou, por su sobrina. Pero el baterista le pidió un favor: ¿le ponés el nombre de mi chica? Se llamaba Peggy Sue. El tema fue un éxito, y al año siguiente, ¡se casaron! ¿Vos a quién le harías una canción?",
 ["ESTE ROCK","IBA A LLAMARSE","CINDY LOU"],"Buddy","otra","¿¡CINDY QUÉ!?",
 [(None,120),("Pero el baterista",96),("El tema fue",128)],[(None,"señala"),("otra","susto"),("Buddy","explica"),("un favor","explica"),("El tema fue","festeja"),("Vos a quien","señala")],
 [("Buddy","Pero el","ERA CINDY LOU,","POR LA SOBRINA"),("Pero el","El tema fue","EL BATERISTA","PIDIÓ UN FAVOR"),("El tema fue","Vos a quien","PEGGY SUE:","ÉXITO Y BODA")],
 ("Vos a quien","¿A quién le","harías una?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("f", "e"), 2.3)
    B = (60, 20, 26)
    P.tit(tp, w, ("CINDY LOU", "¿ME HACÉS UN FAVOR?", "PEGGY SUE")[k], AC, m=46)
    s = math.sin(t * 3)
    R = (214, 40, 50)

    def bateria(x, y, e):
        tp.circle(x, y - 40 * e, 44 * e, fill=(230, 90, 90), outline=B, w=5)
        tp.circle(x, y - 40 * e, 32 * e, fill=(250, 240, 224), outline=B, w=3)
        for d in (-1, 1):
            tp.ellipse(x + d * 40 * e - 26 * e, y - 104 * e, x + d * 40 * e + 26 * e, y - 84 * e, fill=(250, 240, 224), outline=B, w=4)
            tp.rect(x + d * 40 * e - 26 * e, y - 94 * e, x + d * 40 * e + 26 * e, y - 66 * e, fill=(230, 90, 90), outline=B, w=4, r=5)
        tp.line([(x + 74 * e, y), (x + 74 * e, y - 128 * e)], 5, B)
        tp.ellipse(x + 44 * e, y - 136 * e, x + 104 * e, y - 122 * e, fill=(255, 206, 90), outline=B, w=4)
    if k < 2:
        tp.rect(44, 82, 446, 360, fill=(250, 214, 176))
        tp.rect(44, 312, 446, 360, fill=(190, 120, 80))
        P.figura(tp, 124, 350, 1.02, (60, 70, 96), pelo=(50, 34, 30), boca=0.7 if k == 0 else 0.0, falda=None, largo=False, pant=(46, 50, 70), lentes=True, guita="electrica", borde=B)
        if k == 0:
            tp.rect(222, 108, 432, 300, fill=(255, 252, 244), outline=B, w=5, r=4)
            for i in range(6):
                tp.line([(236, 172 + i * 22), (418, 172 + i * 22)], 2, (190, 200, 224))
            tp.text(327, 142, "CINDY LOU", "arialblack", 30, R)
            for i, a in enumerate((150, 176, 130, 164)):
                tp.line([(240, 186 + i * 22), (240 + a, 186 + i * 22)], 6, (120, 110, 120))
            tp.text(327, 280, "MI SOBRINA", "arialblack", 19, B)
        else:
            P.figura(tp, 330, 344, 0.9, (240, 170, 70), pelo=(120, 76, 40), brazos=(84 + 6 * s, 40), codos=(76, 96), boca=0.8, falda=None, largo=False, pant=(60, 60, 90), borde=B)
            bateria(338, 356, 0.86)
            tp.ellipse(210, 92, 436, 156, fill=WHITE, outline=B, w=5)
            tp.poly([(300, 150), (322, 176), (330, 150)], fill=WHITE)
            tp.text(323, 124, "¡PEGGY SUE!", "arialblack", 24, R)
            for i in range(3):
                u = (t * 0.6 + i / 3) % 1
                P.corazon(tp, 420 - 12 * math.sin(i * 2 + t), 250 - 70 * u, 8 + 5 * u, R)
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 200, 190))
        P.rayos(tp, 245, 226, 112, 130, 20, (255, 230, 210), t, 9)
        P.figura(tp, 186, 350, 1.02, (50, 54, 76), pelo=(120, 76, 40), brazos=(30, 44), codos=(20, 40), boca=0.6, falda=None, largo=False, pant=(50, 54, 76), borde=B)
        P.figura(tp, 296, 350, 0.98, (252, 250, 246), pelo=(236, 190, 90), brazos=(44, 30), codos=(40, 96), boca=0.6, falda="larga", panio=None, borde=B)
        for i in range(5):
            tp.circle(296 + (i - 2) * 13, 350 - 200 * 0.98 - (6 if i % 2 else 0), 6, fill=(255, 150, 170), outline=B, w=2)
        for i in range(4):
            q = i * 1.57
            tp.circle(336 + 8 * math.cos(q), 246 + 8 * math.sin(q), 9, fill=(255, 120, 140), outline=B, w=2.4)
        P.disco(tp, 96, 146, 42, R, t, vueltas=0.7)
        P.disco(tp, 394, 146, 42, (60, 110, 200), t + 0.4, vueltas=0.7)
        for i in range(9):
            u = (t * 0.45 + i / 9) % 1
            P.corazon(tp, 62 + (i * 47) % 374, 340 - 240 * u, 7 + 4 * math.sin(i), R)
""",size=74,sfx="chime",tit="Este rock iba a llevar el nombre de otra 😳🥁",alts=("El favor que le pidió el baterista a Buddy Holly","Cómo Cindy Lou se convirtió en Peggy Sue"),
 desc="Buddy Holly pensó Peggy Sue (1957) como Cindy Lou, por su sobrina. El baterista Jerry Allison lo convenció de cambiarle el nombre por el de Peggy Sue Gerron, la chica con la que salía. Se casaron en 1958, y Holly escribió la segunda parte: Peggy Sue Got Married.",q="¿Vos a quién le harías una canción?",tags="#buddyholly #peggysue #rockandroll #historiadelrock #curiosidadesdeguitarra",tt={"f":"un favor","e":"El tema fue"})

v(616,"Los lentes de Roy Orbison","pizarra","pop",
 "¡Sus famosos lentes negros fueron un olvido! Roy Orbison usaba anteojos con mucho aumento. Un día los dejó en un avión, y solo le quedaban los de sol. ¡Tuvo que salir a tocar así! Después giró con Los Beatles, las fotos recorrieron el mundo, y no se los sacó más. Sí, es el de Pretty Woman. ¿Qué te olvidaste vos en un viaje?",
 ["SUS LENTES","NEGROS FUERON","UN OLVIDO"],"Roy","olvido","¿¡DÓNDE LOS DEJÉ!?",
 [(None,109),("Tuvo que",103),("no se los",86)],[(None,"señala"),("olvido","susto"),("Roy","explica"),("Tuvo que","festeja"),("Despues giro","explica"),("Pretty Woman","festeja"),("Que te","señala")],
 [("Roy","Tuvo que","LOS COMUNES,","EN EL AVIÓN"),("Tuvo que","es el de","GIRA CON BEATLES:","SOLO LOS DE SOL"),("es el de","Que te","OH, PRETTY","WOMAN")],
 ("Que te","¿Qué olvidaste","en un viaje?"),"izq","fundido","luces","""
    k = P.fase(t, TT, ("t", "m"), 2.3)
    P.tit(tp, w, ("OLVIDADOS EN EL AVIÓN", "SOLO QUEDAN ESTOS", "ROY ORBISON")[k], AC, m=44)
    s = math.sin(t * 2.4)
    Z = (30, 60, 50)

    def lentes(x, y, e, osc):
        for d in (-1, 1):
            tp.line([(x + d * 62 * e, y - 6 * e), (x + d * 78 * e, y - 16 * e)], 7 * e, TIZA)
            tp.rect(x + d * 36 * e - 27 * e, y - 21 * e, x + d * 36 * e + 27 * e, y + 21 * e, fill=(18, 22, 26) if osc else (170, 214, 226), outline=TIZA, w=max(3, 6 * e), r=9 * e)
            tp.line([(x + d * 36 * e - 15 * e, y + 7 * e), (x + d * 36 * e + 1 * e, y - 11 * e)], 4 * e, (110, 120, 130) if osc else WHITE)
        tp.line([(x - 10 * e, y - 5 * e), (x + 10 * e, y - 5 * e)], 6 * e, TIZA)
    if k == 0:
        x, y = 240, 172 + 5 * s
        z = P.giro(x, y, 1, -5)
        tp.poly([z(30, 12), z(-30, 78), z(-58, 78), z(-24, 10)], fill=(110, 130, 140), outline=TIZA, w=4)
        tp.poly(P.suave([z(176, 0), z(140, -30), z(-120, -32), z(-170, -10), z(-150, 24), z(130, 28)]), fill=(214, 224, 230), outline=TIZA, w=5)
        tp.poly([z(-140, -22), z(-186, -74), z(-160, -76), z(-100, -28)], fill=(214, 90, 80), outline=TIZA, w=4)
        for i in range(8):
            tp.circle(*z(-96 + i * 28, -7), 8, fill=(90, 150, 180), outline=Z, w=3)
        tp.poly([z(20, 16), z(-70, 66), z(-34, 66), z(74, 14)], fill=(170, 184, 192), outline=TIZA, w=4)
        lentes(240, 306, 1.1, False)
        for i in range(3):
            tp.text(120 + i * 120, 356 - 4 * abs(math.sin(t * 4 + i)), "¿?", "arialblack", 21, ROJO) if False else None
        tp.text(98, 306, "¡CHAU!", "arialblack", 22, (255, 190, 110))
        tp.text(384, 306, "¡CHAU!", "arialblack", 22, (255, 190, 110))
    elif k == 1:
        tp.circle(240, 212, 82, fill=(246, 210, 176), outline=TIZA, w=5)
        tp.poly(P.suave([(152, 206), (150, 150), (190, 112), (240, 104), (290, 112), (330, 150), (328, 206), (306, 166), (250, 150), (190, 162)]), fill=(24, 24, 30), outline=TIZA, w=4)
        lentes(240, 212, 1.24, True)
        tp.arc(240, 244, 26, 25, 155, 5, Z)
        tp.poly(P.suave([(130, 362), (150, 320), (200, 300), (240, 306), (280, 300), (330, 320), (350, 362)]), fill=(24, 24, 30), outline=TIZA, w=5)
        for i in range(3):
            d = (i * 0.9 + t * 1.6) % 3
            if d < 0.5:
                x, y = ((86, 150), (398, 160), (90, 280))[i]
                P.rayos(tp, x, y, 12, 34, 9, (255, 236, 150), t, 6)
                tp.circle(x, y, 11, fill=WHITE)
    else:
        P.figura(tp, 138, 352, 1.1, (24, 24, 30), pelo=(24, 24, 30), boca=0.8 if s > -0.3 else 0.3, falda=None, largo=False, pant=(24, 24, 30), guita="electrica", borde=TIZA)
        yy = 352 - 172 * 1.1
        for d in (-1, 1):
            tp.rect(138 + d * 12 - 10, yy - 8, 138 + d * 12 + 10, yy + 7, fill=(18, 22, 26), outline=TIZA, w=2.4, r=3)
        tp.line([(134, yy - 2), (142, yy - 2)], 3, TIZA)
        for i, (x, y, tx, z_) in enumerate(((374, 112, "OH,", 30), (374, 250, "PRETTY", 33), (374, 294, "WOMAN", 35))):
            tp.text(x, y + 4 * math.sin(t * 3 + i), tx, "arialblack", z_, (255, 190, 110) if i % 2 else WHITE)
        P.notas(tp, t, 330, 430, 156, 200, 3, VERDE, 0.8)
""",size=74,sfx="buzz",tit="Los lentes negros de Roy Orbison fueron… ¡un olvido! 🕶️✈️",alts=("Se olvidó los anteojos en un avión y creó un estilo","El look más famoso del rock nació por distraído"),
 desc="Roy Orbison usaba anteojos con mucho aumento. En 1963 los dejó en un avión y tuvo que actuar con los de sol, que también eran recetados. Las fotos de la gira británica con Los Beatles recorrieron el mundo, y ese quedó como su estilo para siempre.",q="¿Qué te olvidaste vos en un viaje?",tags="#royorbison #prettywoman #thebeatles #historiadelrock #curiosidadesdeguitarra",tt={"t":"Tuvo que","m":"es el de"})

v(617,"Una banda entera sin avisarles","azul","pop",
 "¡A este dúo le metieron una banda entera en su canción, sin avisarles! Simon y Garfunkel grabaron El sonido del silencio con una sola guitarra. No pasó nada, y el dúo se separó. Hasta que el productor, por su cuenta, le agregó guitarra eléctrica, bajo y batería. ¡Llegó al número uno! Y se tuvieron que volver a juntar. ¿Vos qué versión preferís?",
 ["LES METIERON","UNA BANDA","SIN AVISAR"],"Simon","avisarles","¿¡Y ESA BATERÍA!?",
 [(None,87),("Hasta que",82),("numero uno",147)],[(None,"señala"),("avisarles","susto"),("Simon","explica"),("Hasta que","explica"),("numero uno","festeja"),("Vos que","señala")],
 [("Simon","Hasta que","1964: DOS VOCES","Y UNA GUITARRA"),("Hasta que","numero uno","EL PRODUCTOR SUMÓ","TODA UNA BANDA"),("numero uno","Vos que","N.º 1 Y","OTRA VEZ JUNTOS")],
 ("Vos que","¿Qué versión","preferís?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("p", "u"), 2.3)
    B = (30, 40, 76)
    P.tit(tp, w, ("1964: NO PASÓ NADA", "¡SHHH! QUE NO SE ENTEREN", "¡NÚMERO UNO!")[k], AC, m=42)
    s = math.sin(t * 2.4)

    def duo(x, y, e, b=0.7, juntos=True):
        a = P.figura(tp, x - (44 if juntos else 96), y, e, (90, 110, 90), pelo=(60, 42, 34), boca=b, falda=None, largo=False, pant=(60, 64, 84), guita="acustica" if juntos else None, brazos=(18, 18), borde=B, gira=-0.6 if not juntos else 0)
        c_ = x + (70 if juntos else 100)
        P.figura(tp, c_, y, e * 1.08, (170, 90, 80), pelo=(236, 200, 110), boca=b, falda=None, largo=False, pant=(80, 74, 70), brazos=(20, 20), borde=B, gira=0.6 if not juntos else 0)
        for i in range(8):
            q = math.radians(186 + i * 25)
            tp.circle(c_ + 30 * e * math.cos(q), y - 188 * e * 1.08 + 24 * e * math.sin(q), 11 * e, fill=(236, 200, 110), outline=B, w=2.6)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(206, 222, 244))
        tp.rect(28, 318, 452, 360, fill=(150, 170, 206))
        duo(226, 346, 0.98)
        tp.text(394, 128, "UNA SOLA", "arialblack", 17, B)
        tp.text(394, 150, "GUITARRA", "arialblack", 17, B)
        P.notas(tp, t * 0.6, 60, 130, 124, 200, 2, (110, 130, 180), 0.8)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(60, 70, 110))
        x = 56
        for i, (tx, c) in enumerate((("VOZ 1", (120, 170, 240)), ("VOZ 2", (120, 170, 240)), ("ACÚSTICA", (120, 170, 240)), ("ELÉCTRICA", (255, 120, 90)), ("BAJO", (255, 190, 80)), ("BATERÍA", (110, 210, 130)))):
            y = 110 + i * 42
            on = i < 3 or P.tramo(t, TT, "p", 3.0, 4.2) * 3 > i - 2.6
            tp.rect(40, y - 18, 440, y + 18, fill=(40, 48, 80), outline=(100, 112, 160), w=3, r=6)
            if on:
                tp.rect(154, y - 14, 436, y + 14, fill=c, r=5)
                for j in range(34):
                    h = 3 + 9 * abs(math.sin(j * 0.9 + i * 2) * math.sin(j * 0.37 + i))
                    tp.line([(162 + j * 8, y - h), (162 + j * 8, y + h)], 3, WHITE)
                if i > 2:
                    tp.text(50, y, "+", "arialblack", 26, c, anchor="lm") if False else None
            tp.text(148, y, tx, "arialblack", 15, WHITE if on else (110, 120, 160), anchor="rm")
        xx = 162 + (t * 60) % 268
        tp.line([(xx, 94), (xx, 338)], 4, (255, 240, 120))
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 214, 120))
        P.rayos(tp, 240, 220, 118, 136, 20, (255, 236, 180), t, 9)
        tp.rect(80, 316, 400, 360, fill=(60, 90, 190), outline=B, w=5, r=6)
        tp.text(240, 339, "ENERO DE 1966", "arialblack", 24, WHITE)
        duo(226, 318, 0.96, 0.9)
        tp.circle(392, 132, 36, fill=(220, 50, 60), outline=B, w=5)
        tp.text(392, 132, "1", "arialblack", 48, WHITE)
""",size=74,sfx="boom",tit="Le agregaron una banda entera… sin avisarles 🤫🥁",alts=("El dúo se había separado, y la canción llegó al 1","El sonido del silencio y la banda secreta"),
 desc="Simon y Garfunkel grabaron El sonido del silencio en 1964, solo con voces y guitarra. El disco fracasó y se separaron. En 1965 el productor Tom Wilson le sumó guitarra eléctrica, bajo y batería sin consultarlos, y en enero de 1966 fue número uno en Estados Unidos.",q="¿Vos qué versión preferís?",tags="#simonandgarfunkel #elsonidodelsilencio #folkrock #historiadelrock #curiosidadesdeguitarra",tt={"p":"por su cuenta","u":"número uno"})

v(618,"El perro que escuchaba discos","naranja","folk",
 "¡El perro más famoso de la música existió de verdad! Se llamaba Nipper, y vivía en Inglaterra. Su dueño, el pintor Francis Barraud, recordaba cómo ladeaba la cabeza para escuchar el fonógrafo, y lo pintó así. Nadie quería el cuadro, hasta que una discográfica lo compró por cien libras. ¡Y ladró en millones de discos! ¿Tu mascota escucha cuando tocás?",
 ["ESTE PERRO","ESCUCHABA","DISCOS"],"Se llamaba","de verdad","¡GUAU!",
 [(None,83),("dueño",125),("discografica",143)],[(None,"señala"),("de verdad","susto"),("Se llamaba","explica"),("lo pinto","explica"),("millones","festeja"),("Tu mascota","señala")],
 [("Se llamaba","Nadie queria","NIPPER,","DE INGLATERRA"),("Nadie queria","ladro en","RECHAZADO…","Y VENDIDO EN £100"),("ladro en","Tu mascota","LA VOZ DEL AMO,","EN MILLONES")],
 ("Tu mascota","¿Tu mascota","te escucha?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("n", "m"), 2.3)
    B = (64, 38, 26)
    P.tit(tp, w, ("¿QUIÉN HABLA AHÍ?", "¡CIEN LIBRAS!", "LA VOZ DEL AMO")[k], AC, m=46)
    s = math.sin(t * 2.2)

    def nipper(x, y, e, lad=1.0):
        z = P.giro(x, y, e, 0)
        W, N = (252, 248, 240), (90, 62, 48)
        tp.poly(P.suave([z(26, 0), z(-46, 0), z(-58, -34), z(-34, -76), z(-2, -104), z(22, -92), z(26, -50)]), fill=W, outline=B, w=5)
        tp.line([z(16, -56), z(20, -4)], 20 * e, B)
        tp.line([z(16, -56), z(20, -6)], 12 * e, W)
        tp.line(P.suave([z(-52, -14), z(-76, -26), z(-82, -48 + 8 * s)])[:-6], 10 * e, B)
        tp.line(P.suave([z(-52, -14), z(-76, -26), z(-82, -48 + 8 * s)])[:-6], 5 * e, W)
        tp.ellipse(*z(-52, -20), *z(-14, 4), fill=W, outline=B, w=4)
        h = P.giro(*z(12, -118), e, -16 * lad - 4 * s)
        tp.poly(P.suave([h(-30, -8), h(-22, -34), h(8, -38), h(30, -20), h(58, -10), h(60, 6), h(30, 16), h(-8, 24), h(-28, 14)]), fill=W, outline=B, w=5)
        tp.poly(P.suave([h(-28, -30), h(-42, -20), h(-44, 14), h(-24, 20), h(-14, -8)]), fill=N, outline=B, w=4)
        tp.poly(P.suave([h(10, -36), h(26, -46), h(38, -26), h(22, -20)]), fill=N, outline=B, w=4)
        tp.circle(*h(16, -10), 4.6 * e, fill=B)
        tp.ellipse(*h(50, -14), *h(66, 0), fill=B)
        tp.arc(*h(40, 0), 12 * e, 30, 130, 3, B)
        tp.poly([z(-2, -88), z(26, -84), z(26, -74), z(-4, -76)], fill=(210, 60, 50), outline=B, w=3)

    def fono(x, y, e):
        z = P.giro(x, y, e, 0)
        tp.rect(*z(-52, -34), *z(52, 0), fill=(150, 92, 54), outline=B, w=5, r=4)
        tp.rect(*z(-60, -4), *z(60, 8), fill=(120, 72, 42), outline=B, w=4, r=3)
        tp.ellipse(*z(-40, -48), *z(40, -30), fill=(40, 36, 44), outline=B, w=4)
        tp.line(P.suave([z(30, -40), z(46, -64), z(30, -88), z(6, -92)])[:-6], 13 * e, B)
        tp.line(P.suave([z(30, -40), z(46, -64), z(30, -88), z(6, -92)])[:-6], 7 * e, (230, 180, 80))
        tp.poly([z(14, -82), z(14, -104), z(-52, -148), z(-52, -40)], fill=(240, 190, 90), outline=B, w=5)
        tp.ellipse(*z(-68, -150), *z(-38, -38), fill=(200, 140, 56), outline=B, w=5)
        return z(-60, -94)
    if k == 1:
        tp.rect(28, 82, 452, 360, fill=(236, 220, 196))
        tp.rect(50, 96, 300, 306, fill=(206, 150, 70), outline=B, w=6, r=4)
        tp.rect(68, 114, 282, 288, fill=(120, 84, 60), outline=B, w=4)
        nipper(130, 276, 0.8)
        a, b = fono(238, 270, 0.78)
        P.figura(tp, 386, 352, 1.0, (70, 90, 130), pelo=(90, 60, 40), brazos=(64, 22), codos=(46, 14), boca=0.7, falda=None, largo=False, pant=(70, 60, 60), barba=(110, 74, 48), borde=B)
        tp.rect(104, 312, 246, 350, fill=(250, 240, 214), outline=B, w=4, r=4)
        tp.text(175, 331, "£100", "arialblack", 28, (40, 130, 70))
        P.corazon(tp, 350, 116 + 5 * s, 13, (230, 80, 80))
    elif k == 0:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 184))
        tp.rect(28, 316, 452, 360, fill=(190, 130, 84))
        tp.ellipse(60, 322, 420, 358, fill=(214, 96, 76), outline=B, w=4)
        nipper(142, 344, 1.3)
        a, b = fono(352, 340, 1.2)
        for i in range(3):
            u = (t * 0.7 + i / 3) % 1
            tp.arc(a + 14, b, 24 + 44 * u, 140, 220, 5, (230, 110, 60))
        tp.text(262, 116 + 4 * s, "¿?", "arialblack", 40, (210, 90, 50))
    else:
        tp.rect(28, 82, 452, 360, fill=(180, 50, 50))
        z = P.giro(240, 222, 1, 0)
        tp.circle(240, 222, 134, fill=(30, 28, 34), outline=(20, 18, 22), w=4)
        for r in (124, 114, 104, 94):
            tp.circle(240, 222, r, outline=(62, 58, 68), w=2)
        a = t * 60
        for d in (0, 180):
            tp.arc(240, 222, 109, a + d, a + d + 26, 16, (90, 86, 98))
        tp.circle(240, 222, 84, fill=(250, 226, 170), outline=B, w=4)
        nipper(206, 270, 0.62)
        fono(276, 266, 0.56)
        tp.circle(240, 222, 6, fill=(20, 18, 22))
        for i, x in enumerate((74, 406)):
            tp.text(x, 130 + 4 * math.sin(t * 4 + i), "¡GUAU!", "arialblack", 23, WHITE)
        P.notas(tp, t, 50, 100, 230, 330, 2, (255, 214, 90), 0.9)
        P.notas(tp, t + 1, 390, 440, 230, 330, 2, (255, 214, 90), 0.9)
""",size=80,sfx="chime",tit="El perro de los discos existió de verdad 🐶💿",alts=("Nipper, el perro más escuchador de la historia","Nadie quería este cuadro… y ladró en millones de discos"),
 desc="Nipper vivió en Inglaterra (1884-1895). El pintor Francis Barraud lo recordaba escuchando un fonógrafo y lo pintó en 1898. En 1899 la Gramophone Company le pagó 100 libras por el cuadro y los derechos: así nació La voz del amo, símbolo de HMV y de la RCA.",q="¿Tu mascota escucha cuando tocás?",tags="#nipper #lavozdelamo #vinilos #perros #curiosidadesdeguitarra",tt={"n":"Nadie querí","m":"ladró en"})

v(619,"El baile griego que inventó una película","turquesa","folk",
 "¡El baile griego más famoso no es tradicional: lo inventó una película! En mil novecientos sesenta y cuatro, Anthony Quinn tenía que bailar en la playa para Zorba el griego, pero se había lastimado el pie y no podía saltar. ¿La solución? Arrastrar los pasos, y acelerar de a poco. Nació el sirtaki, y hoy lo baila toda Grecia. ¿Lo bailaste alguna vez?",
 ["ESTE BAILE","GRIEGO ES","DE PELÍCULA"],"En mil","pelicula","¿¡DE MENTIRA!?",
 [(None,129),("para Zorba",92),("Nacio",129)],[(None,"señala"),("pelicula","susto"),("En mil","explica"),("lastimado","susto"),("La solucion","explica"),("Nacio","festeja"),("Lo bailaste","señala")],
 [("En mil","La solucion","ANTHONY QUINN,","CON EL PIE ROTO"),("La solucion","Nacio","ARRASTRAR… ¡Y","DE A POCO, CORRER!"),("Nacio","Lo bailaste","SIRTAKI:","MÁS NUEVO QUE EL ROCK")],
 ("Lo bailaste","¿Lo bailaste","alguna vez?"),"der","barrido","notas","""
    k = P.fase(t, TT, ("s", "n"), 2.3)
    B = (24, 60, 80)
    P.tit(tp, w, ("¡AY, EL PIE!", "ARRASTRÁ… ¡Y ACELERÁ!", "¡OPA! ¡SIRTAKI!")[k], AC, m=44)
    s = math.sin(t * 2.4)
    tp.rect(44, 82, 446, 360, fill=(150, 214, 240))
    tp.rect(44, 232, 446, 300, fill=(40, 140, 200))
    for i in range(8):
        x = 48 + (i * 57 + t * 10) % 370
        tp.line([(x, 246 + (i % 3) * 16), (x + 26, 246 + (i % 3) * 16)], 4, (150, 214, 240))
    tp.rect(44, 296, 446, 360, fill=(246, 222, 166))
    for i, x in enumerate((60, 112)):
        if k < 2:
            tp.rect(x, 196 - i * 16, x + 50, 236, fill=WHITE, outline=B, w=3)
            tp.ellipse(x + 5, 176 - i * 16, x + 45, 214 - i * 16, fill=(40, 110, 190), outline=B, w=3)
            tp.rect(x, 196 - i * 16, x + 50, 236, fill=WHITE, outline=B, w=3)
            tp.rect(x + 18, 212, x + 32, 236, fill=(40, 110, 190))
    if k == 0:
        x, y = 262, 346
        P.figura(tp, x, y, 1.12, (60, 60, 76), pelo=(120, 116, 116), piel=(226, 176, 136), brazos=(70 + 5 * s, 60), codos=(30, 40), boca=-0.8, falda=None, largo=False, pant=(60, 60, 76), borde=B)
        tp.ellipse(x + 4, y - 20, x + 42, y + 8, fill=WHITE, outline=B, w=4)
        for i in range(3):
            tp.line([(x + 12 + i * 9, y - 18), (x + 8 + i * 9, y + 5)], 3, (200, 206, 214))
        for i in range(5):
            a = math.radians(-70 + i * 28 + 6 * s)
            tp.line([(x + 24 + 34 * math.cos(a), y - 6 + 34 * math.sin(a)), (x + 24 + 50 * math.cos(a), y - 6 + 50 * math.sin(a))], 6, (230, 60, 60))
        tp.text(384, 152 + 4 * s, "¡AUCH!", "arialblack", 30, (210, 50, 50))
        tp.text(384, 190, "¿Y EL SALTO?", "arialblack", 15, B)
    elif k == 1:
        u = P.tramo(t, TT, "s", 4.0, 4.6)
        v_ = 1.4 + 7 * u
        x = 190
        paso = 16 * math.sin(t * v_)
        P.figura(tp, x, 346, 1.1, (60, 60, 76), pelo=(120, 116, 116), piel=(226, 176, 136), brazos=(92 + 5 * s, 92 - 5 * s), codos=(4, 4), boca=0.7, falda=None, largo=False, pant=(60, 60, 76), paso_=paso, borde=B)
        for d in (-1, 1):
            tp.line(P.suave([(x + d * 40 + paso, 354), (x + d * 56 + paso, 350), (x + d * 78 + paso, 356)])[:-6], 5, (206, 170, 110))
        tp.text(372, 122, "VELOCIDAD", "arialblack", 18, B)
        tp.rect(306, 136, 438, 164, fill=WHITE, outline=B, w=4, r=8)
        tp.rect(310, 140, 310 + 124 * max(0.08, min(1, u)), 160, fill=(255, int(150 - 90 * min(1, u)), 70), r=6)
        P.notas(tp, t * (0.6 + u), 310, 430, 186, 226, 4, (30, 70, 110), 0.7)
    else:
        q = 14 * math.sin(t * 6)
        for i, x in enumerate((96, 194, 292, 390)):
            f_ = i % 2 == 1
            P.figura(tp, x, 344 - 5 * abs(math.sin(t * 6)), 0.98, ((250, 246, 240), (220, 70, 80), (250, 246, 240), (50, 130, 200))[i], pelo=((50, 36, 34), (80, 50, 36), (120, 116, 116), (40, 30, 30))[i], piel=(230, 182, 142), brazos=(24 if i == 0 else 104, 24 if i == 3 else 104), codos=(8 if i == 0 else -10, 8 if i == 3 else -10), boca=0.9, falda="corta" if f_ else None, largo=f_, pant=(40, 60, 100), paso_=q, borde=B, faja=(50, 130, 200) if not f_ else None)
        P.notas(tp, t * 1.4, 60, 430, 112, 134, 6, (30, 70, 110), 0.62)
""",size=76,sfx="magia",tit="El sirtaki no es tradicional… ¡es de película! 🇬🇷💃",alts=("Un pie lastimado creó el baile más griego","Zorba arrastraba los pies por esto"),
 desc="El sirtaki se creó para la película Zorba el griego (1964), con coreografía de Giorgos Provias y música de Mikis Theodorakis, a partir de danzas tradicionales. Anthony Quinn contó que se había roto un pie y que por eso arrastraba el paso en lugar de saltar.",q="¿Lo bailaste alguna vez?",tags="#zorbaelgriego #sirtaki #grecia #theodorakis #curiosidadesdeguitarra",tt={"s":"Arrastrar los","n":"Nació el"})

v(620,"La música que se hizo con tijera","violeta","lofi",
 "¡Esta música futurista se hizo con una tijera! Es la de Doctor Who, de mil novecientos sesenta y tres, y todavía no se vendían sintetizadores. Delia Derbyshire grabó una sola cuerda pulsada y unos zumbidos eléctricos, y armó la melodía pegando pedacitos de cinta, nota por nota. El compositor la escuchó y preguntó: ¿esto lo escribí yo? ¿Vos la reconocés?",
 ["MÚSICA HECHA","CON TIJERA","Y CINTA"],"Doctor Who","tijera","¡CHAC, CHAC!",
 [(None,87),("Delia",111),("El compositor",78)],[(None,"señala"),("tijera","susto"),("Doctor Who","explica"),("Delia","explica"),("nota por nota","festeja"),("Vos la","señala")],
 [("Doctor Who","Delia","DOCTOR WHO:","SIN SINTETIZADORES"),("Delia","El compositor","DELIA DERBYSHIRE:","CORTAR Y PEGAR"),("El compositor","Vos la","¿ESTO LO","ESCRIBÍ YO?")],
 ("Vos la","¿Vos la","reconocés?"),"izq","fundido","luces","""
    k = P.fase(t, TT, ("d", "c"), 2.3)
    P.tit(tp, w, ("1963, EL FUTURO", "NOTA POR NOTA", "¿LO ESCRIBÍ YO?")[k], AC, m=46)
    s = math.sin(t * 2.4)
    B = (24, 14, 44)

    def carrete(x, y, r, g):
        tp.circle(x, y, r, fill=(200, 206, 224), outline=B, w=4)
        for j in range(3):
            q = g + j * 2.094
            tp.circle(x + r * 0.55 * math.cos(q), y + r * 0.55 * math.sin(q), r * 0.24, fill=(60, 44, 90))
        tp.circle(x, y, r * 0.16, fill=B)
    if k == 0:
        cx, cy = 240, 222
        for i in range(26):
            u = ((i * 0.618 + t * 0.35) % 1) ** 1.6
            a = i * 2.399 + t * 0.8 + u * 2.4
            r = 16 + 190 * u
            x, y = cx + r * math.cos(a), cy + r * math.sin(a) * 0.72
            if 36 < x < 444 and 84 < y < 360:
                tp.circle(x, y, 1.5 + 6 * u, fill=((190, 120, 255), (110, 200, 255), (255, 170, 230))[i % 3])
        e = 0.86 + 0.08 * s
        z = P.giro(cx, cy, e, 9 * math.sin(t * 1.6))
        tp.poly([z(-40, -78), z(40, -78), z(40, 82), z(-40, 82)], fill=(40, 90, 200), outline=WHITE, w=5)
        tp.poly([z(-46, -90), z(46, -90), z(46, -72), z(-46, -72)], fill=(30, 70, 170), outline=WHITE, w=4)
        tp.poly([z(-9, -106), z(9, -106), z(9, -90), z(-9, -90)], fill=(255, 240, 150), outline=WHITE, w=3)
        for d in (-1, 1):
            for j in range(3):
                x0, y0 = d * 19 - 14, -62 + j * 46
                tp.poly([z(x0, y0), z(x0 + 28, y0), z(x0 + 28, y0 + 36), z(x0, y0 + 36)], fill=(255, 246, 190) if j == 0 else (30, 72, 176), outline=WHITE, w=3)
        P.notas(tp, t, 60, 130, 130, 330, 3, AC, 0.9)
        P.notas(tp, t + 1, 350, 420, 130, 330, 3, AC, 0.9)
    elif k == 1:
        carrete(96, 146, 48, t * 3)
        carrete(384, 146, 48, t * 3)
        y = 250
        tp.line([(96, 194), (70, y)], 5, (176, 120, 80))
        tp.line([(384, 194), (410, y)], 5, (176, 120, 80))
        n = 7
        lle = P.tramo(t, TT, "d", 4.5, 4.0) * n
        for i in range(n):
            x = 62 + i * 51
            ok = lle > i
            dy = 0 if ok else 34 + 6 * math.sin(t * 3 + i)
            an = 0 if ok else 14 * math.sin(i * 2 + t)
            z = P.giro(x + 24, y + dy, 1, an)
            tp.poly([z(-23, -15), z(23, -15), z(23, 15), z(-23, 15)], fill=(206, 146, 96), outline=B, w=3)
            tp.text(x + 24, y + dy, ("♪", "♫")[i % 2], "arialblack", 22, B)
            if ok and i:
                tp.poly([(x - 5, y - 18), (x + 7, y - 18), (x + 5, y + 18), (x - 7, y + 18)], fill=(250, 246, 220), outline=B, w=2)
        a = 12 + 12 * math.sin(t * 9)
        X, Y = 240, 170
        for d in (-1, 1):
            q = math.radians(90 + d * a)
            tp.line([(X, Y), (X + 52 * math.cos(q), Y + 52 * math.sin(q))], 11, (220, 226, 240))
            tp.line([(X, Y), (X - 26 * math.cos(q), Y - 26 * math.sin(q))], 8, (240, 90, 130))
            tp.circle(X - 40 * math.cos(q), Y - 40 * math.sin(q), 15, outline=(240, 90, 130), w=7)
        tp.circle(X, Y, 5, fill=B)
        tp.text(240, 342, "CORTÁ, PEGÁ, REPETÍ", "arialblack", 20, WHITE)
    else:
        P.figura(tp, 136, 350, 0.96, (90, 170, 150), pelo=(170, 96, 50), brazos=(24, 60 + 5 * s), codos=(20, 60), boca=0.4, borde=B, falda="corta")
        P.figura(tp, 346, 350, 0.96, (150, 140, 190), pelo=(110, 76, 60), brazos=(100, 100), codos=(60, 60), boca=0.8, borde=B, falda=None, largo=False, pant=(100, 96, 150))
        tp.ellipse(236, 86, 444, 142, fill=WHITE, outline=AC, w=4) if False else None
        tp.text(346, 116, "¿¿YO??", "arialblack", 32, (255, 214, 90))
        tp.rect(44, 88, 226, 136, fill=WHITE, outline=AC, w=5, r=12)
        tp.poly([(122, 133), (134, 147), (148, 133)], fill=WHITE)
        tp.text(135, 112, "CASI TODO, SÍ", "arialblack", 18, B)
        carrete(240, 300, 32, t * 3)
""",size=74,sfx="buzz",tit="Esta música del futuro se hizo… ¡con una tijera! ✂️📼",alts=("Doctor Who sonó electrónico sin sintetizadores","Delia Derbyshire: nota por nota, con cinta"),
 desc="Ron Grainer escribió el tema de Doctor Who (1963) y Delia Derbyshire lo realizó en el taller de sonido de la BBC: grabó una cuerda pulsada y osciladores, cambió la velocidad de las cintas, y las cortó y pegó nota por nota. Cuentan que Grainer preguntó: «¿Esto lo escribí yo?», y ella contestó: «La mayor parte».",q="¿Vos la reconocés?",tags="#doctorwho #deliaderbyshire #musicaelectronica #bbc #curiosidadesdeguitarra",tt={"d":"Delia","c":"El compositor"})
