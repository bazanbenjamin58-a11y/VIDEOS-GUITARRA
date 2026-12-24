v(718,"La oración del Big Ben","oro","vals",
 "¡La melodía del Big Ben tiene letra, y es una oración! Está escrita en una placa, en la sala del reloj. Dice, más o menos: Señor, guiame en esta hora, y que mi pie no resbale. Y hay más: la música ni siquiera nació en Londres. Viene de una iglesia de Cambridge, de mil setecientos noventa y tres. ¿La podés tararear?",
 ["EL BIG BEN","CANTA UNA","ORACIÓN"],"Esta escrita","oracion","¿¡UNA ORACIÓN!?",
 [(None,108),("Y hay mas",157),("Viene de",81)],[(None,"señala"),("oracion","susto"),("Esta escrita","explica"),("Dice","explica"),("Y hay mas","susto"),("Viene de","festeja"),("La podes","señala")],
 [("Esta escrita","Y hay mas","ESTÁ EN LA SALA","DEL RELOJ"),("Y hay mas","Viene de","LA MÚSICA NO NACIÓ","EN LONDRES"),("Viene de","La podes","UNA IGLESIA DE","CAMBRIDGE, 1793")],
 ("La podes","¿La podés","tararear?"),"izq","fundido","notas","""
    k = P.fase(t, TT, ("d", "v"), 2.3)
    B = (40, 26, 14)
    P.tit(tp, w, ("¡DIN, DAN, DON!", "¡TIENE LETRA!", "NACIÓ EN CAMBRIDGE")[k], AC, m=46)
    s = math.sin(t * 2.4)
    oro = (250, 200, 80)

    def torre(x, y, e):
        P_ = (206, 166, 104)
        tp.rect(x - 32 * e, y - 170 * e, x + 32 * e, y, fill=P_, outline=B, w=5 * e)
        for i in (-1, 0, 1):
            tp.line([(x + i * 15 * e, y - 160 * e), (x + i * 15 * e, y - 8 * e)], 4 * e, (170, 128, 74))
        tp.rect(x - 42 * e, y - 246 * e, x + 42 * e, y - 164 * e, fill=(222, 184, 120), outline=B, w=5 * e)
        tp.poly([(x - 42 * e, y - 246 * e), (x + 42 * e, y - 246 * e), (x + 16 * e, y - 284 * e), (x, y - 318 * e), (x - 16 * e, y - 284 * e)], fill=(90, 110, 104), outline=B, w=5 * e)
        tp.circle(x, y - 205 * e, 33 * e, fill=(255, 250, 230), outline=B, w=5 * e)
        for i in range(12):
            q = i * math.pi / 6
            tp.line([(x + 25 * e * math.cos(q), y - 205 * e + 25 * e * math.sin(q)), (x + 29 * e * math.cos(q), y - 205 * e + 29 * e * math.sin(q))], 2.4 * e, B)
        for r, q in ((24, t * 1.2), (15, t * 0.1 + 4)):
            tp.line([(x, y - 205 * e), (x + r * e * math.sin(q), y - 205 * e - r * e * math.cos(q))], 4.5 * e, B)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(60, 70, 120))
        for i, (x, y) in enumerate(((60, 104), (190, 96), (250, 124), (420, 98), (330, 90))):
            tp.circle(x, y, 2.6 + 1.2 * math.sin(t * 4 + i), fill=(255, 246, 210))
        torre(116, 360, 0.82)
        tp.rect(196, 138, 432, 150, fill=(130, 80, 50), outline=B, w=4)
        n = int(t * 2) % 4
        for i in range(4):
            e = (0.74, 0.86, 0.98, 1.14)[i]
            x = (222, 274, 332, 396)[i]
            z = P.giro(x, 150, e, 20 * math.sin(t * 9) if i == n else 0)
            tp.poly(P.suave([z(-9, 8), z(9, 8), z(17, 34), z(27, 58), z(-27, 58), z(-17, 34)]), fill=(255, 226, 130) if i == n else oro, outline=B, w=5)
            tp.circle(*z(0, 66), 8 * e, fill=B)
            if i == n:
                P.nota(tp, x - 6, 288 - i * 10, 1.0, (255, 236, 170))
        for i in range(5):
            tp.line([(196, 260 + i * 16), (432, 260 + i * 16)], 2, (110, 122, 176))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(90, 70, 60))
        z = P.giro(240, 218, 1, 1.2 * s)
        tp.poly([z(-184, -112), z(184, -112), z(184, 112), z(-184, 112)], fill=oro, outline=B, w=7)
        tp.poly([z(-168, -96), z(168, -96), z(168, 96), z(-168, 96)], fill=(255, 226, 140), outline=(190, 140, 50), w=4)
        for a in (-1, 1):
            for b in (-1, 1):
                tp.circle(*z(a * 156, b * 84), 6, fill=(150, 100, 40), outline=B, w=2)
        u = 9 if not TT else (t - TT["d"]) * 1.1
        for i, (tx, y) in enumerate((("SEÑOR, GUIAME", -58), ("EN ESTA HORA,", -20), ("Y QUE MI PIE", 22), ("NO RESBALE", 60))):
            if u > 0.7 + i * 0.8:
                tp.text(*z(0, y), tx, "arialblack", 31, B)
    else:
        tp.rect(34, 82, 446, 360, fill=(150, 190, 200))
        tp.rect(34, 316, 446, 360, fill=(110, 150, 90))
        x = 128
        tp.rect(x - 70, 228, x + 78, 344, fill=(222, 206, 170), outline=B, w=5)
        tp.poly([(x - 78, 230), (x + 4, 184), (x + 86, 230)], fill=(140, 90, 70), outline=B, w=5)
        tp.rect(x - 32, 140, x + 40, 344, fill=(236, 222, 190), outline=B, w=5)
        for i in range(4):
            tp.rect(x - 34 + i * 20, 126, x - 22 + i * 20, 144, fill=(236, 222, 190), outline=B, w=4)
        tp.circle(x + 4, 178, 22, fill=WHITE, outline=B, w=4)
        tp.line([(x + 4, 178), (x + 4, 164)], 4, B)
        tp.line([(x + 4, 178), (x + 14, 184)], 4, B)
        tp.poly([(x - 12, 344), (x - 12, 300), (x + 4, 280), (x + 20, 300), (x + 20, 344)], fill=(110, 70, 50), outline=B, w=4)
        tp.text(x + 4, 106, "1793", "arialblack", 27, B)
        torre(384, 344, 0.7)
        for i in range(3):
            u = (t * 0.5 + i / 3) % 1
            P.nota(tp, 214 + 104 * u, 218 - 46 * math.sin(math.pi * u), 0.8, (190, 60, 40))
        tp.line([(216, 260), (300, 260)], 9, B)
        tp.poly([(296, 244), (324, 260), (296, 276)], fill=B)
""",size=80,sfx="chime",tit="La melodía del Big Ben es una oración 🔔🙏",alts=("El Big Ben tiene letra","Lo que cantan las campanas de Londres"),
 desc="La melodía de los cuartos del Big Ben se compuso en 1793 para el reloj de la iglesia Great St Mary's, en Cambridge, y a mediados del siglo XIX la copiaron en Londres. En la sala del reloj hay una placa con una letra: una oración que pide que Dios guíe esta hora y que ningún pie resbale, inspirada en el Salmo 37.",q="¿La podés tararear?",tags="#bigben #londres #campanas #historiadelamusica #curiosidadesdeguitarra",tt={"d":"Dice","v":"Viene de"})

