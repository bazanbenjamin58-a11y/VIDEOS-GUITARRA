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
        P.notas(tp, t * 0.5, 60, 420, 92, 140, 4, (255, 226, 150), 0.8)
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
        P.notas(tp, t * 0.7, 50, 180, 100, 200, 4, (255, 236, 170), 1.0)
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
        P.notas(tp, t, 60, 300, 100, 180, 5, (190, 60, 50), 0.9)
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
        P.notas(tp, t, 236, 310, 100, 190, 4, (206, 80, 40), 1.0)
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
