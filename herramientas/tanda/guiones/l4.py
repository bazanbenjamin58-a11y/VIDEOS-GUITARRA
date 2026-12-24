v(641,"El órgano que inventó un relojero","oro","blues",
 "¡Este órgano lo inventó un fabricante de relojes! Laurens Hammond tenía una fábrica en Chicago, y estaba por fundirse. Entonces miró el motorcito que movía las agujas, y pensó: ¿y si hace girar otra cosa? Puso ruedas dentadas frente a un imán, y cada rueda dio una nota. Henry Ford lo escuchó, ¡y encargó seis! ¿Dónde escuchaste un Hammond?",
 ["ESTE ÓRGANO","LO INVENTÓ UN","RELOJERO"],"Laurens","de relojes","¿¡DE RELOJES!?",
 [(None,81),("Puso ruedas",111),("Henry Ford",91)],[(None,"señala"),("de relojes","susto"),("Laurens","explica"),("fundirse","susto"),("Puso ruedas","explica"),("encargo seis","festeja"),("Donde escuchaste","señala")],
 [("Laurens","Puso ruedas","LAURENS HAMMOND,","CHICAGO"),("Puso ruedas","Henry Ford","CADA RUEDA,","UNA NOTA"),("Henry Ford","Donde escuchaste","HENRY FORD","COMPRÓ SEIS")],
 ("Donde escuchaste","¿Dónde escuchaste","un Hammond?"),"izq","circulo","luces","""
    k = P.fase(t, TT, ("r", "f"), 2.3)
    B = (34, 24, 14)
    P.tit(tp, w, ("¡SE FUNDE TODO!", "GIRA Y SUENA", "¡DEME SEIS!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(236, 214, 170))
        tp.circle(148, 214, 92, fill=(250, 246, 236), outline=B, w=8)
        tp.circle(148, 214, 80, outline=(200, 160, 90), w=3)
        for i in range(12):
            a = i * math.pi / 6
            tp.line([(148 + 66 * math.sin(a), 214 - 66 * math.cos(a)), (148 + 76 * math.sin(a), 214 - 76 * math.cos(a))], 6 if i % 3 == 0 else 3, B)
        a, b = t * 1.6, t * 0.35 + 2
        tp.line([(148, 214), (148 + 60 * math.sin(a), 214 - 60 * math.cos(a))], 6, B)
        tp.line([(148, 214), (148 + 40 * math.sin(b), 214 - 40 * math.cos(b))], 9, B)
        tp.circle(148, 214, 9, fill=(200, 60, 50), outline=B, w=3)
        tp.text(148, 246, "HAMMOND", "arialblack", 13, B)
        tp.rect(276, 100, 430, 226, fill=WHITE, outline=B, w=5, r=4)
        p_ = [(290, 124), (320, 140), (346, 132), (372, 176), (394, 170), (416, 210)]
        n = 1 + (t * 0.8) % 1 * 5.99
        tp.line(p_[:max(2, int(n) + 1)], 7, (214, 50, 50))
        tp.text(384, 118, "VENTAS", "arialblack", 14, B)
        P.figura(tp, 350, 356, 0.86, (90, 90, 110), pelo=(120, 90, 60), brazos=(152, 152), codos=(44, 44), boca=-0.8, falda=None, largo=False, pant=(70, 70, 90), borde=B)
        tp.rect(34, 356, 446, 362, fill=(150, 100, 60))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(60, 48, 40))
        x, y = 158, 222
        n = 14
        a0 = t * 2.4
        tp.poly([(x + (96 if i % 4 in (0, 1) else 80) * math.cos(a0 + i * math.pi / (2 * n)), y + (96 if i % 4 in (0, 1) else 80) * math.sin(a0 + i * math.pi / (2 * n))) for i in range(4 * n)], fill=(214, 200, 170), outline=(250, 230, 180), w=4)
        tp.circle(x, y, 56, fill=(190, 172, 140), outline=B, w=4)
        for i in range(5):
            tp.circle(x + 34 * math.cos(a0 + i * 1.257), y + 34 * math.sin(a0 + i * 1.257), 9, fill=(60, 48, 40))
        tp.circle(x, y, 14, fill=(120, 100, 80), outline=B, w=4)
        tp.rect(268, 206, 340, 238, fill=(214, 60, 50), outline=(250, 230, 180), w=4, r=5)
        tp.rect(262, 210, 286, 234, fill=(230, 234, 240), outline=(250, 230, 180), w=3)
        for i in range(5):
            tp.line([(296 + i * 9, 202), (296 + i * 9, 242)], 4, (240, 170, 80))
        tp.text(304, 184, "IMÁN", "arialblack", 18, (250, 230, 180))
        P.onda(tp, 346, 440, 222, 26, t, (255, 214, 90), 7, 0.13, 0)
        tp.text(384, 298, ("LA", "SI", "DO", "MI")[int(t * 0.8) % 4], "arialblack", 48 + 3 * s, (255, 214, 90))
        P.notas(tp, t, 330, 430, 110, 176, 3, (255, 214, 90), 0.9)
        tp.text(158, 340, "91 RUEDAS", "arialblack", 21, (250, 230, 180))
    else:
        tp.rect(34, 82, 446, 360, fill=(240, 222, 184))
        for i in range(6):
            x, y = 92 + (i % 3) * 78, 136 + (i // 3) * 106 + 3 * math.sin(t * 3 + i)
            tp.rect(x - 33, y - 20, x + 33, y + 36, fill=(146, 88, 50), outline=B, w=4, r=4)
            tp.rect(x - 27, y - 32, x + 27, y - 16, fill=(120, 70, 40), outline=B, w=3)
            for q in range(2):
                tp.rect(x - 28, y - 8 + q * 13, x + 28, y + 2 + q * 13, fill=WHITE, outline=B, w=2)
                for j in range(7):
                    tp.line([(x - 21 + j * 7, y - 8 + q * 13), (x - 21 + j * 7, y + 2 + q * 13)], 1.6, B)
            for d in (-1, 1):
                tp.line([(x + d * 27, y + 36), (x + d * 27, y + 48)], 6, B)
        tp.text(170, 324, "× 6", "arialblack", 40, (200, 60, 50))
        P.figura(tp, 370, 352, 1.12, (70, 80, 100), pelo=(214, 210, 204), brazos=(120 + 6 * s, 22), codos=(20, 10), boca=0.8, falda=None, largo=False, pant=(60, 66, 80), sombrero=(110, 100, 90), borde=B)
        P.notas(tp, t, 300, 330, 250, 330, 2, (200, 60, 50), 0.8)
""",size=74,sfx="chime",tit="Lo inventó… ¡un fabricante de relojes! ⏰🎹",alts=("Del reloj al órgano, con el mismo motorcito","Henry Ford lo escuchó y compró seis"),
 desc="Laurens Hammond fabricaba relojes eléctricos en Chicago. En plena crisis usó su motor sincrónico para hacer girar ruedas dentadas frente a imanes con bobinas: cada una genera una nota. El Hammond salió en 1935, y Henry Ford encargó seis. Después llenó iglesias, estadios y discos de blues, góspel y rock.",q="¿Dónde escuchaste un Hammond?",tags="#hammond #organo #gospel #blues #curiosidadesdeguitarra",tt={"r":"Puso ruedas","f":"Henry Ford"})

