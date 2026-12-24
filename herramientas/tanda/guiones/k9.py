v(583,"La obra que su autor prohibió","verde","vals",
 "¡Este compositor prohibió su propia obra! Camille Saint-Saëns escribió El carnaval de los animales como un chiste para sus amigos: hay tortugas bailando cancán en cámara lenta, y hasta pianistas enjaulados. Tenía miedo de que no lo tomaran en serio, y pidió que se publicara recién después de su muerte. ¡Solo dejó salir El cisne! ¿Vos qué animal serías?",
 ["PROHIBIÓ SU","OBRA MÁS","FAMOSA"],"Camille","propia","¡LA SUYA!",
 [(None,91),("tortugas",127),("miedo",107)],[(None,"señala"),("propia","susto"),("Camille","explica"),("tortugas","explica"),("El cisne","festeja"),("animal serias","señala")],
 [("Camille","tortugas","SAINT-SAËNS, 1886:","ERA UN CHISTE"),("tortugas","miedo","TORTUGAS BAILANDO","CANCÁN (LENTO)"),("miedo","animal serias","SOLO SE PUBLICÓ","EL CISNE")],
 ("animal serias","¿Vos qué animal","serías?"),"izq","circulo","notas","""
    k = P.fase(t, TT, ("p", "c"), 2.3)
    B = (28, 40, 40)
    P.tit(tp, w, ("CANCÁN DE TORTUGAS", "PIANISTAS EN LA JAULA", "EL CISNE SÍ")[k], AC, m=36)
    s = math.sin(t * 2)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(140, 40, 60))
        for d in (-1, 1):
            tp.poly([(240 + d * 212, 82), (240 + d * 150, 82), (240 + d * 176, 320), (240 + d * 212, 320)], fill=(190, 60, 76), outline=B, w=3)
        tp.rect(28, 314, 452, 360, fill=(190, 130, 84), outline=B, w=4)
        for i, x in enumerate((110, 240, 370)):
            q = max(0, math.sin(t * 1.6 + i * 0.5))
            y = 322
            tp.line([(x - 13, y - 34), (x - 16, y)], 19, B)
            tp.line([(x - 13, y - 34), (x - 16, y - 2)], 12, (130, 190, 110))
            tp.line([(x + 14, y - 34), (x + 30 + 22 * q, y - 6 - 52 * q)], 19, B)
            tp.line([(x + 14, y - 34), (x + 30 + 22 * q, y - 6 - 52 * q)], 12, (130, 190, 110))
            tp.poly([(x - 48, y - 30), (x + 48, y - 30), (x + 36, y - 50), (x - 36, y - 50)], fill=(250, 170, 190), outline=B, w=4)
            for j in range(7):
                tp.circle(x - 42 + j * 14, y - 29, 8, fill=WHITE, outline=B, w=2)
            tp.ellipse(x - 38, y - 116, x + 38, y - 40, fill=(90, 140, 80), outline=B, w=5)
            for dx, dy in ((0, -92), (-18, -72), (18, -72), (0, -60)):
                tp.circle(x + dx, y + dy, 9, fill=(120, 176, 100), outline=B, w=2.5)
            for d in (-1, 1):
                tp.line([(x + d * 32, y - 88), (x + d * 56, y - 104 + 8 * math.sin(t * 1.6 + i))], 15, B)
                tp.line([(x + d * 32, y - 88), (x + d * 56, y - 104 + 8 * math.sin(t * 1.6 + i))], 9, (130, 190, 110))
            tp.circle(x, y - 132, 21, fill=(130, 190, 110), outline=B, w=4)
            for d in (-1, 1):
                tp.circle(x + d * 8, y - 137, 5, fill=WHITE, outline=B, w=2)
                tp.circle(x + d * 8, y - 137, 2, fill=B)
            tp.arc(x, y - 128, 8, 20, 160, 3, B)
            tp.poly([(x - 5, y - 150), (x - 3, y - 172), (x + 10, y - 184), (x + 16, y - 176), (x + 8, y - 160), (x + 4, y - 150)], fill=(255, 214, 90), outline=B, w=2.6)
        P.notas(tp, t * 0.5, 60, 420, 155, 111, 4, (255, 226, 150), 0.8)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(170, 220, 180))
        tp.rect(28, 324, 452, 360, fill=(200, 170, 110))
        P.figura(tp, 240, 336, 0.84, (40, 40, 54), pelo=(230, 226, 220), brazos=(60 + 20 * s, 60 - 20 * s), codos=(40, 40), boca=-0.8, falda=None, largo=False, borde=B)
        tp.rect(110, 280, 370, 340, fill=(60, 44, 44), outline=B, w=5, r=6)
        P.teclado(tp, 120, 288, 360, 332, 12, [int(t * 6) % 12, int(t * 8 + 4) % 12], AC, B)
        for i in range(11):
            x = 58 + i * 36.4
            tp.line([(x, 104), (x, 346)], 11, B)
            tp.line([(x, 104), (x, 346)], 5, (180, 186, 200))
        for y in (100, 346):
            tp.rect(44, y - 9, 436, y + 9, fill=(150, 156, 170), outline=B, w=4, r=4)
        tp.rect(150, 110, 330, 144, fill=(255, 236, 180), outline=B, w=4, r=6)
        tp.text(240, 127, "NO TIRAR COMIDA", "arialblack", 14.5, (190, 60, 50))
    else:
        tp.rect(28, 82, 452, 360, fill=(90, 100, 170))
        tp.circle(366, 136, 34, fill=(255, 240, 206))
        tp.rect(28, 256, 452, 360, fill=(70, 110, 180))
        for i in range(9):
            x = 50 + (i * 97 + t * 12) % 360
            tp.line([(x, 274 + (i % 5) * 18), (x + 34, 274 + (i % 5) * 18)], 4, (130, 170, 226))
        x, y = 218 + 22 * math.sin(t * 0.7), 276 + 3 * s
        tp.poly(P.suave([(x - 92, y - 18), (x - 104, y - 44), (x - 62, y - 62), (x - 10, y - 58), (x + 44, y - 34), (x + 56, y - 4), (x + 20, y + 20), (x - 50, y + 20)]), fill=WHITE, outline=B, w=5)
        tp.poly(P.suave([(x - 78, y - 26), (x - 70, y - 66), (x - 20, y - 62), (x + 18, y - 30), (x - 10, y - 4), (x - 50, y - 4)]), fill=(232, 238, 248), outline=B, w=3.5)
        cu = [(x + 40, y - 14), (x + 66, y - 40), (x + 56, y - 74), (x + 44, y - 100), (x + 56, y - 122), (x + 76, y - 118)]
        tp.line(cu, 23, B)
        tp.line(cu, 15, WHITE)
        tp.circle(x + 76, y - 118, 13, fill=WHITE, outline=B, w=4)
        tp.poly([(x + 86, y - 124), (x + 112, y - 112), (x + 86, y - 110)], fill=(255, 160, 60), outline=B, w=3)
        tp.circle(x + 79, y - 121, 2.6, fill=B)
        P.notas(tp, t * 0.7, 50, 180, 200, 120, 4, (255, 236, 170), 1.0)
""",size=74,sfx="magia",tit="Prohibió su obra más famosa… por chistosa 🐢🎶",alts=("Tortugas bailando cancán en cámara lenta","El chiste que no quería que nadie escuchara"),
 desc="Saint-Saëns escribió El carnaval de los animales en 1886 para divertirse con amigos: tortugas que bailan el cancán lentísimo y hasta pianistas entre los animales. Temía que dañara su fama de compositor serio y pidió que se publicara después de su muerte, menos El cisne. Salió completa en 1922.",q="¿Vos qué animal serías?",tags="#saintsaens #musicaclasica #elcisne #humor #curiosidadesdeguitarra",tt={"p":"pianistas","c":"miedo"})

