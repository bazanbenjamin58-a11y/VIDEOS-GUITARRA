v(621,"La ópera que se frenó en la última nota","lacre","epica",
 "¡El director frenó la ópera en la mitad, y se fue! Milán, mil novecientos veintiséis: se estrena Turandot, la última ópera de Puccini. Él había muerto antes de terminarla. Al llegar al punto donde quedó, Toscanini bajó la batuta y dijo: acá termina la obra, porque acá murió el maestro. Es la de Nessun dorma. ¿La cantaste en la ducha?",
 ["FRENÓ LA","ÓPERA EN LA","ÚLTIMA NOTA"],"Milan","se fue","¿¡POR QUÉ!?",
 [(None,91),("Al llegar",108),("Es la de",91)],[(None,"señala"),("se fue","susto"),("Milan","explica"),("El habia","explica"),("bajo la batuta","susto"),("Es la de","festeja"),("ducha","señala")],
 [("Milan","Al llegar","TURANDOT:","PUCCINI NO LA TERMINÓ"),("Al llegar","Es la de","ACÁ MURIÓ","EL MAESTRO"),("Es la de","La cantaste","NESSUN DORMA","ES DE AHÍ")],
 ("La cantaste","¿La cantaste","en la ducha?"),"izq","fundido","luces","""
    k = P.fase(t, TT, ("b", "n"), 2.3)
    B = (64, 26, 24)
    P.tit(tp, w, ("SIN TERMINAR", "SILENCIO TOTAL", "¡VINCERÒ!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(40, 82, 440, 360, fill=(230, 214, 190))
        for j in range(4):
            y = 126 + j * 59
            tp.rect(56, y - 24, 424, y + 26, fill=(255, 250, 236), outline=B, w=3, r=3)
            for i in range(5):
                tp.line([(66, y - 16 + i * 8), (414, y - 16 + i * 8)], 2, (170, 150, 140))
            for i in range(10):
                n = j * 10 + i
                if n < 24:
                    P.nota(tp, 80 + i * 35, y + 14 - 8 * ((n * 5) % 4), 0.56, B)
        x, y = 80 + 4 * 35, 126 + 2 * 59
        tp.line([(x, y - 30), (x, y + 32)], 5, (210, 50, 50))
        z = P.giro(x + 40 + 5 * s, y + 36, 1, -36)
        tp.poly([z(-34, 0), z(-20, -9), z(60, -9), z(60, 9), z(-20, 9)], fill=(60, 90, 160), outline=B, w=4)
        tp.poly([z(-34, 0), z(-20, -9), z(-20, 9)], fill=(250, 226, 180), outline=B, w=3)
        for i in range(4):
            tp.text(232 + i * 48, y + 4 + 4 * math.sin(t * 3 + i), "?", "arialblack", 38, (210, 60, 50))
    elif k == 1:
        tp.rect(40, 82, 440, 360, fill=(110, 40, 44))
        for i in range(11):
            tp.line([(46 + i * 39, 84), (46 + i * 39, 220)], 4, (90, 28, 34))
        tp.rect(40, 214, 440, 360, fill=(70, 34, 34))
        tp.poly([(240, 84), (120, 330), (360, 330)], fill=(170, 100, 80))
        tp.rect(186, 312, 294, 346, fill=(150, 90, 54), outline=B, w=5, r=4)
        h = P.figura(tp, 240, 318, 1.0, (30, 28, 36), pelo=(150, 146, 150), brazos=(20, 16), codos=(4, 4), boca=-0.7, falda=None, largo=False, pant=(30, 28, 36), borde=B)
        tp.poly([(226, 190), (240, 206), (254, 190), (250, 232), (230, 232)], fill=WHITE, outline=B, w=3)
        x, y = h[1]
        tp.line([(x, y), (x + 36, y + 34)], 5, WHITE)
        for i in range(9):
            x = 62 + i * 44
            if abs(x - 240) > 40:
                tp.circle(x, 342, 18, fill=((60, 40, 36), (170, 160, 156), (100, 66, 46))[i % 3], outline=B, w=3)
        for i, x in enumerate((96, 384)):
            tp.text(x, 150, "…", "arialblack", 60, (255, 224, 180))
    else:
        tp.rect(40, 82, 440, 360, fill=(46, 44, 96))
        for i in range(16):
            tp.circle(52 + (i * 89) % 376, 92 + (i * 47) % 130, 2 + abs(math.sin(t * 2 + i)), fill=(255, 246, 200))
        tp.circle(372, 134, 34, fill=(255, 240, 190))
        for i in range(3):
            yy, a_ = 210 + i * 42, 92 - i * 16
            tp.poly(P.suave([(112 - a_ * 0.72, yy + 8), (112 - 34, yy - 18), (112 + 34, yy - 18), (112 + a_ * 0.72, yy + 8)]), fill=(200, 60, 54), outline=B, w=4)
            tp.rect(112 - 36, yy + 6, 112 + 36, yy + 28, fill=(236, 190, 110), outline=B, w=3)
        tp.rect(40, 330, 440, 360, fill=(120, 60, 60))
        P.figura(tp, 262, 350, 1.12, (40, 60, 150), pelo=(40, 28, 30), brazos=(112 + 8 * s, 112 - 8 * s), codos=(24, 24), boca=1.0 if s > -0.5 else 0.5, falda=None, largo=False, pant=(236, 220, 190), faja=(255, 206, 80), barba=(40, 28, 30), borde=B)
        P.notas(tp, t, 330, 430, 190, 320, 4, (255, 224, 130), 1.0)
""",size=74,sfx="boom",tit="El director frenó la ópera… ¡y se fue! 🎭🕯️",alts=("Acá murió el maestro: el estreno de Turandot","La ópera que terminó en silencio"),
 desc="Giacomo Puccini murió en noviembre de 1924 sin terminar Turandot. En el estreno, en La Scala de Milán, el 25 de abril de 1926, Arturo Toscanini detuvo la función donde se cortaba el manuscrito. Al otro día se dio completa, con el final que escribió Franco Alfano.",q="¿Cantaste Nessun dorma en la ducha?",tags="#turandot #puccini #nessundorma #opera #curiosidadesdeguitarra",tt={"b":"Al llegar","n":"Es la de"})