v(642,"Los pianos que caían del cielo","verde","pop",
 "¡El ejército tiraba pianos desde los aviones! En la Segunda Guerra, Steinway hizo pianos especiales para los soldados: chicos, pintados de verde militar, con pegamento a prueba de agua y tratados contra los bichos. Los metían en una caja, les ponían paracaídas, ¡y al campamento! ¿Para qué? Para cantar un rato y olvidarse de la guerra. ¿Qué canción pedirías vos?",
 ["TIRABAN PIANOS","DESDE LOS","AVIONES"],"En la Segunda","los aviones","¿¡PIANOS!?",
 [(None,109),("Los metian",149),("Para que",124)],[(None,"señala"),("los aviones","susto"),("En la Segunda","explica"),("bichos","susto"),("Los metian","explica"),("campamento","festeja"),("Para cantar","explica"),("Que cancion","señala")],
 [("En la Segunda","Los metian","STEINWAY LOS HIZO","VERDE MILITAR"),("Los metian","Para que","CAJA, PARACAÍDAS","¡Y ABAJO!"),("Para que","Que cancion","PARA CANTAR","UN RATO")],
 ("Que cancion","¿Qué canción","pedirías?"),"der","persiana","notas","""
    k = P.fase(t, TT, ("p", "c"), 2.3)
    B = (24, 60, 44)
    P.tit(tp, w, ("PIANO MILITAR", "¡CUIDADO ABAJO!", "¡OTRA, OTRA!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    VE, VO = (104, 124, 78), (80, 98, 60)

    def piano(x, y, e):
        tp.rect(x - 74 * e, y - 104 * e, x + 74 * e, y, fill=VE, outline=B, w=5 * e, r=4)
        tp.rect(x - 80 * e, y - 110 * e, x + 80 * e, y - 98 * e, fill=VO, outline=B, w=4 * e, r=3)
        tp.rect(x - 60 * e, y - 90 * e, x + 60 * e, y - 62 * e, outline=VO, w=4 * e)
        tp.rect(x - 82 * e, y - 54 * e, x + 82 * e, y - 34 * e, fill=VO, outline=B, w=4 * e)
        n = int(t * 5) % 12
        for i in range(12):
            tp.rect(x + (-72 + i * 12) * e, y - 50 * e, x + (-60 + i * 12) * e, y - 37 * e, fill=(255, 214, 90) if i == n else WHITE, outline=B, w=2 * e)
        tp.poly([(x + (6 if i % 2 else 14) * e * math.sin(i * math.pi / 5), y - 76 * e - (6 if i % 2 else 14) * e * math.cos(i * math.pi / 5)) for i in range(10)], fill=WHITE)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(226, 232, 206))
        tp.rect(28, 326, 452, 360, fill=(180, 170, 130))
        piano(172, 340, 1.45)
        tp.poly([(368, 102), (347, 152), (389, 152)], fill=(90, 170, 230), outline=B, w=5)
        tp.circle(368, 160, 23, fill=(90, 170, 230), outline=B, w=5)
        tp.poly([(368, 110), (350, 156), (386, 156)], fill=(90, 170, 230))
        tp.line([(330, 120), (406, 186)], 9, (214, 50, 50))
        x, y = 368, 258
        for d in (-1, 1):
            for i in range(3):
                tp.line([(x + d * 14, y - 10 + i * 12), (x + d * 34, y - 18 + i * 16 + 3 * s)], 4, B)
        tp.ellipse(x - 20, y - 18, x + 20, y + 28, fill=(150, 100, 60), outline=B, w=4)
        tp.circle(x, y - 22, 12, fill=(120, 76, 46), outline=B, w=4)
        tp.line([(330, 224), (406, 292)], 9, (214, 50, 50))
        tp.text(368, 316, "¡NI AGUA NI", "arialblack", 15, B)
        tp.text(368, 336, "BICHOS!", "arialblack", 15, B)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(150, 206, 236))
        for x, y in ((90, 300), (400, 236), (300, 110)):
            for dx, r in ((-22, 13), (0, 19), (22, 13)):
                tp.circle(x + dx, y, r, fill=(232, 244, 250))
        o = 60 + 330 * ((t * 0.16) % 1)
        x, y = 74 + (o - 60) * 0.0, 116
        tp.poly(P.suave([(40, 118), (52, 104), (110, 100), (152, 108), (156, 118), (110, 130), (54, 130)]), fill=VE, outline=B, w=4)
        tp.poly([(84, 114), (118, 114), (106, 150), (82, 150)], fill=VO, outline=B, w=4)
        tp.poly([(38, 114), (32, 90), (48, 90), (60, 106)], fill=VO, outline=B, w=4)
        q = 9 * math.sin(t * 1.6)
        for x, y0, e in ((254 + q, 128, 1.0), (112 - q, 210, 0.66)):
            y = y0 + 6 * math.sin(t * 1.3 + e)
            tp.poly([(x - 82 * e, y + 38 * e)] + [(x + 82 * e * math.cos(math.pi + i * math.pi / 14), y + 38 * e + 60 * e * math.sin(math.pi + i * math.pi / 14)) for i in range(15)], fill=(250, 246, 230), outline=B, w=5 * e)
            for i in range(5):
                tp.circle(x + (-65.6 + i * 32.8) * e, y + 38 * e, 16.4 * e, fill=(150, 206, 236))
            for i in (-82, -33, 33, 82):
                tp.line([(x + i * e, y + 36 * e), (x + i * 0.4 * e, y + 104 * e)], 3 * e, B)
            tp.rect(x - 42 * e, y + 102 * e, x + 42 * e, y + 164 * e, fill=(206, 156, 96), outline=B, w=5 * e)
            tp.line([(x - 40 * e, y + 104 * e), (x + 40 * e, y + 162 * e)], 4 * e, (160, 110, 60))
            tp.line([(x + 40 * e, y + 104 * e), (x - 40 * e, y + 162 * e)], 4 * e, (160, 110, 60))
            P.nota(tp, x - 3 * e, y + 142 * e, 0.8 * e, B)
        tp.rect(28, 334, 452, 360, fill=(130, 170, 90))
        for i, x in enumerate((336, 388)):
            P.monigote(tp, x, 356, 0.6, VE, pelo=(80, 60, 40), brazos=(140, 140), boca=0.9, borde=B)
    else:
        tp.rect(28, 82, 452, 360, fill=(40, 60, 90))
        for i in range(12):
            tp.circle(44 + (i * 83) % 400, 94 + (i * 47) % 80, 2.2, fill=WHITE)
        tp.poly([(28, 330), (28, 214), (92, 158), (156, 330)], fill=(90, 110, 76), outline=B, w=4)
        tp.poly([(74, 330), (92, 200), (112, 330)], fill=(50, 66, 50))
        tp.rect(28, 326, 452, 360, fill=(100, 110, 70))
        piano(262, 342, 1.0)
        for i, (x, c) in enumerate(((142, (120, 80, 50)), (356, (60, 44, 40)), (408, (190, 140, 80)))):
            P.figura(tp, x, 354, 0.9, VE, pelo=c, brazos=((26, 74), (74, 26), (70, 20))[i], codos=(20, 20), boca=0.95 if math.sin(t * 5 + i) > -0.3 else 0.4, falda=None, largo=False, pant=VO, borde=B, piel=((244, 206, 170), (150, 98, 70), (244, 206, 170))[i])
        P.notas(tp, t, 190, 340, 118, 210, 5, (255, 220, 120), 1.0)
""",size=70,sfx="boom",tit="Tiraban pianos desde los aviones… ¡en plena guerra! 🎹🪂",alts=("El piano verde militar que caía del cielo","Pianos en paracaídas para los soldados"),
 desc="El Victory Vertical, o «G.I. Steinway», fue un piano vertical que Steinway & Sons hizo para las tropas de Estados Unidos en la Segunda Guerra Mundial: chico, resistente al agua y a los insectos, y pintado de verde oliva, azul o gris. Según la marca, unos tres mil llegaron a los soldados, algunos en paracaídas.",q="¿Qué canción pedirías?",tags="#steinway #piano #historiadelamusica #segundaguerra #curiosidadesdeguitarra",tt={"p":"Los met","c":"Para qu"})