v(584,"La sinfonía para pedir vacaciones","lacre","vals",
 "¡Esta sinfonía se escribió para pedir vacaciones! El príncipe Esterházy no dejaba que sus músicos volvieran a casa, y ya extrañaban. Entonces Haydn inventó un final distinto: uno por uno, cada músico apagaba su vela y se iba. Al final quedaron dos violines solos. Cuentan que el príncipe entendió, ¡y al otro día volvieron todos! ¿Vos cómo lo pedirías?",
 ["PIDIÓ LAS","VACACIONES CON","UNA SINFONÍA"],"Esterhazy","vacaciones","¡VACACIONES!",
 [(None,91),("Haydn",157),("volvieron todos",101)],[(None,"señala"),("vacaciones","susto"),("Esterhazy","explica"),("uno por uno","explica"),("volvieron todos","festeja"),("Vos como","señala")],
 [("Esterhazy","Haydn","EL PRÍNCIPE NO","LOS DEJABA IR"),("Haydn","Cuentan","SOPLAN LA VELA","Y SE VAN"),("Cuentan","Vos como","¡AL OTRO DÍA,","A CASA!")],
 ("Vos como","¿Cómo lo","pedirías vos?"),"der","fundido","luces","""
    B = (60, 36, 24)
    if TT:
        n = 0 if t < TT["u"] else min(4, 1 + int((t - TT["u"]) / max(0.3, (TT["d"] - TT["u"]) / 4)))
        fin = t > TT["f"]
    else:
        n = int(t * 1.1) % 6
        fin = n == 5
        n = min(4, n)
    P.tit(tp, w, "¡A CASA!" if fin else ("QUEDAN DOS…" if n == 4 else "SEIS MÚSICOS" if n == 0 else "QUEDAN %d" % (6 - n)), AC, m=42)
    if fin:
        tp.rect(40, 82, 440, 360, fill=(250, 216, 150))
        P.rayos(tp, 350, 140, 34, 50, 14, (255, 240, 190), t, 7)
        tp.circle(350, 140, 27, fill=(255, 226, 120))
        tp.poly([(40, 250), (150, 210), (280, 244), (440, 200), (440, 360), (40, 360)], fill=(150, 180, 100))
        tp.rect(40, 316, 440, 360, fill=(200, 160, 110))
        s = t * 5
        y = 262 - 2 * abs(math.sin(t * 6))
        tp.rect(130, y - 62, 360, y + 40, fill=(120, 60, 60), outline=B, w=5, r=14)
        for i in range(4):
            x = 164 + i * 54
            tp.rect(x - 20, y - 46, x + 20, y + 4, fill=(255, 236, 190), outline=B, w=4, r=5)
            tp.circle(x, y - 18, 13, fill=(244, 204, 170), outline=B, w=2.6)
            tp.arc(x, y - 20, 11, 180, 360, 7, (240, 236, 230))
            for d in (-1, 1):
                tp.circle(x + d * 4.4, y - 18, 1.8, fill=B)
            tp.arc(x, y - 15, 5, 10, 170, 2.6, B)
        for x in (176, 314):
            tp.circle(x, 320, 31, fill=(180, 120, 70), outline=B, w=5)
            for j in range(4):
                a = s + j * math.pi / 4
                tp.line([(x - 27 * math.cos(a), 320 - 27 * math.sin(a)), (x + 27 * math.cos(a), 320 + 27 * math.sin(a))], 4, B)
            tp.circle(x, 320, 7, fill=B)
        P.notas(tp, t, 60, 300, 180, 116, 5, (190, 60, 50), 0.9)
        return
    tp.rect(40, 82, 440, 360, fill=(74, 48, 58) if n < 4 else (52, 34, 46))
    for x in (78, 402):
        tp.line([(x, 82), (x, 118)], 4, (190, 140, 70))
        tp.poly([(x - 20, 118), (x + 20, 118), (x + 12, 134), (x - 12, 134)], fill=(214, 160, 80), outline=B, w=3)
    tp.rect(40, 322, 440, 360, fill=(120, 76, 54))
    orden = (0, 5, 1, 4)
    for i in range(6):
        x = 70 + i * 62
        ido = i in orden[:n]
        y = 340
        luz = not ido
        if luz:
            tp.circle(x + 22, 226, 27 + 2 * math.sin(t * 9 + i), fill=(140, 90, 66))
        if not ido:
            P.monigote(tp, x - 6, y, 0.74, ((80, 100, 160), (150, 70, 70), (90, 130, 90), (140, 90, 150), (190, 120, 60), (70, 120, 140))[i], pelo=(240, 236, 230), brazos=(34 + 10 * math.sin(t * 5 + i), 40), boca=-0.2, borde=B)
            z = P.giro(x - 2, y - 56, 0.5, 60 + 5 * math.sin(t * 5 + i))
            tp.poly(P.suave([z(-14, 20), z(-9, 0), z(-13, -18), z(0, -26), z(13, -18), z(9, 0), z(14, 20), z(0, 28)]), fill=(190, 110, 60), outline=B, w=3)
            tp.line([z(0, -24), z(0, -58)], 5, B)
        else:
            tp.rect(x - 24, 296, x + 12, 302, fill=(160, 104, 70), outline=B, w=3)
            for d in (-20, 8):
                tp.line([(x + d, 302), (x + d, 340)], 5, B)
        tp.line([(x + 22, 262), (x + 22, 340)], 5, (190, 140, 70))
        tp.rect(x + 17, 240, x + 27, 264, fill=(250, 240, 216), outline=B, w=2.6)
        if luz:
            f = 2 * math.sin(t * 13 + i * 2)
            tp.poly(P.suave([(x + 17, 236), (x + 22 + f, 216), (x + 27, 236), (x + 22, 241)]), fill=(255, 200, 80))
        else:
            for j in range(3):
                u = (t * 0.5 + j / 3 + i * 0.1) % 1
                tp.circle(x + 22 + 5 * math.sin(u * 7), 234 - 46 * u, 3 + 5 * u, fill=(120, 100, 110))
""",size=62,sfx="chime",tit="Pidió vacaciones… ¡con una sinfonía! 🎻🕯️",alts=("Uno por uno, los músicos soplan la vela y se van","La indirecta más elegante de la historia"),
 desc="En 1772, los músicos del príncipe Esterházy extrañaban a sus familias. En el final de la Sinfonía de los Adioses, de Haydn, los músicos dejan de tocar de a uno, apagan la vela y se van, hasta que quedan dos violines. Según la tradición, el príncipe entendió y volvieron todos al día siguiente.",q="¿Vos cómo lo pedirías?",tags="#haydn #musicaclasica #violin #historias #curiosidadesdeguitarra",tt={"u":"uno por uno","d":"dos violines","f":"al otro dia"})

v(585,"Se enteró por el diario","cian","lofi",
 "¡Gershwin se enteró por el diario de que estaba componiendo un concierto! Faltaban unas cinco semanas. Se subió a un tren a Boston, y con el ruido de las ruedas lo empezó a imaginar. ¿Y ese clarinete del principio? Fue la broma de un músico en un ensayo, ¡y le encantó! Es Rapsodia en azul. ¿Vos trabajás mejor apurado?",
 ["SE ENTERÓ","POR EL DIARIO","DE SU CONCIERTO"],"Faltaban","diario","¿¡YO!?",
 [(None,102),("Boston",97),("clarinete",91)],[(None,"señala"),("diario","susto"),("Faltaban","explica"),("Boston","explica"),("encanto","festeja"),("apurado","señala")],
 [("Faltaban","clarinete","GERSHWIN, 1924:","5 SEMANAS"),("clarinete","Es Rapsodia","EL CLARINETE","ERA UNA BROMA"),("Es Rapsodia","trabajas","RAPSODIA","EN AZUL")],
 ("trabajas","¿Trabajás mejor","apurado?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("b", "c"), 2.3)
    B = (12, 18, 30)
    P.tit(tp, w, ("¿QUE ESTOY HACIENDO QUÉ?", "TACA TACA, TACA TACA", "¡DEJALO ASÍ!")[k], AC, m=31 if k == 0 else 34)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(230, 190, 140))
        s = 2 * math.sin(t * 3)
        P.figura(tp, 116, 352, 1.04, (60, 66, 90), pelo=(40, 30, 30), brazos=(54, 54), codos=(50, 50), boca=-0.7, falda=None, largo=False, pant=(50, 52, 70), borde=B)
        z = P.giro(296, 222, 1, -4 + s)
        tp.poly([z(-124, -112), z(124, -112), z(124, 116), z(-124, 116)], fill=(246, 242, 230), outline=B, w=5)
        tp.text(*z(0, -88), "EL DIARIO", "arialblack", 27, B)
        tp.line([z(-112, -68), z(112, -68)], 4, B)
        tp.text(*z(0, -48), "GERSHWIN COMPONE", "arialblack", 18, (190, 50, 50))
        tp.text(*z(0, -25), "UN CONCIERTO", "arialblack", 18, (190, 50, 50))
        tp.poly([z(-108, 0), z(-6, 0), z(-6, 84), z(-108, 84)], fill=(200, 206, 214), outline=B, w=3)
        tp.circle(*z(-57, 32), 17, fill=(238, 194, 158), outline=B, w=3)
        tp.arc(*z(-57, 29), 15, 180, 360, 8, (40, 30, 30))
        tp.poly([z(-84, 84), z(-76, 56), z(-38, 56), z(-30, 84)], fill=(60, 66, 90), outline=B, w=3)
        for i in range(7):
            tp.line([z(8, 6 + i * 13), z(108 - (i % 3) * 14, 6 + i * 13)], 4, (180, 176, 166))
        tp.text(128, 140, "!", "arialblack", 40, (206, 50, 50)) if math.sin(t * 6) > 0 else None
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(40, 60, 110))
        for i in range(7):
            x = 34 + (i * 80 - t * 60) % 480 - 40
            a, b_ = max(34, x), min(446, x + 64)
            if b_ - a > 6:
                tp.rect(a, 236 - 36 - (i * 31) % 50, b_, 270, fill=(56, 80, 140))
        tp.rect(34, 306, 446, 360, fill=(90, 76, 70))
        for i in range(14):
            x = 34 + (i * 38 - t * 210) % 532 - 60
            if 40 < x < 420:
                tp.line([(x, 326), (x - 8 if x > 48 else x, 346)], 9, (130, 96, 70))
        for y in (318, 344):
            tp.line([(36, y), (444, y)], 4, (190, 196, 206))
        b = 1.6 * abs(math.sin(t * 13))
        y = 306 - b
        tp.rect(44, y - 96, 210, y - 12, fill=(150, 50, 56), outline=B, w=5, r=6)
        for i in range(3):
            tp.rect(58 + i * 50, y - 82, 96 + i * 50, y - 46, fill=(255, 232, 160), outline=B, w=4, r=4)
        tp.circle(127, y - 62, 11, fill=(238, 194, 158), outline=B, w=2.6)
        tp.arc(127, y - 64, 9, 180, 360, 6, (40, 30, 30))
        tp.rect(226, y - 62, 400, y - 12, fill=(40, 46, 60), outline=B, w=5, r=12)
        tp.rect(222, y - 104, 280, y - 12, fill=(40, 46, 60), outline=B, w=5, r=5)
        tp.rect(234, y - 92, 268, y - 60, fill=(255, 232, 160), outline=B, w=3)
        tp.rect(346, y - 98, 368, y - 60, fill=(40, 46, 60), outline=B, w=4)
        tp.circle(400, y - 38, 11, fill=(255, 236, 150), outline=B, w=3)
        a = t * 9
        for x in (72, 178, 250, 306, 362):
            tp.circle(x, y - 6, 17, fill=(170, 176, 190), outline=B, w=4)
            tp.line([(x - 11 * math.cos(a), y - 6 - 11 * math.sin(a)), (x + 11 * math.cos(a), y - 6 + 11 * math.sin(a))], 4, B)
        for i in range(5):
            u = (t * 0.5 + i / 5) % 1
            x, yy = 356 - 190 * u, y - 106 - 64 * u
            if yy > 100:
                P.nota(tp, x, yy + 12, 0.7 + 0.5 * u, (120, 220, 255) if i % 2 else (255, 226, 120))
    else:
        tp.rect(34, 82, 446, 360, fill=(24, 46, 120))
        s = math.sin(t * 3)
        P.figura(tp, 118, 352, 1.06, (52, 58, 84), pelo=(110, 74, 46), brazos=(-20, 25), codos=(-75, -47), falda=None, largo=False, pant=(52, 58, 84), borde=B)
        z = P.giro(122, 186, 1, 75 + 2 * s)
        tp.line([z(0, 0), z(128, 0)], 17, B)
        tp.line([z(0, 0), z(126, 0)], 11, (46, 44, 56))
        tp.poly([z(122, -9), z(150, -21), z(150, 21), z(122, 9)], fill=(46, 44, 56), outline=B, w=4)
        for i in range(6):
            tp.circle(*z(28 + i * 16, 0), 4, fill=(220, 226, 236))
        q = (t * 0.55) % 1
        pts = []
        for i in range(61):
            u = i / 60
            if u > q * 1.25:
                break
            x = 196 + 226 * u
            pts.append((x, 330 - 214 * u ** 1.7 + 5 * math.sin(u * 46)))
        if len(pts) > 2:
            tp.line(pts, 15, B)
            tp.line(pts, 8, (120, 220, 255))
            P.nota(tp, pts[-1][0] - 6, max(134, pts[-1][1] + 4), 1.1, (255, 226, 120))
        tp.text(330, 344, "¡JUAAAAAAP!", "arialblack", 18, (255, 226, 120))
