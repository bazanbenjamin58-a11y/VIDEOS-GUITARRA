v(657,"El grillo que dice la temperatura","verde","lofi",
 "¡Los grillos te dicen la temperatura! Y no es cuento: lo publicó el físico Amos Dolbear en mil ochocientos noventa y siete. Cuando hace calor, el grillo canta más rápido; cuando refresca, afloja. ¿Cómo se hace? Contá los cri cri de ocho segundos, sumale cinco, ¡y tenés los grados! Es aproximado, pero funciona. ¿Lo probás esta noche?",
 ["LOS GRILLOS","TE DICEN LA","TEMPERATURA"],"Y no es","temperatura","¿¡LOS GRILLOS!?",
 [(None,124),("Cuando hace",110),("Como se hace",93)],[(None,"señala"),("temperatura","susto"),("Y no es","explica"),("Cuando hace","explica"),("Conta","explica"),("los grados","festeja"),("Lo probas","señala")],
 [("Y no es","Cuando hace","AMOS DOLBEAR,","AÑO 1897"),("Cuando hace","Como se hace","MÁS CALOR,","MÁS CRI CRI"),("Como se hace","Lo probas","CRI EN 8 SEGUNDOS","+ 5 = GRADOS")],
 ("Lo probas","¿Lo probás","esta noche?"),"izq","circulo","hojas","""
    k = P.fase(t, TT, ("c", "h"), 2.3)
    B = (24, 60, 44)
    P.tit(tp, w, ("¡CRI, CRI, CRI!", "CON CALOR, MÁS", "¡21 GRADOS!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def grillo(x, y, e, v):
        a = 5 * math.sin(t * v)
        z = P.giro(x, y, e, 0)
        for d, x0 in ((0, 26), (1, 6)):
            tp.line([z(x0, 8), z(x0 + 44, -46 + d * 6), z(x0 + 66, 40)], 15 * e, B)
            tp.line([z(x0, 8), z(x0 + 44, -46 + d * 6), z(x0 + 66, 40)], 9 * e, (120, 170, 70))
        for x0 in (-36, -14, 8):
            tp.line([z(x0, 14), z(x0 - 10, 40)], 6 * e, B)
        tp.ellipse(*z(-58, -20), *z(54, 24), fill=(150, 200, 80), outline=B, w=5 * e)
        tp.poly([z(-34, -16), z(20, -34 - a), z(72, -8 - a), z(30, 2)], fill=(110, 160, 60), outline=B, w=4 * e)
        tp.poly([z(-34, -16), z(20, -26 + a), z(66, 2 + a), z(26, 8)], fill=(190, 226, 120), outline=B, w=4 * e)
        tp.circle(*z(-62, -12), 25 * e, fill=(150, 200, 80), outline=B, w=5 * e)
        tp.circle(*z(-70, -18), 8 * e, fill=WHITE, outline=B, w=3 * e)
        tp.circle(*z(-72, -18), 3.4 * e, fill=B)
        tp.arc(*z(-70, -4), 8 * e, 20, 150, 3.5 * e, B)
        tp.line([z(-66, -34), z(-90, -70), z(-124, -84)], 4 * e, B)
        tp.line([z(-56, -36), z(-62, -78), z(-88, -106)], 4 * e, B)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(30, 50, 80))
        tp.circle(394, 126, 27, fill=(255, 244, 200))
        for i in range(12):
            tp.circle(46 + (i * 71) % 320, 94 + (i * 37) % 90, 2, fill=WHITE)
        for i in range(16):
            x = 34 + i * 27
            tp.poly([(x - 9, 360), (x + 9, 360), (x + 10 * math.sin(i * 1.3 + t), 300 - (i * 17) % 34)], fill=((60, 130, 80), (46, 106, 70))[i % 2])
        grillo(250, 262, 1.25, 34)
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            tp.arc(330, 224, 26 + 66 * u, -60, 40, 6, (255, 226, 120))
        tp.text(286, 128, "¡CRI!", "arialblack", 24 + 4 * s, (255, 226, 120))
    elif k == 1:
        for i, (c, n, v, g, x0) in enumerate((((255, 206, 130), "30 °C", 40, 0.86, 28), ((170, 206, 236), "10 °C", 9, 0.3, 240))):
            tp.rect(x0, 82, x0 + 212, 360, fill=c)
            grillo(x0 + 112, 298, 0.72, v)
            x = x0 + 40
            tp.rect(x - 11, 104, x + 11, 226, fill=WHITE, outline=B, w=4, r=11)
            tp.circle(x, 232, 18, fill=(220, 50, 50), outline=B, w=4)
            tp.rect(x - 5, 226 - 112 * g, x + 5, 226, fill=(220, 50, 50))
            tp.text(x0 + 134, 128, n, "arialblack", 30, ((200, 60, 30), (40, 80, 160))[i])
            m = 5 if i == 0 else 2
            for j in range(m):
                tp.text(x0 + 92 + (j % 3) * 42, 176 + (j // 3) * 28 + 3 * math.sin(t * v * 0.4 + j), "CRI", "arialblack", 18, B)
        tp.line([(240, 82), (240, 360)], 5, WHITE)
    else:
        tp.rect(28, 82, 452, 360, fill=(226, 240, 206))
        r_ = P.tramo(t, TT, "h", 2.6, 3.2)
        n = min(16, int(18 * r_))
        tp.circle(108, 172, 66, fill=WHITE, outline=B, w=7)
        tp.rect(98, 92, 118, 108, fill=B)
        a = 2 * math.pi * min(1, r_ * 1.12)
        tp.poly([(108, 172)] + [(108 + 56 * math.sin(a * j / 24), 172 - 56 * math.cos(a * j / 24)) for j in range(25)], fill=(255, 206, 90))
        tp.text(108, 172, "8 s", "arialblack", 35, B)
        tp.text(108, 262, "%d CRI" % n, "arialblack", 31, (30, 130, 60))
        tp.text(108, 296, "+ 5", "arialblack", 31, (220, 70, 40))
        tp.line([(48, 318), (168, 318)], 5, B)
        tp.text(108, 340, "= %d °C" % (n + 5), "arialblack", 31, B)
        P.figura(tp, 330, 354, 1.12, (90, 160, 210), pelo=(90, 60, 40), brazos=(152, 26), codos=(66, 20), boca=0.8, falda=None, largo=False, pant=(60, 70, 110), borde=B)
        for i in range(2):
            u = (t * 0.9 + i / 2) % 1
            tp.arc(276, 162, 20 + 40 * u, 130, 230, 5, (60, 150, 80))
        tp.text(406, 118 + 4 * s, "¡21!", "arialblack", 30, (220, 70, 40))
""",size=72,sfx="chime",tit="¡Los grillos te dicen la temperatura! 🦗🌡️",alts=("Contá 8 segundos y sumá 5","El termómetro que canta de noche"),
 desc="En 1897, el físico Amos Dolbear publicó «El grillo como termómetro». La versión corta: contá los chirridos en 8 segundos y sumale 5 para tener los grados Celsius aproximados. Anda mejor con el grillo de los árboles y entre 5 y 30 grados. Probalo y contanos cuánto te dio.",q="¿Lo probás esta noche?",tags="#grillos #ciencia #sonido #naturaleza #curiosidadesdeguitarra",tt={"c":"Cuando hace","h":"Cómo se hac"})

v(658,"La ruta que toca música","lima","pop",
 "¡Esta ruta toca música cuando le pasás por arriba! En dos mil ocho, una marca de autos talló ranuras en el asfalto, en California. Las ruedas vibran, y a la velocidad justa suena Guillermo Tell. ¿El problema? ¡Sonaba todo el día, y desafinada! Los vecinos se quejaron, y a los dieciocho días la taparon. Después la rehicieron lejos. ¿Qué tema pondrías en tu calle?",
 ["ESTA RUTA","TOCA","MÚSICA"],"En dos mil","por arriba","¿¡LA RUTA!?",
 [(None,106),("El problema",96),("Despues",130)],[(None,"señala"),("por arriba","susto"),("En dos mil","explica"),("Las ruedas","explica"),("El problema","susto"),("la taparon","susto"),("Despues","festeja"),("Que tema","señala")],
 [("En dos mil","El problema","RANURAS EN","EL ASFALTO, 2008"),("El problema","Despues","18 DÍAS DE","VECINOS FURIOSOS"),("Despues","Que tema","LA MUDARON","LEJOS DE TODOS")],
 ("Que tema","¿Qué tema pondrías","en tu calle?"),"der","barrido","luces","""
    k = P.fase(t, TT, ("p", "d"), 2.3)
    B = (20, 34, 20)
    P.tit(tp, w, ("¡LAS RUEDAS CANTAN!", "¡BASTA!", "LEJOS, MEJOR")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def auto(x, y, e, c):
        z = P.giro(x, y + 2 * math.sin(t * 24), e, 0)
        tp.poly([z(-92, 0), z(-92, -26), z(-58, -34), z(-34, -64), z(28, -64), z(56, -34), z(90, -26), z(94, 0)], fill=c, outline=B, w=5 * e)
        tp.poly([z(-46, -34), z(-28, -56), z(-6, -56), z(-6, -34)], fill=(190, 230, 246), outline=B, w=3 * e)
        tp.poly([z(4, -34), z(4, -56), z(24, -56), z(44, -34)], fill=(190, 230, 246), outline=B, w=3 * e)
        tp.circle(*z(86, -18), 7 * e, fill=(255, 240, 150), outline=B, w=2 * e)
        for d in (-52, 52):
            tp.circle(*z(d, 2), 20 * e, fill=(40, 40, 46), outline=B, w=4 * e)
            tp.circle(*z(d, 2), 9 * e, fill=(200, 206, 214))
            a = t * 9
            tp.line([z(d - 9 * math.cos(a), 2 - 9 * math.sin(a)), z(d + 9 * math.cos(a), 2 + 9 * math.sin(a))], 3 * e, B)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(150, 214, 240))
        tp.poly([(34, 262), (110, 196), (190, 250), (290, 180), (380, 244), (446, 206), (446, 290), (34, 290)], fill=(214, 170, 120))
        tp.rect(34, 284, 446, 360, fill=(90, 94, 104))
        o = (t * 120) % 80
        g = (10, 14, 8, 18, 10, 12, 8, 16)
        x = 34 - o
        i = 0
        while x < 446:
            if x > 38:
                tp.rect(x, 306, x + 5, 356, fill=(56, 58, 66))
            x += g[i % 8] + 3
            i += 1
        auto(214, 312, 1.3, (230, 70, 60))
        P.notas(tp, t, 60, 130, 124, 236, 3, (255, 90, 60), 1.0)
        P.notas(tp, t + 1.2, 350, 426, 130, 240, 3, (60, 110, 200), 1.0)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(40, 46, 90))
        tp.circle(406, 116, 20, fill=(255, 244, 200))
        for q, (x0, c) in enumerate(((48, (230, 150, 90)), (180, (200, 110, 110)), (312, (120, 160, 190)))):
            tp.rect(x0, 158, x0 + 120, 360, fill=c, outline=B, w=5)
            tp.poly([(x0 - 8, 160), (x0 + 60, 112), (x0 + 128, 160)], fill=(120, 60, 60), outline=B, w=5)
            tp.rect(x0 + 22, 178, x0 + 98, 262, fill=(255, 236, 160), outline=B, w=5)
            x, y = x0 + 60, 236 + 3 * math.sin(t * 7 + q)
            tp.rect(x - 22, y + 8, x + 22, 260, fill=((90, 160, 110), (90, 110, 190), (240, 240, 246))[q], outline=B, w=3, r=6)
            tp.circle(x, y - 12, 21, fill=(244, 206, 170), outline=B, w=4)
            tp.poly([(x - 21, y - 14), (x - 16, y - 32), (x, y - 38), (x + 16, y - 32), (x + 21, y - 14), (x + 10, y - 24), (x - 10, y - 24)], fill=((90, 60, 40), (214, 210, 204), (40, 30, 30))[q], outline=B, w=3)
            for d in (-1, 1):
                tp.line([(x + d * 13, y - 17), (x + d * 4, y - 13)], 4, B)
                tp.circle(x + d * 7, y - 9, 2.6, fill=B)
            tp.ellipse(x - 7, y - 3, x + 7, y + 5 + 3 * abs(s), fill=(120, 30, 40), outline=B, w=2)
        for i, (x, y) in enumerate(((108, 300), (240, 300), (372, 300))):
            tp.text(x, y + 4 * math.sin(t * 6 + i), ("¡SSSH!", "¡PARÁ!", "¡DORMÍ!")[i] if i != 2 else "¡UFA!", "arialblack", 25, WHITE)
        tp.text(240, 340, "DÍA 18", "arialblack", 22, (255, 220, 90))
    else:
        tp.rect(34, 82, 446, 360, fill=(255, 206, 140))
        tp.circle(384, 136, 28, fill=(255, 240, 170))
        tp.poly([(34, 246), (120, 186), (160, 186), (180, 226), (260, 226), (290, 170), (350, 170), (380, 240), (446, 220), (446, 300), (34, 300)], fill=(214, 120, 80))
        tp.rect(34, 280, 446, 360, fill=(236, 180, 110))
        tp.poly([(212, 280), (228, 280), (386, 360), (54, 360)], fill=(90, 94, 104))
        for i in range(7):
            u = ((i / 7) + t * 0.25) % 1
            u = u * u
            y = 282 + 78 * u
            tp.line([(212 - 158 * u, y), (228 + 158 * u, y)], 2 + 6 * u, (56, 58, 66))
        for x, e in ((82, 1.0), (404, 0.8)):
            tp.line([(x, 306), (x, 306 - 84 * e)], 17 * e, B)
            tp.line([(x, 306), (x, 306 - 84 * e)], 11 * e, (90, 160, 90))
            for d in (-1, 1):
                tp.line([(x, 306 - 34 * e - d * 7), (x + d * 24 * e, 306 - 34 * e - d * 7), (x + d * 24 * e, 306 - 62 * e - d * 7)], 13 * e, B)
                tp.line([(x, 306 - 34 * e - d * 7), (x + d * 24 * e, 306 - 34 * e - d * 7), (x + d * 24 * e, 306 - 62 * e - d * 7)], 8 * e, (90, 160, 90))
        P.notas(tp, t, 140, 340, 160, 250, 5, (200, 50, 60), 0.9)
        tp.text(160, 104, "SIN VECINOS", "arialblack", 22, (130, 50, 40))
""",size=78,sfx="buzz",tit="¡Esta ruta toca música! (y los vecinos la odiaron) 🚗🎶",alts=("Duró 18 días antes de que la taparan","El asfalto que canta… desafinado"),
 desc="En 2008, Honda grabó ranuras en una avenida de Lancaster, California, para que las ruedas tocaran la obertura de «Guillermo Tell» a unos 88 km/h. Los vecinos se quejaron del ruido, la taparon a los 18 días y después la rehicieron lejos de las casas. Los que la midieron dicen que las notas no quedaron bien afinadas.",q="¿Qué tema pondrías en tu calle?",tags="#rutamusical #california #sonido #autos #curiosidadesdeguitarra",tt={"p":"El problem","d":"Despu"})

v(659,"La trompeta de una sola nota","naranja","reggae",
 "¡Este instrumento toca una sola nota, y aturdió a un Mundial! La vuvuzela: Sudáfrica, dos mil diez. Mide sesenta centímetros y da un si bemol. A dos metros, llega a ciento trece decibeles, ¡y en la cancha había miles! ¿Quién la inventó? Un hincha, Freddie Maake, dice que la hizo con la bocina de su bicicleta. ¿Te gustaba, o te volvía loco?",
 ["UNA SOLA NOTA","ATURDIÓ A UN","MUNDIAL"],"La vuvuzela","aturdio","¿¡UNA SOLA!?",
 [(None,103),("A dos metros",111),("Quien la",96)],[(None,"señala"),("aturdio","susto"),("La vuvuzela","explica"),("A dos metros","explica"),("habia miles","susto"),("Un hincha","explica"),("bicicleta","festeja"),("Te gustaba","señala")],
 [("La vuvuzela","A dos metros","VUVUZELA:","UN SI BEMOL"),("A dos metros","Quien la","113 DECIBELES","A DOS METROS"),("Quien la","Te gustaba","¿DE LA BOCINA","DE UNA BICI?")],
 ("Te gustaba","¿Te gustaba, o te","volvía loco?"),"izq","persiana","luces","""
    k = P.fase(t, TT, ("d", "b"), 2.3)
    B = (64, 36, 24)
    P.tit(tp, w, ("SI, SI, SI, SI…", "¡MIS OÍDOS!", "¿NACIÓ EN UNA BICI?")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def vuvu(x, y, e, a, c):
        z = P.giro(x, y, e, a)
        tp.poly([z(0, -7), z(120, -11), z(178, -34), z(178, 34), z(120, 11), z(0, 7)], fill=c, outline=B, w=5 * e)
        tp.ellipse(*z(170, -34), *z(186, 34), fill=(120, 40, 20), outline=B, w=4 * e) if abs(a) < 2 else None
        tp.line([z(120, -11), z(120, 11)], 4 * e, B)
        tp.poly([z(-10, -13), z(4, -8), z(4, 8), z(-10, 13)], fill=c, outline=B, w=4 * e)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(120, 200, 110))
        for i in range(5):
            tp.rect(28 + i * 85, 82, 70 + i * 85, 360, fill=(136, 212, 122))
        P.figura(tp, 116, 354, 1.12, (255, 206, 60), pelo=(30, 24, 28), piel=(120, 78, 56), brazos=(26, 100), codos=(20, -14), boca=0.3, falda=None, largo=False, pant=(40, 120, 80), borde=B)
        vuvu(140, 172 + 2 * math.sin(t * 20), 1.05, 0, (240, 90, 40))
        for i in range(3):
            u = (t * 1.1 + i / 3) % 1
            tp.arc(330, 172, 22 + 74 * u, -38, 38, 7, (255, 250, 220))
        for i in range(4):
            tp.text(222 + i * 62, 282 + 4 * math.sin(t * 5 + i), "SIb", "arialblack", 25, (60, 90, 40))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 226, 190))
        n = min(1, P.tramo(t, TT, "d", 1.6, 2.4) * 1.3)
        x, y = 150, 250
        tp.poly([(x + 112 * math.cos(math.pi + i * math.pi / 20), y + 112 * math.sin(math.pi + i * math.pi / 20)) for i in range(21)], fill=WHITE, outline=B, w=6)
        for i in range(12):
            a = math.pi + i * math.pi / 12
            tp.poly([(x + r * math.cos(q), y + r * math.sin(q)) for r, q in ((100, a), (100, a + math.pi / 12), (76, a + math.pi / 12), (76, a))], fill=((110, 190, 90), (240, 200, 70), (220, 60, 50))[0 if i < 5 else 1 if i < 8 else 2])
        a = math.pi + math.pi * (0.1 + 0.82 * n) + 0.04 * math.sin(t * 20)
        tp.line([(x, y), (x + 82 * math.cos(a), y + 82 * math.sin(a))], 7, B)
        tp.circle(x, y, 13, fill=B)
        tp.text(x, 290, "%d dB" % int(40 + 73 * n), "arialblack", 40, (214, 50, 40))
        tp.text(x, 334, "A 2 METROS", "arialblack", 20, B)
        P.figura(tp, 360, 354, 1.08, (90, 140, 200), pelo=(110, 70, 40), brazos=(152, 152), codos=(56, 56), boca=-0.9, falda=None, largo=False, pant=(60, 60, 90), borde=B)
        vuvu(444, 146, 0.4, 202, (240, 90, 40))
        for i in range(3):
            tp.line([(300 - 4 * i, 128 + i * 20), (282 - 6 * i, 120 + i * 20)], 5, (214, 50, 40))
    else:
        tp.rect(28, 82, 452, 360, fill=(190, 226, 240))
        tp.rect(28, 330, 452, 360, fill=(200, 160, 110))
        a = t * 2
        for x in (120, 306):
            tp.circle(x, 278, 56, outline=B, w=9)
            for i in range(8):
                q = a + i * math.pi / 4
                tp.line([(x, 278), (x + 50 * math.cos(q), 278 + 50 * math.sin(q))], 2, (120, 120, 130))
            tp.circle(x, 278, 8, fill=B)
        for p_ in (((120, 278), (170, 196), (270, 196), (206, 278), (120, 278)), ((170, 196), (206, 278)), ((160, 180), (170, 196)), ((306, 278), (270, 190), (264, 164))):
            tp.line(list(p_), 12, B)
            tp.line(list(p_), 6, (60, 140, 200))
        tp.ellipse(134, 168, 186, 184, fill=(90, 60, 46), outline=B, w=4)
        tp.line([(264, 164), (292, 158), (300, 170)], 8, B)
        tp.circle(262, 150, 15, fill=(214, 60, 50), outline=B, w=4)
        vuvu(276, 150, 0.62, -12, (255, 206, 70))
        for i in range(2):
            u = (t + i / 2) % 1
            tp.arc(392, 126, 16 + 40 * u, -50, 30, 6, (214, 60, 50))
        tp.text(110, 118, "AÑO 1965", "arialblack", 23, B)
""",size=70,sfx="buzz",tit="Una sola nota aturdió a un Mundial entero 📯⚽",alts=("La vuvuzela: si bemol a 113 decibeles","¿Nació de la bocina de una bicicleta?"),
 desc="La vuvuzela da una sola nota, un si bemol grave. En el Mundial 2010 un estudio midió 113 decibeles a dos metros y 131 en la boca de la trompeta: nivel peligroso para el oído. El hincha sudafricano Freddie «Saddam» Maake dice que la inventó en 1965 con la bocina de una bicicleta; otros la relacionan con los cuernos de kudú. Usá protección en la cancha.",q="¿Te gustaba o te volvía loco?",tags="#vuvuzela #mundial2010 #futbol #sudafrica #curiosidadesdeguitarra",tt={"d":"A dos metr","b":"Quién la"})

v(660,"El teclado con una orquesta adentro","violeta","rock",
 "¡Este teclado tiene una orquesta grabada adentro! Se llama Mellotron, y es de los años sesenta: sin chips ni computadora. Debajo de cada tecla hay una cinta con una nota de verdad: violines, coros, flautas. Apretás, y la cinta corre. Pero ojo: a los ocho segundos se termina, ¡y hay que soltar! Las flautas de Strawberry Fields salen de ahí. ¿Las reconocés?",
 ["TIENE UNA","ORQUESTA","ADENTRO"],"Se llama","orquesta","¿¡ADENTRO!?",
 [(None,87),("Pero ojo",111),("Las flautas",120)],[(None,"señala"),("orquesta","susto"),("Se llama","explica"),("Debajo de","explica"),("Pero ojo","susto"),("soltar","susto"),("Las flautas","festeja"),("Las reconoces","señala")],
 [("Se llama","Pero ojo","MELLOTRON: UNA","CINTA POR TECLA"),("Pero ojo","Las flautas","CADA NOTA DURA","8 SEGUNDOS"),("Las flautas","Las reconoces","STRAWBERRY FIELDS,","LAS FLAUTAS")],
 ("Las reconoces","¿Las","reconocés?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("o", "f"), 2.3)
    B = (30, 16, 56)
    P.tit(tp, w, ("UNA CINTA POR TECLA", "¡SE ACABA!", "¡ESAS FLAUTAS!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(240, 226, 206))
        tp.rect(52, 98, 428, 346, fill=(120, 74, 50), outline=B, w=6, r=8)
        tp.rect(66, 168, 414, 334, fill=(50, 36, 60), outline=B, w=4)
        h = int(t * 1.7) % 8
        N = ("VIOLÍN", "CORO", "FLAUTA", "CHELO", "VIOLÍN", "CORO", "FLAUTA", "CHELO")
        for i in range(8):
            x = 74 + i * 42
            d = 9 if i == h else 0
            tp.rect(x, 112 + d, x + 38, 164 + d, fill=(255, 226, 120) if i == h else (252, 248, 238), outline=B, w=4, r=4)
            tp.rect(x + 11, 176, x + 27, 300, fill=(150, 90, 60), outline=B, w=2)
            o = (t * 60) % 20 if i == h else 0
            for j in range(6):
                y = 180 + j * 20 + o
                if y < 296:
                    tp.line([(x + 13, y), (x + 25, y)], 3, (196, 136, 96))
            tp.circle(x + 19, 314, 13, fill=(200, 206, 220), outline=B, w=3)
            a = t * 6 if i == h else 0
            tp.line([(x + 19 - 9 * math.cos(a), 314 - 9 * math.sin(a)), (x + 19 + 9 * math.cos(a), 314 + 9 * math.sin(a))], 3, B)
            if i == h:
                tp.rect(x + 3, 192, x + 35, 206, fill=(255, 90, 90), outline=B, w=3)
        x = 74 + h * 42 + 19
        xx = min(376, max(104, x))
        tp.rect(xx - 48, 226, xx + 48, 258, fill=WHITE, outline=B, w=4, r=6)
        tp.text(xx, 242, N[h], "arialblack", 20, (150, 50, 160))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(60, 36, 90))
        r_ = min(1, P.tramo(t, TT, "o", 2.4, 3.0) * 1.2)
        n = 8 - int(8 * r_)
        tp.text(146, 170, str(n), "arialblack", 104, (255, 90, 110) if n < 3 else (255, 226, 120))
        tp.text(146, 236, "SEGUNDOS", "arialblack", 21, WHITE)
        tp.rect(66, 268, 226, 300, fill=(40, 24, 60), outline=WHITE, w=4, r=6)
        tp.rect(71, 273, 71 + 150 * (1 - r_), 295, fill=(255, 90, 110) if n < 3 else (120, 230, 150))
        for x, q in ((290, 1 - r_), (400, r_)):
            R = 20 + 26 * q
            tp.circle(x, 142, R, fill=(150, 90, 60), outline=B, w=4)
            tp.circle(x, 142, 13, fill=(220, 224, 236), outline=B, w=3)
            for i in range(3):
                a = t * 5 + i * 2.09
                tp.line([(x, 142), (x + 12 * math.cos(a), 142 + 12 * math.sin(a))], 3, B)
        tp.line([(290, 142 + 20 + 26 * (1 - r_)), (320, 200), (370, 200), (400, 142 + 20 + 26 * r_)], 5, (196, 136, 96))
        tp.rect(330, 190, 360, 214, fill=(255, 90, 90), outline=B, w=4, r=3)
        tp.rect(262, 250, 428, 336, fill=(24, 18, 30), outline=B, w=4)
        for i in range(5):
            d = 6 if i == 2 and r_ < 0.97 else 0
            tp.rect(268 + i * 31, 254 + d, 268 + i * 31 + 29, 330 + d * 0.5, fill=(255, 226, 120) if d else (252, 248, 238), outline=B, w=3, r=3)
        tp.text(345, 234, "¡SOLTÁ!", "arialblack", 21 + 3 * s, (255, 226, 120))
    else:
        tp.rect(34, 82, 446, 360, fill=(150, 210, 170))
        tp.poly([(34, 300), (90, 276), (150, 266), (210, 276), (270, 282), (340, 262), (400, 268), (446, 284), (446, 360), (34, 360)], fill=(100, 170, 110))
        for i, (x, y, e) in enumerate(((84, 316, 0.9), (398, 320, 1.0), (330, 338, 0.7), (150, 340, 0.7))):
            z = P.giro(x, y, e, 6 * math.sin(t * 2 + i))
            tp.poly([z(0, 30), z(-22, 10), z(-26, -10), z(-14, -22), z(14, -22), z(26, -10), z(22, 10)], fill=(226, 50, 70), outline=B, w=4)
            tp.poly([z(-20, -22), z(-8, -16), z(0, -20), z(8, -16), z(20, -22), z(8, -32), z(0, -28), z(-8, -32)], fill=(70, 150, 80), outline=B, w=3)
            for a, b in ((-10, -6), (8, -8), (-4, 8), (12, 6), (0, -14)):
                tp.circle(*z(a, b), 2, fill=(255, 226, 150))
        for i, (x, y, a, c) in enumerate(((236, 236, -24, (214, 220, 236)), (236, 176, -14, (255, 214, 110)))):
            z = P.giro(x, y + 4 * math.sin(t * 2.4 + i), 1, a)
            tp.poly([z(-140, -10), z(140, -10), z(140, 10), z(-140, 10)], fill=c, outline=B, w=5)
            tp.line([z(-104, -10), z(-104, 10)], 4, B)
            tp.ellipse(z(-122, 0)[0] - 7, z(-122, 0)[1] - 5, z(-122, 0)[0] + 7, z(-122, 0)[1] + 5, fill=B)
            for j in range(7):
                q = z(-60 + j * 28, 0)
                tp.circle(*q, 7 if (int(t * 5) + j) % 7 else 5, fill=(240, 244, 250) if j % 2 else B, outline=B, w=3)
        P.notas(tp, t, 60, 150, 124, 210, 3, (150, 50, 160), 1.0)
        P.notas(tp, t + 1, 330, 430, 190, 250, 3, (150, 50, 160), 0.9)
""",size=80,sfx="magia",tit="Este teclado tiene una orquesta adentro 🎹📼",alts=("Una cinta por tecla: así era el Mellotron","El sampler antes de las computadoras"),
 desc="El Mellotron apareció en Inglaterra en 1963. Cada tecla apoya una cinta magnética sobre un cabezal y reproduce una nota grabada de verdad, durante unos ocho segundos; al soltar, un resorte la devuelve al principio. Es el abuelo del sampler, y son suyas las flautas del comienzo de «Strawberry Fields Forever» (1967).",q="¿Las reconocés?",tags="#mellotron #teclado #60s #vintage #curiosidadesdeguitarra",tt={"o":"Pero ojo","f":"Las flautas de"})

v(661,"El cuerno más largo de la montaña","azul","folk",
 "¡Este instrumento mide más de tres metros, y no tiene teclas ni agujeros! Es el cuerno de los Alpes. Los pastores suizos lo tocaban para juntar a las vacas a la hora del ordeñe. ¿Y la curva de abajo? Buscaban un abeto que hubiera crecido torcido en la ladera, y lo ahuecaban. ¿Y las notas? ¡Salen solo con los labios! ¿Te animás a soplarlo?",
 ["MIDE MÁS DE","TRES METROS","Y SE SOPLA"],"Es el cuerno","tres metros","¿¡TRES METROS!?",
 [(None,160),("Y la curva",85),("Y las notas",101)],[(None,"señala"),("tres metros","susto"),("Es el cuerno","explica"),("las vacas","festeja"),("Y la curva","explica"),("torcido","susto"),("Salen solo","festeja"),("Te animas","señala")],
 [("Es el cuerno","Y la curva","EL CUERNO","DE LOS ALPES"),("Y la curva","Y las notas","UN ABETO QUE","CRECIÓ TORCIDO"),("Y las notas","Te animas","PURA FUERZA","DE LABIOS")],
 ("Te animas","¿Te animás","a soplarlo?"),"izq","circulo","hojas","""
    k = P.fase(t, TT, ("c", "n"), 2.3)
    B = (20, 34, 70)
    P.tit(tp, w, ("¡A ORDEÑAR!", "NACIÓ TORCIDO", "¡PURO LABIO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def cuerno(pts, r0, r1, col):
        L = []
        for (a, b), (c, d) in zip(pts, pts[1:]):
            for i in range(10):
                L.append((a + (c - a) * i / 10, b + (d - b) * i / 10))
        L.append(pts[-1])
        n = len(L)
        for q in (0, 1):
            for i, (x, y) in enumerate(L):
                r = r0 + (r1 - r0) * (i / n) ** 1.3
                tp.circle(x, y, r + (4 if q == 0 else 0), fill=B if q == 0 else col)

    def vaca(x, y, e, d=1):
        for i in (-26, -14, 14, 26):
            tp.line([(x + i * e, y - 20 * e), (x + i * e, y)], 8 * e, B)
        tp.ellipse(x - 36 * e, y - 48 * e, x + 36 * e, y - 12 * e, fill=(250, 246, 240), outline=B, w=4 * e)
        tp.ellipse(x - 16 * e, y - 44 * e, x + 6 * e, y - 26 * e, fill=(130, 84, 56))
        tp.ellipse(x + 14 * e, y - 32 * e, x + 28 * e, y - 18 * e, fill=(130, 84, 56))
        tp.ellipse(x + (36 * d - 14) * e, y - 66 * e, x + (36 * d + 14) * e, y - 36 * e, fill=(250, 246, 240), outline=B, w=4 * e)
        tp.ellipse(x + (40 * d - 11) * e, y - 50 * e, x + (40 * d + 11) * e, y - 36 * e, fill=(244, 180, 170), outline=B, w=3 * e)
        tp.circle(x + (36 * d - 5) * e, y - 57 * e, 2.6 * e, fill=B)
        tp.circle(x + (36 * d + 5) * e, y - 57 * e, 2.6 * e, fill=B)
        tp.circle(x + 26 * d * e, y - 28 * e, 7 * e, fill=(255, 206, 70), outline=B, w=3 * e)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(160, 214, 246))
        for x, h, r in ((110, 150, 110), (250, 190, 140), (390, 140, 100)):
            x0, x1 = max(28, x - r), min(452, x + r)
            y0 = 290 - h * (1 - (x - x0) / r)
            y1 = 290 - h * (1 - (x1 - x) / r)
            tp.poly([(x0, 290), (x0, y0), (x, 290 - h), (x1, y1), (x1, 290)], fill=(120, 140, 180))
            tp.poly([(x, 290 - h), (x + r * 0.3, 290 - h * 0.7), (x + r * 0.1, 290 - h * 0.76), (x - r * 0.06, 290 - h * 0.66), (x - r * 0.3, 290 - h * 0.7)], fill=WHITE)
        tp.poly([(28, 270), (150, 250), (300, 262), (452, 236), (452, 360), (28, 360)], fill=(120, 190, 90))
        vaca(300, 262 + 2 * s, 0.62, -1)
        vaca(406, 250 - 2 * s, 0.7, -1)
        P.figura(tp, 92, 352, 1.02, (214, 60, 60), pelo=(214, 170, 90), barba=(214, 170, 90), brazos=(22, 62), codos=(24, 4), boca=0.3, falda=None, largo=False, pant=(80, 60, 50), sombrero=(70, 100, 70), borde=B)
        cuerno([(114, 190), (170, 216), (230, 246), (290, 276), (340, 300), (376, 312), (404, 308), (422, 290), (430, 268)], 5, 21, (214, 160, 96))
        tp.ellipse(410, 250, 452, 272, fill=(120, 76, 46), outline=B, w=5)
        for i in range(3):
            u = (t * 0.8 + i / 3) % 1
            P.nota(tp, 424 - 90 * u, 236 - 110 * u, 0.8 + 0.3 * u, (214, 50, 60))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(190, 226, 240))
        tp.poly([(28, 180), (452, 330), (452, 360), (28, 360)], fill=(120, 180, 96))
        for x, y, e in ((400, 314, 0.8), (60, 194, 0.7)):
            tp.rect(x - 6 * e, y - 40 * e, x + 6 * e, y, fill=(130, 84, 56), outline=B, w=3)
            for i in range(3):
                tp.poly([(x - (40 - i * 9) * e, y - (30 + i * 34) * e), (x + (40 - i * 9) * e, y - (30 + i * 34) * e), (x, y - (84 + i * 34) * e)], fill=(60, 130, 90), outline=B, w=3)
        cuerno([(176, 236), (206, 262), (236, 268), (262, 250), (274, 214), (280, 170)], 20, 12, (160, 104, 66))
        for i in range(3):
            w_ = 58 - i * 13
            tp.poly([(281 - w_, 176 - i * 30 + 2 * s), (281 + w_, 176 - i * 30 + 2 * s), (283, 128 - i * 24)], fill=((60, 130, 90), (72, 146, 100))[i % 2], outline=B, w=4)
        P.figura(tp, 120, 330, 0.86, (214, 60, 60), pelo=(214, 170, 90), barba=(214, 170, 90), brazos=(26, 84), codos=(20, 8), boca=0.8, falda=None, largo=False, pant=(80, 60, 50), sombrero=(70, 100, 70), borde=B)
        tp.text(378, 116 + 4 * s, "¡ESTE!", "arialblack", 29, (214, 50, 60))
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 190))
        g = 5 * math.sin(t * 22)
        x, y = 116, 222
        tp.poly(P.suave([(x - 62, y), (x - 40, y - 34), (x - 14, y - 44), (x + 4, y - 36), (x + 22, y - 44), (x + 46, y - 34), (x + 66, y), (x + 40, y - 7 - g * 0.5), (x, y - 5 - g * 0.5), (x - 36, y - 7 - g * 0.5)]), fill=(226, 80, 90), outline=B, w=5)
        tp.poly(P.suave([(x - 62, y), (x - 36, y + 7 + g * 0.5), (x, y + 6 + g * 0.5), (x + 40, y + 7 + g * 0.5), (x + 66, y), (x + 44, y + 38), (x + 2, y + 50), (x - 40, y + 38)]), fill=(240, 104, 112), outline=B, w=5)
        tp.poly([(192, y - 26), (214, y - 15), (270, y - 13), (270, y + 13), (214, y + 15), (192, y + 26)], fill=(214, 160, 96), outline=B, w=5)
        N = ("DO", "SOL", "DO", "MI", "SOL")
        h = int(t * 2) % 5
        for i in range(5):
            yy = 330 - i * 50
            on = i == h
            P.onda(tp, 280, 372, yy, 13 if on else 5, t, (214, 50, 60) if on else (150, 130, 130), 6 if on else 4, 0.05 + i * 0.03, 0)
            tp.text(414, yy, N[i], "arialblack", 28 if on else 21, (214, 50, 60) if on else B)
        tp.text(116, 316, "¡BRRRR!", "arialblack", 25 + 2 * s, B)
""",size=74,sfx="boom",tit="Mide más de 3 metros y no tiene ni una tecla 🏔️📯",alts=("El instrumento que nacía torcido","Así llamaban a las vacas en los Alpes"),
 desc="La trompa de los Alpes mide entre 3 y 4 metros. Es un tubo de madera sin agujeros laterales, así que solo da los armónicos naturales: las notas se cambian con los labios. Los pastores la usaban para llamar a las vacas. Antes se buscaba un abeto torcido por la ladera; hoy suele hacerse en tres partes que se encastran.",q="¿Te animás a soplarlo?",tags="#alphorn #suiza #instrumentos #alpes #curiosidadesdeguitarra",tt={"c":"Y la curva","n":"Y las notas"})

v(662,"El pianista que se arruinó la mano","lacre","vals",
 "¡Quiso fortalecer un dedo, y se quedó sin carrera! Robert Schumann soñaba con ser un pianista famoso. Practicaba con un aparato para los dedos, y cuentan que así se arruinó la mano derecha. Todavía se discute qué le pasó. ¿Qué hizo entonces? ¡Se dedicó a componer! Y hoy su música la tocan todos los pianistas. ¿Vos elongás antes de tocar?",
 ["QUISO MEJORAR","UN DEDO Y PERDIÓ","LA CARRERA"],"Robert","sin carrera","¿¡POR UN DEDO!?",
 [(None,90),("Practicaba",81),("Que hizo",107)],[(None,"señala"),("sin carrera","susto"),("Robert","explica"),("Practicaba","explica"),("arruino","susto"),("Se dedico","festeja"),("Y hoy","explica"),("Vos elongas","señala")],
 [("Robert","Practicaba","ROBERT SCHUMANN,","ALEMANIA"),("Practicaba","Que hizo","EL APARATO","PARA LOS DEDOS"),("Que hizo","Vos elongas","NO PUDO TOCAR…","¡Y COMPUSO!")],
 ("Vos elongas","¿Elongás antes","de tocar?"),"der","fundido","notas","""
    k = P.fase(t, TT, ("p", "c"), 2.3)
    B = (70, 26, 26)
    P.tit(tp, w, ("SOÑABA EN GRANDE", "¡UNO, DOS… CRAC!", "¡A COMPONER!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(240, 206, 160))
        tp.rect(40, 330, 440, 360, fill=(170, 110, 74))
        tp.poly([(252, 330), (252, 206), (288, 190), (424, 190), (424, 330)], fill=(60, 34, 34), outline=B, w=5)
        tp.rect(226, 250, 300, 272, fill=(80, 48, 44), outline=B, w=4)
        P.teclado(tp, 214, 236, 292, 252, 7, [int(t * 5) % 7], (255, 206, 90), B)
        tp.line([(232, 272), (232, 330)], 10, B)
        P.figura(tp, 140, 352, 1.1, (60, 70, 110), pelo=(110, 70, 40), brazos=(24, 64), codos=(40, 24), boca=0.6, falda=None, largo=False, pant=(70, 60, 80), faja=None, borde=B)
        for x, y, r in ((186, 118, 6), (202, 106, 9)):
            tp.circle(x, y, r, fill=WHITE, outline=B, w=3)
        for x, y, r in ((252, 128, 28), (296, 114, 32), (346, 114, 32), (392, 128, 28), (322, 140, 34)):
            tp.circle(x, y, r + 4, fill=B)
        for x, y, r in ((252, 128, 28), (296, 114, 32), (346, 114, 32), (392, 128, 28), (322, 140, 34)):
            tp.circle(x, y, r, fill=WHITE)
        tp.text(322, 128 + 3 * s, "¡BRAVO!", "arialblack", 29, (190, 50, 40))
    elif k == 1:
        r_ = P.tramo(t, TT, "p", 3.0, 3.4)
        f = 0.5 + 0.5 * math.sin(t * 5) if r_ < 0.72 else 1.25
        tp.rect(40, 82, 440, 360, fill=(230, 214, 186))
        tp.rect(40, 322, 440, 360, fill=(150, 100, 70))
        tp.line([(98, 322), (98, 108), (332, 108), (332, 170)], 17, B)
        tp.line([(98, 322), (98, 108), (332, 108), (332, 170)], 9, (190, 130, 80))
        for x in (228, 332):
            tp.circle(x, 112, 12, fill=(210, 214, 224), outline=B, w=4)
        P_ = (244, 206, 170)
        tp.rect(170, 246, 300, 322, fill=P_, outline=B, w=5, r=20)
        tp.rect(186, 306, 286, 346, fill=(60, 70, 110), outline=B, w=5, r=6)
        tp.line([(176, 272), (138, 244)], 27, B)
        tp.line([(176, 272), (138, 244)], 19, P_)
        up = 34 * f
        for i, (x, h) in enumerate(((192, 44), (228, 54 + up), (264, 46), (290, 32))):
            tp.line([(x, 256), (x, 256 - h)], 29, B)
            tp.line([(x, 258), (x, 256 - h)], 21, P_)
            tp.rect(x - 7, 256 - h - 11, x + 7, 256 - h + 1, fill=(252, 226, 206), r=4)
        tp.rect(212, 214 - up * 0.6, 244, 226 - up * 0.6, fill=(200, 60, 50), outline=B, w=3, r=4)
        tp.line([(228, 190 - up), (228, 122)], 4, B)
        tp.line([(332, 122), (332, 190 + up * 0.7)], 4, B)
        tp.rect(314, 190 + up * 0.7, 350, 230 + up * 0.7, fill=(110, 116, 130), outline=B, w=4, r=4)
        tp.text(332, 210 + up * 0.7, "KG", "arialblack", 17, WHITE)
        if r_ >= 0.72:
            for i in range(6):
                q = i * math.pi / 3 + 0.4
                tp.line([(228 + 26 * math.cos(q), 170 + 26 * math.sin(q)), (228 + 44 * math.cos(q), 170 + 44 * math.sin(q))], 6, (220, 50, 40))
            tp.text(386, 128, "¡CRAC!", "arialblack", 23, (220, 50, 40))
    else:
        tp.rect(40, 82, 440, 360, fill=(110, 60, 50))
        tp.rect(40, 316, 440, 360, fill=(160, 100, 66))
        z = P.giro(316, 214, 1, 4)
        tp.poly([z(-104, -104), z(104, -104), z(104, 104), z(-104, 104)], fill=(255, 248, 230), outline=B, w=5)
        r_ = min(1, P.tramo(t, TT, "c", 2.4, 3.0) * 1.2)
        m_ = 0
        for j in range(4):
            y0 = -82 + j * 50
            for i in range(5):
                tp.line([z(-92, y0 + i * 7), z(92, y0 + i * 7)], 1.6, (120, 90, 80))
            for i in range(6):
                if m_ < r_ * 24:
                    yy = y0 + ((i * 5 + j * 3) % 6) * 5.6
                    q = z(-76 + i * 30, yy)
                    tp.circle(*q, 6, fill=B)
                    tp.line([(q[0] + 5, q[1]), (q[0] + 5, q[1] - 24)], 3, B)
                    ul = q
                m_ += 1
        P.figura(tp, 128, 354, 1.12, (60, 70, 110), pelo=(110, 70, 40), brazos=(40, 84), codos=(80, 14), boca=0.7, falda=None, largo=False, pant=(70, 60, 80), borde=B)
        tp.rect(74, 236, 108, 262, fill=WHITE, outline=B, w=3, r=8)
        tp.line([(80, 242), (102, 256)], 3, (200, 190, 180))
        tp.poly([(222, 224), (258, 160 + 4 * s), (270, 172 + 4 * s), (230, 228)], fill=(250, 250, 252), outline=B, w=3)
""",size=68,sfx="buzz",tit="Quiso fortalecer un dedo… y se arruinó la mano 🎹🤕",alts=("El pianista que no pudo tocar y cambió la música","El aparato que terminó con su carrera"),
 desc="Hacia 1830, Robert Schumann empezó a tener problemas en la mano derecha. Su maestro culpó a un aparato que sujetaba un dedo; Clara, su esposa, lo negó, y los historiadores todavía discuten la causa. No pudo ser concertista, y se volcó a componer algunas de las obras para piano más queridas. Elongá y descansá: el dolor no es parte de la práctica.",q="¿Vos elongás antes de tocar?",tags="#schumann #piano #musicaclasica #practica #curiosidadesdeguitarra",tt={"p":"Practicaba","c":"Qué hizo"})

v(663,"La guitarra con forma de pera","turquesa","milonga",
 "¡Esta guitarra tiene forma de pera y doce cuerdas! Es la guitarra portuguesa, la del fado. Las cuerdas van de a dos, y se afina con un abanico de tornillos. ¿Y hay una sola? ¡No, hay dos! La de Lisboa suena más brillante, y termina en un caracol. La de Coímbra es más grave, y termina en una lágrima. ¿Con cuál te quedás?",
 ["¿GUITARRA CON","FORMA DE","PERA?"],"Es la","de pera","¿¡DE PERA!?",
 [(None,98),("Las cuerdas",80),("Y hay una",100)],[(None,"señala"),("de pera","susto"),("Es la","explica"),("Las cuerdas","explica"),("Y hay una","susto"),("La de Lisboa","explica"),("lagrima","festeja"),("Con cual","señala")],
 [("Es la","Las cuerdas","LA GUITARRA","DEL FADO"),("Las cuerdas","Y hay una","DOCE CUERDAS","DE A PARES"),("Y hay una","Con cual","¿LISBOA O","COÍMBRA?")],
 ("Con cual","¿Con cuál","te quedás?"),"izq","persiana","hojas","""
    k = P.fase(t, TT, ("a", "l"), 2.3)
    B = (20, 50, 56)
    P.tit(tp, w, ("¡PERA CON CUERDAS!", "¡QUÉ ABANICO!", "¿CUÁL ES CUÁL?")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def pera(z, c, c2):
        tp.poly(P.suave([z(0, 92), z(56, 74), z(76, 26), z(64, -18), z(34, -52), z(13, -78), z(-13, -78), z(-34, -52), z(-64, -18), z(-76, 26), z(-56, 74)]), fill=c, outline=B, w=6)
        tp.circle(*z(0, 2), 25, fill=(60, 34, 24), outline=c2, w=6)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 226, 190))
        z = P.giro(150, 232, 0.94, 84)
        pera(z, (222, 160, 84), (120, 60, 40))
        tp.poly([z(-13, -60), z(13, -60), z(11, -214), z(-11, -214)], fill=(70, 40, 30), outline=B, w=4)
        for i in range(8):
            y = -84 - i * 16
            tp.line([z(-12, y), z(12, y)], 2, (220, 200, 160))
        tp.poly([z(-12, -214), z(12, -214), z(34, -254), z(-34, -254)], fill=(222, 190, 100), outline=B, w=4)
        for i in range(6):
            tp.circle(*z(-28 + i * 11.2, -262), 4.6, fill=(222, 190, 100), outline=B, w=2)
        tp.rect(*(lambda a, b: (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])))(z(-22, 48), z(22, 55)), fill=(70, 40, 30))
        for i in range(12):
            x = -11 + (i // 2) * 4.2 + (i % 2) * 1.6
            v_ = 1.4 * math.sin(t * 30 + i)
            tp.line([z(x + v_, 50), z(x * 0.8, -214)], 1.1, (250, 250, 240))
        x, y = 392, 316
        tp.poly(P.suave([(x, y + 26), (x + 24, y + 14), (x + 27, y - 6), (x + 13, y - 24), (x + 8, y - 42), (x - 8, y - 42), (x - 13, y - 24), (x - 27, y - 6), (x - 24, y + 14)]), fill=(190, 210, 80), outline=B, w=4)
        tp.line([(x, y - 44), (x + 5, y - 58)], 5, (110, 70, 40))
        tp.poly([(x + 5, y - 52), (x + 26, y - 62), (x + 20, y - 46)], fill=(90, 160, 80), outline=B, w=2)
        tp.text(332, 320, "=", "arialblack", 44, (200, 60, 40))
        P.notas(tp, t, 90, 300, 124, 150, 4, (200, 60, 40), 0.8)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(120, 60, 50))
        C = (245, 356)
        for i in range(12):
            q = math.radians(-90 + (i - 5.5) * 5.4)
            tp.line([(245 + (i - 5.5) * 7, 356), (C[0] + 190 * math.cos(q) * 1.0, C[1] + 176 * math.sin(q))], 2.4, (240, 236, 220))
        P0 = [(C[0] + r * math.cos(math.radians(a)), C[1] + r * math.sin(math.radians(a))) for r, a in [(228, -128 + i * 4) for i in range(20)] + [(132, -52 - i * 4) for i in range(20)]]
        tp.poly(P0, fill=(226, 190, 90), outline=B, w=6)
        h = int(t * 1.6) % 12
        for i in range(12):
            q = math.radians(-90 + (i - 5.5) * 6.0)
            a_ = (C[0] + 150 * math.cos(q), C[1] + 150 * math.sin(q))
            b_ = (C[0] + 214 * math.cos(q), C[1] + 214 * math.sin(q))
            c_ = (C[0] + 246 * math.cos(q), C[1] + 246 * math.sin(q))
            tp.line([a_, b_], 9, (120, 84, 40))
            tp.line([a_, b_], 4, (250, 236, 180))
            u = 0.2 + 0.6 * (0.5 + 0.5 * math.sin(i * 2.1 + (t * 1.6 if i == h else 0)))
            tp.circle(a_[0] + (b_[0] - a_[0]) * u, a_[1] + (b_[1] - a_[1]) * u, 5.5, fill=(200, 60, 40), outline=B, w=2)
            tp.circle(*c_, 10.5, fill=(255, 226, 130) if i == h else (226, 190, 90), outline=B, w=3)
            g = t * 6 if i == h else i
            tp.line([(c_[0] - 7 * math.cos(g), c_[1] - 7 * math.sin(g)), (c_[0] + 7 * math.cos(g), c_[1] + 7 * math.sin(g))], 3, B)
        tp.text(94, 336, "12", "arialblack", 38, (255, 226, 140))
        tp.text(394, 336, "6 × 2", "arialblack", 26, (255, 226, 140))
    else:
        for i, (x0, c, n) in enumerate(((44, (255, 214, 150), "LISBOA"), (245, (170, 206, 226), "COÍMBRA"))):
            tp.rect(x0, 82, x0 + 201, 360, fill=c)
            x = x0 + 100
            tp.poly([(x - 15, 316), (x + 15, 316), (x + 13, 262), (x - 13, 262)], fill=(70, 40, 30), outline=B, w=4)
            tp.poly([(x - 14, 264), (x + 14, 264), (x + 44, 206), (x - 44, 206)], fill=(226, 190, 90), outline=B, w=5)
            for j in range(6):
                tp.circle(x - 40 + j * 16, 198, 7, fill=(250, 226, 140), outline=B, w=3)
            tp.poly([(x - 13, 194), (x + 13, 194), (x + 9, 164), (x - 9, 164)], fill=(150, 90, 56), outline=B, w=4)
            if i == 0:
                S = [(x + (4 + 3.7 * a) * math.cos(a - 0.6), 136 + (4 + 3.7 * a) * math.sin(a - 0.6)) for a in [j * 0.3 for j in range(32)]]
                tp.circle(x, 136, 40, fill=(190, 124, 76), outline=B, w=5)
                tp.line(S, 6, B)
            else:
                q = 1 + 0.03 * s
                tp.poly([(x, 92), (x - 21 * q, 134), (x + 21 * q, 134)], fill=(190, 124, 76), outline=B, w=5)
                tp.circle(x, 146, 25 * q, fill=(190, 124, 76), outline=B, w=5)
                tp.poly([(x, 101), (x - 17 * q, 138), (x + 17 * q, 138)], fill=(190, 124, 76))
                tp.ellipse(x - 13, 142, x - 3, 158, fill=(226, 170, 120))
            tp.text(x, 338, n, "arialblack", 25, B)
        tp.line([(245, 82), (245, 360)], 5, WHITE)
""",size=74,sfx="magia",tit="Tiene forma de pera, 12 cuerdas y un abanico 🍐🎸",alts=("¿Caracol o lágrima? Así las distinguís","La guitarra que llora fado"),
 desc="La guitarra portuguesa tiene doce cuerdas en seis pares y un clavijero de tornillos en abanico. Hay dos modelos: el de Lisboa, más brillante, afinado en re y con una voluta en la punta; y el de Coímbra, más grave, afinado en do y con forma de lágrima. Las dos son la voz del fado.",q="¿Con cuál te quedás?",tags="#guitarraportuguesa #fado #lisboa #coimbra #curiosidadesdeguitarra",tt={"a":"Las cuerdas","l":"La de Lisboa"})

v(664,"El laúd más alto que vos","rojo","vals",
 "¡Este laúd es más alto que vos! La tiorba puede medir casi dos metros, y tiene dos clavijeros en el mismo mástil. ¿Para qué tan larga? En Italia, hacia mil quinientos noventa, querían graves más profundos. La solución: ¡cuerdas larguísimas! Esas no se pisan: se tocan al aire, como un arpa. ¿Cómo la subirías al colectivo?",
 ["ESTE LAÚD","ES MÁS ALTO","QUE VOS"],"La tiorba","mas alto","¿¡MÁS ALTO!?",
 [(None,91),("Para que tan",157),("Esas no",155)],[(None,"señala"),("mas alto","susto"),("La tiorba","explica"),("Para que tan","explica"),("larguisimas","festeja"),("Esas no","explica"),("Como la","señala")],
 [("La tiorba","Para que tan","LA TIORBA:","CASI DOS METROS"),("Para que tan","Esas no","MÁS LARGO,","MÁS GRAVE"),("Esas no","Como la","LAS GRAVES VAN","AL AIRE")],
 ("Como la","¿Cómo la subirías","al colectivo?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("g", "a"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("¡DOS METROS!", "LARGAS = GRAVES", "¡NO ENTRA!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def tiorba(x, y, e, a):
        z = P.giro(x, y, e, a)
        tp.poly([z(-5, -60), z(5, -60), z(4, -306), z(-4, -306)], fill=(110, 64, 40), outline=B, w=3)
        tp.poly([z(-9, -300), z(9, -300), z(7, -332), z(-7, -332)], fill=(150, 90, 56), outline=B, w=3)
        tp.poly([z(-9, -60), z(9, -60), z(8, -158), z(-8, -158)], fill=(70, 40, 30), outline=B, w=3)
        tp.poly([z(-11, -156), z(11, -156), z(10, -186), z(-10, -186)], fill=(150, 90, 56), outline=B, w=3)
        for i in range(3):
            for d in (-1, 1):
                tp.line([z(d * 8, -162 - i * 9), z(d * 19, -162 - i * 9)], 4 * e, B)
                tp.line([z(d * 7, -306 - i * 9), z(d * 17, -306 - i * 9)], 4 * e, B)
        tp.poly(P.suave([z(0, 66), z(36, 54), z(50, 20), z(42, -18), z(22, -52), z(9, -70), z(-9, -70), z(-22, -52), z(-42, -18), z(-50, 20), z(-36, 54)]), fill=(226, 166, 90), outline=B, w=4)
        tp.circle(*z(0, -8), 14 * e, fill=(90, 50, 34), outline=B, w=2)
        tp.line([z(-17, 34), z(17, 34)], 6 * e, (90, 50, 34))
        for i in range(5):
            tp.line([z(-9 + i * 3, 34), z(-5 + i * 2, -156)], 1.2, (250, 244, 225))
        for i in range(4):
            tp.line([z(5 + i * 3, 34), z(-3 + i * 2, -302)], 1.2, (250, 244, 225))
        return z
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 230, 196))
        tp.rect(44, 330, 446, 360, fill=(190, 130, 90))
        tiorba(296, 306, 0.66, 0)
        P.figura(tp, 170, 352, 1.02, (120, 50, 90), pelo=(90, 60, 40), barba=(90, 60, 40), brazos=(26, 78), codos=(20, 0), boca=0.6, falda=None, largo=False, pant=(70, 50, 80), sombrero=(120, 50, 90), borde=B)
        x = 394
        tp.line([(x, 92), (x, 348)], 5, (200, 40, 50))
        for y, d in ((92, 1), (348, -1)):
            tp.line([(x - 13, y + 15 * d), (x, y), (x + 13, y + 15 * d)], 5, (200, 40, 50))
        tp.rect(x - 42, 200, x + 42, 240, fill=(255, 250, 240), outline=B, w=4, r=6)
        tp.text(x, 220, "2 m", "arialblack", 27, (200, 40, 50))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(250, 240, 214))
        for j, (y, x1, n, a, c, m_) in enumerate(((152, 232, "CORTA", 9, (60, 110, 190), 3.2), (270, 424, "LARGA", 20, (200, 40, 50), 1.4))):
            tp.rect(60, y - 28, 76, y + 28, fill=(90, 50, 34), outline=B, w=4, r=3)
            tp.rect(x1 - 6, y - 28, x1 + 10, y + 28, fill=(90, 50, 34), outline=B, w=4, r=3)
            tp.line([(76 + (x1 - 82) * i / 30, y + a * math.sin(math.pi * i / 30) * math.sin(t * 7 * m_)) for i in range(31)], 7 if j else 4, c)
            tp.text((218, 262)[j], y + (48, 58)[j], n, "arialblack", 24, c)
        tp.text(344, 138, "¡PIN!", "arialblack", 27, (60, 110, 190))
        tp.text(344, 170, "AGUDO", "arialblack", 19, (60, 110, 190))
        tp.text(124, 334 + 3 * s, "¡BOOOM!", "arialblack", 25, (200, 40, 50))
        tp.text(384, 334, "GRAVE", "arialblack", 22, (200, 40, 50))
    else:
        tp.rect(44, 82, 446, 360, fill=(170, 214, 236))
        tp.rect(44, 328, 446, 360, fill=(110, 114, 126))
        o = 2 * abs(math.sin(t * 9))
        tp.rect(188, 146 - o, 446, 318 - o, fill=(230, 180, 60), outline=B, w=6, r=14)
        tp.rect(188, 250 - o, 446, 270 - o, fill=(200, 60, 50), outline=B, w=3)
        tp.rect(204, 166 - o, 264, 312 - o, fill=(90, 70, 80), outline=B, w=5)
        for i in range(3):
            tp.rect(278 + i * 56, 168 - o, 324 + i * 56, 226 - o, fill=(210, 236, 246), outline=B, w=4, r=4)
        for i, x in enumerate((302, 358, 412)):
            tp.circle(x, 212 - o, 13, fill=((244, 206, 170), (150, 98, 70), (244, 206, 170))[i], outline=B, w=3)
            tp.circle(x - 4, 210 - o, 2, fill=B)
            tp.circle(x + 4, 210 - o, 2, fill=B)
            tp.ellipse(x - 4, 215 - o, x + 4, 221 - o, fill=(120, 30, 40))
        for x in (300, 402):
            tp.circle(x, 322, 25, fill=(50, 46, 54), outline=B, w=5)
            tp.circle(x, 322, 10, fill=(200, 206, 214))
        P.figura(tp, 118, 354, 1.0, (120, 50, 90), pelo=(90, 60, 40), barba=(90, 60, 40), brazos=(30, 96), codos=(40, 0), boca=-0.8, falda=None, largo=False, pant=(70, 50, 80), borde=B)
        tiorba(118, 232, 0.62, 58 + 2 * s)
        tp.text(108, 112, "¡PERMISO!", "arialblack", 20, (200, 40, 50))
""",size=76,sfx="chime",tit="¡Este laúd es más alto que vos! 🎻📏",alts=("Dos clavijeros en un solo mástil","Las cuerdas que no se pisan nunca"),
 desc="La tiorba, o chitarrone, nació en Italia a fines del 1500 para acompañar el canto. Tiene cuerdas cortas que se pisan y otras larguísimas que van a un segundo clavijero y se tocan al aire. Con cuerdas de tripa, el largo era la forma de lograr graves con cuerpo; al llegar las cuerdas entorchadas en metal, ya no hizo tanta falta.",q="¿Cómo la subirías al colectivo?",tags="#tiorba #laud #barroco #musicaantigua #curiosidadesdeguitarra",tt={"g":"Para qu","a":"Esas no"})

v(665,"El cantito del Mundial era un rock","azul","rock",
 "¡El cantito más famoso del Mundial era un rock de los sesenta! Se llama Bad Moon Rising, y es de Creedence. Y la letra original no es de fiesta: ¡anuncia terremotos y huracanes! En dos mil catorce, la hinchada argentina le cambió la letra y lo cantó por todo Brasil. ¿Y la banda? ¡El bajista lo celebró! ¿Te lo acordás entero?",
 ["EL CANTITO DEL","MUNDIAL ERA","UN ROCK"],"Se llama","famoso","¿¡UN ROCK!?",
 [(None,103),("Y la letra",96),("En dos mil",92)],[(None,"señala"),("famoso","susto"),("Se llama","explica"),("terremotos","susto"),("En dos mil","festeja"),("Y la banda","explica"),("lo celebro","festeja"),("Te lo","señala")],
 [("Se llama","Y la letra","CREEDENCE,","AÑO 1969"),("Y la letra","En dos mil","¡AVISABA UNA","CATÁSTROFE!"),("En dos mil","Te lo","BRASIL 2014:","LETRA NUEVA")],
 ("Te lo","¿Te lo acordás","entero?"),"izq","barrido","luces","""
    k = P.fase(t, TT, ("h", "m"), 2.3)
    B = (24, 34, 70)
    P.tit(tp, w, ("LUNA MALA, 1969", "¡QUÉ FIESTA!", "¡DALE, DALE!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(36, 40, 84))
        for i in range(14):
            tp.circle(44 + (i * 73) % 396, 94 + (i * 41) % 120, 2, fill=WHITE)
        y = 178 - 10 * math.sin(t * 1.2)
        tp.circle(330, y, 74, fill=(255, 226, 130), outline=B, w=6)
        for a, b, r in ((364, 148, 10), (298, 226, 12), (372, 206, 7)):
            tp.circle(a, y + b - 178, r, fill=(236, 200, 100))
        for d in (-1, 1):
            tp.line([(330 + d * 38, y - 28), (330 + d * 12, y - 12)], 8, B)
            tp.circle(330 + d * 24, y, 7, fill=B)
        tp.poly([(300, y + 26), (330, y + 18), (360, y + 26), (350, y + 40), (310, y + 40)], fill=(150, 40, 50), outline=B, w=4)
        tp.poly([(28, 300), (120, 270), (230, 292), (340, 266), (452, 290), (452, 360), (28, 360)], fill=(24, 60, 60))
        P.disco(tp, 130, 214, 74, (230, 120, 50), t, 0.5)
        tp.text(130, 322, "CREEDENCE", "arialblack", 27, WHITE)
    elif k == 1:
        q = 4 * math.sin(t * 30)
        tp.rect(28, 82, 452, 360, fill=(90, 100, 124))
        for i in range(3):
            tp.ellipse(40 + i * 130, 84 + (i % 2) * 8, 200 + i * 110, 136, fill=(60, 66, 90))
        for i in range(8):
            r = 58 - i * 6.4
            x = 118 + 8 * math.sin(t * 5 + i * 0.7)
            tp.ellipse(x - r, 134 + i * 21, x + r, 154 + i * 21, fill=((190, 200, 220), (160, 172, 196))[i % 2], outline=B, w=3)
        tp.poly([(28, 318), (200, 318), (224, 340), (250, 312), (276, 338), (300, 318), (452, 318), (452, 360), (28, 360)], fill=(120, 90, 60))
        tp.line([(200, 318), (224, 340), (250, 312), (276, 338), (300, 318)], 5, B)
        z = P.giro(352 + q, 316, 1, 5 * math.sin(t * 17))
        tp.poly([z(-46, 0), z(46, 0), z(46, -66), z(-46, -66)], fill=(250, 214, 150), outline=B, w=5)
        tp.poly([z(-60, -62), z(60, -62), z(0, -112)], fill=(200, 70, 60), outline=B, w=5)
        tp.poly([z(-12, 0), z(12, 0), z(12, -36), z(-12, -36)], fill=(120, 70, 50), outline=B, w=4)
        for d in (-29, 29):
            tp.poly([z(d - 9, -30), z(d + 9, -30), z(d + 9, -50), z(d - 9, -50)], fill=(170, 220, 240), outline=B, w=3)
        if int(t * 5) % 3:
            tp.poly([(252, 128), (228, 184), (246, 184), (232, 234), (274, 168), (254, 168), (272, 128)], fill=(255, 226, 90), outline=B, w=4)
        tp.text(352, 172 - 0 * s, "¡AAAH!", "arialblack", 25, WHITE)
    else:
        tp.rect(28, 82, 452, 360, fill=(80, 170, 100))
        for f in range(3):
            y0 = 196 + f * 62
            tp.rect(28, y0 - 16, 452, 360 if f == 2 else y0 + 60, fill=((60, 80, 130), (70, 92, 146), (80, 104, 160))[f])
            for i in range(8):
                x = 56 + i * 53 + (f % 2) * 18
                if x > 436:
                    continue
                y = y0 - 10 * abs(math.sin(t * 5 + i * 0.9 + f))
                c = (((130, 196, 240), WHITE)[(i + f) % 2])
                for d in (-1, 1):
                    tp.line([(x + d * 12, y + 14), (x + d * 19, y - 20)], 9, B)
                    tp.line([(x + d * 12, y + 14), (x + d * 19, y - 20)], 5, ((244, 206, 170), (190, 134, 96), (120, 78, 56))[(i * 2 + f) % 3])
                tp.rect(x - 15, y + 8, x + 15, min(358, y + 52), fill=c, outline=B, w=3, r=7 if f < 2 else 3)
                if c == WHITE:
                    tp.rect(x - 4, y + 12, x + 4, min(356, y + 50), fill=(130, 196, 240))
                tp.circle(x, y - 4, 13, fill=((244, 206, 170), (190, 134, 96), (120, 78, 56))[(i * 2 + f) % 3], outline=B, w=3)
                tp.ellipse(x - 5, y - 1, x + 5, y + 7, fill=(120, 30, 40))
        a = 7 * math.sin(t * 3)
        tp.line([(52, 170), (52, 90)], 6, B)
        tp.poly([(55, 92), (120, 92 + a), (186, 92 - a), (186, 150 - a), (120, 150 + a), (55, 150)], fill=WHITE, outline=B, w=4)
        for y0 in (92, 131):
            tp.poly([(55, y0), (120, y0 + a), (186, y0 - a), (186, y0 + 19 - a), (120, y0 + 19 + a), (55, y0 + 19)], fill=(130, 196, 240))
        tp.circle(120, 121 + a, 8, fill=(255, 206, 70), outline=(200, 140, 30), w=2)
        P.notas(tp, t, 230, 430, 126, 170, 5, WHITE, 0.8)
""",size=76,sfx="boom",tit="El cantito del Mundial era un rock de 1969 🎸⚽",alts=("Hablaba de terremotos, y lo hicimos fiesta","De Creedence a la tribuna"),
 desc="La melodía de «Brasil, decime qué se siente» es la de «Bad Moon Rising», que John Fogerty escribió para Creedence Clearwater Revival en 1969. La letra original anuncia terremotos, rayos y huracanes. En el Mundial 2014, los hinchas argentinos la cantaron con letra propia en todo Brasil, y Stu Cook, el bajista de la banda, lo celebró en la prensa.",q="¿Te lo acordás entero?",tags="#creedence #mundial2014 #futbol #rock #curiosidadesdeguitarra",tt={"h":"Y la letra original","m":"En dos mil"})

v(667,"Se robaron la guitarra de Vermeer","lacre","vals",
 "¡Se robaron una guitarra que no suena! Es La guitarrista, un cuadro de Vermeer. Londres, mil novecientos setenta y cuatro: rompieron una ventana a mazazos y se la llevaron. Pasaron diez semanas. ¿Dónde apareció? ¡En el patio de una iglesia! Un poco húmeda, pero sana. Y hoy cuelga en la misma casa de siempre. ¿Qué harías si te roban la guitarra?",
 ["SE ROBARON UNA","GUITARRA QUE","NO SUENA"],"Es La","robaron","¿¡NO SUENA!?",
 [(None,107),("Londres",114),("Donde",108)],[(None,"señala"),("robaron","susto"),("Es La","explica"),("mazazos","susto"),("Donde","explica"),("iglesia","festeja"),("Y hoy","explica"),("Que harias","señala")],
 [("Es La","Londres","LA GUITARRISTA,","DE VERMEER"),("Londres","Donde","ROBO EN LONDRES,","AÑO 1974"),("Donde","Que harias","EN EL PATIO DE","UNA IGLESIA")],
 ("Que harias","¿Qué harías si te","roban la guitarra?"),"der","fundido","notas","""
    k = P.fase(t, TT, ("r", "d"), 2.3)
    B = (70, 26, 26)
    P.tit(tp, w, ("NO SUENA, PERO VALE", "¡SE LA LLEVARON!", "¡ACÁ ESTÁ!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def cuadro(x, y, e, a, lleno=True):
        z = P.giro(x, y, e, a)
        tp.poly([z(-92, -106), z(92, -106), z(92, 106), z(-92, 106)], fill=(214, 160, 70), outline=B, w=5 * e)
        tp.poly([z(-82, -96), z(82, -96), z(82, 96), z(-82, 96)], fill=(170, 116, 40))
        tp.poly([z(-74, -88), z(74, -88), z(74, 88), z(-74, 88)], fill=(150, 140, 120) if lleno else (60, 40, 36), outline=B, w=3 * e)
        if not lleno:
            return z
        tp.poly([z(6, -80), z(60, -80), z(60, -36), z(6, -36)], fill=(190, 150, 80), outline=B, w=2 * e)
        tp.poly([z(11, -75), z(55, -75), z(55, -41), z(11, -41)], fill=(110, 150, 130))
        tp.poly([z(-70, 88), z(-62, 30), z(-44, 2), z(-22, -6), z(0, 2), z(20, 34), z(30, 88)], fill=(236, 190, 60), outline=B, w=4 * e)
        tp.poly([z(-46, 6), z(-22, -4), z(2, 6), z(-8, 18), z(-34, 18)], fill=(250, 246, 236), outline=B, w=3 * e)
        tp.circle(*z(-22, -36), 25 * e, fill=(244, 208, 176), outline=B, w=4 * e)
        tp.poly([z(-48, -34), z(-46, -56), z(-22, -66), z(2, -56), z(4, -34), z(-6, -48), z(-38, -48)], fill=(110, 66, 40), outline=B, w=3 * e)
        for d in (-1, 1):
            for j in range(3):
                tp.circle(*z(-22 + d * 27, -36 + j * 11), 6 * e, fill=(110, 66, 40), outline=B, w=2 * e)
            tp.circle(*z(-22 + d * 9, -36), 2.6 * e, fill=B)
        tp.arc(*z(-22, -30), 9 * e, 20, 160, 3 * e, (170, 60, 50))
        g = P.giro(*z(-26, 48), e, 64 + a)
        tp.poly([g(-5, -20), g(5, -20), g(5, -96), g(-5, -96)], fill=(80, 46, 30), outline=B, w=2 * e)
        tp.poly([g(-8, -94), g(8, -94), g(6, -114), g(-6, -114)], fill=(80, 46, 30), outline=B, w=2 * e)
        tp.poly(P.suave([g(0, 32), g(20, 24), g(22, 6), g(13, -7), g(15, -20), g(0, -28), g(-15, -20), g(-13, -7), g(-22, 6), g(-20, 24)]), fill=(224, 166, 96), outline=B, w=3 * e)
        tp.circle(*g(0, -4), 7 * e, fill=(80, 46, 30))
        for c in (-60, 12):
            tp.circle(*z(*((-56, 46) if c < 0 else (10, 42))), 7 * e, fill=(244, 208, 176), outline=B, w=2 * e)
        return z
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(120, 60, 56))
        for i in range(9):
            tp.line([(62 + i * 45, 82), (62 + i * 45, 330)], 4, (134, 72, 66))
        tp.rect(40, 330, 440, 360, fill=(90, 50, 40))
        cuadro(240, 214, 1.06, 1.2 * s)
        for x in (76, 404):
            tp.line([(x, 330), (x, 270)], 6, (214, 160, 70))
            tp.circle(x, 266, 9, fill=(240, 190, 90), outline=B, w=3)
        tp.line([(76, 280), (150, 302), (240, 308), (330, 302), (404, 280)], 7, (190, 40, 50))
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(34, 34, 62))
        tp.rect(58, 104, 250, 330, fill=(20, 24, 50), outline=(214, 200, 180), w=9)
        tp.circle(206, 146, 21, fill=(255, 244, 200))
        tp.line([(154, 104), (154, 330)], 7, (214, 200, 180))
        tp.line([(58, 216), (250, 216)], 7, (214, 200, 180))
        P0 = (110, 262)
        tp.poly([(P0[0] + r * math.cos(a), P0[1] + r * math.sin(a)) for r, a in [((44 if i % 2 else 25), i * math.pi / 7) for i in range(14)]], fill=(90, 120, 190), outline=WHITE, w=4)
        for i in range(6):
            u = (t * 0.7 + i / 6) % 1
            a = i * 1.05 + 0.3
            x, y = max(52, P0[0] + (30 + 62 * u) * math.cos(a)), min(346, P0[1] + (30 + 44 * u) * math.sin(a) + 26 * u * u)
            tp.poly([(x, y - 8), (x + 8, y + 5), (x - 7, y + 6)], fill=(190, 220, 244), outline=B, w=2)
        z = P.giro(196, 330, 1, -30 + 13 * math.sin(t * 6))
        tp.line([z(0, 0), z(0, -92)], 12, B)
        tp.line([z(0, 0), z(0, -92)], 6, (190, 130, 80))
        tp.poly([z(-30, -112), z(30, -112), z(30, -78), z(-30, -78)], fill=(150, 156, 172), outline=B, w=5)
        cuadro(350, 206, 0.76, -5 + 3 * s, False)
        tp.text(350, 206, "?", "arialblack", 84, (240, 190, 90))
        tp.text(350, 328, "23 / 2 / 1974", "arialblack", 21, (240, 214, 170))
    else:
        tp.rect(40, 82, 440, 360, fill=(170, 206, 226))
        tp.poly([(210, 300), (210, 160), (262, 160), (262, 300)], fill=(190, 180, 170), outline=B, w=5)
        tp.poly([(204, 162), (236, 96), (268, 162)], fill=(110, 90, 96), outline=B, w=5)
        tp.line([(236, 98), (236, 84)], 4, B)
        tp.rect(262, 214, 420, 300, fill=(204, 194, 182), outline=B, w=5)
        tp.poly([(254, 216), (290, 176), (404, 176), (430, 216)], fill=(110, 90, 96), outline=B, w=5)
        for x in (290, 334, 378):
            tp.poly([(x - 12, 286), (x - 12, 248), (x, 232), (x + 12, 248), (x + 12, 286)], fill=(80, 120, 170), outline=B, w=4)
        tp.circle(236, 194, 12, fill=(80, 120, 170), outline=B, w=4)
        tp.rect(40, 296, 440, 360, fill=(110, 170, 96))
        for x, y in ((392, 340), (70, 316)):
            tp.poly([(x - 20, y), (x - 20, y - 34), (x - 12, y - 46), (x + 12, y - 46), (x + 20, y - 34), (x + 20, y)], fill=(170, 172, 180), outline=B, w=4)
            tp.line([(x - 9, y - 26), (x + 9, y - 26)], 3, B)
        cuadro(306, 296, 0.52, -8)
        P.figura(tp, 140, 354, 1.0, (40, 54, 100), pelo=(120, 80, 50), brazos=(20, 78), codos=(24, 10), boca=0.9, falda=None, largo=False, pant=(30, 40, 80), borde=B)
        tp.poly([(114, 174), (118, 136), (140, 122), (162, 136), (166, 174)], fill=(40, 54, 100), outline=B, w=5)
        tp.rect(106, 170, 174, 180, fill=(30, 40, 80), outline=B, w=4)
        tp.circle(140, 152, 7, fill=(240, 200, 90), outline=B, w=2)
""",size=70,sfx="buzz",tit="Se robaron una guitarra… que no suena 🖼️🎸",alts=("La guitarra que apareció en el patio de una iglesia","A mazazos se llevaron un Vermeer"),
 desc="En la noche del 23 de febrero de 1974 robaron «La guitarrista», de Johannes Vermeer, de Kenwood House, en Londres: rompieron una ventana con una maza. La policía la recuperó el 7 de mayo en el patio de la iglesia de San Bartolomé el Grande, con algo de humedad pero sin daños. Hoy se puede ver en la misma casa.",q="¿Qué harías si te roban la guitarra?",tags="#vermeer #arte #guitarra #londres #curiosidadesdeguitarra",tt={"r":"Londres","d":"Dónde aparec"})

v(668,"Cinco notas cada cinco minutos","cian","pop",
 "¡Estas cinco notas suenan en algún lugar cada cinco minutos! Eso calcula Intel, la de los procesadores. En mil novecientos noventa y cuatro le pidieron un sonido a Walter Werzowa, un músico austríaco. ¡Y tenía que durar tres segundos! ¿De dónde lo sacó? Leyó el eslogan, y las sílabas le cantaron solas la melodía. ¿Lo podés tararear?",
 ["CINCO NOTAS","CADA CINCO","MINUTOS"],"Eso calcula","cinco minutos","¿¡CADA CUÁNTO!?",
 [(None,99),("En mil nov",87),("De donde",111)],[(None,"señala"),("cinco minutos","susto"),("Eso calcula","explica"),("En mil nov","explica"),("tres segundos","susto"),("De donde","explica"),("melodia","festeja"),("Lo podes","señala")],
 [("Eso calcula","En mil nov","EL SONIDO","DE INTEL"),("En mil nov","De donde","WERZOWA, 1994:","3 SEGUNDOS"),("De donde","Lo podes","LAS SÍLABAS","HICIERON LA MÚSICA")],
 ("Lo podes","¿Lo podés","tararear?"),"izq","persiana","luces","""
    k = P.fase(t, TT, ("s", "e"), 2.3)
    B = (10, 34, 56)
    P.tit(tp, w, ("¡TAN, TAN-TAN-TAN-TAN!", "¡CORTITO!", "SALIÓ DEL ESLOGAN")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(16, 30, 64))
        for i in range(12):
            tp.circle(46 + (i * 83) % 392, 94 + (i * 47) % 256, 2, fill=WHITE)
        x, y = 158, 226
        for i in range(3):
            u = (t * 0.7 + i / 3) % 1
            tp.circle(x, y, 82 + 38 * u, outline=(90, 220, 255), w=5 * (1 - u) + 1)
        tp.circle(x, y, 80, fill=(60, 140, 220), outline=B, w=5)
        o = 8 * math.sin(t * 0.8)
        for P0 in (((-54, -30), (-30, -56), (0, -50), (-8, -26), (-26, -14), (-20, 6), (-40, 4)), ((-14, 10), (8, 8), (18, 26), (4, 56), (-8, 46)), ((26, -46), (52, -30), (60, -4), (44, 10), (34, -8), (22, -20))):
            tp.poly([(x + a + o, y + b) for a, b in P0], fill=(90, 190, 110), outline=B, w=3)
        h = int(t * 2.4) % 6
        for i in range(5):
            xx = 280 + i * 35
            yy = 210 - (0, 0, 24, 0, 36)[i]
            P.nota(tp, xx, yy + (0 if i != h else -8), 0.8, (255, 206, 90) if i == h else (90, 220, 255))
        tp.rect(276, 268, 432, 322, fill=(230, 246, 255), outline=B, w=4, r=10)
        tp.text(354, 295, "CADA 5 MIN", "arialblack", 20, (20, 80, 160))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(230, 240, 250))
        P.figura(tp, 124, 354, 1.08, (50, 60, 80), pelo=(90, 60, 40), brazos=(30, 62), codos=(50, 40), boca=0.3, falda=None, largo=False, pant=(60, 70, 110), lentes=True, borde=B)
        tp.rect(170, 292, 430, 316, fill=(40, 50, 70), outline=B, w=4, r=5)
        P.teclado(tp, 178, 266, 422, 294, 14, [int(t * 6) % 14], (90, 220, 255), B)
        for x in (196, 404):
            tp.line([(x, 316), (x, 356)], 8, B)
        r_ = P.tramo(t, TT, "s", 1.6, 2.6)
        n = min(3.0, 3.6 * r_)
        x, y = 304, 176
        tp.rect(x - 11, y - 82, x + 11, y - 62, fill=B)
        tp.circle(x, y, 66, fill=WHITE, outline=B, w=7)
        a = 2 * math.pi * n / 3
        tp.poly([(x, y)] + [(x + 56 * math.sin(a * j / 24), y - 56 * math.cos(a * j / 24)) for j in range(25)], fill=(255, 206, 90))
        tp.text(x, y, ("%.1f" % n).replace(".", ","), "arialblack", 40, B)
        if n >= 3:
            tp.text(400, 114, "¡LISTO!", "arialblack", 18, (220, 60, 50))
    else:
        tp.rect(34, 82, 446, 360, fill=(20, 60, 100))
        h = int(t * 2.6) % 5
        S = ("IN", "TEL", "IN", "SIDE")
        Y = (222, 176, 222, 150)
        tp.line([(84 + i * 104, Y[i] - 34) for i in range(4)], 4, (90, 150, 200))
        for i in range(4):
            x, y = 84 + i * 104, Y[i]
            on = i == h
            e = 1.1 if on else 1.0
            tp.rect(x - 44 * e, y - 27 * e, x + 44 * e, y + 27 * e, fill=(255, 206, 90) if on else (230, 246, 255), outline=B, w=5, r=10)
            tp.text(x, y, S[i], "arialblack", 29 * e, B)
            P.nota(tp, x - 4, y + 70, 0.95 if on else 0.75, (255, 206, 90) if on else (90, 220, 255))
        for i in range(5):
            tp.line([(48, 300 + i * 11), (432, 300 + i * 11)], 2, (120, 180, 220))
        for i in range(4):
            x = 84 + i * 104
            y = 338 - (0, 22, 0, 33)[i]
            tp.ellipse(x - 10, y - 7, x + 10, y + 7, fill=(255, 206, 90) if i == h else WHITE)
""",size=78,sfx="chime",tit="¿Reconocés estas 5 notas? Suenan cada 5 minutos 💻🎶",alts=("3 segundos que escuchó todo el planeta","Las sílabas le dictaron la melodía"),
 desc="El sonido de Intel lo compuso en 1994 el austríaco Walter Werzowa: cinco notas en tres segundos. Contó que la melodía le salió del ritmo del eslogan «Intel Inside». La empresa calcula que suena en algún lugar del mundo cada cinco minutos, y él la fue actualizando cada dos o tres años.",q="¿Lo podés tararear?",tags="#intel #jingle #sonido #90s #curiosidadesdeguitarra",tt={"s":"Y tenía que","e":"De dónde lo"})

v(669,"El instrumento que se llama gansito","verde","folk",
 "¡Este instrumento se llama gansito! Eso quiere decir ocarina en el dialecto de Bolonia. Cuentan que la creó Giuseppe Donati en mil ochocientos cincuenta y tres: tenía diecisiete años y hacía ladrillos. ¡Y la hizo de barro! ¿Cómo suena? Soplás, y tapás los agujeritos. Un siglo y medio después, un videojuego la hizo famosa: Zelda. ¿La jugaste?",
 ["ESTE","INSTRUMENTO ES","UN GANSITO"],"Eso quiere","gansito","¿¡GANSITO!?",
 [(None,110),("Cuentan",98),("Un siglo",99)],[(None,"señala"),("gansito","susto"),("Eso quiere","explica"),("Cuentan","explica"),("de barro","festeja"),("Soplas","explica"),("Un siglo","festeja"),("La jugaste","señala")],
 [("Eso quiere","Cuentan","OCARINA =","GANSITO"),("Cuentan","Un siglo","DONATI, 17 AÑOS,","AÑO 1853"),("Un siglo","La jugaste","1998: SALTÓ","AL VIDEOJUEGO")],
 ("La jugaste","¿La","jugaste?"),"der","circulo","hojas","""
    k = P.fase(t, TT, ("d", "z"), 2.3)
    B = (24, 60, 44)
    P.tit(tp, w, ("¡CUAC, CUAC!", "¡DE LADRILLOS A ESTO!", "¡SUBIÓ DE NIVEL!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def oca(x, y, e, a, c):
        z = P.giro(x, y, e, a)
        tp.poly([z(-22, -28), z(-30, -64), z(-8, -68), z(2, -32)], fill=c, outline=B, w=5 * e)
        tp.poly(P.suave([z(-84, 4), z(-50, -28), z(0, -36), z(54, -24), z(96, 6), z(54, 28), z(0, 36), z(-54, 28)]), fill=c, outline=B, w=6 * e)
        h = int(t * 3) % 6
        for i, (a_, b_) in enumerate(((-46, -8), (-20, -14), (26, -12), (50, -6), (-32, 12), (38, 12))):
            tp.circle(*z(a_, b_), 6.6 * e, fill=(255, 226, 120) if i == h else (70, 40, 30), outline=B, w=2 * e)
        return z
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(190, 230, 246))
        tp.rect(28, 316, 452, 360, fill=(120, 190, 100))
        x, y = 128, 262 + 3 * s
        for d in (-12, 14):
            tp.line([(x + d, y + 38), (x + d, y + 66)], 7, (240, 150, 50))
            tp.line([(x + d - 12, y + 67), (x + d + 8, y + 67)], 6, (240, 150, 50))
        tp.poly(P.suave([(x - 74, y - 20), (x - 44, y - 14), (x, y - 32), (x + 46, y - 16), (x + 56, y + 14), (x + 24, y + 42), (x - 26, y + 40), (x - 60, y + 14)]), fill=WHITE, outline=B, w=6)
        tp.line([(x + 38, y - 4), (x + 50, y - 60), (x + 42, y - 98)], 35, B)
        tp.line([(x + 38, y - 4), (x + 50, y - 60), (x + 42, y - 98)], 24, WHITE)
        tp.circle(x + 44, y - 108, 23, fill=WHITE, outline=B, w=5)
        tp.poly([(x + 62, y - 118), (x + 96, y - 108 + 3 * s), (x + 62, y - 98)], fill=(240, 150, 50), outline=B, w=4)
        tp.circle(x + 50, y - 113, 4, fill=B)
        tp.poly([(x - 34, y - 6), (x + 12, y - 10), (x + 26, y + 10), (x - 8, y + 22)], fill=(230, 236, 244), outline=B, w=4)
        tp.text(238, 236, "=", "arialblack", 48, (220, 80, 40))
        oca(352, 240, 0.86, 0, (206, 120, 80))
        P.notas(tp, t, 300, 420, 124, 180, 3, (220, 80, 40), 0.9)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 222, 180))
        tp.rect(28, 330, 452, 360, fill=(200, 150, 100))
        tp.poly([(320, 330), (320, 210), (334, 170), (370, 146), (406, 170), (420, 210), (420, 330)], fill=(190, 90, 70), outline=B, w=6)
        for i in range(5):
            for j in range(3):
                xx = 330 + j * 32 + (i % 2) * 12
                if xx < 404:
                    tp.rect(xx, 212 + i * 23, min(416, xx + 24), 228 + i * 23, fill=(214, 112, 86))
        f = 8 * math.sin(t * 9)
        tp.poly([(342, 330), (342, 280), (370, 256), (398, 280), (398, 330)], fill=(60, 30, 30), outline=B, w=5)
        tp.poly([(350, 328), (356, 294 - f), (368, 306), (376, 280 + f), (390, 328)], fill=(255, 170, 50))
        for i, (x, y) in enumerate(((44, 306), (92, 306), (68, 282))):
            tp.rect(x, y, x + 44, y + 22, fill=(206, 100, 74), outline=B, w=4)
        P.figura(tp, 200, 354, 1.0, (240, 236, 224), pelo=(80, 50, 36), brazos=(40, 74), codos=(96, 86), boca=0.8, falda=None, largo=False, pant=(110, 80, 60), faja=(200, 60, 50), borde=B)
        oca(206, 236, 0.5, 6 * s, (206, 120, 80))
        tp.text(94, 128, "1853", "arialblack", 35, (200, 60, 40))
    else:
        tp.rect(28, 82, 452, 360, fill=(70, 60, 110))
        tp.rect(56, 94, 334, 286, fill=(40, 40, 52), outline=B, w=6, r=14)
        tp.rect(72, 108, 318, 270, fill=(130, 210, 160))
        tp.poly([(72, 236), (130, 210), (200, 230), (260, 206), (318, 226), (318, 270), (72, 270)], fill=(70, 150, 90))
        oca(196, 180 + 5 * s, 0.86, 0, (90, 150, 230))
        P.notas(tp, t, 88, 300, 146, 200, 4, (255, 240, 150), 0.7)
        tp.line([(270, 300), (300, 330), (340, 322)], 5, B)
        z = P.giro(376, 310, 1, -8)
        tp.poly(P.suave([z(-56, -20), z(0, -26), z(56, -20), z(66, 22), z(44, 30), z(22, 10), z(-22, 10), z(-44, 30), z(-66, 22)]), fill=(214, 218, 228), outline=B, w=5)
        tp.line([z(-46, -4), z(-24, -4)], 9, B)
        tp.line([z(-35, -15), z(-35, 7)], 9, B)
        h = int(t * 4) % 4
        for i, (a, b, c) in enumerate(((36, -14, (255, 206, 70)), (48, -3, (230, 70, 60)), (36, 7, (90, 190, 110)), (24, -3, (90, 140, 230)))):
            tp.circle(*z(a, b), 7 if i == h else 5.4, fill=c, outline=B, w=2)
        tp.text(392, 130, "1998", "arialblack", 29, (255, 226, 120))
""",size=72,sfx="magia",tit="Este instrumento se llama «gansito» 🪿🎶",alts=("De una fábrica de ladrillos a Zelda","El instrumento de barro que se hizo videojuego"),
 desc="«Ocarina» viene del dialecto boloñés y quiere decir gansito, por la forma. La tradición dice que Giuseppe Donati creó la versión moderna en Budrio, Italia, en 1853, a los 17 años, cuando trabajaba haciendo ladrillos. En 1998 el videojuego «The Legend of Zelda: Ocarina of Time» la volvió famosa en todo el mundo. Hay flautas de barro parecidas mucho más antiguas en América y Asia.",q="¿La jugaste?",tags="#ocarina #zelda #instrumentos #italia #curiosidadesdeguitarra",tt={"d":"Cuentan que","z":"Un siglo"})

v(670,"El instrumento que nació en la guerra","violeta","lofi",
 "¡Este instrumento nació de los ruidos de la guerra! Maurice Martenot era chelista, y en la Primera Guerra fue operador de radio. Los aparatos chillaban, ¡y esos chillidos tenían notas! En mil novecientos veintiocho presentó las ondas Martenot: se tocan moviendo un anillo sobre un hilo. ¿Quién las usa hoy? El guitarrista de Radiohead. ¿Te suena a fantasma?",
 ["NACIÓ DE LOS","RUIDOS DE","LA GUERRA"],"Maurice","ruidos","¿¡DE LA GUERRA!?",
 [(None,148),("En mil nov",87),("Quien las",89)],[(None,"señala"),("ruidos","susto"),("Maurice","explica"),("Los aparatos","susto"),("En mil nov","explica"),("un anillo","explica"),("Radiohead","festeja"),("Te suena","señala")],
 [("Maurice","En mil nov","MARTENOT: CHELO","Y RADIO"),("En mil nov","Quien las","ONDAS MARTENOT,","AÑO 1928"),("Quien las","Te suena","LAS USA JONNY","GREENWOOD")],
 ("Te suena","¿Te suena","a fantasma?"),"izq","fundido","notas","""
    k = P.fase(t, TT, ("a", "r"), 2.3)
    B = (30, 16, 56)
    P.tit(tp, w, ("¡PIIII-UUUU!", "UN ANILLO, UN HILO", "¡UUUUH!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(110, 100, 90))
        tp.rect(34, 326, 446, 360, fill=(80, 66, 54))
        P.figura(tp, 128, 352, 1.06, (110, 120, 80), pelo=(70, 46, 34), brazos=(24, 72), codos=(20, 14), boca=-0.2, falda=None, largo=False, pant=(90, 100, 70), borde=B)
        tp.arc(128, 176, 36, 180, 360, 8, B)
        for d in (-1, 1):
            tp.ellipse(128 + d * 35 - 10, 170, 128 + d * 35 + 10, 200, fill=(60, 50, 60), outline=B, w=4)
        tp.rect(222, 224, 426, 336, fill=(130, 90, 60), outline=B, w=6, r=6)
        for i in range(3):
            a = t * (1 + i) + i
            x, y = 258 + i * 48, 306
            tp.circle(x, y, 15, fill=(60, 46, 40), outline=B, w=3)
            tp.line([(x, y), (x + 13 * math.cos(a), y + 13 * math.sin(a))], 4, (255, 226, 150))
        tp.rect(238, 238, 376, 280, fill=(30, 50, 40), outline=B, w=4)
        tp.line([(242 + i * 4.3, 259 + 15 * math.sin(i * (0.35 + 0.25 * math.sin(t * 1.5)) + t * 9)) for i in range(31)], 4, (130, 255, 160))
        for i in range(2):
            tp.rect(388 + i * 18, 238, 400 + i * 18, 278, fill=(255, 200, 110), outline=B, w=3, r=5)
        tp.line([(400, 224), (412, 120)], 5, B)
        P.notas(tp, t, 210, 390, 126, 200, 5, (220, 140, 255), 0.95)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(240, 226, 206))
        u = 0.5 + 0.5 * math.sin(t * 1.5)
        x = 100 + 280 * u
        P.onda(tp, 60, 420, 134, 27, t, (150, 50, 160), 6, 0.03 + 0.09 * u, 0)
        tp.rect(48, 256, 432, 346, fill=(140, 90, 60), outline=B, w=6, r=6)
        P.teclado(tp, 60, 270, 420, 340, 15, [int(15 * (x - 60) / 360)], (220, 140, 255), B)
        for d in (56, 424):
            tp.circle(d, 236, 9, fill=(214, 190, 120), outline=B, w=3)
        tp.line([(56, 236), (424, 236)], 4, B)
        tp.line([(x + 40, 198 - 26), (x + 8, 220)], 33, B)
        tp.line([(x + 40, 198 - 26), (x + 8, 220)], 24, (244, 206, 170))
        tp.line([(x + 8, 220), (x, 246)], 27, B)
        tp.line([(x + 8, 220), (x, 246)], 18, (244, 206, 170))
        tp.circle(x + 3, 236, 15, outline=(255, 200, 70), w=8)
        tp.circle(x + 3, 236, 19, outline=B, w=2)
    else:
        tp.rect(34, 82, 446, 360, fill=(40, 26, 74))
        for x, c in ((110, (90, 60, 160)), (380, (160, 60, 130))):
            tp.poly([(x - 14, 82), (x + 14, 82), (x + 66, 330), (x - 66, 330)], fill=(56, 38, 100) if x < 200 else (66, 36, 92))
        tp.rect(34, 330, 446, 360, fill=(24, 16, 44))
        P.figura(tp, 172, 354, 1.08, (60, 60, 76), pelo=(30, 24, 30), brazos=(26, 60), codos=(30, 24), boca=0.0, falda=None, largo=False, pant=(50, 50, 80), borde=(14, 8, 26))
        y = 354 - 176 * 1.08
        tp.poly([(138, y + 12), (142, y - 24), (172, y - 36), (204, y - 22), (208, y + 16), (194, y + 2), (182, y + 22), (168, y + 4), (156, y + 24), (148, y + 6)], fill=(30, 24, 30), outline=(14, 8, 26), w=4)
        tp.rect(214, 258, 420, 286, fill=(140, 90, 60), outline=(14, 8, 26), w=5, r=4)
        P.teclado(tp, 222, 240, 412, 260, 12, [int(6 + 5 * s)], (220, 140, 255), (14, 8, 26))
        for x in (232, 404):
            tp.line([(x, 286), (x, 354)], 8, (14, 8, 26))
        for i, (x, y0, e) in enumerate(((330, 166, 1.0), (92, 150, 0.62))):
            y = y0 + 8 * math.sin(t * 2 + i * 2)
            P0 = [(x + 40 * e * math.cos(math.pi + j * math.pi / 14), y - 6 * e + 46 * e * math.sin(math.pi + j * math.pi / 14)) for j in range(15)]
            P0 += [(x + (40 - j * 13.3) * e, y + (54 + (12 if j % 2 else 0) + 4 * math.sin(t * 5 + j)) * e) for j in range(7)]
            tp.poly(P0, fill=(236, 230, 252), outline=(14, 8, 26), w=5 * e)
            for d in (-1, 1):
                tp.ellipse(x + d * 14 * e - 5 * e, y - 14 * e, x + d * 14 * e + 5 * e, y + 2 * e, fill=(40, 26, 74))
            tp.ellipse(x - 8 * e, y + 10 * e, x + 8 * e, y + (24 + 4 * s) * e, fill=(40, 26, 74))
""",size=78,sfx="magia",tit="Nació de los ruidos de la guerra y suena a fantasma 👻🎶",alts=("El anillo que hace llorar a una máquina","De las trincheras a Radiohead"),
 desc="El chelista Maurice Martenot fue telegrafista en la Primera Guerra Mundial y le llamaron la atención los tonos que salían de los equipos de radio. En 1928 presentó en París las ondas Martenot, que se tocan con un teclado o deslizando un anillo unido a un hilo. Jonny Greenwood, de Radiohead, es uno de sus grandes difusores.",q="¿Te suena a fantasma?",tags="#ondasmartenot #radiohead #sintetizador #historia #curiosidadesdeguitarra",tt={"a":"En mil novecientos v","r":"Quién las"})

v(671,"Castañuelas: macho y hembra","rojo","milonga",
 "¡Las castañuelas vienen en pareja: macho y hembra! El macho es más grave, va en la mano izquierda y marca el ritmo. La hembra es más aguda, va en la derecha, y hace el repiqueteo. ¿Y el nombre? Viene de castaña, ¡porque se parecen! Y cuentan que los fenicios ya las tocaban hace tres mil años. ¿Probaste alguna vez?",
 ["CASTAÑUELAS:","HAY MACHO","Y HEMBRA"],"El macho","pareja","¿¡MACHO Y HEMBRA!?",
 [(None,156),("Y el nombre",85),("Y cuentan",163)],[(None,"señala"),("pareja","susto"),("El macho","explica"),("La hembra","explica"),("Y el nombre","susto"),("se parecen","festeja"),("Y cuentan","explica"),("Probaste","señala")],
 [("El macho","Y el nombre","GRAVE: IZQUIERDA","AGUDA: DERECHA"),("Y el nombre","Y cuentan","VIENE DE","CASTAÑA"),("Y cuentan","Probaste","¿DE LOS FENICIOS?","3000 AÑOS")],
 ("Probaste","¿Probaste","alguna vez?"),"izq","circulo","hojas","""
    k = P.fase(t, TT, ("n", "f"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("ÉL Y ELLA", "¡SE PARECEN!", "¡TACA-TACA A BORDO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def cast(x, y, e, ab, c, c2, cara=0):
        for d in (-1, 1):
            z = P.giro(x, y, e, d * ab)
            P0 = P.suave([z(d * 6, -58), z(d * 30, -44), z(d * 38, -8), z(d * 34, 30), z(d * 18, 54), z(d * 3, 44), z(d * 3, -40)])
            tp.poly(P0, fill=c if d < 0 else c2, outline=B, w=5 * e)
        tp.line([(x - 13 * e, y - 54 * e), (x, y - 70 * e), (x + 13 * e, y - 54 * e)], 7 * e, (200, 40, 50))
        tp.circle(x, y - 72 * e, 7 * e, fill=(255, 206, 70), outline=B, w=3 * e)
        if cara:
            for d in (-1, 1):
                q = P.giro(x, y, e, d * ab)(d * 18, -10)
                tp.circle(*q, 5.4 * e, fill=WHITE, outline=B, w=2 * e)
                tp.circle(q[0], q[1] + 1, 2.4 * e, fill=B)
                if cara == 2:
                    for j in (-1, 0, 1):
                        tp.line([(q[0] + j * 4 * e, q[1] - 6 * e), (q[0] + j * 7 * e, q[1] - 12 * e)], 2.4 * e, B)
            if cara == 1:
                q = (x, y + 14 * e)
                for d in (-1, 1):
                    tp.poly([(q[0], q[1]), (q[0] + d * 12 * e, q[1] - 6 * e), (q[0] + d * 26 * e, q[1] + 2 * e), (q[0] + d * 12 * e, q[1] + 5 * e)], fill=B)
            else:
                tp.ellipse(x - 9 * e, y + 12 * e, x + 9 * e, y + 22 * e, fill=(230, 60, 80), outline=B, w=2 * e)
    if k == 0:
        for i, (x0, c) in enumerate(((44, (180, 210, 236)), (245, (255, 206, 206)))):
            tp.rect(x0, 82, x0 + 201, 360, fill=c)
        a1 = 9 * max(0, math.sin(t * 6)) + 2
        a2 = 9 * max(0, math.sin(t * 22)) + 2
        cast(144, 224, 1.12, a1, (120, 70, 44), (140, 84, 54), 1)
        cast(346, 220, 0.94, a2, (196, 110, 70), (212, 128, 84), 2)
        tp.text(144, 316, "GRAVE", "arialblack", 27, (40, 80, 150))
        tp.text(144, 344, "IZQUIERDA", "arialblack", 18, B)
        tp.text(346, 316, "AGUDA", "arialblack", 27, (200, 40, 90))
        tp.text(346, 344, "DERECHA", "arialblack", 18, B)
        tp.line([(245, 82), (245, 360)], 5, WHITE)
        if a1 < 3:
            tp.text(144, 112, "¡TAC!", "arialblack", 25, (40, 80, 150))
        tp.text(346, 112, "TIRIRÍ", "arialblack", 21 + 2 * s, (200, 40, 90))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(255, 226, 180))
        for i in range(6):
            u = (t * 0.25 + i / 6) % 1
            x, y = 70 + i * 68 + 14 * math.sin(t * 2 + i), 92 + 230 * u
            z = P.giro(x, y, 1, 40 * math.sin(t * 2 + i))
            tp.poly([z(0, -12), z(9, 0), z(0, 12), z(-9, 0)], fill=((230, 140, 50), (210, 90, 40))[i % 2])
        x, y = 134, 226 + 3 * s
        tp.poly(P.suave([(x, y - 66), (x + 34, y - 44), (x + 58, y - 4), (x + 48, y + 38), (x, y + 50), (x - 48, y + 38), (x - 58, y - 4), (x - 34, y - 44)]), fill=(130, 66, 36), outline=B, w=6)
        tp.poly(P.suave([(x - 46, y + 30), (x, y + 18), (x + 46, y + 30), (x + 30, y + 46), (x, y + 50), (x - 30, y + 46)]), fill=(220, 180, 130), outline=B, w=4)
        tp.poly([(x - 34, y - 6), (x - 22, y - 34), (x - 15, y - 32), (x - 26, y - 2)], fill=(190, 120, 80))
        tp.text(240, 226, "=", "arialblack", 48, (200, 40, 50))
        cast(346, 228, 1.1, 3 + 6 * max(0, math.sin(t * 9)), (120, 70, 44), (140, 84, 54))
        tp.text(134, 322, "CASTAÑA", "arialblack", 24, B)
        tp.text(346, 322, "CASTAÑUELA", "arialblack", 22, B)
    else:
        tp.rect(44, 82, 446, 360, fill=(160, 214, 236))
        tp.circle(396, 122, 24, fill=(255, 226, 120))
        o = 5 * math.sin(t * 1.6)
        for i in range(2):
            y0 = 300 + i * 26
            tp.poly([(44, 360)] + [(44 + j * 13.4, y0 + 6 * math.sin(j * 0.8 + t * 2 + i * 1.6)) for j in range(31)] + [(446, 360)], fill=((60, 130, 190), (40, 104, 166))[i]) if i == 0 else None
        z = P.giro(244, 270 + o, 1, 2 * math.sin(t * 1.3))
        tp.line([z(0, 20), z(0, -170)], 11, B)
        tp.poly([z(-78, -156), z(78, -156), z(86, -64), z(0, -52), z(-86, -64)], fill=(140, 50, 140), outline=B, w=5)
        for d in (-52, 0, 52):
            tp.poly([z(d - 11, -155), z(d + 11, -155), z(d + 12, -58), z(d - 12, -58)], fill=(240, 220, 200))
        tp.poly([z(-150, -20), z(-128, 34), z(120, 34), z(156, -36), z(132, -2), z(-126, -2)], fill=(160, 96, 56), outline=B, w=6)
        tp.circle(*z(136, 6), 8, fill=WHITE, outline=B, w=3)
        tp.circle(*z(137, 6), 3.4, fill=B)
        for i, d in enumerate((-92, -30, 36, 92)):
            x, y = z(d, -20)
            y -= 4 * abs(math.sin(t * 6 + i))
            for q in (-1, 1):
                tp.line([(x + q * 9, y + 14), (x + q * 21, y - 12)], 9, B)
                tp.line([(x + q * 9, y + 14), (x + q * 21, y - 12)], 5, (200, 146, 106))
                g = 4 + 5 * abs(math.sin(t * 12 + i))
                for r in (-1, 1):
                    zz = P.giro(x + q * 22, y - 22, 1, r * g)
                    tp.poly([zz(r, -9), zz(r * 9, -5), zz(r * 9, 7), zz(r, 10)], fill=(120, 70, 44), outline=B, w=2)
            tp.circle(x, y - 2, 14, fill=(200, 146, 106), outline=B, w=3)
            tp.poly([(x - 13, y + 1), (x + 13, y + 1), (x + 9, y + 14), (x, y + 18), (x - 9, y + 14)], fill=(40, 30, 30))
            tp.ellipse(x - 4, y + 4, x + 4, y + 10, fill=(200, 60, 60))
        tp.poly([(44, 360)] + [(44 + j * 13.4, 318 + 6 * math.sin(j * 0.8 + t * 2.4 + 1.6)) for j in range(31)] + [(446, 360)], fill=(40, 104, 166))
""",size=76,sfx="chime",tit="Las castañuelas son macho y hembra 💃🌰",alts=("Una marca, la otra repiquetea","Se llaman así por una castaña"),
 desc="En cada par de castañuelas, la más grave se llama macho y suele ir en la mano izquierda; la más aguda es la hembra y va en la derecha. El nombre es un diminutivo de «castaña», por el parecido. La tradición les atribuye el invento a los fenicios, hace unos 3000 años, aunque hay instrumentos parecidos en el antiguo Egipto.",q="¿Probaste alguna vez?",tags="#castañuelas #flamenco #percusion #españa #curiosidadesdeguitarra",tt={"n":"Y el nombre","f":"Y cuentan que"})

v(672,"El grito que vendió un millón","naranja","bossa",
 "¡El grito de un vendedor de maní vendió un millón de discos! La Habana, hacia mil novecientos veintiocho: los maniseros cantaban por la calle para vender cucuruchos, y Moisés Simons hizo de eso una canción. En mil novecientos treinta, Don Azpiazú la grabó en Nueva York, ¡y explotó! El mundo entero bailó El manisero. ¿Qué vendedor cantaba en tu barrio?",
 ["UN GRITO","DE ¡MANÍ!","VENDIÓ MILLONES"],"La Habana","un millon","¿¡CON MANÍ!?",
 [(None,98),("y Moises",102),("En mil novecientos tre",89)],[(None,"señala"),("un millon","susto"),("La Habana","explica"),("y Moises","explica"),("En mil novecientos tre","explica"),("exploto","festeja"),("El mundo","festeja"),("Que vendedor","señala")],
 [("La Habana","y Moises","LOS PREGONES","DE LA HABANA"),("y Moises","En mil novecientos tre","MOISÉS SIMONS","LO HIZO CANCIÓN"),("En mil novecientos tre","Que vendedor","NUEVA YORK, 1930:","¡EXPLOTÓ!")],
 ("Que vendedor","¿Qué vendedor cantaba","en tu barrio?"),"der","barrido","notas","""
    k = P.fase(t, TT, ("m", "g"), 2.3)
    B = (64, 36, 24)
    P.tit(tp, w, ("¡MANÍ, MANÍ!", "DE LA CALLE AL PAPEL", "¡UN MILLÓN!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def cucu(x, y, e, a=0):
        z = P.giro(x, y, e, a)
        for i, (p_, q_) in enumerate(((-9, -24), (3, -28), (12, -22), (-2, -20))):
            tp.ellipse(*z(p_ - 7, q_ - 5), *z(p_ + 7, q_ + 5), fill=(224, 170, 100), outline=B, w=2 * e) if abs(a) < 1 else tp.circle(*z(p_, q_), 6 * e, fill=(224, 170, 100), outline=B, w=2 * e)
        tp.poly([z(-19, -20), z(19, -20), z(0, 28)], fill=WHITE, outline=B, w=4 * e)
        tp.line([z(-11, -10), z(8, 6)], 3 * e, (230, 110, 60))
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 180))
        for i, (x0, c) in enumerate(((28, (240, 150, 130)), (134, (150, 206, 190)), (240, (250, 206, 110)), (346, (170, 180, 226)))):
            tp.rect(x0, 98 + (i % 2) * 14, x0 + 106, 318, fill=c)
            for j in range(2):
                tp.rect(x0 + 20 + j * 42, 122 + (i % 2) * 14, x0 + 44 + j * 42, 162 + (i % 2) * 14, fill=(250, 246, 236), outline=B, w=3, r=8)
        tp.rect(28, 318, 452, 360, fill=(190, 160, 130))
        P.figura(tp, 178, 354, 1.08, WHITE, pelo=(40, 30, 30), piel=(150, 98, 70), brazos=(152, 62), codos=(40, 40), boca=1.0, falda=None, largo=False, pant=(240, 236, 226), sombrero=(236, 206, 140), faja=(220, 60, 50), borde=B)
        tp.rect(232, 250, 336, 284, fill=(200, 140, 80), outline=B, w=5, r=5)
        for i in range(3):
            cucu(252 + i * 32, 236 + 2 * math.sin(t * 5 + i), 0.86)
        cucu(110, 134, 0.8)
        for i in range(3):
            u = (t * 0.8 + i / 3) % 1
            P.nota(tp, 236 + 130 * u + i * 12, 178 - 50 * u, 0.7 + 0.4 * u, (220, 60, 50))
        tp.text(392, 226 + 4 * s, "¡MANÍ!", "arialblack", 25, (190, 50, 40))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(240, 214, 180))
        tp.rect(28, 326, 452, 360, fill=(190, 130, 90))
        P.figura(tp, 124, 354, 1.06, (240, 236, 224), pelo=(50, 36, 30), brazos=(30, 60), codos=(60, 30), boca=0.7, falda=None, largo=False, pant=(80, 60, 60), faja=None, borde=B)
        tp.ellipse(176, 266, 436, 296, fill=(160, 100, 60), outline=B, w=5)
        tp.line([(306, 294), (306, 356)], 14, B)
        z = P.giro(310, 218, 1, -5)
        tp.poly([z(-74, -72), z(74, -72), z(74, 54), z(-74, 54)], fill=WHITE, outline=B, w=5)
        r_ = min(1, P.tramo(t, TT, "m", 2.2, 2.8) * 1.2)
        for j in range(2):
            for i in range(5):
                tp.line([z(-62, -52 + j * 54 + i * 8), z(62, -52 + j * 54 + i * 8)], 1.8, (150, 130, 120))
        for i in range(10):
            if i < r_ * 10:
                q = z(-50 + (i % 5) * 25, -44 + (i // 5) * 54 + ((i * 7) % 5) * 6)
                tp.ellipse(q[0] - 7, q[1] - 5, q[0] + 7, q[1] + 5, fill=B)
                tp.line([(q[0] + 6, q[1]), (q[0] + 6, q[1] - 22)], 3, B)
        tp.line([z(30, 40), z(66, -8 + 6 * s)], 7, B)
        tp.rect(398, 236, 424, 268, fill=WHITE, outline=B, w=4, r=5)
        tp.arc(426, 252, 9, -90, 90, 4, B)
        for i in range(2):
            tp.line([(406 + i * 10 + 3 * math.sin(t * 4 + i + j * 0.6), 226 - j * 6) for j in range(5)], 3, (200, 180, 160))
        cucu(208, 254, 0.9)
    else:
        tp.rect(28, 82, 452, 360, fill=(50, 40, 90))
        for i, (x, h) in enumerate(((34, 120), (84, 170), (140, 100), (300, 110), (352, 190), (404, 140))):
            tp.rect(x, 360 - h, x + 46, 360, fill=(80, 66, 130))
            if h > 160:
                tp.poly([(x + 6, 360 - h), (x + 23, 330 - h), (x + 40, 360 - h)], fill=(80, 66, 130))
                tp.line([(x + 23, 332 - h), (x + 23, 314 - h)], 4, (80, 66, 130))
            for a in range(int(h / 24)):
                for b in range(3):
                    if (a * 3 + b + i) % 4:
                        tp.rect(x + 7 + b * 12, 368 - h + a * 24, x + 14 + b * 12, 380 - h + a * 24, fill=(255, 220, 120))
        P.rayos(tp, 240, 200, 92, 114, 14, (255, 206, 90), t)
        P.disco(tp, 240, 200, 84, (220, 70, 50), t, 0.7)
        n = int(1000000 * min(1, P.tramo(t, TT, "g", 2.2, 2.8) * 1.25))
        tp.rect(122, 300, 358, 346, fill=WHITE, outline=B, w=5, r=9)
        tp.text(240, 323, f"{n:,}".replace(",", "."), "arialblack", 35, (200, 50, 40))
""",size=80,sfx="boom",tit="Un grito de «¡maní!» vendió un millón de discos 🥜💿",alts=("El pregón que se bailó en todo el mundo","De la calle de La Habana a Nueva York"),
 desc="«El manisero» nació de los pregones de los vendedores ambulantes de La Habana. Lo compuso Moisés Simons, y Rita Montaner lo grabó primero, hacia 1927 o 1928. En 1930 lo grabó en Nueva York la orquesta de Don Azpiazú, con la voz de Antonio Machín, y se lo considera el primer éxito cubano en pasar el millón de copias.",q="¿Qué vendedor cantaba en tu barrio?",tags="#elmanisero #cuba #son #pregon #curiosidadesdeguitarra",tt={"m":"Moisés Si","g":"En mil novecientos treint"})

v(673,"El kazoo no se sopla","turquesa","reggae",
 "¡El kazoo no se sopla: se canta! Si soplás, no suena nada. Hay que tararear, y una membranita hace vibrar tu voz como la de un pato. ¿Quién lo inventó? Durante años se contó que fue Alabama Vest, con un relojero alemán, en mil ochocientos cincuenta y dos. ¡Pero nadie encontró pruebas! La primera patente es de mil ochocientos ochenta y tres. ¿Tuviste uno?",
 ["EL KAZOO","NO SE SOPLA:","SE CANTA"],"Si soplas","no se sopla","¿¡NO SE SOPLA!?",
 [(None,128),("Quien lo",130),("Pero nadie",107)],[(None,"señala"),("no se sopla","susto"),("Si soplas","explica"),("un pato","festeja"),("Quien lo","explica"),("Pero nadie","susto"),("La primera","explica"),("Tuviste","señala")],
 [("Si soplas","Quien lo","NO SOPLES:","¡TARAREÁ!"),("Quien lo","Pero nadie","¿ALABAMA VEST,","AÑO 1852?"),("Pero nadie","Tuviste","PRIMERA PATENTE:","AÑO 1883")],
 ("Tuviste","¿Tuviste","uno?"),"izq","persiana","hojas","""
    k = P.fase(t, TT, ("i", "d"), 2.3)
    B = (20, 50, 56)
    P.tit(tp, w, ("¡DU DU DUUU!", "ESO CUENTAN…", "¡SIN PRUEBAS!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def kazoo(x, y, e, a, c=(230, 70, 60)):
        z = P.giro(x, y, e, a)
        tp.poly([z(-88, -13), z(-60, -20), z(40, -20), z(88, -9), z(88, 9), z(40, 20), z(-60, 20), z(-88, 13)], fill=c, outline=B, w=6 * e)
        tp.poly([z(-14, -20), z(-10, -40), z(30, -40), z(34, -20)], fill=(255, 206, 70), outline=B, w=5 * e)
        q = 2.4 * math.sin(t * 40)
        tp.line([z(-6, -31 + q), z(26, -31 - q)], 4 * e, WHITE)
        return z
    if k == 0:
        for i, (y0, c) in enumerate(((82, (216, 222, 230)), (221, (255, 230, 160)))):
            tp.rect(44, y0, 446, y0 + 139, fill=c)
            x, y = 118, y0 + 74
            tp.circle(x, y, 44, fill=((244, 206, 170), (190, 134, 96))[i], outline=B, w=5)
            tp.poly([(x - 44, y - 4), (x - 38, y - 38), (x, y - 56), (x + 38, y - 38), (x + 44, y - 4), (x + 26, y - 26), (x - 26, y - 26)], fill=((110, 70, 44), (40, 28, 30))[i], outline=B, w=4)
            for d in (-1, 1):
                tp.circle(x + d * 14, y - 6, 4.6, fill=B)
            if i == 0:
                for d in (-1, 1):
                    tp.circle(x + d * 26, y + 14, 11, fill=(250, 170, 150))
            else:
                for d in (-1, 1):
                    tp.arc(x + d * 14, y - 6, 7, 180, 360, 4, B)
            tp.circle(x + 6, y + 20, 7, fill=(150, 40, 50), outline=B, w=3)
            kazoo(222, y + 18, 0.92, 0)
            if i == 0:
                for j in range(3):
                    tp.line([(314, y + 6 + j * 12), (314 + 26 + 8 * math.sin(t * 6 + j), y + 6 + j * 12)], 4, (150, 160, 180))
                tp.text(398, y + 18, "NADA", "arialblack", 23, (110, 120, 140))
            else:
                for j in range(3):
                    P.nota(tp, 326 + j * 42, y + 24 - 20 * abs(math.sin(t * 4 + j)), 0.9, (220, 60, 50))
        tp.line([(44, 221), (446, 221)], 5, WHITE)
        tp.text(330, 108, "SOPLAR", "arialblack", 22, B)
        tp.text(330, 246, "TARAREAR", "arialblack", 22, B)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(240, 214, 170))
        tp.rect(44, 328, 446, 360, fill=(190, 140, 90))
        for i in range(6):
            tp.poly([(62 + i * 61, 150), (123 + i * 61, 150), (106 + i * 46 + 30, 92), (106 + i * 46 - 16, 92)], fill=((220, 70, 60), WHITE)[i % 2], outline=B, w=3)
        P.figura(tp, 142, 354, 0.86, (90, 130, 190), pelo=(40, 28, 30), piel=(120, 78, 56), brazos=(26, 70), codos=(24, 30), boca=0.7, falda=None, largo=False, pant=(110, 80, 60), borde=B)
        P.figura(tp, 350, 354, 0.86, (110, 90, 70), pelo=(214, 210, 204), barba=(214, 210, 204), brazos=(70, 26), codos=(30, 24), boca=0.4, falda=None, largo=False, pant=(70, 60, 60), lentes=True, borde=B)
        kazoo(246, 250, 0.6, -8 + 4 * s)
        x, y = 246, 312
        for i in range(8):
            a = t * 0.8 + i * math.pi / 4
            tp.line([(x, y), (x + 27 * math.cos(a), y + 27 * math.sin(a))], 9, B)
        tp.circle(x, y, 20, fill=(214, 180, 90), outline=B, w=5)
        tp.circle(x, y, 7, fill=B)
        z = P.giro(246, 188, 1, -9)
        tp.text(246, 190 + 3 * s, "¿?", "arialblack", 40, (200, 50, 40))
    else:
        tp.rect(44, 82, 446, 360, fill=(120, 150, 160))
        z = P.giro(142, 222, 1, -5)
        tp.poly([z(-74, -112), z(74, -112), z(74, 112), z(-74, 112)], fill=(250, 244, 226), outline=B, w=5)
        tp.text(*z(0, -88), "LEYENDA", "arialblack", 21, B)
        for i in range(6):
            tp.line([z(-54, -56 + i * 24), z(54 - (i * 37) % 50, -56 + i * 24)], 5, (190, 180, 160))
        q = (142 + 26 * math.sin(t * 1.4), 222 + 34 * math.cos(t * 1.1))
        tp.line([(q[0] + 24, q[1] + 24), (q[0] + 60, q[1] + 60)], 17, B)
        tp.line([(q[0] + 24, q[1] + 24), (q[0] + 60, q[1] + 60)], 9, (170, 100, 60))
        tp.circle(q[0], q[1], 35, fill=(206, 232, 246), outline=B, w=7)
        tp.text(q[0], q[1], "¿?", "arialblack", 28, (200, 50, 40))
        z = P.giro(340, 222, 1, 4)
        tp.poly([z(-80, -112), z(80, -112), z(80, 112), z(-80, 112)], fill=(255, 252, 240), outline=B, w=5)
        tp.text(*z(0, -88), "PATENTE", "arialblack", 22, B)
        kazoo(*z(0, -34), 0.68, 4)
        for i in range(2):
            tp.line([z(-58, 12 + i * 17), z(58 - i * 30, 12 + i * 17)], 5, (190, 180, 160))
        tp.circle(*z(0, 74), 31, fill=(200, 50, 40), outline=B, w=4)
        tp.text(*z(0, 74), "1883", "arialblack", 21, WHITE)
""",size=80,sfx="boom",tit="El kazoo no se sopla: ¡se canta! 🎶🦆",alts=("La historia de su invento… sin una sola prueba","Si soplás, no suena"),
 desc="El kazoo es un membranófono: hay que tararear adentro, y una membrana finita vibra y transforma la voz. Durante décadas se repitió que lo inventaron Alabama Vest y el relojero Thaddeus von Clegg en Georgia, hacia 1852, pero ningún documento lo respalda. La primera patente de un instrumento parecido es la de Warren Frost, de 1883.",q="¿Tuviste uno?",tags="#kazoo #instrumentos #mitos #musica #curiosidadesdeguitarra",tt={"i":"Quién lo inv","d":"Pero nadie"})

v(674,"El triángulo no está roto","cian","vals",
 "¡El triángulo no está roto: esa punta abierta es a propósito! Si lo cerrás del todo, da una nota fija. Con la punta abierta salen un montón de sonidos juntos, y no se distingue ninguna nota. ¡Por eso combina con cualquier canción! Liszt lo usó tanto en un concierto, que un crítico lo llamó concierto para triángulo. ¿Lo tocaste en la escuela?",
 ["EL TRIÁNGULO","NO ESTÁ ROTO:","ES A PROPÓSITO"],"Si lo cerras","no esta roto","¿¡A PROPÓSITO!?",
 [(None,91),("Con la punta",111),("Liszt",90)],[(None,"señala"),("no esta roto","susto"),("Si lo cerras","explica"),("Con la punta","explica"),("Por eso","festeja"),("Liszt","explica"),("un critico","susto"),("Lo tocaste","señala")],
 [("Si lo cerras","Con la punta","CERRADO:","UNA NOTA FIJA"),("Con la punta","Liszt","ABIERTO: MIL","SONIDOS JUNTOS"),("Liszt","Lo tocaste","¡CONCIERTO PARA","TRIÁNGULO!")],
 ("Lo tocaste","¿Lo tocaste","en la escuela?"),"der","circulo","luces","""
    k = P.fase(t, TT, ("p", "l"), 2.3)
    B = (10, 34, 56)
    P.tit(tp, w, ("¿Y ESE AGUJERO?", "¡MIL SONIDOS JUNTOS!", "¡TIN, TIN, TIN!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def tri(x, y, e, a, g=5.0, ab=True, c=(214, 222, 236)):
        z = P.giro(x, y, e, a)
        L = [z(-66, 58), z(0, -62), z(70, 58), z(-44 if ab else -66, 58)]
        tp.line(L, (g + 5) * e * 2, B)
        for q in (L[0], L[-1]):
            tp.circle(*q, (g + 5) * e, fill=B)
        for q in L[1:3]:
            tp.circle(*q, (g + 5) * e, fill=B)
        tp.line(L, g * e * 2, c)
        for q in L:
            tp.circle(*q, g * e, fill=c)
        return z
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(40, 70, 120))
        v_ = 2.4 * math.sin(t * 34) * max(0, math.cos(t * 2.2))
        x, y = 226, 236
        tp.line([(x + v_, y - 62), (x, 116)], 4, (255, 206, 90))
        tp.line([(x + 44, 101), (x + 4, 113)], 32, B)
        tp.line([(x + 44, 101), (x + 4, 113)], 23, (244, 206, 170))
        z = tri(x, y, 1.1, v_, 5.4)
        q = z(-55, 58)
        tp.circle(*q, 30, outline=(255, 90, 90), w=6)
        tp.line([(66, 196), (q[0] - 34, q[1] - 34)], 8, (255, 90, 90))
        tp.poly([(q[0] - 20, q[1] - 24), (q[0] - 46, q[1] - 26), (q[0] - 26, q[1] - 48)], fill=(255, 90, 90))
        tp.text(96, 176, "¿ACÁ?", "arialblack", 25, WHITE)
        u = max(0, math.cos(t * 2.2 + 0.4))
        zz = P.giro(376 - 40 * u, 250, 1, -52)
        tp.line([zz(0, -40), zz(0, 60)], 13, B)
        tp.line([zz(0, -40), zz(0, 60)], 6, (190, 200, 220))
        P.notas(tp, t, 330, 426, 126, 196, 3, (120, 230, 255), 0.9)
    elif k == 1:
        for i, (y0, c) in enumerate(((82, (226, 236, 246)), (223, (255, 236, 190)))):
            tp.rect(34, y0, 446, y0 + 137, fill=c)
        tri(108, 158, 0.66, 0, 6, False, (170, 180, 200))
        tri(108, 298, 0.66, 1.6 * math.sin(t * 30), 6, True, (170, 180, 200))
        P.onda(tp, 186, 426, 140, 17, t, (40, 100, 190), 7, 0.06, 0)
        tp.text(306, 194, "UNA NOTA FIJA", "arialblack", 22, B)
        for i, (c, f, a) in enumerate((((220, 60, 60), 0.05, 20), ((240, 150, 30), 0.09, 16), ((40, 150, 90), 0.14, 14), ((60, 90, 210), 0.21, 12), ((160, 60, 190), 0.30, 9))):
            P.onda(tp, 186, 426, 270 + (i - 2) * 4, a, t * (1 + 0.3 * i) + i, c, 4, f, 0)
        tp.text(306, 332, "¡TODAS A LA VEZ!", "arialblack", 21, B)
        tp.line([(34, 221), (446, 221)], 5, WHITE)
    else:
        tp.rect(34, 82, 446, 360, fill=(110, 50, 60))
        tp.rect(34, 322, 446, 360, fill=(80, 36, 44))
        tp.poly([(44, 322), (44, 236), (64, 224), (196, 224), (196, 246), (214, 246), (214, 262), (176, 262), (176, 322)], fill=(30, 26, 34), outline=B, w=5)
        tp.rect(150, 246, 212, 254, fill=WHITE, outline=B, w=2)
        P.figura(tp, 246, 352, 0.86, (40, 40, 56), pelo=(224, 206, 170), brazos=(62, 24), codos=(-20, 20), boca=-0.4, falda=None, largo=True, pant=(40, 40, 56), borde=B)
        z = tri(182, 172, 1.02, 3 * math.sin(t * 4), 7, True, (255, 220, 110))
        P.figura(tp, 376, 352, 0.98, (90, 70, 60), pelo=(110, 100, 96), barba=(110, 100, 96), brazos=(74, 26), codos=(96, 30), boca=1.0, falda=None, largo=False, pant=(70, 56, 60), lentes=True, borde=B)
        tp.text(376, 118 + 3 * s, "¡JA, JA!", "arialblack", 25, WHITE)
""",size=74,sfx="chime",tit="El triángulo no está roto: es a propósito 🔺🎶",alts=("Por eso combina con cualquier canción","El concierto que terminó siendo «para triángulo»"),
 desc="Un triángulo cerrado sonaría con una altura definida. Al dejar una esquina abierta aparecen muchos armónicos que no encajan entre sí, y el oído no distingue una nota: por eso no choca con la armonía. En 1855, Liszt lo usó tanto en su Concierto para piano nº 1 que el crítico Eduard Hanslick se burló llamándolo «concierto para triángulo».",q="¿Lo tocaste en la escuela?",tags="#triangulo #percusion #orquesta #liszt #curiosidadesdeguitarra",tt={"p":"Con la punta","l":"Liszt lo"})

v(675,"Once personas para un órgano","lacre","epica",
 "¡Para tocar este órgano hacían falta once personas! Una en las teclas, y diez pisando los fuelles. Pasó en Halberstadt, Alemania, en mil trescientos sesenta y uno: tenía veinte fuelles para mandarles aire a los tubos. Si los pisadores se cansaban, ¡el órgano se quedaba mudo! Así fue durante siglos, hasta que llegó el motor eléctrico. ¿Vos tocarías o pisarías?",
 ["HACÍAN FALTA","ONCE PERSONAS","PARA TOCARLO"],"Una en las","once personas","¿¡ONCE!?",
 [(None,108),("Si los pisa",157),("Asi fue",81)],[(None,"señala"),("once personas","susto"),("Una en las","explica"),("Paso en","explica"),("Si los pisa","susto"),("Asi fue","explica"),("motor","festeja"),("Vos tocarias","señala")],
 [("Una en las","Si los pisa","VEINTE FUELLES,","AÑO 1361"),("Si los pisa","Asi fue","SIN AIRE NO","HAY MÚSICA"),("Asi fue","Vos tocarias","HASTA QUE LLEGÓ","EL MOTOR")],
 ("Vos tocarias","¿Vos tocarías","o pisarías?"),"izq","fundido","notas","""
    k = P.fase(t, TT, ("c", "m"), 2.3)
    B = (70, 26, 26)
    P.tit(tp, w, ("¡UNO TOCA, DIEZ PISAN!", "¡NO DAMOS MÁS!", "¡ENCHUFALO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def tubos(x, y, on=True):
        H = (70, 92, 112, 128, 112, 92, 70)
        for i, h in enumerate(H):
            xx = x + (i - 3) * 22
            tp.poly([(xx - 9, y), (xx - 9, y - h), (xx + 9, y - h), (xx + 9, y)], fill=(214, 220, 232) if i % 2 else (190, 198, 214), outline=B, w=3)
            tp.poly([(xx - 7, y - 16), (xx + 7, y - 16), (xx, y - 25)], fill=B)
        tp.rect(x - 84, y, x + 84, y + 12, fill=(150, 90, 56), outline=B, w=4)
        tp.rect(x - 70, y + 12, x + 70, y + 66, fill=(170, 106, 66), outline=B, w=4)
        P.teclado(tp, x - 50, y + 34, x + 50, y + 48, 10, [int(t * 5) % 10] if on else [], (255, 206, 90), B)

    def chico(x, y, e, ropa, pelo, d=0.0, cansado=False):
        piel = (244, 206, 170)
        if cansado:
            tp.ellipse(x - 30 * e, y - 16 * e, x + 14 * e, y, fill=ropa, outline=B, w=3 * e)
            tp.circle(x + 24 * e, y - 11 * e, 13 * e, fill=piel, outline=B, w=3 * e)
            tp.poly([(x + 20 * e, y - 23 * e), (x + 36 * e, y - 20 * e), (x + 38 * e, y - 6 * e), (x + 31 * e, y - 13 * e)], fill=pelo, outline=B, w=2 * e)
            tp.line([(x + 17 * e, y - 11 * e), (x + 23 * e, y - 11 * e)], 2.4 * e, B)
            return
        tp.line([(x - 6 * e, y - 24 * e), (x - 7 * e, y - d * 0.4)], 8 * e, B)
        tp.line([(x + 6 * e, y - 24 * e), (x + 8 * e, y - 12 * e + d), (x + 6 * e, y + d - 2)], 8 * e, B)
        tp.poly([(x - 12 * e, y - 24 * e), (x - 9 * e, y - 50 * e), (x + 9 * e, y - 50 * e), (x + 12 * e, y - 24 * e)], fill=ropa, outline=B, w=3 * e)
        for q in (-1, 1):
            tp.line([(x + q * 9 * e, y - 46 * e), (x + q * 15 * e, y - 62 * e)], 5 * e, B)
        tp.circle(x, y - 62 * e, 13 * e, fill=piel, outline=B, w=3 * e)
        tp.poly([(x - 13 * e, y - 62 * e), (x - 10 * e, y - 75 * e), (x + 10 * e, y - 75 * e), (x + 13 * e, y - 62 * e), (x, y - 69 * e)], fill=pelo, outline=B, w=2 * e)
        for q in (-1, 1):
            tp.circle(x + q * 4.6 * e, y - 60 * e, 1.8 * e, fill=B)
    R = ((90, 130, 190), (200, 80, 60), (110, 160, 90), (220, 160, 60), (140, 90, 160))
    H_ = ((90, 60, 40), (60, 40, 30), (190, 140, 80), (120, 70, 40), (50, 40, 40))
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(230, 206, 176))
        tubos(136, 218)
        tp.rect(40, 296, 440, 360, fill=(170, 130, 96))
        chico(136, 316, 0.98, (60, 70, 110), (110, 70, 40), 0)
        for f in range(2):
            for i in range(5 if f else 5):
                x = 262 + i * 38 - (0 if f else 0)
                y = 214 + f * 122
                u = 0.5 + 0.5 * math.sin(t * 5 + i * 1.3 + f * 2)
                h = 9 + 17 * u
                tp.poly([(x - 16, y + 20), (x + 16, y + 20), (x + 16, y + 20 - h), (x - 16, y + 17)], fill=(200, 140, 90), outline=B, w=3)
                tp.line([(x - 16, y + 17), (x + 17, y + 19 - h)], 6, (120, 70, 44))
                chico(x, y + 15 - h * 0.6, 0.92, R[(i + f * 2) % 5], H_[(i * 2 + f) % 5], 3 * u)
        tp.line([(212, 238), (440, 238)], 5, (120, 70, 44))
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(190, 176, 170))
        tubos(136, 218, False)
        tp.rect(40, 296, 440, 360, fill=(140, 110, 90))
        chico(136, 316, 0.98, (60, 70, 110), (110, 70, 40), 0)
        tp.text(334, 108 + 2 * s, "¿Y EL AIRE?", "arialblack", 25, (190, 50, 40))
        for f in range(3):
            for i in range(2):
                chico(292 + i * 86 + (f % 2) * 14, 226 + f * 56 + 1.6 * math.sin(t * 3 + i + f), 1.0, R[(i * 2 + f) % 5], H_[(i + f) % 5], 0, True)
        tp.line([(232, 232), (440, 232)], 5, (120, 70, 44))
        for i in range(3):
            u = (t * 0.5 + i / 3) % 1
            tp.text(310 + 80 * u, 192 - 44 * u, "Z", "arialblack", 16 + 14 * u, (90, 60, 90))
    else:
        tp.rect(40, 82, 440, 360, fill=(250, 226, 170))
        tubos(136, 218)
        tp.rect(40, 296, 440, 360, fill=(190, 140, 96))
        chico(136, 316, 0.98, (60, 70, 110), (110, 70, 40), 0)
        g = 1.6 * math.sin(t * 40)
        tp.line([(220, 270), (252, 270 + g)], 26, B)
        tp.line([(220, 270), (252, 270 + g)], 18, (190, 198, 214))
        tp.rect(250, 226 + g, 392, 318 + g, fill=(70, 140, 130), outline=B, w=6, r=14)
        for i in range(5):
            tp.line([(274 + i * 24, 238 + g), (274 + i * 24, 306 + g)], 5, (50, 110, 104))
        tp.circle(392, 272 + g, 25, fill=(214, 220, 232), outline=B, w=5)
        for i in range(3):
            a = t * 14 + i * 2.09
            tp.line([(392, 272 + g), (392 + 21 * math.cos(a), 272 + g + 21 * math.sin(a))], 7, B)
        for x in (274, 368):
            tp.rect(x - 13, 318, x + 13, 330, fill=B)
        tp.line([(322, 226), (322, 176), (372, 176), (372, 156)], 6, B)
        tp.rect(354, 126, 390, 158, fill=WHITE, outline=B, w=4, r=5)
        for q in (-7, 7):
            tp.line([(372 + q, 126), (372 + q, 112)], 5, B)
        if int(t * 6) % 2:
            for q in (-26, 0, 26):
                tp.line([(372 + q, 106), (372 + q * 1.4, 92)], 4, (230, 140, 30))
        P.notas(tp, t, 220, 320, 126, 190, 3, (190, 50, 40), 0.9)
""",size=78,sfx="buzz",tit="Hacían falta 11 personas para tocar este órgano ⛪💨",alts=("Uno en las teclas y diez pisando fuelles","Si se cansaban, se quedaba mudo"),
 desc="El gran órgano de la catedral de Halberstadt, Alemania, de 1361, tenía veinte fuelles que movían diez hombres. A esos pisadores se los llamaba calcantes. Hasta que se generalizaron los motores, cada órgano necesitó al menos una persona dedicada a darle aire.",q="¿Vos tocarías o pisarías?",tags="#organo #iglesia #historia #musica #curiosidadesdeguitarra",tt={"c":"Si los pisad","m":"motor el"})

v(676,"La canción que se llama Pochoclo","oro","pop",
 "¡Esta canción se llama Pochoclo! O Popcorn, en inglés. La compuso Gershon Kingsley en mil novecientos sesenta y nueve, con un sintetizador. ¿Por qué ese nombre? Mezcló pop con corn, que en inglés es maíz, pero también algo cursi. Tres años después, la versión de Hot Butter fue un éxito mundial, ¡y sin cantante! ¿Te la acordás?",
 ["ESTA CANCIÓN","SE LLAMA","¡POCHOCLO!"],"O Popcorn","pochoclo","¿¡POCHOCLO!?",
 [(None,104),("Por que ese",87),("Tres anos",120)],[(None,"señala"),("pochoclo","susto"),("O Popcorn","explica"),("La compuso","explica"),("Por que ese","susto"),("cursi","festeja"),("Tres anos","festeja"),("Te la","señala")],
 [("O Popcorn","Por que ese","G. KINGSLEY,","AÑO 1969"),("Por que ese","Tres anos","POP + CORN:","MAÍZ… Y CURSI"),("Tres anos","Te la","HOT BUTTER, 1972:","SIN CANTANTE")],
 ("Te la","¿Te la","acordás?"),"der","circulo","luces","""
    k = P.fase(t, TT, ("p", "h"), 2.3)
    B = (30, 24, 14)
    P.tit(tp, w, ("¡POP, POP, POP!", "¿Y EL NOMBRE?", "¡SALTÓ A TODOS LADOS!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def palo(x, y, e, i=0):
        for a, b, r in ((-8, 2, 9), (8, 3, 9), (0, -8, 10), (-3, 9, 8), (6, -3, 8)):
            tp.circle(x + a * e, y + b * e, (r + 2.4) * e, fill=B)
        for a, b, r in ((-8, 2, 9), (8, 3, 9), (0, -8, 10), (-3, 9, 8), (6, -3, 8)):
            tp.circle(x + a * e, y + b * e, r * e, fill=(255, 250, 230) if (i + a) % 3 else (255, 240, 190))
        tp.circle(x + 1 * e, y + 3 * e, 3.4 * e, fill=(230, 170, 60))
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(120, 60, 130))
        for i in range(9):
            u = (t * 0.75 + i * 0.37) % 1
            x = 240 + (i - 4) * 42 * (0.35 + 0.65 * u)
            y = 226 - 250 * u * (1 - u) * (0.86 + 0.14 * (i % 3)) - 14
            palo(x, y, 0.95 + 0.3 * (i % 2), i)
        tp.rect(92, 218, 388, 306, fill=(150, 96, 60), outline=B, w=6, r=6)
        tp.rect(104, 228, 376, 296, fill=(40, 40, 52), outline=B, w=3)
        for i in range(6):
            a = t * (0.6 + 0.2 * i) + i
            x = 126 + i * 45
            tp.circle(x, 246, 11, fill=(220, 224, 236), outline=B, w=3)
            tp.line([(x, 246), (x + 9 * math.cos(a), 246 + 9 * math.sin(a))], 3, (220, 60, 50))
        for i, c in enumerate(((255, 90, 90), (90, 210, 255), (255, 210, 90), (120, 230, 140))):
            x0, x1 = 124 + i * 52, 170 + i * 58
            tp.line([(x0 + (x1 - x0) * j / 10, 276 + 18 * math.sin(math.pi * j / 10)) for j in range(11)], 5, c)
            for x in (x0, x1):
                tp.circle(x, 276, 5, fill=c, outline=B, w=2)
        P.teclado(tp, 84, 312, 396, 350, 16, [int(t * 7) % 16], (255, 206, 70), B)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(255, 236, 200))
        P.rayos(tp, 122, 196, 58, 74, 12, (255, 120, 90), t)
        tp.circle(122, 196, 50, fill=(230, 60, 110), outline=B, w=6)
        tp.text(122, 196, "POP", "arialblack", 35, WHITE)
        tp.text(222, 196, "+", "arialblack", 58, B)
        x, y = 336, 200 + 3 * s
        tp.poly(P.suave([(x, y - 92), (x + 28, y - 50), (x + 30, y + 14), (x, y + 62), (x - 30, y + 14), (x - 28, y - 50)]), fill=(255, 206, 60), outline=B, w=5)
        for a in range(7):
            for b in range(3):
                q = 9 if a not in (0, 6) else 5
                if a in (0, 6) and b != 1:
                    continue
                tp.circle(x + (b - 1) * 17, y - 66 + a * 17, 6.4, fill=(255, 230, 120), outline=(214, 160, 40), w=2)
        for d in (-1, 1):
            tp.poly(P.suave([(x + d * 4, y + 66), (x + d * 42, y + 44), (x + d * 54, y - 14), (x + d * 34, y + 6), (x + d * 24, y + 34)]), fill=(110, 180, 80), outline=B, w=5)
        for d in (-1, 1):
            tp.poly([(x, y + 34), (x + d * 25, y + 20), (x + d * 25, y + 48)], fill=(230, 60, 110), outline=B, w=4)
        tp.circle(x, y + 34, 7, fill=(230, 60, 110), outline=B, w=3)
        tp.text(122, 306, "MÚSICA POP", "arialblack", 21, B)
        tp.text(336, 306, "CORN: MAÍZ", "arialblack", 21, B)
        tp.text(336, 336, "…Y CURSI", "arialblack", 21, (210, 40, 90))
        P.corazon(tp, 412, 116 + 3 * s, 14, (230, 60, 110))
        P.corazon(tp, 264, 128 - 3 * s, 11, (230, 60, 110))
    else:
        tp.rect(34, 82, 446, 360, fill=(230, 120, 60))
        for c in ():
            pass
        for i in range(12):
            a = i * math.pi / 6 + t * 0.2
            pts = [(240, 236)] + [(240 + 330 * math.cos(a + d), 236 + 330 * math.sin(a + d)) for d in (0, 0.26)]
            tp.poly([(min(446, max(34, p_)), min(360, max(82, q_))) for p_, q_ in pts], fill=(240, 150, 70))
        P.disco(tp, 122, 200, 70, (255, 206, 70), t, 0.8)
        tp.text(122, 306, "1972", "arialblack", 36, WHITE)
        x, y = 326, 346
        for i in range(8):
            u = (t * 0.7 + i * 0.29) % 1
            palo(x + (i - 3.5) * 24 * (0.5 + 0.7 * u), 232 - 380 * u * (1 - u) * 0.9 - 10, 0.9, i)
        for i in range(7):
            palo(x - 54 + i * 18, 232 - 5 * (i % 2), 1.0, i)
        for i in range(6):
            a0, a1 = -66 + i * 22, -66 + (i + 1) * 22
            tp.poly([(x + a0, 236), (x + a1, 236), (x + a1 * 0.74, y), (x + a0 * 0.74, y)], fill=((220, 50, 50), WHITE)[i % 2], outline=B, w=4)
""",size=78,sfx="chime",tit="Esta canción se llama «Pochoclo» 🍿🎹",alts=("Pop + maíz = un hit sin cantante","El tema que salta en la cabeza"),
 desc="«Popcorn» la compuso Gershon Kingsley en 1969 para sintetizador Moog. El título junta «pop» con «corn», que en inglés es maíz pero también «cursi». En 1972, la versión instrumental de Hot Butter llegó al puesto 9 en Estados Unidos y fue número uno en varios países.",q="¿Te la acordás?",tags="#popcorn #sintetizador #70s #musicaelectronica #curiosidadesdeguitarra",tt={"p":"Mezcl","h":"Tres años"})

v(677,"El guitarrón mexicano","rojo","folk",
 "¡Esta guitarra gigante es el bajo del mariachi, y no se enchufa! Es el guitarrón. Tiene seis cuerdas, y esa panza enorme hace de parlante. ¿El truco? Se tiran dos cuerdas a la vez, la misma nota en octavas: una grave y una aguda. ¡Así se escucha entre trompetas y violines! ¿Te animás a cargarlo toda la noche?",
 ["ES EL BAJO","DEL MARIACHI Y","NO SE ENCHUFA"],"Es el guitarron","no se enchufa","¿¡SIN CABLE!?",
 [(None,116),("El truco",80),("Asi se",100)],[(None,"señala"),("no se enchufa","susto"),("Es el guitarron","explica"),("panza","explica"),("El truco","explica"),("Asi se","festeja"),("Te animas","señala")],
 [("Es el guitarron","El truco","SU PANZA ES","EL PARLANTE"),("El truco","Asi se","DOS CUERDAS","A LA VEZ"),("Asi se","Te animas","ENTRE TROMPETAS","Y VIOLINES")],
 ("Te animas","¿Te animás a cargarlo","toda la noche?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("o", "e"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("¡QUÉ PANZA!", "LA MISMA, DOS VECES", "¡BUM, BUM!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def guitarron(z, e):
        tp.poly([z(-15, -70), z(15, -70), z(12, -176), z(-12, -176)], fill=(80, 46, 30), outline=B, w=5 * e)
        tp.poly([z(-14, -174), z(14, -174), z(20, -216), z(-20, -216)], fill=(120, 70, 44), outline=B, w=5 * e)
        for i in range(3):
            for d in (-1, 1):
                tp.circle(*z(d * 24, -182 - i * 13), 5 * e, fill=(230, 226, 214), outline=B, w=2 * e)
        tp.poly(P.suave([z(0, 84), z(62, 70), z(88, 24), z(64, -14), z(52, -34), z(48, -62), z(22, -80), z(-22, -80), z(-48, -62), z(-52, -34), z(-64, -14), z(-88, 24), z(-62, 70)]), fill=(232, 178, 104), outline=B, w=7 * e)
        tp.circle(*z(0, -22), 23 * e, fill=(80, 40, 30), outline=(170, 90, 50), w=5 * e)
        tp.line([z(-30, 42), z(30, 42)], 11 * e, (80, 46, 30))
        for i in range(6):
            v_ = 1.5 * math.sin(t * 26 + i) if i in (1, 4) else 0
            tp.line([z(-12.5 + i * 5, 42), z(-12.5 + i * 5 + v_, -40), z(-8 + i * 3.2, -174)], 1.8 * e, (252, 246, 230))

    def manga(pts, e, piel=(196, 138, 98)):
        tp.line(list(pts), 27 * e, B)
        tp.line(list(pts), 18 * e, (62, 48, 68))
        tp.circle(*pts[-1], 11 * e, fill=piel, outline=B, w=4 * e)

    def sombrero(x, y, e, c=(60, 36, 60), c2=(255, 206, 90)):
        tp.poly([(x - 21 * e, y), (x - 13 * e, y - 44 * e), (x + 13 * e, y - 44 * e), (x + 21 * e, y)], fill=c, outline=B, w=5 * e)
        tp.ellipse(x - 62 * e, y - 13 * e, x + 62 * e, y + 11 * e, fill=c, outline=B, w=5 * e)
        tp.ellipse(x - 50 * e, y - 8 * e, x + 50 * e, y + 5 * e, outline=c2, w=3 * e)
        tp.line([(x - 18 * e, y - 13 * e), (x + 18 * e, y - 13 * e)], 5 * e, c2)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 220, 160))
        for i in range(9):
            x = 60 + i * 46
            tp.line([(x - 23, 88), (x + 23, 88)], 2, B)
            tp.poly([(x - 17, 90), (x + 17, 90), (x + 17, 108), (x, 116 + 2 * math.sin(t * 4 + i)), (x - 17, 108)], fill=((230, 70, 110), (90, 180, 170), (250, 180, 60), (130, 90, 190))[i % 4])
        tp.rect(44, 326, 446, 360, fill=(200, 130, 90))
        P.figura(tp, 176, 354, 1.0, (40, 30, 44), pelo=(30, 22, 24), piel=(196, 138, 98), brazos=(-30, -30), codos=(-30, -30), boca=0.9, falda=None, largo=False, pant=(40, 30, 44), borde=B)
        sombrero(176, 354 - 184, 0.86)
        g_ = P.giro(222, 268, 0.88, 62 + 2 * s)
        guitarron(g_, 0.88)
        q = 7 * math.sin(t * 8)
        manga(((150, 218), (118, 268), (196, 270 + q)), 1.0)
        manga(((204, 214), (262, 232), g_(-6, -128)), 1.0)
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            tp.arc(348, 296, 18 + 36 * u, -40, 60, 6, (220, 60, 50))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(232, 178, 104))
        tp.circle(300, 230, 96, fill=(80, 40, 30), outline=(170, 90, 50), w=12)
        g = max(0, math.sin(t * 4))
        for i in range(6):
            y = 130 + i * 40
            on = i in (1, 4)
            v_ = 10 * math.sin(t * 40) * (1 - g) if on else 0
            c = (255, 236, 120) if on else (240, 232, 214)
            th = (9, 8, 7, 5.6, 4.6, 4)[i]
            tp.line([(52, y), (300, y + v_ - (15 * g if on and i == 1 else -15 * g if on else 0) * -1), (438, y)], th + 3, B)
            tp.line([(52, y), (300, y + v_ - (15 * g if on and i == 1 else -15 * g if on else 0) * -1), (438, y)], th, c)
        for i, y in ((1, 170), (4, 290)):
            d = 1 if i == 1 else -1
            yy = y + 15 * g * d
            tp.line([(420, yy - 30 * d + 14), (350, yy - 22 * d), (306, yy - 9 * d)], 30, B)
            tp.line([(420, yy - 30 * d + 14), (350, yy - 22 * d), (306, yy - 9 * d)], 22, (196, 138, 98))
        for y, n, m_ in ((170, "LA", "GRAVE"), (290, "LA", "AGUDA")):
            tp.rect(60, y - 25, 170, y + 25, fill=WHITE, outline=B, w=5, r=10)
            tp.text(115, y - 6, n, "arialblack", 26, (200, 40, 40))
            tp.text(115, y + 14, m_, "arialblack", 14, B)
    else:
        tp.rect(44, 82, 446, 360, fill=(96, 100, 170))
        for i in range(14):
            tp.circle(58 + (i * 67) % 380, 92 + (i * 31) % 70, 2, fill=WHITE)
        tp.rect(44, 326, 446, 360, fill=(120, 80, 70))
        P.figura(tp, 108, 354, 0.86, (40, 30, 44), pelo=(30, 22, 24), piel=(196, 138, 98), brazos=(-115, 98), codos=(-5, 70), boca=0.2, falda=None, largo=False, pant=(40, 30, 44), borde=B)
        P.trompeta(tp, 108 + 92, 354 - 139, 0.62, (255, 206, 70), B, -7)
        sombrero(108, 354 - 158, 0.66)
        P.figura(tp, 254, 354, 0.86, (40, 30, 44), pelo=(30, 22, 24), piel=(160, 104, 72), brazos=(-30, -30), codos=(-30, -30), boca=0.9, falda=None, largo=False, pant=(40, 30, 44), borde=B)
        sombrero(254, 354 - 158, 0.66)
        g_ = P.giro(280, 286, 0.58, 58 + 2 * s)
        guitarron(g_, 0.58)
        manga(((234, 240), (212, 276), (262, 284 + 5 * math.sin(t * 8))), 0.78, (160, 104, 72))
        manga(((274, 238), (306, 256), g_(-6, -120)), 0.78, (160, 104, 72))
        P.figura(tp, 384, 354, 0.86, (40, 30, 44), pelo=(30, 22, 24), piel=(196, 138, 98), brazos=(-60, 60), codos=(-30, 60), boca=0.5, falda=None, largo=False, pant=(40, 30, 44), borde=B)
        z = P.giro(392, 226, 0.5, 76)
        tp.poly(P.suave([z(0, 44), z(24, 34), z(26, 12), z(13, 0), z(20, -16), z(14, -34), z(0, -40), z(-14, -34), z(-20, -16), z(-13, 0), z(-26, 12), z(-24, 34)]), fill=(200, 110, 60), outline=B, w=3)
        tp.poly([z(-4, -38), z(4, -38), z(4, -84), z(-4, -84)], fill=(70, 40, 30), outline=B, w=2)
        a = 10 * math.sin(t * 7)
        tp.line([(364 + a, 184), (416 + a, 262)], 4, (250, 236, 200))
        sombrero(384, 354 - 158, 0.56)
        r = 5 * abs(math.sin(t * 5))
        tp.text(262, 128, "¡BUM!", "arialblack", 33 + r, (255, 206, 90))
""",size=72,sfx="boom",tit="La guitarra gigante que no necesita amplificador 🎸🇲🇽",alts=("El bajo del mariachi se toca de a dos cuerdas","Su panza es el parlante"),
 desc="El guitarrón mexicano es el bajo acústico del mariachi: seis cuerdas, sin trastes y una caja muy honda. Se pellizcan dos cuerdas a la vez para dar la misma nota en octavas, y así el bajo se distingue entre trompetas y violines sin amplificación.",q="¿Te animás a cargarlo toda la noche?",tags="#guitarron #mariachi #mexico #bajo #curiosidadesdeguitarra",tt={"o":"El truco","e":"Así se esc"})

v(678,"La guitarra de diez cuerdas","verde","vals",
 "¡A este guitarrista seis cuerdas no le alcanzaban: pidió diez! Narciso Yepes notaba algo raro: en la guitarra común, unas notas quedan resonando y otras se apagan enseguida. En mil novecientos sesenta y cuatro, con el luthier José Ramírez, sumó cuatro cuerdas graves, para que las doce notas resonaran igual. Decía que no había inventado nada. ¿Te animás a afinarla?",
 ["SEIS CUERDAS","NO ALCANZAN:","¡PIDIÓ DIEZ!"],"Narciso","pidio diez","¿¡DIEZ CUERDAS!?",
 [(None,156),("En mil nov",80),("para que las",91)],[(None,"señala"),("pidio diez","susto"),("Narciso","explica"),("unas notas","explica"),("En mil nov","explica"),("para que las","festeja"),("Decia que","explica"),("Te animas","señala")],
 [("Narciso","En mil nov","UNAS SUENAN MÁS","QUE OTRAS"),("En mil nov","para que las","JOSÉ RAMÍREZ,","AÑO 1964"),("para que las","Te animas","LAS 12 NOTAS","POR IGUAL")],
 ("Te animas","¿Te animás","a afinarla?"),"der","persiana","hojas","""
    k = P.fase(t, TT, ("d", "i"), 2.3)
    B = (24, 60, 44)
    P.tit(tp, w, ("NO TODAS RESUENAN", "SEIS + CUATRO", "¡AHORA SÍ, PAREJITAS!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    N = ("DO", "", "RE", "", "MI", "FA", "", "SOL", "", "LA", "", "SI")

    def barras(H, c0, c1):
        tp.rect(28, 82, 452, 360, fill=(230, 244, 226))
        tp.line([(46, 318), (434, 318)], 5, B)
        for i in range(12):
            x = 64 + i * 32
            h = 0.9 * H[i] * (1 + 0.04 * math.sin(t * 9 + i))
            tp.rect(x - 12, 318 - h, x + 12, 318, fill=c1 if H[i] > 90 else c0, outline=B, w=4, r=4)
            if N[i]:
                tp.text(x, 338, N[i], "arialblack", 17, B)
            else:
                tp.text(x, 337, "#", "arialblack", 13, (110, 140, 120))
    if k == 0:
        barras((56, 22, 150, 26, 190, 40, 20, 140, 24, 178, 24, 160), (190, 200, 190), (60, 170, 90))
        tp.text(150, 112, "RESUENA", "arialblack", 21, (30, 130, 60))
        tp.text(338, 112, "SE APAGA", "arialblack", 21, (150, 90, 80))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 226, 180))
        for q, (x, n) in enumerate(((128, 6), (338, 10))):
            wd = 27 if n == 6 else 47
            tp.poly([(x + 97 * math.cos(math.pi + a * math.pi / 24), 360 + 104 * math.sin(math.pi + a * math.pi / 24)) for a in range(25)], fill=(226, 160, 90), outline=B, w=6)
            tp.circle(x, 324, 30 + n, fill=(80, 46, 30), outline=(160, 96, 56), w=6)
            tp.rect(x - wd, 132, x + wd, 296, fill=(70, 42, 32), outline=B, w=5)
            for i in range(6):
                tp.line([(x - wd + 3, 152 + i * 25), (x + wd - 3, 152 + i * 25)], 4, (214, 206, 190))
            for i in range(n):
                xx = x - wd + 7 + i * (2 * wd - 14) / (n - 1)
                new = n == 10 and i < 4
                v_ = 1.4 * math.sin(t * 28 + i) if new else 0
                tp.line([(xx, 132), (xx + v_, 246), (xx, 360)], 4.4 if new else 2.4, (255, 210, 70) if new else (246, 240, 226))
            tp.rect(x - 34, 92, x + 34, 128, fill=(30, 130, 60) if n == 10 else WHITE, outline=B, w=5, r=9)
            tp.text(x, 110, str(n), "arialblack", 28, WHITE if n == 10 else B)
        tp.line([(208, 206), (246, 206)], 11, (220, 80, 40))
        tp.poly([(242, 188), (268, 206), (242, 224)], fill=(220, 80, 40))
    else:
        barras((172, 166, 176, 170, 180, 168, 172, 178, 166, 176, 170, 174), (60, 170, 90), (255, 190, 60))
        tp.text(240, 112 + 2 * s, "¡TODAS RESUENAN!", "arialblack", 24, (30, 130, 60))
""",size=76,sfx="magia",tit="A este guitarrista 6 cuerdas no le alcanzaban 🎸🔟",alts=("Las doce notas tenían que sonar igual","Cuatro cuerdas más, por una razón"),
 desc="Narciso Yepes y el luthier José Ramírez III hicieron una guitarra de diez cuerdas, estrenada en 1964. Las cuatro cuerdas graves extra se afinaban para que las doce notas de la escala tuvieran una resonancia pareja, algo que la guitarra de seis no logra. Yepes la tocó desde entonces, incluso en el Concierto de Aranjuez.",q="¿Te animás a afinarla?",tags="#narcisoyepes #guitarraclasica #luthier #10cuerdas #curiosidadesdeguitarra",tt={"d":"En mil novecientos s","i":"para que las"})

v(680,"La murga nació de un fracaso","violeta","folk",
 "¡La murga uruguaya nació de un fracaso! Eso cuentan: hacia mil novecientos nueve llegó a Montevideo una compañía de zarzuela, de Cádiz. No iba nadie, y se quedaron sin plata para volver. ¿Qué hicieron? Salieron a cantar por la calle, con humor y pasando la gorra. Al carnaval siguiente, ¡los uruguayos los imitaron! ¿Bombo, platillo o redoblante?",
 ["UN FRACASO","INVENTÓ LA","MURGA URUGUAYA"],"Eso cuentan","fracaso","¿¡DE UN FRACASO!?",
 [(None,91),("Que hicieron",98),("Al carnaval",128)],[(None,"señala"),("fracaso","susto"),("Eso cuentan","explica"),("No iba nadie","susto"),("Que hicieron","explica"),("la gorra","festeja"),("Al carnaval","festeja"),("Bombo","señala")],
 [("Eso cuentan","Que hicieron","DE CÁDIZ A","MONTEVIDEO"),("Que hicieron","Al carnaval","A LA CALLE,","CON LA GORRA"),("Al carnaval","Bombo","¡Y LOS URUGUAYOS","LOS COPIARON!")],
 ("Bombo","¿Bombo, platillo","o redoblante?"),"izq","circulo","luces","""
    k = P.fase(t, TT, ("c", "m"), 2.3)
    B = (30, 16, 56)
    P.tit(tp, w, ("¿Y EL PÚBLICO?", "¡A LA GORRA!", "¡MURGA, MURGA!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(70, 30, 50))
        for d in (0, 1):
            for i in range(4):
                x0 = 34 + i * 17 if d == 0 else 446 - i * 17
                x1 = x0 + 17 if d == 0 else x0 - 17
                tp.rect(min(x0, x1), 82, max(x0, x1), 262, fill=((190, 40, 60), (160, 30, 50))[i % 2])
        tp.rect(34, 246, 446, 262, fill=(200, 140, 80), outline=B, w=4)
        P.figura(tp, 180, 250, 0.6, (250, 206, 90), pelo=(50, 30, 30), brazos=(70, 96), codos=(40, 30), boca=0.9, falda="larga", borde=B)
        P.figura(tp, 298, 250, 0.6, (90, 60, 150), pelo=(40, 30, 40), barba=(40, 30, 40), brazos=(96, 70), codos=(30, 40), boca=0.9, falda=None, largo=False, pant=(40, 30, 60), sombrero=(60, 40, 90), borde=B)
        for f in range(2):
            for i in range(8 - f):
                x = 66 + i * 50 + f * 25
                y = 292 + f * 40
                tp.rect(x - 19, y - 16, x + 19, y + 24 if f == 0 else 360, fill=((200, 60, 80), (176, 44, 66))[f], outline=B, w=4, r=7)
        tp.line([(400, 262), (424, 282), (446, 268)], 2, (220, 210, 230))
        tp.line([(424, 282), (420, 262)], 2, (220, 210, 230))
        tp.text(240, 104, "CRI… CRI…", "arialblack", 20, (230, 210, 250))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(180, 220, 240))
        for i, (x0, c, h) in enumerate(((34, (240, 200, 150), 210), (172, (230, 160, 150), 236), (310, (190, 210, 170), 200))):
            tp.rect(x0, 330 - h + 0, x0 + 137, 330, fill=c, outline=B, w=4)
            for j in range(2):
                tp.rect(x0 + 22 + j * 56, 330 - h + 24, x0 + 56 + j * 56, 330 - h + 74, fill=(120, 150, 180), outline=B, w=4)
        tp.rect(34, 326, 446, 360, fill=(150, 140, 150))
        P.figura(tp, 112, 352, 0.92, (250, 206, 90), pelo=(50, 30, 30), brazos=(26, 62), codos=(30, 60), boca=1.0, falda="larga", borde=B)
        P.figura(tp, 226, 352, 0.92, (90, 60, 150), pelo=(40, 30, 40), barba=(40, 30, 40), brazos=(60, 60), codos=(66, 66), boca=1.0, falda=None, largo=False, pant=(40, 30, 60), borde=B)
        x, y = 356, 306
        tp.poly([(x - 34, y), (x - 27, y + 40), (x + 27, y + 40), (x + 34, y)], fill=(60, 40, 90), outline=B, w=5)
        tp.ellipse(x - 52, y - 10, x + 52, y + 10, fill=(60, 40, 90), outline=B, w=5)
        tp.ellipse(x - 32, y - 6, x + 32, y + 6, fill=(30, 18, 50))
        for i in range(4):
            u = (t * 0.8 + i / 4) % 1
            yy = 190 + 112 * u * u
            tp.circle(x - 20 + i * 13, yy, 11, fill=(255, 206, 70), outline=B, w=3)
            tp.text(x - 20 + i * 13, yy, "$", "arialblack", 12, B)
        P.notas(tp, t, 150, 320, 126, 190, 4, (150, 50, 170), 0.9)
    else:
        tp.rect(34, 82, 446, 360, fill=(250, 190, 90))
        for i in range(26):
            x = 44 + (i * 61) % 396
            y = 86 + (i * 47 + t * 60) % 240
            tp.rect(x, y, x + 8, y + 5, fill=((230, 60, 110), (60, 160, 200), (90, 180, 90), WHITE)[i % 4])
        tp.rect(34, 330, 446, 360, fill=(150, 90, 110))
        for i, (x, c1, c2) in enumerate(((108, (220, 50, 110), (255, 226, 90)), (240, (60, 110, 200), (250, 250, 250)), (372, (60, 160, 100), (255, 150, 60)))):
            y = 352 - 5 * abs(math.sin(t * 5 + i))
            P.figura(tp, x, y, 0.94, c1, pelo=(40, 30, 40), piel=(250, 244, 240), brazos=((34, 34), (34, 34), (34, 34))[i], codos=((-74, -74), (-84, -84), (-74, -74))[i], boca=1.0, falda=None, largo=False, pant=c2, borde=B)
            h = y - 165
            for d in (-1, 1):
                tp.poly([(x + d * 9, h - 4), (x + d * 18, h - 14), (x + d * 24, h + 2), (x + d * 15, h + 8)], fill=c1)
            tp.poly([(x - 28, h - 24), (x - 40, h - 60), (x - 14, h - 44), (x, h - 76), (x + 14, h - 44), (x + 40, h - 60), (x + 28, h - 24)], fill=c2, outline=B, w=4)
            for a, b in ((-40, -62), (0, -78), (40, -62)):
                tp.circle(x + a, h + b, 6, fill=c1, outline=B, w=2)
            if i == 0:
                tp.circle(x + 4, y - 74, 40, fill=(250, 240, 220), outline=B, w=6)
                tp.circle(x + 4, y - 74, 30, outline=c1, w=4)
                a = 14 * abs(math.sin(t * 7))
                tp.line([(x + 46, y - 112 - a), (x + 20, y - 82 - a * 0.4)], 6, B)
                tp.circle(x + 20, y - 82 - a * 0.4, 9, fill=(220, 60, 60), outline=B, w=3)
            elif i == 1:
                a = 13 * abs(math.sin(t * 7))
                for d in (-1, 1):
                    tp.ellipse(x + d * (5 + a) - 7, y - 122, x + d * (5 + a) + 7, y - 58, fill=(255, 206, 70), outline=B, w=4)
            else:
                tp.rect(x - 34, y - 88, x + 34, y - 50, fill=(230, 60, 60), outline=B, w=5)
                tp.ellipse(x - 34, y - 98, x + 34, y - 78, fill=(250, 246, 236), outline=B, w=4)
                for d in (-1, 1):
                    a = 10 * abs(math.sin(t * 14 + d))
                    tp.line([(x + d * 40, y - 116 - a), (x + d * 6, y - 90 - a * 0.3)], 5, B)
""",size=76,sfx="buzz",tit="La murga uruguaya nació de un fracaso 🎭🥁",alts=("No fue nadie a verlos… e inventaron la murga","Sin público, sin plata y con mucha gracia"),
 desc="La historia más contada dice que hacia 1908 o 1909 una compañía de zarzuela de Cádiz fracasó en Montevideo y salió a cantar a la calle para juntar plata. Un grupo de uruguayos la parodió en el carnaval siguiente con el nombre «La Gaditana que se va». Los historiadores discuten los detalles, pero el nombre y la fecha quedaron en la memoria.",q="¿Bombo, platillo o redoblante?",tags="#murga #uruguay #carnaval #historia #curiosidadesdeguitarra",tt={"c":"Qué hicieron","m":"Al carnaval"})

v(681,"El director que murió de un golpe en el pie","lacre","vals",
 "¡Este director se murió de un golpe en el pie! Jean-Baptiste Lully, músico del rey de Francia, año mil seiscientos ochenta y siete. No dirigía con batuta, sino golpeando el piso con un bastón enorme. En pleno concierto, ¡se dio en el dedo! La herida se infectó. Le ofrecieron amputarlo, pero cuentan que dijo que no, porque quería seguir bailando. ¿Preferís la batuta?",
 ["SE MURIÓ POR","DIRIGIR UN","CONCIERTO"],"Jean","un golpe","¿¡EN EL PIE!?",
 [(None,91),("En pleno",108),("Le ofrecieron",90)],[(None,"señala"),("un golpe","susto"),("Jean","explica"),("No dirigia","explica"),("En pleno","susto"),("Le ofrecieron","explica"),("bailando","festeja"),("Preferis","señala")],
 [("Jean","En pleno","LULLY DIRIGÍA","A BASTONAZOS"),("En pleno","Le ofrecieron","¡SE DIO EN","EL DEDO!"),("Le ofrecieron","Preferis","NO DEJÓ QUE","LO OPERARAN")],
 ("Preferis","¿Preferís","la batuta?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("g", "o"), 2.3)
    B = (70, 26, 26)
    P.tit(tp, w, ("¡PUM! ¡PUM! ¡PUM!", "¡AUCH!", "¡YO SIGO BAILANDO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def peluca(x, y, e, c=(110, 66, 40)):
        for d in (-1, 1):
            for j in range(5):
                tp.circle(x + d * (27 + 3 * math.sin(j)) * e, y + (-22 + j * 17) * e, 15 * e, fill=c, outline=B, w=4 * e)
        tp.poly(P.suave([(x - 34 * e, y - 14 * e), (x - 30 * e, y - 44 * e), (x - 10 * e, y - 56 * e), (x, y - 44 * e), (x + 10 * e, y - 56 * e), (x + 30 * e, y - 44 * e), (x + 34 * e, y - 14 * e), (x + 16 * e, y - 30 * e), (x, y - 33 * e), (x - 16 * e, y - 30 * e)]), fill=c, outline=B, w=4 * e)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(230, 200, 150))
        for x in (62, 150, 330, 418):
            tp.rect(x - 14, 82, x + 14, 320, fill=(246, 226, 184), outline=B, w=3)
        tp.rect(40, 318, 440, 360, fill=(170, 110, 74))
        g = abs(math.sin(t * 5))
        P.figura(tp, 170, 354, 1.04, (190, 40, 60), pelo=(110, 66, 40), brazos=(26, 74), codos=(30, 60), boca=0.8, falda=None, largo=False, pant=(240, 230, 210), borde=B)
        peluca(170, 354 - 178, 1.0)
        x, y = 262, 344 - 30 * g
        tp.line([(x, y), (x, y - 206)], 17, B)
        tp.line([(x, y), (x, y - 206)], 9, (214, 160, 70))
        tp.circle(x, y - 212, 15, fill=(255, 206, 70), outline=B, w=5)
        tp.rect(x - 9, y - 8, x + 9, y + 2, fill=(120, 120, 130), outline=B, w=3)
        tp.circle(x - 4, y - 120, 11, fill=(244, 206, 170), outline=B, w=4)
        if g < 0.35:
            for d in (-1, 1):
                for j in range(2):
                    tp.line([(x + d * (20 + j * 6), 344 - j * 14), (x + d * (40 + j * 8), 336 - j * 22)], 6, (200, 50, 40))
        tp.text(362, 166 + 6 * g, "¡PUM!", "arialblack", 34, (200, 50, 40))
        P.notas(tp, t, 316, 424, 230, 290, 3, (110, 40, 40), 0.9)
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(250, 220, 180))
        tp.rect(40, 316, 440, 360, fill=(170, 110, 74))
        q = 3 * math.sin(t * 26)
        tp.poly([(96, 82), (166, 82), (176, 232), (100, 240)], fill=(246, 240, 226), outline=B, w=6)
        tp.poly(P.suave([(98, 232), (176, 224), (228, 262), (300, 280), (318, 306), (298, 318), (110, 318), (90, 290)]), fill=(150, 90, 60), outline=B, w=6)
        tp.poly([(140, 236), (186, 228), (196, 262), (150, 270)], fill=(240, 190, 80), outline=B, w=4)
        r = 27 + 4 * math.sin(t * 7)
        tp.circle(300 + q, 288, r, fill=(240, 80, 70), outline=B, w=6)
        tp.ellipse(296 + q, 272, 316 + q, 284, fill=(255, 210, 200), outline=B, w=3)
        P.rayos(tp, 300, 288, 44, 62, 11, (220, 50, 40), t)
        z = P.giro(326, 246, 1, 24)
        tp.line([z(0, 0), z(0, -164)], 25, B)
        tp.line([z(0, 0), z(0, -164)], 15, (214, 160, 70))
        tp.poly([z(-13, -8), z(13, -8), z(10, 12), z(-10, 12)], fill=(120, 120, 130), outline=B, w=4)
        tp.text(262, 128 + 3 * s, "¡AY, AY!", "arialblack", 30, (200, 50, 40))
    else:
        tp.rect(40, 82, 440, 360, fill=(200, 214, 230))
        tp.rect(40, 330, 440, 360, fill=(150, 110, 90))
        tp.rect(54, 236, 70, 344, fill=(130, 76, 50), outline=B, w=5)
        tp.rect(66, 278, 296, 330, fill=(246, 240, 226), outline=B, w=5)
        tp.poly([(120, 276), (296, 276), (296, 330), (130, 330)], fill=(190, 40, 60), outline=B, w=5)
        tp.rect(290, 256, 306, 344, fill=(130, 76, 50), outline=B, w=5)
        tp.rect(70, 252, 128, 284, fill=WHITE, outline=B, w=4, r=9)
        tp.circle(112, 246, 23, fill=(244, 206, 170), outline=B, w=5)
        peluca(112, 250, 0.68)
        for d in (-1, 1):
            tp.circle(112 + d * 8, 243, 2.6, fill=B)
        tp.arc(112, 248, 8, 20, 160, 3, B)
        y = 262 + 3 * math.sin(t * 6)
        tp.circle(276, y, 18, fill=(250, 246, 236), outline=B, w=5)
        tp.line([(262, y - 6), (290, y + 6)], 3, (200, 190, 180))
        for x, y0, r in ((146, 206, 6), (160, 192, 9)):
            tp.circle(x, y0, r, fill=WHITE, outline=B, w=3)
        for q in (4, 0):
            for x, y0, r in ((200, 150, 34), (246, 128, 38), (292, 150, 34), (246, 164, 36)):
                tp.circle(x, y0, r + q, fill=B if q else WHITE)
        a = 16 * math.sin(t * 4)
        P.monigote(tp, 246, 188, 0.62, (190, 40, 60), (110, 66, 40), (244, 206, 170), brazos=(120 + a, 120 - a), borde=B, pant=(240, 230, 210))
        P.figura(tp, 380, 352, 0.92, (60, 60, 76), pelo=(200, 196, 190), brazos=(70, 24), codos=(50, 20), boca=-0.6, falda=None, largo=False, pant=(50, 50, 66), sombrero=(50, 50, 66), borde=B)
        z = P.giro(338, 236, 1, -70)
        tp.poly([z(-8, 0), z(8, 0), z(8, 44), z(-8, 44)], fill=(210, 216, 228), outline=B, w=3)
        for j in range(5):
            tp.poly([z(8, j * 9), z(14, j * 9 + 4), z(8, j * 9 + 9)], fill=(210, 216, 228), outline=B, w=2)
""",size=74,sfx="boom",tit="Este director se murió de un golpe en el pie 🦶🎼",alts=("El bastón más peligroso de la música","Por qué hoy se dirige con batuta"),
 desc="En enero de 1687, Jean-Baptiste Lully dirigía un Te Deum por la recuperación de Luis XIV y se golpeó el pie con el bastón con el que marcaba el pulso. La herida se infectó, no aceptó la amputación y murió en marzo. Suele contarse que se negó porque también era bailarín.",q="¿Preferís la batuta?",tags="#lully #musicaclasica #barroco #historia #curiosidadesdeguitarra",tt={"g":"En pleno","o":"Le ofrecieron"})

v(682,"El cantante que curó a un rey","violeta","vals",
 "¡El rey estaba tan triste que le recetaron un cantante! Felipe Quinto de España no quería ni levantarse. En mil setecientos treinta y siete, la reina llamó a Farinelli, la voz más famosa de Europa. Cuentan que le cantó las mismas arias todas las noches, ¡durante casi diez años! Y que el rey, de a poco, mejoró. ¿Qué canción te levanta a vos?",
 ["AL REY LE","RECETARON UN","CANTANTE"],"Felipe","tan triste","¿¡UN CANTANTE!?",
 [(None,162),("la reina",91),("Y que el rey",90)],[(None,"señala"),("tan triste","susto"),("Felipe","explica"),("la reina","explica"),("Cuentan que","explica"),("diez anos","susto"),("Y que el rey","festeja"),("Que cancion","señala")],
 [("Felipe","la reina","FELIPE V,","REY DE ESPAÑA"),("la reina","Y que el rey","FARINELLI CANTABA","TODAS LAS NOCHES"),("Y que el rey","Que cancion","CASI DIEZ","AÑOS SEGUIDOS")],
 ("Que cancion","¿Qué canción te","levanta a vos?"),"der","fundido","luces","""
    k = P.fase(t, TT, ("f", "m"), 2.3)
    B = (30, 16, 56)
    P.tit(tp, w, ("ME QUEDO EN LA CAMA", "¡LAAAAA!", "¡ARRIBA, MAJESTAD!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def cama(x0, triste):
        tp.rect(x0, 160, x0 + 22, 344, fill=(150, 100, 50), outline=B, w=5)
        tp.poly([(x0 + 4, 162), (x0 + 11, 142), (x0 + 18, 162)], fill=(255, 206, 70), outline=B, w=3)
        tp.rect(x0 + 18, 272, x0 + 222, 336, fill=(246, 240, 250), outline=B, w=5)
        tp.poly([(x0 + 84, 268), (x0 + 222, 268), (x0 + 222, 336), (x0 + 94, 336)], fill=(120, 50, 150), outline=B, w=5)
        for i in range(3):
            tp.circle(x0 + 122 + i * 36, 302, 7, fill=(255, 206, 70))
        tp.rect(x0 + 24, 236, x0 + 92, 280, fill=WHITE, outline=B, w=4, r=12)
        x, y = x0 + 66, 236
        tp.circle(x, y, 32, fill=(244, 206, 170), outline=B, w=5)
        for d in (-1, 1):
            for j in range(3):
                tp.circle(x + d * 33, y - 8 + j * 15, 10, fill=(214, 206, 200), outline=B, w=3)
        tp.poly([(x - 28, y - 24), (x - 34, y - 58), (x - 15, y - 42), (x, y - 64), (x + 15, y - 42), (x + 34, y - 58), (x + 28, y - 24)], fill=(255, 206, 70), outline=B, w=5)
        for d in (-1, 1):
            tp.circle(x + d * 11, y - 3, 3.6, fill=B)
        if triste:
            tp.arc(x, y + 20, 10, 200, 340, 4, B)
            for d in (-1, 1):
                tp.line([(x + d * 17, y - 11), (x + d * 6, y - 16)], 4, B)
            q = (t * 0.7) % 1
            tp.ellipse(x + 11 - 3, y + 4 + 18 * q, x + 11 + 4, y + 13 + 18 * q, fill=(90, 160, 230))
        else:
            tp.arc(x, y + 8, 10, 20, 160, 4, B)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(90, 80, 130))
        tp.rect(34, 336, 446, 360, fill=(70, 50, 80))
        tp.rect(318, 116, 414, 246, fill=(60, 70, 110), outline=(190, 150, 80), w=7)
        tp.line([(366, 118), (366, 244)], 5, (190, 150, 80))
        for i in range(9):
            u = (t * 1.3 + i * 0.37) % 1
            x = 326 + (i * 29) % 82
            tp.line([(x, 124 + 104 * u), (x - 3, 136 + 104 * u)], 3, (150, 190, 240))
        cama(60, True)
        for a, b, r in ((190, 128, 18), (214, 118, 24), (240, 128, 18)):
            tp.circle(a, b + 2 * s, r + 3, fill=B)
        for a, b, r in ((190, 128, 18), (214, 118, 24), (240, 128, 18)):
            tp.circle(a, b + 2 * s, r, fill=(150, 156, 180))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(70, 50, 110))
        tp.poly([(262, 82), (330, 82), (420, 340), (200, 340)], fill=(100, 74, 150))
        tp.rect(34, 336, 446, 360, fill=(60, 36, 70))
        x = 306
        P.figura(tp, x, 352, 1.08, (220, 60, 90), pelo=(240, 236, 230), brazos=(74, 74), codos=(40, 40), boca=1.0, falda=None, largo=True, pant=(246, 236, 210), faja=(255, 206, 70), borde=B)
        y = 352 - 198 * 1.08
        for i, c in enumerate(((255, 206, 70), (90, 200, 220), (240, 110, 160))):
            z = P.giro(x + (i - 1) * 13, y + 10, 1, (i - 1) * 24 + 4 * s)
            tp.poly(P.suave([z(0, 0), z(9, -14), z(6, -34), z(0, -44), z(-6, -34), z(-9, -14)]), fill=c, outline=B, w=3)
        P.notas(tp, t, 54, 214, 126, 250, 6, (255, 206, 90), 1.0)
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            tp.arc(x - 24, 352 - 168, 40 + 60 * u, 150, 210, 5, (255, 226, 170))
        n = int(P.tramo(t, TT, "f", 3.0, 3.4) * 3000)
        tp.rect(48, 288, 200, 332, fill=WHITE, outline=B, w=5, r=9)
        tp.text(124, 310, "NOCHE %d" % max(1, n), "arialblack", 21, (120, 40, 140))
    else:
        tp.rect(34, 82, 446, 360, fill=(255, 226, 170))
        tp.rect(34, 336, 446, 360, fill=(200, 150, 100))
        tp.rect(290, 104, 414, 252, fill=(150, 214, 250), outline=(190, 150, 80), w=7)
        tp.circle(352, 172, 29, fill=(255, 220, 90))
        P.rayos(tp, 352, 172, 37, 52, 12, (255, 220, 90), t)
        P.figura(tp, 160, 354, 1.0, (120, 50, 150), pelo=(214, 206, 200), brazos=(130 + 8 * s, 130 - 8 * s), codos=(24, 24), boca=1.0, falda="larga", largo=True, borde=B)
        x, y = 160, 354 - 190
        tp.poly([(x - 28, y - 2), (x - 34, y - 36), (x - 15, y - 20), (x, y - 42), (x + 15, y - 20), (x + 34, y - 36), (x + 28, y - 2)], fill=(255, 206, 70), outline=B, w=5)
        P.notas(tp, t, 240, 420, 276, 330, 4, (190, 50, 140), 0.9)
""",size=76,sfx="magia",tit="El rey estaba tan triste que le recetaron un cantante 👑🎶",alts=("La misma música, todas las noches, diez años","Farinelli, el remedio del rey"),
 desc="Farinelli, el cantante más famoso del siglo XVIII, llegó a Madrid en 1737 llamado por la reina Isabel de Farnesio para animar a Felipe V, que sufría una melancolía profunda. La tradición dice que cada noche le cantaba el mismo puñado de arias, hasta la muerte del rey en 1746. Que lo haya curado es leyenda; que se quedó más de veinte años en España, no.",q="¿Qué canción te levanta a vos?",tags="#farinelli #opera #historia #musica #curiosidadesdeguitarra",tt={"f":"la reina llam","m":"Y que el rey"})

v(683,"La sinfonía de la ciudad sitiada","azul","epica",
 "¡Esta sinfonía se tocó en una ciudad sin comida! Leningrado, agosto de mil novecientos cuarenta y dos: casi un año sitiada. De la orquesta de la radio quedaban quince músicos. Buscaron soldados que supieran tocar, y muchos se desmayaban en los ensayos. ¡Y tocaron entera la Séptima de Shostakóvich! La radio la pasó para todos: hasta para el enemigo. ¿Qué música te da fuerza?",
 ["SINFONÍA EN","UNA CIUDAD","SIN COMIDA"],"Leningrado","sin comida","¿¡SIN COMIDA!?",
 [(None,101),("Buscaron",148),("La radio la",117)],[(None,"señala"),("sin comida","susto"),("Leningrado","explica"),("quince musicos","susto"),("Buscaron","explica"),("entera","festeja"),("La radio la","explica"),("Que musica","señala")],
 [("Leningrado","Buscaron","LENINGRADO, 1942:","QUEDABAN QUINCE"),("Buscaron","La radio la","TOCARON CASI","SIN FUERZAS"),("La radio la","Que musica","LA ESCUCHÓ","TODA LA CIUDAD")],
 ("Que musica","¿Qué música","te da fuerza?"),"izq","persiana","notas","""
    k = P.fase(t, TT, ("b", "r"), 2.3)
    B = (24, 34, 70)
    P.tit(tp, w, ("SOLO QUINCE", "¡UNO MÁS, MAESTRO!", "¡QUE ESCUCHEN TODOS!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def nieve(n):
        for i in range(n):
            x = 34 + (i * 157.3 + (i * i * 31.7) % 97 + 9 * math.sin(t + i)) % 412
            y = 86 + (i * 89.7 + (i * i * 17.3) % 71 + t * 40) % 268
            tp.circle(x, y, 3, fill=WHITE)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(130, 150, 184))
        for i, (x, h) in enumerate(((60, 120), (116, 160), (316, 150), (372, 110))):
            tp.rect(x, 340 - h, x + 50, 340, fill=(100, 112, 144), outline=B, w=4)
            for a in range(int(h / 32)):
                for b in range(2):
                    tp.rect(x + 9 + b * 20, 350 - h + a * 32, x + 20 + b * 20, 366 - h + a * 32, fill=(60, 70, 100))
            tp.poly([(x - 4, 342 - h), (x + 54, 342 - h), (x + 46, 334 - h), (x + 4, 334 - h)], fill=WHITE)
        tp.rect(178, 214, 304, 340, fill=(120, 130, 160), outline=B, w=4)
        tp.poly([(178, 214), (190, 170), (241, 146), (292, 170), (304, 214)], fill=(214, 180, 90), outline=B, w=5)
        tp.line([(241, 146), (241, 108)], 6, B)
        tp.rect(28, 336, 452, 360, fill=(230, 238, 248))
        for i in range(15):
            x = 52 + i * 27
            tp.circle(x, 306, 10, fill=(244, 206, 170), outline=B, w=3)
            tp.poly([(x - 11, 340), (x - 8, 318), (x + 8, 318), (x + 11, 340)], fill=((70, 80, 120), (110, 70, 80), (80, 100, 90))[i % 3], outline=B, w=3)
        nieve(26)
        tp.text(241, 246, "15", "arialblack", 44, WHITE)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(170, 160, 160))
        tp.rect(28, 326, 452, 360, fill=(120, 96, 90))
        P.figura(tp, 98, 352, 0.94, (60, 64, 84), pelo=(90, 80, 76), brazos=(60, 110), codos=(30, 20), boca=0.0, falda=None, largo=False, pant=(50, 54, 72), lentes=True, borde=B)
        a = 12 * math.sin(t * 3)
        tp.line([(158, 206), (186, 176 + a)], 4, WHITE)
        c = 5 * math.sin(t * 1.6)
        P.figura(tp, 250, 352, 0.92, (90, 104, 80), pelo=(60, 44, 36), brazos=(-115, 98), codos=(-5, 70), boca=0.1, falda=None, largo=False, pant=(80, 92, 70), panio=None, sombrero=(90, 104, 80), borde=B)
        P.trompeta(tp, 250 + 99, 352 - 149, 0.6, (240, 200, 90), B, -7 + 0.4 * c)
        z = P.giro(384, 344, 1, 0)
        tp.ellipse(334, 318, 414, 348, fill=(110, 70, 80), outline=B, w=5)
        tp.circle(424, 326, 20, fill=(244, 206, 170), outline=B, w=5)
        tp.poly([(414, 308), (438, 308), (445, 326), (438, 340), (434, 318)], fill=(90, 60, 40), outline=B, w=3)
        tp.line([(411, 326), (420, 326)], 3, B)
        for i in range(4):
            q = t * 3 + i * 1.57
            tp.poly([(400 + 32 * math.cos(q) + d, 292 + 10 * math.sin(q) + e_) for d, e_ in ((0, -6), (2, -2), (6, 0), (2, 2), (0, 6), (-2, 2), (-6, 0), (-2, -2))], fill=(255, 220, 90), outline=B, w=2)
        P.notas(tp, t, 330, 440, 126, 250, 4, (40, 70, 160), 0.9)
    else:
        tp.rect(28, 82, 452, 360, fill=(70, 90, 140))
        tp.rect(28, 326, 452, 360, fill=(226, 234, 246))
        nieve(18)
        tp.line([(130, 330), (130, 146)], 13, B)
        tp.line([(130, 330), (130, 146)], 6, (150, 160, 180))
        for d in (-1, 1):
            tp.poly([(130 + d * 8, 146), (130 + d * 58, 116), (130 + d * 58, 186), (130 + d * 8, 158)], fill=(190, 198, 214), outline=B, w=5)
            for i in range(3):
                u = (t * 1.0 + i / 3) % 1
                if d > 0 or u < 0.3:
                    tp.arc(130 + d * 58, 150, 14 + 54 * u, -46 if d > 0 else 134, 46 if d > 0 else 226, 5, (255, 220, 110))
        for i in range(4):
            x = 54 + i * 34 + (24 if i > 1 else 0)
            P.monigote(tp, x, 350, 0.42, ((200, 70, 80), (80, 140, 190), (220, 160, 70), (110, 160, 110))[i], (70, 50, 40), (244, 206, 170), brazos=(30, 30), boca=1, borde=B, pant=(60, 60, 90))
        for i in range(5):
            tp.poly(P.suave([(290 + a + (i % 2) * 14, 318 - i * 16 + b) for a, b in ((-18, 0), (-12, -8), (12, -8), (18, 0), (12, 8), (-12, 8))]), fill=(190, 160, 110), outline=B, w=3)
        for i, x in enumerate((358, 412)):
            tp.poly([(x - 20, 350), (x - 16, 312), (x + 16, 312), (x + 20, 350)], fill=(110, 116, 110), outline=B, w=4)
            tp.circle(x, 294, 17, fill=(244, 206, 170), outline=B, w=4)
            tp.poly([(x - 21, 292), (x - 17, 274), (x, 268), (x + 17, 274), (x + 21, 292)], fill=(90, 96, 92), outline=B, w=4)
            for d in (-1, 1):
                tp.circle(x + d * 6, 297, 2.4, fill=B)
            tp.ellipse(x - 4, 302, x + 4, 308, fill=B)
        P.notas(tp, t, 210, 430, 126, 236, 6, (255, 220, 110), 0.9)
""",size=78,sfx="boom",tit="Tocaron una sinfonía entera en una ciudad sin comida ❄️🎻",alts=("La orquesta de los quince","La música que cruzó el frente"),
 desc="El 9 de agosto de 1942 se tocó en Leningrado la Séptima Sinfonía de Dmitri Shostakóvich, con la ciudad sitiada desde septiembre de 1941. De la Orquesta de la Radio, dirigida por Karl Eliasberg, quedaban unos quince músicos; sumaron a soldados que sabían tocar. Muchos se desmayaban por el hambre y tres murieron durante los ensayos. El concierto se transmitió a toda la ciudad y al frente.",q="¿Qué música te da fuerza?",tags="#shostakovich #leningrado #historia #orquesta #curiosidadesdeguitarra",tt={"b":"Buscaron","r":"La radio la"})

v(684,"La canción que arrancó una revolución","rojo","folk",
 "¡Una canción en la radio arrancó una revolución! Portugal, veinticinco de abril de mil novecientos setenta y cuatro, pasada la medianoche. Suena Grândola, Vila Morena, de Zeca Afonso. ¡Era la señal secreta para que salieran los soldados! Los locutores no tenían idea. Cayó una dictadura de más de cuarenta años, y la gente puso claveles en los fusiles. ¿Qué canción te cambió la vida?",
 ["UNA CANCIÓN","ARRANCÓ UNA","REVOLUCIÓN"],"Portugal","revolucion","¿¡UNA CANCIÓN!?",
 [(None,117),("Era la senal",97),("Cayo una",98)],[(None,"señala"),("revolucion","susto"),("Portugal","explica"),("Suena","explica"),("Era la senal","susto"),("Los locutores","explica"),("claveles","festeja"),("Que cancion","señala")],
 [("Portugal","Era la senal","LISBOA, 1974:","SUENA LA RADIO"),("Era la senal","Cayo una","¡ERA LA CLAVE","SECRETA!"),("Cayo una","Que cancion","LA REVOLUCIÓN DE","LOS CLAVELES")],
 ("Que cancion","¿Qué canción te","cambió la vida?"),"der","circulo","luces","""
    k = P.fase(t, TT, ("e", "c"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("SUENA A MEDIANOCHE", "¡ES LA SEÑAL!", "FLORES, NO BALAS")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def clavel(x, y, e, a=0):
        z = P.giro(x, y, e, a)
        tp.line([z(0, 0), z(0, 40)], 6 * e, (60, 140, 80))
        tp.poly([z(0, 20), z(17, 8), z(5, 28)], fill=(60, 140, 80))
        P0 = []
        for i in range(18):
            q = i * math.pi / 9
            r = 20 if i % 2 else 15
            P0.append(z(r * math.cos(q), -6 + r * math.sin(q)))
        tp.poly(P0, fill=(226, 40, 60), outline=B, w=4 * e)
        for i in range(5):
            q = i * 1.257 + 0.4
            tp.arc(*z(8 * math.cos(q), -6 + 8 * math.sin(q)), 5 * e, 0, 200, 2.4 * e, (150, 20, 40))
        tp.poly([z(-9, 8), z(9, 8), z(5, 20), z(-5, 20)], fill=(60, 140, 80), outline=B, w=3 * e)

    def soldado(x, y, e, d=1, boca=0.4):
        P.figura(tp, x, y, e, (110, 124, 84), pelo=(60, 44, 36), brazos=(24, 60), codos=(24, 30), boca=boca, falda=None, largo=False, pant=(96, 110, 74), borde=B)
        q = y - 178 * e
        tp.poly([(x - 34 * e, q - 6 * e), (x - 30 * e, q - 34 * e), (x, q - 46 * e), (x + 30 * e, q - 34 * e), (x + 34 * e, q - 6 * e)], fill=(96, 110, 74), outline=B, w=5 * e)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(40, 46, 90))
        for i in range(12):
            tp.circle(58 + (i * 71) % 370, 92 + (i * 37) % 110, 2, fill=WHITE)
        tp.rect(44, 316, 446, 360, fill=(120, 74, 56))
        tp.rect(66, 198, 290, 322, fill=(170, 100, 60), outline=B, w=6, r=12)
        tp.circle(130, 262, 44, fill=(230, 200, 150), outline=B, w=5)
        for i in range(-3, 4):
            q = math.sqrt(max(0, 40 ** 2 - (i * 12) ** 2))
            tp.line([(130 + i * 12, 262 - q), (130 + i * 12, 262 + q)], 3, (150, 100, 70))
        tp.rect(188, 220, 274, 254, fill=(255, 236, 170), outline=B, w=4)
        x = 196 + 70 * (0.5 + 0.5 * math.sin(t))
        tp.line([(x, 222), (x, 252)], 4, (220, 50, 40))
        for x in (206, 256):
            tp.circle(x, 286, 14, fill=(240, 220, 180), outline=B, w=4)
        tp.circle(372, 172, 58, fill=WHITE, outline=B, w=7)
        for i in range(12):
            a = i * math.pi / 6
            tp.line([(372 + 44 * math.sin(a), 172 - 44 * math.cos(a)), (372 + 51 * math.sin(a), 172 - 51 * math.cos(a))], 4, B)
        for a, r, g in ((10, 30, 8), (120, 42, 6)):
            q = math.radians(a)
            tp.line([(372, 172), (372 + r * math.sin(q), 172 - r * math.cos(q))], g, B)
        tp.circle(372, 172, 6, fill=(220, 50, 40))
        tp.text(372, 266, "00:20", "arialblack", 31, (255, 220, 110))
        P.notas(tp, t, 80, 280, 126, 176, 4, (255, 220, 110), 0.9)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(50, 60, 90))
        tp.rect(44, 320, 446, 360, fill=(70, 70, 80))
        soldado(110, 354, 0.94, boca=1.0)
        soldado(212, 354, 0.94, boca=1.0)
        o = 2 * math.sin(t * 22)
        tp.rect(270, 246 + o, 440, 318 + o, fill=(96, 110, 74), outline=B, w=6, r=6)
        tp.poly([(296, 246 + o), (312, 206 + o), (394, 206 + o), (410, 246 + o)], fill=(110, 124, 84), outline=B, w=6)
        tp.rect(330, 216 + o, 376, 238 + o, fill=(190, 220, 236), outline=B, w=4)
        for i in range(3):
            tp.circle(302 + i * 53, 322, 23, fill=(40, 40, 46), outline=B, w=5)
            tp.circle(302 + i * 53, 322, 9, fill=(150, 156, 160))
        tp.circle(432, 274 + o, 7, fill=(255, 240, 150), outline=B, w=3)
        tp.text(346, 142 + 4 * s, "¡AHORA!", "arialblack", 34, (255, 220, 110))
        P.nota(tp, 160, 150 + 4 * s, 1.1, (255, 220, 110))
    else:
        tp.rect(44, 82, 446, 360, fill=(190, 226, 246))
        for i in range(4):
            tp.rect(44 + i * 101, 206 + (i % 2) * 18, 145 + i * 101, 340, fill=((250, 220, 160), (240, 180, 160), (214, 226, 180), (250, 236, 200))[i], outline=B, w=3)
        tp.rect(44, 336, 446, 360, fill=(160, 150, 150))
        for i, (x, a) in enumerate(((130, -8), (245, 0), (360, 8))):
            z = P.giro(x, 372, 1, a + 2 * math.sin(t * 2 + i))
            q0, q1 = z(-15, -120), z(15, -120)
            b0, b1 = z(-19, -14), z(19, -14)
            tp.poly([q0, q1, (b1[0], 360), (b0[0], 360)], fill=(150, 96, 60), outline=B, w=5)
            tp.line([z(0, -112), z(0, -206)], 17, B)
            tp.line([z(0, -112), z(0, -206)], 9, (120, 126, 140))
            q = z(0, -238)
            clavel(q[0], q[1], 1.12, a)
        for i in range(8):
            u = (t * 0.3 + i / 8) % 1
            z = P.giro(60 + i * 52 + 10 * math.sin(t * 2 + i), 90 + 240 * u, 1, t * 90 + i * 40)
            tp.ellipse(z(0, 0)[0] - 5, z(0, 0)[1] - 3, z(0, 0)[0] + 5, z(0, 0)[1] + 3, fill=(226, 60, 80))
""",size=80,sfx="chime",tit="Esta canción fue la señal para hacer una revolución 🌹📻",alts=("Los locutores no sabían lo que estaban pasando","La canción que tumbó una dictadura"),
 desc="Pasada la medianoche del 25 de abril de 1974, Rádio Renascença emitió «Grândola, Vila Morena», de José «Zeca» Afonso. Era la contraseña para que el Movimiento de las Fuerzas Armadas pusiera en marcha el plan que terminó con la dictadura portuguesa. Se la recuerda como la Revolución de los Claveles, por las flores que la gente les puso a los soldados.",q="¿Qué canción te cambió la vida?",tags="#portugal #grandola #claveles #historia #curiosidadesdeguitarra",tt={"e":"Era la señal","c":"Cayó una"})

v(685,"La actriz y el pianista que ayudaron a inventar el Bluetooth","turquesa","lofi",
 "¡Una estrella de Hollywood y un pianista patentaron una idea que hoy usa tu Bluetooth! Hedy Lamarr y George Antheil, mil novecientos cuarenta y dos. Querían torpedos que nadie pudiera interferir: la señal saltaba entre ochenta y ocho frecuencias, ¡como las teclas del piano!, con un rollo de pianola. La marina no los tomó en serio. ¿Tus auriculares tienen cable?",
 ["UNA ACTRIZ Y","UN PIANISTA EN","TU BLUETOOTH"],"Hedy","un pianista","¿¡UN PIANISTA!?",
 [(None,104),("Querian",127),("La marina",111)],[(None,"señala"),("un pianista","susto"),("Hedy","explica"),("Querian","explica"),("como las teclas","festeja"),("La marina","susto"),("Tus auri","señala")],
 [("Hedy","Querian","LAMARR Y ANTHEIL,","AÑO 1942"),("Querian","La marina","88 FRECUENCIAS,","COMO LAS TECLAS"),("La marina","Tus auri","LA MARINA","NO LES CREYÓ")],
 ("Tus auri","¿Tus auriculares","tienen cable?"),"izq","barrido","luces","""
    k = P.fase(t, TT, ("q", "l"), 2.3)
    B = (24, 60, 66)
    P.tit(tp, w, ("LA IDEA SECRETA", "¡SALTA, SALTA!", "¿UN PIANO EN EL MAR?")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def torpedo(x, y, e, c=(150, 164, 176)):
        a = t * 14
        for i in range(3):
            q = 20 * math.sin(a + i * 2.1) * e
            tp.poly([(x - 92 * e, y), (x - 106 * e, y - q - 4 * e), (x - 98 * e, y - q)], fill=(214, 170, 70), outline=B, w=3 * e)
        tp.poly([(x - 90 * e, y - 6 * e), (x - 100 * e, y - 26 * e), (x - 66 * e, y - 18 * e), (x - 66 * e, y + 18 * e), (x - 100 * e, y + 26 * e), (x - 90 * e, y + 6 * e)], fill=(220, 80, 60), outline=B, w=4 * e)
        tp.poly(P.suave([(x - 88 * e, y), (x - 70 * e, y - 21 * e), (x + 44 * e, y - 24 * e), (x + 78 * e, y - 13 * e), (x + 90 * e, y), (x + 78 * e, y + 13 * e), (x + 44 * e, y + 24 * e), (x - 70 * e, y + 21 * e)]), fill=c, outline=B, w=5 * e)
        tp.line([(x + 34 * e, y - 22 * e), (x + 34 * e, y + 22 * e)], 4 * e, B)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(250, 232, 200))
        tp.rect(44, 330, 446, 360, fill=(206, 160, 120))
        P.figura(tp, 118, 354, 1.0, (220, 60, 90), pelo=(40, 28, 30), brazos=(24, 64), codos=(40, 24), boca=0.7, falda="larga", largo=True, borde=B)
        tp.circle(118 - 21, 354 - 160, 4, fill=(255, 220, 110), outline=B, w=2)
        tp.circle(118 + 21, 354 - 160, 4, fill=(255, 220, 110), outline=B, w=2)
        P.figura(tp, 384, 354, 1.0, (60, 80, 120), pelo=(180, 140, 80), brazos=(64, 24), codos=(24, 40), boca=0.7, falda=None, largo=False, pant=(50, 60, 90), borde=B)
        tp.rect(176, 176, 326, 292, fill=(70, 130, 170), outline=B, w=6, r=6)
        for i in range(3):
            tp.line([(190, 204 + i * 32), (312, 204 + i * 32)], 1.6, (130, 180, 210))
        tp.poly(P.suave([(196, 232), (206, 222), (270, 221), (292, 232), (270, 243), (206, 242)]), outline=WHITE, w=4)
        for i in range(6):
            tp.line([(212 + i * 16, 222), (212 + i * 16, 242)], 2.4, WHITE)
        tp.poly([(196, 232), (186, 218), (186, 246)], outline=WHITE, w=4)
        tp.text(251, 194, "SECRETO", "arialblack", 16, WHITE)
        P.nota(tp, 214, 280, 0.62, WHITE)
        P.nota(tp, 286, 280, 0.62, WHITE)
        P.nota(tp, 251, 140 + 4 * s, 1.0, (0, 130, 140))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(30, 90, 120))
        n = int(t * 3.4)
        pos = [(i * 7 + (i * i) % 5 * 3) % 16 for i in range(n, n + 7)]
        for i in range(6):
            x0, x1 = 66 + i * 60, 66 + (i + 1) * 60
            y = 112 + (pos[i] % 8) * 15
            tp.line([(x0, y), (x0 + 48, y)], 11, (255, 220, 90))
            if i < 5:
                y2 = 112 + (pos[i + 1] % 8) * 15
                tp.line([(x0 + 50, y), (x1 - 2, y2)], 3, (150, 200, 210))
        P.teclado(tp, 60, 252, 430, 344, 16, [pos[5]], (255, 220, 90), B)
    else:
        tp.rect(44, 82, 446, 360, fill=(120, 190, 220))
        for i in range(9):
            tp.arc(62 + i * 46, 296 + 4 * math.sin(t * 3 + i), 24, 180, 360, 5, WHITE)
        tp.rect(44, 300, 446, 360, fill=(40, 110, 150))
        for x, c in ((126, (60, 80, 130)), (244, (60, 80, 130))):
            P.figura(tp, x, 372 - 14, 1.0, WHITE, pelo=(150, 140, 130), brazos=(30, 30), codos=(50, 50), boca=-0.5, falda=None, largo=False, pant=WHITE, borde=B)
            y = 358 - 180
            tp.ellipse(x - 34, y - 34, x + 34, y - 8, fill=WHITE, outline=B, w=5)
            tp.poly([(x - 24, y - 6), (x - 26, y - 18), (x + 26, y - 18), (x + 24, y - 6), (x, y)], fill=c, outline=B, w=4)
            tp.circle(x, y - 14, 5, fill=(255, 206, 70))
            for i in range(3):
                tp.circle(x, 358 - 118 + i * 17, 4, fill=(255, 206, 70), outline=B, w=2)
        x, y = 370, 330 + 4 * s
        torpedo(x - 6, y, 0.6)
        tp.poly([(334, y - 14), (334, y - 72), (352, y - 104), (392, y - 104), (404, y - 72), (404, y - 14)], fill=(110, 70, 50), outline=B, w=5)
        P.teclado(tp, 326, y - 64, 412, y - 40, 7, [int(t * 6) % 7], (255, 220, 90), B)
        P.nota(tp, 330, 190 + 5 * s, 0.9, (30, 90, 120))
        P.nota(tp, 420, 164 - 5 * s, 0.8, (30, 90, 120))
""",size=70,sfx="magia",tit="Una actriz y un pianista, en el origen de tu Bluetooth 🎹📡",alts=("88 teclas contra los torpedos","La patente más rara de Hollywood"),
 desc="En 1942, la actriz Hedy Lamarr y el compositor George Antheil patentaron un sistema para guiar torpedos sin que el enemigo pudiera interferir la señal: saltaba entre 88 frecuencias, sincronizada con rollos como los de una pianola. La marina no lo usó entonces, pero el salto de frecuencias es la base de tecnologías como el Bluetooth. En 1997 les dieron un premio por la idea.",q="¿Tus auriculares tienen cable?",tags="#hedylamarr #bluetooth #piano #inventos #curiosidadesdeguitarra",tt={"q":"Quer","l":"La marina"})

v(686,"La canción que escuchaban los dos bandos","pizarra","vals",
 "¡En plena guerra, los dos bandos escuchaban la misma canción! Lili Marleen, cantada por Lale Andersen. En mil novecientos cuarenta y uno la radio de Belgrado la empezó a pasar todas las noches, casi a las diez. ¿Por qué? Tenían pocos discos. Los soldados alemanes la adoraban, ¡y del otro lado, los aliados sintonizaban la misma radio! ¿Qué canción te calma a vos?",
 ["DOS BANDOS","EN GUERRA, LA","MISMA CANCIÓN"],"Lili","los dos","¿¡LOS DOS!?",
 [(None,124),("En mil nov",117),("Los soldados",148)],[(None,"señala"),("los dos","susto"),("Lili","explica"),("En mil nov","explica"),("Por que","explica"),("Los soldados","explica"),("la misma radio","festeja"),("Que cancion","señala")],
 [("Lili","En mil nov","LILI MARLEEN,","LALE ANDERSEN"),("En mil nov","Los soldados","TODAS LAS NOCHES,","CASI A LAS 22"),("Los soldados","Que cancion","LA ESCUCHABAN","LOS ENEMIGOS")],
 ("Que cancion","¿Qué canción","te calma a vos?"),"der","fundido","hojas","""
    k = P.fase(t, TT, ("r", "s"), 2.3)
    P.tit(tp, w, ("BAJO EL FAROL", "OTRA VEZ LA MISMA", "¡SHHH, ESCUCHEN!")[k], AC, m=46)
    B = TIZA
    s = math.sin(t * 2.4)
    if k == 0:
        tp.poly([(150, 148), (210, 148), (300, 346), (60, 346)], fill=(92, 116, 88))
        tp.line([(180, 346), (180, 156)], 9, TIZA)
        tp.line([(160, 346), (200, 346)], 9, TIZA)
        tp.poly([(158, 118), (202, 118), (194, 154), (166, 154)], fill=(255, 226, 130), outline=TIZA, w=5)
        tp.poly([(152, 118), (180, 92), (208, 118)], fill=(120, 140, 130), outline=TIZA, w=5)
        P.figura(tp, 262, 350, 0.98, (190, 70, 70), pelo=(214, 170, 90), brazos=(26, 26), codos=(66, 66), boca=0.9, falda="larga", largo=True, sombrero=(150, 60, 70), borde=B)
        P.notas(tp, t, 330, 432, 128, 300, 5, (255, 220, 130), 1.0)
        for i in range(3):
            tp.arc(180, 136, 34 + i * 10, 200, 340, 3, (255, 226, 130))
    elif k == 1:
        a = t * 3
        tp.rect(56, 218, 300, 346, fill=(120, 90, 66), outline=TIZA, w=6, r=8)
        P.disco(tp, 158, 236, 74, (240, 120, 90), t, 0.8)
        tp.line([(270, 178), (262, 214), (212, 236)], 8, TIZA)
        tp.circle(270, 176, 11, fill=(120, 140, 130), outline=TIZA, w=4)
        n = 1 + int(P.tramo(t, TT, "r", 3.0, 3.0) * 60)
        for i in range(2):
            tp.poly([(326 + i * 5, 260 - i * 7), (424 + i * 5, 260 - i * 7), (424 + i * 5, 346 - i * 7), (326 + i * 5, 346 - i * 7)], fill=(210, 200, 170), outline=(70, 90, 80), w=4)
        tp.text(378, 292, "NOCHE", "arialblack", 17, (60, 80, 70))
        tp.text(378, 320, str(n), "arialblack", 33, (190, 60, 50))
        tp.rect(318, 122, 440, 170, fill=(40, 58, 52), outline=TIZA, w=5, r=8)
        tp.text(379, 146, "21:57", "arialblack", 29, (255, 220, 130))
        P.notas(tp, t, 60, 250, 126, 160, 4, (255, 220, 130), 0.8)
    else:
        for x, c, c2, d in ((104, (120, 140, 130), (150, 166, 156), 1), (376, (190, 170, 110), (214, 196, 140), -1)):
            y = 262
            tp.poly([(x - 44, 344), (x - 36, y + 34), (x + 36, y + 34), (x + 44, 344)], fill=c, outline=TIZA, w=5)
            tp.circle(x, y, 38, fill=(240, 200, 164), outline=TIZA, w=5)
            if d > 0:
                tp.poly([(x - 44, y - 4), (x - 38, y - 36), (x, y - 50), (x + 38, y - 36), (x + 44, y - 4), (x + 34, y - 12), (x - 34, y - 12)], fill=c2, outline=TIZA, w=5)
            else:
                tp.ellipse(x - 58, y - 26, x + 58, y - 8, fill=c2, outline=TIZA, w=5)
                tp.poly([(x - 34, y - 20), (x - 26, y - 44), (x + 26, y - 44), (x + 34, y - 20)], fill=c2, outline=TIZA, w=5)
            for e in (-1, 1):
                tp.arc(x + e * 14, y + 4, 7, 20, 160, 4, (50, 60, 56))
            tp.arc(x, y + 14, 11, 20, 160, 4, (50, 60, 56))
        x, y = 240, 236
        tp.line([(x, 344), (x, y + 38)], 7, TIZA)
        tp.rect(x - 52, y - 32, x + 52, y + 42, fill=(150, 90, 60), outline=TIZA, w=5, r=9)
        tp.circle(x - 20, y + 5, 23, fill=(230, 200, 150), outline=TIZA, w=4)
        for i in range(-2, 3):
            tp.line([(x - 20 + i * 8, y - 11), (x - 20 + i * 8, y + 21)], 3, (130, 90, 60))
        tp.circle(x + 28, y - 8, 9, fill=(255, 220, 130), outline=TIZA, w=3)
        tp.circle(x + 28, y + 20, 9, fill=(230, 200, 150), outline=TIZA, w=3)
        for d in (-1, 1):
            for i in range(3):
                u = (t * 0.8 + i / 3) % 1
                r = 60 + 34 * u
                tp.arc(x, y, r, -28 if d > 0 else 152, 28 if d > 0 else 208, 5, (255, 220, 130))
        P.nota(tp, 190, 160 + 5 * s, 1.0, (255, 220, 130))
        P.nota(tp, 290, 160 - 5 * s, 1.0, (255, 220, 130))
""",size=78,sfx="chime",tit="En plena guerra, los dos bandos escuchaban esta canción 📻🕊️",alts=("El disco que sobraba en una radio","Lili Marleen, la canción sin frontera"),
 desc="«Lili Marleen», grabada por Lale Andersen en 1939, se hizo famosa cuando la radio militar alemana de Belgrado la empezó a pasar cada noche, a eso de las 21:57, en 1941. La señal llegaba muy lejos, y también la escuchaban los soldados aliados. Después hubo versiones en inglés y en muchos otros idiomas.",q="¿Qué canción te calma a vos?",tags="#lilimarleen #radio #historia #musica #curiosidadesdeguitarra",tt={"r":"En mil nov","s":"Los soldados"})

v(687,"El país que se liberó cantando","azul","epica",
 "¡Este país se liberó cantando! Estonia era parte de la Unión Soviética, y sus canciones patrióticas estaban prohibidas. En mil novecientos ochenta y ocho, la gente se juntó de noche a cantarlas igual. Una vez fueron casi trescientos mil, ¡en un país de un millón y medio! Tres años después, Estonia era independiente. Le dicen la Revolución Cantada. ¿Qué canción une a tu país?",
 ["ESTE PAÍS","SE LIBERÓ","¡CANTANDO!"],"Estonia","libero cantando","¿¡CANTANDO!?",
 [(None,103),("En mil nov",89),("Tres anos",112)],[(None,"señala"),("libero cantando","susto"),("Estonia","explica"),("prohibidas","susto"),("En mil nov","explica"),("Una vez","festeja"),("Tres anos","festeja"),("Que cancion","señala")],
 [("Estonia","En mil nov","CANCIONES","PROHIBIDAS"),("En mil nov","Tres anos","1988: CASI","300 MIL VOCES"),("Tres anos","Que cancion","LA REVOLUCIÓN","CANTADA")],
 ("Que cancion","¿Qué canción","une a tu país?"),"izq","persiana","luces","""
    k = P.fase(t, TT, ("n", "i"), 2.3)
    B = (24, 34, 70)
    P.tit(tp, w, ("¡PROHIBIDO!", "TODOS A CANTAR", "¡LIBRES!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def bandera(x, y, e, fase=0.0):
        tp.line([(x, y), (x, y - 118 * e)], 7 * e, B)
        n = 8
        for i, c in enumerate(((50, 120, 220), (30, 30, 36), WHITE)):
            a = [(x + j * 11 * e, y - (118 - i * 18) * e + 5 * e * math.sin(t * 5 + j * 0.8 + fase)) for j in range(n)]
            b = [(q, r + 18 * e) for q, r in a]
            tp.poly(a + b[::-1], fill=c)
        a = [(x + j * 11 * e, y - 118 * e + 5 * e * math.sin(t * 5 + j * 0.8 + fase)) for j in range(n)]
        b = [(q, r + 54 * e) for q, r in a]
        tp.poly(a + b[::-1], outline=B, w=4 * e)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(200, 206, 220))
        tp.rect(28, 330, 452, 360, fill=(150, 156, 176))
        P.figura(tp, 124, 354, 1.0, (70, 130, 200), pelo=(230, 200, 120), brazos=(-20, -20), codos=(-60, -60), boca=0.0, falda=None, largo=False, pant=(60, 70, 110), borde=B)
        x, y = 124, 354 - 157
        tp.poly([(x - 23, y + 1), (x + 23, y + 1), (x + 23, y + 17), (x - 23, y + 17)], fill=(220, 60, 60), outline=B, w=4)
        tp.poly([(238, 112), (408, 112), (408, 324), (238, 324)], fill=(255, 250, 236), outline=B, w=6)
        for i in range(4):
            y = 144 + i * 46
            for j in range(4):
                tp.line([(254, y + j * 7), (392, y + j * 7)], 2, (120, 130, 150))
            for j in range(4):
                tp.ellipse(266 + j * 34, y + 6 + (i * 3 + j * 5) % 14, 278 + j * 34, y + 15 + (i * 3 + j * 5) % 14, fill=B)
        tp.circle(323, 218, 76 + 3 * s, outline=(220, 50, 50), w=15)
        tp.line([(269, 164), (377, 272)], 15, (220, 50, 50))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(50, 60, 120))
        for i in range(16):
            tp.circle(40 + (i * 89.7) % 400, 90 + (i * 37.3) % 60, 2, fill=WHITE)
        tp.poly([(84, 208), (112, 146), (240, 118), (368, 146), (396, 208)], fill=(230, 226, 240), outline=B, w=6)
        tp.poly([(112, 208), (134, 164), (240, 142), (346, 164), (368, 208)], fill=(250, 220, 150))
        for i in range(9):
            P.monigote(tp, 140 + i * 25, 208, 0.21, ((220, 80, 90), (80, 150, 210), WHITE)[i % 3], (120, 80, 50), (244, 206, 170), brazos=(30, 30), boca=1, borde=B, pant=(60, 60, 90))
        for f in range(4):
            n = 15 - f
            e = 13 + f * 2.6
            for i in range(n):
                x = 28 + (i + 0.5) * 424 / n
                y = 238 + f * 30 + 3 * math.sin(t * 3 + i * 0.7 + f)
                tp.rect(x - e, y + e * 0.7, x + e, 360, fill=((220, 80, 90), (80, 150, 210), (250, 200, 90), (110, 180, 120), (180, 110, 190))[(i * 2 + f) % 5], outline=B, w=2, r=5)
                tp.circle(x, y, e * 0.86, fill=((244, 206, 170), (226, 180, 140))[(i + f) % 2], outline=B, w=3)
                tp.ellipse(x - e * 0.26, y + e * 0.1, x + e * 0.26, y + e * 0.56, fill=(120, 40, 50))
        P.notas(tp, t, 50, 430, 126, 200, 6, (255, 220, 110), 0.8)
    else:
        tp.rect(28, 82, 452, 360, fill=(190, 226, 250))
        tp.circle(372, 140, 30, fill=(255, 220, 90))
        P.rayos(tp, 372, 140, 38, 52, 12, (255, 220, 90), t)
        tp.rect(28, 320, 452, 360, fill=(120, 190, 110))
        bandera(230, 330, 1.8)
        for i, (x, c, p_) in enumerate(((86, (220, 80, 90), (120, 80, 50)), (164, (250, 200, 90), (230, 200, 120)), (330, (110, 180, 120), (70, 50, 40)), (400, (180, 110, 190), (200, 150, 90)))):
            y = 354 - 8 * abs(math.sin(t * 5 + i))
            P.monigote(tp, x, y, 0.9, c, p_, (244, 206, 170), brazos=(150, 150), boca=1, borde=B, pant=(60, 70, 110))
""",size=80,sfx="chime",tit="Este país se liberó cantando 🇪🇪🎶",alts=("Trescientas mil personas y una canción prohibida","La revolución que se hizo a coro"),
 desc="Entre 1987 y 1991, los estonios se juntaron a cantar canciones patrióticas que la Unión Soviética prohibía. En 1988, los encuentros en el predio del Festival de la Canción de Tallin reunieron multitudes: se habla de hasta 300.000 personas, aunque esa cifra se discute. Estonia recuperó la independencia en agosto de 1991. Se la conoce como la Revolución Cantada.",q="¿Qué canción une a tu país?",tags="#estonia #revolucioncantada #historia #coro #curiosidadesdeguitarra",tt={"n":"En mil nov","i":"Tres a"})

v(688,"El violín con corneta","naranja","folk",
 "¡Este violín tiene una corneta en lugar de caja! Se llama violín Stroh, por el ingeniero que lo patentó en mil ochocientos noventa y nueve. ¿Para qué? Los primeros grabadores no tenían micrófono: el sonido entraba por una bocina, y el violín común casi no se oía. La corneta apuntaba derecho. ¡Problema resuelto! Todavía se toca en Rumania. ¿Lo cambiarías por tu guitarra?",
 ["UN VIOLÍN","CON CORNETA","¡DE METAL!"],"Se llama","una corneta","¿¡UNA CORNETA!?",
 [(None,80),("Para que",87),("La corneta",110)],[(None,"señala"),("una corneta","susto"),("Se llama","explica"),("Para que","explica"),("casi no","susto"),("La corneta","festeja"),("Todavia","explica"),("Lo cambiarias","señala")],
 [("Se llama","Para que","AUGUSTUS STROH,","AÑO 1899"),("Para que","La corneta","SIN MICRÓFONO,","NO SE OÍA"),("La corneta","Lo cambiarias","EL SONIDO VA","DERECHITO")],
 ("Lo cambiarias","¿Lo cambiarías","por tu guitarra?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("m", "c"), 2.3)
    B = (80, 40, 16)
    P.tit(tp, w, ("¿Y LA CAJA?", "¿QUÉ? ¡NO TE OIGO!", "¡AHORA SÍ!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def stroh(z, e):
        tp.poly([z(-5, 60), z(5, 60), z(5, -150), z(-5, -150)], fill=(130, 70, 40), outline=B, w=4 * e)
        tp.poly([z(-9, 40), z(9, 40), z(7, -96), z(-7, -96)], fill=(40, 30, 30), outline=B, w=3 * e)
        tp.circle(*z(0, -158), 10 * e, fill=(130, 70, 40), outline=B, w=4 * e)
        for i in range(2):
            for d in (-1, 1):
                tp.line([z(0, -132 - i * 12), z(d * 15, -132 - i * 12)], 5 * e, B)
        tp.circle(*z(0, 30), 19 * e, fill=(210, 214, 224), outline=B, w=4 * e)
        tp.circle(*z(0, 30), 8 * e, fill=(150, 156, 170), outline=B, w=3 * e)
        c = [(16, 30), (48, 26), (82, 4), (108, -34)]
        r = [5, 9, 19, 37]
        izq, der = [], []
        for j, (a, b) in enumerate(c):
            p0 = c[max(0, j - 1)]
            p1 = c[min(3, j + 1)]
            dx, dy = p1[0] - p0[0], p1[1] - p0[1]
            q = math.hypot(dx, dy)
            izq.append((a + dy / q * r[j], b - dx / q * r[j]))
            der.append((a - dy / q * r[j], b + dx / q * r[j]))
        tp.poly([z(*p_) for p_ in izq] + [z(*p_) for p_ in der[::-1]], fill=(222, 226, 236), outline=B, w=5 * e)
        a0, a1 = izq[-1], der[-1]
        m_ = ((a0[0] + a1[0]) / 2, (a0[1] + a1[1]) / 2)
        ux, uy = (a1[0] - a0[0]) / 2, (a1[1] - a0[1]) / 2
        nx, ny = -uy * 0.34, ux * 0.34
        tp.poly([z(m_[0] + ux * math.cos(q) + nx * math.sin(q), m_[1] + uy * math.cos(q) + ny * math.sin(q)) for q in [j * math.pi / 9 for j in range(18)]], fill=(150, 156, 170), outline=B, w=4 * e)
        for i in range(4):
            tp.line([z(-4.5 + i * 3, 44), z(-3 + i * 2, -140)], 1.6 * e, (250, 246, 236))
        tp.poly([z(-13, 58), z(13, 58), z(11, 70), z(-11, 70)], fill=(40, 30, 30), outline=B, w=3 * e)
        return z(*m_)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(255, 236, 200))
        stroh(P.giro(196, 268, 1.02, 8 + 2 * s), 1.02)
        a = 26 * math.sin(t * 3)
        tp.line([(92 + a, 322), (282 + a, 276)], 9, B)
        tp.line([(92 + a, 322), (282 + a, 276)], 4, (240, 226, 190))
        tp.text(366, 330, "¡TURUTÚ!", "arialblack", 23, (210, 90, 20))
        P.nota(tp, 390, 150 + 5 * s, 1.0, (210, 90, 20))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(230, 214, 200))
        tp.rect(28, 330, 452, 360, fill=(170, 120, 90))
        P.figura(tp, 124, 354, 0.98, (90, 60, 60), pelo=(60, 40, 30), brazos=(-60, 60), codos=(-30, 60), boca=-0.4, falda=None, largo=False, pant=(60, 44, 50), borde=B)
        z = P.giro(134, 208, 0.56, 76)
        tp.poly(P.suave([z(0, 44), z(24, 34), z(26, 12), z(13, 0), z(20, -16), z(14, -34), z(0, -40), z(-14, -34), z(-20, -16), z(-13, 0), z(-26, 12), z(-24, 34)]), fill=(200, 110, 60), outline=B, w=4)
        tp.poly([z(-4, -38), z(4, -38), z(4, -84), z(-4, -84)], fill=(70, 40, 30), outline=B, w=2)
        a = 9 * math.sin(t * 7)
        tp.line([(108 + a, 160), (166 + a, 250)], 4, (250, 236, 200))
        for i in range(5):
            a = -1.4 + i * 0.62 + 0.2 * math.sin(t * 2 + i)
            u = (t * 0.6 + i * 0.2) % 1
            P.nota(tp, 168 + (24 + 46 * u) * math.cos(a), 200 + (24 + 46 * u) * math.sin(a), 0.44, (190, 150, 130))
        tp.poly([(262, 164), (262, 300), (346, 240), (346, 224)], fill=(214, 170, 80), outline=B, w=6)
        tp.ellipse(250, 160, 276, 304, fill=(120, 80, 40), outline=B, w=5)
        tp.rect(340, 214, 436, 322, fill=(150, 90, 60), outline=B, w=6, r=6)
        tp.rect(334, 320, 442, 336, fill=(120, 70, 46), outline=B, w=4)
        a = t * 4
        for i in range(2):
            tp.rect(352, 190 + i * 0, 424, 216, fill=(240, 226, 190), outline=B, w=4, r=5)
        for i in range(6):
            x = 356 + (i * 12 + t * 20) % 66
            tp.line([(x, 192), (x, 214)], 2, (190, 160, 120))
        tp.circle(436, 268, 9, fill=(214, 170, 80), outline=B, w=3)
        tp.text(388, 142, "¿¿??", "arialblack", 30, (200, 70, 40))
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 170))
        tp.rect(28, 330, 452, 360, fill=(200, 140, 90))
        P.figura(tp, 118, 354, 0.98, (90, 60, 60), pelo=(60, 40, 30), brazos=(-60, 60), codos=(-30, 60), boca=0.9, falda=None, largo=False, pant=(60, 44, 50), borde=B)
        q = stroh(P.giro(136, 206, 0.6, 62), 0.6)
        a = 9 * math.sin(t * 7)
        tp.line([(104 + a, 150), (160 + a, 246)], 4, (250, 236, 200))
        for i in range(3):
            u = (t * 0.6 + i / 3) % 1
            P.nota(tp, 216 + 66 * u, 218 + 20 * u + 3 * math.sin(t * 5 + i), 0.62, (210, 90, 20))
        tp.poly([(300, 170), (300, 300), (372, 242), (372, 228)], fill=(214, 170, 80), outline=B, w=6)
        tp.ellipse(288, 166, 314, 304, fill=(120, 80, 40), outline=B, w=5)
        tp.rect(366, 214, 440, 322, fill=(150, 90, 60), outline=B, w=6, r=6)
        tp.rect(374, 190, 430, 216, fill=(240, 226, 190), outline=B, w=4, r=5)
        for i in range(5):
            x = 378 + (i * 12 + t * 20) % 50
            tp.line([(x, 192), (x, 214)], 2, (190, 160, 120))
        P.rayos(tp, 402, 150, 14, 28, 9, (210, 90, 20), t)
""",size=76,sfx="chime",tit="Este violín tiene una corneta en vez de caja 🎻📯",alts=("El violín que inventaron para poder grabar","Cuando no existía el micrófono"),
 desc="El violín Stroh lo patentó Augustus Stroh en 1899. En vez de caja de madera tiene una membrana y una bocina de metal, que mandaba el sonido derecho a la bocina del fonógrafo, porque todavía se grababa sin micrófonos. Con la grabación eléctrica dejó de hacer falta, pero en la zona de Bihor, en Rumania, el violín con corneta se sigue tocando.",q="¿Lo cambiarías por tu guitarra?",tags="#violin #stroh #grabacion #inventos #curiosidadesdeguitarra",tt={"m":"Para qué","c":"La corneta"})

v(689,"La orquesta que salvó a mil personas","lacre","epica",
 "¡Este violinista armó una orquesta para salvar vidas! Años treinta: en Alemania echaban a los músicos judíos de las orquestas. Bronislaw Huberman dejó su carrera de lado, los buscó y los llevó a Tel Aviv con sus familias: unas mil personas a salvo. En mil novecientos treinta y seis dieron el primer concierto. Hoy es la Filarmónica de Israel. ¿Conocías su historia?",
 ["ARMÓ UNA","ORQUESTA PARA","SALVAR VIDAS"],"Anos treinta","una orquesta","¿¡UNA ORQUESTA!?",
 [(None,107),("los busco",97),("En mil nov",91)],[(None,"señala"),("una orquesta","susto"),("Anos treinta","explica"),("Bronislaw","explica"),("los busco","explica"),("mil personas","susto"),("dieron","festeja"),("Conocias","señala")],
 [("Anos treinta","los busco","HUBERMAN,","AÑOS TREINTA"),("los busco","En mil nov","SALVÓ A UNAS","MIL PERSONAS"),("En mil nov","Conocias","LA FILARMÓNICA","DE ISRAEL")],
 ("Conocias","¿Conocías","su historia?"),"der","barrido","notas","""
    k = P.fase(t, TT, ("b", "e"), 2.3)
    B = (70, 26, 26)
    P.tit(tp, w, ("¡AFUERA!", "¡VENGAN CONMIGO!", "¡A TOCAR!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def violin(x, y, e, a, c=(200, 110, 60)):
        z = P.giro(x, y, e, a)
        tp.poly(P.suave([z(0, 44), z(24, 34), z(26, 12), z(13, 0), z(20, -16), z(14, -34), z(0, -40), z(-14, -34), z(-20, -16), z(-13, 0), z(-26, 12), z(-24, 34)]), fill=c, outline=B, w=4 * max(e, 0.6))
        tp.poly([z(-4, -38), z(4, -38), z(4, -84), z(-4, -84)], fill=(70, 40, 30), outline=B, w=2)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(190, 190, 200))
        tp.rect(40, 330, 440, 360, fill=(140, 130, 130))
        tp.rect(40, 116, 190, 332, fill=(214, 196, 170), outline=B, w=5)
        for i in range(4):
            tp.rect(52 + i * 36, 150, 66 + i * 36, 330, fill=(240, 230, 210), outline=B, w=3)
        tp.poly([(34 + 6, 118), (115, 88), (196, 118)], fill=(214, 196, 170), outline=B, w=5)
        tp.rect(92, 232, 140, 330, fill=(110, 66, 46), outline=B, w=5)
        for i, (x, c, p_) in enumerate(((262, (90, 90, 120), (60, 44, 36)), (362, (150, 90, 90), (110, 70, 50)))):
            P.figura(tp, x, 354, 0.92, c, pelo=p_, brazos=(20, 40), codos=(10, 40), boca=-0.7, falda=None if i == 0 else "larga", largo=i == 1, pant=(60, 60, 80), sombrero=(70, 60, 70) if i == 0 else None, borde=B)
            z = P.giro(x + 52, 300, 0.62, 8)
            tp.poly([z(-20, -46), z(20, -46), z(27, 0), z(22, 48), z(-22, 48), z(-27, 0)], fill=(60, 44, 40), outline=B, w=4)
            tp.line([z(-8, -48), z(-8, -60), z(8, -60), z(8, -48)], 4, B)
        for i in range(9):
            x = 214 + (i * 53.7) % 220
            y = 92 + (i * 41.3 + t * 34) % 220
            tp.line([(x, y), (x - 3, y + 10)], 2.4, (120, 130, 160))
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(180, 220, 240))
        tp.rect(40, 306, 440, 360, fill=(70, 140, 190))
        for i in range(8):
            tp.arc(66 + i * 50, 316 + 3 * math.sin(t * 3 + i), 22, 200, 340, 4, WHITE)
        y0 = 3 * math.sin(t * 2)
        x0 = 236 + 12 * math.sin(t * 0.9)
        for x, h in ((x0 - 24, 66), (x0 + 36, 66)):
            tp.rect(x, 190 - h * 0.4 + y0, x + 26, 236 + y0, fill=(220, 80, 60), outline=B, w=5)
            tp.rect(x, 190 - h * 0.4 + y0, x + 26, 178 + y0, fill=(50, 40, 50), outline=B, w=4)
            for i in range(3):
                u = (t * 0.5 + i / 3) % 1
                tp.circle(x + 12 - 40 * u, 154 - 40 * u + y0, 7 + 8 * u, fill=(226, 230, 236))
        tp.rect(x0 - 110, 230 + y0, x0 + 116, 268 + y0, fill=(250, 244, 230), outline=B, w=5)
        tp.poly([(x0 - 172, 264 + y0), (x0 + 176, 264 + y0), (x0 + 142, 330 + y0), (x0 - 142, 330 + y0)], fill=(60, 70, 110), outline=B, w=6)
        for i in range(7):
            tp.circle(x0 - 110 + i * 37, 296 + y0, 8, fill=(255, 226, 150), outline=B, w=3)
        for i in range(8):
            P.monigote(tp, x0 - 98 + i * 28, 268 + y0, 0.3, ((200, 70, 80), (80, 140, 190), (220, 160, 70), (110, 160, 110))[i % 4], (70, 50, 40), (244, 206, 170), brazos=(150, 150) if i % 2 else (30, 30), boca=1, borde=B, pant=(60, 60, 90))
        P.notas(tp, t, 290, 430, 124, 190, 4, (150, 40, 50), 0.8)
    else:
        tp.rect(40, 82, 440, 360, fill=(250, 220, 170))
        tp.poly([(40, 82), (440, 82), (440, 104), (40, 104)], fill=(190, 50, 60))
        for i in range(8):
            tp.arc(65 + i * 50, 100, 25, 0, 180, 10, (190, 50, 60))
        tp.rect(40, 330, 440, 360, fill=(170, 110, 74))
        for f, (y, n, e) in enumerate(((268, 7, 0.52), (346, 5, 0.7))):
            for i in range(n):
                x = 40 + (i + 0.5) * 400 / n
                P.figura(tp, x, y, e, (50, 44, 60), pelo=((60, 44, 36), (130, 90, 60), (40, 30, 34), (180, 150, 110))[(i + f) % 4], brazos=(-60, 60), codos=(-30, 60), boca=0.7, falda=None if (i + f) % 3 else "larga", largo=(i + f) % 3 == 0, pant=(50, 44, 60), borde=B)
                violin(x + 7 * e, y - 148 * e, 0.5 * e, 76)
                a = 9 * e * math.sin(t * 6)
                tp.line([(x - 22 * e + a, y - 196 * e), (x + 36 * e + a, y - 106 * e)], 3, (250, 240, 214))
""",size=74,sfx="chime",tit="Este violinista armó una orquesta para salvar vidas 🎻🕊️",alts=("La lista de Huberman","De echados a filarmónica"),
 desc="Bronisław Huberman, violinista polaco, dejó de lado su carrera para reunir a músicos judíos expulsados de las orquestas europeas. En diciembre de 1936, Arturo Toscanini dirigió el concierto inaugural de la Orquesta de Palestina, hoy Filarmónica de Israel. Contando a las familias, se calcula que salvó a cerca de mil personas.",q="¿Conocías su historia?",tags="#huberman #violin #historia #orquesta #curiosidadesdeguitarra",tt={"b":"los buscó","e":"En mil nov"})

v(690,"El chelo frente al Muro de Berlín","cian","vals",
 "¡Cayó el Muro de Berlín, y él fue con su chelo a tocarle! Noviembre de mil novecientos ochenta y nueve. Mstislav Rostropóvich, que había perdido la nacionalidad soviética, voló desde París, consiguió una silla prestada y se puso a tocar Bach frente al muro. Primero, para festejar. Y después, por todos los que murieron tratando de cruzarlo. ¿Qué tocarías vos ahí?",
 ["CAYÓ EL MURO","Y FUE CON","SU CHELO"],"Noviembre","su chelo","¿¡SU CHELO!?",
 [(None,89),("consiguio",147),("Primero",99)],[(None,"señala"),("su chelo","susto"),("Noviembre","explica"),("que habia","explica"),("consiguio","explica"),("Primero","festeja"),("Y despues","explica"),("Que tocarias","señala")],
 [("Noviembre","consiguio","ROSTROPÓVICH,","BERLÍN, 1989"),("consiguio","Primero","UNA SILLA PRESTADA","Y LISTO"),("Primero","Que tocarias","BACH, FRENTE","AL MURO")],
 ("Que tocarias","¿Qué tocarías","vos ahí?"),"izq","circulo","luces","""
    k = P.fase(t, TT, ("s", "p"), 2.3)
    B = (20, 40, 56)
    P.tit(tp, w, ("¡ME VOY A BERLÍN!", "¿ME PRESTA UNA?", "PARA TODOS")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def chelo(z, e, c=(200, 104, 50)):
        tp.line([z(0, 92), z(0, 122)], 5 * e, (150, 156, 170))
        tp.poly([z(-6, -60), z(6, -60), z(5, -150), z(-5, -150)], fill=(60, 36, 30), outline=B, w=4 * e)
        tp.circle(*z(0, -158), 9 * e, fill=(120, 66, 40), outline=B, w=4 * e)
        for d in (-1, 1):
            tp.line([z(0, -140), z(d * 15, -144)], 5 * e, B)
        tp.poly(P.suave([z(0, 92), z(38, 82), z(50, 48), z(34, 18), z(24, 4), z(34, -18), z(28, -52), z(0, -62), z(-28, -52), z(-34, -18), z(-24, 4), z(-34, 18), z(-50, 48), z(-38, 82)]), fill=c, outline=B, w=5 * e)
        for d in (-1, 1):
            tp.line([z(d * 17, -4), z(d * 14, 12), z(d * 20, 28)], 3.4 * e, B)
        tp.line([z(-11, 26), z(11, 26)], 6 * e, (246, 226, 190))
        for i in range(4):
            tp.line([z(-6 + i * 4, 62), z(-3 + i * 2, -150)], 1.6 * e, (250, 244, 230))

    def muro(x0, x1, y0, y1):
        tp.rect(x0, y0, x1, y1, fill=(180, 186, 196), outline=B, w=5)
        tp.rect(x0 - 4 if x0 > 40 else x0, y0 - 16, x1, y0 + 4, fill=(206, 210, 218), outline=B, w=5, r=8)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(120, 190, 230))
        for x, y, r in ((90, 150, 22), (118, 142, 28), (150, 152, 22), (346, 300, 24), (378, 290, 30), (412, 302, 24)):
            tp.circle(x + 6 * s, y, r, fill=WHITE)
        y = 224 + 6 * math.sin(t * 2)
        z = P.giro(236, y, 1, -8)
        tp.poly([z(-150, -2), z(-186, -62), z(-154, -62), z(-112, -10)], fill=(230, 80, 80), outline=B, w=5)
        tp.poly(P.suave([z(-170, 0), z(-120, -30), z(90, -36), z(150, -20), z(176, 6), z(140, 28), z(-110, 26)]), fill=(240, 244, 250), outline=B, w=6)
        tp.poly([z(-20, 14), z(44, 14), z(-26, 84), z(-60, 84)], fill=(230, 80, 80), outline=B, w=5)
        for i in range(5):
            q = z(-70 + i * 40, -10)
            tp.circle(q[0], q[1], 13, fill=(90, 130, 170), outline=B, w=4)
        q = z(90, -10)
        tp.circle(q[0], q[1], 9, fill=(244, 206, 170))
        q = z(50, -10)
        tp.poly([(q[0] - 3, q[1] + 11), (q[0] + 3, q[1] + 11), (q[0] + 2, q[1] - 8), (q[0] - 2, q[1] - 8)], fill=(200, 104, 50))
        tp.text(330, 126, "PARÍS → BERLÍN", "arialblack", 19, B)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(170, 190, 214))
        muro(34, 446, 150, 336)
        for i in range(5):
            tp.line([(34 + (i + 1) * 70, 168), (34 + (i + 1) * 70, 334)], 4, (140, 146, 160))
        tp.rect(34, 332, 446, 360, fill=(130, 134, 146))
        tp.text(266, 196, "¡LIBRES!", "arialblack", 22, (210, 50, 80))
        P.figura(tp, 150, 356, 0.96, (70, 80, 110), pelo=(196, 192, 188), brazos=(24, 74), codos=(30, 24), boca=0.7, falda=None, largo=False, pant=(50, 56, 80), lentes=True, borde=B)
        P.figura(tp, 380, 356, 0.96, (90, 130, 100), pelo=(90, 60, 40), brazos=(74, 24), codos=(24, 30), boca=0.7, falda=None, largo=False, pant=(60, 80, 70), sombrero=(70, 110, 84), borde=B)
        x, y = 266, 296 + 4 * s
        tp.poly([(x - 30, y), (x + 30, y), (x + 36, y + 13), (x - 36, y + 13)], fill=(214, 150, 80), outline=B, w=5)
        for d in (-1, 1):
            tp.line([(x + d * 28, y + 12), (x + d * 32, y + 50)], 8, B)
            tp.line([(x + d * 28, y), (x + d * 28, y - 62)], 8, B)
        tp.rect(x - 32, y - 66, x + 32, y - 42, fill=(214, 150, 80), outline=B, w=5)
        P.nota(tp, 262, 134 + 4 * s, 0.7, (20, 90, 130))
    else:
        tp.rect(34, 82, 446, 360, fill=(60, 80, 130))
        muro(34, 446, 170, 336)
        for i in range(5):
            tp.line([(34 + (i + 1) * 70, 188), (34 + (i + 1) * 70, 334)], 4, (140, 146, 160))
        tp.poly([(296, 154), (330, 176), (318, 214), (344, 250), (326, 336), (446, 336), (446, 154)], fill=(255, 214, 130), outline=B, w=5)
        tp.rect(34, 332, 446, 360, fill=(100, 104, 126))
        P.monigote(tp, 366, 350, 0.62, (220, 80, 90), (90, 60, 40), (244, 206, 170), brazos=(150, 150), boca=1, borde=B, pant=(60, 60, 90))
        P.monigote(tp, 412, 350, 0.62, (80, 160, 120), (60, 40, 30), (244, 206, 170), brazos=(150, 150), boca=1, borde=B, pant=(60, 60, 90))
        P.figura(tp, 176, 350, 0.98, (50, 60, 90), pelo=(196, 192, 188), brazos=(-30, -30), codos=(-30, -30), boca=0.1, falda=None, largo=False, pant=(40, 48, 74), lentes=True, borde=B)
        tp.poly([(136, 292), (216, 292), (222, 318), (222, 350), (206, 350), (204, 322), (148, 322), (146, 350), (130, 350), (130, 318)], fill=(40, 48, 74), outline=B, w=5)
        chelo(P.giro(192, 270, 0.72, 8), 0.72)
        for p_ in (((150, 218), (118, 250), (146 + 14 * math.sin(t * 3), 290)), ((204, 214), (246, 226), (208, 192))):
            tp.line(list(p_), 25, B)
            tp.line(list(p_), 16, (70, 82, 116))
            tp.circle(*p_[-1], 10, fill=(244, 206, 170), outline=B, w=4)
        q = 14 * math.sin(t * 3)
        tp.line([(140 + q, 290), (268 + q, 272)], 5, (250, 240, 214))
        for i in range(5):
            x = 58 + i * 11
            tp.rect(x - 3, 336, x + 3, 350, fill=WHITE)
            tp.circle(x, 331 + 1.5 * math.sin(t * 9 + i), 4, fill=(255, 200, 80))
        P.notas(tp, t, 60, 280, 122, 160, 5, (255, 220, 140), 0.7)
""",size=80,sfx="magia",tit="Cayó el Muro de Berlín y él fue con su chelo 🎻🧱",alts=("Una silla prestada y Bach","El concierto más chiquito y más grande"),
 desc="El 11 de noviembre de 1989, dos días después de la apertura del Muro, Mstislav Rostropóvich viajó desde París y tocó suites de Bach junto al Checkpoint Charlie, sentado en una silla prestada. La Unión Soviética le había quitado la ciudadanía en 1978. Contó que tocó para celebrar, pero también en memoria de quienes murieron en ese muro.",q="¿Qué tocarías vos ahí?",tags="#rostropovich #chelo #berlin #bach #curiosidadesdeguitarra",tt={"s":"consiguió","p":"Primero"})

v(691,"El estreno que terminó a los gritos","violeta","epica",
 "¡El público casi no escuchó la música por sus propios gritos! París, mil novecientos trece: se estrena La consagración de la primavera, de Ígor Stravinski. Ritmos raros, bailarines pisando fuerte… y la gente explotó: risas, insultos y hasta trompadas. Cuentan que Nijinsky, el coreógrafo, gritaba los pasos subido a una silla. Un año después, ¡la ovacionaron! ¿Te animás a escucharla entera?",
 ["LOS GRITOS","TAPARON LA","ORQUESTA"],"Paris","gritos","¿¡GRITOS!?",
 [(None,91),("Ritmos",95),("Un ano",91)],[(None,"señala"),("gritos","susto"),("Paris","explica"),("Ritmos","explica"),("exploto","susto"),("Cuentan que","explica"),("Un ano","festeja"),("Te animas","señala")],
 [("Paris","Ritmos","STRAVINSKI,","PARÍS, 1913"),("Ritmos","Un ano","RISAS, INSULTOS","Y TROMPADAS"),("Un ano","Te animas","¡AL AÑO LO","OVACIONARON!")],
 ("Te animas","¿Te animás a","escucharla entera?"),"der","persiana","hojas","""
    k = P.fase(t, TT, ("r", "u"), 2.3)
    B = (30, 16, 56)
    P.tit(tp, w, ("¡PUM, PUM, PUM!", "¡BUUUU!", "¡BRAVOOO!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def telon(c=(190, 40, 60), c2=(160, 30, 50)):
        for d in (0, 1):
            for i in range(3):
                x0 = 34 + i * 16 if d == 0 else 446 - i * 16
                x1 = x0 + 16 if d == 0 else x0 - 16
                tp.rect(min(x0, x1), 82, max(x0, x1), 360, fill=(c, c2)[i % 2])
        tp.rect(34, 82, 446, 100, fill=c)

    def publico(gesto):
        for f in range(2):
            n = 7 - f
            for i in range(n):
                x = 34 + (i + 0.5 + 0.0 * f) * 412 / n
                y = 300 + f * 30
                m_ = (i * 3 + f * 5) % 7
                e = 17 + f * 3
                c = ((220, 80, 90), (80, 150, 210), (250, 200, 90), (110, 180, 120), (180, 110, 190))[m_ % 5]
                dy = 4 * abs(math.sin(t * 6 + m_))
                if gesto == "bu":
                    a = 12 * math.sin(t * 9 + m_)
                    tp.line([(x + e, y + 20), (x + e + 9, y - 16 + a * 0.5)], 11, B)
                    tp.line([(x + e, y + 20), (x + e + 9, y - 16 + a * 0.5)], 6, c)
                    tp.circle(x + e + 9, y - 20 + a * 0.5, 8, fill=(244, 206, 170), outline=B, w=3)
                else:
                    for d in (-1, 1):
                        tp.line([(x + d * e, y + 20), (x + d * (e + 2), y - 22 - dy)], 11, B)
                        tp.line([(x + d * e, y + 20), (x + d * (e + 2), y - 22 - dy)], 6, c)
                        tp.circle(x + d * (e + 2), y - 26 - dy, 8, fill=(244, 206, 170), outline=B, w=3)
                tp.poly([(x - e - 5, 360), (x - e, y + 14), (x + e, y + 14), (x + e + 5, 360)], fill=c, outline=B, w=4)
                tp.circle(x, y, e, fill=(244, 206, 170), outline=B, w=4)
                tp.poly(P.suave([(x - e, y - 2), (x - e * 0.8, y - e * 0.9), (x, y - e * 1.14), (x + e * 0.8, y - e * 0.9), (x + e, y - 2), (x + e * 0.4, y - e * 0.5), (x - e * 0.4, y - e * 0.5)]), fill=((70, 50, 40), (150, 100, 60), (40, 30, 34))[m_ % 3], outline=B, w=2)
                if gesto == "bu":
                    for d in (-1, 1):
                        tp.line([(x + d * 10, y - 6), (x + d * 3, y - 2)], 3, B)
                tp.ellipse(x - 5, y + 4, x + 5, y + 13, fill=(130, 30, 50), outline=B, w=2)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(250, 200, 120))
        tp.rect(34, 322, 446, 360, fill=(150, 90, 70))
        telon()
        for i, x in enumerate((140, 240, 340)):
            j = abs(math.sin(t * 5 + (0 if i != 1 else 1.57)))
            P.figura(tp, x, 346 - 26 * j, 0.86, ((220, 70, 60), (240, 230, 210), (220, 70, 60))[i], pelo=(90, 50, 30), brazos=(96, 96), codos=(44, 44), boca=0.2, falda="corta", largo=True, borde=B, faja=(60, 110, 150))
            for d in (-1, 1):
                if j < 0.35:
                    tp.line([(x + d * 34, 342), (x + d * 48, 332)], 5, B)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(90, 60, 120))
        telon()
        P.figura(tp, 150, 262, 0.62, (220, 70, 60), pelo=(90, 50, 30), brazos=(152, 152), codos=(50, 50), boca=-0.8, falda="corta", largo=True, borde=B)
        P.figura(tp, 236, 262, 0.62, (240, 230, 210), pelo=(90, 50, 30), brazos=(152, 152), codos=(50, 50), boca=-0.8, falda="corta", largo=True, borde=B)
        tp.rect(318, 222, 372, 232, fill=(214, 150, 80), outline=B, w=4)
        for x in (324, 366):
            tp.line([(x, 232), (x, 266)], 6, B)
        P.figura(tp, 345, 224, 0.52, (60, 90, 150), pelo=(50, 34, 30), brazos=(120, 120 + 14 * s), codos=(30, 30), boca=1.0, falda=None, largo=False, pant=(40, 50, 90), borde=B)
        n = 1 + int(t * 2.2) % 9
        tp.text(293, 146, "¡%d!" % n, "arialblack", 32, (255, 220, 110))
        publico("bu")
        for i in range(3):
            u = (t * 0.7 + i / 3) % 1
            x = 90 + i * 120 + 50 * u
            y = 300 - 260 * u * (1 - u) * 0.9
            tp.poly(P.suave([(x - 9, y), (x, y - 9), (x + 9, y), (x, y + 9)]), fill=(230, 70, 60), outline=B, w=3)
    else:
        tp.rect(34, 82, 446, 360, fill=(255, 226, 150))
        telon()
        P.figura(tp, 240, 266, 0.8, (50, 50, 70), pelo=(90, 60, 40), brazos=(70, 70), codos=(50, 50), boca=0.9, falda=None, largo=False, pant=(50, 50, 70), lentes=True, borde=B)
        for i in range(6):
            u = (t * 0.5 + i / 6) % 1
            x = 116 + i * 50
            y = 110 + 150 * u
            for a in range(5):
                q = a * 1.257 + t
                tp.circle(x + 6 * math.cos(q), y + 6 * math.sin(q), 5, fill=(240, 90, 120))
            tp.circle(x, y, 4, fill=(255, 220, 90))
        publico("ole")
""",size=72,sfx="boom",tit="El estreno más escandaloso de la historia 🎼💥",alts=("Tanto grito que no se oía la orquesta","De los abucheos a la ovación en un año"),
 desc="El 29 de mayo de 1913, el estreno de «La consagración de la primavera» de Ígor Stravinski, con coreografía de Vaslav Nijinsky, terminó en un escándalo de gritos y peleas en el Teatro de los Campos Elíseos. Se suele hablar de «disturbio», aunque los relatos se fueron agrandando con los años. En 1914, la versión de concierto fue una ovación.",q="¿Te animás a escucharla entera?",tags="#stravinsky #ballet #paris #musicaclasica #curiosidadesdeguitarra",tt={"r":"Ritmos","u":"Un año"})

v(692,"El disco de rock hecho en un sótano","naranja","rock",
 "¡Uno de los debuts más vendidos del rock se grabó casi entero en un sótano! Tom Scholz era ingeniero: trabajaba en una fábrica de cámaras, y con el sueldo armó un estudio en casa. Las discográficas lo rechazaron seis años. En mil novecientos setenta y seis salió Boston, con More Than a Feeling: ¡más de diecisiete millones de copias! ¿Qué grabarías en tu cuarto?",
 ["UN SÓTANO,","17 MILLONES","DE DISCOS"],"Tom","un sotano","¿¡EN UN SÓTANO!?",
 [(None,96),("Las disco",87),("En mil nov",103)],[(None,"señala"),("un sotano","susto"),("Tom","explica"),("con el sueldo","explica"),("Las disco","susto"),("En mil nov","explica"),("diecisiete","festeja"),("Que grabarias","señala")],
 [("Tom","Las disco","INGENIERO DE DÍA,","MÚSICO DE NOCHE"),("Las disco","En mil nov","SEIS AÑOS","DE RECHAZOS"),("En mil nov","Que grabarias","BOSTON, 1976:","17 MILLONES")],
 ("Que grabarias","¿Qué grabarías","en tu cuarto?"),"izq","circulo","luces","""
    k = P.fase(t, TT, ("d", "n"), 2.3)
    B = (80, 40, 16)
    P.tit(tp, w, ("ABAJO DE LA CASA", "NO, NO Y NO", "¡A LAS NUBES!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 210, fill=(60, 70, 130))
        tp.circle(396, 116, 17, fill=(255, 240, 190))
        for i in range(12):
            tp.circle(44 + (i * 83.7) % 390, 90 + (i * 29.3) % 80, 2, fill=WHITE)
        tp.poly([(120, 150), (240, 88), (360, 150)], fill=(200, 80, 60), outline=B, w=6)
        tp.rect(136, 148, 344, 212, fill=(250, 226, 180), outline=B, w=6)
        for x in (160, 290):
            tp.rect(x, 160, x + 34, 192, fill=(110, 130, 170), outline=B, w=4)
        tp.rect(226, 164, 256, 212, fill=(130, 76, 50), outline=B, w=4)
        tp.rect(28, 208, 452, 360, fill=(120, 80, 60))
        tp.rect(28, 208, 452, 220, fill=(90, 160, 80))
        for i in range(12):
            tp.ellipse(36 + (i * 97.3) % 60 + (360 if i % 2 else 0) * 0.98, 236 + (i * 31.7) % 110, 48 + (i * 97.3) % 60 + (360 if i % 2 else 0) * 0.98 - 4, 243 + (i * 31.7) % 110, fill=(90, 58, 44))
        tp.rect(104, 224, 376, 352, fill=(255, 220, 150), outline=B, w=6)
        tp.line([(240, 226), (240, 238)], 4, B)
        tp.circle(240, 244, 8, fill=(255, 250, 200), outline=B, w=3)
        P.figura(tp, 178, 350, 0.56, (70, 130, 170), pelo=(130, 90, 50), brazos=(18, 18), codos=(0, 0), boca=0.8, falda=None, largo=False, pant=(70, 80, 120), guita="electrica", borde=B)
        tp.rect(270, 290, 366, 348, fill=(110, 116, 130), outline=B, w=5)
        for i in range(2):
            tp.circle(296 + i * 44, 272, 19, fill=(60, 60, 72), outline=B, w=4)
            q = t * 3
            for j in range(3):
                tp.line([(296 + i * 44, 272), (296 + i * 44 + 15 * math.cos(q + j * 2.09), 272 + 15 * math.sin(q + j * 2.09))], 3, (200, 206, 220))
        for i in range(6):
            tp.line([(282 + i * 14, 302), (282 + i * 14, 336)], 3, B)
            y = 319 + 11 * math.sin(t * 1.4 + i * 1.3)
            tp.rect(278 + i * 14, y - 4, 286 + i * 14, y + 4, fill=(255, 190, 80), outline=B, w=2)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(230, 214, 200))
        n = min(6, 1 + int(P.tramo(t, TT, "d", 2.6, 2.8) * 6))
        for i in range(6):
            x, y = 120 + (i % 3) * 122, 152 + (i // 3) * 108
            q = P.giro(x, y, 1, (-5, 4, -3, 5, -4, 3)[i])
            tp.poly([q(-50, -38), q(50, -38), q(50, 38), q(-50, 38)], fill=WHITE, outline=B, w=5)
            for j in range(4):
                tp.line([q(-38, -24 + j * 13), q(38 - (j % 2) * 18, -24 + j * 13)], 3, (190, 180, 176))
            if i < n:
                tp.poly([q(-40, -4), q(40, -18), q(43, 6), q(-37, 20)], fill=(220, 50, 40), outline=B, w=3)
                tp.text(q(1, 1)[0], q(1, 1)[1], "NO", "arialblack", 21, WHITE)
        tp.text(240, 336, "AÑO %d" % n, "arialblack", 27, (200, 80, 20))
    else:
        tp.rect(28, 82, 452, 360, fill=(40, 40, 90))
        for i in range(26):
            tp.circle(36 + (i * 137.7) % 410, 88 + (i * 61.3) % 260, 1.6 + (i % 3) * 0.6, fill=WHITE)
        y = 212 + 7 * math.sin(t * 2.2)
        x = 172
        for i in range(5):
            q = 10 * abs(math.sin(t * 9 + i))
            a = (i - 2) * 24
            tp.poly([(x + a - 11, y + 66), (x + a + 11, y + 66), (x + a * 1.3, min(356, y + 104 + q + (2 - abs(i - 2)) * 12))], fill=(255, 150, 60))
            tp.poly([(x + a - 6, y + 66), (x + a + 6, y + 66), (x + a * 1.2, min(350, y + 88 + q))], fill=(255, 230, 120))
        P.disco(tp, x, y, 76, (240, 90, 50), t, 1.0)
        tp.ellipse(x - 116, y + 34, x + 116, y + 74, fill=(200, 206, 220), outline=B, w=6)
        for i in range(7):
            tp.circle(x - 84 + i * 28, y + 54, 7, fill=((255, 220, 90), (255, 110, 90))[(i + int(t * 5)) % 2], outline=B, w=3)
        n = 17.0 * min(1, P.tramo(t, TT, "n", 2.6, 2.8) * 1.25)
        tp.text(350, 170, "%d" % round(n), "arialblack", 66, (255, 220, 90))
        tp.text(350, 226, "MILLONES", "arialblack", 26, WHITE)
        tp.text(350, 258, "DE COPIAS", "arialblack", 23, WHITE)
""",size=78,sfx="magia",tit="Uno de los discos más vendidos del rock salió de un sótano 🎸🏠",alts=("Ingeniero de día, estrella de noche","Seis años de «no» y 17 millones de «sí»"),
 desc="Tom Scholz, ingeniero egresado del MIT y empleado de Polaroid, armó un estudio en el sótano de su casa y ahí grabó casi todo el primer disco de Boston (1976), tocando la mayoría de los instrumentos, con la voz de Brad Delp. Lleva más de 17 millones de copias vendidas en Estados Unidos. Después inventó el Rockman, un ampli de bolsillo.",q="¿Qué grabarías en tu cuarto?",tags="#boston #morethanafeeling #homestudio #rock #curiosidadesdeguitarra",tt={"d":"Las disco","n":"En mil nov"})

v(693,"El instrumento de dieciocho mil años que volvió a sonar","turquesa","lofi",
 "¡Este instrumento estuvo mudo dieciocho mil años, y volvió a sonar! Es una caracola gigante. La encontraron en una cueva de Francia en mil novecientos treinta y uno, y creyeron que era un simple vaso. ¡Noventa años después se dieron cuenta! La punta estaba cortada a propósito, para soplar. Llamaron a un cornista, y dio tres notas clarísimas. ¿Qué tocarías vos ahí?",
 ["18.000 AÑOS","CALLADA, Y","VOLVIÓ A SONAR"],"Es una","dieciocho mil","¿¡18.000 AÑOS!?",
 [(None,122),("Noventa",111),("Llamaron",133)],[(None,"señala"),("dieciocho mil","susto"),("Es una","explica"),("creyeron","explica"),("Noventa","susto"),("La punta","explica"),("tres notas","festeja"),("Que tocarias","señala")],
 [("Es una","Noventa","CREYERON QUE","ERA UN VASO"),("Noventa","Llamaron","LA PUNTA, CORTADA","A PROPÓSITO"),("Llamaron","Que tocarias","UN CORNISTA,","TRES NOTAS")],
 ("Que tocarias","¿Qué tocarías","vos ahí?"),"izq","fundido","hojas","""
    k = P.fase(t, TT, ("n", "l"), 2.3)
    B = (24, 60, 66)
    P.tit(tp, w, ("¿UN VASO?", "¡ESTÁ CORTADA!", "DO, DO#, RE")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def caracola(z, e, corte=False):
        C1, C2 = (246, 206, 160), (222, 150, 110)
        tp.poly(P.suave([z(-86, 4), z(-62, -30), z(-20, -52), z(34, -58), z(82, -34), z(104, 6), z(84, 44), z(30, 58), z(-24, 44), z(-62, 26)]), fill=C1, outline=B, w=6 * e)
        for i, (x, r) in enumerate(((-62, 21), (-36, 33), (-6, 45), (28, 53))):
            tp.line([z(x + 9 * math.sin(math.pi * j / 8), -r + 2 * r * j / 8) for j in range(9)], 5 * e, C2)
        for i in range(5):
            tp.circle(*z(-44 + i * 25, -46 - 9 * math.sin(math.pi * (i + 0.6) / 5)), 8 * e, fill=C2, outline=B, w=3 * e)
        tp.poly(P.suave([z(26, 48), z(40, 6), z(74, -16), z(98, 4), z(84, 38), z(54, 54)]), fill=(250, 160, 140), outline=B, w=5 * e)
        tp.poly(P.suave([z(50, 40), z(56, 14), z(76, 2), z(88, 10), z(78, 32)]), fill=(150, 60, 60))
        if corte:
            tp.ellipse(*[q for q in (z(-84, 6)[0] - 9 * e, z(-84, 6)[1] - 14 * e, z(-84, 6)[0] + 9 * e, z(-84, 6)[1] + 14 * e)], fill=(60, 30, 30), outline=(220, 60, 50), w=5 * e)
        for i in range(6):
            q = z(58 + (i % 3) * 13, -34 + (i // 3) * 9)
            tp.circle(q[0], q[1], 3.4 * e, fill=(200, 50, 40))
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(90, 76, 80))
        tp.poly([(44, 82), (446, 82), (446, 118), (404, 150), (376, 112), (330, 138), (290, 108), (236, 132), (190, 106), (140, 140), (102, 112), (70, 156), (44, 126)], fill=(60, 48, 54))
        tp.rect(44, 326, 446, 360, fill=(120, 100, 94))
        for x, y in ((70, 232), (420, 250)):
            for i in range(3):
                tp.circle(x + (i - 1) * 12, y - (i % 2) * 14, 7, fill=(170, 70, 50))
        P.figura(tp, 118, 354, 0.98, (190, 160, 110), pelo=(90, 60, 40), brazos=(24, 74), codos=(30, 40), boca=0.3, falda=None, largo=False, pant=(120, 100, 80), sombrero=(214, 180, 120), lentes=True, borde=B)
        caracola(P.giro(298, 272, 0.86, -5 + 2 * s), 0.86)
        for q in (4, 0):
            for x, y, r in ((214, 158, 21), (246, 148, 26), (278, 158, 21), (190, 194, 7)):
                tp.circle(x, y, r + q, fill=B if q else WHITE)
        tp.poly([(226, 136), (262, 136), (256, 172), (232, 172)], fill=(150, 210, 230), outline=B, w=4)
        tp.arc(264, 152, 9, 270, 450, 4, B)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(214, 240, 240))
        caracola(P.giro(270, 236, 1.32, -6), 1.32, True)
        x, y = 158, 256
        tp.line([(x - 26, y + 34), (x - 74, y + 88)], 21, B)
        tp.line([(x - 26, y + 34), (x - 74, y + 88)], 12, (110, 70, 50))
        r = 45 + 2 * s
        tp.circle(x, y, r, outline=B, w=14)
        tp.circle(x, y, r, outline=(214, 170, 80), w=7)
        tp.line([(120, 130), (148, 196)], 8, (220, 60, 50))
        tp.poly([(136, 192), (162, 188), (154, 212)], fill=(220, 60, 50))
        tp.text(128, 112, "¡BOQUILLA!", "arialblack", 21, (200, 50, 40))
    else:
        tp.rect(44, 82, 446, 360, fill=(180, 230, 220))
        tp.rect(44, 330, 446, 360, fill=(120, 180, 160))
        P.figura(tp, 126, 354, 1.0, (60, 90, 130), pelo=(70, 50, 40), brazos=(40, 74), codos=(96, 70), boca=0.1, falda=None, largo=False, pant=(50, 60, 90), borde=B)
        z = P.giro(192, 206, 0.62, -5 + 2 * s)
        caracola(z, 0.62, False)
        tp.circle(172, 240, 11, fill=(244, 206, 170), outline=B, w=4)
        n = int(t * 1.6) % 3
        for i, tx in enumerate(("DO", "DO#", "RE")):
            on = i == n
            x, y = 336 + i * 32 - 22, 318 - i * 72
            tp.rect(x - 48, y - 26, x + 48, y + 26, fill=(255, 220, 110) if on else WHITE, outline=B, w=6 if on else 4, r=12)
            tp.text(x, y, tx, "arialblack", 28, B)
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            tp.arc(248, 200, 12 + 40 * u, -40, 40, 5, (0, 130, 140))
""",size=78,sfx="magia",tit="Un instrumento de 18.000 años volvió a sonar 🐚🎶",alts=("Creyeron que era un vaso","La nota más antigua del mundo"),
 desc="La caracola apareció en 1931 en la cueva de Marsoulas, en los Pirineos franceses, y durante décadas se la tomó por un vaso ceremonial. En 2021, investigadores franceses mostraron que la punta estaba rota con cuidado para soplar y que tenía puntos rojos pintados. Un cornista le sacó tres sonidos cercanos a do, do sostenido y re.",q="¿Qué tocarías vos ahí?",tags="#caracola #prehistoria #arqueologia #instrumentos #curiosidadesdeguitarra",tt={"n":"Noventa","l":"Llamaron"})

v(694,"La música que no soportan los mosquitos","lima","pop",
 "¡Hay una canción que les arruina la cita a los mosquitos! En un laboratorio les pusieron un tema de Skrillex a todo volumen, lleno de graves. ¿Resultado? Las hembras picaron menos y tardaron más, ¡y se aparearon muchísimo menos! Ellos se buscan por el zumbido, y con tanto ruido no se encuentran. Ojo: no es repelente. ¿Qué tema los espanta en tu casa?",
 ["UNA CANCIÓN","QUE ESPANTA","MOSQUITOS"],"En un lab","mosquitos","¿¡MOSQUITOS!?",
 [(None,124),("En un lab",111),("Ellos se",121)],[(None,"señala"),("mosquitos","susto"),("En un lab","explica"),("Resultado","susto"),("se aparearon","festeja"),("Ellos se","explica"),("Ojo","explica"),("Que tema","señala")],
 [("En un lab","Resultado","SKRILLEX EN EL","LABORATORIO"),("Resultado","Ellos se","PICARON MENOS","Y TARDARON MÁS"),("Ellos se","Que tema","NO SE ESCUCHAN","ENTRE ELLOS")],
 ("Que tema","¿Qué tema los","espanta en tu casa?"),"der","circulo","luces","""
    k = P.fase(t, TT, ("r", "e"), 2.3)
    B = (20, 40, 20)
    P.tit(tp, w, ("¡WUB, WUB, WUB!", "HOY NO COMO", "¿DÓNDE ESTÁS?")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def mosq(x, y, e, d=1, cara=0, c=(120, 110, 130)):
        a = 20 * math.sin(t * 40)
        for q in (-1, 1):
            z = P.giro(x - d * 4 * e, y - 12 * e, e, d * (-28 + q * 18) + a * q * 0.5)
            tp.poly(P.suave([z(0, 0), z(-13, -26), z(-6, -52), z(8, -52), z(12, -26)]), fill=(214, 236, 246), outline=B, w=3 * e)
        for i in range(3):
            x0 = x + d * (-14 + i * 12) * e
            tp.line([(x0, y + 8 * e), (x0 - d * 12 * e, y + 26 * e), (x0 - d * 6 * e, y + 44 * e)], 3.4 * e, B)
        z = P.giro(x - d * 34 * e, y + 8 * e, e, d * 68)
        tp.ellipse(x - 27 * e, y - 13 * e, x + 22 * e, y + 14 * e, fill=c, outline=B, w=4 * e)
        tp.poly(P.suave([(x - d * 18 * e, y - 9 * e), (x - d * 50 * e, y + 5 * e), (x - d * 66 * e, y + 20 * e), (x - d * 48 * e, y + 19 * e), (x - d * 18 * e, y + 10 * e)]), fill=c, outline=B, w=4 * e)
        for i in range(3):
            tp.line([(x - d * (28 + i * 11) * e, y - 1 * e + i * 5 * e), (x - d * (31 + i * 11) * e, y + 13 * e + i * 3 * e)], 3 * e, (240, 240, 250))
        hx, hy = x + d * 32 * e, y - 5 * e
        tp.line([(hx + d * 12 * e, hy + 6 * e), (hx + d * 42 * e, hy + 22 * e)], 4 * e, B)
        for q in (-1, 1):
            tp.line([(hx + d * 6 * e, hy - 13 * e), (hx + d * (14 + q * 7) * e, hy - 32 * e)], 3 * e, B)
        tp.circle(hx, hy, 17 * e, fill=c, outline=B, w=4 * e)
        for q in (-1, 1):
            tp.circle(hx + d * 3 * e + q * 7 * e, hy - 3 * e, 6 * e, fill=WHITE, outline=B, w=2 * e)
            tp.circle(hx + d * 4 * e + q * 7 * e, hy - 2 * e, 2.6 * e, fill=B)
            if cara < 0:
                tp.line([(hx + d * 3 * e + q * 13 * e, hy - 14 * e), (hx + d * 3 * e + q * 2 * e, hy - 9 * e)], 3 * e, B)

    def corazon_roto(x, y, r):
        P.corazon(tp, x, y, r, (230, 60, 90))
        tp.line([(x, y - r * 0.7), (x - r * 0.3, y - r * 0.1), (x + r * 0.26, y + r * 0.2), (x - r * 0.05, y + r * 0.9)], 4, (20, 40, 20))
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(60, 40, 90))
        g = abs(math.sin(t * 7))
        for x in (104, 376):
            tp.rect(x - 56, 150, x + 56, 350, fill=(40, 40, 50), outline=B, w=6, r=8)
            tp.circle(x, 192, 25 + 3 * g, fill=(90, 90, 104), outline=B, w=5)
            tp.circle(x, 284, 43 + 5 * g, fill=(90, 90, 104), outline=B, w=6)
            tp.circle(x, 284, 17 + 3 * g, fill=(170, 240, 60), outline=B, w=4)
            tp.circle(x, 192, 9, fill=(170, 240, 60), outline=B, w=3)
        tp.poly([(192, 158), (288, 158), (300, 332), (180, 332)], fill=(190, 226, 236), outline=B, w=6)
        tp.rect(184, 142, 296, 162, fill=(230, 230, 220), outline=B, w=5, r=6)
        mosq(230 + 6 * math.sin(t * 31), 222 + 4 * math.sin(t * 27), 0.62, 1, -1)
        mosq(250 + 6 * math.sin(t * 29 + 1), 294 + 4 * math.sin(t * 33), 0.62, -1, -1, (150, 110, 90))
        for d, x in ((1, 164), (-1, 316)):
            for i in range(2):
                u = (t * 1.6 + i / 2) % 1
                tp.arc(x - d * 24, 240, 26 + 26 * u, -34 if d > 0 else 146, 34 if d > 0 else 214, 5, (170, 240, 60))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(190, 230, 160))
        tp.poly([(446, 270), (330, 262), (262, 266), (250, 280), (250, 312), (262, 326), (330, 322), (446, 330)], fill=(240, 196, 160), outline=B, w=6)
        tp.line([(262, 280), (262, 312)], 12, (240, 196, 160))
        for i in range(4):
            tp.line([(262, 280 + i * 11), (232, 278 + i * 13)], 15, B)
            tp.line([(262, 280 + i * 11), (232, 278 + i * 13)], 9, (240, 196, 160))
        mosq(150 + 4 * math.sin(t * 5), 196 + 6 * s, 1.18, 1, -1)
        for q in (4, 0):
            for x, y, r in ((300, 138, 26), (344, 126, 32), (388, 138, 26), (262, 166, 7)):
                tp.circle(x, y, r + q, fill=B if q else WHITE)
        tp.text(344, 132, "¡PUAJ!", "arialblack", 23, (200, 60, 50))
    else:
        tp.rect(34, 82, 446, 360, fill=(40, 60, 110))
        tp.circle(396, 124, 21, fill=(255, 240, 190))
        for i in range(14):
            tp.circle(44 + (i * 97.3) % 390, 92 + (i * 53.1) % 120, 2, fill=WHITE)
        tp.rect(34, 336, 446, 360, fill=(60, 110, 60))
        mosq(116, 236 + 6 * s, 0.98, -1, 0)
        mosq(364, 236 - 6 * s, 0.98, 1, 0, (150, 110, 90))
        corazon_roto(240, 214 + 3 * s, 32)
        for i in range(17):
            x = 172 + i * 8.5
            h = 9 + 24 * abs(math.sin(t * 9 + i * 1.7))
            tp.line([(x, 306 - h), (x, 306 + h)], 5, (170, 240, 60))
        for x in (62, 420):
            tp.text(x + (8 if x < 100 else -8), 172, "¿?", "arialblack", 28, (255, 220, 110))
""",size=78,sfx="buzz",tit="Esta música les arruina la cita a los mosquitos 🦟🔊",alts=("Skrillex contra los mosquitos","Demasiado ruido para enamorarse"),
 desc="Un estudio de 2019, publicado en Acta Tropica, probó el tema «Scary Monsters and Nice Sprites» de Skrillex con mosquitos Aedes aegypti, los del dengue. Con la música sonando, las hembras tardaron más en picar, picaron menos y se aparearon mucho menos. Es un experimento de laboratorio: no reemplaza al repelente.",q="¿Qué tema los espanta en tu casa?",tags="#skrillex #mosquitos #ciencia #musica #curiosidadesdeguitarra",tt={"r":"Resultado","e":"Ellos se"})

v(695,"El instrumento que nació en el dos mil","cian","lofi",
 "¡Parece un instrumento de hace mil años, y lo inventaron en el dos mil! Es el hang. Lo crearon Felix Rohner y Sabina Schärer, en Suiza, a partir de los tambores metálicos del Caribe: dos medias esferas de acero pegadas. ¿Dónde están las notas? En cada abolladura. Y se toca con las manos. En suizo alemán, hang significa mano. ¿Lo escuchaste en la calle?",
 ["PARECE MUY","ANTIGUO, ¡Y ES","DEL 2000!"],"Es el hang","dos mil","¿¡DEL 2000!?",
 [(None,126),("Lo crearon",109),("Y se toca",98)],[(None,"señala"),("dos mil","susto"),("Es el hang","explica"),("Lo crearon","explica"),("Donde estan","explica"),("abolladura","susto"),("Y se toca","festeja"),("Lo escuchaste","señala")],
 [("Es el hang","Donde estan","NACIÓ EN SUIZA,","AÑO 2000"),("Donde estan","Y se toca","CADA ABOLLADURA,","UNA NOTA"),("Y se toca","Lo escuchaste","HANG QUIERE","DECIR «MANO»")],
 ("Lo escuchaste","¿Lo escuchaste","en la calle?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("d", "m"), 2.3)
    B = (20, 40, 56)
    P.tit(tp, w, ("DOS MITADES", "¡ACÁ ESTÁN!", "SOLO CON LAS MANOS")[k], AC, m=46)
    s = math.sin(t * 2.4)
    A1, A2 = (150, 170, 190), (110, 130, 156)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(206, 230, 240))
        tp.poly([(34, 300), (120, 190), (170, 250), (250, 150), (330, 250), (380, 200), (446, 290), (446, 360), (34, 360)], fill=(150, 186, 206))
        for a, b in ((120, 190), (250, 150), (380, 200)):
            tp.poly([(a, b), (a - 21, b + 27), (a - 6, b + 21), (a + 5, b + 29), (a + 22, b + 27)], fill=WHITE)
        g = 24 * (0.5 + 0.5 * math.cos(t * 2.4))
        x = 240
        tp.poly([(x - 128, 262 + g)] + [(x + 128 * math.cos(q), 262 + g + 60 * math.sin(q)) for q in [math.pi - i * math.pi / 16 for i in range(17)]], fill=A2, outline=B, w=6)
        tp.ellipse(x - 128, 250 + g, x + 128, 276 + g, fill=(90, 106, 130), outline=B, w=6)
        tp.poly([(x + 128 * math.cos(q), 244 - g - 66 * math.sin(q)) for q in [i * math.pi / 16 for i in range(17)]], fill=A1, outline=B, w=6)
        tp.ellipse(x - 24, 176 - g, x + 24, 194 - g, fill=A2, outline=B, w=4)
        for a in (-76, 76):
            tp.ellipse(x + a - 21, 204 - g, x + a + 21, 224 - g, fill=A2, outline=B, w=4)
        for d in (-1, 1):
            y = 253
            tp.poly([(x + d * 156, y - 12 - g * 0.4), (x + d * 156, y + 12 + g * 0.4), (x + d * 140, y)], fill=(255, 190, 60))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(30, 50, 80))
        x, y = 240, 224
        tp.circle(x, y, 132, fill=A1, outline=B, w=8)
        tp.circle(x, y, 122, outline=(190, 206, 220), w=3)
        N = ("LA", "DO", "RE", "MI", "FA", "SOL", "SI")
        n = int(t * 2.6) % 8
        tp.circle(x, y, 31, fill=(255, 206, 90) if n == 7 else A2, outline=B, w=5)
        tp.circle(x, y, 13, fill=A1, outline=B, w=4)
        for i in range(7):
            q = -math.pi / 2 + i * 2 * math.pi / 7
            a, b = x + 84 * math.cos(q), y + 84 * math.sin(q)
            on = i == n
            tp.circle(a, b, 28 + (3 if on else 0), fill=(255, 206, 90) if on else A2, outline=B, w=5)
            tp.text(a, b, N[i], "arialblack", 18, B if on else WHITE)
            if on:
                P.rayos(tp, a, b, 36, 46, 9, (255, 226, 150), t, 4)
        P.notas(tp, t, 48, 96, 126, 330, 3, (255, 206, 90), 0.8)
        P.notas(tp, t + 1, 386, 436, 126, 330, 3, (255, 206, 90), 0.8)
    else:
        tp.rect(34, 82, 446, 360, fill=(250, 220, 180))
        tp.rect(34, 316, 446, 360, fill=(200, 160, 130))
        x = 214
        tp.rect(x - 58, 300, x + 58, 316, fill=(150, 90, 60), outline=B, w=5, r=6)
        for d in (-1, 1):
            tp.line([(x + d * 48, 316), (x + d * 54, 350)], 9, B)
        P.figura(tp, x, 354, 1.0, (230, 100, 80), pelo=(90, 60, 40), brazos=(-30, -30), codos=(-30, -30), boca=0.3, falda=None, largo=False, barba=(90, 60, 40), pant=(70, 90, 130), borde=B)
        for d in (-1, 1):
            pts = [(x + d * 14, 292), (x + d * 48, 300), (x + d * 44, 346)]
            tp.line(pts, 32, B)
            tp.line(pts, 23, (70, 90, 130))
            tp.ellipse(x + d * 48 - 17, 338, x + d * 48 + 17, 354, fill=(60, 50, 60), outline=B, w=4)
        y = 250
        tp.ellipse(x - 88, y - 8, x + 88, y + 48, fill=A2, outline=B, w=5)
        tp.poly([(x + 88 * math.cos(q), y + 19 - 46 * math.sin(q)) for q in [i * math.pi / 16 for i in range(17)]] + [(x - 88, y + 19), (x + 88, y + 19)], fill=A1, outline=B, w=5)
        tp.ellipse(x - 17, y - 25, x + 17, y - 11, fill=A2, outline=B, w=4)
        for a in (-52, 52):
            tp.ellipse(x + a - 15, y - 7, x + a + 15, y + 8, fill=A2, outline=B, w=4)
        for d in (-1, 1):
            h = 17 * abs(math.sin(t * 5 + (0 if d > 0 else 1.57)))
            pts = [(x + d * 34, 222), (x + d * 84, 236), (x + d * 54, y - 10 - h)]
            tp.line(pts, 28, B)
            tp.line(pts, 19, (230, 100, 80))
            tp.circle(pts[-1][0], pts[-1][1], 12, fill=(244, 206, 170), outline=B, w=4)
            if h < 5:
                P.rayos(tp, x + d * 54, y - 8, 17, 27, 8, (20, 130, 180), t, 4)
        P.notas(tp, t, 330, 430, 126, 300, 5, (20, 120, 170), 1.0)
""",size=78,sfx="magia",tit="Este instrumento parece milenario… ¡y es del 2000! 🛸🎶",alts=("El ovni musical de Suiza","Cada abolladura es una nota"),
 desc="El Hang lo crearon Felix Rohner y Sabina Schärer, de la empresa PANArt, en Berna, Suiza, en el año 2000, después de décadas de fabricar steelpans, los tambores metálicos de Trinidad y Tobago. Dejaron de hacerlo en 2013. Los instrumentos parecidos que hicieron otros constructores se conocen como handpan.",q="¿Lo escuchaste en la calle?",tags="#hang #handpan #percusion #instrumentos #curiosidadesdeguitarra",tt={"d":"Dónde están","m":"Y se toca"})

v(696,"El himno de ciento cincuenta y ocho estrofas","azul","epica",
 "¡El himno de Grecia tiene ciento cincuenta y ocho estrofas! Si lo cantaran entero, el partido no empezaría nunca. Lo escribió Dionisio Solomós en mil ochocientos veintitrés, como un poema a la libertad. ¿Y cuántas se cantan? ¡Solo dos! Otra rareza: Chipre usa el mismo himno, letra y música incluidas. Dos países, una sola canción. ¿Te sabés entero el tuyo?",
 ["¡UN HIMNO DE","158 ESTROFAS!","¿QUIÉN AGUANTA?"],"Si lo","ciento cincuenta","¿¡158!?",
 [(None,129),("Lo escribio",107),("Otra rareza",92)],[(None,"señala"),("ciento cincuenta","susto"),("Si lo","festeja"),("Lo escribio","explica"),("Y cuantas","susto"),("Solo dos","festeja"),("Otra rareza","explica"),("Te sabes","señala")],
 [("Si lo","Y cuantas","SOLOMÓS LO","ESCRIBIÓ EN 1823"),("Y cuantas","Otra rareza","SE CANTAN SOLO","DOS ESTROFAS"),("Otra rareza","Te sabes","GRECIA Y CHIPRE:","EL MISMO HIMNO")],
 ("Te sabes","¿Te sabés","entero el tuyo?"),"der","persiana","luces","""
    k = P.fase(t, TT, ("c", "o"), 2.3)
    B = (24, 34, 70)
    P.tit(tp, w, ("ESTROFA %d…" % (2 + int(t * 9) % 157), "¡CON DOS ALCANZA!", "DOS PAÍSES, UN HIMNO")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def grecia(x, y, e):
        n = 10
        yy = [y + 4 * e * math.sin(t * 5 + j * 0.7) for j in range(n + 1)]
        for i in range(9):
            a = [(x + j * 15 * e, yy[j] + i * 10.6 * e) for j in range(n + 1)]
            b = [(q, r + 10.8 * e) for q, r in a]
            tp.poly(a + b[::-1], fill=(40, 110, 200) if i % 2 == 0 else WHITE)
        tp.poly([(x + j * 15 * e, yy[j]) for j in range(5)] + [(x + j * 15 * e, yy[j] + 53 * e) for j in range(4, -1, -1)], fill=(40, 110, 200))
        tp.line([(x + 30 * e, yy[2]), (x + 30 * e, yy[2] + 53 * e)], 10 * e, WHITE)
        tp.line([(x + j * 15 * e, yy[j] + 26 * e) for j in range(5)], 10 * e, WHITE)
        a = [(x + j * 15 * e, yy[j]) for j in range(n + 1)]
        tp.poly(a + [(q, r + 95.6 * e) for q, r in a[::-1]], outline=B, w=5 * e)
        tp.line([(x, y - 14 * e), (x, y + 200 * e)], 8 * e, B)

    def chipre(x, y, e):
        n = 10
        yy = [y + 4 * e * math.sin(t * 5 + 2 + j * 0.7) for j in range(n + 1)]
        a = [(x + j * 15 * e, yy[j]) for j in range(n + 1)]
        tp.poly(a + [(q, r + 95.6 * e) for q, r in a[::-1]], fill=WHITE, outline=B, w=5 * e)
        cx, cy = x + 78 * e, yy[5] + 38 * e
        tp.poly(P.suave([(cx - 36 * e, cy + 8 * e), (cx - 22 * e, cy - 8 * e), (cx + 6 * e, cy - 9 * e), (cx + 42 * e, cy - 26 * e), (cx + 20 * e, cy - 2 * e), (cx + 14 * e, cy + 12 * e), (cx - 10 * e, cy + 17 * e)]), fill=(230, 150, 50))
        for d in (-1, 1):
            tp.line([(cx + d * 4 * e, cy + 40 * e), (cx + d * 24 * e, cy + 28 * e)], 5 * e, (90, 140, 70))
            for i in range(3):
                tp.ellipse(cx + d * (9 + i * 7) * e - 4 * e, cy + (28 - i * 4) * e - 3 * e, cx + d * (9 + i * 7) * e + 4 * e, cy + (28 - i * 4) * e + 4 * e, fill=(90, 140, 70))
        tp.line([(x, y - 14 * e), (x, y + 200 * e)], 8 * e, B)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(150, 210, 250))
        tp.rect(28, 262, 452, 360, fill=(100, 180, 90))
        for i in range(6):
            tp.rect(28 + i * 71, 262, 63 + i * 71, 360, fill=(116, 196, 104))
        tp.line([(28, 270), (452, 270)], 4, WHITE)
        y = 86
        for i in range(5):
            x0 = 262 + (i % 2) * 4
            tp.rect(x0, y + i * 48, x0 + 118, y + (i + 1) * 48 + 2, fill=(255, 250, 236))
        tp.line([(262, 86), (262, 326)], 5, B)
        tp.line([(380, 86), (380, 326)], 5, B)
        for i in range(17):
            yy = 92 + (i * 14.4 + t * 60) % 230
            tp.line([(278, yy), (278 + (88 if i % 4 != 3 else 50), yy)], 4, (120, 130, 160))
        tp.poly(P.suave([(256, 322), (386, 322), (392, 344), (330, 352), (250, 344)]), fill=(240, 230, 210), outline=B, w=5)
        for i, x in enumerate((78, 146, 214)):
            P.figura(tp, x, 354, 0.86, (40, 110, 200), pelo=((60, 44, 36), (110, 70, 50), (40, 30, 34))[i], barba=(60, 44, 36) if i == 0 else None, brazos=(20, -40), codos=(20, -84), boca=0.2, falda=None, largo=False, pant=WHITE, borde=B)
            q = (t * 0.7 + i * 0.3) % 1
            tp.text(x + 26, 172 - 20 * q, "Z", "arialblack", 15 + 6 * q, B)
        tp.circle(420, 340, 15, fill=WHITE, outline=B, w=4)
        tp.poly([(420 + 6 * math.cos(q), 340 + 6 * math.sin(q)) for q in [i * 1.257 for i in range(5)]], fill=B)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(214, 230, 250))
        for i in range(158):
            x, y = 46 + (i % 20) * 20.4, 114 + (i // 20) * 27
            on = i < 2
            e = 8 + (3 * abs(math.sin(t * 5)) if on else 0)
            tp.rect(x - e, y - e * 1.1, x + e, y + e * 1.1, fill=(40, 110, 200) if on else (246, 248, 252), outline=B if on else (150, 170, 200), w=4 if on else 2, r=3)
        P.rayos(tp, 56, 114, 27, 36, 10, (240, 150, 40), t, 4)
        tp.text(240, 340, "2 DE 158", "arialblack", 26, (30, 90, 190))
    else:
        tp.rect(28, 82, 452, 360, fill=(250, 226, 180))
        tp.rect(28, 334, 452, 360, fill=(190, 160, 120))
        grecia(56, 118, 1.06)
        chipre(262, 118, 1.06)
        tp.text(136, 258, "GRECIA", "arialblack", 24, (30, 90, 190))
        tp.text(346, 258, "CHIPRE", "arialblack", 24, (200, 110, 20))
        for i, x in enumerate((104, 176, 312, 384)):
            P.monigote(tp, x, 352 - 3 * abs(math.sin(t * 4 + i)), 0.42, ((40, 110, 200), WHITE, (230, 150, 50), WHITE)[i], ((60, 44, 36), (150, 100, 60))[i % 2], (244, 206, 170), brazos=(30, 30), boca=1, borde=B, pant=(60, 70, 110))
        P.nota(tp, 240, 300 + 4 * s, 0.9, (30, 90, 190))
""",size=74,sfx="buzz",tit="Este himno tiene 158 estrofas 🇬🇷😅",alts=("Si lo cantaran entero, no hay partido","Dos países, el mismo himno"),
 desc="El «Himno a la Libertad» es un poema de Dionisio Solomós, escrito en 1823, con 158 estrofas y música de Nikolaos Mantzaros. Grecia lo adoptó como himno nacional en el siglo XIX, y en los actos se cantan las dos primeras estrofas. Desde 1966 también es el himno de Chipre.",q="¿Te sabés entero el tuyo?",tags="#grecia #himno #chipre #historia #curiosidadesdeguitarra",tt={"c":"Y cuántas","o":"Otra rareza"})

v(697,"El aplauso más largo del mundo","rojo","vals",
 "¡A este cantante lo aplaudieron una hora y siete minutos seguidos! Luciano Pavarotti, Berlín, mil novecientos ochenta y ocho. Terminó la ópera El elixir de amor… y el público no lo dejó irse. Salió a saludar ciento sesenta y cinco veces, ¡un récord Guinness! Hacé la cuenta: una reverencia cada veinticuatro segundos. ¿Cuánto aplaudirías vos sin parar?",
 ["LO APLAUDIERON","UNA HORA Y","SIETE MINUTOS"],"Luciano","una hora","¿¡UNA HORA!?",
 [(None,91),("Termino",104),("Hace la",103)],[(None,"señala"),("una hora","susto"),("Luciano","explica"),("no lo dejo","susto"),("Salio","festeja"),("Hace la","explica"),("Cuanto","señala")],
 [("Luciano","Salio","PAVAROTTI,","BERLÍN, 1988"),("Salio","Hace la","165 SALUDOS,","RÉCORD GUINNESS"),("Hace la","Cuanto","¡UNA REVERENCIA","CADA 24 SEGUNDOS!")],
 ("Cuanto","¿Cuánto aplaudirías","vos sin parar?"),"izq","persiana","luces","""
    k = P.fase(t, TT, ("s", "h"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("¡BRAVOOO!", "SALUDO Nº %d" % (1 + int(P.tramo(t, TT, "s", 2.6, 2.8) * 164)), "¡AY, MIS MANOS!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def tenor(x, y, e, rev=0.0, panio=True):
        z = P.giro(x, y - 96 * e, e, 34 * rev)
        for d in (-1, 1):
            tp.line([(x + d * 17 * e, y - 6 * e), z(d * 16, 4)], 27 * e, B)
            tp.line([(x + d * 17 * e, y - 6 * e), z(d * 16, 4)], 18 * e, (40, 36, 46))
            tp.ellipse(x + d * 20 * e - 17 * e, y - 12 * e, x + d * 20 * e + 17 * e, y + 2 * e, fill=(30, 26, 34), outline=B, w=3 * e)
        a = 0 if rev else 10 * math.sin(t * 2)
        for d in (-1, 1):
            p_ = [z(d * 40, -72), z(d * 72, -54 - a), z(d * 92, -96 - a)] if not rev else [z(d * 40, -72), z(d * 62, -40), z(d * 44, -8)]
            tp.line(p_, 27 * e, B)
            tp.line(p_, 18 * e, (40, 36, 46))
            tp.circle(*p_[-1], 12 * e, fill=(244, 206, 170), outline=B, w=4 * e)
            if panio and not rev and d > 0:
                q = p_[-1]
                tp.poly([(q[0] - 8 * e, q[1]), (q[0] + 14 * e, q[1] - 4 * e), (q[0] + 21 * e + 4 * math.sin(t * 5), q[1] + 46 * e), (q[0] - 5 * e + 4 * math.sin(t * 5), q[1] + 52 * e)], fill=WHITE, outline=B, w=4 * e)
        tp.poly(P.suave([z(-36, -84), z(0, -94), z(36, -84), z(58, -36), z(48, 14), z(0, 24), z(-48, 14), z(-58, -36)]), fill=(40, 36, 46), outline=B, w=5 * e)
        tp.poly([z(-19, -86), z(19, -86), z(25, 6), z(0, 14), z(-25, 6)], fill=WHITE, outline=B, w=3 * e)
        tp.poly([z(0, -78), z(-17, -88), z(-17, -68)], fill=WHITE, outline=B, w=3 * e)
        tp.poly([z(0, -78), z(17, -88), z(17, -68)], fill=WHITE, outline=B, w=3 * e)
        h = z(0, -122)
        tp.circle(*h, 34 * e, fill=(244, 206, 170), outline=B, w=5 * e)
        tp.poly(P.suave([z(-34, -120), z(-32, -146), z(0, -160), z(32, -146), z(34, -120), z(20, -138), z(-20, -138)]), fill=(40, 30, 32), outline=B, w=3 * e)
        tp.poly(P.suave([z(-31, -112), z(-18, -108), z(0, -112), z(18, -108), z(31, -112), z(26, -90), z(0, -82), z(-26, -90)]), fill=(40, 30, 32), outline=B, w=3 * e)
        if rev:
            for d in (-1, 1):
                q = z(d * 12, -122)
                tp.arc(q[0], q[1], 5 * e, 200, 340, 3 * e, B)
        else:
            for d in (-1, 1):
                tp.circle(*z(d * 12, -124), 3.6 * e, fill=B)
        q = z(0, -100)
        tp.ellipse(q[0] - 10 * e, q[1] - 6 * e, q[0] + 10 * e, q[1] + 7 * e, fill=WHITE, outline=(150, 40, 50), w=4 * e)

    def flores():
        for i in range(6):
            u = (t * 0.45 + i / 6) % 1
            x, y = 80 + i * 64 + 8 * math.sin(t * 2 + i), 96 + 236 * u
            for a in range(5):
                q = a * 1.257 + t
                tp.circle(x + 6 * math.cos(q), y + 6 * math.sin(q), 5, fill=(240, 90, 120))
            tp.circle(x, y, 4, fill=(255, 220, 90))
    if k < 2:
        tp.rect(44, 82, 446, 360, fill=(250, 210, 130))
        for d in (0, 1):
            for i in range(3):
                x0 = 44 + i * 20 if d == 0 else 446 - i * 20
                x1 = x0 + 20 if d == 0 else x0 - 20
                tp.rect(min(x0, x1), 82, max(x0, x1), 360, fill=((190, 40, 60), (160, 30, 50))[i % 2])
        tp.rect(104, 316, 386, 360, fill=(160, 100, 70))
        rev = 0 if k == 0 else max(0.0, math.sin(t * 4.4))
        tenor(245, 344, 0.96, rev)
        flores()
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 236, 200))
        for i, (x, y) in enumerate(((146, 214), (330, 214))):
            a = abs(math.sin(t * 7 + i))
            for d in (-1, 1):
                z = P.giro(x + d * (16 + 17 * a), y + 10, 1.0, d * 17)
                m_ = lambda u, v_: z(-d * u, v_)
                tp.poly([m_(-26, 118), m_(-24, 40), m_(26, 40), m_(28, 118)], fill=((60, 110, 180), (200, 80, 90))[i], outline=B, w=5)
                tp.poly(P.suave([m_(-22, 46), m_(-26, 0), m_(-19, -48), m_(0, -60), m_(17, -48), m_(24, 0), m_(22, 46)]), fill=(250, 150, 130), outline=B, w=5)
                for j in range(3):
                    tp.line([m_(-9 + j * 9, -52), m_(-9 + j * 9, -14)], 3, (200, 90, 80))
            if a < 0.35:
                for d in (-1, 1):
                    for q in (-0.5, 0, 0.5):
                        tp.line([(x + d * 58 * math.cos(q), y - 14 + 58 * math.sin(q)), (x + d * 76 * math.cos(q), y - 14 + 76 * math.sin(q))], 6, (230, 60, 50))
        tp.text(245, 112, "¡CLAP, CLAP, CLAP!", "arialblack", 25, (200, 40, 50))
""",size=74,sfx="chime",tit="Lo aplaudieron una hora y siete minutos 👏🎶",alts=("165 saludos en una noche","El récord que te deja las manos rojas"),
 desc="El 24 de febrero de 1988, después de cantar Nemorino en «El elixir de amor» de Donizetti en la Deutsche Oper de Berlín, Luciano Pavarotti salió a saludar 165 veces y recibió 1 hora y 7 minutos de aplausos, según el Guinness World Records.",q="¿Cuánto aplaudirías vos sin parar?",tags="#pavarotti #opera #record #musica #curiosidadesdeguitarra",tt={"s":"Salió","h":"Hacé la"})

v(698,"El texano que ganó en Moscú","azul","vals",
 "¡Para darle el premio a este pianista tuvieron que pedirle permiso al jefe de la Unión Soviética! Plena Guerra Fría, mil novecientos cincuenta y ocho. En Moscú hacen un concurso para lucirse… y gana un texano de veintitrés años, Van Cliburn. Lo aplauden ocho minutos. El jurado duda, y cuentan que Kruschev preguntó: ¿es el mejor? ¡Entonces dénselo! ¿Vos te hubieras animado?",
 ["UN PREMIO","QUE NECESITÓ","¡PERMISO!"],"Plena","pedirle permiso","¿¡PERMISO!?",
 [(None,107),("En Moscu",91),("El jurado",97)],[(None,"señala"),("pedirle permiso","susto"),("Plena","explica"),("En Moscu","explica"),("gana un","susto"),("ocho minutos","festeja"),("El jurado","explica"),("Vos te","señala")],
 [("Plena","gana un","GUERRA FRÍA,","AÑO 1958"),("gana un","El jurado","VAN CLIBURN,","23 AÑOS, DE TEXAS"),("El jurado","Vos te","«¿ES EL MEJOR?","¡DÉNSELO!»")],
 ("Vos te","¿Vos te hubieras","animado?"),"der","barrido","luces","""
    k = P.fase(t, TT, ("g", "j"), 2.3)
    B = (24, 34, 70)
    P.tit(tp, w, ("¡GANAMOS NOSOTROS!", "¿Y ESE QUIÉN ES?", "¡RIIING!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def copa(x, y, e):
        for d in (-1, 1):
            tp.arc(x + d * 22 * e, y - 46 * e, 13 * e, 0, 360, 7 * e, B)
            tp.arc(x + d * 22 * e, y - 46 * e, 13 * e, 0, 360, 3 * e, (255, 206, 70))
        tp.poly([(x - 24 * e, y - 66 * e), (x + 24 * e, y - 66 * e), (x + 17 * e, y - 30 * e), (x + 5 * e, y - 20 * e), (x + 5 * e, y - 8 * e), (x - 5 * e, y - 8 * e), (x - 5 * e, y - 20 * e), (x - 17 * e, y - 30 * e)], fill=(255, 206, 70), outline=B, w=4 * e)
        tp.rect(x - 18 * e, y - 9 * e, x + 18 * e, y + 3 * e, fill=(200, 80, 60), outline=B, w=4 * e)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(180, 206, 240))
        tp.rect(28, 330, 452, 360, fill=(236, 240, 248))
        for x, h, c in ((74, 86, (70, 160, 110)), (150, 118, (230, 90, 80)), (240, 160, (250, 190, 70)), (330, 118, (80, 130, 220)), (406, 86, (180, 90, 190))):
            tp.rect(x - 25, 330 - h * 0.7, x + 25, 332, fill=(250, 240, 226), outline=B, w=4)
            y = 330 - h * 0.7
            r = 29
            tp.poly(P.suave([(x - 21, y), (x - r, y - 19), (x - 15, y - 42), (x, y - 64), (x + 15, y - 42), (x + r, y - 19), (x + 21, y)]), fill=c, outline=B, w=5)
            for d in (-1, 1):
                tp.line([(x + d * 4, y - 48), (x + d * 13, y - 24), (x + d * 9, y - 4)], 4, WHITE)
            tp.line([(x, y - 60), (x, y - 76)], 5, (255, 206, 70))
        for i in range(24):
            tp.circle(36 + (i * 157.3 + 8 * math.sin(t + i)) % 408, 88 + (i * 89.7 + t * 36) % 260, 3, fill=WHITE)
        copa(240, 356 + 3 * s, 0.9)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(120, 40, 60))
        tp.poly([(170, 82), (250, 82), (350, 340), (90, 340)], fill=(176, 80, 90))
        tp.rect(28, 330, 452, 360, fill=(90, 50, 50))
        P.figura(tp, 148, 352, 0.98, (50, 56, 90), pelo=(230, 190, 110), brazos=(24, 64), codos=(40, 24), boca=0.7, falda=None, largo=False, pant=(50, 56, 90), sombrero=(200, 150, 90), borde=B)
        tp.poly([(204, 222), (404, 222), (420, 252), (420, 276), (204, 276)], fill=(40, 40, 54), outline=B, w=6)
        tp.poly([(226, 218), (408, 218), (430, 138), (262, 128)], fill=(56, 56, 74), outline=B, w=6)
        tp.line([(330, 220), (322, 160)], 6, B)
        P.teclado(tp, 200, 248, 316, 274, 9, [int(t * 7) % 9, int(t * 5 + 3) % 9], (255, 206, 70), B)
        for x in (222, 402):
            tp.line([(x, 276), (x, 346)], 12, B)
        P.notas(tp, t, 292, 436, 126, 120, 2, (255, 220, 110), 0.7)
    else:
        tp.rect(28, 82, 452, 360, fill=(250, 226, 180))
        tp.rect(28, 316, 452, 360, fill=(150, 90, 60), outline=B, w=5)
        P.figura(tp, 336, 350, 1.04, (90, 96, 110), pelo=(236, 232, 226), brazos=(24, 40), codos=(30, 60), boca=0.8, falda=None, largo=False, pant=(80, 86, 100), borde=B)
        tp.rect(28, 316, 452, 360, fill=(150, 90, 60), outline=B, w=5)
        y = 350 - 176 * 1.04
        tp.ellipse(336 - 27, y - 24, 336 + 27, y + 1, fill=(244, 206, 170))
        for d in (-1, 1):
            tp.line([(336 + d * 18, y - 3), (336 + d * 7, y - 7)], 5, (200, 196, 190))
        r = 3 * math.sin(t * 34)
        tp.poly([(92 + r, 326), (106 + r, 286), (182 + r, 286), (196 + r, 326)], fill=(200, 50, 50), outline=B, w=6)
        tp.circle(144 + r, 306, 14, fill=WHITE, outline=B, w=4)
        tp.poly(P.suave([(88 + r, 280), (92 + r, 262), (196 + r, 262), (200 + r, 280), (178 + r, 284), (168 + r, 274), (120 + r, 274), (110 + r, 284)]), fill=(200, 50, 50), outline=B, w=5)
        for i in range(3):
            u = (t * 1.3 + i / 3) % 1
            tp.arc(144, 272, 34 + 40 * u, 215, 325, 5, (220, 90, 60))
        for q in (5, 0):
            tp.rect(52 - q, 106 - q, 268 + q, 186 + q, fill=B if q else WHITE, r=17)
        tp.poly([(238, 184), (266, 184), (282, 206)], fill=WHITE)
        tp.line([(236, 188), (282, 206), (268, 180)], 5, B)
        tp.text(160, 130, "¿ES EL MEJOR?", "arialblack", 22, B)
        tp.text(160, 160, "¡DÉNSELO!", "arialblack", 26, (210, 50, 50))
""",size=80,sfx="chime",tit="Un texano ganó en Moscú, en plena Guerra Fría 🎹❄️",alts=("El premio que necesitó permiso","«¿Es el mejor? Entonces dénselo»"),
 desc="En abril de 1958, el texano Van Cliburn, de 23 años, ganó el primer Concurso Chaikovski de Moscú, pensado para mostrar el nivel soviético. Su final tuvo una ovación de unos ocho minutos. Los jueces consultaron antes a Nikita Kruschev, y la respuesta quedó como leyenda: «¿Es el mejor? Entonces denle el premio».",q="¿Vos te hubieras animado?",tags="#vancliburn #piano #guerrafria #moscu #curiosidadesdeguitarra",tt={"g":"gana un","j":"El jurado"})

v(699,"El pianista que gobernó un país","lacre","vals",
 "¡Este pianista llegó a primer ministro! Ignacy Paderewski llenaba teatros en todo el mundo, pero su país, Polonia, no existía en el mapa: se lo habían repartido tres imperios. En la Primera Guerra dio más de trescientos conciertos, y en cada uno hablaba de Polonia. En mil novecientos diecinueve gobernó el país renacido y firmó el Tratado de Versalles. ¿A qué músico votarías?",
 ["DE PIANISTA","A PRIMER","MINISTRO"],"Ignacy","primer ministro","¿¡UN PIANISTA!?",
 [(None,91),("En la Primera",97),("En mil nov",107)],[(None,"señala"),("primer ministro","susto"),("Ignacy","explica"),("no existia","susto"),("En la Primera","explica"),("En mil nov","festeja"),("firmo","explica"),("A que musico","señala")],
 [("Ignacy","En la Primera","POLONIA NO ESTABA","EN EL MAPA"),("En la Primera","En mil nov","300 CONCIERTOS","POR SU PAÍS"),("En mil nov","A que musico","PRIMER MINISTRO,","AÑO 1919")],
 ("A que musico","¿A qué músico","votarías?"),"izq","fundido","notas","""
    k = P.fase(t, TT, ("p", "m"), 2.3)
    B = (70, 26, 26)
    P.tit(tp, w, ("¿Y POLONIA?", "¡Y OTRA COSA MÁS!", "FIRME AQUÍ")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def pade(x, y, e, **o):
        P.figura(tp, x, y, e, (56, 50, 64), pelo=(224, 170, 90), falda=None, largo=False, pant=(56, 50, 64), borde=B, **o)
        h = y - 162 * e
        for i in range(9):
            q = math.pi + i * math.pi / 8
            tp.circle(x + 33 * e * math.cos(q), h - 8 * e + 32 * e * math.sin(q), 14 * e, fill=(224, 170, 90), outline=B, w=3 * e)
        tp.ellipse(x - 28 * e, h - 30 * e, x + 28 * e, h - 2 * e, fill=(224, 170, 90))
        tp.poly(P.suave([(x - 15 * e, h + 13 * e), (x, h + 8 * e), (x + 15 * e, h + 13 * e), (x + 8 * e, h + 17 * e), (x, h + 14 * e), (x - 8 * e, h + 17 * e)]), fill=(224, 170, 90), outline=B, w=2 * e)
        tp.poly([(x, y - 121 * e), (x - 14 * e, y - 129 * e), (x - 14 * e, y - 113 * e)], fill=WHITE, outline=B, w=3 * e)
        tp.poly([(x, y - 121 * e), (x + 14 * e, y - 129 * e), (x + 14 * e, y - 113 * e)], fill=WHITE, outline=B, w=3 * e)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(170, 210, 230))
        a = 3 * math.sin(t * 2)
        tp.poly([(40, 130), (120, 104), (214, 128), (236, 206), (204, 262), (150, 300), (40, 330)], fill=(226, 180, 120), outline=B, w=5)
        tp.poly([(214, 128), (300, 92), (440, 100), (440, 260), (330, 246), (286, 200), (236, 206)], fill=(150, 190, 130), outline=B, w=5)
        tp.poly([(204, 262), (236, 206), (286, 200), (330, 246), (440, 260), (440, 360), (110, 360), (150, 300)], fill=(210, 150, 160), outline=B, w=5)
        tp.poly([(246 + u, 206 + v_) for u, v_ in ((-42, -22), (-16, -38), (18, -34), (44, -14), (38, 20), (10, 32), (-26, 24))], fill=(255, 246, 222))
        tp.text(110, 210, "ALEMANIA", "arialblack", 17, B)
        tp.text(370, 168, "RUSIA", "arialblack", 20, B)
        tp.text(306, 320, "AUSTRIA", "arialblack", 19, B)
        x, y = 246, 206
        pts = [(-42, -22), (-16, -38), (18, -34), (44, -14), (38, 20), (10, 32), (-26, 24)]
        n = len(pts)
        for i in range(n):
            p0, p1 = pts[i], pts[(i + 1) % n]
            for j in range(3):
                u0, u1 = j / 3 + 0.04, j / 3 + 0.2
                tp.line([(x + p0[0] + (p1[0] - p0[0]) * u0, y + p0[1] + (p1[1] - p0[1]) * u0), (x + p0[0] + (p1[0] - p0[0]) * u1, y + p0[1] + (p1[1] - p0[1]) * u1)], 6, (200, 40, 40))
        tp.text(x, y - 2 + a, "¿?", "arialblack", 40, (200, 40, 40))
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(120, 40, 50))
        tp.poly([(130, 82), (210, 82), (290, 346), (50, 346)], fill=(180, 90, 80))
        tp.rect(40, 326, 440, 360, fill=(110, 60, 46))
        tp.poly([(236, 232), (420, 232), (434, 258), (434, 280), (236, 280)], fill=(40, 34, 42), outline=B, w=6)
        tp.poly([(256, 228), (424, 228), (440, 158), (290, 148)], fill=(60, 52, 62), outline=B, w=6)
        tp.line([(350, 230), (344, 180)], 6, B)
        P.teclado(tp, 232, 256, 330, 278, 8, [], (255, 206, 70), B)
        for x in (252, 416):
            tp.line([(x, 280), (x, 350)], 12, B)
        pade(158, 352, 1.0, brazos=(24, 112 + 10 * s), codos=(40, 20), boca=1.0)
        for q in (4, 0):
            tp.rect(206 - q, 94 - q, 350 + q, 138 + q, fill=B if q else WHITE, r=12)
        tp.poly([(214, 128), (204, 156), (238, 136)], fill=WHITE)
        tp.line([(212, 140), (204, 156), (236, 141)], 4, B)
        tp.rect(224, 104, 262, 116, fill=WHITE, outline=B, w=3)
        tp.rect(224, 116, 262, 128, fill=(220, 40, 60), outline=B, w=3)
        tp.text(306, 116, "¡LIBRE!", "arialblack", 19, B)
    else:
        tp.rect(40, 82, 440, 360, fill=(250, 220, 160))
        for i in range(3):
            tp.poly([(76 + i * 128, 262)] + [(76 + i * 128 + 36 + 36 * math.cos(q), 150 - 36 * math.sin(q)) for q in [math.pi - j * math.pi / 10 for j in range(11)]] + [(148 + i * 128, 262)], fill=(200, 226, 240), outline=(200, 150, 70), w=6)
        pade(186, 350, 1.02, brazos=(24, 40), codos=(30, 50), boca=0.7)
        tp.rect(40, 292, 440, 360, fill=(150, 80, 56), outline=B, w=6)
        tp.rect(40, 292, 440, 306, fill=(190, 120, 80), outline=B, w=4)
        z = P.giro(286, 286, 1, 0)
        tp.poly([(218, 298), (232, 256), (372, 256), (358, 298)], fill=(255, 250, 232), outline=B, w=5)
        for i in range(3):
            tp.line([(246 - i * 3, 266 + i * 9), (350 - i * 3, 266 + i * 9)], 2.6, (170, 160, 150))
        q = 14 * math.sin(t * 5)
        tp.line([(286 + q, 284), (322 + q, 226)], 8, B)
        tp.poly(P.suave([(300 + q, 262), (308 + q, 226), (342 + q, 186), (344 + q, 214), (322 + q, 248)]), fill=WHITE, outline=B, w=4)
        tp.circle(280 + q * 0.4, 262, 12, fill=(244, 206, 170), outline=B, w=4)
        tp.line([(398, 292), (398, 170)], 7, B)
        for i, c in enumerate((WHITE, (220, 40, 60))):
            a = [(398 - j * 6, 172 + i * 21 + 3 * math.sin(t * 4 + j * 0.8)) for j in range(9)]
            tp.poly(a + [(u, v_ + 21) for u, v_ in a[::-1]], fill=c, outline=B, w=3)
""",size=82,sfx="chime",tit="El pianista que llegó a primer ministro 🎹🇵🇱",alts=("300 conciertos por un país que no existía","De los teatros al Tratado de Versalles"),
 desc="Ignacy Jan Paderewski era uno de los pianistas más famosos del mundo. Entre 1915 y 1917 dio más de 300 conciertos en Estados Unidos, con un discurso por Polonia en cada uno, y donó lo que ganaba. En enero de 1919 fue nombrado primer ministro y en junio firmó el Tratado de Versalles. Después volvió al piano.",q="¿A qué músico votarías?",tags="#paderewski #piano #polonia #historia #curiosidadesdeguitarra",tt={"p":"En la Primera","m":"En mil nov"})

v(700,"El video que dejó chico al contador","cian","pop",
 "¡Este video dejó chico al contador de YouTube! Gangnam Style, del surcoreano Psy. El contador llegaba hasta dos mil ciento cuarenta y siete millones, y nadie imaginó que eso podía quedar corto. ¡Quedó corto! En dos mil catorce lo agrandaron: ahora aguanta más de nueve trillones de vistas. Nueve, con dieciocho ceros atrás. ¿Cuántas de esas vistas son tuyas?",
 ["ESTE VIDEO","DEJÓ CHICO AL","¡CONTADOR!"],"Gangnam","contador","¿¡TANTO!?",
 [(None,99),("El contador",111),("En dos mil",86)],[(None,"señala"),("contador","susto"),("Gangnam","explica"),("El contador","explica"),("Quedo corto","susto"),("En dos mil","explica"),("dieciocho","festeja"),("Cuantas","señala")],
 [("Gangnam","Quedo corto","GANGNAM STYLE,","DE PSY"),("Quedo corto","Nueve, con","SE PASÓ DEL","LÍMITE EN 2014"),("Nueve, con","Cuantas","AHORA AGUANTA","9 TRILLONES")],
 ("Cuantas","¿Cuántas de esas","vistas son tuyas?"),"der","circulo","luces","""
    k = P.fase(t, TT, ("q", "e"), 2.3)
    B = (20, 40, 56)
    P.tit(tp, w, ("¡A GALOPAR!", "¡CRAC!", "NUEVE Y 18 CEROS")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(255, 170, 190))
        for i in range(12):
            a = i * math.pi / 6 + t * 0.3
            tp.poly([(min(446, max(34, p_)), min(360, max(82, q_))) for p_, q_ in ((240, 230), (240 + 330 * math.cos(a), 230 + 330 * math.sin(a)), (240 + 330 * math.cos(a + 0.26), 230 + 330 * math.sin(a + 0.26)))], fill=(255, 200, 120))
        tp.rect(34, 336, 446, 360, fill=(240, 120, 150))
        for x, e, f in ((102, 0.7, 1), (378, 0.7, 2), (240, 1.0, 0)):
            j = abs(math.sin(t * 6 + f))
            y = 350 - 15 * j * e
            c = (80, 180, 220) if f == 0 else (WHITE if f == 1 else (120, 200, 110))
            P.figura(tp, x, y, e, c, pelo=(30, 26, 30), brazos=(-30, -30), codos=(-30, -30), boca=0.8, falda=None, largo=False, pant=(40, 40, 60), lentes=False, borde=B)
            h = y - 162 * e
            for d in (-1, 1):
                tp.ellipse(x + d * 13 * e - 12 * e, h - 10 * e, x + d * 13 * e + 12 * e, h + 9 * e, fill=(20, 20, 26), outline=B, w=2 * e)
            tp.line([(x - 26 * e, h - 5 * e), (x + 26 * e, h - 5 * e)], 4 * e, B)
            g = 8 * math.sin(t * 12 + f) * e
            for d in (-1, 1):
                p_ = [(x + d * 32 * e, y - 122 * e), (x + d * 42 * e, y - 88 * e), (x - d * 7 * e, y - 94 * e + g)]
                tp.line(p_, 24 * e, B)
                tp.line(p_, 16 * e, c)
                tp.circle(*p_[-1], 10 * e, fill=(244, 206, 170), outline=B, w=3 * e)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(30, 40, 70))
        r = 4 * math.sin(t * 40)
        tp.rect(48 + r, 178, 432 + r, 268, fill=(16, 18, 28), outline=(200, 210, 226), w=7, r=10)
        n = "2147483647"
        for i, c in enumerate(n):
            x = 74 + i * 37 + r
            q = P.giro(x, 223, 1, (0 if i < 6 else (-12, 14, -9, 18)[i - 6]))
            tp.poly([q(-16, -31), q(16, -31), q(16, 31), q(-16, 31)], fill=(230, 60, 60), outline=B, w=3)
            tp.text(q(0, 0)[0], q(0, 0)[1] + (0 if i < 6 else 7 * math.sin(t * 9 + i)), c, "arialblack", 35, WHITE)
        tp.line([(300, 170), (322, 200), (306, 224), (334, 250), (320, 276)], 6, (255, 230, 120))
        for i in range(7):
            u = (t * 1.1 + i / 7) % 1
            a = -2.6 + i * 0.7
            tp.poly([(324 + (30 + 90 * u) * math.cos(a) + p_, 214 + (30 + 34 * u) * math.sin(a) + q_) for p_, q_ in ((-7, 0), (0, -8), (8, 2), (1, 7))], fill=(255, 206, 90), outline=B, w=2)
        tp.text(240, 130, "¡NO ENTRA MÁS!", "arialblack", 30, (255, 220, 110))
        tp.text(240, 316, "LÍMITE ALCANZADO", "arialblack", 22, (230, 240, 250))
    else:
        tp.rect(34, 82, 446, 360, fill=(30, 40, 70))
        m_ = min(18, int(P.tramo(t, TT, "e", 2.6, 2.8) * 20))
        tp.text(72, 170, "9", "arialblack", 74, (255, 220, 90))
        for i in range(18):
            x, y = 134 + (i % 9) * 34, 150 + (i // 9) * 44
            on = i < m_
            tp.ellipse(x - 13, y - 17, x + 13, y + 17, outline=(90, 220, 255) if on else (70, 84, 120), w=8)
        tp.poly([(210, 244), (210, 324), (280, 284)], fill=(230, 50, 50))
        tp.rect(170, 232, 316, 340, outline=(230, 50, 50), w=9, r=22)
        for d in (-1, 1):
            for i in range(2):
                q = (243 + d * (110 + i * 34), 286 + 5 * math.sin(t * 5 + i))
                tp.circle(q[0], q[1] - 16, 11, fill=(244, 206, 170), outline=B, w=3)
                tp.poly([(q[0] - 14, q[1] + 30), (q[0] - 10, q[1] - 4), (q[0] + 10, q[1] - 4), (q[0] + 14, q[1] + 30)], fill=((255, 150, 170), (120, 200, 110))[i], outline=B, w=3)
""",size=80,sfx="buzz",tit="Este video le quedó grande a YouTube 📈🕺",alts=("El límite era 2.147.483.647… y se pasó","Nueve trillones por si acaso"),
 desc="YouTube contaba las reproducciones con un número entero de 32 bits, que llega hasta 2.147.483.647. En diciembre de 2014, «Gangnam Style» de Psy estaba por superarlo y la empresa anunció, medio en chiste, que había pasado el contador a 64 bits: ahora aguanta más de 9,2 trillones. Dijeron que nunca pensaron que un video se vería tanto.",q="¿Cuántas de esas vistas son tuyas?",tags="#gangnamstyle #psy #youtube #kpop #curiosidadesdeguitarra",tt={"q":"Quedó corto","e":"Nueve, con"})

v(679,"La pieza de guitarra sin dueño","lacre","vals",
 "¡Una de las piezas más famosas de la guitarra no tiene dueño! Seguro la conocés: es la Romanza de la película Juegos prohibidos. El que la grabó contaba que la había escrito él, de chico. El problema: existe una grabación de alrededor de mil novecientos, ¡y él todavía no había nacido! Por eso dice: autor anónimo. ¿La sabés tocar?",
 ["LA PIEZA","MÁS FAMOSA NO","TIENE DUEÑO"],"Seguro","no tiene dueno","¿¡DE NADIE!?",
 [(None,107),("El que la",80),("El problema",87)],[(None,"señala"),("no tiene dueno","susto"),("Seguro","explica"),("El que la","explica"),("El problema","susto"),("no habia nacido","festeja"),("Por eso","explica"),("La sabes","señala")],
 [("Seguro","El que la","LA ROMANZA DE","JUEGOS PROHIBIDOS"),("El que la","existe","DECÍA QUE LA","ESCRIBIÓ DE CHICO"),("existe","La sabes","HAY UN CILINDRO","DEL AÑO 1900")],
 ("La sabes","¿La sabés","tocar?"),"der","fundido","notas","""
    k = P.fase(t, TT, ("p", "a"), 2.3)
    B = (74, 30, 30)
    P.tit(tp, w, ("¿QUIÉN LA HIZO?", "NO DAN LAS CUENTAS", "DON ANÓNIMO")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(170, 60, 60))
        tp.poly([(96, 96), (372, 88), (384, 350), (106, 356)], fill=(255, 250, 234), outline=B, w=6)
        tp.text(238, 124, "ROMANZA", "arialblack", 34, B)
        tp.text(182, 156, "AUTOR:", "arialblack", 20, B)
        tp.text(284, 156, "¿¿¿???" if int(t * 3) % 2 else "_______", "arialblack", 22, (210, 50, 50))
        for f in range(2):
            y0 = 190 + f * 78
            for i in range(5):
                tp.line([(122 + f * 3, y0 + i * 10), (364 + f * 3, y0 + i * 10 - 4)], 3, (190, 170, 160))
            for i in range(9):
                x = 140 + i * 25 + f * 3
                u = (t * 2.2 + 18 - (i + f * 9)) % 18
                on = u < 1
                y = y0 + (34, 20, 6)[i % 3] - (7 if on else 0)
                c = (210, 50, 50) if on else B
                tp.ellipse(x - 8, y - 6, x + 8, y + 6, fill=c)
                tp.line([(x + 7, y), (x + 7, y - 30)], 4, c)
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(255, 236, 200))
        tp.rect(40, 318, 440, 360, fill=(190, 130, 90))
        tp.line([(240, 92), (240, 316)], 5, (200, 160, 120))
        tp.text(140, 112, "1900", "arialblack", 38, (200, 60, 50))
        tp.text(340, 112, "1927", "arialblack", 38, (40, 110, 160))
        tp.rect(74, 270, 206, 320, fill=(150, 90, 56), outline=B, w=5, r=6)
        for i in range(9):
            q = (t * 3 + i * 0.7) % 6.28
            tp.line([(98 + i * 7, 250 - 14 * abs(math.cos(q))), (98 + i * 7, 250 + 14 * abs(math.cos(q)))], 5, (120, 70, 50) if i % 2 else (170, 110, 80))
        tp.rect(94, 233, 158, 267, outline=B, w=5, r=8)
        tp.line([(158, 250), (186, 250), (186, 272)], 6, B)
        tp.poly([(136, 232), (112, 176), (70, 160), (180, 134), (166, 174), (150, 228)], fill=(240, 190, 80), outline=B, w=5)
        P.notas(tp, t, 176, 220, 224, 164, 2, (200, 60, 50), 0.6)
        z = P.giro(340, 246, 1, 5 * s)
        tp.poly([z(-74, 12), z(74, 12), z(58, 62), z(-58, 62)], fill=(120, 180, 220), outline=B, w=5)
        tp.poly(P.suave([z(-72, 64), z(0, 80), z(72, 64), z(0, 94)]), fill=(150, 90, 56), outline=B, w=4)
        tp.poly(P.suave([z(-24, 14), z(6, -8), z(64, 0), z(70, 16)]), fill=(255, 250, 240), outline=B, w=4)
        h = z(-34, -2)
        tp.circle(*h, 27, fill=(244, 206, 170), outline=B, w=5)
        tp.line([(h[0] - 3, h[1] - 26), (h[0] + 5, h[1] - 36)], 5, B)
        for d in (-1, 1):
            tp.arc(h[0] + d * 10, h[1] - 3, 5, 20, 160, 3, B)
        tp.circle(h[0], h[1] + 11, 5, fill=(210, 70, 80), outline=B, w=3)
        tp.text(384, 196, "¡GUGU!", "arialblack", 20, (40, 110, 160))
    else:
        tp.rect(40, 82, 440, 360, fill=(60, 50, 90))
        tp.poly([(150, 82), (330, 82), (412, 346), (68, 346)], fill=(100, 84, 140))
        tp.ellipse(110, 326, 370, 358, fill=(140, 120, 180))
        P.figura(tp, 240, 348, 1.02, (44, 38, 60), pelo=(44, 38, 60), piel=(150, 130, 170), brazos=(40, 58), codos=(64, 50), boca=0, falda=None, largo=False, pant=(36, 30, 50), guita="criolla", ojos=False, borde=(24, 18, 36))
        y = 348 - 164 * 1.02
        tp.ellipse(240 - 58, y - 34, 240 + 58, y - 12, fill=(30, 24, 44), outline=(24, 18, 36), w=4)
        tp.poly([(240 - 32, y - 24), (240 - 26, y - 62), (240 + 26, y - 62), (240 + 32, y - 24)], fill=(30, 24, 44), outline=(24, 18, 36), w=4)
        tp.rect(240 - 30, y - 34, 240 + 30, y - 25, fill=(210, 60, 60))
        tp.text(240, y + 3, "?", "arialblack", 40, (255, 220, 110))
        P.notas(tp, t, 340, 424, 186, 130, 3, (255, 220, 110), 0.75)
        P.notas(tp, t + 1.7, 60, 120, 186, 130, 2, (255, 220, 110), 0.75)
""",size=80,sfx="magia",tit="La pieza de guitarra que no tiene dueño 🎶🕵️",alts=("¿Quién escribió la Romanza?","Todos la tocan, nadie sabe de quién es"),
 desc="La «Romanza anónima» se hizo mundialmente famosa con la película francesa «Juegos prohibidos» (1952). El guitarrista que la grabó contaba que la había compuesto de chico para su madre, pero hay ediciones anteriores a su nacimiento y una grabación en cilindro de alrededor de 1900. Hasta hoy no se sabe quién la escribió.",q="¿La sabés tocar?",tags="#romanzaanonima #guitarraclasica #juegosprohibidos #guitarra #curiosidadesdeguitarra",tt={"p":"El problema","a":"Por eso"})

v(701,"La frase que Casablanca nunca dijo","pizarra","vals",
 "¡Una de las frases más famosas del cine nunca se dijo! En Casablanca nadie dice: tócala de nuevo, Sam. Ella dice: tócala, Sam. Y hay otra trampa: Dooley Wilson, el que hace de Sam, no sabía tocar el piano. ¡Era baterista! Cantaba él, pero movía las manos en el aire mientras un pianista tocaba fuera de cámara. ¿Vos te habías dado cuenta?",
 ["LA FRASE MÁS","FAMOSA DEL CINE","NO SE DIJO"],"En Casablanca","nunca se dijo","¿¡NUNCA!?",
 [(None,104),("Y hay otra",102),("Cantaba el",87)],[(None,"señala"),("nunca se dijo","susto"),("En Casablanca","explica"),("Y hay otra","explica"),("Era bater","susto"),("Cantaba el","explica"),("un pianista","festeja"),("Vos te","señala")],
 [("En Casablanca","Y hay otra","NO DICE","«DE NUEVO»"),("Y hay otra","Cantaba el","EL PIANISTA","ERA BATERISTA"),("Cantaba el","Vos te","OTRO TOCABA","FUERA DE CÁMARA")],
 ("Vos te","¿Vos te habías","dado cuenta?"),"izq","circulo","notas","""
    k = P.fase(t, TT, ("b", "c"), 2.3)
    B = TIZA
    N = (26, 40, 38)
    P.tit(tp, w, ("«TÓCALA, SAM»", "¡SOY BATERISTA!", "EL TRUCO")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def sam(x, y, e, **o):
        P.figura(tp, x, y, e, (150, 160, 158), pelo=(40, 36, 36), piel=(124, 84, 62), falda=None, largo=False, pant=(80, 92, 90), borde=N, **o)
        tp.poly([(x, y - 119 * e), (x - 15 * e, y - 128 * e), (x - 15 * e, y - 110 * e)], fill=(210, 80, 80), outline=N, w=3 * e)
        tp.poly([(x, y - 119 * e), (x + 15 * e, y - 128 * e), (x + 15 * e, y - 110 * e)], fill=(210, 80, 80), outline=N, w=3 * e)

    def piano(x, y):
        tp.rect(x, y - 96, x + 128, y, fill=(240, 236, 220), outline=N, w=5, r=4)
        tp.rect(x - 8, y - 104, x + 136, y - 92, fill=(210, 206, 190), outline=N, w=4)
        tp.rect(x - 16, y - 62, x + 60, y - 48, fill=WHITE, outline=N, w=4)
        for i in range(6):
            tp.rect(x - 8 + i * 12, y - 62, x - 3 + i * 12, y - 54, fill=N)
        tp.rect(x - 14, y - 48, x - 4, y, fill=(210, 206, 190), outline=N, w=3)
    if k == 0:
        for q in (0,):
            tp.rect(34, 90, 446, 350, fill=(74, 96, 92), outline=B, w=5, r=8)
        for i in range(11):
            tp.rect(44 + i * 37, 96, 62 + i * 37, 106, fill=N, r=2)
            tp.rect(44 + i * 37, 334, 62 + i * 37, 344, fill=N, r=2)
        piano(256, 326)
        sam(214, 326, 0.86, brazos=(22, 70), codos=(30, 16), boca=0)
        P.figura(tp, 92, 326, 0.86, (250, 246, 236), pelo=(230, 200, 130), brazos=(18, 36), codos=(20, 70), boca=0.7, falda="larga", borde=N)
        tp.rect(66, 114, 246, 154, fill=WHITE, outline=N, w=4, r=14)
        tp.poly([(92, 151), (104, 172), (118, 151)], fill=WHITE)
        tp.line([(92, 154), (104, 172), (118, 154)], 4, N)
        tp.text(156, 134, "TÓCALA, SAM", "arialblack", 21, N)
        tp.text(348, 134, "DE NUEVO", "arialblack", 24, (180, 200, 196))
        tp.line([(282, 142 + 2 * s), (414, 126 - 2 * s)], 7, (240, 90, 80))
    elif k == 1:
        a = abs(math.sin(t * 9))
        for i, (x, y, r, c) in enumerate(((150, 252, 34, (220, 90, 80)), (328, 252, 34, (220, 90, 80)), (240, 300, 58, (240, 200, 110)))):
            tp.circle(x, y, r, fill=c, outline=B, w=6)
            tp.circle(x, y, r - 11, fill=(240, 236, 220), outline=N, w=3)
        for d in (-1, 1):
            tp.line([(240 + d * 150, 350), (240 + d * 150, 196)], 6, B)
            q = 6 * math.sin(t * 9 + d)
            tp.line([(240 + d * 150 - 46, 196 - q * d), (240 + d * 150 + 46, 196 + q * d)], 9, (250, 210, 110))
        sam(240, 330, 0.98, brazos=(60 + 30 * a, 90 - 30 * a), codos=(70, 70), boca=1.0)
        tp.circle(240, 304, 52, fill=(240, 200, 110), outline=B, w=6)
        tp.circle(240, 304, 40, fill=(240, 236, 220), outline=N, w=3)
        tp.text(240, 304, "SAM", "arialblack", 24, N)
        for d, u in ((-1, a), (1, 1 - a)):
            tp.line([(240 + d * 58, 214 - 26 * u), (240 + d * 98, 236 - 60 * u)], 7, (250, 240, 214))
        tp.text(92, 122, "¡PUM!", "arialblack", 28, (250, 210, 110))
        tp.text(392, 122, "¡TAS!", "arialblack", 28, (250, 210, 110))
    else:
        tp.rect(34, 90, 446, 350, fill=(74, 96, 92), outline=B, w=5, r=8)
        piano(150, 338)
        a = 8 * math.sin(t * 10)
        sam(102, 338, 0.86, brazos=(20, 70 + a), codos=(30, 16 - a), boca=1.0)
        for i in range(6):
            x0 = 284 + i * 9 + 2 * math.sin(t * 1.6 + i)
            tp.rect(x0, 94, x0 + 10, 346, fill=((190, 60, 60), (150, 40, 46))[i % 2])
        tp.rect(340, 242, 444, 338, fill=(120, 80, 60), outline=N, w=5, r=4)
        tp.rect(334, 268, 392, 282, fill=WHITE, outline=N, w=4)
        P.figura(tp, 388, 344, 0.78, (110, 150, 200), pelo=(150, 100, 60), brazos=(66 + a, 14), codos=(20, 20), boca=0.2, falda=None, largo=False, pant=(60, 70, 90), lentes=True, borde=N)
        tp.text(162, 126, "HACE COMO QUE…", "arialblack", 20, (230, 240, 236))
        tp.text(392, 126, "¡SHHH!", "arialblack", 22, (250, 210, 110))
        P.notas(tp, t, 356, 430, 178, 160, 2, (250, 210, 110), 0.42)
""",size=70,sfx="magia",tit="«Tócala de nuevo, Sam»: nadie lo dijo 🎬🎹",alts=("El pianista de Casablanca no sabía piano","La frase de cine que inventamos entre todos"),
 desc="En «Casablanca» (1942), Ilsa le pide al pianista: «Tócala, Sam. Toca “As Time Goes By”». El «de nuevo» se lo agregó la gente. Dooley Wilson, que hacía de Sam, era cantante y baterista: la voz es suya, pero el piano lo tocó un pianista de estudio, fuera de cámara.",q="¿Vos te habías dado cuenta?",tags="#casablanca #cine #piano #musicadecine #curiosidadesdeguitarra",tt={"b":"Y hay otra","c":"Cantaba él"})

v(702,"El hit con botellas de leche","turquesa","pop",
 "¡En Sweet Dreams hay botellas de leche tocando! El dúo Eurythmics estaba lleno de deudas y grababa en un altillo. Para el medio del tema querían un sonido raro. Agarraron botellas, les fueron echando agua hasta que cada una dio la nota justa, y les pegaron con palitos. Ese tema llegó al número uno en Estados Unidos. ¿Qué cosa de tu cocina suena bien?",
 ["ESTE HIT TIENE","BOTELLAS","DE LECHE"],"El duo","botellas de leche","¿¡BOTELLAS!?",
 [(None,86),("El duo",114),("Ese tema",103)],[(None,"señala"),("botellas de leche","susto"),("El duo","explica"),("Agarraron","explica"),("cada una","festeja"),("Ese tema","festeja"),("Que cosa","señala")],
 [("El duo","Agarraron","EURYTHMICS,","EN UN ALTILLO"),("Agarraron","Ese tema","MÁS AGUA =","OTRA NOTA"),("Ese tema","Que cosa","NÚMERO UNO EN","ESTADOS UNIDOS")],
 ("Que cosa","¿Qué cosa de tu","cocina suena bien?"),"der","barrido","notas","""
    k = P.fase(t, TT, ("b", "u"), 2.3)
    B = (30, 50, 60)
    P.tit(tp, w, ("SIN UN PESO", "AFINANDO CON AGUA", "¡DISCO DE LECHE!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def botella(x, y, e, agua, col=(120, 200, 230), on=False, ang=0):
        z = P.giro(x, y, e, ang)
        forma = [z(-22, 0), z(-25, -8), z(-25, -74), z(-20, -92), z(-12, -108), z(-12, -126), z(12, -126), z(12, -108), z(20, -92), z(25, -74), z(25, -8), z(22, 0)]
        tp.poly(forma, fill=(236, 248, 250), outline=B, w=5 * e)
        h = 6 + 66 * agua
        tp.poly([z(-21, -4), z(-21, -h), z(21, -h), z(21, -4)], fill=col)
        tp.line([z(-14, -70), z(-14, -40)], 5 * e, WHITE)
        tp.poly([z(-15, -122), z(-15, -134), z(15, -134), z(15, -122)], fill=(255, 220, 110) if on else (230, 90, 90), outline=B, w=4 * e)

    def annie(x, y, e, **o):
        P.figura(tp, x, y, e, (50, 50, 66), pelo=(240, 120, 50), falda=None, largo=False, pant=(50, 50, 66), borde=B, **o)
        h = y - 190 * e
        tp.poly(P.suave([(x - 31 * e, h + 16 * e), (x - 28 * e, h - 10 * e), (x, h - 20 * e), (x + 28 * e, h - 10 * e), (x + 31 * e, h + 16 * e), (x + 16 * e, h + 4 * e), (x - 16 * e, h + 4 * e)]), fill=(240, 120, 50), outline=B, w=3 * e)

    def dave(x, y, e, **o):
        P.figura(tp, x, y, e, (120, 80, 160), pelo=(110, 70, 44), barba=(110, 70, 44), falda=None, largo=False, pant=(60, 70, 100), lentes=True, borde=B, **o)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(206, 160, 120))
        tp.poly([(44, 82), (150, 82), (44, 210)], fill=(166, 116, 84))
        tp.poly([(446, 82), (340, 82), (446, 210)], fill=(166, 116, 84))
        tp.rect(44, 330, 446, 360, fill=(150, 100, 74))
        tp.circle(245, 124, 30, fill=(160, 214, 240), outline=B, w=6)
        tp.line([(245, 94), (245, 154)], 4, B)
        tp.line([(215, 124), (275, 124)], 4, B)
        tp.rect(184, 258, 306, 334, fill=(80, 84, 100), outline=B, w=6, r=6)
        for d in (-1, 1):
            c = (245 + d * 30, 286)
            tp.circle(*c, 20, fill=(230, 230, 236), outline=B, w=4)
            for i in range(3):
                q = t * 3 + i * 2.09
                tp.line([c, (c[0] + 15 * math.cos(q), c[1] + 15 * math.sin(q))], 4, B)
        for i in range(5):
            tp.rect(200 + i * 20, 314, 212 + i * 20, 326, fill=((230, 80, 80), (250, 200, 90))[(i + int(t * 4)) % 2])
        annie(116, 352, 0.94, brazos=(20, 34), codos=(30, 70), boca=-0.4)
        dave(376, 352, 0.94, brazos=(34, 20), codos=(70, 30), boca=-0.4)
        tp.text(116, 122, "¿PLATA?", "arialblack", 21, B)
        tp.text(384, 122, "CERO", "arialblack", 23, (200, 50, 50))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(190, 236, 226))
        tp.rect(44, 316, 446, 360, fill=(180, 120, 80), outline=B, w=5)
        u = (t * 1.6) % 5
        for i in range(5):
            on = int(u) == i
            botella(96 + i * 60, 318, 1.0, 0.95 - i * 0.2, on=on)
            if on:
                P.rayos(tp, 96 + i * 60, 184, 12, 26, 7, (230, 90, 60), t, 5)
        f = u % 1
        i = int(u)
        x = 96 + i * 60 + (60 * smooth(max(0, (f - 0.55) / 0.45)) if i < 4 else -240 * smooth(max(0, (f - 0.55) / 0.45)))
        y = 226 - 34 * (1 - abs(1 - 2 * f)) if f > 0.12 else 226
        tp.line([(x + 14, y - 4), (x + 84, y - 70)], 13, B)
        tp.line([(x + 14, y - 4), (x + 84, y - 70)], 7, (240, 200, 130))
        tp.circle(x + 14, y - 4, 12, fill=(230, 90, 90), outline=B, w=4)
        tp.circle(x + 84, y - 70, 14, fill=(244, 206, 170), outline=B, w=4)
        tp.text(106, 112, "GRAVE", "arialblack", 20, B)
        tp.text(388, 112, "AGUDO", "arialblack", 20, B)
        P.notas(tp, t, 384, 428, 300, 160, 2, (0, 120, 130), 0.7)
    else:
        tp.rect(44, 82, 446, 360, fill=(255, 224, 130))
        for i in range(12):
            q = i * math.pi / 6 + t * 0.25
            tp.poly([(min(446, max(44, a)), min(360, max(82, b))) for a, b in ((245, 220), (245 + 330 * math.cos(q), 220 + 330 * math.sin(q)), (245 + 330 * math.cos(q + 0.26), 220 + 330 * math.sin(q + 0.26)))], fill=(255, 238, 180))
        for x, h, c, n in ((132, 44, (190, 200, 210), "2"), (358, 30, (220, 160, 110), "3"), (245, 78, (250, 190, 60), "1")):
            tp.rect(x - 54, 360 - h, x + 54, 360, fill=c, outline=B, w=5)
            tp.text(x, 360 - h / 2 + 1, n, "arialblack", 30 if h > 40 else 22, B)
        botella(245, 282 - 7 * abs(math.sin(t * 5)), 1.1, 0.7, col=(255, 252, 244), on=True)
        for d in (-1, 1):
            tp.circle(245 + d * 9, 232 - 7 * abs(math.sin(t * 5)), 4, fill=B)
        tp.arc(245, 240 - 7 * abs(math.sin(t * 5)), 9, 20, 160, 4, B)
        annie(132, 316, 0.72, brazos=(150, 60), codos=(10, 30), boca=1.0)
        dave(358, 330, 0.72, brazos=(60, 150), codos=(30, 10), boca=1.0)
        for i in range(18):
            x = 52 + (i * 157.3) % 386
            tp.rect(x, 88 + (i * 71.3 + t * 80) % 262, x + 8, 94 + (i * 71.3 + t * 80) % 262, fill=((230, 80, 90), (60, 160, 200), (120, 190, 90))[i % 3])
""",size=80,sfx="boom",tit="Sweet Dreams tiene botellas de leche 🥛🎶",alts=("El hit que se grabó en un altillo","Afinaron botellas con agua… y fue número uno"),
 desc="Eurythmics (Annie Lennox y Dave Stewart) grabó «Sweet Dreams (Are Made of This)» en un pequeño estudio en un altillo del norte de Londres. Stewart contó que en el medio del tema se escuchan botellas de leche: les fueron echando agua hasta que daban la nota justa. En 1983 llegó al número uno en Estados Unidos.",q="¿Qué cosa de tu cocina suena bien?",tags="#eurythmics #sweetdreams #annielennox #ochentas #curiosidadesdeguitarra",tt={"b":"Agarraron","u":"Ese tema"})

v(703,"Cuatro notas que daban miedo","lima","rock",
 "¡Este jueguito te aceleraba el corazón con cuatro notas! Space Invaders, Japón, mil novecientos setenta y ocho. Se lo considera el primer videojuego con música de fondo sin parar: cuatro notas graves que bajan y se repiten. El creador quería que sonara como un latido. Y a medida que los marcianos se acercaban, ¡más rápido iba! ¿A cuál jugabas vos?",
 ["CUATRO NOTAS","TE ACELERABAN","EL CORAZÓN"],"Space","cuatro notas","¡TUN, TUN!",
 [(None,99),("Se lo cons",128),("Y a medida",125)],[(None,"señala"),("cuatro notas","susto"),("Space","explica"),("Se lo cons","explica"),("El creador","explica"),("como un latido","festeja"),("Y a medida","susto"),("A cual","señala")],
 [("Space","cuatro notas graves","SPACE INVADERS,","JAPÓN, 1978"),("cuatro notas graves","Y a medida","COMO LOS LATIDOS","DE UN CORAZÓN"),("Y a medida","A cual","MÁS CERCA,","MÁS RÁPIDO")],
 ("A cual","¿A cuál jugabas","vos?"),"izq","persiana","luces","""
    k = P.fase(t, TT, ("n", "m"), 2.3)
    B = (24, 40, 20)
    L = (150, 255, 90)
    P.tit(tp, w, ("INSERTE FICHA", "TUN, TUN, TUN, TUN", "¡AAAAH!")[k], AC, m=46)
    A1 = ("..#....#..", "...#..#...", "..######..", ".##.##.##.", "##########", "#.######.#", "#.#....#.#", "..##..##..")
    A2 = (".#......#.", "#..#..#..#", "#.######.#", "####..####", "##########", ".########.", "..#....#..", ".#......#.")

    def bicho(x, y, p, c, f=0):
        m = (A1, A2)[f]
        for j, r in enumerate(m):
            i = 0
            while i < 10:
                if r[i] == "#":
                    e = i
                    while e < 10 and r[e] == "#":
                        e += 1
                    if not (j == 3 and 0):
                        tp.rect(x + (i - 5) * p, y + (j - 4) * p, x + (e - 5) * p, y + (j - 3) * p, fill=c)
                    i = e
                else:
                    i += 1

    def nave(x, y, p, c):
        tp.rect(x - p, y - 5 * p, x + p, y - 3 * p, fill=c)
        tp.rect(x - 5 * p, y - 3 * p, x + 5 * p, y - 1.6 * p, fill=c)
        tp.rect(x - 7 * p, y - 1.6 * p, x + 7 * p, y + 1.6 * p, fill=c)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(40, 24, 70))
        for i in range(26):
            tp.circle(40 + (i * 157.3 + (i * i * 31.7) % 97) % 400, 88 + (i * 71.9) % 262, 2.4, fill=WHITE)
        tp.poly([(150, 356), (150, 128), (174, 96), (306, 96), (330, 128), (330, 356)], fill=(60, 70, 160), outline=(20, 14, 40), w=7)
        tp.rect(168, 100, 312, 126, fill=(255, 220, 90), outline=(20, 14, 40), w=5)
        tp.text(240, 114, "MARCIANOS", "arialblack", 18, (120, 30, 60))
        tp.rect(170, 138, 310, 244, fill=(10, 14, 20), outline=(20, 14, 40), w=6, r=8)
        g = int(t * 2) % 2
        for j in range(2):
            for i in range(4):
                bicho(194 + i * 31 + (4 if g else -4), 164 + j * 30, 2.4, (L, (90, 230, 255))[j], g)
        nave(240 + 40 * math.sin(t * 1.4), 232, 2.4, (255, 120, 90))
        tp.poly([(150, 276), (330, 276), (346, 306), (134, 306)], fill=(90, 100, 200), outline=(20, 14, 40), w=6)
        q = 9 * math.sin(t * 5)
        tp.line([(196, 288), (196 + q, 258)], 7, (20, 14, 40))
        tp.circle(196 + q, 256, 10, fill=(230, 60, 70), outline=(20, 14, 40), w=4)
        for i in range(2):
            tp.circle(262 + i * 30, 291, 9, fill=((255, 220, 90), (90, 230, 120))[i], outline=(20, 14, 40), w=4)
        tp.rect(222, 322, 258, 346, fill=(30, 30, 50), outline=(200, 210, 226), w=4)
        u = (t * 0.7) % 1
        if u < 0.8:
            tp.ellipse(240 - 15 + 90 * (1 - u / 0.8), 318 - 15 - 40 * math.sin(u / 0.8 * 3.14), 240 + 15 + 90 * (1 - u / 0.8), 318 + 15 - 40 * math.sin(u / 0.8 * 3.14), fill=(255, 220, 90), outline=(20, 14, 40), w=4)
        for x, c, e in ((82, (230, 90, 90), 0), (400, (90, 200, 220), 1)):
            bicho(x, 180 + 14 * math.sin(t * 2 + e), 7, c, (g + e) % 2)
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(20, 26, 40))
        u = (t * 1.7) % 4
        on = int(u)
        for i in range(4):
            x, y = 92 + i * 60, 150 + i * 40
            a = i == on
            c = L if a else (70, 110, 60)
            tp.rect(x - 24, y - 15, x + 24, y + 15, fill=c)
            tp.text(x, y + 1, "TUN", "arialblack", 19, B if a else (20, 26, 40))
            if i < 3:
                for j in range(3):
                    tp.rect(x + 30 + j * 9, y + 6 + j * 9, x + 36 + j * 9, y + 12 + j * 9, fill=(90, 120, 90))
        r = 1 + 0.16 * max(0, 1 - (u % 1) * 3)
        C = (".##..##.", "########", "########", "########", ".######.", "..####..", "...##...")
        p = 13 * r
        for j, f in enumerate(C):
            for i, c in enumerate(f):
                if c == "#":
                    tp.rect(362 + (i - 4) * p, 168 + (j - 3.5) * p, 362 + (i - 3) * p + 1, 168 + (j - 2.5) * p + 1, fill=(255, 170, 180) if (i, j) in ((1, 1), (2, 1), (1, 2)) else (240, 60, 80))
        pts = [(48, 338)]
        for i in range(4):
            x = 78 + i * 92
            pts += [(x, 338), (x + 12, 322 if i != on else 304), (x + 24, 352), (x + 36, 338)]
        tp.line(pts + [(436, 338)], 6, (240, 60, 80))
    else:
        tp.rect(34, 82, 446, 360, fill=(20, 26, 40))
        c = (t * 0.24) % 1
        g = int(t * (3 + 9 * c)) % 2
        y0 = 118 + 74 * c
        for j in range(3):
            for i in range(6):
                if (i * 7 + j * 5) % 18 < 18 - int(9 * c):
                    bicho(92 + i * 58 + (9 if g else -9), y0 + j * 40, 3.8, (L, (90, 230, 255), (255, 140, 200))[j], g)
        x = 240 + 90 * math.sin(t * 4)
        nave(x, 340, 5, (255, 120, 90))
        tp.line([(x, 306 - (t * 260) % 60), (x, 290 - (t * 260) % 60)], 5, WHITE)
        tp.circle(x - 13, 339, 4, fill=WHITE)
        tp.circle(x + 13, 339, 4, fill=WHITE)
""",size=78,sfx="buzz",tit="Las cuatro notas que te aceleraban el corazón 👾💓",alts=("El primer videojuego con música sin parar","Sonaba como un latido, y no era casualidad"),
 desc="«Space Invaders» (1978), de Tomohiro Nishikado, es considerado el primer videojuego con música de fondo continua: cuatro notas graves que bajan y se repiten. Nishikado quería un sonido parecido al de un corazón, y la música se acelera a medida que avanzan los invasores.",q="¿A cuál jugabas vos?",tags="#spaceinvaders #videojuegos #retro #arcade #curiosidadesdeguitarra",tt={"n":"cuatro notas graves","m":"Y a medida"})

v(704,"La canción que dura mil años","azul","lofi",
 "¡Hay una canción que dura mil años! Se llama Longplayer y arrancó con el año dos mil. La inventó Jem Finer, de los Pogues: son grabaciones de cuencos tibetanos que una computadora va mezclando, y ninguna combinación se repite. Suena ahora, en un faro de Londres. Y termina el último segundo del año dos mil novecientos noventa y nueve. ¿Te quedás hasta el final?",
 ["ESTA CANCIÓN","DURA","¡MIL AÑOS!"],"Se llama","mil anos","¿¡MIL AÑOS!?",
 [(None,105),("La invento",126),("Y termina",113)],[(None,"señala"),("mil anos","susto"),("Se llama","explica"),("La invento","explica"),("ninguna","susto"),("Suena ahora","festeja"),("Y termina","explica"),("Te quedas","señala")],
 [("Se llama","La invento","LONGPLAYER,","DESDE EL AÑO 2000"),("La invento","Suena ahora","CUENCOS QUE NUNCA","SE REPITEN IGUAL"),("Suena ahora","Te quedas","EN UN FARO,","HASTA EL 2999")],
 ("Te quedas","¿Te quedás hasta","el final?"),"der","fundido","luces","""
    k = P.fase(t, TT, ("c", "f"), 2.3)
    B = (24, 40, 76)
    P.tit(tp, w, ("RECIÉN EMPIEZA", "NUNCA SE REPITE", "¿FALTA MUCHO?")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(190, 214, 250))
        tp.rect(120, 90, 360, 356, fill=(40, 50, 90), outline=B, w=7, r=24)
        tp.rect(136, 106, 344, 248, fill=(110, 90, 190), r=12)
        tp.ellipse(170, 214, 310, 238, fill=(80, 62, 150))
        tp.poly(P.suave([(176, 158), (188, 206), (216, 226), (264, 226), (292, 206), (304, 158)]), fill=(240, 190, 90), outline=B, w=5)
        tp.ellipse(174, 142, 306, 172, fill=(190, 130, 60), outline=B, w=5)
        for i in range(3):
            u = (t * 0.7 + i / 3) % 1
            for a in (0, 180):
                tp.arc(240, 178, 74 + 20 * u, a - 24, a + 24, 5, (230, 220, 255))
        tp.text(240, 268, "LONGPLAYER", "arialblack", 21, WHITE)
        tp.rect(144, 290, 336, 300, fill=(90, 104, 150), r=5)
        tp.rect(144, 290, 150, 300, fill=(90, 220, 255), r=3)
        tp.circle(150, 295, 9, fill=WHITE, outline=B, w=3)
        tp.text(142, 320, "AÑO 27", "arialblack", 16, WHITE, anchor="lm")
        tp.text(338, 320, "1000", "arialblack", 16, WHITE, anchor="rm")
        for d in (-1, 1):
            tp.rect(240 + d * 6 - 4, 312, 240 + d * 6 + 4, 336, fill=WHITE)
        P.notas(tp, t, 58, 100, 310, 140, 2, (40, 100, 210), 0.8)
        P.notas(tp, t + 1.3, 384, 428, 310, 140, 2, (40, 100, 210), 0.8)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(50, 40, 90))
        C = ((240, 190, 90), (230, 150, 80), (250, 214, 130))
        n = 0
        for r, m, e in ((112, 11, 0.55), (58, 6, 0.7)):
            for i in range(m):
                q = i * 6.283 / m + t * (0.18 if r > 80 else -0.26)
                x, y = 240 + 1.62 * r * math.cos(q), 224 + r * math.sin(q)
                on = (int(t * 2.4) * 5 + int(t * 2.4 / 3) * 3 + n * 7) % 17 in (0, 4, 9)
                h = 30 * e
                if on:
                    tp.circle(x, y, 44 * e, fill=(110, 90, 190))
                tp.poly([(x - 32 * e, y - 8 * e), (x - 24 * e, y + 16 * e), (x - 10 * e, y + 25 * e), (x + 10 * e, y + 25 * e), (x + 24 * e, y + 16 * e), (x + 32 * e, y - 8 * e)], fill=(255, 240, 170) if on else C[n % 3], outline=B, w=4)
                tp.ellipse(x - 33 * e, y - 18 * e, x + 33 * e, y + 3 * e, fill=(170, 110, 60), outline=B, w=3)
                n += 1
        tp.rect(206, 198, 274, 250, fill=(30, 36, 60), outline=(150, 200, 255), w=5, r=8)
        tp.text(240, 224, ("♪♫", "♫♪♪", "♩♪")[int(t * 2) % 3], "arialblack", 24, (120, 230, 160))
    else:
        tp.rect(28, 82, 452, 360, fill=(40, 60, 120))
        for i in range(20):
            tp.circle(34 + (i * 157.3 + (i * i * 31.7) % 97) % 410, 88 + (i * 61.9) % 150, 2.6, fill=WHITE)
        tp.rect(28, 316, 452, 360, fill=(30, 90, 150))
        tp.poly([(40, 330), (86, 306), (250, 306), (292, 330)], fill=(120, 104, 110), outline=B, w=5)
        q = 0.5 * math.sin(t * 0.9)
        for d in (0, 1):
            a = q + d * 3.1416
            tp.poly([(min(452, max(28, u)), v_) for u, v_ in ((120, 142), (120 + 300 * math.cos(a - 0.14), 142 + 60 * math.sin(a - 0.14)), (120 + 300 * math.cos(a + 0.14), 142 + 60 * math.sin(a + 0.14)))], fill=(120, 140, 190))
        tp.poly([(88, 312), (98, 170), (142, 170), (152, 312)], fill=WHITE, outline=B, w=6)
        for i in range(2):
            y = 206 + i * 52
            tp.poly([(98 - (y - 170) * 0.07, y), (142 + (y - 170) * 0.07, y), (142 + (y - 144) * 0.07, y + 26), (98 - (y - 144) * 0.07, y + 26)], fill=(220, 70, 70), outline=B, w=3)
        tp.rect(102, 124, 138, 170, fill=(255, 236, 140), outline=B, w=5)
        tp.poly([(94, 126), (120, 94), (146, 126)], fill=(220, 70, 70), outline=B, w=5)
        P.notas(tp, t, 160, 214, 178, 130, 2, (255, 236, 140), 0.6)
        P.figura(tp, 224, 318, 0.72, (110, 170, 120), pelo=(240, 240, 244), brazos=(18, 26), codos=(16, 60), boca=-0.2, falda=None, largo=False, pant=(90, 80, 110), borde=B)
        y = 318 - 150 * 0.72
        tp.poly(P.suave([(224 - 21, y), (224 - 24, y + 52), (224 + 4 * s, y + 104), (224 + 24, y + 52), (224 + 21, y), (224, y + 9)]), fill=(240, 240, 244), outline=B, w=4)
        tp.rect(306, 176, 438, 302, fill=WHITE, outline=B, w=6, r=8)
        tp.rect(306, 176, 438, 208, fill=(220, 70, 70), outline=B, w=6, r=8)
        tp.text(372, 194, "DICIEMBRE", "arialblack", 16, WHITE)
        tp.text(372, 254, "2999", "arialblack", 42, B)
""",size=84,sfx="chime",tit="La canción que dura mil años ⏳🎶",alts=("Empezó en el 2000 y termina en el 2999","Ahora mismo suena en un faro"),
 desc="«Longplayer», de Jem Finer (músico de los Pogues), empezó a sonar a la medianoche del 31 de diciembre de 1999 y está pensada para seguir sin repetirse hasta el último momento de 2999. Combina seis fragmentos de una grabación de cuencos tibetanos y se puede escuchar en el faro de Trinity Buoy Wharf, en Londres, y por internet.",q="¿Te quedás hasta el final?",tags="#longplayer #milaños #musica #londres #curiosidadesdeguitarra",tt={"c":"La inventó","f":"Suena ahora"})