v(643,"El dúo con un ruiseñor","azul","vals",
 "¡Este dúo lo tocó una chelista con un pájaro! Beatrice Harrison practicaba de noche en su jardín, y un ruiseñor le contestaba. En mil novecientos veinticuatro, la radio inglesa lo pasó en vivo, y lo escuchó más de un millón de personas. ¿La sorpresa? En dos mil veintidós, la BBC admitió que esa primera noche el pájaro era… ¡un imitador! ¿Vos te hubieras dado cuenta?",
 ["TOCÓ A DÚO","CON UN","RUISEÑOR"],"Beatrice","un pajaro","¿¡CON UN PÁJARO!?",
 [(None,85),("la radio",117),("La sorpresa",124)],[(None,"señala"),("un pajaro","susto"),("Beatrice","explica"),("la radio","explica"),("un millon","festeja"),("La sorpresa","susto"),("un imitador","susto"),("Vos te","señala")],
 [("Beatrice","En mil","BEATRICE HARRISON","EN SU JARDÍN"),("En mil","La sorpresa","1924: EN VIVO","POR LA BBC"),("La sorpresa","Vos te","ERA UN SEÑOR","SILBANDO")],
 ("Vos te","¿Te hubieras","dado cuenta?"),"izq","fundido","hojas","""
    k = P.fase(t, TT, ("r", "s"), 2.3)
    B = (20, 34, 70)
    P.tit(tp, w, ("CHELO Y RUISEÑOR", "¡EN VIVO!", "¡ERA UN SEÑOR!")[k], AC, m=46)
    s = math.sin(t * 2.2)

    def pajaro(x, y, e, d=1):
        tp.poly([(x - d * 20 * e, y + 2 * e), (x - d * 44 * e, y + 12 * e), (x - d * 40 * e, y + 20 * e), (x - d * 16 * e, y + 12 * e)], fill=(140, 90, 56), outline=B, w=3)
        tp.ellipse(x - 24 * e, y - 13 * e, x + 20 * e, y + 19 * e, fill=(170, 112, 70), outline=B, w=4)
        tp.ellipse(x - 12 * e, y, x + 16 * e, y + 16 * e, fill=(240, 220, 190))
        tp.circle(x + d * 17 * e, y - 13 * e, 14 * e, fill=(170, 112, 70), outline=B, w=4)
        tp.circle(x + d * 21 * e, y - 16 * e, 3 * e, fill=B)
        o = 5 * abs(math.sin(t * 7)) * e
        tp.poly([(x + d * 29 * e, y - 17 * e - o * 0.4), (x + d * 45 * e, y - 16 * e - o), (x + d * 30 * e, y - 11 * e)], fill=(255, 190, 60), outline=B, w=2)
        tp.poly([(x + d * 29 * e, y - 11 * e), (x + d * 43 * e, y - 10 * e + o), (x + d * 28 * e, y - 6 * e)], fill=(255, 190, 60), outline=B, w=2)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(28, 40, 92))
        tp.circle(72, 124, 24, fill=(255, 244, 200))
        for i in range(12):
            tp.circle(120 + (i * 71) % 300, 92 + (i * 37) % 70, 2, fill=WHITE)
        tp.rect(28, 326, 452, 360, fill=(40, 90, 70))
        tp.line([(452, 212), (374, 196), (300, 206)], 11, (90, 60, 50))
        for i in range(6):
            x, y = 316 + i * 25, 200 + 9 * math.sin(i * 2)
            tp.poly(P.suave([(x - 13, y - 12), (x, y - 25), (x + 13, y - 12), (x, y - 2)]), fill=(60, 130, 90), outline=B, w=2)
        pajaro(352, 164, 1.0, -1)
        P.figura(tp, 146, 350, 1.12, (220, 200, 240), pelo=(130, 80, 50), brazos=(20, 40), codos=(40, 30), boca=0.4, falda="larga", borde=B)
        z = P.giro(168, 284, 1, 14)
        for px_, py_, r in ((0, 28, 37), (0, -20, 28)):
            tp.circle(*z(px_, py_), r + 4, fill=B)
        for px_, py_, r in ((0, 28, 37), (0, -20, 28)):
            tp.circle(*z(px_, py_), r, fill=(176, 92, 46))
        tp.poly([z(-6, -44), z(6, -44), z(5, -128), z(-5, -128)], fill=(80, 46, 34), outline=B, w=3)
        tp.circle(*z(0, -134), 8, fill=(80, 46, 34), outline=B, w=3)
        for i in range(4):
            tp.line([z(-4.5 + i * 3, -122), z(-7 + i * 4.6, 32)], 1.6, (240, 230, 210))
        o = 26 * math.sin(t * 2.6)
        tp.line([z(-72 + o, 8), z(70 + o, -2)], 4, (250, 240, 220))
        P.notas(tp, t, 214, 280, 124, 220, 3, (255, 220, 130), 0.9)
        P.notas(tp, t + 1, 288, 330, 104, 150, 2, (160, 226, 250), 0.7)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 226, 190))
        x, y = 240, 250
        tp.poly([(x - 76, y + 104), (x - 76, y - 40)] + [(x + 76 * math.cos(math.pi + i * math.pi / 16), y - 40 + 74 * math.sin(math.pi + i * math.pi / 16)) for i in range(17)] + [(x + 76, y + 104)], fill=(150, 90, 54), outline=B, w=6)
        tp.circle(x, y - 34, 50, fill=(226, 190, 130), outline=B, w=5)
        for i in range(-2, 3):
            tp.line([(x + i * 18, y - 34 - math.sqrt(48 ** 2 - (i * 18) ** 2)), (x + i * 18, y - 34 + math.sqrt(48 ** 2 - (i * 18) ** 2))], 4, B)
        tp.rect(x - 44, y + 30, x + 44, y + 56, fill=(255, 240, 180), outline=B, w=4, r=4)
        tp.line([(x + 24 * s, y + 32), (x + 24 * s, y + 54)], 4, (214, 50, 50))
        for d in (-1, 1):
            tp.circle(x + d * 34, y + 78, 12, fill=(255, 206, 110), outline=B, w=4)
            for i in range(3):
                u = (t * 0.5 + i / 3) % 1
                tp.arc(x + d * 92, y - 34, 14 + 44 * u, (-46 if d > 0 else 134), (46 if d > 0 else 226), 6, (60, 110, 200))
        tp.text(94, 330, "19-05-1924", "arialblack", 16, B)
        tp.text(386, 330, "+1.000.000", "arialblack", 16, B)
        P.nota(tp, 78, 152 + 5 * s, 1.0, (60, 110, 200))
        pajaro(396, 128 - 4 * s, 0.8, -1)
    else:
        tp.rect(28, 82, 452, 360, fill=(28, 40, 92))
        tp.circle(396, 122, 24, fill=(255, 244, 200))
        tp.rect(28, 330, 452, 360, fill=(40, 90, 70))
        P.figura(tp, 178, 352, 1.06, (110, 100, 90), pelo=(90, 70, 56), brazos=(26, 60), codos=(66, 124), boca=0.45, falda=None, largo=False, pant=(80, 80, 100), sombrero=(150, 120, 80), borde=B)
        for i in range(3):
            u = (t * 0.7 + i / 3) % 1
            P.nota(tp, 222 + 100 * u, 172 - 30 * math.sin(u * 3), 0.8, (160, 226, 250))
        for i in range(8):
            x = 60 + i * 38
            tp.circle(x, 327 + 4 * math.sin(i * 1.7), 28, fill=((50, 120, 84), (62, 136, 94))[i % 2], outline=B, w=4)
        tp.rect(32, 340, 354, 360, fill=(50, 120, 84))
        pajaro(382, 236, 1.25, -1)
        tp.line([(330, 262), (452, 268)], 10, (90, 60, 50))
        tp.text(392, 178 + 4 * s, "¿¿EH??", "arialblack", 27, (255, 220, 120))
""",size=78,sfx="magia",tit="Tocó a dúo con un ruiseñor… ¡y era trampa! 🎻🐦",alts=("El pájaro más famoso de la radio era un señor","Casi un siglo después se supo la verdad"),
 desc="El 19 de mayo de 1924, la BBC transmitió en vivo a la chelista Beatrice Harrison desde su jardín de Oxted, con un ruiseñor de compañero. En 2022 la BBC contó que aquella primera vez el canto fue de una persona que imitaba pájaros. En transmisiones posteriores sí cantaron ruiseñores de verdad.",q="¿Vos te hubieras dado cuenta?",tags="#chelo #ruisenor #bbc #radio #curiosidadesdeguitarra",tt={"r":"En mil","s":"La sorpresa"})