v(622,"Volare nació de un cuadro","azul","pop",
 "¡Volare nació de un cuadro con un hombre de cara azul! El letrista Franco Migliacci miró una pintura de Marc Chagall y se imaginó pintado de azul, volando. Se lo contó a su amigo Domenico Modugno, y armaron la canción. Ganó Sanremo, y en mil novecientos cincuenta y nueve, el primer Grammy de la historia a la grabación del año. ¿La cantás conmigo?",
 ["VOLARE NACIÓ","DE UN HOMBRE","PINTADO DE AZUL"],"El letrista","cara azul","¿¡AZUL!?",
 [(None,130),("Se lo conto",91),("primer Grammy",84)],[(None,"señala"),("cara azul","susto"),("El letrista","explica"),("volando","festeja"),("armaron","explica"),("primer Grammy","festeja"),("La cantas","señala")],
 [("El letrista","Gano Sanremo","NEL BLU,","DIPINTO DI BLU"),("Gano Sanremo","primer Grammy","1958: GANÓ","SANREMO"),("primer Grammy","La cantas","PRIMER GRAMMY","DE LA HISTORIA")],
 ("La cantas","¿La cantás","conmigo?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("v", "g"), 2.3)
    B = (26, 40, 90)
    P.tit(tp, w, ("UN CUADRO RARÍSIMO", "NEL BLU, DIPINTO…", "¡VOLARE, OH, OH!")[k], AC, m=46)
    s = math.sin(t * 2)
    AZ = (70, 130, 230)

    def volador(x, y, e, a):
        z = P.giro(x, y, e, a)
        for d in (-1, 1):
            tp.line([z(-26, d * 10), z(-66, d * 14 + 4 * s), z(-100, d * 18 - 4 * s)], 20 * e, B)
            tp.line([z(-26, d * 10), z(-66, d * 14 + 4 * s), z(-98, d * 18 - 4 * s)], 12 * e, (40, 70, 160))
        for d in (-1, 1):
            tp.line([z(24, d * 20), z(48, d * 52), z(84, d * 62 + 6 * s * d)], 18 * e, B)
            tp.line([z(24, d * 20), z(48, d * 52), z(82, d * 62 + 6 * s * d)], 11 * e, (240, 200, 80))
            tp.circle(*z(86, d * 62 + 6 * s * d), 8 * e, fill=AZ, outline=B, w=3)
        tp.poly(P.suave([z(-34, -20), z(20, -28), z(38, 0), z(20, 28), z(-34, 20)]), fill=(240, 200, 80), outline=B, w=5)
        tp.circle(*z(62, 0), 27 * e, fill=AZ, outline=B, w=5)
        tp.poly(P.suave([z(52, -26), z(84, -22), z(92, 0), z(84, 22), z(52, 26), z(74, 0)]), fill=(40, 34, 60), outline=B, w=3) if False else None
        c = z(62, 0)
        for d in (-1, 1):
            tp.circle(c[0] + d * 9 * e, c[1] - 4 * e, 3.4 * e, fill=B)
        tp.arc(c[0], c[1] + 4 * e, 10 * e, 20, 160, 3.4, B)
        tp.poly(P.suave([(c[0] - 27 * e, c[1] - 6 * e), (c[0] - 20 * e, c[1] - 28 * e), (c[0] + 4 * e, c[1] - 33 * e), (c[0] + 25 * e, c[1] - 20 * e), (c[0] + 27 * e, c[1] - 6 * e), (c[0] + 4 * e, c[1] - 18 * e)]), fill=(40, 34, 60), outline=B, w=3)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(238, 226, 206))
        tp.rect(56, 96, 424, 316, fill=(206, 160, 80), outline=B, w=6, r=4)
        tp.rect(76, 116, 404, 296, fill=(150, 190, 240), outline=B, w=4)
        for i, (x, h) in enumerate(((92, 50), (138, 70), (186, 44), (296, 62), (346, 48))):
            tp.rect(x, 294 - h, x + 44, 294, fill=((230, 120, 110), (240, 210, 130), (150, 190, 130))[i % 3], outline=B, w=3)
            tp.poly([(x - 4, 294 - h), (x + 22, 294 - h - 24), (x + 48, 294 - h)], fill=(120, 70, 100), outline=B, w=3)
        tp.circle(362, 148, 17, fill=(255, 240, 180), outline=B, w=3)
        volador(214, 176 + 5 * s, 0.86, -10 + 3 * s)
        tp.rect(166, 326, 314, 354, fill=(255, 250, 236), outline=B, w=3, r=4)
        tp.text(240, 340, "M. CHAGALL", "arialblack", 18, B)
    else:
        tp.rect(28, 82, 452, 360, fill=(90, 170, 250) if k == 1 else (60, 110, 220))
        for i in range(5):
            u = (i / 5 + t * 0.07) % 1
            x, y = 418 - 356 * u, 118 + (i * 71) % 200
            for dx, r in ((-18, 13), (0, 19), (19, 13)):
                tp.circle(max(46, min(434, x + dx)), y, r, fill=(236, 246, 255))
        if k == 1:
            volador(214, 214 + 12 * s, 1.3, -14 + 5 * s)
            P.notas(tp, t, 60, 420, 306, 346, 6, WHITE, 0.8)
        else:
            volador(168, 192 + 10 * s, 1.06, -14 + 5 * s)
            x, y = 366, 226
            tp.rect(x - 46, y + 90, x + 46, y + 116, fill=(110, 70, 50), outline=B, w=4, r=4)
            tp.rect(x - 28, y + 66, x + 28, y + 90, fill=(214, 160, 60), outline=B, w=4)
            tp.poly([(x - 11, y + 66), (x + 11, y + 66), (x + 20, y + 26), (x - 20, y + 26)], fill=(240, 190, 80), outline=B, w=4)
            tp.poly([(x - 17, y + 28), (x + 17, y + 28), (x + 44, y - 54), (x - 44, y - 54)], fill=(255, 214, 100), outline=B, w=5)
            tp.ellipse(x - 44, y - 70, x + 44, y - 38, fill=(150, 104, 40), outline=B, w=5)
            tp.text(x, y - 98, "Nº 1", "arialblack", 34, WHITE)
            P.rayos(tp, 0, 0, 0, 0, 0, WHITE, t) if False else None
            tp.text(168, 332, "4 DE MAYO DE 1959", "arialblack", 21, (255, 226, 120))
""",size=68,sfx="magia",tit="Volare nació de… ¡un hombre pintado de azul! 🔵🎨",alts=("El cuadro de Chagall que terminó en canción","El primer Grammy de la historia cantaba en italiano"),
 desc="Franco Migliacci contó que la letra de Nel blu, dipinto di blu salió de mirar obras de Marc Chagall. Con Domenico Modugno la convirtieron en canción: ganó Sanremo en 1958 y, el 4 de mayo de 1959, los primeros Grammy a Grabación y a Canción del Año.",q="¿La cantás conmigo?",tags="#volare #domenicomodugno #chagall #grammy #curiosidadesdeguitarra",tt={"v":"volando","g":"primer Grammy"})

v(623,"Caminito no quedaba en La Boca","turquesa","milonga",
 "¡El Caminito del tango no quedaba en La Boca! La letra es de Gabino Coria Peñaloza, y habla de un sendero de Olta, en La Rioja, donde perdió un amor. Años después se la dio a Filiberto, que ya tenía la melodía, inspirada en su barrio. Y el pasaje de La Boca se quedó con el nombre… ¡y con los turistas! ¿Lo conocés?",
 ["CAMINITO","NO QUEDABA","EN LA BOCA"],"La letra","La Boca","¿¡CÓMO QUE NO!?",
 [(None,98),("Olta",79),("Y el pasaje",115)],[(None,"señala"),("La Boca","susto"),("La letra","explica"),("un amor","susto"),("Filiberto","explica"),("Y el pasaje","festeja"),("Lo conoces","señala")],
 [("La letra","Años despues","LA LETRA:","OLTA, LA RIOJA"),("Años despues","Y el pasaje","LA MÚSICA:","FILIBERTO"),("Y el pasaje","Lo conoces","LA BOCA SE QUEDÓ","CON EL NOMBRE")],
 ("Lo conoces","¿Vos lo","conocés?"),"izq","persiana","notas","""
    k = P.fase(t, TT, ("f", "p"), 2.3)
    B = (40, 60, 70)
    P.tit(tp, w, ("OLTA, LA RIOJA", "LA MELODÍA", "LA BOCA")[k], AC, m=46)
    s = math.sin(t * 2)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(255, 214, 160))
        tp.circle(376, 128, 28, fill=(255, 170, 90))
        tp.poly([(44, 236), (110, 160), (176, 210), (250, 142), (330, 214), (400, 172), (446, 216), (446, 262), (44, 262)], fill=(200, 120, 90), outline=B, w=4)
        tp.rect(44, 246, 446, 360, fill=(224, 176, 110))
        iz = [(197, 249), (190, 268), (166, 288), (143, 308), (134, 330), (142, 358)]
        de = [(213, 249), (229, 268), (226, 288), (206, 308), (214, 330), (250, 358)]
        tp.poly(iz + de[::-1], fill=(250, 226, 180))
        tp.line(iz, 4, B)
        tp.line(de, 4, B)
        for x, y, e in ((80, 330, 1.0), (404, 300, 0.7)):
            tp.line([(x, y), (x, y - 74 * e)], 19 * e, B)
            tp.line([(x, y - 2), (x, y - 72 * e)], 12 * e, (90, 150, 90))
            for d, h in ((-1, 34), (1, 46)):
                tp.line([(x, y - h * e), (x + d * 22 * e, y - h * e), (x + d * 22 * e, y - (h + 26) * e)], 15 * e, B)
                tp.line([(x, y - h * e), (x + d * 22 * e, y - h * e), (x + d * 22 * e, y - (h + 25) * e)], 9 * e, (90, 150, 90))
        P.figura(tp, 306, 350, 0.98, (90, 110, 150), pelo=(50, 36, 34), brazos=(20, 60), codos=(10, 84), boca=-0.7, falda=None, largo=False, pant=(80, 70, 66), sombrero=(110, 76, 50), borde=B)
        P.corazon(tp, 366, 250 + 4 * s, 15, (210, 70, 80))
        tp.line([(366, 238 + 4 * s), (360, 248 + 4 * s), (370, 254 + 4 * s), (364, 264 + 4 * s)], 4, (255, 214, 160))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(236, 224, 206))
        tp.rect(44, 322, 446, 360, fill=(170, 120, 90))
        P.teclado(tp, 206, 256, 430, 300, 10, [int(t * 3) % 10, (int(t * 3) + 4) % 10], (90, 200, 190), B)
        tp.rect(200, 196, 436, 256, fill=(120, 74, 50), outline=B, w=5, r=4)
        tp.rect(200, 300, 436, 324, fill=(120, 74, 50), outline=B, w=4)
        for x in (214, 422):
            tp.rect(x - 9, 324, x + 9, 352, fill=(120, 74, 50), outline=B, w=4)
        tp.rect(268, 142, 372, 200, fill=(255, 252, 240), outline=B, w=4)
        for i in range(3):
            tp.line([(276, 156 + i * 14), (364, 156 + i * 14)], 2, (150, 140, 140))
            P.nota(tp, 288 + i * 28, 172 + (i % 2) * 12, 0.44, B)
        P.figura(tp, 136, 352, 1.04, (110, 80, 120), pelo=(70, 60, 60), brazos=(22, 80 + 6 * s), codos=(12, -4), boca=0.5, falda=None, largo=False, pant=(60, 56, 70), borde=B)
        P.notas(tp, t, 220, 430, 108, 140, 5, (190, 80, 70), 0.66)
    else:
        tp.rect(44, 82, 446, 360, fill=(150, 210, 240))
        cs = ((240, 90, 80), (250, 200, 70), (70, 170, 130), (70, 130, 210), (240, 140, 170))
        for i in range(5):
            x = 44 + i * 80.4
            h = (190, 214, 176, 206, 184)[i]
            tp.rect(x, 316 - h, x + 80, 318, fill=cs[i], outline=B, w=4)
            for j in range(3):
                tp.line([(x + 4, 316 - h + 26 + j * 62), (x + 76, 316 - h + 26 + j * 62)], 2, tuple(int(c * 0.82) for c in cs[i]))
            for r_ in range(2):
                for q in range(2):
                    xx, yy = x + 10 + q * 34, 316 - h + 34 + r_ * 62
                    if yy + 34 < 270:
                        tp.rect(xx, yy, xx + 25, yy + 34, fill=cs[(i + 2 + q) % 5], outline=B, w=3)
                        tp.line([(xx + 12, yy), (xx + 12, yy + 34)], 2, B)
            tp.rect(x + 26, 272, x + 54, 318, fill=cs[(i + 3) % 5], outline=B, w=3)
        tp.rect(44, 316, 446, 360, fill=(190, 184, 180))
        for i in range(12):
            tp.line([(48 + i * 34, 318), (40 + i * 36, 358)], 2, (160, 154, 152)) if 44 < 40 + i * 36 < 446 else None
        q = 8 * s
        P.figura(tp, 214, 352, 0.92, (40, 38, 50), pelo=(40, 30, 32), brazos=(66, 78), codos=(40, 16), boca=0.0, falda=None, largo=False, pant=(40, 38, 50), sombrero=(40, 38, 50), paso_=q, borde=B)
        P.figura(tp, 276, 352, 0.92, (210, 40, 60), pelo=(50, 30, 32), brazos=(78, 66), codos=(16, 40), boca=0.0, paso_=-q, borde=B)
        P.notas(tp, t, 330, 430, 126, 250, 3, WHITE, 0.9)
