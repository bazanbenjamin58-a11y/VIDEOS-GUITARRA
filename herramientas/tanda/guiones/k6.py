v(552,"El brazo que Les Paul pidió dejar doblado","azul","rock",
 "¡Este guitarrista pidió que le dejaran el brazo doblado para siempre! En mil novecientos cuarenta y ocho, Les Paul chocó en una ruta helada, y se destrozó el codo. No iba a moverlo nunca más. Entonces pidió que se lo fijaran en el ángulo justo para sostener la guitarra. ¿Vos qué harías?",
 ["PIDIÓ QUE LE","DEJARAN EL BRAZO","DOBLADO"],"cuarenta","doblado","¡¿DOBLADO?!",
 [(None,111),("cuarenta",101),("Entonces",87)],[(None,"señala"),("doblado","susto"),("cuarenta","explica"),("codo","explica"),("Entonces","festeja"),("Vos que","señala")],
 [("cuarenta","No iba","LES PAUL CHOCÓ","EN UNA RUTA HELADA"),("No iba","Entonces","EL CODO, ROTO:","SIN MOVIMIENTO"),("Entonces","Vos que","¡FIJO, PERO PARA","TOCAR LA GUITARRA!")],
 ("Vos que","¿Y vos qué","harías?"),"der","barrido","luces","""
    B = (18, 32, 60)
    f = P.fase(t, TT, ("x", "x"), 2.4) and 1
    P.tit(tp, w, "¡ASÍ, DOCTOR!" if f else "¿EN QUÉ ÁNGULO?", AC, m=42)
    tp.rect(28, 82, 452, 360, fill=(20, 42, 78))
    for i in range(1, 9):
        tp.line([(28 + i * 47, 84), (28 + i * 47, 358)], 1.5, (32, 60, 104))
    for i in range(1, 6):
        tp.line([(30, 82 + i * 46), (450, 82 + i * 46)], 1.5, (32, 60, 104))
    q = min(1, max(0, (t - TT["x"]) / 0.6)) if TT else f
    a = math.radians((-13 + 31 * math.sin(t * 2.2)) * (1 - q) - 26 * q)
    hx, hy, cx, cy = 104, 122, 172, 262
    mx, my = cx + 168 * math.cos(a), cy + 168 * math.sin(a)
    if q > 0:
        z = P.giro(308, 238, 0.62 * q, 62)
        cu = P.suave([z(-34, -96), z(-78, -86), z(-92, -40), z(-66, 0), z(-96, 50), z(-92, 116), z(-40, 146), z(40, 146), z(92, 116), z(96, 50), z(66, 0), z(92, -40), z(78, -86), z(34, -96)])
        tp.poly(cu, fill=(30, 76, 128), outline=(110, 200, 255), w=4)
        tp.poly([z(-14, -92), z(14, -92), z(11, -240), z(-11, -240)], fill=(30, 76, 128), outline=(110, 200, 255), w=4)
        tp.circle(*z(0, 14), 26 * q, fill=(20, 42, 78), outline=(110, 200, 255), w=4)
        for i in range(4):
            tp.line([z(-7 + i * 4.6, 92), z(-6 + i * 4, -238)], 1.6, (170, 224, 255))
    for x0, y0, x1, y1, g in ((hx, hy, cx, cy, 66), (cx, cy, mx, my, 54)):
        tp.line([(x0, y0), (x1, y1)], g, (58, 98, 150))
        tp.circle(x0, y0, g / 2, fill=(58, 98, 150))
        tp.circle(x1, y1, g / 2, fill=(58, 98, 150))
    H = (226, 240, 252)
    nx, ny = -math.sin(a), math.cos(a)
    tp.line([(hx, hy), (cx, cy)], 21, H)
    tp.circle(hx - 7, hy - 4, 16, fill=H)
    tp.circle(hx + 9, hy - 4, 13, fill=H)
    for d in (-9, 9):
        tp.line([(cx + nx * d, cy + ny * d), (mx + nx * d * 0.9, my + ny * d * 0.9)], 11, H)
    for i in range(4):
        d = -18 + i * 12
        p0 = (mx + nx * d * 0.7, my + ny * d * 0.7)
        p1 = (p0[0] + 26 * math.cos(a) + nx * d * 0.2, p0[1] + 26 * math.sin(a) + ny * d * 0.2)
        p2 = (p1[0] + 20 * math.cos(a + 0.5 * q), p1[1] + 20 * math.sin(a + 0.5 * q))
        tp.line([p0, p1], 9, H)
        tp.line([p1, p2], 7, H)
        tp.circle(*p1, 5.5, fill=(150, 186, 220))
    tp.circle(cx, cy, 19, fill=H, outline=(150, 186, 220), w=3)
    if q < 1:
        for i in range(3):
            an = 0.6 + i * 1.9
            tp.line([(cx + 5 * math.cos(an), cy + 5 * math.sin(an)), (cx + 13 * math.cos(an + 0.5), cy + 13 * math.sin(an + 0.5)), (cx + 21 * math.cos(an), cy + 21 * math.sin(an))], 4, (232, 70, 66))
        P.rayos(tp, cx, cy, 30, 44, 9, (255, 110, 96), t, 5)
        tp.text(392, 128, "?", "arialblack", 62 + 6 * math.sin(t * 5), (255, 214, 90))
    else:
        for i in (0, 1):
            tp.circle(cx + (8 if i else -8), cy + (7 if i else -7), 4.5, fill=(255, 214, 90), outline=B, w=2)
        a0 = math.degrees(math.atan2(hy - cy, hx - cx))
        tp.arc(cx, cy, 62, a0, math.degrees(a), 5, (255, 214, 90))
        tp.rect(196, 130, 296, 176, fill=(255, 214, 90), outline=B, w=4, r=12)
        tp.text(246, 153, "≈ 90°", "arialblack", 26, B)
        P.notas(tp, t, 330, 430, 190, 111, 3, (255, 214, 90), 0.8)
    tp.text(74, 342, "LES PAUL", "arialblack", 15, (150, 190, 230))
    tp.text(414, 342, "1948", "arialblack", 15, (150, 190, 230))
""",size=62,sfx="boom",tit="Pidió que le dejaran el brazo doblado para siempre 🦾🎸",alts=("El choque que casi deja a Les Paul sin guitarra","«Fíjelo así, doctor»: la decisión de Les Paul"),
 desc="En enero de 1948, Les Paul chocó en la Ruta 66 helada, en Oklahoma, y se destrozó el codo derecho. Como no iba a recuperar el movimiento, pidió que se lo fijaran casi en ángulo recto, para poder abrazar la guitarra. Tardó cerca de un año y medio en recuperarse.",q="¿Vos qué hubieras pedido?",tags="#lespaul #guitarraelectrica #guitarra #historiadelrock #curiosidadesdeguitarra",tt={"x":"angulo"})