""",size=62,sfx="magia",tit="Se enteró por el DIARIO de que tenía que componer 📰🎹",alts=("El clarinete más famoso empezó como una broma","Cinco semanas, un tren y Rapsodia en azul"),
 desc="En enero de 1924, George Gershwin leyó en el diario que estaba componiendo un concierto de jazz: faltaban unas cinco semanas. Contó que la idea le vino en un tren a Boston. El glissando del clarinete fue una broma de Ross Gorman en un ensayo, y Gershwin le pidió que lo dejara.",q="¿Vos trabajás mejor apurado?",tags="#gershwin #rhapsodyinblue #jazz #clarinete #curiosidadesdeguitarra",tt={"b":"Boston","c":"clarinete"})

v(586,"El pájaro que cantaba a Mozart","naranja","vals",
 "¡Mozart tenía un pájaro que cantaba su concierto! Era un estornino. Lo compró en Viena, y anotó en su cuaderno lo que silbaba: era casi igual a un tema suyo, con una nota cambiada. Al lado puso: ¡qué lindo fue! Vivieron juntos tres años, y cuando el pájaro murió, le hizo un funeral con poema. ¿Tu mascota canta?",
 ["EL PÁJARO","QUE CANTABA","A MOZART"],"estornino","concierto","¡LO SILBABA!",
 [(None,125),("Viena",107),("juntos",114)],[(None,"señala"),("concierto","susto"),("estornino","explica"),("cuaderno","explica"),("juntos","festeja"),("mascota","señala")],
 [("estornino","Al lado","UN ESTORNINO,","VIENA 1784"),("Al lado","Vivieron","SU NOTA: «¡QUÉ","LINDO FUE!»"),("Vivieron","mascota","3 AÑOS JUNTOS","Y UN POEMA")],
 ("mascota","¿Tu mascota","canta?"),"der","circulo","hojas","""
    k = P.fase(t, TT, ("a", "f"), 2.3)
    B = (58, 32, 20)
    P.tit(tp, w, ("PÍO, PÍO… ¿MOZART?", "UNA NOTA CAMBIADA", "CHAU, AMIGO")[k], AC, m=38)
    def ave(x, y, s, canta):
        b = 2 * math.sin(t * 7)
        for d in (-6, 6):
            tp.line([(x + d * s, y - 6 * s), (x + d * s, y + 8 * s)], 3.4 * s, (200, 120, 60))
        tp.poly([(x - 26 * s, y - 24 * s), (x - 62 * s, y - 8 * s), (x - 58 * s, y + 2 * s), (x - 20 * s, y - 8 * s)], fill=(46, 44, 64), outline=B, w=3)
        tp.ellipse(x - 32 * s, y - 52 * s, x + 28 * s, y - 2 * s, fill=(52, 48, 76), outline=B, w=4)
        tp.circle(x + 20 * s, y - 56 * s + b, 19 * s, fill=(52, 48, 76), outline=B, w=4)
        for i in range(9):
            tp.circle(x + (-22 + (i * 17) % 44) * s, y + (-42 + (i * 11) % 30) * s, 2.3 * s, fill=(240, 226, 180))
        tp.poly(P.suave([(x - 24 * s, y - 38 * s), (x + 8 * s, y - 32 * s), (x - 2 * s, y - 14 * s), (x - 30 * s, y - 14 * s)]), fill=(70, 64, 100), outline=B, w=2.6)
        q = 6 * s if canta and math.sin(t * 9) > 0 else 1
        tp.poly([(x + 36 * s, y - 62 * s + b), (x + 62 * s, y - 60 * s - q + b), (x + 37 * s, y - 55 * s + b)], fill=(255, 190, 60), outline=B, w=2.6)
        tp.poly([(x + 36 * s, y - 55 * s + b), (x + 58 * s, y - 52 * s + q + b), (x + 34 * s, y - 49 * s + b)], fill=(255, 190, 60), outline=B, w=2.6)
        tp.circle(x + 25 * s, y - 60 * s + b, 4.6 * s, fill=WHITE, outline=B, w=1.6)
        tp.circle(x + 26 * s, y - 60 * s + b, 2 * s, fill=B)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(170, 210, 200))
        tp.rect(28, 326, 452, 360, fill=(180, 120, 80))
        ave(164, 292, 1.18, True)
        tp.arc(156, 170, 84, 180, 360, 5, B)
        for i in range(8):
            x = 72 + i * 24
            top = 170 - math.sqrt(max(0, 84 ** 2 - (x - 156) ** 2))
            tp.line([(x, top), (x, 308)], 3.4, (150, 100, 50))
        tp.rect(66, 302, 246, 320, fill=(214, 150, 80), outline=B, w=4, r=5)
        tp.circle(156, 90, 6, outline=B, w=4)
        s = math.sin(t * 2)
        P.figura(tp, 350, 350, 1.0, (190, 50, 60), pelo=(240, 236, 228), brazos=(80 + 10 * s, 24), codos=(30, 40), boca=0.9, falda=None, largo=True, pant=(240, 236, 228), borde=B)
        P.notas(tp, t, 236, 310, 190, 120, 4, (206, 80, 40), 1.0)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(180, 120, 80))
        tp.poly([(52, 96), (428, 104), (420, 348), (60, 344)], fill=(252, 242, 216), outline=B, w=5)
        for f_, (y0, nom, col) in enumerate(((140, "MOZART", (60, 70, 120)), (250, "EL PÁJARO", (206, 80, 40)))):
            tp.text(130, y0 - 22, nom, "arialblack", 17, col)
            for i in range(5):
                tp.line([(76, y0 + i * 12), (404, y0 + i * 12)], 2, (190, 170, 140))
            for i, a in enumerate((36, 36, 24, 30, 12, 18, 6, 0)):
                x = 104 + i * 38
                dif = f_ == 1 and i == 4
                yy = y0 + a - (6 if dif else 0) - (3 * abs(math.sin(t * 5)) if int(t * 4) % 8 == i else 0)
                c_ = (230, 40, 40) if dif else col
                tp.ellipse(x - 8, yy - 6, x + 8, yy + 6, fill=c_)
                tp.line([(x + 7, yy), (x + 7, yy - 32)], 3.4, c_)
                if dif:
                    tp.circle(x, yy - 10, 28 + 2 * math.sin(t * 6), outline=(230, 40, 40), w=4)
                    tp.text(x - 19, yy, "#", "arialblack", 19, c_)
        tp.text(290, 324, "«¡QUÉ LINDO FUE!»", "arialblack", 18, (60, 70, 120))
    else:
        tp.rect(28, 82, 452, 360, fill=(150, 170, 200))
        tp.rect(28, 290, 452, 360, fill=(120, 160, 100))
        s = math.sin(t * 1.6)
        for i, x in enumerate((74, 132)):
            P.monigote(tp, x, 344, 0.86, (60, 56, 80), pelo=(200, 190, 180) if i else (120, 80, 50), brazos=(20, 20), boca=-0.7, borde=B)
        ma = P.figura(tp, 226, 350, 1.0, (60, 60, 84), pelo=(240, 236, 228), brazos=(24, 40), codos=(40, 60), boca=0.3, falda=None, largo=True, pant=(240, 236, 228), borde=B)
        P.rollo(tp, 252, 190, 330, 262, ("PARA MI", "PAJARITO"), B, size=12)
        tp.poly(P.suave([(340, 352), (346, 326), (380, 314), (414, 326), (424, 352), (380, 358)]), fill=(140, 100, 70), outline=B, w=4)
        tp.line([(382, 322), (382, 262)], 9, B)
        tp.line([(362, 282), (402, 282)], 9, B)
        tp.line([(382, 320), (382, 264)], 4, (220, 180, 120))
        tp.line([(364, 282), (400, 282)], 4, (220, 180, 120))
        for i in range(3):
            x = 352 + i * 30
            for j in range(5):
                tp.circle(x + 6 * math.cos(j * 1.257), 338 + 6 * math.sin(j * 1.257), 5, fill=((255, 220, 120), (250, 170, 190), WHITE)[i])
            tp.circle(x, 338, 3.6, fill=(230, 120, 60))
        P.nota(tp, 392 + 12 * s, 180 - 14 * abs(s), 1.1, (250, 246, 230))
""",size=74,sfx="chime",tit="El pájaro que cantaba un concierto de Mozart 🐦🎼",alts=("Mozart anotó lo que silbaba su mascota","Le hizo hasta un funeral con poema"),
 desc="El 27 de mayo de 1784 Mozart compró un estornino en Viena y anotó en su libro de gastos la melodía que silbaba: casi igual al final de su Concierto para piano 17, con un par de cambios. Al lado escribió «¡Fue hermoso!». Vivió con él tres años y, cuando murió, le hizo un entierro con poema.",q="¿Tu mascota canta?",tags="#mozart #musicaclasica #mascotas #pajaros #curiosidadesdeguitarra",tt={"a":"cuaderno","f":"funeral"})

v(587,"Beethoven nunca dijo Claro de luna","violeta","lofi",
 "¡Beethoven nunca la llamó Claro de luna! En la tapa puso otra cosa: sonata, casi una fantasía. Se la dedicó a una alumna, y listo. ¿Y la luna? Un crítico, Ludwig Rellstab, escribió que esa música le hacía acordar a la luz de la luna, y el apodo le quedó para siempre. ¿Vos qué nombre le pondrías?",
 ["CLARO DE LUNA","NO SE LLAMA","ASÍ"],"tapa","luna","¡¿EN SERIO?!",
 [(None,90),("y la luna",125),("apodo",102)],[(None,"señala"),("luna","susto"),("tapa","explica"),("critico","explica"),("apodo","festeja"),("Vos que","señala")],
 [("tapa","critico","SONATA, CASI UNA","FANTASÍA"),("critico","apodo","RELLSTAB PENSÓ","EN LA LUNA"),("apodo","Vos que","EL APODO GANÓ:","CLARO DE LUNA")],
 ("Vos que","¿Qué nombre","le pondrías?"),"der","fundido","notas","""
    k = P.fase(t, TT, ("c", "a"), 2.3)
    B = (20, 12, 36)
    P.tit(tp, w, ("EL TÍTULO ORIGINAL", "«ME RECUERDA A LA LUNA»", "Y QUEDÓ ASÍ")[k], AC, m=36 if k != 1 else 31)
    s = math.sin(t * 2)
    if k == 1:
        tp.rect(34, 82, 446, 360, fill=(36, 40, 96))
        for i in range(22):
            x, y = 44 + (i * 83) % 392, 92 + (i * 47) % 120
            tp.circle(x, y, 1.8 + 1.2 * abs(math.sin(t * 2 + i)), fill=(220, 224, 255))
        tp.circle(330, 156, 56 + 2 * s, fill=(66, 70, 130))
        tp.circle(330, 156, 44, fill=(255, 246, 214))
        for x, y, r in ((316, 144, 8), (344, 162, 10), (326, 176, 6)):
            tp.circle(x, y, r, fill=(236, 222, 186))
        tp.rect(34, 262, 446, 360, fill=(40, 60, 130))
        for i in range(7):
            a = 46 - i * 5 + 8 * math.sin(t * 2.4 + i)
            tp.line([(330 - a, 272 + i * 13), (330 + a, 272 + i * 13)], 5, (255, 240, 190))
        P.figura(tp, 124, 352, 1.0, (90, 60, 80), pelo=(90, 60, 40), brazos=(30, 116 + 6 * s), codos=(40, 10), boca=0.5, falda=None, largo=False, pant=(60, 50, 70), borde=B)
        P.notas(tp, t * 0.6, 196, 280, 120, 230, 3, (200, 180, 255), 0.9)
    else:
        tp.rect(34, 82, 446, 360, fill=(86, 60, 110))
        P.figura(tp, 116, 352, 1.04, (50, 50, 74), pelo=(190, 186, 184), brazos=(30, 86 + 6 * s), codos=(40, 20), boca=(-0.8 if k == 2 else 0.2), falda=None, largo=False, pant=(60, 56, 80), borde=B)
        z = P.giro(312, 222, 1, 3 + s)
        tp.poly([z(-112, -122), z(112, -122), z(112, 122), z(-112, 122)], fill=(250, 240, 214), outline=B, w=5)
        tp.poly([z(-100, -110), z(100, -110), z(100, 110), z(-100, 110)], outline=(170, 130, 80), w=3)
        tp.text(*z(0, -80), "SONATA", "arialblack", 34, (90, 50, 120))
        tp.text(*z(0, -42), "CASI UNA", "arialblack", 23, (90, 50, 120))
        tp.text(*z(0, -10), "FANTASÍA", "arialblack", 31, (90, 50, 120))
        tp.line([z(-60, 22), z(60, 22)], 3, (170, 130, 80))
        tp.text(*z(0, 44), "L. VAN BEETHOVEN", "arialblack", 15, B)
        tp.text(*z(0, 72), "OP. 27, N.º 2", "arialblack", 14, (150, 110, 70))
        if k == 2:
            q = P.paso(t, TT, "a") if TT else min(1, (t % 2.3) / 0.35)
            if q > 0.05:
                e = 1 + 0.7 * (1 - q)
                g = P.giro(312, 236, e, -11)
                tp.poly([g(-112, -34), g(112, -34), g(112, 34), g(-112, 34)], fill=(255, 236, 150), outline=B, w=5)
                tp.text(*g(14, 0), "CLARO DE LUNA", "arialblack", 21 * e, B)
                tp.circle(*g(-92, 0), 13 * e, fill=(250, 250, 236), outline=B, w=3)