""",size=78,sfx="chime",tit="Caminito… ¡no quedaba en La Boca! 😱🏘️",alts=("El sendero verdadero está en La Rioja","Un amor en Olta y un pasaje en La Boca"),
 desc="Gabino Coria Peñaloza escribió Caminito recordando un amor y un sendero de Olta, La Rioja. La música es de Juan de Dios Filiberto, que pensaba en un pasaje de La Boca. El tango se conoció en 1926, y en 1959 el pasaje porteño recibió su nombre.",q="¿Vos lo conocés?",tags="#caminito #tango #laboca #larioja #curiosidadesdeguitarra",tt={"f":"Años despu","p":"Y el pasaje"})

v(624,"La canción que cobraban otros","pizarra","pop",
 "¡Este himno de los noventa lo cobraban otros! The Verve usó en Bitter Sweet Symphony unos segundos de una versión orquestal de un tema de los Rolling Stones. Hubo juicio, y perdieron todo: la firma y la plata. Veintidós años después, Mick Jagger y Keith Richards se la devolvieron al cantante, sin pedirle nada. ¿Vos qué hubieras hecho?",
 ["ÉL LA CANTABA","Y LA PLATA IBA","PARA OTROS"],"The Verve","otros","¿¡CÓMO!?",
 [(None,98),("Hubo juicio",107),("Veintidos",103)],[(None,"señala"),("otros","susto"),("The Verve","explica"),("Hubo juicio","susto"),("Veintidos","explica"),("devolvieron","festeja"),("Vos que","señala")],
 [("The Verve","Hubo juicio","USARON UNOS","SEGUNDOS AJENOS"),("Hubo juicio","Veintidos","1997: PERDIERON","FIRMA Y PLATA"),("Veintidos","Vos que","2019: LOS STONES","SE LA DEVOLVIERON")],
 ("Vos que","¿Vos qué","hubieras hecho?"),"der","barrido","luces","""
    k = P.fase(t, TT, ("j", "d"), 2.3)
    P.tit(tp, w, ("SOLO UNOS SEGUNDOS", "¡TODO PARA ELLOS!", "¡DEVUELTA!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    Z = (30, 60, 50)
    if k == 0:
        for f_ in range(2):
            y = 150 + f_ * 108
            tp.rect(50, y - 36, 430, y + 40, fill=(40, 84, 70), outline=TIZA, w=4, r=8)
            for i in range(44):
                h = 5 + 24 * abs(math.sin(i * 0.7 + f_ * 2) * math.sin(i * 0.23 + 1 + f_))
                x = 62 + i * 8.3
                m_ = 14 <= i <= 21
                tp.line([(x, y + 2 - h), (x, y + 2 + h)], 5, (255, 190, 110) if m_ else (150, 180, 170))
        tp.rect(172, 112, 244, 192, outline=(255, 190, 110), w=5, r=6)
        u = (t * 0.6) % 1
        tp.line([(208, 194), (208, 218)], 6, (255, 190, 110))
        tp.poly([(194, 208), (222, 208), (208, 222)], fill=(255, 190, 110))
        tp.text(240, 98, "VERSIÓN ORQUESTAL, 1965", "arialblack", 17, TIZA)
        tp.text(240, 318, "BITTER SWEET SYMPHONY", "arialblack", 21, TIZA)
        tp.text(240, 344, "1997", "arialblack", 21, (255, 190, 110))
    elif k == 1:
        P.figura(tp, 120, 350, 1.04, (120, 120, 90), pelo=(110, 74, 50), brazos=(40, 40), codos=(20, 20), boca=-0.8, falda=None, largo=False, pant=(70, 80, 100), borde=TIZA)
        tp.rect(284, 236, 430, 340, fill=(90, 80, 60), outline=TIZA, w=5, r=8)
        tp.rect(346, 222, 368, 242, outline=TIZA, w=5, r=4)
        tp.text(357, 290, "OTROS", "arialblack", 27, WHITE)
        for i in range(6):
            u = (t * 0.45 + i / 6) % 1
            x = 160 + 196 * u
            y = 214 - 100 * math.sin(math.pi * u) + 12 * u
            z = P.giro(x, y, 1, 200 * u + i * 40)
            tp.poly([z(-24, -13), z(24, -13), z(24, 13), z(-24, 13)], fill=(130, 210, 140), outline=Z, w=3)
            tp.circle(x, y, 7, fill=(230, 250, 220), outline=Z, w=2)
        tp.text(240, 338, "$ → $$$", "arialblack", 26, (255, 190, 110)) if False else None
    else:
        P.figura(tp, 122, 350, 1.04, (120, 120, 90), pelo=(110, 74, 50), brazos=(96, 96), codos=(50, 50), boca=0.9, falda=None, largo=False, pant=(70, 80, 100), borde=TIZA)
        for i, (x, c, p_) in enumerate(((304, (190, 60, 80), (90, 60, 50)), (396, (60, 60, 90), (150, 146, 150)))):
            P.figura(tp, x, 350, 1.0, c, pelo=p_, brazos=(70 if i == 0 else 24, 24), codos=(20, 10), boca=0.5, falda=None, largo=i == 0, pant=(50, 50, 60), borde=TIZA)
        z = P.giro(212, 176 + 5 * s, 1, -6)
        tp.poly([z(-52, -34), z(52, -34), z(52, 34), z(-52, 34)], fill=(255, 250, 230), outline=TIZA, w=4)
        tp.text(*z(0, -14), "TU CANCIÓN", "arialblack", 13.5, Z)
        tp.line(P.suave([z(-36, 14), z(-20, 2), z(-8, 18), z(8, 4), z(20, 18), z(36, 8)])[:-6], 4, (60, 110, 200))
        P.corazon(tp, 212, 116 + 4 * s, 12, ROJO)
""",size=70,sfx="buzz",tit="Cantó un himno 22 años… y cobraban otros 💸😱",alts=("Los Rolling Stones le devolvieron su canción","Unos segundos de cuerdas le costaron todo"),
 desc="Bitter Sweet Symphony (1997), de The Verve, usa un fragmento de una versión orquestal de The Last Time, de los Rolling Stones. Tras el reclamo de Allen Klein, dueño de los derechos, Richard Ashcroft perdió la firma y las ganancias. En 2019, Mick Jagger y Keith Richards le cedieron su parte.",q="¿Vos qué hubieras hecho?",tags="#theverve #bittersweetsymphony #rollingstones #derechosdeautor #curiosidadesdeguitarra",tt={"j":"Hubo juicio","d":"devolvieron"})

v(625,"El barrio que no existe","cian","rock",
 "¡Millones cantan sobre un barrio que no existe! Don't Stop Believin', de Journey, habla de un chico nacido en South Detroit, el sur de Detroit. Buscalo en el mapa: al sur del centro hay un río, y del otro lado… ¡ya es Canadá! El cantante probó con norte, este y oeste, pero sur le sonaba mejor. ¿Qué otra canción tiene un error?",
 ["CANTAN SOBRE","UN BARRIO QUE","NO EXISTE"],"Don't","no existe","¿¡CÓMO!?",
 [(None,103),("Buscalo",107),("El cantante",87)],[(None,"señala"),("no existe","susto"),("Don't","explica"),("Buscalo","explica"),("Canada","festeja"),("El cantante","explica"),("Que otra","señala")],
 [("Don't","Buscalo","JOURNEY, 1981:","SOUTH DETROIT"),("Buscalo","El cantante","AL SUR: UN RÍO","¡Y CANADÁ!"),("El cantante","Que otra","LO ELIGIÓ PORQUE","SONABA MEJOR")],
 ("Que otra","¿Qué otra tiene","un error?"),"izq","persiana","notas","""
    k = P.fase(t, TT, ("b", "c"), 2.3)
    P.tit(tp, w, ("¿SOUTH DETROIT?", "¡ES CANADÁ!", "SUENA MEJOR")[k], AC, m=46)
    s = math.sin(t * 2.4)
    B = (12, 22, 40)
    if k < 2:
        tp.rect(34, 82, 446, 360, fill=(60, 110, 90))
        for i in range(8):
            tp.line([(34 + i * 59, 84), (34 + i * 59, 206)], 3, (90, 146, 120))
        for i in range(4):
            tp.line([(36, 96 + i * 32), (444, 96 + i * 32)], 3, (90, 146, 120))
        ar = [(34, 214), (110, 206), (190, 222), (270, 214), (350, 196), (446, 204)]
        ab = [(446, 262), (350, 254), (270, 272), (190, 280), (110, 262), (34, 270)]
        tp.poly(ar + ab, fill=(70, 160, 230), outline=B, w=4)
        for i in range(6):
            x = 40 + (i * 74 + t * 16) % 372
            tp.line([(x, 236 + (i % 2) * 14), (x + 24, 236 + (i % 2) * 14)], 4, (170, 220, 250))
        tp.rect(152, 106, 328, 146, fill=(240, 246, 250), outline=B, w=4, r=8)
        tp.text(240, 126, "DETROIT", "arialblack", 28, B)
        if k == 0:
            tp.rect(70, 296, 410, 340, fill=(240, 246, 250), outline=B, w=4, r=8)
            tp.text(240, 318, "¿SUR DE DETROIT?", "arialblack", 26, (210, 60, 60))
        else:
            tp.rect(34, 272, 446, 360, fill=(200, 60, 60))
            tp.poly(ab[::-1] + [(446, 300), (34, 300)], fill=(200, 60, 60))
            tp.line(ab, 4, B)
            tp.text(240, 340, "WINDSOR, CANADÁ", "arialblack", 23, WHITE)
            z = P.giro(240, 298, 0.62 + 0.03 * s, 0)
            h = [(0, -40), (8, -24), (18, -28), (14, -8), (28, -18), (32, -10), (44, -10), (38, 2), (42, 8), (18, 22), (20, 30), (2, 26), (2, 44)]
            tp.poly([z(a, b) for a, b in h] + [z(-a, b) for a, b in h[::-1]], fill=WHITE)
        y = 176 if k == 0 else 176 + 74 * min(1, P.tramo(t, TT, "b", 1.6, 2.3))
        x = 372
        y -= 8 * abs(math.sin(t * 4))
        tp.poly(P.suave([(x, y + 24), (x - 18, y - 6), (x - 14, y - 26), (x, y - 33), (x + 14, y - 26), (x + 18, y - 6)]), fill=(255, 90, 90), outline=B, w=4)
        tp.circle(x, y - 14, 7, fill=WHITE)
    else:
        P.figura(tp, 118, 352, 1.06, (255, 206, 70), pelo=(90, 60, 50), brazos=(26, 26), codos=(66, 66), boca=0.9 if s > -0.3 else 0.4, falda=None, largo=True, pant=(70, 90, 150), borde=B)
        tp.line([(118, 210), (118, 226)], 9, (190, 196, 210))
        op = ("NORTH", "EAST", "WEST", "SOUTH")
        for i, x in enumerate(op):
            y = 118 + i * 60
            ok = i == 3
            tp.rect(214, y - 24, 436, y + 24, fill=(30, 90, 70) if ok else (40, 50, 74), outline=(110, 230, 150) if ok else (120, 130, 160), w=5, r=10)
            tp.text(304, y, x, "arialblack", 27 + (2 * s if ok else 0), WHITE if ok else (150, 160, 190))
            tp.text(408, y, "✓" if ok else "✗", "arialblack", 32, (110, 230, 150) if ok else (255, 100, 100))
""",size=74,sfx="chime",tit="Millones cantan sobre un barrio que… ¡no existe! 🗺️🎤",alts=("South Detroit está en Canadá","El error de geografía más cantado del mundo"),
 desc="Don't Stop Believin' (Journey, 1981) nombra South Detroit, un barrio que no existe: al sur del centro de Detroit está el río, y enfrente, la ciudad canadiense de Windsor. Steve Perry contó que probó con norte, este y oeste, y que sur era lo que mejor sonaba.",q="¿Qué otra canción tiene un error?",tags="#dontstopbelievin #journey #rock #karaoke #curiosidadesdeguitarra",tt={"b":"ya es","c":"El cantante"})

v(626,"El lado B que sobrevivió","violeta","pop",
 "¡Este himno era el relleno del disco! En mil novecientos setenta y ocho, la discográfica de Gloria Gaynor apostó a otra canción, y mandó I Will Survive al lado B. La grabaron en media hora. Pero un DJ de Nueva York dio vuelta el disco, la gente explotó, y llegó al número uno. Se llamaba Sobreviviré… ¡y sobrevivió! ¿Qué lado B amás?",
 ["ESTE HIMNO","ERA EL","RELLENO"],"En mil","relleno","¿¡RELLENO!?",
 [(None,86),("Pero un DJ",99),("Se llamaba",103)],[(None,"señala"),("relleno","susto"),("En mil","explica"),("lado B","explica"),("Pero un DJ","festeja"),("Se llamaba","festeja"),("Que lado","señala")],
 [("En mil","Pero un DJ","I WILL SURVIVE","ERA EL LADO B"),("Pero un DJ","Se llamaba","UN DJ DIO VUELTA","EL DISCO"),("Se llamaba","Que lado","N.º 1 EN 1979","¡Y SOBREVIVIÓ!")],
 ("Que lado","¿Qué lado B","amás?"),"der","circulo","luces","""
    k = P.fase(t, TT, ("d", "s"), 2.3)
    P.tit(tp, w, ("LADO B: EL OLVIDADO", "¡DALE VUELTA!", "I WILL SURVIVE")[k], AC, m=44)
    s = math.sin(t * 2.6)
    B = (24, 14, 44)

    def vinilo(x, y, r, col, tx, ap=1.0):
        a = max(0.06, abs(ap))
        tp.ellipse(x - r * a, y - r, x + r * a, y + r, fill=(34, 30, 44), outline=(170, 160, 200), w=4)
        for q in (0.86, 0.72, 0.58):
            tp.ellipse(x - r * a * q, y - r * q, x + r * a * q, y + r * q, outline=(74, 68, 92), w=2)
        tp.ellipse(x - r * a * 0.42, y - r * 0.42, x + r * a * 0.42, y + r * 0.42, fill=col, outline=B, w=3)
        if a > 0.5:
            tp.text(x, y - r * 0.02, tx, "arialblack", r * 0.52, WHITE)
    if k == 0:
        vinilo(146, 196, 90, (120, 120, 140), "A")
        vinilo(344, 196, 90, (230, 70, 150), "B")
        tp.text(146, 312, "SUBSTITUTE", "arialblack", 20, (190, 190, 214))
        tp.text(146, 338, "LA ELEGIDA", "arialblack", 16, (150, 150, 180))
        tp.text(344, 312, "I WILL SURVIVE", "arialblack", 20, WHITE)
        tp.text(344, 338, "GRABADA EN 35 MINUTOS", "arialblack", 13.5, (255, 180, 220))
    elif k == 1:
        ap = math.cos(t * 3.2)
        vinilo(240, 190, 96, (230, 70, 150) if ap < 0 else (120, 120, 140), "B" if ap < 0 else "A", ap)
        for d in (-1, 1):
            q = P.suave([(240 + d * 116, 130), (240 + d * 146, 190), (240 + d * 116, 250)])[:-6]
            tp.line(q, 8, (255, 214, 90))
            x, y = (240 + d * 112, 254) if d > 0 else (240 - 112, 126)
            tp.poly([(x - 13, y - 5 * d), (x + 13, y - 5 * d), (x - 4 * d, y + 18 * d)], fill=(255, 214, 90))
        for i in range(8):
            P.monigote(tp, 64 + i * 50, 362 - 9 * abs(math.sin(t * 6 + i)), 0.6, ((255, 120, 120), (110, 200, 255), (255, 214, 90), (150, 230, 140))[i % 4], pelo=((60, 40, 40), (200, 150, 80))[i % 2], brazos=(150, 150), boca=0.9, borde=B)
    else:
        x, y = 240, 120
        tp.line([(x, 84), (x, y - 32)], 4, (170, 160, 200))
        tp.circle(x, y, 34, fill=(200, 210, 240), outline=WHITE, w=4)
        for i in range(-2, 3):
            h = math.sqrt(max(0, 34 ** 2 - (i * 12) ** 2))
            tp.line([(x - h, y + i * 12), (x + h, y + i * 12)], 2, (120, 120, 170))
            u = ((i + 2) / 5 + t * 0.15) % 1
            tp.line([(x + 34 * math.cos(math.pi * u), y - 10), (x + 34 * math.cos(math.pi * u), y + 10)], 2, (120, 120, 170))
        for i in range(12):
            a = i * 0.524 + t * 0.5
            r0, r1 = 62, 220
            c = ((255, 120, 200), (120, 210, 255), (255, 224, 120))[i % 3]
            for r in range(70, 200, 34):
                xx, yy = x + (r + 10 * s) * math.cos(a), y + (r + 10 * s) * math.sin(a) * 0.9
                if 40 < xx < 440 and 86 < yy < 350:
                    tp.ellipse(xx - 7, yy - 4, xx + 7, yy + 4, fill=c)
        P.figura(tp, 240, 356, 0.86, (250, 210, 90), pelo=(40, 28, 32), piel=(150, 98, 70), brazos=(116 + 10 * s, 116 - 10 * s), codos=(24, 24), boca=0.9 if s > -0.4 else 0.5, falda="larga", largo=True, borde=B)
        for d in (-1, 1):
            tp.text(240 + d * 134, 336, "Nº 1", "arialblack", 36, WHITE)
""",size=84,sfx="boom",tit="El himno que era… ¡el relleno del disco! 💿🕺",alts=("Lado B, 35 minutos de grabación y número 1","Sobreviviré… y sobrevivió"),
 desc="I Will Survive salió en 1978 como lado B de Substitute. Cuentan que la base se grabó en unos 35 minutos. El DJ Richie Kaczor, de Studio 54, empezó a pasarla, el público la pidió, y en marzo de 1979 llegó al número uno en Estados Unidos.",q="¿Qué lado B amás?",tags="#iwillsurvive #gloriagaynor #musicadisco #vinilos #curiosidadesdeguitarra",tt={"d":"Pero un DJ","s":"Se llamaba"})

v(627,"Merceditas dijo que no","verde","folk",
 "¡Merceditas existió, y le dijo que no! Ramón Ríos la conoció en un baile de Humboldt, Santa Fe, en mil novecientos treinta y nueve. Se escribieron cartas durante años, y cuando él llegó con los anillos, ella lo rechazó. ¿Qué hizo Ramón? Este chamamé. Lo cantó medio mundo, y décadas después volvieron a encontrarse. ¿Le dedicaste una canción a alguien?",
 ["MERCEDITAS","EXISTIÓ… Y LE","DIJO QUE NO"],"Ramon","que no","¡AY, RAMÓN!",
 [(None,121),("Se escribieron",110),("Este chamame",93)],[(None,"señala"),("que no","susto"),("Ramon","explica"),("anillos","susto"),("Este chamame","festeja"),("decadas","explica"),("Le dedicaste","señala")],
 [("Ramon","Se escribieron","HUMBOLDT, 1939:","UN BAILE"),("Se escribieron","Que hizo","CARTAS, ANILLOS","Y UN NO"),("Que hizo","Le dedicaste","NACIÓ","MERCEDITAS")],
 ("Le dedicaste","¿Le dedicaste","una a alguien?"),"der","barrido","hojas","""
    k = P.fase(t, TT, ("a", "h"), 2.3)
    B = (34, 56, 44)
    P.tit(tp, w, ("SE CONOCIERON BAILANDO", "¿TE CASÁS CONMIGO?", "MERCEDITAS")[k], AC, m=44)
    s = math.sin(t * 2.2)

    def ella(x, y, e, br, co, boca, pz=0):
        P.figura(tp, x, y, e, (250, 214, 90), pelo=(236, 190, 100), brazos=br, codos=co, boca=boca, paso_=pz, borde=B)
        tp.circle(x + 24 * e, y - 194 * e, 8 * e, fill=(240, 90, 110), outline=B, w=3)

    def el(x, y, e, br, co, boca, pz=0, g=None):
        P.figura(tp, x, y, e, (240, 244, 240), pelo=(50, 36, 34), brazos=br, codos=co, boca=boca, falda=None, largo=False, pant=(70, 80, 110), paso_=pz, faja=(200, 60, 60), guita=g, borde=B)
        tp.poly([(x - 10 * e, y - 146 * e), (x + 10 * e, y - 146 * e), (x, y - 126 * e)], fill=(210, 60, 60), outline=B, w=3)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(60, 70, 110))
        for i in range(15):
            tp.circle(40 + (i * 79) % 400, 92 + (i * 31) % 80, 2, fill=(255, 246, 200))
        tp.line([(29, 118)] + [(52 + i * 54, 118 + 8 * math.sin(i * 1.5)) for i in range(8)] + [(451, 112)], 3, B)
        for i in range(8):
            x = 52 + i * 54
            tp.circle(x, 124 + 8 * math.sin(i * 1.5), 8, fill=((255, 224, 120), (255, 150, 120), (150, 220, 160))[i % 3], outline=B, w=2)
        tp.rect(28, 300, 452, 360, fill=(190, 140, 90))
        q = 9 * math.sin(t * 4)
        el(196 + q * 0.4, 346, 1.0, (24, 86), (10, -4), 0.5, q)
        ella(292 + q * 0.4, 346, 0.98, (86, 30), (-4, 20), 0.5, -q)
        P.notas(tp, t, 50, 140, 160, 280, 3, (255, 224, 120), 0.8)
        P.notas(tp, t + 1, 350, 440, 160, 280, 3, (255, 224, 120), 0.8)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(190, 226, 244))
        tp.poly([(28, 290)] + [(28 + i * 42.4, 288 - 6 * (i % 2)) for i in range(11)] + [(452, 360), (28, 360)], fill=(240, 206, 100))
        for i in range(16):
            x = 40 + i * 27
            tp.line([(x, 356), (x + 4 * s, 318 - (i % 3) * 5)], 3, (200, 150, 60))
            tp.ellipse(x + 4 * s - 5, 300 - (i % 3) * 5, x + 4 * s + 5, 322 - (i % 3) * 5, fill=(230, 180, 70), outline=B, w=2)
        el(128, 350, 1.02, (22, 74), (14, 12), -0.6)
        tp.rect(186, 228, 222, 250, fill=(90, 60, 130), outline=B, w=4, r=4)
        for d in (-1, 1):
            tp.circle(204 + d * 7, 220, 8, outline=(240, 190, 70), w=4)
        ella(352, 350, 1.02, (76, 76), (100, 100), -0.4)
        tp.ellipse(196, 100, 306, 164, fill=WHITE, outline=B, w=5)
        tp.poly([(290, 146), (318, 172), (300, 134)], fill=WHITE)
        tp.text(251, 132, "NO…", "arialblack", 34, (200, 60, 60))
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 170))
        P.rayos(tp, 150, 226, 116, 134, 16, (255, 240, 200), t, 8)
        el(142, 350, 1.06, (18, 18), (0, 0), 0.8 if s > -0.3 else 0.3, 0, "criolla")
        x, y = 348, 222
        for i in range(12):
            a = i * 0.5236
            tp.circle(x + 82 * math.cos(a), y + 92 * math.sin(a), 13, fill=((240, 110, 120), (250, 214, 90))[i % 2], outline=B, w=3)
        tp.ellipse(x - 74, y - 84, x + 74, y + 84, fill=(200, 230, 214), outline=B, w=5)
        tp.poly(P.suave([(x - 40, y + 30), (x - 48, y - 30), (x - 26, y - 62), (x + 26, y - 62), (x + 48, y - 30), (x + 40, y + 30)]), fill=(236, 190, 100), outline=B, w=4)
        tp.poly(P.suave([(x - 52, y + 70), (x - 30, y + 38), (x + 30, y + 38), (x + 52, y + 70)]), fill=(250, 214, 90), outline=B, w=4)
        tp.circle(x, y - 12, 34, fill=(244, 206, 170), outline=B, w=4)
        tp.poly(P.suave([(x - 35, y - 8), (x - 34, y - 34), (x - 10, y - 52), (x + 18, y - 50), (x + 35, y - 30), (x + 35, y - 8), (x + 18, y - 30), (x - 12, y - 32)]), fill=(236, 190, 100), outline=B, w=3)
        for d in (-1, 1):
            tp.circle(x + d * 12, y - 8, 4, fill=B)
        tp.arc(x, y + 2, 12, 20, 160, 4, B)
        P.notas(tp, t, 208, 262, 110, 200, 3, (60, 130, 90), 0.9)