v(553,"El nene que encontró a Bach en una tienda","lacre","vals",
 "¡La obra más famosa para cello estaba juntando polvo en una tienda! A los trece años, Pau Casals revolvía partituras usadas en Barcelona, y encontró las suites de Bach. Casi nadie las tocaba enteras. Las practicó doce años antes de animarse a tocarlas en público. ¡Hoy las toca todo el mundo! ¿Qué tesoro encontraste vos?",
 ["ESTA MÚSICA","JUNTABA POLVO","EN UNA TIENDA"],"trece","polvo","¡QUÉ TESORO!",
 [(None,107),("Barcelona",98),("practico",87)],[(None,"señala"),("polvo","susto"),("trece","explica"),("suites","festeja"),("practico","explica"),("tesoro","señala")],
 [("trece","Casi nadie","PAU CASALS, 13 AÑOS,","BARCELONA, 1890"),("Casi nadie","Hoy las","DOCE AÑOS","PRACTICÁNDOLAS"),("Hoy las","Que tesoro","LAS SUITES","PARA CELLO DE BACH")],
 ("Que tesoro","¿Qué tesoro","encontraste vos?"),"izq","fundido","notas","""
    k = P.fase(t, TT, ("s", "p"), 2.2)
    B = (62, 32, 20)
    P.tit(tp, w, ("PARTITURAS USADAS", "¡ERAN DE BACH!", "DOCE AÑOS DESPUÉS")[k], AC, m=36)
    if k < 2:
        tp.rect(40, 82, 440, 356, fill=(150, 98, 62))
        for r in range(2):
            y = 158 + r * 74
            for i in range(17):
                h = 38 + (i * 23 + r * 11) % 24
                x = 46 + i * 23.4
                tp.rect(x, y - h, x + 18, y, fill=((206, 160, 100), (180, 80, 60), (110, 130, 110), (226, 200, 150), (120, 90, 120))[(i * 3 + r) % 5], outline=B, w=2)
                tp.line([(x + 4, y - h + 9), (x + 14, y - h + 9)], 2.5, (250, 236, 200))
            tp.rect(40, y, 440, y + 11, fill=(108, 66, 40), outline=B, w=2)
        tp.rect(40, 316, 440, 356, fill=(108, 66, 40), outline=B, w=3)
        for i in range(12):
            u = (t * 0.09 + i / 12) % 1
            tp.circle(60 + (i * 83) % 370, 100 + 210 * u, 2.2, fill=(250, 232, 190))
        s = math.sin(t * 4)
        P.figura(tp, 126, 352, 0.92, (96, 110, 130), pelo=(70, 46, 34), brazos=(26, 60 + 6 * s) if k == 0 else (120, 120), codos=(-60, -50) if k == 0 else (30, 30), boca=0.2 if k == 0 else 0.9, falda=None, largo=False, pant=(110, 80, 60), borde=B)
        tp.poly(P.suave([(100, 172), (108, 158), (128, 153), (148, 158), (154, 172), (127, 168)]), fill=(120, 80, 54), outline=B, w=3)
        tp.poly([(212, 316), (430, 316), (418, 258), (224, 258)], fill=(214, 164, 104), outline=B, w=4)
        for i in range(6):
            x = 234 + i * 30
            tp.poly([(x, 262), (x + 26, 258), (x + 30, 238 - (i % 3) * 4), (x + 3, 242 - (i % 3) * 4)], fill=(250, 240, 214), outline=B, w=2)
        tp.text(321, 288, "USADAS", "arialblack", 23, B)
        if k == 1:
            u = smooth(min(1, (t - TT["s"]) / 0.6)) if TT else 1
            y = 236 - 54 * u + 3 * math.sin(t * 3)
            P.rayos(tp, 320, y - 8, 76, 100, 16, (255, 220, 120), t, 9)
            tp.rect(262, y - 72, 378, y + 58, fill=(255, 248, 226), outline=B, w=5)
            tp.text(320, y - 50, "J. S. BACH", "arialblack", 16.5, (180, 50, 36))
            for j in range(3):
                for i in range(5):
                    tp.line([(272, y - 28 + j * 27 + i * 3.6), (368, y - 28 + j * 27 + i * 3.6)], 1.1, (130, 100, 80))
                for i in range(6):
                    tp.circle(282 + i * 15, y - 14 + j * 27 - (i * 5 + j * 3) % 13, 3.2, fill=B)
    else:
        tp.rect(40, 82, 440, 356, fill=(120, 40, 40))
        for i in range(10):
            x = 40 + i * 40
            tp.poly([(x, 82), (x + 40, 82), (x + 34, 306), (x + 6, 306)], fill=(150, 52, 48) if i % 2 else (134, 46, 44))
        tp.rect(40, 306, 440, 356, fill=(170, 112, 64))
        tp.ellipse(120, 306, 360, 346, fill=(230, 180, 110))
        s = math.sin(t * 3.4)
        P.figura(tp, 236, 340, 1.12, (46, 44, 60), pelo=(70, 46, 34), brazos=(0, 0), falda=None, largo=False, pant=(38, 36, 50), boca=0.1, borde=B)
        z = P.giro(244, 274, 0.6, 5)
        tp.line([z(0, 98), z(2, 128)], 5, B)
        tp.poly(P.suave([z(-36, -70), z(-52, -40), z(-34, -6), z(-60, 40), z(-54, 88), z(0, 104), z(54, 88), z(60, 40), z(34, -6), z(52, -40), z(36, -70), z(0, -78)]), fill=(186, 98, 48), outline=B, w=5)
        tp.poly([z(-8, -74), z(8, -74), z(7, -176), z(-7, -176)], fill=(70, 44, 34), outline=B, w=3)
        tp.circle(*z(0, -184), 9, fill=(186, 98, 48), outline=B, w=3)
        for d in (-1, 1):
            tp.line([z(d * 22, 4), z(d * 25, 32)], 4, B)
        for i in range(4):
            tp.line([z(-6 + i * 4, 62), z(-4 + i * 2.6, -172)], 1.4, (250, 230, 190))
        bx = 52 * s
        tp.line([z(-86 + bx, 10), z(104 + bx, 22)], 7, B)
        tp.line([z(-86 + bx, 10), z(104 + bx, 22)], 3.5, (240, 214, 160))
        mx, my = z(98 + bx, 22)
        tp.line([(268, 206), (300 + 14 * s, 244), (mx, my)], 17, B)
        tp.line([(268, 206), (300 + 14 * s, 244), (mx, my)], 11, (46, 44, 60))
        tp.circle(mx, my, 9, fill=(238, 194, 158), outline=B, w=3)
        P.notas(tp, t, 70, 150, 110, 250, 3, (255, 224, 150), 1.0)
        P.notas(tp, t + 1.7, 340, 420, 200, 120, 3, (255, 224, 150), 1.0)
""",size=66,sfx="magia",tit="Encontró la música más famosa del cello en una tienda de usados 🎻",alts=("El nene de 13 años que rescató a Bach","Doce años practicando antes de mostrarla"),
 desc="En 1890, con 13 años, Pau Casals encontró las suites para cello de Bach en una tienda de partituras usadas de Barcelona. Casi todos las veían como ejercicios. Las estudió unos doce años antes de tocar una en público, y después las grabó completas.",q="¿Qué tesoro encontraste vos de casualidad?",tags="#bach #paucasals #cello #musicaclasica #curiosidadesdeguitarra",tt={"s":"suites","p":"practico"})

v(554,"El número uno sin un solo instrumento","verde","reggae",
 "¡Este número uno no tiene ni un solo instrumento! El bajo, la percusión, los silbidos, todo es la voz y el cuerpo de Bobby McFerrin, grabado muchas veces. En mil novecientos ochenta y ocho, Don't Worry, Be Happy le sacó el primer puesto a Guns N' Roses. ¿Te sale silbarla?",
 ["LLEGÓ AL Nº 1","SIN UN SOLO","INSTRUMENTO"],"El bajo","instrumento","¿¡NINGUNO!?",
 [(None,92),("McFerrin",87),("primer puesto",105)],[(None,"señala"),("instrumento","susto"),("El bajo","explica"),("McFerrin","explica"),("primer puesto","festeja"),("Te sale","señala")],
 [("El bajo","ochenta","TODO ES SU VOZ","Y SU CUERPO"),("ochenta","sacó","BOBBY McFERRIN,","AÑO 1988"),("sacó","Te sale","LE GANÓ A","GUNS N' ROSES")],
 ("Te sale","¿Te sale","silbarla?"),"izq","circulo","notas","""
    B = (20, 48, 40)
    k = P.fase(t, TT, ("y", "y"), 3.4) and 1
    P.tit(tp, w, "¡Nº 1 DEL RANKING!" if k else "TODO CON LA BOCA", AC, m=38)
    if not k:
        n = 1 + sum(t > TT[c] - 0.05 for c in ("b", "s", "d")) if TT else 4
        tp.rect(28, 82, 452, 360, fill=(226, 246, 226))
        cols = ((250, 176, 90), (110, 190, 230), (240, 130, 140), (150, 200, 100))
        for i, nm in enumerate(("BAJO", "PERCUSIÓN", "SILBIDO", "CORO")):
            x0, y0 = 36 + (i % 2) * 208, 90 + (i // 2) * 135
            on = i < n
            tp.rect(x0, y0, x0 + 200, y0 + 127, fill=cols[i] if on else (206, 224, 208), outline=B, w=4, r=12)
            tp.rect(x0 + 10, y0 + 96, x0 + 190, y0 + 119, fill=WHITE if on else (226, 238, 228), r=8)
            tp.text(x0 + 100, y0 + 107, nm if on else "…", "arialblack", 17, B)
            if on:
                m = abs(math.sin(t * (4, 8, 5, 3.4)[i] + i))
                cx, cy = x0 + 74, y0 + 50 + (3 * m if i == 0 else 0)
                tp.circle(cx, cy, 37, fill=(112, 72, 50), outline=B, w=4)
                for j in range(9):
                    an = math.pi + j * math.pi / 8
                    tp.circle(cx + 35 * math.cos(an), cy - 4 + 34 * math.sin(an), 10, fill=(38, 28, 28))
                for d in (-1, 1):
                    tp.circle(cx + d * 13, cy - 4, 4, fill=WHITE)
                    tp.circle(cx + d * 13, cy - 4, 2.6, fill=B)
                if i == 2:
                    tp.circle(cx, cy + 17, 5, fill=(60, 20, 24), outline=(170, 90, 80), w=3)
                    P.notas(tp, t, x0 + 118, x0 + 188, y0 + 12, y0 + 84, 3, B, 0.75)
                else:
                    tp.ellipse(cx - 12, cy + 16 - 9 * m, cx + 12, cy + 16 + 9 * m + 2, fill=(70, 20, 26), outline=B, w=2.5)
                    for j in range(5):
                        h = 8 + 34 * abs(math.sin(t * (3.4, 9, 5, 4)[i] + j * 1.1))
                        tp.rect(x0 + 124 + j * 13, y0 + 50 - h / 2, x0 + 132 + j * 13, y0 + 50 + h / 2, fill=B, r=3)
    else:
        tp.rect(28, 82, 452, 360, fill=(255, 236, 170))
        P.rayos(tp, 155, 196, 70, 104, 16, (255, 206, 90), t * 0.4, 12)
        u = smooth(min(1, (t - TT["y"]) / 0.7)) if TT else 1
        for x, y, col, nm in ((76, 176 + 0, (240, 196, 70), "1"), (246, 232, (196, 206, 214), "2")):
            tp.rect(x, y + 46, x + 158, 360, fill=col, outline=B, w=5)
            tp.text(x + 79, y + 92, nm, "arialblack", 58, B)
        b = 5 * abs(math.sin(t * 5))
        x, y = 325 - 170 * u, 232 - 56 * u + 46 - 60 * math.sin(math.pi * u) - b * (u >= 1)
        P.figura(tp, x, y, 0.72, (250, 246, 236), pelo=(38, 28, 28), piel=(112, 72, 50), brazos=(140, 140) if u >= 1 else (40, 40), boca=0.7, falda=None, largo=False, pant=(60, 110, 160), borde=B)
        x2, y2 = 155 + 170 * u, 222 + 56 * u
        P.pua(tp, x2, y2 - 40, 1.0 if False else 0.9, (206, 62, 58), B, 8 * math.sin(t * 6))
        tp.text(x2, y2 - 46, "ROCK", "arialblack", 15, WHITE)
        tp.rect(236, 92, 444, 156, fill=WHITE, outline=B, w=4, r=12)
        tp.text(340, 112, "INSTRUMENTOS", "arialblack", 18, B)
        tp.text(340, 138, "USADOS: 0", "arialblack", 21, (200, 60, 40))
""",size=68,sfx="magia",tit="El número uno que no usó ni un instrumento 🎤😄",alts=("Todo lo que escuchás es una sola persona","Le ganó a Guns N' Roses con la boca"),
 desc="Don't Worry, Be Happy, de Bobby McFerrin, fue en septiembre de 1988 el primer tema a capela en llegar al número uno del ranking de Estados Unidos. Desplazó a Sweet Child o' Mine, y todos los sonidos son de su voz y su cuerpo, grabados en varias pistas.",q="¿Te sale silbarla?",tags="#bobbymcferrin #acapela #musica #dontworrybehappy #curiosidadesdeguitarra",tt={"b":"percusion","s":"silbidos","d":"cuerpo","y":"primer puesto"})

