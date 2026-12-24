v(573,"La música que ningún humano puede tocar","azul","pop",
 "¡Esta música no la puede tocar ningún ser humano! Conlon Nancarrow componía ritmos tan enredados que los pianistas se rendían. Entonces se consiguió una pianola, y en la Ciudad de México perforó los rollos de papel a mano, agujerito por agujerito. ¡Más de cincuenta estudios para un piano que toca solo! ¿Vos te animarías a intentarlo?",
 ["ESTA MÚSICA","NO LA PUEDE","TOCAR NADIE"],"Conlon","humano","¡NINGUNO!",
 [(None,91),("Mexico",116),("cincuenta",80)],[(None,"señala"),("humano","susto"),("Conlon","explica"),("Entonces","explica"),("cincuenta","festeja"),("animarias","señala")],
 [("Conlon","Entonces","CONLON NANCARROW:","PIANISTAS RENDIDOS"),("Entonces","Mas de","PERFORÓ LOS ROLLOS","UNO POR UNO"),("Mas de","Vos te","MÁS DE 50 ESTUDIOS","PARA PIANOLA")],
 ("Vos te","¿Te animarías","a intentarlo?"),"izq","circulo","notas","""
    k = P.fase(t, TT, ("r", "s"), 2.3)
    B = (26, 32, 50)
    P.tit(tp, w, ("¡ME RINDO!", "AGUJERITO x AGUJERITO", "¡TOCA SOLO!")[k], AC, m=36)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(255, 226, 180))
        tp.rect(28, 326, 452, 360, fill=(170, 110, 74))
        s = math.sin(t * 7)
        P.figura(tp, 240, 350, 0.94, (60, 66, 96), pelo=(120, 80, 50), brazos=(134 + 8 * s, 134 - 8 * s), codos=(10, 10), boca=-1.0, falda=None, largo=False, pant=(50, 50, 70), borde=B)
        tp.rect(48, 292, 432, 356, fill=(60, 44, 44), outline=B, w=5, r=6)
        P.teclado(tp, 58, 300, 422, 350, 16, [int(t * 9) % 16, int(t * 13 + 5) % 16, int(t * 7 + 9) % 16], AC, B)
        for i in range(12):
            a = t * 2.4 + i * math.pi / 6
            r = 62 + 26 * math.sin(i * 2.4)
            P.nota(tp, 240 + (r + 56) * 1.25 * math.cos(a), min(276, max(146, 206 + r * 0.72 * math.sin(a))), 0.72, ((236, 90, 70), (70, 130, 200), (60, 160, 110))[i % 3])
        for d in (-1, 1):
            u = (t * 1.3 + d * 0.25) % 1
            tp.ellipse(240 + d * (34 + 20 * u) - 4, 178 + 24 * u, 240 + d * (34 + 20 * u) + 4, 190 + 24 * u, fill=(110, 190, 240), outline=B, w=2)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(190, 150, 110))
        for i in range(6):
            tp.line([(28, 110 + i * 46), (452, 112 + i * 46)], 2.5, (172, 130, 92))
        tp.rect(44, 116, 436, 316, fill=(252, 244, 222), outline=B, w=4)
        for x in (52, 428):
            for i in range(9):
                tp.circle(x, 126 + i * 23, 3.4, fill=(190, 150, 110))
        c = t * 2.6
        n = int(c)
        f = c - n
        for i in range(max(0, n - 60), n + 1):
            q = i % 60
            gx, gy = q % 12, (q * 7) % 9
            x, y = 76 + gx * 28, 132 + gy * 21
            if i < n or f > 0.5:
                tp.rect(x - 9, y - 4, x + 9, y + 4, fill=(120, 80, 54), r=4)
        q = n % 60
        x, y = 76 + (q % 12) * 28, 132 + ((q * 7) % 9) * 21
        h = 26 * abs(math.cos(math.pi * f))
        tp.line([(x, y - h), (x + 12, y - h - 44)], 13, B)
        tp.line([(x, y - h), (x + 12, y - h - 44)], 7, (200, 206, 216))
        tp.line([(x + 14, max(96, y - h - 52)), (min(440, x + 62), max(100, y - h - 26))], 24, B)
        tp.line([(x + 14, max(96, y - h - 52)), (min(440, x + 62), max(100, y - h - 26))], 17, (238, 194, 158))
        tp.text(240, 339, "UN SOLO ROLLO = MESES DE TRABAJO" if False else "CADA AGUJERO ES UNA NOTA", "arialblack", 16.5, B)
    else:
        tp.rect(28, 82, 452, 360, fill=(120, 200, 190))
        tp.rect(28, 334, 452, 360, fill=(160, 110, 80))
        tp.rect(82, 98, 398, 346, fill=(142, 84, 54), outline=B, w=5, r=8)
        tp.rect(70, 250, 410, 292, fill=(120, 68, 44), outline=B, w=5, r=5)
        tp.rect(172, 112, 308, 232, fill=(60, 40, 34), outline=B, w=4, r=5)
        tp.rect(186, 124, 294, 220, fill=(252, 244, 222))
        for i in range(34):
            y = 126 + (i * 37 + t * 70) % 92
            x = 194 + (i * 29) % 88
            tp.rect(x, y, x + 5, min(219, y + 6 + (i * 5) % 12), fill=(120, 80, 54))
        for y in (124, 220):
            tp.rect(180, y - 6, 300, y + 6, fill=(200, 206, 216), outline=B, w=3, r=5)
        P.teclado(tp, 82, 256, 398, 290, 18, [int(t * f_ + i * 3) % 18 for i, f_ in enumerate((9, 13, 7, 17, 11, 5))], AC, B)
        for x in (100, 380):
            tp.line([(x, 294), (x, 344)], 12, B)
        for d in (-1, 1):
            P.notas(tp, t * 1.6 + d, 240 + d * 120 - 30, 240 + d * 120 + 40, 122, 236, 4, WHITE if d > 0 else (255, 226, 120), 0.95)
""",size=68,sfx="magia",tit="La música que ningún humano puede tocar 🎹🤖",alts=("Los pianistas se rindieron… y él hizo que toque solo","Compuso con una perforadora"),
 desc="Conlon Nancarrow (1912-1997) vivía en Ciudad de México y escribía ritmos tan complejos que nadie los podía tocar. Se compró una máquina de perforar y creó más de cincuenta estudios para pianola, un piano que toca solo leyendo rollos de papel.",q="¿Te animarías a intentarlo?",tags="#piano #pianola #nancarrow #musica #curiosidadesdeguitarra",tt={"r":"pianola","s":"Mas de"})