v(644,"El tenor que se fue en la mitad","rojo","epica",
 "¡Lo abuchearon, y se fue en la mitad de la ópera! Milán, dos mil seis. Roberto Alagna canta Aida en La Scala, vestido de guerrero egipcio. Termina su primera aria, y desde arriba lo silban. Mira al público… ¡y se va! La orquesta sigue sola. ¿Y ahora quién canta? Empujaron al suplente, ¡que salió de camisa y jean! ¿Vos te hubieras quedado?",
 ["LO ABUCHEARON","Y SE FUE EN PLENA","ÓPERA"],"Milan","la mitad","¿¡Y LA ÓPERA!?",
 [(None,91),("vestido",118),("Empujaron",91)],[(None,"señala"),("la mitad","susto"),("Milan","explica"),("lo silban","susto"),("se va","susto"),("quien canta","explica"),("Empujaron","festeja"),("Vos te","señala")],
 [("Milan","Termina","ALAGNA EN","LA SCALA, 2006"),("Termina","Empujaron","SILBIDOS…","¡Y SE VA!"),("Empujaron","Vos te","EL SUPLENTE,","¡DE JEAN!")],
 ("Vos te","¿Vos te","hubieras quedado?"),"der","persiana","luces","""
    k = P.fase(t, TT, ("s", "e"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("CELESTE AIDA", "¡BUUUUU!", "¡SALÍ VOS!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def escena():
        tp.rect(44, 82, 446, 360, fill=(250, 206, 130))
        for x, h in ((160, 130), (300, 170), (404, 110)):
            tp.poly([(x - h * 0.7, 312), (x, 312 - h), (x + h * 0.7, 312)] if x + h * 0.7 < 446 else [(x - h * 0.7, 312), (x, 312 - h), (446, 262), (446, 312)], fill=(230, 170, 90))
            tp.poly([(x, 312 - h), (x + min(h * 0.7, 446 - x), 312 if x + h * 0.7 < 446 else 262), (x + h * 0.16, 312)], fill=(210, 146, 74))
        tp.rect(44, 310, 446, 360, fill=(150, 90, 60))
        for d in (0, 1):
            x0, x1 = ((44, 84), (406, 446))[d]
            tp.rect(x0, 82, x1, 326, fill=(190, 40, 50), outline=B, w=4)
            for i in range(3):
                tp.line([(x0 + 8 + i * 12, 86), (x0 + 8 + i * 12, 322)], 3, (150, 26, 40))

    def egipcio(x, y, e, **q):
        P.figura(tp, x, y, e, (246, 240, 224), pelo=(40, 28, 30), falda="corta", largo=False, faja=(255, 206, 70), borde=B, **q)
        yy = y - 176 * e
        tp.poly([(x - 34 * e, yy + 30 * e), (x - 38 * e, yy - 10 * e), (x - 22 * e, yy - 34 * e), (x + 22 * e, yy - 34 * e), (x + 38 * e, yy - 10 * e), (x + 34 * e, yy + 30 * e), (x + 25 * e, yy + 26 * e), (x + 25 * e, yy - 10 * e), (x - 25 * e, yy - 10 * e), (x - 25 * e, yy + 26 * e)], fill=(60, 120, 200), outline=B, w=4)
        for i in range(3):
            tp.line([(x - (30 - i * 3) * e, yy - (18 + i * 6) * e), (x + (30 - i * 3) * e, yy - (18 + i * 6) * e)], 3, (255, 206, 70))
    if k == 0:
        escena()
        egipcio(245, 352, 1.12, brazos=(60 + 6 * s, 60 + 6 * s), codos=(20, 20), boca=0.95 if s > -0.3 else 0.5)
        P.notas(tp, t, 100, 190, 120, 190, 3, (200, 50, 60), 0.9)
        P.notas(tp, t + 1, 310, 390, 120, 190, 3, (200, 50, 60), 0.9)
    elif k == 1:
        escena()
        u = min(1, P.tramo(t, TT, "s", 2.8, 3.0) * 1.15)
        x = 230 + 150 * max(0, u - 0.35) / 0.65
        egipcio(x, 352, 1.0, brazos=(40, 40) if u < 0.35 else (30, 150), codos=(30, 30) if u < 0.35 else (10, 0), boca=-0.7, paso_=9 * math.sin(t * 8) if u >= 0.35 else 0)
        for i, (xx, yy, z) in enumerate(((128, 112, 28), (250, 102, 22), (346, 122, 26))):
            tp.text(xx, yy + 4 * math.sin(t * 5 + i), "¡BUU!", "arialblack", z, (200, 30, 50))
        for i in range(6):
            x_ = 112 + i * 52
            tp.poly([(x_ - 23, 360)] + [(x_ + 23 * math.cos(math.pi + j * math.pi / 10), 360 + 18 * math.sin(math.pi + j * math.pi / 10)) for j in range(11)], fill=(80, 34, 44))
            tp.circle(x_, 332, 12, fill=(80, 34, 44))
            tp.line([(x_ + 16, 352), (x_ + 23, 316 + 5 * math.sin(t * 6 + i))], 8, (80, 34, 44))
    else:
        escena()
        P.figura(tp, 310, 352, 1.02, (120, 200, 200), pelo=(30, 22, 26), brazos=(70, 30), codos=(20, 20), boca=0.7, falda="larga", faja=(255, 206, 70), corona=(255, 206, 70), borde=B)
        P.figura(tp, 180, 352, 1.12, (36, 36, 44), pelo=(70, 50, 40), brazos=(50 + 6 * s, 66), codos=(30, 20), boca=0.95 if s > -0.4 else 0.5, falda=None, largo=False, pant=(70, 110, 180), borde=B)
        for i in range(3):
            tp.line([(98, 190 + i * 28), (128 + 4 * s, 190 + i * 28)], 5, (200, 50, 60))
        tp.text(180, 104, "¿¡YO!?", "arialblack", 27, (200, 30, 50))
""",size=66,sfx="boom",tit="Lo abuchearon… ¡y se fue en plena ópera! 🎭😱",alts=("El suplente salió a cantar de jean","La noche que La Scala se quedó sin tenor"),
 desc="El 10 de diciembre de 2006, en La Scala de Milán, Roberto Alagna dejó el escenario tras los silbidos a su «Celeste Aida». El suplente, Antonello Palombi, entró a cantar de jean y camisa negra, sin tiempo de cambiarse. El teatro no volvió a contar con Alagna para el resto de las funciones.",q="¿Vos te hubieras quedado?",tags="#opera #lascala #aida #alagna #curiosidadesdeguitarra",tt={"s":"Termina","e":"Empujaron"})