v(555,"La estrella que no sabía que era famosa","oro","folk",
 "¡Era una estrella en otro país, y nadie le había avisado! Sixto Rodríguez grabó dos discos que no vendieron nada, y se fue a trabajar de albañil a Detroit. Mientras tanto, en Sudáfrica era más famoso que Elvis. Lo descubrió una de sus hijas, por internet. ¡Y viajó a llenar estadios! ¿Vos creés en las segundas oportunidades?",
 ["ERA UNA ESTRELLA","Y NADIE LE","HABÍA AVISADO"],"Sixto","avisado","¿¡YO, FAMOSO!?",
 [(None,134),("Mientras",125),("viajo",103)],[(None,"señala"),("avisado","susto"),("Sixto","explica"),("Mientras","explica"),("viajo","festeja"),("creés","señala")],
 [("Sixto","Mientras","SIXTO RODRÍGUEZ,","ALBAÑIL EN DETROIT"),("Mientras","viajo","EN SUDÁFRICA ERA","MÁS QUE ELVIS"),("viajo","Vos crees","1998: GIRA CON","ENTRADAS AGOTADAS")],
 ("Vos crees","¿Creés en las 2as","oportunidades?"),"der","persiana","luces","""
    k = P.fase(t, TT, ("m", "h"), 2.2)
    if TT and t > TT["v"] - 0.1:
        k = 3
    k = k if k < 2 or TT else (2 if int(t / 1.1) % 2 else 3)
    B = (24, 22, 30)
    P.tit(tp, w, ("EN DETROIT…", "EN SUDÁFRICA…", "¡PAPÁ, SOS FAMOSO!", "¡Y TOCÓ DE NUEVO!")[k], AC, m=38)
    if k == 0:
        tp.rect(34, 82, 446, 360, fill=(96, 116, 140))
        for x, h in ((44, 90), (110, 130), (186, 70), (262, 116), (340, 88), (396, 124)):
            tp.rect(x, 290 - h, min(446, x + 56), 300, fill=(74, 90, 112))
            for i in range(int(h / 24)):
                for j in range(2):
                    tp.rect(x + 9 + j * 22, 298 - h + i * 22, x + 21 + j * 22, 308 - h + i * 22, fill=(230, 200, 120) if (i + j + x) % 3 else (60, 74, 94))
        tp.rect(34, 300, 446, 360, fill=(140, 122, 104))
        n = 5 + int(t * 1.1) % 7
        for i in range(n + 8):
            f_, c_ = i // 6, i % 6
            x0 = 226 + c_ * 34 + (17 if f_ % 2 else 0)
            tp.rect(x0, 322 - f_ * 21, min(440, x0 + 32), 341 - f_ * 21, fill=((196, 92, 66), (180, 80, 58))[(i * 3 + f_) % 2], outline=(230, 220, 206), w=2)
        s = math.sin(t * 5)
        P.figura(tp, 148, 346, 1.06, (232, 150, 60), pelo=(26, 22, 24), piel=(176, 122, 86), brazos=(24, 70 + 14 * s), codos=(-20, 24), falda=None, largo=True, pant=(66, 86, 120), lentes=True, borde=B)
        tp.poly(P.suave([(114, 142), (118, 122), (148, 110), (178, 122), (182, 142), (148, 137)]), fill=(250, 214, 70), outline=B, w=4)
        tp.line([(108, 143), (190, 143)], 6, B)
        tp.poly([(204, 262 - 10 * s), (240, 254 - 10 * s), (232, 276 - 10 * s)], fill=(206, 212, 220), outline=B, w=3)
        tp.rect(300, 96, 434, 142, fill=(250, 240, 214), outline=B, w=4, r=8)
        tp.text(367, 110, "DISCOS VENDIDOS", "arialblack", 11.5, B)
        tp.text(367, 128, "CASI NADA", "arialblack", 17, (196, 50, 40))
    elif k == 1:
        tp.rect(34, 82, 446, 360, fill=(250, 196, 96))
        P.rayos(tp, 240, 196, 100, 112, 20, (255, 226, 150), t * 0.5, 12)
        P.disco(tp, 240, 192, 96, (196, 60, 44), t)
        tp.circle(240, 192, 37, fill=(250, 230, 180), outline=B, w=3)
        tp.text(240, 184, "SIXTO", "arialblack", 15, B)
        tp.text(240, 202, "RODRÍGUEZ", "arialblack", 8.6, (190, 50, 40))
        for i in range(9):
            x = 56 + i * 46
            y = 366 - 7 * abs(math.sin(t * 6 + i * 1.3))
            pi_ = ((120, 78, 54), (232, 188, 150), (90, 58, 42), (240, 200, 166))[i % 4]
            for d in (-1, 1):
                tp.line([(x + d * 11, y - 34), (x + d * 17, y - 72 - 5 * math.sin(t * 6 + i))], 9, pi_)
            tp.circle(x, y - 50, 17, fill=pi_, outline=B, w=3)
            tp.arc(x, y - 54, 15, 190, 350, 7, ((40, 30, 30), (110, 70, 40), (220, 170, 80))[i % 3])
            tp.arc(x, y - 48, 7, 15, 165, 3, B)
        tp.rect(34, 344, 446, 360, fill=(90, 60, 50))
    elif k == 2:
        tp.rect(34, 82, 446, 360, fill=(116, 150, 160))
        tp.rect(34, 312, 446, 360, fill=(120, 80, 56))
        tp.rect(196, 128, 420, 272, fill=(226, 220, 204), outline=B, w=5, r=12)
        tp.rect(212, 142, 404, 252, fill=(30, 60, 110), outline=B, w=3)
        tp.rect(222, 150, 394, 168, fill=WHITE)
        tp.text(308, 159, "¿QUIÉN ES RODRÍGUEZ?", "arialblack", 11.5, B)
        for i in range(4):
            u = min(1, max(0, (t * 1.2) % 4 - i * 0.5))
            tp.rect(222, 178 + i * 17, 222 + (150 - i * 22) * u + 4, 188 + i * 17, fill=((250, 210, 90), (150, 210, 250), (240, 240, 240), (150, 230, 160))[i])
        tp.rect(280, 272, 336, 296, fill=(206, 200, 184), outline=B, w=3)
        tp.rect(206, 294, 410, 314, fill=(236, 230, 214), outline=B, w=4, r=5)
        P.figura(tp, 118, 352, 0.98, (206, 90, 120), pelo=(30, 24, 26), piel=(186, 134, 98), brazos=(126, 100), codos=(26, 10), boca=0.9, falda="corta", borde=B)
        tp.text(118, 112 - 4 * abs(math.sin(t * 6)), "¡¡PAPÁ!!", "arialblack", 27, WHITE)
    else:
        tp.rect(34, 82, 446, 360, fill=(44, 32, 74))
        for i, x in enumerate((90, 190, 290, 390)):
            a = 0.25 * math.sin(t * 1.4 + i)
            tp.poly([(x - 8, 88), (x + 8, 88), (x + 230 * math.sin(a) + 40, 316), (x + 230 * math.sin(a) - 40, 316)] if 34 < x + 230 * math.sin(a) - 40 and x + 230 * math.sin(a) + 40 < 446 else [(x - 8, 88), (x + 8, 88), (x + 30, 316), (x - 30, 316)], fill=((80, 56, 120), (96, 60, 110))[i % 2])
        tp.rect(34, 296, 446, 318, fill=(120, 78, 56), outline=B, w=3)
        P.figura(tp, 240, 304, 0.98, (30, 28, 40), pelo=(26, 22, 24), piel=(176, 122, 86), brazos=(0, 0), boca=0.4 + 0.5 * abs(math.sin(t * 5)), falda=None, pant=(40, 38, 54), guita="criolla", lentes=True, borde=B)
        P.notas(tp, t, 60, 150, 110, 250, 3, (255, 214, 90), 0.9)
        P.notas(tp, t + 1.3, 330, 420, 110, 250, 3, (255, 214, 90), 0.9)
        for i in range(12):
            x = 50 + i * 34.5
            y = 352 - 6 * abs(math.sin(t * 6 + i))
            tp.circle(x, y - 8, 14, fill=(24, 18, 44))
            for d in (-1, 1):
                tp.line([(x + d * 9, y), (x + d * 13, y - 30)], 6, (24, 18, 44))
        tp.rect(34, 346, 446, 360, fill=(24, 18, 44))
""",size=62,sfx="magia",tit="Era una estrella en otro país y nadie le avisó 🌍🎸",alts=("El albañil que era más famoso que Elvis","La hija que lo encontró en internet"),
 desc="Los discos de Sixto Rodríguez fracasaron en Estados Unidos y él siguió trabajando en la construcción en Detroit. En Sudáfrica era un ídolo y él no lo sabía: lo supo cuando una de sus hijas encontró una página de fans en internet. En marzo de 1998 llenó sus primeros shows allá. Es la historia del documental Searching for Sugar Man.",q="¿Creés en las segundas oportunidades?",tags="#sixtorodriguez #sugarman #musica #historiasreales #curiosidadesdeguitarra",tt={"m":"Mientras","h":"hijas","v":"viajo"})