""",size=70,sfx="magia",tit="Beethoven nunca la llamó Claro de luna 🌙🎹",alts=("El apodo que le ganó al título original","En la tapa decía otra cosa"),
 desc="La Sonata para piano n.º 14 de Beethoven se publicó como «Sonata quasi una fantasia». El apodo Claro de luna viene de un comentario del crítico y poeta Ludwig Rellstab, que la comparó con la luz de la luna. Beethoven se la dedicó a su alumna Giulietta Guicciardi.",q="¿Vos qué nombre le pondrías?",tags="#beethoven #clarodeluna #piano #musicaclasica #curiosidadesdeguitarra",tt={"c":"critico","a":"apodo"})

v(588,"La sinfonía del martillo gigante","rojo","epica",
 "¡En esta sinfonía hay que pegar con un martillo gigante! Es la Sexta de Mahler. Pidió un golpe seco, como un hachazo, y no había instrumento para eso. Por eso muchas orquestas construyen el suyo: un martillo enorme de madera, y una caja para reventarla. En el borrador había cinco golpes; al final dejó dos. ¿Te animás a pegarle?",
 ["LA SINFONÍA","DEL MARTILLO","GIGANTE"],"Mahler","gigante","¡¡PUM!!",
 [(None,91),("construyen",80),("borrador",107)],[(None,"señala"),("gigante","susto"),("Mahler","explica"),("construyen","explica"),("dejo dos","festeja"),("Te animas","señala")],
 [("Mahler","construyen","SEXTA SINFONÍA,","MAHLER, 1906"),("construyen","borrador","UN MARTILLO Y UNA","CAJA DE MADERA"),("borrador","Te animas","DE 5 GOLPES","QUEDARON 2")],
 ("Te animas","¿Te animás","a pegarle?"),"izq","persiana","luces","""
    k = P.fase(t, TT, ("c", "b"), 2.3)
    B = (52, 24, 30)
    P.tit(tp, w, ("¿YA? ¿YA?", "¡PUM!", "¿CUÁNTOS GOLPES?")[k], AC, m=44)
    if k == 2:
        for f_, (nom, n) in enumerate((("BORRADOR", 5), ("ESTRENO", 3), ("AL FINAL", 2))):
            y = 122 + f_ * 88
            tp.rect(46, y - 38, 442, y + 38, fill=((255, 236, 216), (255, 222, 196), (255, 206, 176))[f_], outline=B, w=4, r=10)
            tp.text(62, y, nom, "arialblack", 21, B, anchor="lm")
            for i in range(n):
                x = 250 + i * 40
                an = -24 + (16 * abs(math.sin(t * 4 + i)) if f_ == 2 else 0)
                z = P.giro(x, y + 26, 0.56, an)
                tp.line([z(0, 0), z(0, -70)], 7, B)
                tp.line([z(0, 0), z(0, -70)], 3.4, (220, 170, 110))
                tp.poly([z(-27, -92), z(27, -92), z(27, -62), z(-27, -62)], fill=(200, 60, 56) if f_ == 2 else (190, 130, 80), outline=B, w=3)
    else:
        tp.rect(44, 82, 446, 360, fill=(120, 50, 60) if k == 0 else (255, 214, 120))
        if k == 0:
            for i in range(6):
                x = 70 + i * 70
                tp.rect(x - 16, 82, x + 16, 300, fill=(136, 60, 70))
        else:
            P.rayos(tp, 300, 262, 60, 88 + 8 * abs(math.sin(t * 9)), 16, (250, 120, 70), t, 9)
        tp.rect(44, 318, 446, 360, fill=(170, 116, 76), outline=B, w=4)
        u = (t * 0.8) % 1
        g = -30 + 5 * math.sin(t * 3) if k == 0 else (-30 + 100 * min(1, (t % 1.4) / 0.2) if t % 1.4 < 1.0 else 70 - 100 * ((t % 1.4) - 1.0) / 0.4)
        tp.rect(262, 262, 422, 322, fill=(206, 150, 96), outline=B, w=5, r=4)
        for x in (300, 342, 384):
            tp.line([(x, 264), (x, 320)], 3, B)
        P.figura(tp, 178, 340, 1.0, (40, 40, 56), pelo=(120, 78, 48), brazos=(-150 if g < 0 else -64, 120 if g < 0 else 84), codos=(-20, 14), boca=0.9 if k else -0.1, falda=None, largo=False, pant=(50, 48, 66), borde=B)
        z = P.giro(230, 188 if g < 0 else 222, 1, g + (-34 if k == 0 else 14))
        tp.line([z(0, 34), z(0, -90)], 19, B)
        tp.line([z(0, 34), z(0, -90)], 11, (224, 178, 118))
        tp.poly([z(-48, -142), z(48, -142), z(48, -84), z(-48, -84)], fill=(196, 134, 80), outline=B, w=5)
        for d in (-30, 30):
            tp.line([z(d, -140), z(d, -86)], 4, (150, 96, 56))
        if k == 1 and t % 1.4 < 0.7:
            for i in range(7):
                a = -2.9 + i * 0.44
                r = 70 + 60 * (t % 1.4)
                tp.poly([(338 + r * math.cos(a), 252 + r * 0.8 * math.sin(a)), (350 + r * math.cos(a), 244 + r * 0.8 * math.sin(a)), (346 + r * math.cos(a), 258 + r * 0.8 * math.sin(a))], fill=(206, 150, 96), outline=B, w=2.4)