v(645,"El fracaso que cambió la música","cian","lofi",
 "¡Este fracaso cambió la música! En mil novecientos ochenta, Roland sacó una batería electrónica, la ochocientos ocho. No sonaba a batería de verdad, y vendió poco. Encima usaba transistores fallados, y cuando se acabaron, dejaron de fabricarla. ¿Y entonces? Las usadas se vendían baratísimas, las compraron los pibes del hip hop, ¡y ese bombo hoy suena en todos lados! ¿Lo reconocés?",
 ["ESTE FRACASO","CAMBIÓ LA","MÚSICA"],"En mil","fracaso","¿¡UN FRACASO!?",
 [(None,87),("Encima",111),("Las usadas",86)],[(None,"señala"),("fracaso","susto"),("En mil","explica"),("vendio poco","susto"),("Encima","explica"),("Las usadas","explica"),("ese bombo","festeja"),("Lo reconoces","señala")],
 [("En mil","Encima","ROLAND TR-808,","AÑO 1980"),("Encima","Y entonces","USABA PIEZAS","FALLADAS"),("Y entonces","Lo reconoces","USADA Y BARATA:","¡HIP HOP!")],
 ("Lo reconoces","¿Reconocés","ese bombo?"),"izq","barrido","luces","""
    k = P.fase(t, TT, ("f", "u"), 2.3)
    P.tit(tp, w, ("NO SUENA A BATERÍA", "¡FALLADO!", "¡BUUUM!")[k], AC, m=44)
    s = math.sin(t * 2.4)
    B = (12, 22, 40)
    if k == 0:
        tp.rect(44, 128, 436, 330, fill=(40, 42, 48), outline=(190, 200, 214), w=5, r=10)
        tp.text(110, 152, "TR-808", "arialblack", 24, (255, 140, 60))
        for i in range(11):
            x = 68 + i * 34.4
            for j in range(2):
                y = 186 + j * 34
                tp.circle(x, y, 12, fill=((226, 226, 220), (255, 150, 60))[j if i % 3 else 0], outline=B, w=3)
                a = i * 0.9 + j * 2 + 0.3 * s
                tp.line([(x, y), (x + 9 * math.cos(a), y + 9 * math.sin(a))], 3, B)
        n = int(t * 7) % 16
        C = ((230, 60, 50), (255, 150, 50), (255, 220, 80), (240, 240, 236))
        for i in range(16):
            x = 60 + i * 23.2
            tp.rect(x, 262, x + 18, 304, fill=C[i // 4], outline=B, w=2.5, r=3)
            tp.circle(x + 9, 252, 4.5, fill=(255, 60, 60) if i == n else (90, 40, 40))
        tp.text(240, 108, "TIC  TOC  BUM", "arialblack", 23, (190, 220, 240))
    elif k == 1:
        x, y = 176, 206 + 3 * s
        for i in range(3):
            tp.line([(x - 30 + i * 30, y + 48), (x - 40 + i * 40, y + 142)], 9, (200, 210, 220))
        tp.poly([(x - 72, y + 52), (x - 72, y - 20)] + [(x + 72 * math.cos(math.pi + i * math.pi / 14), y - 20 + 74 * math.sin(math.pi + i * math.pi / 14)) for i in range(15)] + [(x + 72, y + 52)], fill=(50, 54, 66), outline=(190, 200, 214), w=5)
        for d in (-1, 1):
            q = P.giro(x + d * 24, y - 28, 1, 0)
            tp.line([q(-9, -9), q(9, 9)], 6, WHITE)
            tp.line([q(9, -9), q(-9, 9)], 6, WHITE)
        tp.arc(x, y + 32, 18, 200, 340, 6, WHITE)
        z = P.giro(x + 46, y - 66, 1, 38)
        tp.poly([z(-30, -11), z(30, -11), z(30, 11), z(-30, 11)], fill=(250, 210, 160), outline=B, w=3)
        for i in range(3):
            tp.circle(*z(-6 + i * 6, 0), 2, fill=B)
        P.figura(tp, 372, 352, 1.02, (240, 240, 246), pelo=(60, 44, 40), brazos=(62, 40), codos=(40, 30), boca=0.7, falda=None, largo=False, pant=(60, 70, 100), lentes=True, borde=B)
        tp.text(330, 118 + 4 * s, "¡PERFECTO!", "arialblack", 25, (120, 240, 170))
    else:
        g = abs(math.sin(t * 4))
        tp.rect(150, 96, 330, 350, fill=(30, 32, 42), outline=(190, 200, 214), w=5, r=12)
        tp.circle(240, 140, 26, fill=(70, 74, 90), outline=(190, 200, 214), w=4)
        tp.circle(240, 260, 74 + 5 * g, fill=(70, 74, 90), outline=(190, 200, 214), w=5)
        tp.circle(240, 260, 52 + 6 * g, fill=(48, 50, 64), outline=(120, 130, 150), w=3)
        tp.circle(240, 260, 24 + 7 * g, fill=(255, 140, 60), outline=B, w=4)
        for i in range(3):
            r = 92 + i * 22 + 12 * g
            for d in (-1, 1):
                tp.arc(240, 260, r, (-26 if d > 0 else 154), (26 if d > 0 else 206), 6, ((80, 220, 255), (150, 160, 255), (255, 120, 210))[i])
        for i, x in enumerate((86, 394)):
            P.figura(tp, x, 354 - 8 * g, 0.92, ((230, 70, 80), (255, 206, 70))[i], pelo=(30, 24, 28), piel=((150, 98, 70), (120, 78, 56))[i], brazos=((40, 140), (140, 40))[i], codos=(20, 20), boca=0.9, falda=None, largo=False, pant=((60, 80, 150), (60, 60, 76))[i], borde=B, lentes=i == 1)
            yy = 354 - 8 * g - 196 * 0.92
            tp.poly([(x - 26, yy + 8)] + [(x + 26 * math.cos(math.pi + j * math.pi / 10), yy + 8 + 28 * math.sin(math.pi + j * math.pi / 10)) for j in range(11)] + [(x + (40 if i == 0 else 26), yy + 12), (x - (26 if i == 0 else 40), yy + 12)], fill=((40, 60, 130), (220, 60, 70))[i], outline=B, w=4)
""",size=76,sfx="boom",tit="Fue un fracaso… ¡y cambió la música! 🥁🔥",alts=("La batería que sonaba mal y triunfó igual","El bombo del hip hop nació de piezas falladas"),
 desc="La Roland TR-808 se vendió entre 1980 y 1983, con menos de 12.000 unidades. Una parte de su sonido salía de transistores defectuosos, y cuando no se consiguieron más, se dejó de fabricar. Usada costaba unos 100 dólares: así llegó al hip hop, al electro y a buena parte de la música de hoy.",q="¿Reconocés ese bombo?",tags="#tr808 #roland #hiphop #bateria #curiosidadesdeguitarra",tt={"f":"Encima","u":"Y entonces"})