v(556,"Un guitarrista con nombre de boy scout","turquesa","bossa",
 "¡A este genio de la guitarra le pusieron el nombre por los boy scouts! Su papá era fanático del grupo, y lo llamó Baden Powell, igual que el fundador. De grande, mezcló el samba con los ritmos africanos, y cambió la guitarra de Brasil. ¿A vos por quién te pusieron tu nombre?",
 ["SU NOMBRE SALIÓ","DE LOS","BOY SCOUTS"],"papa","scouts","¿¡SCOUTS!?",
 [(None,124),("mezclo",92),("Brasil",128)],[(None,"señala"),("scouts","susto"),("papa","explica"),("mezclo","explica"),("Brasil","festeja"),("tu nombre","señala")],
 [("papa","mezclo","BADEN POWELL,","COMO EL FUNDADOR"),("mezclo","Brasil","SAMBA + RITMOS","AFRICANOS"),("Brasil","por quien","AFRO-SAMBAS,","AÑO 1966")],
 ("por quien","¿Por quién te","pusieron tu nombre?"),"izq","barrido","hojas","""
    k = P.fase(t, TT, ("x", "x"), 2.6) and 1
    B = (24, 44, 50)
    P.tit(tp, w, "¡BADEN, EL GUITARRISTA!" if k else "BADEN, EL FUNDADOR", AC, m=36)
    if not k:
        tp.rect(40, 82, 446, 360, fill=(168, 220, 226))
        tp.poly([(40, 262), (110, 176), (170, 236), (238, 156), (326, 246), (386, 196), (446, 250), (446, 330), (40, 330)], fill=(110, 170, 150))
        tp.rect(40, 306, 446, 360, fill=(120, 176, 96))
        for x, s in ((74, 1.0), (412, 1.1)):
            tp.rect(x - 5, 280, x + 5, 316, fill=(120, 80, 50))
            for i in range(3):
                q = (34 - i * 8) * s
                tp.poly([(x - q, 288 - i * 26), (x + q, 288 - i * 26), (x, 246 - i * 26)], fill=(60, 130, 90), outline=B, w=2)
        tp.poly([(286, 324), (346, 226), (402, 324)], fill=(240, 180, 90), outline=B, w=4)
        tp.poly([(330, 324), (346, 226), (360, 324)], fill=(120, 80, 60), outline=B, w=3)
        s = math.sin(t * 4)
        P.figura(tp, 186, 350, 1.12, (206, 180, 120), pelo=(130, 90, 60), brazos=(18, 128), codos=(0, 40 + 6 * s), falda=None, largo=False, pant=(90, 100, 70), barba=None, borde=B)
        tp.poly([(166, 214), (206, 214), (187, 244)], fill=(214, 70, 60), outline=B, w=3)
        tp.poly(P.suave([(160, 142), (164, 116), (186, 108), (208, 116), (212, 142)]), fill=(170, 126, 80), outline=B, w=4)
        tp.ellipse(134, 134, 238, 152, fill=(170, 126, 80), outline=B, w=4)
        tp.line([(176, 176), (196, 176)], 5, (130, 90, 60))
        tp.rect(262, 98, 436, 176, fill=WHITE, outline=B, w=4, r=12)
        tp.poly([(262, 142), (236, 158), (266, 162)], fill=WHITE)
        tp.text(349, 122, "¡SIEMPRE", "arialblack", 23, B)
        tp.text(349, 152, "LISTOS!", "arialblack", 23, (200, 60, 50))
    else:
        tp.rect(40, 82, 446, 360, fill=(20, 140, 130))
        tp.circle(243, 196, 104, fill=(250, 200, 80))
        for i in range(7):
            x = 40 + i * 58
            tp.poly(P.suave([(x, 318), (x + 14, 300 + 5 * math.sin(t * 2 + i)), (x + 29, 312), (x + 44, 300 + 5 * math.sin(t * 2 + i + 1)), (x + 58, 318)]), fill=(240, 240, 226)) if x + 58 <= 446 else None
        tp.rect(40, 316, 446, 360, fill=(244, 236, 214))
        for i in range(8):
            x = 44 + i * 50
            tp.poly(P.suave([(x, 340), (x + 12, 328), (x + 25, 340), (x + 38, 352), (x + 50, 340), (x + 38, 334), (x + 25, 330)]), fill=(40, 48, 54))
        s = math.sin(t * 5)
        P.figura(tp, 236, 348, 1.16, (250, 246, 236), pelo=(30, 24, 26), piel=(150, 100, 70), brazos=(0, 0), boca=0.2, falda=None, largo=False, pant=(60, 70, 90), guita="criolla", borde=B)
        for x, d in ((98, 1), (384, -1)):
            h = 4 * abs(math.sin(t * 6 + d))
            tp.poly([(x - 30, 264), (x + 30, 264), (x + 20, 344), (x - 20, 344)], fill=(196, 96, 50), outline=B, w=4)
            for i in range(4):
                tp.line([(x - 26 + i * 15, 268), (x - 14 + i * 12, 340)], 3, (250, 220, 150))
            tp.ellipse(x - 31, 252, x + 31, 276, fill=(250, 232, 196), outline=B, w=4)
            P.vibra(tp, x - 26, x + 26, 240 - h, 4, t, 4, (250, 220, 120), 30)
        P.notas(tp, t, 60, 140, 100, 220, 3, WHITE, 0.95)
        P.notas(tp, t + 1.4, 340, 430, 100, 220, 3, WHITE, 0.95)
""",size=66,sfx="magia",tit="Le pusieron el nombre por los boy scouts… ¡y fue un genio! ⛺🎸",alts=("El guitarrista que se llama como el fundador scout","Baden Powell: ¿el de los scouts o el de la guitarra?"),
 desc="El guitarrista brasileño Baden Powell (1937-2000) se llamó así porque su papá era fanático del movimiento scout y de su fundador, Robert Baden-Powell. En 1966 grabó con Vinicius de Moraes Os Afro-sambas, que unió el samba con la música afrobrasileña.",q="¿A vos por quién te pusieron tu nombre?",tags="#badenpowell #bossanova #guitarrabrasilera #samba #curiosidadesdeguitarra",tt={"x":"De grande"})