""",size=74,sfx="boom",tit="Esta sinfonía se toca con un MARTILLO gigante 🔨🎼",alts=("El instrumento que tuvieron que inventar","¡PUM! El golpe más esperado de la orquesta"),
 desc="La Sexta Sinfonía de Mahler (1906) pide golpes de martillo «como un hachazo», secos y sin sonido metálico. Como ese instrumento no existía, muchas orquestas construyen su propio martillo y su caja. En los borradores hubo hasta cinco golpes, en el estreno tres, y Mahler dejó dos.",q="¿Te animás a pegarle?",tags="#mahler #orquesta #percusion #musicaclasica #curiosidadesdeguitarra",tt={"c":"construyen","b":"borrador"})

v(589,"El cuento donde cada animal es un instrumento","lima","folk",
 "¡En este cuento, cada animal es un instrumento! Lo escribió Prokófiev en mil novecientos treinta y seis, en unas dos semanas, para enseñarles la orquesta a los chicos. El pajarito es la flauta; el pato, un oboe; el gato, un clarinete, y el lobo, ¡tres cornos! Es Pedro y el lobo. ¿Vos qué personaje serías?",
 ["CADA ANIMAL","ES UN","INSTRUMENTO"],"Prokofiev","instrumento","¡QUÉ IDEA!",
 [(None,107),("pajarito",85),("lobo",101)],[(None,"señala"),("instrumento","susto"),("Prokofiev","explica"),("pajarito","explica"),("tres cornos","festeja"),("personaje","señala")],
 [("Prokofiev","pajarito","PROKÓFIEV, 1936:","PARA LOS CHICOS"),("pajarito","Es Pedro","CADA UNO CON","SU SONIDO"),("Es Pedro","personaje","PEDRO","Y EL LOBO")],
 ("personaje","¿Qué personaje","serías vos?"),"der","circulo","hojas","""
    B = (18, 30, 16)
    if TT:
        n = sum(t > TT[c] - 0.15 for c in "abcd")
    else:
        n = int(t * 1.0) % 5
    P.tit(tp, w, ("¿QUIÉN ES QUIÉN?", "PAJARITO: FLAUTA", "PATO: OBOE", "GATO: CLARINETE", "LOBO: 3 CORNOS")[n], AC, m=40)
    for i in range(4):
        x, y = 138 + 204 * (i % 2), 152 + 142 * (i // 2)
        ya, es = i < n, i == n - 1
        dy = -4 * abs(math.sin(t * 6)) if es else 0
        tp.rect(x - 98, y - 66, x + 98, y + 66, fill=((120, 200, 240), (250, 214, 110), (250, 170, 120), (170, 160, 220))[i] if ya else ((74, 108, 118), (116, 110, 70), (120, 92, 74), (92, 90, 114))[i], outline=AC if es else B, w=6 if es else 4, r=14)
        cx, cy = x - 44, y + 6 + dy
        if i == 0:
            tp.poly([(cx - 24, cy + 4), (cx - 48, cy + 14), (cx - 44, cy - 2)], fill=(230, 80, 70), outline=B, w=3)
            tp.circle(cx, cy, 28, fill=(240, 96, 80), outline=B, w=4)
            tp.circle(cx + 6, cy + 9, 15, fill=(255, 206, 180))
            tp.poly([(cx + 25, cy - 8), (cx + 45, cy - 2), (cx + 25, cy + 5)], fill=(255, 200, 70), outline=B, w=3)
            tp.circle(cx + 11, cy - 9, 4, fill=B)
            wy = 10 * math.sin(t * 12)
            tp.poly([(cx - 12, cy - 4), (cx - 30, cy - 20 - wy), (cx + 2, cy + 8)], fill=(200, 60, 56), outline=B, w=3)
        elif i == 1:
            tp.ellipse(cx - 40, cy - 2, cx + 24, cy + 38, fill=(255, 250, 240), outline=B, w=4)
            tp.circle(cx + 14, cy - 16, 20, fill=(255, 250, 240), outline=B, w=4)
            tp.poly([(cx + 30, cy - 20), (cx + 50, cy - 14), (cx + 30, cy - 6)], fill=(255, 150, 50), outline=B, w=3)
            tp.circle(cx + 18, cy - 21, 3.6, fill=B)
            tp.arc(cx - 10, cy + 14, 14, 200, 360, 4, B)
        elif i == 2:
            for d in (-1, 1):
                tp.poly([(cx + d * 8, cy - 26), (cx + d * 28, cy - 46), (cx + d * 32, cy - 14)], fill=(230, 130, 60), outline=B, w=3.4)
            tp.circle(cx, cy, 34, fill=(240, 146, 74), outline=B, w=4)
            for d in (-1, 1):
                tp.ellipse(cx + d * 13 - 6, cy - 14, cx + d * 13 + 6, cy + 2, fill=(210, 240, 120), outline=B, w=2.4)
                tp.line([(cx + d * 13, cy - 12), (cx + d * 13, cy)], 3, B)
                for e in (-5, 5):
                    tp.line([(cx + d * 14, cy + 10 + e * 0.4), (cx + d * 42, cy + 8 + e * 1.6)], 2.4, B)
            tp.poly([(cx - 5, cy + 5), (cx + 5, cy + 5), (cx, cy + 11)], fill=(220, 80, 90), outline=B, w=2)
        else:
            for d in (-1, 1):
                tp.poly([(cx + d * 10, cy - 24), (cx + d * 26, cy - 52), (cx + d * 34, cy - 16)], fill=(110, 114, 136), outline=B, w=3.4)
            tp.poly([(cx - 36, cy - 12), (cx - 18, cy - 30), (cx + 18, cy - 30), (cx + 36, cy - 12), (cx + 24, cy + 14), (cx + 11, cy + 38), (cx - 11, cy + 38), (cx - 24, cy + 14)], fill=(130, 134, 158), outline=B, w=4)
            for d in (-1, 1):
                tp.poly([(cx + d * 6, cy - 6), (cx + d * 22, cy - 14), (cx + d * 18, cy - 2)], fill=(255, 226, 90), outline=B, w=2.4)
            tp.circle(cx, cy + 20, 7, fill=B)
            for d in (-1, 1):
                tp.poly([(cx + d * 3, cy + 31), (cx + d * 10, cy + 31), (cx + d * 6, cy + 40)], fill=WHITE, outline=B, w=1.6)
        ix, iy = x + 44, y + dy
        if not ya:
            tp.text(ix + 4, iy, "?", "arialblack", 58 + 6 * math.sin(t * 5 + i), AC)
            continue
        if i == 3:
            for j, (a, b_) in enumerate(((-18, -26), (22, -20), (2, 24))):
                tp.circle(ix + a, iy + b_, 15, outline=B, w=10)
                tp.circle(ix + a, iy + b_, 15, outline=(255, 206, 80), w=5)
                tp.poly([(ix + a + 8, iy + b_ + 8), (ix + a + 28, iy + b_ + 14), (ix + a + 14, iy + b_ + 27)], fill=(255, 206, 80), outline=B, w=3)
        else:
            z = P.giro(ix, iy, 1, 30)
            largo_, col, ab = ((48, (226, 232, 244), 6), (46, (90, 60, 50), 11), (46, (50, 50, 66), 15))[i]
            tp.line([z(0, -largo_), z(0, largo_)], 15, B)
            tp.line([z(0, -largo_), z(0, largo_)], 9, col)
            if i:
                tp.poly([z(-6, largo_ - 6), z(6, largo_ - 6), z(ab, largo_ + 12), z(-ab, largo_ + 12)], fill=col, outline=B, w=3)
            for j in range(5):
                tp.circle(*z(0, -22 + j * 14), 3.4, fill=(120, 130, 150) if i == 0 else (226, 230, 240))
""",size=74,sfx="magia",tit="En este cuento, cada animal es un instrumento 🐺🎺",alts=("El lobo son tres cornos… ¿y el pato?","Escrito en unas dos semanas, para los chicos"),
 desc="Serguéi Prokófiev escribió Pedro y el lobo en 1936, en apenas un par de semanas, para que los chicos reconocieran los instrumentos de la orquesta: el pajarito es la flauta; el pato, el oboe; el gato, el clarinete; el abuelo, el fagot; el lobo, tres cornos, y Pedro, las cuerdas.",q="¿Qué personaje serías vos?",tags="#pedroyellobo #prokofiev #orquesta #musicaparachicos #curiosidadesdeguitarra",tt={"a":"pajarito","b":"pato","c":"gato","d":"tres cornos"})

v(590,"El canon olvidado más famoso","turquesa","vals",
 "¡Lo escuchaste en mil casamientos, y estuvo olvidado más de dos siglos! El canon de Pachelbel es del siglo diecisiete, y casi nadie lo conocía. Hasta que en mil novecientos sesenta y ocho una orquesta francesa lo grabó bien lento… ¡y explotó! En guitarra es: Re, La, Si menor, Fa sostenido menor, Sol, Re, Sol, La. ¿Lo sacás?",
 ["OLVIDADO MÁS","DE DOS SIGLOS","¡Y MIRÁ HOY!"],"Pachelbel","siglos","¡¿DOS SIGLOS?!",
 [(None,81),("orquesta",87),("guitarra",90)],[(None,"señala"),("siglos","susto"),("Pachelbel","explica"),("orquesta","explica"),("exploto","festeja"),("Lo sacas","señala")],
 [("Pachelbel","orquesta","CANON DE","PACHELBEL"),("orquesta","guitarra","GRABADO EN 1968,","BIEN LENTO"),("guitarra","Lo sacas","RE LA SIm FA#m","SOL RE SOL LA")],
 ("Lo sacas","¿Lo sacás","en guitarra?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("o", "g"), 2.3)
    B = (24, 50, 56)
    P.tit(tp, w, ("OLVIDADÍSIMO", "1968: ¡BIEN LENTO!", "8 ACORDES EN VUELTA")[k], AC, m=44)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(120, 92, 84))
        for i in range(5):
            tp.line([(44, 110 + i * 50), (446, 110 + i * 50)], 4, (106, 80, 74))
        tp.poly([(120, 214), (360, 214), (380, 168), (340, 140), (140, 140), (100, 168)], fill=(150, 90, 54), outline=B, w=5)
        for x in (160, 320):
            tp.line([(x, 142), (x, 212)], 9, (214, 160, 80))
        z = P.giro(238, 204, 1, -7 + 2 * math.sin(t * 1.6))
        tp.poly([z(-70, -34), z(70, -34), z(70, 60), z(-70, 60)], fill=(252, 240, 206), outline=B, w=4)
        tp.text(*z(0, -16), "CANON EN RE", "arialblack", 17, (150, 60, 50))
        for i in range(3):
            tp.line([z(-58, 4 + i * 9), z(58, 4 + i * 9)], 2, (170, 140, 100))
        for i in range(5):
            tp.circle(*z(-44 + i * 22, 4 + (i * 9) % 20), 5, fill=B)
        tp.rect(112, 230, 368, 338, fill=(170, 104, 62), outline=B, w=5, r=5)
        for x in (160, 320):
            tp.rect(x - 9, 230, x + 9, 338, fill=(214, 160, 80), outline=B, w=3)
        tp.rect(222, 238, 258, 272, fill=(230, 190, 90), outline=B, w=4, r=5)
        for i in range(5):
            tp.line([(446, 82), (446 - 86 * math.cos(i * 0.39), 82 + 86 * math.sin(i * 0.39))], 2.4, (220, 214, 206))
        for r in (30, 54, 78):
            tp.arc(446, 82, r, 90, 180, 2.4, (220, 214, 206))
        ay = 190 + 16 * math.sin(t * 1.3)
        tp.line([(400, 118), (400, ay)], 2, (230, 226, 216))
        for d in (-1, 1):
            for j in range(3):
                tp.line([(400, ay), (400 + d * 17, ay - 9 + j * 9)], 3, B)
        tp.circle(400, ay, 9, fill=(70, 60, 80), outline=B, w=2.4)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(250, 214, 150))
        P.disco(tp, 200, 224, 106, (40, 40, 56), t, vueltas=0.16)
        tp.line([(392, 110), (372, 214), (300, 262)], 15, B)
        tp.line([(392, 110), (372, 214), (300, 262)], 8, (210, 216, 226))
        tp.circle(392, 112, 18, fill=(180, 186, 200), outline=B, w=4)
        tp.poly([(306, 250), (288, 262), (298, 280), (316, 266)], fill=(220, 80, 70), outline=B, w=4)
        P.notas(tp, t * 0.45, 330, 430, 250, 346, 3, (190, 70, 80), 1.0)
    else:
        ac = ("RE", "LA", "SI m", "FA# m", "SOL", "RE", "SOL", "LA")
        a = int((t - (TT["g"] + 0.8 if TT else 0)) * 1.7) % 8
        for i, c_ in enumerate(ac):
            x, y = 96 + 98 * (i % 4), 150 + 122 * (i // 4)
            es = i == a
            e = 5 if es else 0
            tp.rect(x - 44 - e, y - 46 - e, x + 44 + e, y + 46 + e, fill=(255, 214, 90) if es else (224, 244, 242), outline=B, w=5 if es else 4, r=12)
            tp.text(x, y - 8, c_, "arialblack", 29 if len(c_) < 4 else 23 if len(c_) == 4 else 21, B)
            tp.text(x, y + 26, str(i + 1), "arialblack", 15, (90, 130, 134))
        tp.text(243, 342, "…Y VUELTA A EMPEZAR", "arialblack", 18, (30, 110, 116))
""",size=62,sfx="chime",tit="Olvidado más de dos siglos… ¡y hoy suena en todos los casamientos! 💍🎻",alts=("El Canon de Pachelbel, con sus 8 acordes","La grabación lenta que lo hizo famoso"),
 desc="El Canon en Re de Johann Pachelbel (siglo XVII) estuvo casi olvidado hasta el siglo XX: la grabación lenta de Jean-François Paillard, de 1968, lo volvió popular. En guitarra: Re, La, Si menor, Fa sostenido menor, Sol, Re, Sol y La, y vuelta a empezar.",q="¿Lo sacás en guitarra?",tags="#pachelbel #canon #acordes #casamiento #curiosidadesdeguitarra",tt={"o":"sesenta y ocho","g":"guitarra"})