v(574,"La primera rocola se escuchaba por un tubo","oro","blues",
 "¡La primera rocola se escuchaba por un tubo en la oreja! En mil ochocientos ochenta y nueve, Louis Glass puso en un bar de San Francisco un fonógrafo de Edison que andaba con monedas. Tenía cuatro tubos: para escuchar, cada uno ponía la suya. ¡Y había un solo tema por día! ¿Qué canción pondrías vos?",
 ["LA PRIMERA","ROCOLA IBA","EN LA OREJA"],"ochocientos","tubo","¡POR UN TUBO!",
 [(None,120),("San Francisco",130),("un solo tema",83)],[(None,"señala"),("tubo","susto"),("ochocientos","explica"),("cuatro tubos","explica"),("un solo tema","festeja"),("pondrias","señala")],
 [("ochocientos","cuatro tubos","LOUIS GLASS, 1889,","SAN FRANCISCO"),("cuatro tubos","un solo tema","4 TUBOS,","4 MONEDAS"),("un solo tema","Que cancion","UN SOLO TEMA","PARA TODOS")],
 ("Que cancion","¿Qué canción","pondrías vos?"),"der","persiana","luces","""
    k = P.fase(t, TT, ("c", "c"), 2.6) and 1
    B = (34, 24, 16)
    P.tit(tp, w, "¡CADA UNO LA SUYA!" if k else "¿SE ESCUCHA?", AC, m=36)
    tp.rect(34, 82, 446, 360, fill=(110, 60, 44))
    for i in range(9):
        tp.line([(34 + i * 52, 82), (34 + i * 52, 300)], 3, (92, 48, 36)) if i else None
    tp.rect(34, 312, 446, 360, fill=(70, 42, 34))
    tp.rect(182, 236, 298, 352, fill=(180, 116, 66), outline=B, w=5, r=6)
    tp.rect(196, 270, 284, 340, fill=(150, 92, 52), outline=B, w=3, r=4)
    tp.text(240, 254, "5 CTVS." if False else "MONEDAS", "arialblack", 14, B)
    tp.rect(216, 288, 264, 296, fill=B, r=3)
    tp.rect(196, 208, 284, 236, fill=(206, 150, 84), outline=B, w=4, r=4)
    tp.rect(204, 164, 276, 206, fill=(236, 200, 110), outline=B, w=4, r=7)
    for i in range(9):
        x = 208 + ((i * 7.6 + t * 20) % 64)
        tp.line([(x, 167), (x, 203)], 2, (196, 146, 60))
    tp.line([(276, 186), (292, 186)], 5, B)
    a = t * 5
    tp.line([(292, 186), (292 + 10 * math.cos(a), 186 + 10 * math.sin(a))], 5, B)
    gente = ((78, (90, 130, 190), (70, 50, 40), (60, 44, 40)), (142, (200, 90, 80), (40, 30, 30), None), (338, (110, 160, 110), (120, 80, 50), (90, 60, 44)), (402, (190, 150, 210), (190, 120, 60), None))
    n = 4 if not k else (min(4, 1 + int((t - TT["c"]) / 0.34)) if TT else 1 + int(t * 2) % 4)
    for i, (x, ro, pe, so) in enumerate(gente):
        on = i < n
        b = 3 * math.sin(t * 6 + i) if on else 0
        d = 1 if x < 240 else -1
        hx, hy = x + d * 17 + b * 0.4, 222 + (14 if i in (1, 2) else 0)
        P.figura(tp, x, 354, 0.76 if i in (0, 3) else 0.7, ro, pelo=pe, brazos=(20, 20), boca=0.8 if on else -0.4, falda="larga" if so is None else None, largo=so is None, pant=(60, 56, 70), sombrero=so, gira=b, borde=B)
        pts = [(240 + d * -0 + (hx - 240) * q / 12, 186 - 30 * math.sin(math.pi * q / 12) + (hy - 186) * q / 12) for q in range(13)]
        tp.line(pts, 8, B)
        tp.line(pts, 4, (226, 120, 80) if on else (120, 110, 104))
        tp.circle(hx, hy, 6, fill=(60, 50, 50), outline=B, w=2)
        if on:
            P.notas(tp, t + i, x - 24, x + 24, 126, 176, 1, (255, 224, 120), 0.75)
        if k and i < n:
            u = min(1, ((t - TT["c"] - i * 0.34) / 0.3)) if TT else (t * 2) % 1
            if 0 <= u < 1:
                tp.circle(x + (240 - x) * u, 250 + 40 * u - 60 * math.sin(math.pi * u), 9, fill=(250, 214, 90), outline=B, w=2)
    tp.rect(172, 92, 308, 128, fill=(250, 236, 200), outline=B, w=4, r=8)
    tp.text(240, 110, "%d × 5 CTVS." % n if k else "AÑO 1889", "arialblack", 18, (160, 60, 40))
""",size=70,sfx="chime",tit="La primera rocola se escuchaba con un tubo en la oreja 🎶🪙",alts=("Cuatro personas, cuatro tubos, un solo tema","La abuela de todas las rocolas"),
 desc="El 23 de noviembre de 1889, Louis Glass estrenó en el bar Palais Royal de San Francisco un fonógrafo Edison que funcionaba con monedas de cinco centavos. Tenía cuatro tubos para la oreja, uno por cliente, y un solo cilindro con música, que cambiaban cada tanto.",q="¿Qué canción pondrías vos en una rocola?",tags="#rocola #historiadelamusica #edison #retro #curiosidadesdeguitarra",tt={"c":"cuatro tubos"})

v(575,"El acordeón que le ganó al diablo","violeta","folk",
 "¡Cuenta la leyenda que este hombre venció al diablo con un acordeón! Francisco el Hombre volvía de noche en su burro, tocando por los caminos de La Guajira, cuando otro acordeón le contestó. ¡Era el diablo, y tocaba mejor! Entonces Francisco cantó el Credo al revés, y el diablo salió corriendo. ¿Conocías esta leyenda del vallenato?",
 ["LE GANÓ AL","DIABLO CON UN","ACORDEÓN"],"Francisco","diablo","¡AL DIABLO!",
 [(None,94),("contesto",85),("Credo",157)],[(None,"señala"),("diablo","susto"),("Francisco","explica"),("contesto","explica"),("Credo","festeja"),("Conocias","señala")],
 [("Francisco","contesto","FRANCISCO EL HOMBRE,","LA GUAJIRA"),("contesto","Credo","LE CONTESTÓ","OTRO ACORDEÓN"),("Credo","Conocias","¡EL CREDO","AL REVÉS!")],
 ("Conocias","¿Conocías esta","leyenda?"),"izq","fundido","notas","""
    k = P.fase(t, TT, ("o", "c"), 2.3)
    B = (20, 14, 30)
    P.tit(tp, w, ("DE NOCHE Y EN BURRO", "¿QUIÉN ANDA AHÍ?", "¡PATITAS PARA QUÉ!")[k], AC, m=35)
    tp.rect(34, 82, 446, 360, fill=(46, 40, 96))
    tp.circle(372, 132, 33, fill=(255, 240, 200))
    for i in range(20):
        tp.circle(46 + (i * 89) % 390, 90 + (i * 47) % 130, 1.6 + 0.8 * abs(math.sin(t * 2 + i)), fill=(230, 226, 255))
    tp.poly([(34, 268), (120, 238), (210, 262), (310, 232), (446, 262), (446, 360), (34, 360)], fill=(70, 60, 110))
    tp.rect(34, 300, 446, 360, fill=(130, 90, 90))
    def cactus(x, y, s):
        for g, col in ((22, B), (14, (60, 130, 100))):
            tp.line([(x, y), (x, y - 74 * s)], g * s, col)
            tp.line([(x, y - 30 * s), (x - 24 * s, y - 30 * s), (x - 24 * s, y - 54 * s)], g * 0.8 * s, col)
            tp.line([(x, y - 40 * s), (x + 22 * s, y - 40 * s), (x + 22 * s, y - 62 * s)], g * 0.8 * s, col)
    def fuelle(x, y, s, a, c1, c2):
        q = (30 + 16 * a) * s
        tp.poly([(x - q, y - 24 * s), (x + q, y - 24 * s), (x + q, y + 24 * s), (x - q, y + 24 * s)], fill=(250, 240, 230), outline=B, w=3)
        for i in range(1, 8):
            tp.line([(x - q + 2 * q * i / 8, y - 24 * s), (x - q + 2 * q * i / 8, y + 24 * s)], 3, c2)
        for d in (-1, 1):
            tp.rect(x + d * q - 10 * s, y - 29 * s, x + d * q + 10 * s, y + 29 * s, fill=c1, outline=B, w=4, r=4)
            for i in range(3):
                tp.circle(x + d * q, y - 16 * s + i * 16 * s, 3.6 * s, fill=WHITE)
    cactus(64, 312, 0.9)
    a = math.sin(t * 4)
    if k < 2:
        bx = 150 + 4 * math.sin(t * 1.4)
        y = 336 - 3 * abs(math.sin(t * 4))
        for i, dx in enumerate((-46, -30, 34, 50)):
            q = 9 * math.sin(t * 4 + i * math.pi / 2) if k == 0 else 0
            tp.line([(bx + dx, y - 48), (bx + dx + q, 350)], 13, B)
            tp.line([(bx + dx, y - 48), (bx + dx + q, 348)], 7, (150, 136, 140))
        tp.ellipse(bx - 64, y - 88, bx + 64, y - 34, fill=(150, 136, 140), outline=B, w=5)
        tp.line([(bx + 46, y - 66), (bx + 80, y - 104)], 33, B)
        tp.line([(bx + 46, y - 66), (bx + 80, y - 104)], 24, (150, 136, 140))
        for d in (0, 13):
            tp.poly([(bx + 70 + d, y - 114), (bx + 66 + d, y - 154), (bx + 82 + d, y - 116)], fill=(150, 136, 140), outline=B, w=4)
        tp.ellipse(bx + 66, y - 126, bx + 122, y - 88, fill=(150, 136, 140), outline=B, w=5)
        tp.ellipse(bx + 100, y - 114, bx + 126, y - 88, fill=(206, 190, 190), outline=B, w=3)
        tp.circle(bx + 88, y - 112, 4.4, fill=B)
        tp.line([(bx - 62, y - 66), (bx - 82, y - 40 + 5 * a)], 6, B)
        P.monigote(tp, bx - 8, y - 48, 0.86, (240, 236, 226), pelo=(40, 30, 30), piel=(160, 110, 80), brazos=(40, 40), boca=0.6 if k == 0 else 0.2, borde=B)
        tp.ellipse(bx - 44, y - 164, bx + 28, y - 150, fill=(236, 206, 140), outline=B, w=4)
        tp.ellipse(bx - 26, y - 180, bx + 10, y - 154, fill=(236, 206, 140), outline=B, w=4)
        fuelle(bx - 8, y - 88, 0.72, a, (206, 60, 60), (206, 60, 60))
        P.notas(tp, t, 70, 220, 170, 116, 3, (255, 214, 110), 0.9)
    if k == 1:
        x, y = 366, 346
        for r_ in (74, 60):
            tp.circle(x, y - 84, r_ + 4 * a, fill=(120, 40, 70) if r_ > 70 else (170, 50, 66))
        P.monigote(tp, x, y, 1.04, (150, 26, 40), pelo=(40, 14, 24), piel=(226, 74, 60), brazos=(44, 44), boca=0.8, borde=B)
        for d in (-1, 1):
            tp.poly([(x + d * 10, y - 142), (x + d * 24, y - 146), (x + d * 25, y - 172)], fill=(250, 236, 200), outline=B, w=3)
        fuelle(x, y - 52, 0.86, -a, (40, 20, 30), (150, 26, 40))
        P.notas(tp, t * 1.4, 290, 440, 170, 120, 3, (255, 110, 90), 1.0)
    if k == 2:
        u = ((t - TT["c"]) if TT else (t % 2.3)) / 1.6
        x = min(470, 250 + 190 * max(0, u - 0.25))
        s = math.sin(t * 6)
        P.figura(tp, 134, 350, 1.02, (240, 236, 226), pelo=(40, 30, 30), piel=(160, 110, 80), brazos=(44, 44), codos=(50, 50), boca=0.9, falda=None, largo=False, pant=(240, 236, 226), sombrero=(236, 206, 140), borde=B)
        fuelle(134, 268, 0.92, a, (206, 60, 60), (206, 60, 60))
        if x < 416:
            P.monigote(tp, x, 344 - 8 * abs(s), 0.86, (150, 26, 40), pelo=(40, 14, 24), piel=(226, 74, 60), brazos=(130, 130), boca=-0.9, borde=B)
            for d in (-1, 1):
                tp.poly([(x + d * 8, 224 - 8 * abs(s)), (x + d * 20, 221 - 8 * abs(s)), (x + d * 21, 199 - 8 * abs(s))], fill=(250, 236, 200), outline=B, w=3)
        for i in range(5):
            q = min(420, x - 46 - i * 26)
            if q > 214:
                tp.circle(q, 340 - (i % 2) * 6, 13 - i * 1.6, fill=(226, 206, 206))
        for i, l in enumerate("OERC"):
            v_ = (t * 0.6 + i * 0.2) % 1
            tp.text(200 + i * 40 + 14 * v_, 150 + (i % 2) * 24 - 10 * v_, l, "arialblack", 34, (255, 226, 120))
""",size=68,sfx="boom",tit="El acordeón que le ganó al diablo 🪗😈",alts=("La leyenda de Francisco el Hombre","Cantó el Credo al revés y el diablo huyó"),
 desc="Es la leyenda más famosa del vallenato: Francisco Moscote, juglar de La Guajira (Colombia), se cruzó de noche con el diablo, que tocaba el acordeón mejor que él, y lo venció cantando el Credo al revés. Hay historiadores que creen que el duelo fue con otro acordeonero de carne y hueso.",q="¿Conocías esta leyenda del vallenato?",tags="#vallenato #acordeon #colombia #leyendas #curiosidadesdeguitarra",tt={"o":"contesto","c":"Credo"})