v(557,"El techo que rompió una guitarra","rojo","rock",
 "¡La costumbre de romper guitarras empezó por un techo bajo! En mil novecientos sesenta y cuatro, Pete Townshend, de los Who, tocaba en un pub, levantó la guitarra, y le partió el clavijero contra el techo. Algunos se rieron, y él la hizo pedazos. ¡A la semana, el público volvió a pedirlo! ¿Vos romperías la tuya?",
 ["TODO EMPEZÓ","POR UN TECHO","DEMASIADO BAJO"],"sesenta","techo","¡CRAC!",
 [(None,83),("levanto",96),("semana",91)],[(None,"señala"),("techo","susto"),("sesenta","explica"),("partio","susto"),("pedazos","festeja"),("romperias","señala")],
 [("sesenta","levanto","THE WHO, EN UN PUB","DE LONDRES, 1964"),("levanto","Algunos","SE PARTIÓ CONTRA","EL TECHO"),("Algunos","Vos romperias","¡Y LA TERMINÓ","DE ROMPER!")],
 ("Vos romperias","¿Vos romperías","la tuya?"),"der","persiana","luces","""
    k = P.fase(t, TT, ("p", "r"), 1.9)
    B = (52, 20, 22)
    P.tit(tp, w, ("TECHO BAJITO…", "¡CRAC!", "¡YA FUE, LA ROMPO!")[k], AC, m=34 if k == 2 else 44)
    tp.rect(40, 82, 446, 360, fill=(110, 46, 50))
    for r in range(8):
        for i in range(7):
            x = 40 + i * 64 - (32 if r % 2 else 0)
            tp.rect(max(40, x), 118 + r * 26, max(40, min(446, x + 64)), 144 + r * 26, outline=(92, 36, 42), w=2)
    tp.rect(40, 82, 446, 116, fill=(214, 184, 140), outline=B, w=4)
    for x in (110, 210, 310, 410):
        tp.line([(x, 84), (x, 114)], 3, (170, 136, 96))
    tp.rect(40, 318, 446, 360, fill=(136, 86, 56), outline=B, w=3)
    for i, (x, h) in enumerate(((66, 96), (404, 104))):
        tp.rect(x - 24, 318 - h, x + 36, 318, fill=(40, 34, 40), outline=B, w=4, r=5)
        for y in (318 - h + 26, 318 - 28):
            tp.circle(x + 6, y, 17 + 1.5 * abs(math.sin(t * 9 + i)), fill=(80, 72, 82), outline=(20, 16, 20), w=3)
    s = math.sin(t * 6)
    cx = 236
    if k == 0:
        u = min(1, max(0, (t - TT["l"]) / 0.9)) if TT else (t % 1.9) / 1.9
        P.figura(tp, cx, 350, 1.0, (240, 240, 244), pelo=(70, 44, 32), brazos=(20 + 120 * u, 20 + 120 * u), codos=(-40 + 60 * u, -40 + 60 * u), boca=0.4, falda=None, largo=False, pant=(50, 60, 110), borde=B)
        guitar(tp, cx + 6, 262 - 78 * u, 0.26, 78 - 60 * u, "electrica")
        if u > 0.1:
            tp.text(cx - 96, 150, "¡OJO!", "arialblack", 24 + 3 * s, (255, 220, 90))
    elif k == 1:
        P.figura(tp, cx - 26, 350, 1.0, (240, 240, 244), pelo=(70, 44, 32), brazos=(150, 118), codos=(20, 30), boca=-0.8, falda=None, largo=False, pant=(50, 60, 110), borde=B)
        v_ = 3 * math.sin(t * 40) * max(0, 1 - (t - TT["p"]) if TT else 0.4)
        guitar(tp, cx + 46 + v_, 226, 0.26, 4, "electrica")
        x, y = cx + 54, 118
        P.rayos(tp, x, y + 6, 16, 46, 12, (255, 220, 90), t, 7)
        for i in range(9):
            an = -0.2 + i * 0.42
            u = (t * 0.8 + i * 0.11) % 1
            q = P.giro(x + 90 * u * math.cos(an), y + 10 + 130 * u * u + 20 * u * math.sin(an), 1, 300 * u + i * 40)
            tp.poly([q(-6, -4), q(7, -2), q(2, 6)], fill=(222, 170, 100) if i % 2 else (214, 184, 140), outline=B, w=2)
        for d in (-1, 1):
            tp.line([(x, 116), (x + d * 14, 104), (x + d * 26, 110), (x + d * 42, 96)], 4, B)
    else:
        c = (t * 1.1) % 1
        h = smooth(c / 0.55) if c < 0.55 else 1 - smooth(min(1, (c - 0.55) / 0.16))
        _, ma = P.figura(tp, cx - 40, 350, 1.0, (240, 240, 244), pelo=(70, 44, 32), brazos=(60, 58 + 74 * h), codos=(30, 0), boca=0.9, falda=None, largo=False, pant=(50, 60, 110), borde=B)
        for i, (x, y, an, col) in enumerate(((150, 338, 20, (214, 40, 57)), (292, 342, -30, (214, 40, 57)), (330, 334, 60, (222, 170, 100)), (188, 344, 100, (222, 170, 100)), (356, 346, 10, (240, 240, 240)))):
            j = 5 * abs(math.sin(t * 7 + i))
            q = P.giro(x, y - j, 1, an + 8 * math.sin(t * 7 + i))
            tp.poly([q(-19, -8), q(12, -13), q(21, 4), q(-8, 12)], fill=col, outline=B, w=3)
        z = P.giro(ma[0], ma[1], 0.72, -(4 + 150 * h))
        tp.poly([z(-6, -8), z(6, -8), z(5, 92), z(-5, 92)], fill=(222, 170, 100), outline=B, w=3)
        tp.poly(P.suave([z(-26, 86), z(-34, 112), z(-12, 134), z(20, 128), z(32, 104), z(18, 84)]), fill=(214, 40, 57), outline=B, w=4)
        for i in range(4):
            tp.line([z(-4 + i * 2.6, 90), z(-20 + i * 14 + 5 * math.sin(t * 9 + i), 40 - i * 6)], 1.8, (250, 240, 220))
        if c > 0.66:
            P.rayos(tp, *z(0, 104), 27, 38, 10, (255, 220, 90), t, 6)
""",size=66,sfx="boom",tit="Se empezó a romper guitarras por culpa de un techo 🎸💥",alts=("El pub donde nació la costumbre más cara del rock","Pete Townshend contra el techo"),
 desc="En 1964, en el Railway Tavern de Harrow (Londres), Pete Townshend le partió el clavijero a su Rickenbacker contra un techo bajo. Como algunos se rieron, la terminó de romper a propósito. A la semana siguiente la gente ya lo esperaba.",q="¿Vos romperías la tuya?",tags="#thewho #petetownshend #rock #guitarraelectrica #curiosidadesdeguitarra",tt={"l":"levanto","p":"partio","r":"rieron"})

v(558,"El himno de las mujeres que escribió un hombre","oro","pop",
 "¡El himno de las mujeres lo escribió un hombre! Otis Redding grabó Respect en mil novecientos sesenta y cinco: un marido que pedía respeto al volver a casa. Dos años después, Aretha Franklin la dio vuelta: le sumó el deletreo, el coro de sus hermanas, y la hizo suya para siempre. ¿Con cuál te quedás?",
 ["ESTE HIMNO DE","LAS MUJERES LO","HIZO UN HOMBRE"],"Otis","hombre","¿¡UN HOMBRE!?",
 [(None,86),("Otis",120),("Aretha",91)],[(None,"señala"),("hombre","susto"),("Otis","explica"),("marido","explica"),("Aretha","festeja"),("te quedas","señala")],
 [("Otis","Dos años","OTIS REDDING,","AÑO 1965"),("Dos años","hermanas","ARETHA FRANKLIN,","AÑO 1967"),("hermanas","Con cual","CON EL CORO DE","SUS HERMANAS")],
 ("Con cual","¿Con cuál","te quedás?"),"der","circulo","luces","""
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B = (30, 22, 20)
    P.tit(tp, w, "VERSIÓN DE ARETHA" if k else "VERSIÓN DE OTIS", AC, m=38)
    if not k:
        tp.rect(34, 82, 446, 360, fill=(226, 150, 86))
        for i in range(9):
            for j in range(5):
                tp.circle(56 + i * 46 + (23 if j % 2 else 0) if 56 + i * 46 + (23 if j % 2 else 0) < 436 else 56, 100 + j * 48, 7, fill=(236, 170, 106))
        tp.rect(34, 318, 446, 360, fill=(130, 78, 50))
        tp.rect(52, 142, 146, 320, fill=(104, 60, 40), outline=B, w=5)
        a = 0.5 + 0.5 * math.sin(t * 1.4)
        tp.rect(60, 150, 138, 318, fill=(150, 200, 226))
        tp.poly([(60, 150), (60 + 62 - 20 * a, 140 + 22), (60 + 62 - 20 * a, 330), (60, 318)], fill=(180, 100, 60), outline=B, w=4)
        tp.circle(110 - 18 * a, 244, 6, fill=(250, 210, 90), outline=B, w=2)
        s = math.sin(t * 5)
        P.figura(tp, 232, 350, 1.12, (60, 74, 120), pelo=(30, 24, 26), piel=(112, 72, 50), brazos=(24, 52 + 8 * s), codos=(-30, 74), boca=0.3 + 0.6 * abs(s), falda=None, largo=False, pant=(48, 56, 90), borde=B)
        tp.rect(170, 278, 214, 318, fill=(120, 74, 44), outline=B, w=4, r=6)
        tp.arc(192, 279, 11, 180, 360, 4, B)
        tp.poly([(224, 196), (240, 196), (236, 236), (232, 244), (228, 236)], fill=(214, 70, 60), outline=B, w=2)
        tp.rect(300, 104, 436, 204, fill=WHITE, outline=B, w=4, r=16)
        tp.poly([(304, 160), (276, 178), (312, 186)], fill=WHITE)
        for i, l in enumerate(("LLEGO DE", "TRABAJAR:", "¡RESPETO!")):
            tp.text(368, 128 + i * 27, l, "arialblack", 18, (206, 60, 44) if i == 2 else B)
    else:
        tp.rect(34, 82, 446, 360, fill=(86, 30, 74))
        P.rayos(tp, 240, 230, 96, 122, 22, (150, 60, 110), t * 0.4, 12)
        q = (t - TT["d"]) / 0.16 if TT else (t * 5) % 12
        for i, l in enumerate("RESPECT"):
            x = 70 + i * 56.6
            on = i <= q
            tp.circle(x, 122 - (6 * abs(math.sin(t * 5 + i * 0.6)) if on else 0), 26, fill=(255, 214, 90) if on else (66, 24, 58), outline=B, w=4)
            tp.text(x, 122 - (6 * abs(math.sin(t * 5 + i * 0.6)) if on else 0), l, "arialblack", 31, (190, 40, 60) if on else (120, 60, 104))
        tp.rect(34, 330, 446, 360, fill=(56, 22, 52), outline=B, w=3)
        s = math.sin(t * 5)
        h = smooth(min(1, max(0, (t - TT["h"]) / 0.5))) if TT else 1
        for d in (-1, 1):
            if h > 0:
                x = 240 + d * (128 + 90 * (1 - h))
                if 70 < x < 410:
                    P.figura(tp, x, 346, 0.84, (250, 150, 90), pelo=(36, 26, 28), piel=(124, 80, 56), brazos=(40 + 30 * s, 100 + 20 * s) if d < 0 else (100 + 20 * s, 40 + 30 * s), boca=0.3 + 0.6 * abs(math.sin(t * 5 + 1)), falda="larga", largo=False, borde=B)
        P.figura(tp, 240, 352, 1.02, (250, 236, 214), pelo=(36, 26, 28), piel=(124, 80, 56), brazos=(110 + 14 * s, 44), codos=(20, 96), boca=0.4 + 0.6 * abs(math.sin(t * 6)), falda="larga", largo=False, borde=B)
        tp.line([(276, 230), (258, 206)], 7, (190, 196, 206))
        tp.circle(255, 202, 8, fill=(60, 60, 70), outline=B, w=2)
""",size=66,sfx="magia",tit="El himno de las mujeres lo escribió… un hombre 🎤👑",alts=("Cómo Aretha dio vuelta una canción ajena","R-E-S-P-E-C-T: lo que le agregó Aretha"),
 desc="Otis Redding escribió y grabó Respect en 1965. En 1967 Aretha Franklin la grabó con sus hermanas en los coros, y le agregó partes que no estaban en el original, como el deletreo R-E-S-P-E-C-T. Se volvió un himno de los derechos de las mujeres.",q="¿Con cuál versión te quedás?",tags="#arethafranklin #otisredding #soul #musica #curiosidadesdeguitarra",tt={"x":"Aretha","d":"deletreo","h":"hermanas"})