v(591,"Las canciones escondidas en la abadía","azul","epica",
 "¡Estas canciones pasaron más de quinientos años guardadas en una abadía! Las escribieron estudiantes vagabundos de la Edad Media: hablan de vino, de amor y de la mala suerte. Las encontraron en mil ochocientos tres, y en el treinta y seis Carl Orff les puso música nueva. ¡Es el Oh Fortuna de las películas! ¿Lo reconocés?",
 ["500 AÑOS","ESCONDIDAS EN","UNA ABADÍA"],"escribieron","guardadas","¡500 AÑOS!",
 [(None,157),("Carl Orff",91),("peliculas",104)],[(None,"señala"),("guardadas","susto"),("escribieron","explica"),("Carl Orff","explica"),("peliculas","festeja"),("Lo reconoces","señala")],
 [("escribieron","encontraron","ESTUDIANTES","VAGABUNDOS"),("encontraron","fortuna","CARL ORFF, 1936:","CARMINA BURANA"),("fortuna","Lo reconoces","EL ¡OH FORTUNA!","DE LAS PELÍCULAS")],
 ("Lo reconoces","¿Lo","reconocés?"),"der","fundido","luces","""
    k = P.fase(t, TT, ("s", "f"), 2.3)
    B = (26, 34, 60)
    P.tit(tp, w, ("¡SALUD, MUCHACHOS!", "LA RUEDA DE LA SUERTE", "¡OH FORTUNAAA!")[k], AC, m=38)
    s = math.sin(t * 3)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(110, 78, 70))
        for i in range(4):
            tp.line([(28, 128 + i * 52), (452, 128 + i * 52)], 3, (94, 66, 60))
        tp.circle(240, 128, 34, fill=(255, 210, 110), outline=B, w=5)
        tp.line([(240, 94), (240, 162)], 5, B)
        tp.line([(206, 128), (274, 128)], 5, B)
        for i, x in enumerate((96, 222, 348)):
            q = math.sin(t * 3 + i * 1.3)
            ma = P.figura(tp, x, 366, 0.92, ((130, 90, 60), (90, 110, 80), (110, 84, 120))[i], pelo=((90, 60, 40), (200, 150, 80), (60, 44, 40))[i], brazos=(30, 128 + 10 * q), codos=(50, 12), boca=0.9, falda="larga", largo=False, faja=(214, 180, 110), barba=((90, 60, 40), None, (60, 44, 40))[i], borde=B)
            hx, hy = ma[1]
            tp.rect(hx - 11, hy - 26, hx + 13, hy + 6, fill=(220, 224, 234), outline=B, w=3.4, r=4)
            tp.arc(hx + 14, hy - 10, 9, 270, 90, 4, B)
            for d in (-7, 2, 10):
                tp.circle(hx + d, hy - 28 - 2 * abs(q), 6, fill=WHITE, outline=B, w=2)
        tp.rect(40, 308, 440, 330, fill=(176, 116, 70), outline=B, w=5, r=4)
        for x in (70, 410):
            tp.line([(x, 330), (x, 360)], 12, B)
        z = P.giro(240, 300, 1, -3)
        tp.poly([z(-52, -20), z(52, -20), z(52, 12), z(-52, 12)], fill=(250, 236, 200), outline=B, w=3.4)
        for i in range(3):
            tp.line([z(-42, -12 + i * 8), z(42 - 14 * (i % 2), -12 + i * 8)], 2.4, (150, 60, 50))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(244, 226, 180))
        tp.rect(38, 92, 442, 350, outline=(190, 60, 50), w=4)
        a0 = t * 0.5
        tp.circle(240, 222, 92, outline=B, w=17)
        tp.circle(240, 222, 92, outline=(214, 160, 70), w=9)
        for i in range(8):
            a = a0 + i * math.pi / 4
            tp.line([(240, 222), (240 + 90 * math.cos(a), 222 + 90 * math.sin(a))], 9, B)
            tp.line([(240, 222), (240 + 90 * math.cos(a), 222 + 90 * math.sin(a))], 4, (214, 160, 70))
        tp.circle(240, 222, 17, fill=(190, 60, 50), outline=B, w=4)
        for i in range(4):
            a = a0 * 1.0 + i * math.pi / 2 + 0.39
            x, y = 240 + 100 * math.cos(a), 222 + 100 * math.sin(a)
            arr = -math.sin(a)
            tp.poly([(x - 16, y + 30), (x + 16, y + 30), (x + 11, y + 6), (x - 11, y + 6)], fill=((70, 110, 170), (170, 70, 70), (90, 140, 90), (150, 110, 60))[i], outline=B, w=3)
            tp.circle(x, y - 6, 15, fill=(244, 206, 170), outline=B, w=3)
            for d in (-5, 5):
                tp.circle(x + d, y - 8, 2, fill=B)
            if arr > 0:
                tp.arc(x, y - 4, 6, 10, 170, 2.6, B)
            else:
                tp.arc(x, y + 3, 6, 190, 350, 2.6, B)
            if arr > 0.3:
                tp.poly([(x - 13, y - 18), (x - 15, y - 33), (x - 6, y - 25), (x, y - 35), (x + 6, y - 25), (x + 15, y - 33), (x + 13, y - 18)], fill=(255, 214, 80), outline=B, w=2.6)
    else:
        tp.rect(28, 82, 452, 360, fill=(120, 34, 44))
        P.rayos(tp, 240, 214, 78, 124 + 8 * s, 20, (170, 56, 54), t, 13)
        for f_ in range(2):
            for i in range(6 - f_):
                x, y = 70 + f_ * 34 + i * 68, 296 + f_ * 58
                P.monigote(tp, x, y, 0.84, (40, 40, 60) if (i + f_) % 2 else (230, 226, 236), pelo=((60, 40, 30), (190, 130, 60), (110, 70, 50))[(i + f_) % 3], brazos=(20, 20), boca=0.7 + 0.3 * math.sin(t * 7 + i), borde=B)
        z = P.giro(240, 128, 1 + 0.04 * s, -3)
        tp.poly([z(-134, -32), z(134, -32), z(134, 32), z(-134, 32)], fill=(255, 226, 120), outline=B, w=5)
        tp.text(*z(0, 0), "¡OH FORTUNA!", "arialblack", 28, B)
""",size=74,sfx="boom",tit="Estuvieron más de 500 años guardadas en una abadía 📜🎶",alts=("El ¡Oh Fortuna! nació como canción de estudiantes","De la taberna medieval a las películas"),
 desc="Carmina Burana es un manuscrito medieval con canciones y poemas de goliardos (clérigos y estudiantes vagabundos) sobre el vino, el amor y la suerte. Apareció en 1803 en la abadía de Benediktbeuern, en Baviera. Carl Orff eligió 24 y les puso música en 1936: ahí está el famoso ¡Oh Fortuna!",q="¿Lo reconocés?",tags="#carminaburana #ohfortuna #carlorff #edadmedia #curiosidadesdeguitarra",tt={"s":"mala suerte","f":"fortuna"})

v(592,"El estreno con gato incluido","naranja","vals",
 "¡Este estreno fue un desastre, y encima se metió un gato! Rossini había escrito El barbero de Sevilla en unas tres semanas. Esa noche el público silbaba, un cantante tropezó y se golpeó la nariz, y el gato se paseó por el escenario. ¿Se rindió? ¡La segunda noche la ovacionaron! ¿Cuál fue tu peor papelón?",
 ["UN GATO","ARRUINÓ","EL ESTRENO"],"Rossini","gato","¡MIAU!",
 [(None,91),("Esa noche",98),("segunda noche",91)],[(None,"señala"),("gato","susto"),("Rossini","explica"),("tropezo","explica"),("ovacionaron","festeja"),("tu peor","señala")],
 [("Rossini","Esa noche","EL BARBERO DE","SEVILLA, 1816"),("Esa noche","Se rindio","SILBIDOS, CAÍDAS","¡Y UN GATO!"),("Se rindio","tu peor","2ª NOCHE:","¡OVACIÓN!")],
 ("tu peor","¿Tu peor","papelón?"),"izq","circulo","notas","""
    k = P.fase(t, TT, ("n", "o"), 2.3)
    B = (58, 30, 22)
    P.tit(tp, w, ("FÍGARO, FÍGARO…", "¡BUUU! ¡MIAU!", "¡BRAVO! ¡BRAVO!")[k], AC, m=46)
    s = math.sin(t * 3)
    tp.rect(28, 82, 452, 360, fill=(150, 200, 214) if k != 1 else (120, 150, 170))
    tp.rect(196, 130, 284, 316, fill=(250, 226, 180), outline=B, w=4)
    for i in range(4):
        y = 140 + i * 40
        tp.line([(196, y + 22), (284, y)], 9, (214, 60, 56) if i % 2 else (60, 90, 170))
    for d in (-1, 1):
        tp.poly([(240 + d * 212, 82), (240 + d * 128, 82), (240 + d * 156, 220), (240 + d * 178, 320), (240 + d * 212, 320)], fill=(190, 50, 60), outline=B, w=4)
        for j in (1, 2):
            tp.line([(240 + d * (212 - j * 26), 86), (240 + d * (212 - j * 12), 316)], 3, (150, 36, 48))
    tp.rect(28, 314, 452, 360, fill=(206, 146, 96), outline=B, w=4)
    if k == 1:
        c = 1 - abs((t * 0.5) % 2 - 1)
        z = P.giro(168, 296, 1, 76)
        P.figura(tp, 184, 330, 0.94, (70, 120, 170), pelo=(90, 54, 36), brazos=(98, 96 + 14 * s), codos=(20, 24), boca=-0.9, falda=None, largo=False, pant=(240, 226, 200), borde=B, gira=-4)
        tp.circle(184, 330 - 168 * 0.94, 9 + 1.5 * abs(s), fill=(240, 70, 60), outline=B, w=2.6)
        for i in range(3):
            a = t * 3 + i * 2.1
            tp.text(184 + 44 * math.cos(a), 116 + 12 * math.sin(a), "*", "arialblack", 32, (255, 224, 90))
        x = 420 - 172 * ((t * 0.32) % 1)
        y = 330
        p = t * 9
        for j, dx in enumerate((-24, -14, 14, 24)):
            tp.line([(x + dx, y - 18), (x + dx + 6 * math.sin(p + j * 1.6), y + 4)], 9, B)
        tp.line(P.suave([(x + 30, y - 30), (x + 50, y - 40), (x + 48 + 5 * s, y - 66), (x + 60, y - 74)])[:-6], 9, B)
        tp.ellipse(x - 36, y - 42, x + 36, y - 10, fill=(60, 56, 74), outline=B, w=4)
        tp.circle(x - 38, y - 44, 20, fill=(60, 56, 74), outline=B, w=4)
        for d in (-1, 1):
            tp.poly([(x - 38 + d * 5, y - 60), (x - 38 + d * 17, y - 76), (x - 38 + d * 19, y - 52)], fill=(60, 56, 74), outline=B, w=3)
            tp.ellipse(x - 38 + d * 8 - 4, y - 51, x - 38 + d * 8 + 4, y - 41, fill=(190, 240, 120))
            tp.line([(x - 38 + d * 8, y - 50), (x - 38 + d * 8, y - 42)], 2, B)
        for i in range(3):
            u = (t * 0.7 + i / 3) % 1
            tp.text(330 + 34 * i - 20 * u, 176 - 50 * u, "BUU", "arialblack", 17 + 10 * u, (190, 40, 46))
    else:
        P.figura(tp, 240, 336, 1.06, (200, 60, 60), pelo=(90, 54, 36), brazos=(96 + 10 * s, 96 - 10 * s) if k == 2 else (34, 116 + 10 * s), codos=(24, 24) if k == 2 else (60, 10), boca=0.9 if k == 2 or s > -0.3 else 0.4, falda=None, largo=False, pant=(250, 240, 220), faja=(255, 214, 90), borde=B, sombrero=None)
        if k == 0:
            P.notas(tp, t, 300, 380, 120, 210, 4, (255, 246, 220), 0.9)
        else:
            for i in range(7):
                u = (t * 0.55 + i / 7) % 1
                x, y = 60 + i * 60, 112 + 210 * u
                for j in range(5):
                    tp.circle(x + 7 * math.cos(j * 1.257 + t), y + 7 * math.sin(j * 1.257 + t), 6, fill=((255, 120, 130), (255, 220, 110), WHITE)[i % 3])
                tp.circle(x, y, 4.4, fill=(240, 150, 50))
            for i in range(8):
                x = 57 + i * 52
                q = 5 + 9 * abs(math.sin(t * 7 + i))
                for d in (-1, 1):
                    tp.line([(x + d * 15, 350), (x + d * q, 312)], 11, B)
                    tp.line([(x + d * 15, 350), (x + d * q, 312)], 6, ((90, 110, 170), (180, 80, 90), (90, 150, 110))[i % 3])
                    tp.circle(x + d * q, 309, 6, fill=((244, 206, 170), (200, 150, 110))[i % 2], outline=B, w=2.4)
                tp.circle(x, 341, 16, fill=((70, 46, 36), (200, 150, 80), (40, 30, 34), (150, 90, 50))[i % 4], outline=B, w=3)
""",size=78,sfx="boom",tit="El peor estreno de la ópera… ¡con gato incluido! 🐈🎭",alts=("Silbidos, una nariz golpeada y un gato en escena","De papelón a clásico en una noche"),
 desc="Rossini escribió El barbero de Sevilla en unas tres semanas. El estreno (Roma, 20 de febrero de 1816) fue un desastre: abucheos, un cantante que se cayó y se lastimó la nariz, y un gato que se metió en escena. La segunda función fue un éxito, y hoy es una de las óperas más queridas.",q="¿Cuál fue tu peor papelón?",tags="#rossini #elbarberodesevilla #opera #figaro #curiosidadesdeguitarra",tt={"n":"silbaba","o":"ovacionaron"})