v(576,"Blackbird salió de un tema de Bach","pizarra","folk",
 "¡Blackbird salió de una pieza de Bach que a los Beatles no les salía! De chicos, Paul McCartney y George Harrison querían lucirse con una bourrée, y siempre se trababan. Años después, Paul tomó esa idea de tocar el bajo y la melodía juntos, y nació Blackbird. La escribió pensando en la lucha por los derechos civiles. ¿Vos la intentaste?",
 ["BLACKBIRD ES","UN TEMA DE BACH","QUE NO LES SALÍA"],"De chicos","Bach","¿¡DE BACH!?",
 [(None,99),("Anos",101),("lucha",119)],[(None,"señala"),("Bach","susto"),("De chicos","explica"),("bajo","explica"),("nacio","festeja"),("intentaste","señala")],
 [("De chicos","Anos","PAUL Y GEORGE:","«¡OTRA VEZ!»"),("Anos","La escribio","BAJO Y MELODÍA","A LA VEZ"),("La escribio","Vos la","POR LOS DERECHOS","CIVILES")],
 ("Vos la","¿Vos la","intentaste?"),"der","barrido","notas","""
    k = P.fase(t, TT, ("b", "l"), 2.3)
    P.tit(tp, w, ("¡PIFIADA!", "DOS COSAS A LA VEZ", "TOMÁ TUS ALAS")[k], AC, m=38)
    if k == 0:
        s = math.sin(t * 5)
        for x, ro, pe, d in ((116, (190, 110, 90), (90, 60, 44), 0), (302, (110, 150, 190), (60, 44, 38), 1.4)):
            P.figura(tp, x, 356, 0.98, ro, pelo=pe, brazos=(0, 0), boca=-0.8, falda=None, largo=False, pant=(80, 86, 100), guita="criolla" if d else "acustica", gira=2 * math.sin(t * 3 + d), borde=(20, 32, 30))
        for i in range(6):
            u = (t * 0.7 + i / 6) % 1
            x, y = 210 + 26 * math.sin(i * 2.1), 200 - 74 * u
            if i % 2:
                tp.line([(x - 9, y - 9), (x + 9, y + 9)], 5, (255, 130, 110))
                tp.line([(x - 9, y + 9), (x + 9, y - 9)], 5, (255, 130, 110))
            else:
                P.nota(tp, x, y + 10, 0.8, TIZA)
        tp.rect(162, 268, 256, 352, fill=(244, 238, 220), outline=(20, 32, 30), w=4)
        tp.text(209, 284, "BACH", "arialblack", 17, (60, 50, 44))
        for i in range(4):
            tp.line([(172, 300 + i * 13), (246, 300 + i * 13)], 2.5, (150, 140, 124))
    elif k == 1:
        x0, x1 = 44, 436
        for i in range(6):
            g = 2 + i * 0.9
            on = i in (1, 4)
            am = 6 * math.exp(-3.2 * ((t * 2.2) % 1)) if on else 0
            pts = [(x0 + (x1 - x0) * q / 40, 130 + i * 26 + am * math.sin(math.pi * q / 40) * math.sin(t * 70)) for q in range(41)]
            tp.line(pts, g + (2 if on else 0), (AC if i == 1 else (140, 220, 255)) if on else (120, 140, 134))
        for f_ in range(6):
            tp.line([(76 + f_ * 72, 124), (76 + f_ * 72, 266)], 4, (150, 170, 160))
        c = int(t * 2.2) % 4
        for col, y, xs in (((140, 220, 255), 234, (112, 184, 256, 328)), (AC, 156, (112, 184, 256, 328))):
            x = xs[c]
            tp.circle(x, y, 15, fill=col, outline=(20, 32, 30), w=4)
        tp.line([(112 + 72 * c, 170), (112 + 72 * c, 219)], 3, TIZA)
        tp.text(130, 298, "MELODÍA", "arialblack", 22, AC)
        tp.text(130, 332, "BAJO", "arialblack", 22, (140, 220, 255))
        P.notas(tp, t, 230, 420, 292, 350, 4, TIZA, 0.9)
    else:
        for i in range(9):
            a = math.pi + math.pi * i / 8
            r = 66 + 8 * math.sin(t * 3 + i)
            tp.line([(240 + 70 * math.cos(a), 330 + 70 * math.sin(a)), (240 + (76 + r) * math.cos(a), 330 + (76 + r) * math.sin(a))], 6, (255, 206, 110))
        tp.arc(240, 330, 58, 180, 360, 9, (255, 206, 110))
        tp.line([(40, 334), (440, 334)], 5, TIZA)
        al = math.sin(t * 6)
        x, y = 240 + 14 * math.sin(t * 1.2), 196 + 8 * math.sin(t * 2)
        for d in (-1, 1):
            tp.poly(P.suave([(x + d * 12, y - 10), (x + d * 54, y - 44 - 30 * al), (x + d * 128, y - 34 - 52 * al), (x + d * 104, y - 6 - 34 * al), (x + d * 88, y + 6 - 24 * al), (x + d * 62, y + 12 - 12 * al), (x + d * 14, y + 20)]), fill=(24, 28, 34), outline=TIZA, w=4)
        tp.poly(P.suave([(x - 17, y - 14), (x, y - 34), (x + 17, y - 14), (x + 15, y + 22), (x + 22, y + 56), (x, y + 48), (x - 22, y + 56), (x - 15, y + 22)]), fill=(24, 28, 34), outline=TIZA, w=4)
        tp.circle(x, y - 32, 16, fill=(24, 28, 34), outline=TIZA, w=4)
        tp.poly([(x - 5, y - 30), (x + 5, y - 30), (x, y - 16)], fill=(255, 190, 70), outline=(20, 32, 30), w=2)
        for d in (-1, 1):
            tp.circle(x + d * 6, y - 36, 2.8, fill=WHITE)
        P.notas(tp, t, 60, 130, 260, 320, 2, TIZA, 0.9)
        P.notas(tp, t + 1, 350, 420, 260, 320, 2, TIZA, 0.9)
""",size=60,sfx="magia",tit="Blackbird salió de una pieza de Bach que no les salía 🐦‍⬛🎸",alts=("La bourrée que Paul y George nunca pudieron tocar","Dos chicos trabados y una obra maestra"),
 desc="Paul McCartney contó que de chicos, con George Harrison, intentaban tocar la Bourrée en mi menor de Bach para lucirse, y que nunca les salía bien. De ahí sacó la idea de Blackbird (1968), que dedicó a las personas que luchaban por los derechos civiles en Estados Unidos.",q="¿Intentaste tocarla alguna vez?",tags="#blackbird #thebeatles #bach #guitarraacustica #curiosidadesdeguitarra",tt={"b":"Anos","l":"La escribio"})