v(559,"El disco que se grabó en dos días","cian","blues",
 "¡El disco de jazz más vendido de la historia se grabó en dos días! En mil novecientos cincuenta y nueve, Miles Davis llegó al estudio con unos pocos bocetos. Casi no hubo ensayo: les dio unas escalas a sus músicos, y les pidió que improvisaran. ¡Así salió Kind of Blue! ¿Vos improvisás, o leés?",
 ["EL DISCO MÁS","VENDIDO DEL JAZZ:","DOS DÍAS"],"cincuenta","dias","¿¡DOS DÍAS!?",
 [(None,83),("cincuenta",87),("Asi salio",147)],[(None,"señala"),("dias","susto"),("cincuenta","explica"),("ensayo","explica"),("Asi salio","festeja"),("improvisas","señala")],
 [("cincuenta","Casi no","MILES DAVIS,","AÑO 1959"),("Casi no","Asi salio","SIN ENSAYO: SOLO","UNAS ESCALAS"),("Asi salio","Vos improvisas","KIND OF BLUE,","TODO UN CLÁSICO")],
 ("Vos improvisas","¿Improvisás","o leés?"),"izq","fundido","notas","""
    k = P.fase(t, TT, ("x", "x"), 2.4) and 1
    B = (12, 18, 34)
    P.tit(tp, w, "¡A IMPROVISAR!" if k else "DOS SESIONES", AC, m=40)
    if not k:
        tp.rect(34, 82, 446, 360, fill=(30, 56, 96))
        for i in range(8):
            tp.line([(34, 96 + i * 36), (446, 96 + i * 36)], 2, (38, 68, 114))
        q = min(1, t / 0.6)
        for i, (d, m_, x) in enumerate((("2", "MARZO", 136), ("22", "ABRIL", 344))):
            y = 216 + 4 * math.sin(t * 2.4 + i * 2)
            z = P.giro(x, y, 1, (-4, 5)[i] + 1.6 * math.sin(t * 2 + i))
            tp.poly([z(-80, -92), z(80, -92), z(80, 96), z(-80, 96)], fill=(16, 26, 50))
            tp.poly([z(-84, -98), z(76, -98), z(76, 90), z(-84, 90)], fill=(246, 246, 240), outline=B, w=5)
            tp.poly([z(-84, -98), z(76, -98), z(76, -52), z(-84, -52)], fill=(220, 70, 70), outline=B, w=5)
            for g in (-50, 40):
                tp.line([z(g, -112), z(g, -86)], 8, (170, 180, 196))
            tp.text(*z(-4, -74), m_, "arialblack", 26, WHITE)
            tp.text(*z(-4, 10), d, "arialblack", 88, B)
            tp.text(*z(-4, 72), "1959", "arialblack", 20, (90, 110, 150))
        tp.circle(240, 216, 25, fill=AC, outline=B, w=4)
        tp.text(240, 214, "+", "arialblack", 38, B)
    else:
        tp.rect(34, 82, 446, 360, fill=(20, 34, 74))
        for i in range(3):
            tp.ellipse(240 - 180 + i * 30, 306 - 10 + i * 6, 240 + 180 - i * 30, 352 - i * 4, fill=((32, 54, 108), (44, 74, 138), (60, 98, 168))[i])
        for x, d in ((92, 1), (388, -1)):
            tp.poly([(x - 12, 82), (x + 12, 82), (x + d * 120 + 44, 330), (x + d * 120 - 44, 330)], fill=(28, 48, 98))
        s = math.sin(t * 2.4)
        P.figura(tp, 236, 346, 1.18, (44, 60, 104), pelo=(20, 18, 22), piel=(96, 62, 46), brazos=(18, 70), codos=(-12, 78), boca=0.0, falda=None, largo=False, pant=(30, 40, 74), borde=B)
        P.trompeta(tp, 334, 192 + 3 * s, 0.72, (250, 206, 90), B, 5 + 3 * s)
        cols = ((120, 220, 255), (255, 214, 110), (255, 150, 170), (160, 240, 180))
        for i in range(7):
            u = (t * 0.3 + i / 7) % 1
            x, y = 350 + 76 * u, 182 - 50 * u + 12 * math.sin(u * 9 + i)
            P.nota(tp, x, y, 0.55 + 0.5 * u, cols[i % 4])
        z = P.giro(112, 206, 1, -7 + 2 * s)
        tp.poly([z(-62, -66), z(62, -66), z(62, 66), z(-62, 66)], fill=(250, 246, 232), outline=B, w=4)
        tp.text(*z(0, -46), "UNA ESCALA", "arialblack", 14, (40, 90, 160))
        for i in range(5):
            tp.line([z(-52, -20 + i * 11), z(52, -20 + i * 11)], 1.6, (120, 130, 150))
        n = int(t * 4) % 11
        for i in range(8):
            tp.circle(*z(-45 + i * 12.6, 28 - i * 6), 5, fill=(230, 80, 70) if i == n else B)
        tp.text(*z(0, 50), "¡Y NADA MÁS!", "arialblack", 12, B)
""",size=60,sfx="magia",tit="El disco de jazz más vendido se grabó en dos días 🎺",alts=("Casi sin ensayo: así se hizo Kind of Blue","Miles Davis llegó con unos papelitos"),
 desc="Kind of Blue se grabó en dos sesiones de 1959: el 2 de marzo y el 22 de abril. Miles Davis llevó apenas bocetos y escalas, para que sus músicos (entre ellos John Coltrane y Bill Evans) improvisaran con espontaneidad. Suele figurar como el disco de jazz más vendido.",q="¿Vos improvisás o leés?",tags="#milesdavis #kindofblue #jazz #improvisacion #curiosidadesdeguitarra",tt={"x":"escalas"})

