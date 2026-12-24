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