v(577,"La música que nació frenando una polca","rojo","vals",
 "¡La música más romántica de Paraguay nació en una banda de policías! José Asunción Flores era un chico pobre que lustraba zapatos, y aprendió música ahí. En mil novecientos veinticinco agarró una polca antigua y la frenó, hasta que empezó a sonar a nostalgia. ¡Era la guarania! Hoy es patrimonio de la humanidad. ¿Conocés alguna?",
 ["FRENÓ UNA POLCA","Y CREÓ LA MÚSICA","DE UN PAÍS"],"Flores","policias","¿¡POLICÍAS!?",
 [(None,97),("polca",98),("guarania",127)],[(None,"señala"),("policias","susto"),("Flores","explica"),("polca","explica"),("guarania","festeja"),("Conoces","señala")],
 [("Flores","polca","JOSÉ ASUNCIÓN","FLORES"),("polca","guarania","1925: FRENÓ","UNA POLCA"),("guarania","Conoces","LA GUARANIA,","DE PARAGUAY")],
 ("Conoces","¿Conocés alguna","guarania?"),"izq","persiana","notas","""
    k = P.fase(t, TT, ("p", "g"), 2.3)
    B = (54, 20, 26)
    P.tit(tp, w, ("¡A LA BANDA!", "¡MÁS LENTO!", "ALMA PARAGUAYA")[k], AC, m=38)
    if k == 0:
        tp.rect(40, 82, 446, 360, fill=(250, 224, 170))
        tp.rect(40, 316, 446, 360, fill=(190, 130, 90))
        s = math.sin(t * 8)
        P.monigote(tp, 122, 350, 0.9, (150, 170, 120), pelo=(36, 28, 26), piel=(170, 116, 82), brazos=(50 + 12 * s, 40 - 12 * s), boca=0.6, borde=B)
        tp.rect(160, 318, 214, 350, fill=(160, 100, 60), outline=B, w=4, r=4)
        tp.poly(P.suave([(168, 316), (170, 288), (190, 288), (194, 300), (224, 306), (226, 318)]), fill=(40, 34, 40), outline=B, w=3)
        tp.line([(180 + 14 * s, 292), (196 + 14 * s, 286)], 10, (236, 90, 70))
        for i, x in enumerate((272, 332, 392)):
            y = 350 - 3 * abs(math.sin(t * 5 + i))
            P.figura(tp, x, y, 0.8, (50, 70, 120), pelo=(36, 28, 26), piel=(190, 136, 100), brazos=(20, 20), codos=(60, 60), falda=None, largo=False, pant=(50, 70, 120), borde=B, sombrero=None)
            tp.rect(x - 22, y - 172, x + 22, y - 152, fill=(50, 70, 120), outline=B, w=3, r=4)
            tp.rect(x - 25, y - 155, x + 25, y - 148, fill=B, r=2)
            tp.circle(x, y - 162, 4.6, fill=(255, 214, 90))
            P.trompeta(tp, x - 4, y - 96, 0.36, (255, 206, 90), B, -8)
        P.notas(tp, t, 250, 440, 180, 116, 5, (206, 60, 50), 0.9)
    elif k == 1:
        tp.rect(40, 82, 446, 360, fill=(250, 214, 150))
        q = min(1, max(0, (t - TT["p"] - 0.3) / 1.6)) if TT else min(1, (t % 2.3) / 1.6)
        an = -40 - 100 * q if False else 220 - 0 * q
        cx, cy, r = 150, 246, 92
        tp.circle(cx, cy, r, fill=WHITE, outline=B, w=7)
        for i in range(9):
            a = math.radians(150 + i * 30)
            tp.line([(cx + (r - 16) * math.cos(a), cy + (r - 16) * math.sin(a)), (cx + (r - 5) * math.cos(a), cy + (r - 5) * math.sin(a))], 5, (206, 50, 50) if i > 5 else B)
        a = math.radians(350 - 160 * q + 3 * math.sin(t * 14))
        tp.line([(cx, cy), (cx + (r - 24) * math.cos(a), cy + (r - 24) * math.sin(a))], 9, (206, 50, 50))
        tp.circle(cx, cy, 11, fill=B)
        tp.text(cx, cy + 50, "POLCA" if q < 0.6 else "GUARANIA", "arialblack", 21 if q < 0.6 else 17, B)
        am = 34
        fr = 0.10 - 0.066 * q
        pts = [(268 + i * 2, 178 + am * math.sin(i * fr * 2 + t * (12 - 9 * q))) for i in range(83)]
        tp.line(pts, 13, B)
        tp.line(pts, 7, (206, 50, 50))
        n = 6 - int(4 * q)
        for i in range(n):
            P.nota(tp, 280 + i * (150 / max(1, n)), 334 - 8 * abs(math.sin(t * (9 - 6 * q) + i)), 1.0 + 0.4 * q, B)
    else:
        tp.rect(40, 82, 446, 360, fill=(70, 60, 120))
        tp.circle(360, 150, 40, fill=(255, 240, 200))
        for i in range(16):
            tp.circle(50 + (i * 89) % 390, 90 + (i * 41) % 90, 1.8, fill=(240, 236, 255))
        tp.rect(40, 250, 446, 312, fill=(90, 110, 170))
        for i in range(6):
            x = 320 + 18 * math.sin(t * 2 + i)
            tp.line([(x, 258 + i * 9), (x + 60 - i * 4, 258 + i * 9)], 4, (255, 240, 200))
        tp.rect(40, 306, 446, 360, fill=(60, 90, 80))
        s = math.sin(t * 2.2)
        # arpa paraguaya
        z = P.giro(176, 344, 1.0, 0)
        tp.poly([z(-56, 0), z(56, 0), z(18, -168), z(-4, -168)], fill=(150, 90, 50), outline=B, w=5)
        tp.line(P.suave([z(-2, -172), z(-40, -196), z(-78, -178), z(-96, -190)]), 15, B)
        tp.line(P.suave([z(-2, -172), z(-40, -196), z(-78, -178), z(-96, -190)]), 8, (196, 126, 70))
        tp.line([z(-94, -190), z(-60, 0)], 12, B)
        tp.line([z(-94, -190), z(-60, 0)], 6, (196, 126, 70))
        for i in range(9):
            u = i / 8
            v_ = 1.8 * math.sin(t * 26 + i) if int(t * 5) % 9 == i else 0
            tp.line([z(-88 + 78 * u + v_, -184 + 8 * math.sin(math.pi * u * 2)), z(-46 + 56 * u, -10 - 90 * u)], 1.8, (255, 244, 210))
        P.figura(tp, 286, 350, 1.0, (250, 246, 236), pelo=(36, 28, 26), piel=(190, 136, 100), brazos=(70 + 6 * s, 30), codos=(16, 40), boca=0.4, falda=None, largo=False, pant=(40, 40, 60), faja=(206, 50, 50), borde=B)
        P.notas(tp, t * 0.6, 200, 430, 110, 220, 4, (255, 214, 130), 1.1)
""",size=60,sfx="chime",tit="Frenó una polca y nació la música de un país 🇵🇾🎶",alts=("El lustrabotas que inventó la guarania","La música que nació en una banda de policías"),
 desc="José Asunción Flores creció en un barrio humilde de Asunción, lustraba zapatos y entró de chico a la Banda de la Policía, donde aprendió música. En 1925, probando arreglos sobre una polca antigua, creó la guarania. En 2024 la Unesco la declaró patrimonio de la humanidad.",q="¿Conocés alguna guarania?",tags="#guarania #paraguay #folklore #arpa #curiosidadesdeguitarra",tt={"p":"polca","g":"guarania"})