v(560,"La música del Chavo es de Beethoven","naranja","pop",
 "¡La música del Chavo del ocho es de Beethoven! Es una marcha turca que escribió hace más de doscientos años. En mil novecientos setenta, el francés Jean-Jacques Perrey la tocó con un sintetizador, y la llamó El elefante nunca olvida. El programa la usó sin permiso, ¡y años después hubo que pagar! ¿La estás tarareando?",
 ["LA MÚSICA DEL","CHAVO ES DE","BEETHOVEN"],"marcha","Beethoven","¿¡BEETHOVEN!?",
 [(None,120),("setenta",87),("programa",112)],[(None,"señala"),("Beethoven","susto"),("marcha","explica"),("sintetizador","explica"),("pagar","festeja"),("tarareando","señala")],
 [("marcha","setenta","MARCHA TURCA, DE","LUDWIG VAN BEETHOVEN"),("setenta","programa","PERREY, 1970: CON","UN SINTETIZADOR"),("programa","La estas","LA USARON…","¡SIN PERMISO!")],
 ("La estas","¿La estás","tarareando?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("x", "y"), 2.2)
    B = (56, 32, 24)
    P.tit(tp, w, ("¿QUIÉN ESTÁ AHÍ?", "EL ELEFANTE…", "¡A PAGAR!")[k], AC, m=42)
    tp.rect(28, 82, 452, 360, fill=((250, 214, 160), (196, 226, 236), (236, 206, 176))[k])
    if k == 0:
        tp.rect(28, 316, 452, 360, fill=(206, 170, 126))
        for i in range(6):
            tp.rect(28 + i * 71, 96, 28 + i * 71 + 66, 124, fill=(236, 190, 130))
        u = ida = P.ida_vuelta(t * 1.3)
        y = 236 - 62 * u
        x = 240
        tp.poly(P.suave([(x - 54, y + 60), (x - 50, y + 8), (x, y - 4), (x + 50, y + 8), (x + 54, y + 60)]), fill=(70, 74, 110), outline=B, w=4)
        tp.poly([(x - 20, y + 10), (x + 20, y + 10), (x + 12, y + 44), (x - 12, y + 44)], fill=WHITE, outline=B, w=3)
        for i in range(12):
            an = math.pi * (0.92 + i * 0.106)
            tp.circle(x + 47 * math.cos(an), y - 40 + 40 * math.sin(an) + 3 * math.sin(t * 5 + i), 19, fill=(140, 128, 122), outline=B, w=2)
        tp.ellipse(x - 38, y - 72, x + 38, y + 14, fill=(240, 200, 166), outline=B, w=4)
        tp.poly(P.suave([(x - 38, y - 44), (x - 20, y - 62), (x, y - 52), (x + 20, y - 62), (x + 38, y - 44), (x + 30, y - 78), (x, y - 86), (x - 30, y - 78)]), fill=(140, 128, 122))
        for d in (-1, 1):
            tp.line([(x + d * 7, y - 32), (x + d * 24, y - 41)], 6, (100, 90, 86))
            tp.circle(x + d * 14, y - 24, 4.5, fill=B)
        tp.line([(x - 9, y - 1), (x + 9, y - 1)], 4, (170, 80, 70))
        tp.poly(P.suave([(x - 78, 230), (x - 92, 292), (x - 74, 354), (x + 74, 354), (x + 92, 292), (x + 78, 230)]), fill=(186, 118, 66), outline=B, w=5)
        for i in range(1, 6):
            xx = x - 78 + i * 26
            tp.line([(xx, 232), (xx + (xx - x) * 0.14, 292), (xx - (xx - x) * 0.02, 352)], 3, (146, 86, 48))
        for yy, g in ((256, 84), (330, 82)):
            tp.line([(x - g, yy), (x + g, yy)], 13, B)
            tp.line([(x - g, yy), (x + g, yy)], 7, (150, 156, 168))
        P.notas(tp, t, 50, 130, 130, 300, 3, (214, 70, 50), 1.1)
        P.notas(tp, t + 1.4, 356, 436, 130, 300, 3, (214, 70, 50), 1.1)
    elif k == 1:
        tp.rect(28, 322, 452, 360, fill=(150, 190, 160))
        s = math.sin(t * 5)
        G = (150, 160, 178)
        x, y = 144, 236
        for dx in (-46, -16, 20, 48):
            tp.rect(x + dx - 13, y + 36, x + dx + 13, y + 104 - (5 * abs(s) if dx in (-46, 20) else 0), fill=G, outline=B, w=4, r=6)
        tp.ellipse(x - 76, y - 52, x + 68, y + 66, fill=G, outline=B, w=5)
        tp.circle(x + 64, y - 42, 42, fill=G, outline=B, w=5)
        tp.poly(P.suave([(x + 44, y - 72), (x + 6, y - 84), (x - 8, y - 40 + 5 * s), (x + 18, y - 4), (x + 44, y - 18)]), fill=(176, 184, 200), outline=B, w=4)
        tp.line([(x + 98, y - 30), (x + 118, y + 4), (x + 128, y + 34 + 6 * s)], 25, B)
        tp.line([(x + 98, y - 30), (x + 118, y + 4), (x + 128, y + 33 + 6 * s)], 17, G)
        tp.circle(x + 76, y - 50, 5, fill=B)
        tp.arc(x + 76, y - 24, 11, 20, 130, 3, B)
        tp.rect(258, 262, 442, 324, fill=(60, 56, 70), outline=B, w=5, r=6)
        for i in range(11):
            tp.rect(266 + i * 15.6, 290, 280 + i * 15.6, 320, fill=(255, 210, 90) if i == int(t * 6) % 11 else WHITE, outline=B, w=2)
        tp.rect(270, 134, 442, 262, fill=(110, 74, 56), outline=B, w=5, r=6)
        for r in range(3):
            for i in range(5):
                a = t * (1 + i * 0.3) + r
                cx_, cy_ = 290 + i * 33, 156 + r * 28
                tp.circle(cx_, cy_, 9, fill=(230, 226, 214), outline=B, w=2)
                tp.line([(cx_, cy_), (cx_ + 8 * math.cos(a), cy_ + 8 * math.sin(a))], 2.5, B)
        for i, col in enumerate(((230, 80, 70), (70, 150, 210), (250, 200, 80))):
            xa, xb = 290 + i * 33, 356 + i * 33
            tp.line([(xa + (xb - xa) * j / 10, 236 + 24 * math.sin(math.pi * j / 10)) for j in range(11)], 5, col)
        tp.text(356, 112, "MOOG, 1970", "arialblack", 20, B)
        P.notas(tp, t, 200, 262, 180, 116, 2, (214, 70, 50), 0.9)
    else:
        tp.rect(28, 316, 452, 360, fill=(150, 92, 56), outline=B, w=4)
        c = (t * 0.9) % 1
        h = smooth(c / 0.5) if c < 0.5 else 1 - smooth(min(1, (c - 0.5) / 0.14))
        z = P.giro(150, 306, 1.1, 8 - 52 * h)
        tp.rect(48, 292, 208, 318, fill=(110, 64, 40), outline=B, w=4, r=6)
        tp.line([z(0, -8), z(112, -8)], 17, B)
        tp.line([z(0, -8), z(112, -8)], 10, (196, 130, 76))
        tp.poly([z(-34, -44), z(16, -44), z(16, 18), z(-34, 18)], fill=(170, 100, 58), outline=B, w=5)
        for g in (-26, 8):
            tp.line([z(g, -43), z(g, 17)], 5, (250, 206, 100))
        if c > 0.62:
            P.rayos(tp, 138, 288, 60, 78, 12, (230, 80, 60), 0, 7)
        zz = P.giro(344, 208, 1, 4 + 2 * math.sin(t * 2))
        tp.poly([zz(-88, -108), zz(88, -108), zz(88, 104), zz(-88, 104)], fill=(255, 250, 236), outline=B, w=5)
        tp.text(*zz(0, -80), "CUENTA", "arialblack", 26, B)
        for i, l in enumerate(("MÚSICA:", "BEETHOVEN", "VERSIÓN:", "PERREY")):
            tp.text(*zz(0, -46 + i * 25), l, "arialblack", 14 if i % 2 == 0 else 18, (150, 120, 100) if i % 2 == 0 else B)
        zq = P.giro(*zz(0, 72), 1, -8)
        tp.poly([zq(-74, -20), zq(74, -20), zq(74, 20), zq(-74, 20)], fill=(255, 250, 236), outline=(206, 50, 40), w=5)
        tp.text(*zq(0, 0), "DEBÉS $$$", "arialblack", 22, (206, 50, 40))
""",size=70,sfx="magia",tit="La música del Chavo la escribió Beethoven 🛢️🎹",alts=("El elefante nunca olvida: el tema del Chavo","Beethoven, un sintetizador y un juicio"),
 desc="La cortina de El Chavo del 8 es The Elephant Never Forgets, del músico francés Jean-Jacques Perrey (1970), una versión con sintetizador de la Marcha turca de Las ruinas de Atenas, de Beethoven. Se usó sin autorización, y décadas después hubo un acuerdo con pago y crédito para el autor.",q="¿La estás tarareando ahora mismo?",tags="#elchavodel8 #beethoven #sintetizador #musica #curiosidadesdeguitarra",tt={"x":"sintetizador","y":"sin permiso"})

v(561,"Las dos notas que hicieron reír a Spielberg","azul","epica",
 "¡Spielberg se largó a reír cuando escuchó la música de Tiburón! John Williams se la tocó en el piano, y eran apenas dos notas. El director creyó que era una broma. La escuchó de nuevo… ¡y sintió que algo se le venía encima! Dos notas, cada vez más rápido. ¿Te meterías al mar con esa música?",
 ["SOLO DOS NOTAS…","¡Y DA PÁNICO","EL MAR!"],"John","Tiburon","¿¡DOS NOTAS!?",
 [(None,163),("piano",90),("encima",127)],[(None,"señala"),("Tiburon","susto"),("John","explica"),("broma","explica"),("encima","festeja"),("Te meterias","señala")],
 [("John","broma","JOHN WILLIAMS","AL PIANO, 1975"),("broma","encima","SPIELBERG PENSÓ","QUE ERA UN CHISTE"),("encima","Te meterias","CADA VEZ","MÁS RÁPIDO")],
 ("Te meterias","¿Te meterías al","mar con esa música?"),"der","fundido","luces","""
    k = P.fase(t, TT, ("p", "s"), 2.4)
    B = (16, 32, 56)
    P.tit(tp, w, "¿Y ESO ES TODO?" if k == 1 else "TAN-TAN… TAN-TAN…", AC, m=38)
    if k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 226, 180))
        tp.rect(28, 322, 452, 360, fill=(186, 130, 86))
        n = int(t * 2.4) % 2
        tp.rect(40, 214, 310, 316, fill=(60, 44, 46), outline=B, w=5, r=8)
        tp.rect(52, 234, 298, 302, fill=WHITE, outline=B, w=3)
        for i in range(8):
            x = 52 + i * 30.75
            on = i == 2 + n
            tp.rect(x, 234 + (4 if on else 0), x + 30.75, 302, fill=(250, 90, 80) if on else WHITE, outline=B, w=3)
        for i in (0, 1, 3, 4, 5, 7):
            x = 52 + (i + 1) * 30.75
            if x < 290:
                tp.rect(x - 9, 234, x + 9, 274, fill=B)
        P.monigote(tp, 116, 212, 0.86, (70, 90, 130), pelo=(206, 206, 210), brazos=(30, 30), boca=0.2, borde=B)
        for i in (0, 1):
            a = 1 if i == n else 0.35
            tp.circle(214 + i * 58, 150 - 8 * (i == n), 24, fill=P.lerp3((250, 226, 180), (250, 90, 80), a), outline=B, w=4)
            P.nota(tp, 210 + i * 58, 158 - 8 * (i == n), 0.62, WHITE)
        r = abs(math.sin(t * 9))
        P.figura(tp, 376, 352 - 5 * r, 1.02, (90, 140, 110), pelo=(80, 54, 40), brazos=(60, 60), codos=(100, 100), boca=1.0, barba=(80, 54, 40), lentes=True, falda=None, largo=False, pant=(70, 80, 110), borde=B)
        for i in range(3):
            tp.text(330 + i * 44, 118 - 9 * abs(math.sin(t * 8 + i)), "JA", "arialblack", 27, (214, 60, 50))
    else:
        tp.rect(28, 82, 452, 360, fill=(250, 190, 130))
        tp.circle(350, 172, 40, fill=(255, 236, 170))
        for i in range(4):
            tp.line([(300 + i * 12, 226 + i * 6), (400 - i * 12, 226 + i * 6)], 3, (255, 224, 160))
        c = ((t - TT["r"]) / 3.2 if TT and t > TT["r"] else (t / 5) % 1 if not TT else 0.25 + 0.05 * math.sin(t * 2))
        c = min(1, max(0, c))
        v_ = 3 + 14 * c
        x = 64 + 176 * c
        y = 232 + 4 * math.sin(t * 3)
        tp.rect(28, 226, 452, 360, fill=(70, 150, 190))
        tp.poly(P.suave([(x - 6, y + 14), (x + 12, y - 46), (x + 48, y - 74), (x + 44, y - 30), (x + 60, y + 14)]), fill=(100, 116, 136), outline=B, w=5)
        tp.poly([(28, 246)] + [(28 + i * 10.6, 240 + 4 * math.sin(i * 0.9 + t * 4)) for i in range(41)] + [(452, 246), (452, 360), (28, 360)], fill=(44, 116, 164))
        tp.poly(P.suave([(x - 92, 300), (x - 60, 280), (x + 40, 266), (x + 106, 284), (x + 124, 306), (x + 60, 326), (x - 40, 318)], 8), fill=(34, 92, 136)) if x - 92 > 30 else tp.poly(P.suave([(50, 294), (x + 40, 268), (x + 106, 284), (x + 124, 306), (x + 60, 326), (52, 314)], 8), fill=(34, 92, 136))
        for i in range(6):
            tp.poly([(x + 66 + i * 9, 304), (x + 75 + i * 9, 304), (x + 70 + i * 9, 314)], fill=WHITE)
        tp.circle(x + 80, 288, 4, fill=WHITE)
        xn, yn = 402, 246 + 4 * math.sin(t * 5)
        for d in (-1, 1):
            tp.line([(xn + d * 12, yn), (xn + d * 27, yn - 32 - 8 * math.sin(t * 13))], 10, B)
            tp.line([(xn + d * 12, yn), (xn + d * 27, yn - 32 - 8 * math.sin(t * 13))], 5.5, (240, 196, 160))
        P.carita(tp, xn, yn - 20, 21, (240, 196, 160), -1.0, B)
        tp.arc(xn, yn - 22, 19, 190, 350, 9, (120, 70, 40))
        for d in (-1, 1):
            tp.arc(xn + d * 26, yn + 8, 14, 190, 350, 4, WHITE)
        n = int(t * v_ / 3) % 2
        for i in (0, 1):
            tp.circle(66 + i * 50, 116, 20 + 4 * (i == n), fill=(250, 80, 70) if i == n else (250, 220, 190), outline=B, w=4)
            P.nota(tp, 62 + i * 50, 123, 0.55, WHITE if i == n else B)