v(719,"La loba marina con ritmo","turquesa","pop",
 "¡Esta loba marina lleva el ritmo mejor que vos! Se llama Ronan y vive en California. En dos mil veinticinco la hicieron competir con diez estudiantes: todos tenían que seguir un metrónomo. Ellos, con el brazo; ella, con la cabeza. ¿Y quién fue más precisa? ¡Ronan, en todas las velocidades! Y si le ponés música disco, también baila. ¿Te animás a ganarle?",
 ["LLEVA EL RITMO","MEJOR QUE VOS","¡Y ES UNA LOBA!"],"Se llama","mejor que vos","¡MARINA!",
 [(None,92),("la hicieron",111),("Y si le",128)],[(None,"señala"),("mejor que vos","susto"),("Se llama","explica"),("la hicieron","explica"),("Y quien","susto"),("en todas","festeja"),("Y si le","festeja"),("Te animas","señala")],
 [("Se llama","la hicieron","RONAN, DE","CALIFORNIA"),("la hicieron","en todas","CONTRA DIEZ","ESTUDIANTES"),("en todas","Te animas","¡GANÓ EN TODAS","LAS VELOCIDADES!")],
 ("Te animas","¿Te animás","a ganarle?"),"der","persiana","luces","""
    k = P.fase(t, TT, ("c", "g", "d"), 2.3)
    B = (20, 56, 64)
    P.tit(tp, w, ("¡TIC, TAC, TIC!", "¿QUIÉN GANA?", "¡GANÓ RONAN!", "¡A BAILAR!")[k], AC, m=46)
    c = math.sin(t * 5.2)

    def loba(x, y, e, b, feliz=False):
        q = lambda u, v_: (x + u * e, y + v_ * e)
        h = lambda u, v_: (x + (u + 5 * b) * e, y + (v_ + 9 * b) * e)
        G, L = (134, 108, 96), (196, 168, 146)
        for d in (-1, 1):
            tp.poly(P.suave([q(d * 36, -58), q(d * 70, -24), q(d * 92, -4), q(d * 62, -4), q(d * 34, -26)]), fill=G, outline=B, w=5 * e)
        tp.poly(P.suave([q(-56, -2), q(-54, -50), h(-34, -104), h(-33, -146), h(-18, -174), h(18, -174), h(33, -146), h(34, -104), q(54, -50), q(56, -2)]), fill=G, outline=B, w=6 * e)
        tp.poly(P.suave([q(-32, -6), q(-30, -48), h(0, -92), q(30, -48), q(32, -6)]), fill=(160, 132, 116))
        for d in (-1, 1):
            tp.ellipse(*h(d * 34 - 6, -152), *h(d * 34 + 6, -136), fill=G, outline=B, w=4 * e)
            tp.circle(*h(d * 14, -148), 7.5 * e, fill=(26, 24, 30))
            tp.circle(*h(d * 14 + 2.5, -151), 2.4 * e, fill=WHITE)
            for j in range(3):
                tp.line([h(d * 12, -126 + j * 4), h(d * 40, -132 + j * 9)], 2 * e, B)
        tp.ellipse(*h(-20, -138), *h(20, -112), fill=L, outline=B, w=4 * e)
        tp.ellipse(*h(-9, -142), *h(9, -128), fill=(26, 24, 30))
        if feliz:
            tp.ellipse(*h(-8, -124), *h(8, -108), fill=(200, 70, 80), outline=B, w=3 * e)
        else:
            tp.arc(*h(0, -126), 9 * e, 20, 160, 3 * e, B)

    def metronomo(x, y, e):
        tp.poly([(x - 34 * e, y), (x - 18 * e, y - 110 * e), (x + 18 * e, y - 110 * e), (x + 34 * e, y)], fill=(180, 110, 64), outline=B, w=5)
        tp.poly([(x - 22 * e, y - 20 * e), (x - 12 * e, y - 98 * e), (x + 12 * e, y - 98 * e), (x + 22 * e, y - 20 * e)], fill=(255, 238, 200), outline=B, w=3)
        z = P.giro(x, y - 22 * e, e, 26 * c)
        tp.line([z(0, 0), z(0, -92)], 6 * e, B)
        tp.poly([z(-10, -70), z(10, -70), z(7, -54), z(-7, -54)], fill=(230, 80, 70), outline=B, w=3)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(170, 226, 240))
        tp.rect(44, 250, 446, 360, fill=(70, 160, 200))
        tp.poly(P.suave([(60, 352), (70, 312), (130, 298), (250, 300), (300, 326), (306, 356), (180, 360)]), fill=(150, 146, 140), outline=B, w=5)
        loba(180, 330, 1.18, c)
        metronomo(376, 330, 1.12)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(250, 232, 190))
        tp.rect(44, 330, 446, 360, fill=(200, 160, 110))
        tp.rect(242, 82, 248, 330, fill=(220, 190, 140))
        loba(146, 350, 1.06, c)
        for i, x in enumerate((296, 356, 414)):
            f = (0.7, -0.9, 1.6)[i]
            P.figura(tp, x, 352, 0.76, ((230, 110, 80), (90, 140, 210), (120, 170, 90))[i], pelo=((60, 40, 30), (190, 130, 70), (36, 30, 32))[i], piel=((238, 194, 158), (238, 194, 158), (150, 104, 76))[i], brazos=(16, 86 + 40 * math.sin(t * 5.2 + f)), codos=(6, 10), boca=-0.3, falda=None, largo=i == 1, pant=(70, 80, 120), borde=B)
        tp.text(146, 118, "CABEZA", "arialblack", 24, B)
        tp.text(348, 118, "BRAZO", "arialblack", 24, B)
    elif k == 2:
        tp.rect(44, 82, 446, 360, fill=(255, 214, 120))
        P.rayos(tp, 245, 200, 130, 210, 0, WHITE, t)
        for i in range(12):
            q = i * math.pi / 6 + t * 0.4
            tp.poly([(min(446, max(44, 245 + r * math.cos(a))), min(360, max(82, 220 + r * math.sin(a)))) for r, a in ((0, 0), (330, q), (330, q + 0.24))], fill=(255, 232, 170))
        loba(245, 352, 1.32, c, True)
        tp.line([(214, 238), (245, 282), (276, 238)], 12, (60, 120, 210))
        tp.circle(245, 294, 25, fill=(255, 200, 60), outline=B, w=5)
        tp.text(245, 294, "1", "arialblack", 28, B)
    else:
        tp.rect(44, 82, 446, 360, fill=(70, 50, 120))
        for i in range(4):
            for j in range(9):
                if (i + j + int(t * 3)) % 3 == 0:
                    tp.rect(44 + j * 44.6, 300 + i * 15, 88 + j * 44.6, 315 + i * 15, fill=((255, 120, 190), (110, 220, 255), (255, 220, 110))[(i + j) % 3])
        tp.line([(245, 82), (245, 100)], 4, (200, 200, 220))
        tp.circle(245, 128, 30, fill=(200, 214, 236), outline=(40, 30, 80), w=4)
        for i in range(-2, 3):
            tp.line([(245 + i * 11, 101 + abs(i) * 4), (245 + i * 11, 155 - abs(i) * 4)], 2, (120, 130, 170))
            tp.line([(218 + abs(i) * 4, 128 + i * 11), (272 - abs(i) * 4, 128 + i * 11)], 2, (120, 130, 170))
        loba(130, 350, 1.02, c, True)
        P.figura(tp, 350, 352, 1.02, (255, 180, 70), pelo=(60, 40, 30), brazos=(150 + 20 * c, 60 + 30 * c), codos=(10, 40), boca=1.0, falda=None, largo=True, pant=(230, 90, 150), borde=B)
        P.notas(tp, t, 190, 290, 290, 190, 3, (255, 230, 120), 0.8)
""",size=76,sfx="magia",tit="Esta loba marina tiene mejor ritmo que vos 🦭🥁",alts=("Ronan, la loba marina que le gana a los humanos","El animal que mejor lleva el ritmo"),
 desc="Ronan es una loba marina de California que vive en un laboratorio de la Universidad de California en Santa Cruz. En un estudio publicado en mayo de 2025 siguió el ritmo de un metrónomo con la cabeza, más pareja y precisa que diez estudiantes que lo hacían con el brazo. También se mueve al compás de «Boogie Wonderland».",q="¿Te animás a ganarle?",tags="#ronan #lobomarino #ritmo #animales #curiosidadesdeguitarra",tt={"c":"la hicieron","g":"en todas","d":"Y si le"})