""",size=74,sfx="chime",tit="Merceditas existió… y le dijo que no 💔🎶",alts=("Un baile, cartas, anillos y un no","El chamamé que nació de un rechazo"),
 desc="Ramón Sixto Ríos conoció a Mercedes Strickler en 1939, en Humboldt, Santa Fe. Ella no aceptó casarse, y él le escribió Merceditas, uno de los temas más populares del folclore argentino. Siguieron escribiéndose hasta que ella dejó de contestar. Unos cuarenta años después volvieron a verse, y él le cedió los derechos de la canción.",q="¿Le dedicaste una canción a alguien?",tags="#merceditas #chamame #folclore #santafe #curiosidadesdeguitarra",tt={"a":"anillos","h":"Este chamam"})

v(628,"La canción que hizo de himno","rojo","pop",
 "¡En estos Juegos Olímpicos no tenían el himno, y tocaron una canción de amor! Amberes, mil novecientos veinte. Gana un italiano, y a la banda nunca le llegó la partitura del himno de Italia. ¿Qué hicieron? ¡Tocaron O sole mio! Se la sabían de memoria. Cuentan que todo el estadio la cantó. ¿Qué canción pondrías vos de himno?",
 ["PERDIERON","EL HIMNO EN","LAS OLIMPÍADAS"],"Amberes","de amor","¿¡Y EL HIMNO!?",
 [(None,103),("Que hicieron",129),("Cuentan que",145)],[(None,"señala"),("de amor","susto"),("Amberes","explica"),("nunca le","susto"),("Que hicieron","explica"),("Tocaron O","festeja"),("Que cancion","señala")],
 [("Amberes","Que hicieron","AMBERES, 1920:","SIN PARTITURA"),("Que hicieron","Cuentan que","¡O SOLE MIO,","DE MEMORIA!"),("Cuentan que","Que cancion","CANTÓ TODO","EL ESTADIO")],
 ("Que cancion","¿Qué canción","pondrías?"),"izq","fundido","notas","""
    k = P.fase(t, TT, ("p", "o"), 2.3)
    B = (60, 24, 30)
    P.tit(tp, w, ("¡ORO PARA ITALIA!", "¿¿Y EL HIMNO??", "¡O SOLE MIO!")[k], AC, m=46)
    s = math.sin(t * 2.4)
    tp.rect(44, 82, 446, 360, fill=(160, 214, 240))
    if k == 2:
        P.rayos(tp, 177, 134, 37, 49, 14, (255, 214, 90), t, 6)
        tp.circle(177, 134, 30, fill=(255, 206, 70), outline=B, w=4)
        for d in (-1, 1):
            tp.circle(177 + d * 10, 129, 3.4, fill=B)
        tp.arc(177, 135, 12, 15, 165, 4, B)
        P.notas(tp, t, 232, 330, 128, 156, 4, (170, 50, 60), 0.75)
    for f_ in range(2):
        for i in range(12):
            x, y = 62 + i * 33.5 + (f_ % 2) * 8, 262 + f_ * 24 - (4 * abs(math.sin(t * 5 + i)) if k == 2 else 0)
            if x < 436:
                tp.circle(x, y, 12, fill=((244, 206, 170), (214, 160, 120))[(i + f_) % 2], outline=B, w=2.6)
                tp.poly(P.suave([(x - 12, y - 2), (x - 9, y - 13), (x + 9, y - 13), (x + 12, y - 2)]), fill=((70, 46, 36), (170, 120, 70), (40, 32, 36))[(i * 2 + f_) % 3])
                if k == 2:
                    tp.circle(x, y + 5, 3, fill=(170, 44, 54))
    tp.rect(44, 300, 446, 360, fill=(110, 180, 110))
    if k == 0:
        tp.rect(170, 312, 320, 358, fill=(250, 246, 236), outline=B, w=5, r=4)
        tp.text(245, 337, "1", "arialblack", 36, (210, 50, 50))
        P.figura(tp, 245, 314, 1.0, (70, 130, 210), pelo=(50, 36, 32), brazos=(150 + 6 * s, 150 - 6 * s), codos=(10, 10), boca=0.9, falda=None, largo=False, pant=(250, 246, 240), borde=B)
        tp.line([(232, 172), (245, 210), (258, 172)], 5, (230, 170, 60))
        tp.circle(245, 214, 12, fill=(255, 206, 70), outline=B, w=4)
        tp.line([(92, 330), (92, 110)], 6, B)
        o = 5 * s
        for i, c in enumerate(((60, 160, 90), (250, 250, 250), (220, 60, 60))):
            tp.poly([(95 + i * 22, 112 + o * i * 0.4), (117 + i * 22, 112 + o * (i + 1) * 0.4), (117 + i * 22, 156 + o * (i + 1) * 0.4), (95 + i * 22, 156 + o * i * 0.4)], fill=c)
    else:
        for i, x in enumerate((108, 245, 382)):
            P.figura(tp, x, 354, 0.86, (170, 50, 60), pelo=((60, 40, 34), (190, 186, 180), (90, 60, 40))[i], brazos=(((176, -145), None, (-145, 176))[i] if k == 2 else (62, 62)) if i != 1 else ((40 + 26 * abs(s), 40 + 26 * abs(s)) if k == 2 else (62, 62)), codos=((0, 0) if k == 2 else (80, 80)) if i != 1 else (30, 30) if k == 2 else (80, 80), boca=0.0 if k == 2 else -0.8, falda=None, largo=False, pant=(60, 60, 90), borde=B)
            yy = 354 - 200 * 0.86
            tp.rect(x - 22, yy - 14, x + 22, yy + 6, fill=(60, 60, 90), outline=B, w=3, r=4)
            tp.line([(x - 26, yy + 7), (x + 26, yy + 7)], 6, B)
            if k == 1:
                tp.text(x, 128 + 6 * math.sin(t * 3 + i), "?", "arialblack", 56, (210, 50, 50))
            elif i != 1:
                P.trompeta(tp, x + (-32 if i == 0 else 32), 354 - 156 * 0.86 - 56, 0.55, (255, 206, 70), B, 242 if i == 0 else -62)
            else:
                tp.circle(x, 318, 30, fill=(250, 240, 220), outline=B, w=5)
                tp.circle(x, 318, 22, outline=(210, 60, 60), w=4)
""",size=74,sfx="buzz",tit="No tenían el himno… ¡y tocaron O sole mio! 🥇☀️",alts=("El podio con canción de amor de 1920","La banda que se salvó de memoria"),
 desc="En los Juegos Olímpicos de Amberes 1920, tras una victoria italiana, la banda no tenía la partitura del himno y tocó de memoria O sole mio, canción napolitana de 1898. Se cuenta que el público la cantó entera.",q="¿Qué canción pondrías vos de himno?",tags="#osolemio #juegosolimpicos #italia #historiadelamusica #curiosidadesdeguitarra",tt={"p":"nunca le","o":"Tocaron O"})