v(578,"La trompeta de Star Wars, en su primer día","cian","epica",
 "¡La trompeta de Star Wars la grabó un hombre en su primer día de trabajo! Maurice Murphy acababa de entrar a la Orquesta Sinfónica de Londres. Y lo primero que tuvo que tocar fue esa entrada, con notas altísimas. John Williams contó que fue lo primero que le escuchó. ¡Y quedó para siempre! ¿Cómo fue tu primer día de trabajo?",
 ["STAR WARS: LO","GRABÓ EN SU","PRIMER DÍA"],"Maurice","trabajo","¡PRIMER DÍA!",
 [(None,78),("Londres",91),("Williams",87)],[(None,"señala"),("trabajo","susto"),("Maurice","explica"),("altisimas","explica"),("Y quedo","festeja"),("Como fue","señala")],
 [("Maurice","altisimas","MAURICE MURPHY,","TROMPETISTA"),("altisimas","Y quedo","LO PRIMERO QUE","OYÓ WILLIAMS"),("Y quedo","Como fue","AÑO 1977:","¡PARA SIEMPRE!")],
 ("Como fue","¿Cómo fue tu","primer día?"),"izq","circulo","luces","""
    k = P.fase(t, TT, ("e", "e"), 2.6) and 1
    B = (10, 16, 30)
    P.tit(tp, w, "¡Y SALIÓ REDONDO!" if k else "HOLA, SOY NUEVO…", AC, m=36)
    tp.rect(34, 82, 446, 360, fill=(14, 18, 44))
    for i in range(46):
        v_ = 0.4 + (i % 5) * 0.22
        a = i * 2.399
        r = ((t * 46 * v_ + i * 29) % 240) + 8 if k else 30 + (i * 47) % 200
        x, y = 240 + r * 1.2 * math.cos(a), 214 + r * 0.8 * math.sin(a)
        if 40 < x < 440 and 88 < y < 354:
            if k:
                q = 1 + r * 0.05
                tp.line([(x, y), (min(444, max(36, x + q * 1.2 * math.cos(a))), min(358, max(84, y + q * 0.8 * math.sin(a))))], 2.4, (230, 240, 255))
            else:
                tp.circle(x, y, 1.5 + abs(math.sin(t * 2 + i)), fill=(220, 230, 255))
    if not k:
        tp.rect(34, 316, 446, 360, fill=(110, 74, 56), outline=B, w=4)
        for i, x in enumerate((262, 330, 398)):
            tp.rect(x - 22, 268, x + 22, 326, fill=(120, 40, 50), outline=B, w=3, r=5)
            P.monigote(tp, x, 340, 0.84, (30, 32, 44), pelo=((200, 200, 206), (90, 60, 44), (160, 120, 70))[i], brazos=(26, 26), boca=0.2, borde=B)
            tp.poly([(x - 6, 264), (x + 6, 264), (x, 280)], fill=WHITE)
            tp.circle(x + 7 * math.sin(t * 0.9 + i) - 4, 226, 0.1, fill=B)
        s = math.sin(t * 7)
        P.figura(tp, 120, 348, 1.04, (30, 32, 44), pelo=(110, 74, 46), brazos=(118 + 10 * s, 26), codos=(20, 40), boca=0.5, falda=None, largo=False, pant=(30, 32, 44), borde=B)
        tp.poly([(114, 214), (126, 214), (120, 236)], fill=WHITE)
        for d in (-1, 1):
            tp.poly([(120, 216), (120 + d * 13, 209), (120 + d * 13, 223)], fill=(206, 40, 50), outline=B, w=2)
        tp.rect(136, 236, 172, 256, fill=WHITE, outline=B, w=3, r=3)
        tp.text(154, 246, "NUEVO", "arialblack", 9, (206, 40, 50))
        P.trompeta(tp, 196, 334, 0.42, (255, 206, 90), B, 0)
        for i in range(2):
            u = (t * 1.1 + i * 0.5) % 1
            tp.ellipse(152 + 10 * u - 4, 158 + 26 * u, 152 + 10 * u + 4, 170 + 26 * u, fill=(120, 200, 250), outline=B, w=2)
    else:
        s = math.sin(t * 5)
        P.figura(tp, 118, 356, 1.06, (44, 48, 70), pelo=(110, 74, 46), brazos=(-115, 98), codos=(-5, 70), falda=None, largo=False, pant=(44, 48, 70), borde=B)
        P.trompeta(tp, 226, 172 + 2 * s, 0.86, (255, 214, 90), B, -7)
        for i in range(4):
            u = (t * 0.9 + i / 4) % 1
            tp.arc(340, 158, 24 + 66 * u, -44, 30, 7 - 4 * u, P.lerp3((255, 226, 110), (14, 18, 44), u * 0.8))
        n = int(t * 3) % 5
        for i in range(5):
            on = i <= n
            P.nota(tp, 216 + i * 46, 346 - i * 12 - (6 if i == n else 0), 0.95, (255, 226, 110) if on else (70, 80, 130))
        tp.rect(46, 92, 176, 124, fill=(255, 226, 110), outline=B, w=4, r=8)
        tp.text(111, 108, "5/3/1977", "arialblack", 20, B)
""",size=66,sfx="boom",tit="La trompeta de Star Wars la grabó… ¡en su primer día! 🎺🌌",alts=("El nuevo de la orquesta y la entrada más famosa","Su primer día terminó en la historia del cine"),
 desc="Maurice Murphy, trompetista, grabó la entrada de Star Wars en su primer día con la London Symphony Orchestra, en marzo de 1977. John Williams contó que fue el primer sonido que le escuchó. Tocó 30 años en la orquesta.",q="¿Cómo fue tu primer día de trabajo?",tags="#starwars #johnwilliams #trompeta #musicadecine #curiosidadesdeguitarra",tt={"e":"altisimas"})