v(720,"La guitarra del tamaño de una célula","cian","lofi",
 "¡Hay una guitarra del tamaño de una célula! La hicieron en la Universidad de Cornell, en mil novecientos noventa y siete, tallada en silicio, como los chips. Tiene sus seis cuerdas y todo. Después armaron otra un poco más grande, y la tocaron con un láser. Suena diecisiete octavas más aguda que la tuya: nadie la puede escuchar. ¿Vos la podrías afinar?",
 ["UNA GUITARRA","DEL TAMAÑO DE","UNA CÉLULA"],"La hicieron","una celula","¿¡DÓNDE ESTÁ!?",
 [(None,111),("Tiene sus",80),("Despues armaron",113)],[(None,"señala"),("una celula","susto"),("La hicieron","explica"),("Tiene sus","festeja"),("Despues armaron","explica"),("Suena","explica"),("nadie","susto"),("Vos la","señala")],
 [("La hicieron","Despues armaron","CORNELL, 1997:","DE SILICIO"),("Despues armaron","Suena","LA TOCARON CON","UN LÁSER"),("Suena","Vos la","TAN AGUDA QUE","NADIE LA OYE")],
 ("Vos la","¿Vos la","podrías afinar?"),"izq","circulo","luces","""
    k = P.fase(t, TT, ("c", "l"), 2.3)
    B = (16, 34, 50)
    P.tit(tp, w, ("BUSCALA…", "¡SEIS CUERDAS!", "¡PIU! CON LÁSER")[k], AC, m=46)
    s = math.sin(t * 2.4)
    CI = (80, 220, 255)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(20, 30, 46))
        tp.circle(240, 221, 136, fill=(250, 226, 220), outline=(110, 130, 150), w=8)
        for i, (x, y, r) in enumerate(((168, 160, 31), (240, 130, 27), (312, 170, 32), (152, 240, 30), (206, 214, 27), (330, 250, 29), (190, 300, 31), (264, 312, 27), (270, 196, 26))):
            x, y = x + 4 * math.sin(t * 1.3 + i), y + 4 * math.cos(t * 1.1 + i * 2)
            tp.circle(x, y, r, fill=(226, 90, 90), outline=(170, 50, 60), w=4)
            tp.circle(x, y, r * 0.45, fill=(240, 134, 128))
        x, y = 262 + 3 * s, 256
        guitar(tp, x - 6, y + 10, 0.12, 40, "electrica")
        q = 0.5 + 0.5 * math.sin(t * 5)
        if TT or t % 2.3 > 0.7:
            tp.circle(x + 6, y - 6, 40 + 3 * q, outline=(40, 160, 220), w=6)
            tp.line([(330, 330), (x + 36, y + 26)], 7, (40, 160, 220))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(30, 50, 84))
        for i in range(9):
            tp.line([(34 + i * 51.5, 82), (34 + i * 51.5, 360)], 2, (44, 70, 110))
        for i in range(6):
            tp.line([(34, 96 + i * 50), (446, 96 + i * 50)], 2, (44, 70, 110))
        guitar(tp, 156, 262, 0.62, 66, "electrica")
        tp.line([(76, 338), (404, 338)], 6, CI)
        for x in (76, 404):
            tp.line([(x, 326), (x, 350)], 6, CI)
        tp.text(240, 316, "0,01 MILÍMETROS", "arialblack", 23, CI)
        tp.circle(396, 118, 28, fill=(226, 90, 90), outline=(170, 50, 60), w=5)
        tp.circle(396, 118, 12, fill=(240, 134, 128))
        tp.text(396, 158, "CÉLULA", "arialblack", 15, (240, 170, 160))
    else:
        tp.rect(34, 82, 446, 360, fill=(20, 26, 50))
        guitar(tp, 178, 296, 0.66, 40, "crema")
        a = int(t * 4) % 2
        tp.poly([(54, 104), (112, 104), (122, 118), (112, 132), (54, 132)], fill=(110, 120, 140), outline=(200, 214, 230), w=4)
        tp.line([(122, 118), (188, 268)], 8 if a else 5, (255, 60, 80))
        if a:
            P.rayos(tp, 188, 268, 10, 30, 8, (255, 210, 210), t, 5)
        for i in range(4):
            u = (t * 1.1 + i / 4) % 1
            tp.arc(290, 196, 30 + 110 * u, -36, 36, 4, CI)
        tp.text(372, 330, "¡IIIIIIII!", "arialblack", 26, CI)
""",size=80,sfx="magia",tit="La guitarra del tamaño de una célula 🔬🎸",alts=("¿La encontrás en el microscopio?","La tocan con un láser y nadie la oye"),
 desc="La «nanoguitarra» de la Universidad de Cornell (1997) mide unas 10 micras, como una célula, y está tallada en silicio con la forma de una Fender Stratocaster. En 2003 presentaron otra, unas cinco veces más grande, que se toca con un láser: sus cuerdas vibran 17 octavas más arriba que las de una guitarra común.",q="¿Vos la podrías afinar?",tags="#nanoguitarra #ciencia #guitarraelectrica #cornell #curiosidadesdeguitarra",tt={"c":"Tiene sus","l":"Después armaron"})