v(593,"El himno de la hinchada salió del teatro","rojo","pop",
 "¡El himno de esta hinchada salió de una obra de teatro! You'll Never Walk Alone es de Carousel, un musical de mil novecientos cuarenta y cinco. Una banda de Liverpool, Gerry and the Pacemakers, lo grabó en el sesenta y tres, y fue número uno. La cancha lo empezó a cantar… ¡y no paró más! ¿Qué canta tu hinchada?",
 ["EL HIMNO DE","LA HINCHADA","SALIÓ DEL TEATRO"],"Carousel","teatro","¿¡TEATRO!?",
 [(None,103),("Carousel",91),("la cancha",103)],[(None,"señala"),("teatro","susto"),("Carousel","explica"),("grabo","explica"),("no paro mas","festeja"),("tu hinchada","señala")],
 [("Carousel","grabo","CAROUSEL, 1945:","UN MUSICAL"),("grabo","la cancha","N.º 1 EN 1963,","EN LIVERPOOL"),("la cancha","tu hinchada","TODO ANFIELD","CANTANDO")],
 ("tu hinchada","¿Qué canta","tu hinchada?"),"der","barrido","luces","""
    k = P.fase(t, TT, ("g", "c"), 2.3)
    B = (60, 20, 26)
    P.tit(tp, w, ("PRIMERO, EL MUSICAL", "DESPUÉS, EL DISCO", "¡Y LA TRIBUNA!")[k], AC, m=46)
    s = math.sin(t * 2)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(70, 60, 120))
        for i in range(14):
            tp.circle(60 + (i * 89) % 374, 94 + (i * 37) % 90, 2.6, fill=(255, 240, 190))
        tp.rect(96, 316, 394, 342, fill=(230, 90, 100), outline=B, w=5, r=6)
        tp.rect(120, 340, 370, 356, fill=(255, 214, 110), outline=B, w=4)
        tp.poly([(245, 96), (396, 170), (94, 170)], fill=(230, 70, 84), outline=B, w=5)
        for i in range(3):
            tp.poly([(245, 98), (124 + i * 100, 168), (166 + i * 100, 168)], fill=(255, 236, 200))
        for i in range(11):
            tp.circle(100 + i * 29, 172, 8, fill=(255, 236, 140) if (i + int(t * 5)) % 2 else (255, 150, 90), outline=B, w=2.4)
        for i in range(3):
            u = (i / 3 + t * 0.16) % 1
            x = 130 + 230 * u
            y = 256 + 15 * math.sin(t * 3 + i * 2)
            tp.line([(x, 180), (x, 316)], 8, B)
            tp.line([(x, 180), (x, 316)], 4, (255, 226, 130))
            c = ((250, 246, 240), (200, 140, 90), (150, 160, 190))[i]
            for dx in (-22, -10, 12, 24):
                tp.line([(x + dx, y + 8), (x + dx + (8 if dx > 0 else -8), y + 34)], 9, B)
                tp.line([(x + dx, y + 8), (x + dx + (8 if dx > 0 else -8), y + 33)], 5, c)
            tp.ellipse(x - 32, y - 14, x + 32, y + 16, fill=c, outline=B, w=4)
            tp.poly([(x + 18, y - 6), (x + 34, y - 38), (x + 58, y - 28), (x + 54, y - 18), (x + 40, y - 18), (x + 32, y + 6)], fill=c, outline=B, w=4)
            tp.circle(x + 43, y - 28, 2.6, fill=B)
            tp.rect(x - 14, y - 20, x + 14, y - 8, fill=(230, 70, 84), outline=B, w=3, r=4)
            tp.line([(x - 32, y - 2), (x - 46, y + 14 + 3 * s)], 7, B)
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(255, 196, 120))
        P.rayos(tp, 176, 222, 104, 126, 20, (255, 224, 170), t, 9)
        P.disco(tp, 176, 222, 92, (200, 50, 60), t, vueltas=0.7)
        tp.text(372, 164, "N.º", "arialblack", 40, B)
        z = P.giro(372, 238, 1 + 0.05 * s, -6)
        tp.text(*z(0, 0), "1", "arialblack", 128, (200, 40, 50))
        tp.text(372, 330, "1963", "arialblack", 30, B)
    else:
        tp.rect(44, 82, 446, 360, fill=(60, 110, 80))
        for f_ in range(4):
            for i in range(9 - f_ % 2):
                x, y = 68 + (f_ % 2) * 22 + i * 44, 176 + f_ * 58
                P.monigote(tp, x, y + 2 * math.sin(t * 3 + i * 0.7), 0.6, (210, 40, 50) if (i + f_) % 3 else (250, 246, 240), pelo=((60, 40, 30), (200, 150, 80), (110, 70, 50))[(i + f_) % 3], brazos=(150, 150), boca=0.8, borde=B)
        for f_, y in enumerate((196, 282)):
            pts, ab = [], []
            for i in range(21):
                x = 44 + 402 * i / 20
                o = 7 * math.sin(t * 3 + i * 0.6 + f_)
                pts.append((x, y - 23 + o))
                ab.append((x, y + 21 + o))
            tp.poly(pts + ab[::-1], fill=(200, 30, 44) if f_ == 0 else (250, 246, 240), outline=B, w=4)
            txt = "NUNCA CAMINARÁS" if f_ == 0 else "SOLO"
            for j, ch in enumerate(txt):
                x = 245 + (j - (len(txt) - 1) / 2) * (24.5 if f_ == 0 else 44)
                tp.text(x, y + 7 * math.sin(t * 3 + (x - 44) / 402 * 12 + f_), ch, "arialblack", 26 if f_ == 0 else 34, WHITE if f_ == 0 else (200, 30, 44))
""",size=62,sfx="boom",tit="El himno de la hinchada salió… ¡de un musical! ⚽🎭",alts=("De Broadway a la tribuna de Anfield","Nunca caminarás solo: la historia"),
 desc="You'll Never Walk Alone es de Rodgers y Hammerstein, para el musical Carousel (1945). La versión de Gerry and the Pacemakers, banda de Liverpool, llegó al número uno en 1963, y la hinchada del Liverpool FC la adoptó como himno. Quiere decir «Nunca caminarás solo».",q="¿Qué canta tu hinchada?",tags="#youllneverwalkalone #liverpool #futbol #musicales #curiosidadesdeguitarra",tt={"g":"Gerry","c":"la cancha"})