v(646,"La música que daba vergüenza","turquesa","bossa",
 "¡Esta música daba vergüenza, y hoy es patrimonio de la humanidad! La bachata nació en República Dominicana, a principios de los sesenta. Decían que era de pobres y de cabaret, y casi ninguna radio la pasaba. ¿Quién la bancó? Una emisora popular, Radio Guarachita. ¿Y el instrumento que manda? ¡La guitarra! En dos mil diecinueve entró en la lista de la Unesco. ¿La bailás?",
 ["DABA VERGÜENZA","Y HOY ES","PATRIMONIO"],"La bachata","verguenza","¿¡CUÁL ES!?",
 [(None,92),("Quien la banco",117),("En dos mil",84)],[(None,"señala"),("verguenza","susto"),("La bachata","explica"),("Decian","susto"),("Quien la banco","explica"),("La guitarra","festeja"),("En dos mil","festeja"),("La bailas","señala")],
 [("La bachata","Quien la banco","BACHATA: CASI","NADIE LA PASABA"),("Quien la banco","En dos mil","RADIO GUARACHITA","SÍ LA PASÓ"),("En dos mil","La bailas","2019: PATRIMONIO","DE LA UNESCO")],
 ("La bailas","¿La","bailás?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("r", "u"), 2.3)
    B = (20, 50, 56)
    P.tit(tp, w, ("¡ACÁ NO SE PASA!", "¡ACÁ SÍ!", "¡AL MUNDO!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    PI = ((150, 98, 70), (190, 130, 92))
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 226, 184))
        tp.rect(44, 326, 446, 360, fill=(214, 160, 110))
        for i in range(3):
            x = 296 + i * 46
            tp.rect(x - 23, 120 + i * 62 - 8, x + 60 - i * 10, 168 + i * 62 - 8, fill=((200, 90, 80), (90, 140, 180), (120, 130, 150))[i], outline=B, w=4, r=8)
            tp.circle(x - 2, 144 + i * 62 - 8, 14, fill=WHITE, outline=B, w=3)
            tp.line([(x + 20, 134 + i * 62), (x + 48 - i * 10, 134 + i * 62)], 4, WHITE)
            z = P.giro(x + 18, 144 + i * 62 - 8, 1, 0)
            tp.line([z(-26, -20), z(26, 20)], 8, (220, 40, 50))
            tp.line([z(26, -20), z(-26, 20)], 8, (220, 40, 50))
        P.figura(tp, 146, 352, 1.08, (250, 240, 220), pelo=(30, 24, 28), piel=PI[0], boca=-0.6, falda=None, largo=False, pant=(90, 110, 150), guita="criolla", sombrero=(230, 190, 110), borde=B)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(170, 226, 232))
        tp.circle(394, 124, 26, fill=(255, 214, 90))
        tp.rect(44, 322, 446, 360, fill=(120, 190, 120))
        tp.line([(116, 326), (146, 132)], 7, B)
        tp.line([(176, 326), (146, 132)], 7, B)
        for i in range(5):
            y = 296 - i * 36
            u = (326 - y) / 194
            tp.line([(116 + 30 * u, y), (176 - 30 * u, y)], 4, B)
            if i < 4:
                u2 = (326 - y + 36) / 194
                tp.line([(116 + 30 * u, y), (176 - 30 * u2, y - 36)], 3, B)
        tp.circle(146, 126, 9, fill=(230, 60, 60), outline=B, w=3)
        for i in range(3):
            u = (t * 0.5 + i / 3) % 1
            for d in (-1, 1):
                tp.arc(146, 126, 18 + 46 * u, (-42 if d > 0 else 138), (42 if d > 0 else 222), 5, (230, 90, 60))
        tp.rect(206, 226, 432, 330, fill=(255, 196, 90), outline=B, w=5)
        tp.poly([(194, 230), (218, 196), (420, 196), (444, 230)], fill=(230, 90, 70), outline=B, w=5)
        tp.text(319, 250, "RADIO", "arialblack", 20, B)
        tp.text(319, 276, "GUARACHITA", "arialblack", 24, (200, 40, 60))
        tp.rect(222, 294, 262, 330, fill=(110, 70, 50), outline=B, w=4)
        for x in (296, 356):
            tp.rect(x, 292, x + 46, 318, fill=(190, 232, 244), outline=B, w=4)
        P.notas(tp, t, 230, 330, 120, 184, 4, (230, 90, 60), 0.9)
    else:
        tp.rect(44, 82, 446, 360, fill=(60, 60, 120))
        tp.circle(245, 214, 118, fill=(90, 170, 220), outline=B, w=5)
        for p_ in ([(172, 150), (214, 128), (240, 150), (222, 186), (196, 194), (206, 214), (190, 210)], [(212, 222), (246, 234), (240, 270), (222, 302), (212, 262)], [(280, 150), (322, 140), (346, 180), (322, 196), (296, 188)], [(284, 200), (318, 208), (308, 262), (290, 250)]):
            tp.poly(P.suave(p_), fill=(130, 200, 120))
        a = t * 3
        P.figura(tp, 204, 352 - 5 * abs(math.sin(a)), 1.02, (250, 90, 120), pelo=(40, 26, 28), piel=PI[1], brazos=(150, 60), codos=(10, 30), boca=0.8, falda="corta", paso_=8 * math.sin(a), borde=B)
        P.figura(tp, 292, 352 - 5 * abs(math.sin(a)), 1.06, (250, 246, 236), pelo=(30, 22, 26), piel=PI[0], brazos=(60, 150), codos=(30, 10), boca=0.8, falda=None, largo=False, pant=(40, 60, 90), paso_=-8 * math.sin(a), borde=B)
        tp.text(98, 118, "2019", "arialblack", 26, (255, 220, 120))
        tp.text(390, 118, "UNESCO", "arialblack", 19, (255, 220, 120))
        P.notas(tp, t, 64, 120, 170, 290, 3, (255, 220, 120), 0.9)
        P.notas(tp, t + 1, 372, 430, 170, 290, 3, (255, 220, 120), 0.9)
""",size=72,sfx="magia",tit="Daba vergüenza… ¡y hoy es patrimonio mundial! 💃🎸",alts=("La música que las radios no querían","De la vergüenza a la Unesco"),
 desc="La bachata nació en República Dominicana; las primeras grabaciones, de José Manuel Calderón, son de 1962. Durante años fue mal vista por prejuicio de clase y casi no sonaba en las radios, salvo en emisoras populares como Radio Guarachita. En 2019 la Unesco la inscribió como patrimonio cultural inmaterial.",q="¿La bailás?",tags="#bachata #republicadominicana #guitarra #baile #curiosidadesdeguitarra",tt={"r":"Quién la banc","u":"En dos mil"})

v(647,"La guitarra hecha con fósforos","naranja","folk",
 "¡Hizo una guitarra con veinticinco mil fósforos! Jack Hall era un marinero inglés, y en los viajes largos juntaba los fósforos usados de toda la tripulación. Los pegó uno por uno, y armó una guitarra, mandolinas y un violín. Quedaron guardados décadas, hasta que alguien se animó a probarlos. ¿Sonaban? ¡Sonaban de verdad! Hasta los tocó Yehudi Menuhin. ¿Vos tendrías tanta paciencia?",
 ["UNA GUITARRA","CON 25.000","FÓSFOROS"],"Jack Hall","veinticinco","¿¡DE FÓSFOROS!?",
 [(None,100),("Los pego",131),("Sonaban",91)],[(None,"señala"),("veinticinco","susto"),("Jack Hall","explica"),("Los pego","explica"),("alguien se","susto"),("Sonaban de","festeja"),("Hasta los","festeja"),("Vos tendrias","señala")],
 [("Jack Hall","Los pego","JACK HALL,","MARINERO INGLÉS"),("Los pego","Sonaban","FÓSFORO POR","FÓSFORO"),("Sonaban","Vos tendrias","¡Y SUENA","DE VERDAD!")],
 ("Vos tendrias","¿Tendrías tanta","paciencia?"),"izq","persiana","notas","""
    k = P.fase(t, TT, ("p", "q"), 2.3)
    B = (64, 36, 24)
    P.tit(tp, w, ("¿TE QUEDA ALGUNO?", "UNO POR UNO…", "¡SUENA!")[k], AC, m=46)
    s = math.sin(t * 2.4)

    def fosf(x, y, a, l=44, usado=True):
        z = P.giro(x, y, 1, a)
        tp.line([z(0, 0), z(0, -l)], 6, B)
        tp.line([z(0, 0), z(0, -l)], 3, (246, 214, 150))
        tp.circle(*z(0, -l), 5, fill=(50, 40, 40) if usado else (220, 50, 40), outline=B, w=2)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(170, 220, 240))
        o = 6 * math.sin(t * 1.4)
        tp.rect(28, 268 + o * 0.5, 452, 360, fill=(60, 130, 190))
        tp.rect(28, 318, 452, 360, fill=(180, 120, 76), outline=B, w=4)
        for i in range(8):
            tp.line([(60 + i * 54, 320), (60 + i * 54, 358)], 3, (140, 90, 56))
        for y in (258, 288):
            tp.line([(28, y), (452, y)], 6, (240, 240, 244))
        for i in range(5):
            tp.line([(58 + i * 92, 256), (58 + i * 92, 318)], 6, (240, 240, 244))
        P.figura(tp, 134, 352, 1.08, (240, 244, 250), pelo=(130, 84, 50), brazos=(30, 66), codos=(20, 20), boca=0.8, falda=None, largo=False, pant=(40, 60, 110), borde=B)
        yy = 352 - 200 * 1.08
        tp.poly([(110, 352 - 146 * 1.08), (158, 352 - 146 * 1.08), (134, 352 - 116 * 1.08)], fill=(40, 60, 110), outline=B, w=3)
        tp.ellipse(134 - 32, yy - 4, 134 + 32, yy + 14, fill=(250, 250, 252), outline=B, w=4)
        tp.poly([(134 - 22, yy + 2), (134 - 18, yy - 17), (134 + 18, yy - 17), (134 + 22, yy + 2)], fill=(250, 250, 252), outline=B, w=4)
        P.figura(tp, 372, 352, 1.04, (40, 60, 110), pelo=(60, 40, 34), barba=(60, 40, 34), brazos=(66, 26), codos=(10, 10), boca=0.5, falda=None, largo=False, pant=(50, 50, 70), borde=B)
        tp.rect(222, 176, 288, 216, fill=(230, 70, 50), outline=B, w=4, r=3)
        tp.rect(230, 182, 280, 200, fill=(255, 226, 140))
        for i in range(5):
            fosf(236 + i * 10, 178, -8 + i * 4, 26)
        for i in range(4):
            u = (t * 0.4 + i / 4) % 1
            fosf(290 - 100 * u + 10, 170 - 50 * math.sin(math.pi * u) + 40 * u, 40 + 200 * u, 28)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(120, 76, 50))
        n = P.tramo(t, TT, "p", 3.2, 3.6)
        z = P.giro(232, 226, 1, 90)
        L = []
        for i in range(27):
            x = -78 + i * 6
            L.append((x, 34 - math.sqrt(max(0, 80 ** 2 - x * x)), 34 + math.sqrt(max(0, 80 ** 2 - x * x))))
        for i in range(21):
            x = -60 + i * 6
            L.append((x, -62 - math.sqrt(max(0, 62 ** 2 - x * x)), -62 + math.sqrt(max(0, 62 ** 2 - x * x))))
        for px_, py_, r in ((0, 34, 84), (0, -62, 66)):
            tp.circle(*z(px_, py_), r, fill=B)
        for i, (x, y0, y1) in enumerate(L):
            if n * 1.15 > i / len(L):
                tp.line([z(x, y0), z(x, y1)], 4.4, ((250, 214, 146), (240, 196, 124))[i % 2])
        tp.circle(*z(0, -24), 25, fill=(50, 30, 24), outline=(220, 60, 40), w=5)
        for i in range(5):
            if n * 1.15 > 0.8 + i * 0.05:
                tp.line([z(-10 + i * 5, -116), z(-10 + i * 5, -192)], 4.4, ((250, 214, 146), (240, 196, 124))[i % 2])
        for i in range(9):
            fosf(76 + i * 41, 352 - (i % 3) * 5, -60 + (i * 47) % 120, 38)
        tp.text(110, 112, str(int(25000 * min(1, n * 1.15))), "arialblack", 36, (255, 226, 140))
    else:
        tp.rect(28, 82, 452, 360, fill=(110, 30, 44))
        tp.poly([(200, 82), (280, 82), (356, 356), (124, 356)], fill=(150, 54, 62))
        tp.ellipse(110, 326, 370, 364, fill=(190, 96, 80))
        P.figura(tp, 232, 350, 1.14, (40, 40, 50), pelo=(214, 210, 204), brazos=(20, 20), codos=(20, 20), boca=0.6, falda=None, largo=False, pant=(40, 40, 50), guita="criolla", borde=B)
        T_ = P.giro(232 + 4 * 1.14, 350 - 88 * 1.14, 0.37 * 1.14, 66)
        for px_, py_, r in ((0, 45, 100), (0, -65, 76)):
            for i in range(-6, 7):
                x = i * r / 6.6
                h = math.sqrt(max(0, r * r - x * x)) * 0.96
                if py_ == 45:
                    tp.line([T_(x, py_ - h), T_(x, py_ + h)], 1.6, (180, 110, 50))
                else:
                    tp.line([T_(x, py_ - h), T_(x, py_ + h * 0.5)], 1.6, (180, 110, 50))
        tp.circle(*T_(0, -45), 13, fill=(40, 24, 18), outline=(220, 60, 40), w=3)
        for i in range(6):
            tp.line([T_((i - 2.5) * 5, -100), T_((i - 2.5) * 8.8, 77)], 1.3, (250, 244, 225))
        P.notas(tp, t, 60, 140, 120, 220, 4, (255, 214, 90), 1.0)
        P.notas(tp, t + 1, 330, 430, 110, 170, 3, (255, 214, 90), 1.0)