v(579,"La Cucaracha es más vieja que la Revolución","verde","pop",
 "¡La Cucaracha se usaba para burlarse del enemigo! En la Revolución Mexicana, los dos bandos la cantaban, y cada uno le cambiaba la letra para cargar al otro. Pero la canción es mucho más vieja: ya la nombra una novela mexicana de mil ochocientos diecinueve. ¡Y nadie sabe quién la inventó! ¿Vos qué estrofa te sabés?",
 ["LA CUCARACHA","ERA PARA CARGAR","AL ENEMIGO"],"Revolucion","enemigo","¡TOMÁ!",
 [(None,116),("novela",107),("nadie sabe",130)],[(None,"señala"),("enemigo","susto"),("Revolucion","explica"),("cada uno","explica"),("nadie sabe","festeja"),("Vos que","señala")],
 [("Revolucion","Pero la","LOS DOS BANDOS","LA CANTABAN"),("Pero la","nadie sabe","YA ESTABA EN UN","LIBRO DE 1819"),("nadie sabe","Vos que","AUTOR:","DESCONOCIDO")],
 ("Vos que","¿Qué estrofa","te sabés?"),"der","persiana","notas","""
    k = P.fase(t, TT, ("n", "n"), 2.6) and 1
    B = (28, 40, 40)
    P.tit(tp, w, "¡YA ESTABA EN 1819!" if k else "GUERRA DE ESTROFAS", AC, m=36)
    def bicho(x, y, s, a):
        for d in (-1, 1):
            for i in range(3):
                q = 6 * math.sin(a * 2 + i * 2 + d)
                tp.line([(x - 16 * s + i * 16 * s, y), (x - 24 * s + i * 22 * s + q * s, y + d * 21 * s)], 5 * s, B)
            tp.line(P.suave([(x + 34 * s, y + d * 5 * s), (x + 56 * s, y + d * 15 * s + 3 * math.sin(a + d)), (x + 72 * s, y + d * 11 * s + 4 * math.sin(a + d))]), 3.4 * s, B)
        tp.ellipse(x - 38 * s, y - 18 * s, x + 26 * s, y + 18 * s, fill=(176, 96, 56), outline=B, w=4)
        tp.line([(x - 36 * s, y), (x + 16 * s, y)], 3, B)
        tp.circle(x + 28 * s, y, 13 * s, fill=(206, 126, 76), outline=B, w=4)
        for d in (-1, 1):
            tp.circle(x + 33 * s, y + d * 5 * s, 3.8 * s, fill=WHITE, outline=B, w=1.6)
    if not k:
        tp.rect(28, 82, 452, 360, fill=(250, 214, 140))
        tp.poly([(28, 230), (110, 180), (190, 222), (290, 174), (380, 216), (452, 190), (452, 300), (28, 300)], fill=(226, 170, 110))
        tp.rect(28, 292, 452, 360, fill=(206, 150, 96))
        for x, s_ in ((240, 1.0),):
            for g, col in ((24, B), (15, (90, 150, 90))):
                tp.line([(x, 316), (x, 196)], g, col)
                tp.line([(x, 268), (x - 30, 268), (x - 30, 232)], g * 0.8, col)
                tp.line([(x, 250), (x + 30, 250), (x + 30, 214)], g * 0.8, col)
        lado = int(t * 0.9) % 2 if not TT else int((t - TT["r"]) / 1.1) % 2
        for i, (x, ro) in enumerate(((90, (190, 80, 60)), (390, (80, 110, 150)))):
            on = i == lado
            d = 1 if i == 0 else -1
            for j in (1, 0):
                xx = x - d * (6 if j == 0 else -42)
                P.monigote(tp, xx, 340 + j * 12, 0.94 - j * 0.08, ro, pelo=(40, 30, 30), piel=(196, 140, 104), brazos=(120 if on else 30, 120 if on else 30), boca=(0.5 + 0.5 * abs(math.sin(t * 9 + j))) if on else -0.7, borde=B)
                yy = 340 + j * 12 - 134
                tp.ellipse(xx - 46, yy - 6, xx + 46, yy + 12, fill=(240, 206, 130), outline=B, w=4)
                tp.poly(P.suave([(xx - 18, yy + 1), (xx - 9, yy - 28), (xx + 9, yy - 28), (xx + 18, yy + 1)]), fill=(240, 206, 130), outline=B, w=4)
            if on:
                bx = 150 if i == 0 else 330
                tp.ellipse(bx - 84, 94, bx + 84, 166, fill=WHITE, outline=B, w=4)
                tp.poly([(x + d * 26, 160), (x + d * 48, 158), (x + d * 12, 186)], fill=WHITE, outline=B, w=3)
                tp.poly([(x + d * 28, 154), (x + d * 48, 152), (x + d * 34, 164)], fill=WHITE)
                tp.text(bx, 121, "♪ LA CUCARACHA" if False else "LA CUCARACHA…", "arialblack", 15, B)
                tp.text(bx, 142, "¡JA, JA!", "arialblack", 17, (206, 60, 50))
    else:
        tp.rect(28, 82, 452, 360, fill=(150, 100, 70))
        for i in range(5):
            tp.line([(28, 130 + i * 52), (452, 134 + i * 52)], 3, (130, 84, 58))
        tp.poly([(62, 128), (240, 146), (418, 128), (418, 326), (240, 344), (62, 326)], fill=(120, 50, 50), outline=B, w=5)
        tp.poly([(72, 124), (106, 117), (150, 116), (200, 123), (238, 138), (238, 334), (200, 319), (150, 312), (106, 312), (72, 318)], fill=(252, 242, 216), outline=B, w=4)
        tp.poly([(408, 124), (374, 117), (330, 116), (280, 123), (242, 138), (242, 334), (280, 319), (330, 312), (374, 312), (408, 318)], fill=(252, 242, 216), outline=B, w=4)
        tp.text(154, 150, "NOVELA", "arialblack", 21, B)
        tp.text(154, 176, "1819", "arialblack", 26, (206, 60, 50))
        for i in range(6):
            tp.line([(92, 202 + i * 17), (218 - (i % 3) * 16, 205 + i * 17)], 3.4, (190, 170, 140))
            if i != 3:
                tp.line([(262, 160 + i * 25), (390 - (i % 2) * 22, 156 + i * 25)], 3.4, (190, 170, 140))
        u = (t * 0.24) % 1
        bicho(250 + 140 * u, 236 + 8 * math.sin(t * 3), 0.84, t * 7)
        P.notas(tp, t, 270, 400, 180, 116, 3, (60, 150, 110), 0.9)
""",size=62,sfx="magia",tit="La Cucaracha se cantaba para burlarse del enemigo 🪳🎶",alts=("Dos bandos, la misma canción","Es mucho más vieja que la Revolución Mexicana"),
 desc="Durante la Revolución Mexicana, los dos bandos le inventaban estrofas a La Cucaracha para burlarse del otro. Pero ya se la nombra en La Quijotita y su prima, novela de Fernández de Lizardi de 1819, y no se sabe quién la compuso.",q="¿Qué estrofa te sabés?",tags="#lacucaracha #mexico #revolucionmexicana #musicapopular #curiosidadesdeguitarra",tt={"r":"los dos","n":"novela"})

v(580,"El himno de la Champions viene de la Biblia","azul","epica",
 "¡El himno de la Champions viene de una coronación de la Biblia! Tony Britten lo hizo en mil novecientos noventa y dos, inspirado en Zadok el sacerdote, que Händel escribió para coronar a un rey inglés. ¿Y esa letra? Sale de Primera de Reyes: el día en que ungieron rey a Salomón. ¿Se te pone la piel de gallina?",
 ["EL HIMNO DE LA","CHAMPIONS NACIÓ","EN LA BIBLIA"],"noventa","Biblia","¿¡LA BIBLIA!?",
 [(None,103),("sacerdote",91),("Primera",153)],[(None,"señala"),("Biblia","susto"),("noventa","explica"),("sacerdote","explica"),("Salomon","festeja"),("piel de","señala")],
 [("noventa","sacerdote","TONY BRITTEN,","AÑO 1992"),("sacerdote","Primera","HÄNDEL, 1727:","ZADOK THE PRIEST"),("Primera","piel de","1 REYES 1:39:","«¡VIVA EL REY!»")],
 ("piel de","¿Se te pone la","piel de gallina?"),"izq","fundido","luces","""
    k = P.fase(t, TT, ("h", "r"), 2.3)
    B = (26, 32, 50)
    P.tit(tp, w, ("NOCHE DE CHAMPIONS", "CORONACIÓN INGLESA", "SALOMÓN, REY")[k], AC, m=36)
    s = math.sin(t * 2.4)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(24, 40, 110))
        for i in range(16):
            tp.circle(40 + (i * 83) % 400, 92 + (i * 37) % 80, 1.8 + abs(math.sin(t * 2 + i)), fill=WHITE)
        for d in (-1, 1):
            tp.line([(240 + d * 180, 92), (240 + d * 180, 238)], 9, (90, 110, 170))
            for i in range(3):
                for j in range(2):
                    tp.circle(240 + d * (164 + j * 22), 100 + i * 17, 7, fill=(255, 250, 220), outline=(90, 110, 170), w=2)
            tp.poly([(240 + d * 176, 116), (240 + d * 40, 312), (240 + d * 150, 312)], fill=(46, 70, 150))
        tp.rect(28, 236, 452, 262, fill=(60, 80, 150))
        for i in range(26):
            tp.circle(38 + i * 16, 246 + (i % 2) * 8 - 3 * abs(math.sin(t * 6 + i)), 6.4, fill=((250, 200, 90), (240, 240, 250), (220, 80, 80))[i % 3])
        tp.rect(28, 262, 452, 360, fill=(60, 160, 90))
        for i in range(4):
            tp.poly([(60 + i * 106, 262), (113 + i * 106, 262), (113 + i * 106 + (i - 1.5) * 24, 360), (60 + i * 106 + (i - 2) * 24, 360)], fill=(76, 178, 104)) if 28 <= 60 + i * 106 + (i - 2) * 24 and 113 + i * 106 + (i - 1.5) * 24 <= 452 else None
        for i in range(6):
            x = 90 + i * 60
            P.monigote(tp, x, 346, 0.66, (240, 240, 250) if i % 2 else (206, 50, 60), pelo=((40, 30, 30), (150, 100, 60), (90, 60, 40))[i % 3], piel=((238, 194, 158), (120, 80, 58), (200, 150, 116))[i % 3], brazos=(14, 14), boca=0.6 * abs(math.sin(t * 3 + i)), borde=B)
        x, y = 240, 160 + 4 * s
        tp.poly(P.suave([(x - 34, y - 46), (x - 30, y + 2), (x - 10, y + 26), (x - 12, y + 44), (x + 12, y + 44), (x + 10, y + 26), (x + 30, y + 2), (x + 34, y - 46)]), fill=(226, 232, 242), outline=B, w=5)
        for d in (-1, 1):
            tp.arc(x + d * 38, y - 18, 22, 90 if d < 0 else -90, 270 if d < 0 else 90, 11, B)
            tp.arc(x + d * 38, y - 18, 22, 90 if d < 0 else -90, 270 if d < 0 else 90, 5, (226, 232, 242))
        tp.rect(x - 24, y + 42, x + 24, y + 56, fill=(190, 200, 216), outline=B, w=4, r=3)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(150, 50, 60))
        for x in (28, 392):
            tp.poly([(x, 82), (x + 60, 82), (x + (46 if x < 100 else 60), 316), (x + (0 if x < 100 else 14), 316)], fill=(190, 70, 76), outline=B, w=3)
        tp.rect(28, 316, 452, 360, fill=(120, 84, 60), outline=B, w=4)
        tp.poly([(98, 316), (170, 316), (184, 360), (84, 360)], fill=(206, 60, 60))
        P.figura(tp, 134, 346, 1.0, (70, 90, 170), pelo=(236, 232, 224), brazos=(18, 18), falda=None, largo=True, pant=(240, 236, 228), faja=(255, 214, 90), corona=(255, 214, 90), borde=B)
        P.figura(tp, 318, 350, 1.04, (190, 60, 50), pelo=(240, 236, 228), brazos=(110 + 26 * s, 110 - 26 * s), codos=(16, 16), boca=0.4, falda=None, largo=True, pant=(240, 236, 228), borde=B)
        tp.poly([(312, 214), (324, 214), (331, 244), (318, 252), (305, 244)], fill=WHITE, outline=B, w=3)
        P.notas(tp, t, 196, 270, 110, 250, 5, (255, 220, 130), 1.0)
        P.notas(tp, t + 1, 380, 440, 110, 230, 2, (255, 220, 130), 0.9)
    else:
        tp.rect(28, 82, 452, 360, fill=(250, 214, 140))
        P.rayos(tp, 240, 196, 92, 110, 22, (255, 236, 180), t * 0.4, 9)
        for x in (58, 422):
            tp.rect(x - 24, 104, x + 24, 316, fill=(236, 196, 130), outline=B, w=4)
            tp.rect(x - 29, 92, x + 29, 108, fill=(214, 160, 90), outline=B, w=4)
        tp.rect(28, 312, 452, 360, fill=(190, 130, 84), outline=B, w=4)
        P.figura(tp, 268, 352, 0.86, (70, 90, 170), pelo=(60, 40, 34), piel=(200, 146, 108), brazos=(24, 24), boca=0.3, falda="larga", largo=False, faja=(255, 206, 90), corona=(255, 206, 90) if (t > TT["s"] if TT else (t % 2.3) > 1.1) else None, borde=B)
        z = P.figura(tp, 146, 350, 1.06, (246, 240, 226), pelo=(220, 216, 210), piel=(214, 164, 126), brazos=(20, 128), codos=(20, 24), barba=(220, 216, 210), falda="larga", panio=(246, 240, 226), faja=(170, 60, 60), borde=B)
        hx, hy = z[1]
        c = P.giro(hx, hy, 1, 78)
        tp.poly(P.suave([c(-6, 12), c(-12, -8), c(-4, -30), c(10, -50), c(20, -46), c(10, -26), c(8, -4), c(4, 12)]), fill=(214, 170, 110), outline=B, w=4)
        for i in range(4):
            u = (t * 0.9 + i / 4) % 1
            ox, oy = c(17, -50)
            tp.ellipse(ox - 3, min(330, oy + 40 * u), ox + 4, min(334, oy + 9 + 40 * u), fill=(255, 226, 110), outline=B, w=1.6)
        P.trompeta(tp, 366, 200 + 3 * s, 0.6, (255, 206, 90), B, -20)
        P.notas(tp, t, 316, 396, 170, 116, 3, (190, 60, 50), 0.9)
""",size=60,sfx="boom",tit="El himno de la Champions viene de la Biblia ⚽📖",alts=("De Salomón a la Champions en tres pasos","Por qué ese himno te suena a coronación"),
 desc="Tony Britten hizo el himno de la Champions en 1992 inspirado en Zadok the Priest, que Händel escribió en 1727 para la coronación de Jorge II. La letra de Händel sale de 1 Reyes 1:38-40, cuando el sacerdote Sadoc unge rey a Salomón y todo el pueblo grita «¡Viva el rey!».",q="¿Se te pone la piel de gallina cuando suena?",tags="#championsleague #futbol #biblia #handel #curiosidadesdeguitarra",tt={"h":"sacerdote","r":"Primera","s":"Salomon"})