v(594,"El Spotify de los barrios","lacre","milonga",
 "¡Este fue el Spotify de los barrios! Es un organito: una caja con manivela, y adentro, un cilindro lleno de púas. Cada púa abre un tubo, y suena una nota. ¿Querías otras canciones? ¡Había que cambiarle el cilindro! Así se paseó el tango por las calles de Buenos Aires, cuando casi nadie tenía música en casa. ¿Viste uno alguna vez?",
 ["EL SPOTIFY","DE LOS","BARRIOS"],"organito","barrios","¿¡SPOTIFY!?",
 [(None,98),("cilindro",80),("tango",115)],[(None,"señala"),("barrios","susto"),("organito","explica"),("Cada pua","explica"),("tango","festeja"),("Viste uno","señala")],
 [("organito","Querias","EL ORGANITO:","PÚAS Y MANIVELA"),("Querias","se paseo","OTROS TEMAS:","OTRO CILINDRO"),("se paseo","Viste uno","EL TANGO SALIÓ","A LA CALLE")],
 ("Viste uno","¿Viste uno","alguna vez?"),"der","persiana","notas","""
    k = P.fase(t, TT, ("c", "p"), 2.3)
    B = (64, 38, 24)
    P.tit(tp, w, ("DALE A LA MANIVELA", "CADA PÚA, UNA NOTA", "PASABA EL TANGO")[k], AC, m=42)
    s = math.sin(t * 2)
    if k == 1:
        tp.rect(40, 82, 440, 360, fill=(250, 226, 176))
        tp.rect(70, 226, 410, 330, fill=(200, 134, 80), outline=B, w=5, r=12)
        for i in range(1, 8):
            tp.line([(70 + i * 42.5, 230), (70 + i * 42.5, 326)], 2, (170, 106, 60))
        g = (t * 26) % 24
        son = set()
        for i in range(8):
            x = 91 + i * 42.5
            for j in range(-1, 5):
                if (i * 5 + (j - int(t * 26 // 24)) * 3) % 7 < 2:
                    y = 226 + j * 24 + g
                    if 232 < y < 324:
                        tp.circle(x, y, 6, fill=(255, 230, 150), outline=B, w=2.6)
                    if 224 < y < 246:
                        son.add(i)
        tp.line([(410, 278), (430, 278)], 12, B)
        for i in range(8):
            x = 91 + i * 42.5
            h = 74 - i * 5
            on = i in son
            tp.rect(x - 13, 196 - h, x + 13, 196, fill=(255, 206, 90) if on else (214, 180, 130), outline=B, w=4, r=4)
            tp.rect(x - 7, 178, x + 7, 186, fill=B)
            tp.line([(x, 200), (x, 222 - (8 if on else 0))], 5, B)
            if on:
                P.nota(tp, x - 4, max(128, 196 - h - 4), 0.62, (190, 60, 50))
    else:
        tp.rect(40, 82, 440, 360, fill=(246, 206, 150) if k == 0 else (90, 100, 150))
        for i, c in enumerate(((214, 100, 80), (90, 150, 170), (230, 180, 90))):
            x = 40 + i * 134
            tp.rect(x, 116 + 14 * (i % 2), x + 133, 322, fill=c if k == 0 else tuple(int(v_ * 0.6) for v_ in c), outline=B, w=3)
            for d in (24, 80):
                tp.rect(x + d, 140 + 14 * (i % 2), x + d + 30, 186 + 14 * (i % 2), fill=(255, 236, 170) if k else (240, 244, 250), outline=B, w=3)
        tp.rect(40, 318, 440, 360, fill=(170, 160, 160) if k == 0 else (110, 106, 124))
        ma = P.figura(tp, 118, 350, 1.0, (70, 90, 120), pelo=(210, 206, 200), brazos=(24, 62 + 14 * math.sin(t * 5)), codos=(20, 34), boca=0.8, falda=None, largo=False, pant=(80, 70, 80), sombrero=(60, 50, 60), borde=B)
        tp.line([(208, 262), (184, 262)], 9, B)
        a = t * 5
        hx, hy = 184 + 2 * math.cos(a), 262 + 24 * math.sin(a)
        tp.line([(184, 262), (hx, hy)], 9, B)
        tp.circle(hx - 6, hy, 9, fill=(200, 60, 50), outline=B, w=3)
        tp.rect(208, 214, 330, 306, fill=(176, 70, 54), outline=B, w=5, r=6)
        tp.rect(220, 226, 318, 268, fill=(250, 226, 170), outline=B, w=3)
        for i in range(6):
            tp.rect(226 + i * 15, 230 + (i % 3) * 4, 236 + i * 15, 264, fill=(214, 160, 70), outline=B, w=2)
        tp.text(269, 288, "TANGO", "arialblack", 17, (255, 230, 150))
        for x in (232, 308):
            tp.line([(x, 306), (x, 330)], 8, B)
            tp.circle(x, 338, 16, fill=(230, 190, 110), outline=B, w=5)
        P.notas(tp, t * 0.7, 226, 312, 128, 198, 4, (190, 50, 50) if k == 0 else (255, 226, 130), 0.9)
        if k == 2:
            for j, (x, ro, pe) in enumerate(((362, (40, 40, 56), (40, 30, 30)), (408, (200, 50, 60), (70, 40, 30)))):
                P.monigote(tp, x + 3 * s, 350, 1.0, ro, pelo=pe, brazos=(70, 24) if j else (24, 70), boca=0.4, borde=B)
        else:
            for j, x in enumerate((366, 412)):
                P.monigote(tp, x, 350 - 4 * abs(math.sin(t * 5 + j)), 0.8, ((240, 180, 70), (90, 150, 110))[j], pelo=((70, 44, 34), (190, 130, 70))[j], brazos=(120, 120), boca=0.9, borde=B)
""",size=80,sfx="chime",tit="El Spotify de los barrios 🎶🏘️",alts=("Púas, una manivela y toda la cuadra escuchando","Cambiar de canción era cambiar el cilindro"),
 desc="El organito es un órgano de tubos portátil: al girar la manivela da vueltas un cilindro con púas, y cada púa abre el paso del aire de una nota. Para tener otras melodías había que cambiar el cilindro. En Buenos Aires ayudó a llevar el tango de barrio en barrio.",q="¿Viste uno alguna vez?",tags="#organito #tango #buenosaires #historia #curiosidadesdeguitarra",tt={"c":"cilindro","p":"se paseo"})

v(595,"Lo repitió 26 veces por falta de letra","oro","blues",
 "¡Repitió lo mismo veintiséis veces porque no tenía letra! Bill Withers trabajaba en una fábrica de piezas para aviones. En Ain't No Sunshine cantó I know, I know, de relleno, hasta escribir algo mejor. Pero en el estudio los músicos le dijeron: ¡dejalo así! Y quedó como la parte más famosa. ¿Vos los contaste?",
 ["26 VECES","PORQUE NO TENÍA","LETRA"],"Withers","letra","¡I KNOW!",
 [(None,87),("fabrica",109),("estudio",87)],[(None,"señala"),("letra","susto"),("Withers","explica"),("relleno","explica"),("dejalo asi","festeja"),("Vos los","señala")],
 [("Withers","relleno","BILL WITHERS,","OBRERO EN 1971"),("relleno","dejalo asi","I KNOW, I KNOW…","ERA RELLENO"),("dejalo asi","Vos los","¡NO LE CAMBIES","NADA!")],
 ("Vos los","¿Los contaste","alguna vez?"),"izq","fundido","luces","""
    k = P.fase(t, TT, ("r", "d"), 2.3)
    B = (34, 24, 10)
    s = math.sin(t * 2)
    if k == 1:
        n = min(26, 1 + int((t - TT["r"] + 0.2) * 9)) if TT else 1 + int((t % 2.3) * 11)
        P.tit(tp, w, "I KNOW × %d" % min(26, n), AC, m=44)
        tp.rect(34, 82, 446, 360, fill=(250, 238, 206), outline=B, w=4)
        tp.text(240, 104, "ACÁ VA LA LETRA (DESPUÉS)", "arialblack", 16, (190, 60, 40))
        for i in range(26):
            x, y = 80 + (i % 6) * 64, 142 + (i // 6) * 44
            if i < n:
                e = 1.25 if i == n - 1 and n < 26 else 1
                tp.text(x, y, "I know", "arialblack", 15 * e, (70, 50, 120) if i % 2 else B)
            else:
                tp.line([(x - 24, y + 8), (x + 24, y + 8)], 2.4, (200, 180, 140))
        return
    P.tit(tp, w, ("DE DÍA, LA FÁBRICA", "", "¡DEJALO ASÍ!")[k], AC, m=42)
    tp.rect(34, 82, 446, 360, fill=(110, 130, 150) if k == 0 else (110, 60, 50))
    if k == 0:
        for i in range(5):
            tp.line([(34 + i * 103, 82), (34 + i * 103, 322)], 5, (96, 114, 134))
        tp.poly([(232, 170), (400, 146), (438, 176), (438, 214), (400, 234), (232, 216), (200, 194)], fill=(230, 236, 244), outline=B, w=5)
        tp.poly([(300, 192), (356, 192), (300, 262), (262, 262)], fill=(180, 190, 206), outline=B, w=4)
        tp.poly([(222, 178), (196, 128), (232, 128), (262, 168)], fill=(220, 90, 60), outline=B, w=4)
        for i in range(4):
            tp.circle(310 + i * 26, 178 - i * 3, 8, fill=(110, 160, 210), outline=B, w=2.6)
        tp.rect(34, 320, 446, 360, fill=(84, 90, 104))
        ma = P.figura(tp, 122, 350, 1.04, (60, 100, 160), pelo=(30, 24, 24), piel=(124, 80, 56), brazos=(24, 104 + 12 * math.sin(t * 6)), codos=(20, 14), boca=0.3, falda=None, largo=False, pant=(60, 100, 160), sombrero=(240, 190, 60), borde=B)
        hx, hy = ma[1]
        z = P.giro(hx, hy, 1, 50 + 12 * math.sin(t * 6))
        tp.line([z(0, 12), z(0, -40)], 13, B)
        tp.line([z(0, 12), z(0, -40)], 7, (200, 206, 218))
        tp.arc(*z(0, -50), 12, 300, 240, 7, B)
        P.notas(tp, t * 0.6, 160, 200, 110, 170, 2, (255, 226, 130), 0.8)
    else:
        for i in range(9):
            for j in range(3):
                tp.poly([(56 + i * 46, 96 + j * 44), (78 + i * 46, 96 + j * 44), (67 + i * 46, 116 + j * 44)], fill=(130, 74, 60))
        tp.rect(34, 320, 446, 360, fill=(150, 96, 62))
        P.figura(tp, 136, 352, 1.04, (230, 190, 110), pelo=(30, 24, 24), piel=(124, 80, 56), guita="acustica", boca=0.8, falda=None, largo=False, pant=(80, 70, 90), borde=B)
        tp.line([(196, 352), (196, 196)], 7, B)
        tp.line([(196, 198), (176, 186)], 8, B)
        tp.circle(172, 184, 11, fill=(70, 70, 84), outline=B, w=3)
        for j, x in enumerate((304, 356, 410)):
            P.monigote(tp, x, 352, 0.98, ((80, 120, 110), (150, 80, 110), (90, 100, 160))[j], pelo=(30, 24, 26), piel=((124, 80, 56), (240, 200, 166), (150, 100, 70))[j], brazos=(24, 150) if j != 1 else (150, 150), boca=0.9, borde=B)
        z = P.giro(346, 148, 1 + 0.03 * s, -4)
        tp.poly([z(-92, -34), z(92, -34), z(92, 30), z(20, 30), z(0, 52), z(-14, 30), z(-92, 30)], fill=(255, 246, 220), outline=B, w=4)
        tp.text(*z(0, -2), "¡NO TOQUES NADA!", "arialblack", 14.5, (190, 50, 40))
""",size=66,sfx="chime",tit="Repitió lo mismo 26 veces… ¡porque no tenía letra! 🎤",alts=("El relleno que se volvió la mejor parte","De la fábrica de aviones al Grammy"),
 desc="Bill Withers trabajaba en una fábrica de piezas de avión cuando grabó Ain't No Sunshine (1971). Los 26 «I know» eran un relleno hasta escribir más letra, pero Booker T. Jones y los otros músicos le dijeron que lo dejara así. Ganó el Grammy a mejor canción de rhythm and blues.",q="¿Los contaste alguna vez?",tags="#billwithers #aintnosunshine #soul #musica #curiosidadesdeguitarra",tt={"r":"relleno","d":"dejalo asi"})