""",size=72,sfx="chime",tit="Una guitarra hecha con 25.000 fósforos… ¡y suena! 🔥🎸",alts=("El marinero que juntaba fósforos usados","Fósforo por fósforo hasta que sonó"),
 desc="Jack Hall, marinero mercante de Brighton nacido en 1906, armó en altamar una guitarra, mandolinas, un violín y más con fósforos usados. Pasaron décadas guardados, hasta que en los setenta un periodista de radio se enteró y los hizo sonar. Los tocaron Yehudi Menuhin, Glen Campbell y Albert Lee.",q="¿Tendrías tanta paciencia?",tags="#guitarra #fosforos #luthier #manualidades #curiosidadesdeguitarra",tt={"p":"Los peg","q":"Sonaban?"})

v(648,"La guitarra que viaja con pasaporte","verde","bossa",
 "¡Hay guitarras que necesitan pasaporte! Son las de palo santo de Río, una madera de Brasil que enamoró a los luthiers. Talaron tanto, que el árbol quedó en peligro de extinción, y desde mil novecientos noventa y dos está protegido. ¿Y si viajás con tu guitarra? Te piden un certificado, ¡con sus datos y todo! ¿De qué madera es la tuya?",
 ["ESTA GUITARRA","VIAJA CON","PASAPORTE"],"Son las","pasaporte","¿¡PASAPORTE!?",
 [(None,109),("Talaron",80),("Y si viajas",97)],[(None,"señala"),("pasaporte","susto"),("Son las","explica"),("Talaron","susto"),("Y si viajas","explica"),("con sus datos","festeja"),("De que madera","señala")],
 [("Son las","Talaron","PALO SANTO","DE RÍO"),("Talaron","Y si viajas","1992: EN PELIGRO","DE EXTINCIÓN"),("Y si viajas","De que madera","CERTIFICADO","CON SUS DATOS")],
 ("De que madera","¿De qué madera","es la tuya?"),"der","fundido","hojas","""
    k = P.fase(t, TT, ("t", "v"), 2.3)
    B = (24, 60, 44)
    P.tit(tp, w, ("LA MÁS BUSCADA", "¡CASI NO QUEDA!", "SELLADO, ¡PASE!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(240, 226, 196))
        tp.rect(52, 100, 252, 344, fill=(110, 58, 40), outline=B, w=6, r=4)
        for i in range(13):
            tp.line([(62 + i * 15 + 7 * math.sin(j * 0.55 + i * 0.7), 106 + j * 14.6) for j in range(17)], 4 if i % 3 else 6, ((70, 34, 26), (150, 84, 56), (56, 26, 22))[i % 3])
        tp.ellipse(128, 196, 166, 244, fill=(56, 26, 22), outline=(150, 84, 56), w=4)
        guitar(tp, 354, 282 + 3 * s, 0.4, 6, "acustica")
        for i in range(4):
            a = t * 2 + i * 1.57
            tp.poly([(314 + 82 * math.cos(a) * 0.9 + (4 if j % 2 else 11) * math.sin(j * math.pi / 4), 170 + 52 * math.sin(a) - (4 if j % 2 else 11) * math.cos(j * math.pi / 4)) for j in range(8)], fill=(255, 206, 70))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(200, 230, 236))
        tp.rect(28, 316, 452, 360, fill=(150, 170, 100))
        for i, x in enumerate((74, 138, 202, 330, 394)):
            tp.rect(x - 15, 296, x + 15, 326, fill=(140, 90, 60), outline=B, w=4)
            tp.ellipse(x - 17, 288, x + 17, 304, fill=(214, 160, 110), outline=B, w=4)
            tp.ellipse(x - 8, 292, x + 8, 300, outline=(150, 100, 60), w=2)
        x = 266
        tp.poly([(x - 14, 322), (x - 9, 200), (x + 9, 200), (x + 14, 322)], fill=(120, 74, 50), outline=B, w=4)
        for dx, dy, r in ((-44, 178, 32), (44, 178, 32), (0, 140, 40), (-26, 152, 30), (28, 152, 30), (0, 184, 34)):
            tp.circle(x + dx + 2 * s, dy, r, fill=(60, 140, 80), outline=B, w=4)
        for dx, dy, r in ((-40, 176, 26), (40, 176, 26), (0, 144, 34), (0, 176, 32)):
            tp.circle(x + dx + 2 * s, dy, r, fill=(80, 164, 96))
        tp.arc(x + 2 * s - 15, 160, 6, 200, 340, 4, B)
        tp.arc(x + 2 * s + 15, 160, 6, 200, 340, 4, B)
        tp.arc(x + 2 * s, 186, 9, 200, 340, 4, B)
        tp.rect(44, 108, 190, 176, fill=(230, 60, 50), outline=B, w=5, r=6)
        tp.text(117, 130, "EN PELIGRO", "arialblack", 18, WHITE)
        tp.text(117, 156, "1992", "arialblack", 24, WHITE)
        tp.line([(117, 178), (117, 286)], 7, B)
    else:
        tp.rect(28, 82, 452, 360, fill=(214, 230, 214))
        z = P.giro(222, 224, 1, -4)
        tp.poly([z(-172, -112), z(172, -112), z(172, 112), z(-172, 112)], fill=(30, 90, 70), outline=B, w=6)
        tp.poly([z(-162, -102), z(-4, -102), z(-4, 102), z(-162, 102)], fill=(252, 246, 226), outline=B, w=3)
        tp.poly([z(4, -102), z(162, -102), z(162, 102), z(4, 102)], fill=(252, 246, 226), outline=B, w=3)
        tp.poly([z(-140, -84), z(-30, -84), z(-30, 40), z(-140, 40)], fill=(170, 210, 226), outline=B, w=4)
        guitar(tp, *z(-85, 4), 0.21, -4, "acustica")
        tp.text(*z(-84, 66), "GUITARRA", "arialblack", 19, B)
        for i, (a, b) in enumerate((("MADERA", "PALO SANTO"), ("AÑO", "1961"), ("SERIE", "N.º 0214"))):
            tp.text(*z(18, -80 + i * 44), a, "arialblack", 12, (130, 140, 130), anchor="lm")
            tp.text(*z(18, -62 + i * 44), b, "arialblack", 17.5, B, anchor="lm")
        r_ = P.tramo(t, TT, "v", 1.6, 2.2)
        if r_ > 0.45:
            c = z(112, 72)
            q = P.giro(c[0], c[1], 1, -16)
            tp.circle(*c, 27, outline=(210, 50, 50), w=6)
            tp.text(*c, "OK", "arialblack", 22, (210, 50, 50))
        y = 250 - 90 * abs(math.cos(min(1, r_ * 1.1) * math.pi)) if r_ < 0.9 else 160
        tp.rect(384, y - 34, 408, y + 12, fill=(150, 96, 60), outline=B, w=4, r=8)
        tp.rect(364, y + 12, 428, y + 36, fill=(120, 74, 50), outline=B, w=4, r=4)
        tp.rect(368, y + 36, 424, y + 44, fill=(210, 50, 50), outline=B, w=2)
""",size=72,sfx="boom",tit="¡Esta guitarra necesita pasaporte para viajar! 🛂🎸",alts=("La madera más buscada, hoy está protegida","Sin certificado no cruza la frontera"),
 desc="El palo santo de Río (Dalbergia nigra) está desde 1992 en el Apéndice I de CITES, el nivel más alto de protección. Para cruzar fronteras con una guitarra que lo tenga existe un certificado de instrumento musical, apodado «pasaporte», que prueba que la madera es anterior a la prohibición. Antes de viajar, consultá la regla de cada país.",q="¿De qué madera es la tuya?",tags="#palosanto #luthier #maderas #guitarraacustica #curiosidadesdeguitarra",tt={"t":"Talaron","v":"Y si viaj"})