v(581,"La cajita musical tiene un peine adentro","lacre","vals",
 "¡La cajita musical tiene un peine adentro! Hace más de doscientos años, un relojero de Ginebra, Antoine Favre, quería meter música en un reloj, pero las campanitas ocupaban mucho lugar. Entonces las cambió por un peine de acero: cada diente es una nota, y un cilindro con púas los hace sonar. ¿En tu casa había una?",
 ["ESTA CAJITA","ESCONDE UN","PEINE"],"doscientos","peine","¡UN PEINE!",
 [(None,114),("Ginebra",101),("cada diente",107)],[(None,"señala"),("peine","susto"),("doscientos","explica"),("campanitas","explica"),("cilindro","festeja"),("En tu casa","señala")],
 [("doscientos","Entonces","ANTOINE FAVRE,","RELOJERO, 1796"),("Entonces","cilindro","UN DIENTE,","UNA NOTA"),("cilindro","En tu casa","LAS PÚAS LEVANTAN","LOS DIENTES")],
 ("En tu casa","¿En tu casa","había una?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("p", "p"), 2.6) and 1
    B = (60, 36, 24)
    P.tit(tp, w, "CADA DIENTE, UNA NOTA" if k else "¿CÓMO SUENA?", AC, m=36)
    if not k:
        tp.rect(40, 82, 440, 360, fill=(236, 200, 190))
        tp.rect(40, 324, 440, 360, fill=(170, 110, 80))
        s = math.sin(t * 1.6)
        tp.poly([(124, 238), (356, 238), (374, 108), (106, 108)], fill=(150, 60, 70), outline=B, w=6)
        tp.poly([(140, 228), (340, 228), (354, 120), (126, 120)], fill=(200, 226, 236), outline=B, w=4)
        a = t * 2.4
        x, y = 240, 236
        c = math.cos(a)
        tp.ellipse(x - 26, y - 8, x + 26, y + 8, fill=(250, 226, 160), outline=B, w=3)
        tp.line([(x, y), (x + 2, y - 46)], 8, B)
        tp.line([(x, y), (x + 2, y - 46)], 4, (244, 204, 170))
        tp.line([(x + 2, y - 44), (x + 20 * c, y - 26), (x + 4 * c, y - 14)], 6, (244, 204, 170))
        tp.poly(P.suave([(x - 40, y - 46), (x - 12, y - 62), (x + 12, y - 62), (x + 40, y - 46), (x, y - 38)]), fill=(250, 160, 180), outline=B, w=3)
        tp.poly([(x - 11, y - 58), (x + 11, y - 58), (x + 9, y - 82), (x - 9, y - 82)], fill=(250, 160, 180), outline=B, w=3)
        for d in (-1, 1):
            tp.line(P.suave([(x + d * 9, y - 80), (x + d * 24 * abs(c) + d * 4, y - 100), (x + d * 3, y - 118)]), 6, (244, 204, 170))
        tp.circle(x, y - 94, 11, fill=(244, 204, 170), outline=B, w=3)
        tp.arc(x, y - 96, 9, 180, 360, 6, (90, 50, 36))
        tp.circle(x, y - 108, 5, fill=(90, 50, 36), outline=B, w=2)
        tp.rect(104, 238, 376, 338, fill=(190, 80, 84), outline=B, w=6, r=8)
        tp.rect(122, 256, 358, 320, fill=(150, 60, 70), outline=(250, 206, 110), w=4, r=5)
        P.corazon(tp, 240, 288, 15, (250, 206, 110))
        z = t * 4
        tp.line([(376, 288), (394, 288), (394 + 14 * math.cos(z), 288 + 14 * math.sin(z))], 7, B)
        tp.circle(394 + 14 * math.cos(z), 288 + 14 * math.sin(z), 7, fill=(250, 206, 110), outline=B, w=2)
        P.notas(tp, t, 60, 110, 120, 240, 3, (170, 60, 60), 0.9)
        P.notas(tp, t + 1.4, 376, 426, 120, 230, 3, (170, 60, 60), 0.9)
    else:
        tp.rect(40, 82, 440, 360, fill=(90, 60, 56))
        tp.rect(58, 268, 422, 346, fill=(214, 160, 80), outline=B, w=5, r=6)
        for x in (72, 408):
            tp.rect(x - 10, 276, x + 10, 338, fill=(170, 120, 60), outline=B, w=3, r=3)
        cor = (t * 0.55) % 1
        for r in range(9):
            q = ((r + cor * 1.0) % 9) / 9
            an = math.pi * q
            y = 307 - 36 * math.cos(an)
            for i in range(9):
                if (i * 5 + r * 7) % 4 == 0:
                    e = math.sin(an)
                    tp.circle(99 + i * 35, y, 3 + 3 * e, fill=(250, 236, 200), outline=B, w=1.5)
        for i in range(9):
            x = 99 + i * 35
            arr = max(0, 1 - ((t * 1.7 + i * 0.37) % 1.4) / 0.4)
            am = 5 * arr * math.sin(t * 60)
            tp.poly([(x - 13, 128), (x + 13, 128), (x + 8 + am, 262 - 9 * arr), (x - 8 + am, 262 - 9 * arr)], fill=(255, 226, 120) if arr > 0.1 else (210, 218, 228), outline=B, w=3)
            tp.text(x, 146, ("DO", "RE", "MI", "FA", "SOL", "LA", "SI", "DO", "RE")[i], "arialblack", 11.5, B)
        tp.rect(70, 98, 410, 130, fill=(180, 190, 204), outline=B, w=5, r=4)
        tp.text(240, 114, "PEINE DE ACERO", "arialblack", 18, B)
        P.notas(tp, t, 90, 400, 176, 236, 3, (255, 236, 170), 0.8)
""",size=72,sfx="chime",tit="La cajita musical esconde un PEINE adentro 🎶🪮",alts=("El invento de un relojero sin lugar para campanas","Cada diente es una nota"),
 desc="En 1796, el relojero ginebrino Antoine Favre reemplazó las campanitas de los relojes musicales por un peine de acero afinado: un cilindro con púas va levantando los dientes, y cada uno da una nota. Así nació la caja musical.",q="¿En tu casa había una?",tags="#cajamusical #inventos #historiadelamusica #relojeria #curiosidadesdeguitarra",tt={"p":"cada diente"})

v(582,"La canción de Friends duraba 45 segundos","turquesa","rock",
 "¡El tema de Friends no era una canción entera! The Rembrandts habían grabado solo unos cuarenta y cinco segundos, para la tele. Pero en una radio de Nashville la copiaron tres veces seguidas, armaron un tema completo, y explotó el teléfono. La banda tuvo que volver al estudio a escribirle el resto. ¿Te sale el aplauso del principio?",
 ["EL TEMA DE","FRIENDS NO","ESTABA ENTERO"],"segundos","entera","¿¡FALTABA!?",
 [(None,102),("Nashville",117),("volver",87)],[(None,"señala"),("entera","susto"),("segundos","explica"),("Nashville","explica"),("exploto","festeja"),("aplauso","señala")],
 [("segundos","Pero en","SOLO 45 SEGUNDOS","PARA LA TELE"),("Pero en","La banda","UNA RADIO LA PEGÓ","TRES VECES"),("La banda","Te sale","VOLVIERON A","TERMINARLA")],
 ("Te sale","¿Te sale","el aplauso?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("n", "b"), 2.3)
    B = (24, 46, 52)
    P.tit(tp, w, ("0:45 Y CHAU", "COPIAR, PEGAR, PEGAR", "¡AHORA SÍ!")[k], AC, m=36)
    if k == 0:
        tp.rect(44, 82, 446, 360, fill=(190, 150, 210))
        tp.rect(44, 318, 446, 360, fill=(150, 100, 80))
        tp.rect(276, 108, 430, 222, fill=(70, 60, 70), outline=B, w=6, r=10)
        tp.rect(290, 120, 416, 210, fill=(120, 210, 230), outline=B, w=3, r=6)
        tp.poly([(320, 144), (386, 144), (394, 196), (312, 196)], fill=(236, 140, 60), outline=B, w=3)
        q = (t * 0.45) % 1 if not TT else min(1, max(0, (t - 0.6) / 5))
        tp.text(353, 170, "0:%02d" % int(45 * q), "arialblack", 26, WHITE)
        tp.line([(353, 222), (353, 250)], 7, B)
        tp.rect(300, 250, 406, 262, fill=(120, 80, 60), outline=B, w=3)
        for x in (310, 396):
            tp.line([(x, 262), (x, 330)], 7, B)
        tp.rect(66, 254, 262, 338, fill=(230, 120, 60), outline=B, w=5, r=16)
        for x in (54, 240):
            tp.rect(x, 246, x + 32, 344, fill=(240, 140, 76), outline=B, w=5, r=12)
        a = 1 if (t * 2.4) % 1 < 0.35 else 0
        for i, (x, ro, pe) in enumerate(((116, (90, 130, 200), (60, 40, 34)), (164, (240, 220, 110), (240, 200, 110)), (212, (110, 180, 130), (110, 66, 44)))):
            P.monigote(tp, x, 306, 0.86, ro, pelo=pe, brazos=(70 if a else 44, 70 if a else 44), boca=0.8, borde=B)
        if a:
            for i in range(3):
                P.rayos(tp, 116 + i * 48, 182, 12, 22, 8, (255, 236, 130), t, 4)
        tp.rect(62, 98, 250, 138, fill=WHITE, outline=B, w=4, r=10)
        tp.text(156, 118, "¡CLAP CLAP CLAP!", "arialblack", 15.5, (206, 80, 60))
    elif k == 1:
        tp.rect(44, 82, 446, 360, fill=(40, 60, 84))
        n = min(3, 1 + int((t - TT["c"]) / 0.45)) if TT and t > TT["c"] else 1 if TT else 1 + int((t % 2.3) / 0.7) % 3
        for i in range(3):
            x = 60 + i * 128
            if i < n:
                tp.rect(x, 118, x + 118, 214, fill=((110, 210, 200), (255, 206, 100), (250, 140, 120))[i], outline=B, w=5, r=8)
                for j in range(12):
                    h = 8 + 24 * abs(math.sin(j * 1.3 + 0.5))
                    tp.line([(x + 12 + j * 8.6, 158 - h * 0.9), (x + 12 + j * 8.6, 158 + h * 0.9)], 4.6, B)
                tp.text(x + 59, 200, "0:45", "arialblack", 17, B)
            else:
                tp.rect(x, 118, x + 118, 214, fill=(54, 78, 104), outline=(90, 116, 144), w=3, r=8)
        tp.rect(60, 224, 434, 240, fill=(20, 32, 46), outline=B, w=3, r=6)
        u = (t * 0.4) % 1
        tp.rect(62, 226, 62 + 370 * min(u, n / 3), 238, fill=(120, 230, 210), r=4)
        P.monigote(tp, 120, 350, 0.72, (250, 200, 90), pelo=(90, 56, 40), brazos=(110, 40), boca=0.8, borde=B)
        tp.arc(120, 268, 23, 190, 350, 5, (230, 90, 80))
        for i, x in enumerate((236, 306, 376)):
            b = 3 * math.sin(t * 40 + i) if (t * 1.2 + i * 0.3) % 1 < 0.6 else 0
            tp.rect(x - 24 + b, 306, x + 24 + b, 346, fill=(230, 80, 76), outline=B, w=4, r=6)
            tp.circle(x + b, 326, 10, fill=WHITE, outline=B, w=2)
            for g_, col_ in ((15, B), (8, (230, 80, 76))):
                tp.line([(x - 27 + b, 302), (x - 20 + b, 293), (x + 20 + b, 293), (x + 27 + b, 302)], g_, col_)
        tp.text(306, 262, "¡RING, RING!", "arialblack", 19, (255, 226, 120))
    else:
        tp.rect(44, 82, 446, 360, fill=(250, 214, 150))
        tp.rect(44, 316, 446, 360, fill=(180, 120, 84))
        s = math.sin(t * 4)
        P.figura(tp, 114, 350, 0.96, (70, 90, 130), pelo=(90, 60, 44), brazos=(0, 0), boca=0.4 + 0.5 * abs(s), falda=None, largo=False, pant=(50, 54, 80), guita="acustica", lentes=True, borde=B)
        P.figura(tp, 284, 350, 0.96, (150, 70, 80), pelo=(50, 36, 34), brazos=(0, 0), boca=0.4 + 0.5 * abs(math.cos(t * 4)), falda=None, largo=False, pant=(60, 50, 60), guita="electrica", borde=B)
        tp.rect(140, 94, 340, 132, fill=WHITE, outline=B, w=4, r=10)
        q = min(1, max(0, (t - TT["b"]) / 2.0)) if TT else (t % 2.3) / 2.3
        m_ = int(45 + 143 * q)
        tp.text(240, 113, "%d:%02d" % (m_ // 60, m_ % 60), "arialblack", 27, (206, 80, 60) if q < 1 else (30, 140, 110))
        P.notas(tp, t, 180, 236, 160, 236, 3, (30, 140, 130), 0.9)
""",size=74,sfx="chime",tit="El tema de Friends duraba 45 segundos… hasta que pasó esto ☕👏",alts=("Una radio lo copió y pegó tres veces","La banda tuvo que terminar su propia canción"),
 desc="The Rembrandts grabaron I'll Be There for You como cortina de menos de un minuto para Friends. Charlie Quinn, programador de una radio de Nashville, la repitió hasta armar un tema de tres minutos; el público la pidió tanto que la banda tuvo que grabarla completa en 1995.",q="¿Te sale el aplauso del principio?",tags="#friends #series #anos90 #therembrandts #curiosidadesdeguitarra",tt={"n":"Nashville","c":"copiaron","b":"La banda"})
