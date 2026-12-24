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