""",size=66,sfx="chime",tit="Las dos notas que dan más miedo del cine 🦈🎹",alts=("Spielberg creyó que era una broma","Tiburón: la música más simple y más famosa"),
 desc="Cuando John Williams le tocó en el piano el tema de Tiburón (1975), Steven Spielberg se rio: pensó que era una broma. La escuchó otra vez y entendió. Son dos notas que se repiten cada vez más rápido, como el tiburón que se acerca.",q="¿Te meterías al mar con esa música?",tags="#tiburon #johnwilliams #spielberg #musicadecine #curiosidadesdeguitarra",tt={"p":"piano","s":"sintio","r":"cada vez"})

v(562,"La escena que casi sale sin música","rojo","epica",
 "¡La escena más famosa del cine de terror casi sale muda! Para la ducha de Psicosis, Alfred Hitchcock había pedido que no hubiera música. El compositor, Bernard Herrmann, no le hizo caso, y la escribió igual: puros violines, que suenan como gritos. El director la escuchó, ¡y le dio la razón! ¿Qué música te da miedo a vos?",
 ["ESTA ESCENA","DE TERROR CASI","SALE MUDA"],"ducha","muda","¡SIN MÚSICA!",
 [(None,104),("violines",91),("razon",87)],[(None,"señala"),("muda","susto"),("ducha","explica"),("caso","explica"),("razon","festeja"),("miedo","señala")],
 [("ducha","El compositor","HITCHCOCK DIJO:","«SIN MÚSICA»"),("El compositor","El director","BERNARD HERRMANN","LA ESCRIBIÓ IGUAL"),("El director","Que musica","SOLO CUERDAS,","AÑO 1960")],
 ("Que musica","¿Qué música","te da miedo?"),"izq","persiana","luces","""
    k = P.fase(t, TT, ("c", "v"), 2.2)
    B = (40, 24, 28)
    P.tit(tp, w, ("ESCENA MUDA…", "«NO LE HAGO CASO»", "¡IIIK! ¡IIIK! ¡IIIK!")[k], AC, m=36)
    tp.rect(40, 82, 446, 360, fill=(196, 210, 214))
    for r in range(8):
        for i in range(11):
            x0, y0 = 42 + i * 37, 84 + r * 35
            tp.rect(x0, y0, min(444, x0 + 34), min(358, y0 + 32), fill=(222, 232, 234))
    if k < 2:
        tp.line([(50, 100), (436, 100)], 7, (120, 130, 140))
        for i in range(7):
            tp.circle(236 + i * 31, 100, 7, outline=(90, 100, 110), w=3)
        tp.line([(84, 100), (84, 130)], 7, (120, 130, 140))
        tp.poly([(62, 130), (106, 130), (118, 148), (50, 148)], fill=(150, 160, 170), outline=B, w=4)
        for i in range(6):
            for j in range(4):
                y = 156 + ((t * 260 + j * 50 + i * 23) % 196)
                tp.line([(56 + i * 11, y), (56 + i * 11, min(356, y + 17))], 3, (130, 190, 220))
        pts = [(226 + i * 10.5, 356 - 7 * (i % 2) ) for i in range(21)]
        cv = [(226, 106)] + [(226 + i * 10.5, 106) for i in range(21)] + pts[::-1]
        tp.poly(cv, fill=(246, 226, 180), outline=B, w=3)
        for i in range(1, 20, 2):
            dx = 4 * math.sin(t * 1.6 + i)
            tp.line([(226 + i * 10.5, 108), (226 + i * 10.5 + dx, 230), (226 + i * 10.5, 348)], 4, (226, 200, 150))
        if k == 0:
            z = P.giro(332, 226, 1, -6 + 2 * math.sin(t * 2))
            tp.poly([z(-92, -54), z(92, -54), z(92, 54), z(-92, 54)], fill=WHITE, outline=(206, 40, 44), w=7)
            tp.text(*z(0, -20), "SIN", "arialblack", 33, (206, 40, 44))
            tp.text(*z(0, 20), "MÚSICA", "arialblack", 33, (206, 40, 44))
        else:
            s = math.sin(t * 9)
            tp.rect(190, 300, 436, 318, fill=(130, 84, 56), outline=B, w=4)
            for x in (206, 420):
                tp.line([(x, 318), (x, 358)], 9, B)
            P.monigote(tp, 318, 298, 1.06, (60, 66, 84), pelo=(90, 76, 70), brazos=(20, 34), boca=0.0, borde=B)
            tp.rect(222, 270, 414, 302, fill=(252, 248, 236), outline=B, w=4)
            for i in range(4):
                tp.line([(230, 277 + i * 6), (406, 277 + i * 6)], 1.4, (150, 140, 130))
            n = int(t * 5) % 12
            for i in range(n):
                tp.circle(238 + i * 14, 278 + (i * 7) % 17, 3.6, fill=B)
            px = 240 + n * 14
            tp.line([(px, 284), (px + 20 + 3 * s, 252)], 5, (206, 40, 44))
    else:
        for i in range(12):
            a = i * math.pi / 6 + 0.13
            r1 = 128 + 12 * math.sin(t * 22 + i)
            x1, y1 = 243 + 1.2 * r1 * math.cos(a), 221 + r1 * math.sin(a)
            tp.poly([(243 + 60 * math.cos(a - 0.09), 221 + 60 * math.sin(a - 0.09)), (min(442, max(44, x1)), min(356, max(86, y1))), (243 + 60 * math.cos(a + 0.09), 221 + 60 * math.sin(a + 0.09))], fill=(214, 60, 60) if i % 2 else (60, 50, 60))
        c = (t * 2.6) % 1
        for x, y, an, e in ((128, 236, -24, 0.86), (243, 214, 0, 1.0), (358, 236, 24, 0.86)):
            z = P.giro(x, y + 3 * math.sin(t * 30), e, an)
            tp.poly(P.suave([z(-24, -46), z(-34, -24), z(-20, -2), z(-38, 26), z(-34, 56), z(0, 66), z(34, 56), z(38, 26), z(20, -2), z(34, -24), z(24, -46), z(0, -52)]), fill=(176, 88, 44), outline=B, w=5)
            tp.poly([z(-6, -48), z(6, -48), z(5, -118), z(-5, -118)], fill=(60, 40, 34), outline=B, w=3)
            tp.circle(*z(0, -122), 7, fill=(176, 88, 44), outline=B, w=3)
            for d in (-1, 1):
                tp.line([z(d * 14, 4), z(d * 16, 22)], 3.5, B)
            for i in range(4):
                tp.line([z(-4.5 + i * 3, 44), z(-3 + i * 2, -116)], 1.3, (250, 230, 200))
            q = -46 + 92 * c
            tp.line([z(-62 + q * 0.7, 26), z(62 + q * 0.7, 8)], 6.5, B)
            tp.line([z(-62 + q * 0.7, 26), z(62 + q * 0.7, 8)], 3, (246, 236, 210))
""",size=66,sfx="boom",tit="La escena de terror más famosa casi sale muda 🚿🎻",alts=("El músico que desobedeció a Hitchcock","Los violines que suenan como gritos"),
 desc="Alfred Hitchcock quería que la escena de la ducha de Psicosis (1960) no tuviera música. Bernard Herrmann la compuso igual, solo con instrumentos de cuerda, y cuando el director la escuchó cambió de idea. Hoy es una de las músicas más reconocibles del cine.",q="¿Qué música te da miedo a vos?",tags="#psicosis #hitchcock #violin #musicadecine #curiosidadesdeguitarra",tt={"c":"compositor","v":"violines"})