v(721,"La última trompeta","lacre","epica",
 "¡En un abrir y cerrar de ojos! Esa frase está en la Biblia… y habla de una trompeta. La escribió Pablo, en la primera carta a los Corintios: en un momento, en un abrir y cerrar de ojos, a la final trompeta. En otra carta la llama: trompeta de Dios. O sea que, para Pablo, el gran final ¡va a tener música! ¿Cómo te la imaginás?",
 ["UN ABRIR Y","CERRAR DE OJOS","… Y SUENA"],"La escribio","de una trompeta","¿¡UNA TROMPETA!?",
 [(None,129),("En otra carta",107),("O sea",164)],[(None,"señala"),("de una trompeta","susto"),("La escribio","explica"),("en un momento","explica"),("En otra carta","explica"),("O sea","festeja"),("Como te","señala")],
 [("La escribio","En otra carta","1 CORINTIOS 15:52:","LA FINAL TROMPETA"),("En otra carta","O sea","1 TESALONICENSES 4:","TROMPETA DE DIOS"),("O sea","Como te","¡EL GRAN FINAL","TIENE MÚSICA!")],
 ("Como te","¿Cómo te","la imaginás?"),"der","barrido","notas","""
    k = P.fase(t, TT, ("e", "o"), 2.3)
    B = (76, 34, 26)
    P.tit(tp, w, ("¡PARPADEÁ!", "LA CARTA DE PABLO", "¡TA-TA-TÁ!")[k], AC, m=44)
    s = math.sin(t * 2.4)
    oro = (246, 196, 90)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(240, 204, 150))
        q = (t * 0.75) % 1
        a = 1 if q < 0.6 else abs(q - 0.8) / 0.2
        for d in (-1, 1):
            cx, cy = 240 + d * 96, 214
            h = 48 * a
            tp.poly([(cx + 74 * math.cos(i * math.pi / 20), cy - (h if i <= 20 else h) * math.sin(i * math.pi / 20)) for i in range(40)], fill=WHITE, outline=B, w=6)
            if h > 14:
                r = min(28, h - 6)
                tp.circle(cx, cy, r, fill=(120, 76, 44), outline=B, w=4)
                tp.circle(cx, cy, r * 0.5, fill=(26, 20, 22))
                tp.circle(cx + 7, cy - 8, 5, fill=WHITE)
            for i in range(-2, 3):
                x = cx + i * 26
                y = cy - h * math.sqrt(max(0, 1 - (i * 26 / 74) ** 2)) if a > 0.3 else cy + 4
                tp.line([(x, y), (x + i * 5, y - 20 if a > 0.3 else y + 18)], 6, B)
            tp.line(P.suave([(cx - 66, cy - 74), (cx, cy - 92), (cx + 66, cy - 74), (cx, cy - 90)])[:-9], 13, B)
        tp.text(240, 316, "UN MOMENTO…" if a > 0.5 else "¡YA!", "arialblack", 34, (190, 50, 40))
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(120, 80, 70))
        tp.rect(300, 100, 416, 214, fill=(60, 60, 110), outline=B, w=6)
        tp.circle(380, 134, 14, fill=(255, 240, 200))
        P.figura(tp, 150, 350, 1.02, (170, 80, 60), pelo=(110, 100, 94), brazos=(24, 40 + 4 * s), codos=(30, 50), boca=0.0, falda="larga", largo=False, barba=(110, 100, 94), faja=oro, borde=B)
        tp.rect(66, 286, 430, 360, fill=(160, 104, 64), outline=B, w=6)
        P.rollo(tp, 200, 236, 330, 292, ["A LA FINAL", "TROMPETA"], B, 15)
        x, y = 206 + 8 * math.sin(t * 7), 232 + 3 * math.cos(t * 7)
        tp.line([(x, y), (x + 20, y - 40)], 6, WHITE)
        tp.rect(372, 250, 390, 288, fill=(250, 240, 210), outline=B, w=4)
        f = 3 * math.sin(t * 13)
        tp.poly(P.suave([(381, 216 + f), (390, 236), (381, 248), (372, 236)]), fill=(255, 190, 70), outline=(230, 110, 40), w=3)
        P.nota(tp, 262, 176 + 5 * s, 1.0, oro)
        P.nota(tp, 224, 156 - 5 * s, 0.8, oro)
    else:
        tp.rect(40, 82, 440, 360, fill=(120, 170, 220))
        for i in range(14):
            q = i * math.pi / 7 + t * 0.25
            tp.poly([(min(440, max(40, 240 + r * math.cos(a))), min(360, max(82, 206 + r * math.sin(a)))) for r, a in ((0, 0), (330, q), (330, q + 0.2))], fill=(250, 226, 150))
        for x, y, r in ((70, 330, 30), (110, 340, 36), (160, 346, 30), (330, 344, 32), (380, 336, 38), (420, 330, 28)):
            tp.ellipse(max(40, x - r), y - r * 0.8, min(440, x + r), min(360, y + r * 0.8), fill=WHITE)
        a = 1 + 0.03 * math.sin(t * 9)
        P.trompeta(tp, 236, 216, 1.12 * a, oro, B, -16)
        for i in range(3):
            u = (t * 0.8 + i / 3) % 1
            tp.arc(352, 184, 30 + 46 * u, -60, 34, 6, (190, 50, 40))
        P.notas(tp, t, 90, 200, 176, 128, 3, (190, 50, 40), 0.85)
""",size=78,sfx="boom",tit="«En un abrir y cerrar de ojos» está en la Biblia 👁️🎺",alts=("La última trompeta de la Biblia","El gran final va a tener música"),
 desc="«En un momento, en un abrir y cerrar de ojos, a la final trompeta; porque se tocará la trompeta…» (1 Corintios 15:52). En 1 Tesalonicenses 4:16, Pablo la llama «trompeta de Dios». Habla de la resurrección, y la señal es un sonido.",q="¿Cómo te la imaginás?",tags="#biblia #corintios #trompeta #musicabiblica #curiosidadesdeguitarra",tt={"e":"La escribió","o":"O sea"})
