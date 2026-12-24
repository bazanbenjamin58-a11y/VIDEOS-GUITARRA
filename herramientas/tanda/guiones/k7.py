v(563,"La música de los Simpson nació en un auto","verde","pop",
 "¡La música de los Simpson se compuso adentro de un auto! Danny Elfman salió de la reunión con el creador, y manejando de vuelta la inventó entera. La grabó ese mismo día. Dice que las tres notas cantadas del principio le pagaron veinticinco años de seguro médico. ¿Dónde se te ocurren a vos las ideas?",
 ["LA MÚSICA DE","LOS SIMPSON","NACIÓ EN UN AUTO"],"Danny","auto","¡EN EL AUTO!",
 [(None,106),("grabo",87),("tres notas",99)],[(None,"señala"),("auto","susto"),("Danny","explica"),("grabo","explica"),("seguro","festeja"),("ocurren","señala")],
 [("Danny","grabo","DANNY ELFMAN,","CAMINO A SU CASA"),("grabo","tres notas","LA GRABÓ","ESE MISMO DÍA"),("tres notas","Donde se","3 NOTAS = 25 AÑOS","DE SEGURO MÉDICO")],
 ("Donde se","¿Dónde se te","ocurren las ideas?"),"izq","barrido","notas","""
    k = P.fase(t, TT, ("g", "n"), 2.2)
    B = (24, 48, 40)
    P.tit(tp, w, ("MANEJANDO A CASA…", "¡YA LA TENGO!", "TRES NOTITAS")[k], AC, m=38)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(160, 220, 246))
        for i in range(4):
            x = 28 + ((i * 130 - t * 14) % 520) - 50
            if 60 < x < 420:
                for dx, r_ in ((-22, 13), (0, 20), (22, 14)):
                    tp.circle(x + dx, 116 + (i % 2) * 24, r_, fill=WHITE)
        for i in range(8):
            x = (i * 92 - t * 120) % 640 - 90
            a, b_ = max(28, x), min(452, x + 74)
            if b_ - a > 6:
                h = 40 + (i * 37) % 46
                tp.rect(a, 262 - h, b_, 268, fill=((250, 190, 110), (240, 150, 150), (170, 200, 240))[i % 3], outline=B, w=3)
        tp.rect(28, 266, 452, 360, fill=(110, 116, 130))
        for i in range(6):
            x = (i * 92 - t * 240) % 552 - 50
            a, b_ = max(32, x), min(448, x + 46)
            if b_ > a:
                tp.line([(a, 336), (b_, 336)], 6, (250, 230, 130))
        b = 1.6 * math.sin(t * 26)
        y = 300 + b
        tp.poly(P.suave([(96, y + 14), (90, y - 14), (110, y - 34), (166, y - 42), (200, y - 86), (300, y - 88), (336, y - 40), (384, y - 30), (394, y - 2), (386, y + 14)]), fill=(236, 84, 70), outline=B, w=5)
        tp.poly([(186, y - 44), (210, y - 76), (248, y - 77), (248, y - 44)], fill=(214, 240, 250), outline=B, w=4)
        tp.poly([(258, y - 44), (258, y - 77), (292, y - 76), (320, y - 44)], fill=(214, 240, 250), outline=B, w=4)
        tp.circle(284, y - 52, 15, fill=(238, 194, 158), outline=B, w=3)
        tp.arc(284, y - 55, 13, 190, 350, 7, (180, 70, 40))
        tp.circle(289, y - 52, 2, fill=B)
        tp.ellipse(290, y - 48, 296, y - 40 + 2 * math.sin(t * 9), fill=(120, 40, 40))
        for x in (148, 334):
            tp.circle(x, y + 16, 24, fill=(40, 42, 54), outline=B, w=3)
            tp.circle(x, y + 16, 12, fill=(230, 232, 238))
            tp.line([(x - 10 * math.cos(t * 12), y + 16 - 10 * math.sin(t * 12)), (x + 10 * math.cos(t * 12), y + 16 + 10 * math.sin(t * 12))], 3, (120, 126, 140))
        P.notas(tp, t, 236, 400, 210, 120, 6, (40, 130, 90), 1.0)
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(250, 226, 170))
        tp.rect(28, 316, 452, 360, fill=(180, 126, 84))
        tp.rect(222, 142, 436, 288, fill=(96, 100, 116), outline=B, w=5, r=10)
        for i, x in enumerate((282, 376)):
            tp.circle(x, 196, 40, fill=(226, 228, 232), outline=B, w=4)
            for j in range(3):
                a = t * 4 + j * 2.094
                tp.circle(x + 22 * math.cos(a), 196 + 22 * math.sin(a), 9, fill=(96, 100, 116), outline=B, w=2)
            tp.circle(x, 196, 8, fill=B)
        tp.line([(300, 232), (329, 256), (358, 232)], 4, (120, 70, 40))
        for i in range(3):
            tp.rect(246 + i * 30, 262, 270 + i * 30, 276, fill=((230, 70, 60), (240, 240, 240), (110, 200, 120))[i], outline=B, w=2, r=3)
        tp.text(384, 268, "GRABANDO", "arialblack", 13, (255, 120, 100) if math.sin(t * 6) > 0 else (140, 144, 156))
        tp.rect(210, 288, 446, 306, fill=(140, 90, 56), outline=B, w=4)
        for x in (226, 430):
            tp.line([(x, 306), (x, 356)], 9, B)
        s = math.sin(t * 6)
        P.figura(tp, 118, 352, 1.02, (90, 130, 190), pelo=(190, 84, 46), brazos=(120 + 14 * s, 60), codos=(24, 20), boca=0.9, falda=None, largo=False, pant=(60, 66, 90), borde=B)
        P.notas(tp, t, 150, 216, 100, 210, 3, (206, 70, 50), 0.9)
    else:
        tp.rect(28, 82, 452, 360, fill=(170, 226, 250))
        for x, y, e in ((108, 132, 1.0), (366, 120, 1.15), (250, 158, 0.8)):
            x += 8 * math.sin(t * 0.7 + x)
            for dx, dy, r_ in ((-34, 6, 18), (-12, -6, 24), (16, -4, 22), (38, 8, 16)):
                tp.circle(x + dx * e, y + dy * e, r_ * e, fill=WHITE)
        n = min(2, int((t - TT["n"]) / 0.32)) if TT else int(t * 1.6) % 3
        for i in range(3):
            x = 118 + i * 122
            on = i <= n
            y = (252, 216, 236)[i] - (7 * abs(math.sin(t * 5 + i)) if on else 0)
            tp.circle(x, y, 45, fill=(255, 210, 70) if on else (200, 226, 236), outline=B, w=5)
            P.nota(tp, x - 8, y + 16, 1.35, B if on else (150, 180, 196))
        tp.rect(70, 310, 410, 350, fill=WHITE, outline=B, w=4, r=12)
        tp.text(240, 330, "SEGURO MÉDICO: 25 AÑOS", "arialblack", 18, (206, 60, 44))
""",size=62,sfx="magia",tit="La música de los Simpson nació en un auto 🚗🎶",alts=("Tres notas que pagaron 25 años de seguro médico","Danny Elfman la inventó manejando"),
 desc="Danny Elfman contó que compuso el tema de Los Simpson en el auto, volviendo de reunirse con Matt Groening, y que grabó la maqueta ese mismo día en su casa. Bromea con que las tres notas cantadas del comienzo le pagaron el seguro médico durante 25 años.",q="¿Dónde se te ocurren a vos las mejores ideas?",tags="#lossimpson #dannyelfman #musica #series #curiosidadesdeguitarra",tt={"g":"grabo","n":"tres notas"})

v(564,"La canción que consoló a un nene","violeta","folk",
 "¡Hey Jude se iba a llamar Hey Jules! En mil novecientos sesenta y ocho, los papás de Julian Lennon se estaban separando. Paul McCartney agarró el auto para ir a verlo, y en el camino le inventó una canción para consolarlo. Después cambió Jules por Jude, porque sonaba mejor. ¿A quién le cantarías vos para levantarle el ánimo?",
 ["HEY JUDE ERA","PARA CONSOLAR","A UN NENE"],"sesenta","Jules","¿¡JULES!?",
 [(None,90),("Paul",106),("cambio",87)],[(None,"señala"),("Jules","susto"),("sesenta","explica"),("Paul","explica"),("cambio","festeja"),("cantarias","señala")],
 [("sesenta","Paul","JULIAN LENNON","TENÍA 5 AÑOS"),("Paul","Despues","PAUL FUE A VERLO","Y LE HIZO UN TEMA"),("Despues","quien le","DE «JULES»","A «JUDE»")],
 ("quien le","¿A quién le","cantarías vos?"),"der","fundido","notas","""
    k = P.fase(t, TT, ("p", "j"), 2.3)
    B = (24, 18, 36)
    P.tit(tp, w, ("JULIAN, 5 AÑOS", "«NO ESTÉS TRISTE»", "¡ASÍ SUENA MEJOR!")[k], AC, m=36)
    if k < 2:
        tp.rect(34, 82, 446, 360, fill=(92, 78, 140) if k == 0 else (236, 178, 120))
        tp.rect(34, 320, 446, 360, fill=(70, 56, 104) if k == 0 else (170, 110, 76))
        tp.rect(300, 104, 424, 214, fill=(180, 210, 240) if k == 0 else (255, 236, 180), outline=B, w=5)
        tp.line([(362, 104), (362, 214)], 4, B)
        tp.line([(300, 159), (424, 159)], 4, B)
        if k == 0:
            for i in range(14):
                x = 306 + (i * 31) % 114
                y = 108 + ((t * 120 + i * 37) % 96)
                tp.line([(x, y), (x - 3, y + 9)], 2.5, (110, 150, 200))
        else:
            tp.circle(394, 134, 16, fill=(255, 214, 90))
        s = math.sin(t * 2.4)
        x = 160 if k == 0 else 126
        P.figura(tp, x, 350, 0.72, (240, 200, 90), pelo=(150, 98, 52), brazos=(18, 18) if k == 0 else (40, 40), codos=(30, 30) if k == 0 else (60 + 20 * s, 60 - 20 * s), boca=-1.0 if k == 0 else 0.6, falda=None, largo=False, pant=(80, 100, 150), borde=B)
        z = P.giro(x - 62, 330, 0.9, -8 + 4 * s)
        for a, b_, r in ((-13, -46, 8), (13, -46, 8), (0, -34, 18), (0, -4, 21), (-19, -10, 8), (19, -10, 8), (-11, 15, 9), (11, 15, 9)):
            tp.circle(*z(a, b_), r * 0.9, fill=(196, 138, 86), outline=B, w=3)
        for d in (-6, 6):
            tp.circle(*z(d, -36), 2.4, fill=B)
        tp.circle(*z(0, -29), 3.4, fill=B)
        if k == 0:
            u = (t * 0.9) % 1
            tp.circle(x + 14, 246 + 34 * u, 4 + 2 * u, fill=(150, 210, 250), outline=B, w=1.5)
            tp.text(240, 118, "…", "arialblack", 30, (170, 160, 210))
        else:
            P.figura(tp, 284, 352, 1.04, (60, 66, 96), pelo=(46, 32, 28), brazos=(0, 0), boca=0.4 + 0.5 * abs(math.sin(t * 4)), falda=None, largo=False, pant=(50, 50, 70), guita="acustica", borde=B)
            P.notas(tp, t, 146, 216, 116, 236, 3, (120, 60, 130), 0.9)
            P.corazon(tp, 126, 176 + 5 * s, 13, (226, 70, 90))
    else:
        tp.rect(34, 82, 446, 360, fill=(64, 40, 96))
        q = min(1, max(0, (t - TT["j"] - 0.15) / 0.5)) if TT else min(1, max(0, (t % 2.3) / 0.6))
        for i, (a, b_) in enumerate(zip("HEY JULES", "HEY JUDE ")):
            f_ = i // 4
            x = (110 + i * 66) if i < 3 else (78 + (i - 4) * 66)
            y = 148 if i < 3 else 244
            if i == 3:
                continue
            u = min(1, max(0, q * 2.2 - max(0, i - 6) * 0.4)) if a != b_ else 0
            h = 40 * abs(math.cos(math.pi * u))
            c_ = (b_ if u > 0.5 else a)
            if c_ == " " and u >= 1:
                continue
            tp.rect(x - 29, y - h, x + 29, y + h, fill=(255, 226, 120) if a != b_ and u > 0.5 else (250, 246, 236), outline=B, w=4, r=7)
            if h > 14 and c_ != " ":
                tp.text(x, y - 1, c_, "arialblack", 46 * h / 40, (150, 40, 90))
        tp.text(240, 322, "MISMA CANCIÓN, OTRO NOMBRE", "arialblack", 17, (230, 200, 250))
        P.notas(tp, t, 330, 430, 190, 120, 3, (255, 170, 220), 1.0)
""",size=66,sfx="magia",tit="Hey Jude nació para consolar a un nene de 5 años 🧸🎶",alts=("La canción se llamaba Hey Jules","Lo que Paul le cantó al hijo de John"),
 desc="En 1968, mientras John y Cynthia Lennon se separaban, Paul McCartney fue en auto a visitar a Julian, de cinco años, y en el camino empezó a cantar «Hey Jules» para darle ánimo. Después lo cambió por Jude, porque le gustaba más cómo sonaba.",q="¿A quién le cantarías vos para levantarle el ánimo?",tags="#heyjude #thebeatles #paulmccartney #historiasdecanciones #curiosidadesdeguitarra",tt={"p":"inventó","j":"cambio"})

v(565,"El tema de James Bond nació con una cítara","cian","rock",
 "¡El tema de James Bond nació con una cítara de la India! Monty Norman lo había escrito para un musical sobre una familia india, que quedó en un cajón. Cuando le pidieron música para el agente cero cero siete, pasó esas notas a una guitarra eléctrica. ¡Al guitarrista, Vic Flick, le pagaron unos quince dólares! ¿Te lo sabés tocar?",
 ["EL TEMA DE BOND","NACIÓ CON UNA","CÍTARA INDIA"],"Monty","citara","¿¡DE LA INDIA!?",
 [(None,97),("agente",83),("Vic Flick",99)],[(None,"señala"),("citara","susto"),("Monty","explica"),("agente","explica"),("quince","festeja"),("Te lo sabes","señala")],
 [("Monty","agente","MONTY NORMAN: PARA","UN MUSICAL INDIO"),("agente","Vic Flick","DE LA CÍTARA A LA","GUITARRA ELÉCTRICA"),("Vic Flick","Te lo sabes","VIC FLICK COBRÓ","UNOS 15 DÓLARES")],
 ("Te lo sabes","¿Te lo sabés","tocar?"),"izq","circulo","luces","""
    k = P.fase(t, TT, ("a", "a"), 2.4) and 1
    B = (12, 18, 30)
    P.tit(tp, w, "NOTAS CON LICENCIA" if k else "GUARDADO EN UN CAJÓN", AC, m=36)
    if not k:
        tp.rect(34, 82, 446, 360, fill=(206, 96, 60))
        for i in range(9):
            for j in range(3):
                x, y = 58 + i * 46, 104 + j * 44
                tp.circle(x, y, 13, outline=(226, 130, 80), w=3)
                tp.circle(x, y, 4, fill=(240, 170, 90))
        op = 0.5 + 0.5 * math.sin(t * 1.6)
        tp.rect(58, 262, 424, 356, fill=(120, 72, 46), outline=B, w=5)
        tp.rect(70, 274 + 8 * op, 412, 344 + 6 * op if 344 + 6 * op < 354 else 354, fill=(156, 98, 62), outline=B, w=4)
        tp.circle(241, 316 + 6 * op, 9, fill=(250, 210, 100), outline=B, w=3)
        z = P.giro(232, 230 - 8 * op, 1.0, 66)
        tp.line([z(0, -10), z(0, -170)], 27, B)
        tp.line([z(0, -10), z(0, -168)], 19, (150, 80, 46))
        for i in range(10):
            tp.arc(*z(0, -26 - i * 14), 9, 66 - 180, 66, 3, (250, 214, 110))
        for i in range(5):
            tp.circle(*z(-15, -84 - i * 18), 5, fill=(250, 214, 110), outline=B, w=2)
        tp.circle(*z(0, 30), 47, fill=(214, 140, 66), outline=B, w=5)
        tp.circle(*z(0, 30), 33, outline=(250, 214, 110), w=4)
        tp.circle(*z(6, -150), 24, fill=(214, 140, 66), outline=B, w=4)
        for i in range(4):
            v_ = 2.4 * math.sin(t * 28 + i * 1.4)
            tp.line([z(-5 + i * 3.4, 46), z(-4 + i * 2.8 + v_, -60), z(-4 + i * 2.6, -166)], 1.6, (255, 244, 214))
        P.notas(tp, t, 300, 430, 200, 118, 4, (255, 236, 170), 0.95)
        tp.rect(48, 96, 190, 146, fill=(250, 240, 214), outline=B, w=4, r=8)
        tp.text(119, 111, "UN MUSICAL", "arialblack", 15, B)
        tp.text(119, 131, "DE LA INDIA", "arialblack", 15, (190, 60, 40))
    else:
        tp.rect(34, 82, 446, 360, fill=(10, 12, 20))
        cx = 240 + 14 * math.sin(t * 0.9)
        for i in range(9):
            a = i * math.pi * 2 / 9 + t * 0.5
            pts = []
            for j in range(9):
                r = 128 + j * 13
                q = a + j * 0.11
                pts.append((min(444, max(36, cx + r * math.cos(q))), min(358, max(84, 221 + r * math.sin(q)))))
            tp.line(pts, 13, (34, 40, 56))
        tp.circle(cx, 221, 126, fill=(240, 244, 248))
        tp.circle(cx, 221, 126, outline=(70, 80, 100), w=6)
        s = math.sin(t * 3)
        P.figura(tp, cx, 336, 1.08, (22, 24, 34), pelo=(40, 28, 26), brazos=(0, 0), falda=None, largo=False, pant=(22, 24, 34), guita="electrica", borde=B)
        tp.poly([(cx - 7, 204), (cx + 7, 204), (cx, 222)], fill=WHITE)
        for d in (-1, 1):
            tp.poly([(cx, 205), (cx + d * 15, 198), (cx + d * 15, 212)], fill=(206, 40, 50), outline=B, w=2)
        tp.rect(44, 92, 136, 128, fill=(206, 40, 50), outline=WHITE, w=3, r=8)
        tp.text(90, 110, "1962", "arialblack", 22, WHITE)
        for i in range(4):
            u = (t * 0.45 + i / 4) % 1
            P.nota(tp, 330 + 84 * u, 290 - 150 * u, 0.7 + 0.5 * u, (90, 220, 255) if i % 2 else (255, 214, 90))
""",size=64,sfx="boom",tit="El tema de James Bond nació con una cítara 🕵️🎸",alts=("Estaba guardado en un cajón","Cobró 15 dólares por el riff más espía del mundo"),
 desc="Monty Norman sacó el tema de James Bond (1962) de una canción suya para un musical sobre una familia india, basado en una novela de V. S. Naipaul. Pasó las notas de la cítara a la guitarra eléctrica, John Barry hizo el arreglo, y Vic Flick contó que cobró unos 15 dólares por tocarlo.",q="¿Te lo sabés tocar?",tags="#jamesbond #007 #guitarraelectrica #musicadecine #curiosidadesdeguitarra",tt={"a":"agente"})

v(566,"El tema que se escribió para un solo saxo","violeta","lofi",
 "¡El tema de la Pantera Rosa se escribió para un solo músico! Henry Mancini imaginó a un ladrón caminando en puntas de pie, y quiso el sonido de Plas Johnson, un saxofonista. Le armó la melodía a su medida. Y según contó él, la grabaron en apenas dos tomas. ¿A que ahora vas a caminar en puntas de pie?",
 ["LA PANTERA ROSA","SE ESCRIBIÓ PARA","UN SOLO MÚSICO"],"Henry","musico","¿¡PARA UNO!?",
 [(None,89),("sonido",147),("grabaron",87)],[(None,"señala"),("musico","susto"),("Henry","explica"),("sonido","explica"),("dos tomas","festeja"),("vas a caminar","señala")],
 [("Henry","sonido","MANCINI PENSÓ","EN UN LADRÓN"),("sonido","grabaron","PLAS JOHNSON,","SAXOFONISTA"),("grabaron","A que ahora","¡LISTO EN","DOS TOMAS!")],
 ("A que ahora","¿Vas a caminar","en puntas de pie?"),"der","persiana","luces","""
    k = P.fase(t, TT, ("s", "s"), 2.6) and 1
    B = (22, 16, 32)
    P.tit(tp, w, "A LA MEDIDA DEL SAXO" if k else "EN PUNTAS DE PIE…", AC, m=36)
    if not k:
        tp.rect(34, 82, 446, 360, fill=(50, 34, 90))
        tp.circle(366, 134, 31, fill=(255, 238, 190))
        for i in range(16):
            tp.circle(48 + (i * 97) % 390, 92 + (i * 53) % 110, 1.8 + abs(math.sin(t * 2 + i)), fill=(220, 210, 255))
        for x, h in ((34, 96), (104, 130), (190, 84), (262, 118), (350, 100)):
            tp.rect(x, 300 - h, min(446, x + 84), 306, fill=(34, 24, 64))
            for i in range(int(h / 26)):
                for j in range(3):
                    if (i * 3 + j * 5 + x) % 4 == 0:
                        tp.rect(x + 12 + j * 22, 310 - h + i * 25, min(442, x + 24 + j * 22), 324 - h + i * 25, fill=(255, 214, 110))
        tp.rect(34, 302, 446, 360, fill=(110, 60, 110), outline=B, w=4)
        for i in range(12):
            for j in range(2):
                tp.arc(50 + i * 34 + (17 if j else 0) if 50 + i * 34 + (17 if j else 0) < 430 else 50, 320 + j * 20, 15, 0, 180, 3, (80, 40, 84))
        c = (t * 0.17) % 1
        x = 84 + 310 * c
        p = (t * 1.5) % 1
        lv = abs(math.sin(math.pi * p))
        for i in range(6):
            xx = x - 22 - i * 26
            if xx > 52:
                tp.ellipse(xx - 7, 304 + (i % 2) * 6, xx + 7, 310 + (i % 2) * 6, fill=(255, 130, 190))
        y = 306 - 8 * lv
        for d in (-1, 1):
            q = lv if d > 0 else 0
            tp.line([(x + d * 7, y - 54), (x + d * 13 + 10 * q, y - 28 - 6 * q), (x + d * 9 + 8 * q, y - 6 * q)], 13, B)
        tp.poly(P.suave([(x - 24, y - 50), (x - 21, y - 104), (x, y - 116), (x + 22, y - 104), (x + 24, y - 50), (x, y - 44)]), fill=(30, 28, 44), outline=B, w=4)
        for i in range(3):
            tp.line([(x - 22, y - 62 - i * 15), (x + 22, y - 62 - i * 15)], 6, (240, 236, 246))
        tp.circle(x + 5, y - 132, 23, fill=(240, 200, 168), outline=B, w=4)
        tp.rect(x - 15, y - 142, x + 28, y - 127, fill=B, r=5)
        for d in (4, 17):
            tp.circle(x + d, y - 135, 4, fill=WHITE)
            tp.circle(x + d + 1.4, y - 135, 2, fill=B)
        tp.poly(P.suave([(x - 19, y - 141), (x - 12, y - 160), (x + 14, y - 161), (x + 27, y - 143), (x + 4, y - 149)]), fill=B)
        tp.line([(x + 15, y - 96), (x + 34, y - 88 - 4 * lv), (x + 40, y - 108 - 4 * lv)], 9, B)
        tp.circle(x - 38, y - 92, 21, fill=(196, 150, 90), outline=B, w=4)
        tp.text(x - 38, y - 92, "$", "arialblack", 23, B)
        tp.line([(x - 18, y - 100), (x - 27, y - 110)], 7, B)
    else:
        tp.rect(34, 82, 446, 360, fill=(110, 40, 96))
        P.rayos(tp, 240, 220, 104, 126, 20, (150, 60, 126), t * 0.4, 12)
        s = math.sin(t * 2.6)
        P.figura(tp, 150, 350, 1.14, (250, 170, 206), pelo=(26, 20, 24), piel=(108, 70, 50), brazos=(-70, 44), codos=(-10, 0), falda=None, largo=False, pant=(44, 34, 66), borde=B)
        z = P.giro(244, 230, 1.0, 12 + 4 * s)
        cu = [z(-66, -66), z(-42, -76), z(-22, -66), z(-6, -30), z(10, 40), z(28, 72), z(58, 74), z(76, 46), z(80, -4)]
        tp.line(P.suave(cu)[:-6], 27, B)
        tp.line(P.suave(cu)[:-6], 18, (255, 206, 90))
        tp.poly([z(62, 22), z(94, 22), z(112, -34), z(46, -34)], fill=(255, 206, 90), outline=B, w=5)
        tp.ellipse(z(79, -34)[0] - 34, z(79, -34)[1] - 10, z(79, -34)[0] + 34, z(79, -34)[1] + 10, fill=(150, 90, 40), outline=B, w=4)
        for i, (a, b_) in enumerate(((-14, -46), (-7, -18), (0, 10), (8, 36))):
            on = int(t * 5) % 4 == i
            tp.circle(*z(a, b_), 9, fill=(255, 120, 180) if on else (250, 240, 214), outline=B, w=3)
        for i in range(5):
            u = (t * 0.32 + i / 5) % 1
            P.nota(tp, 336 + 30 * math.sin(u * 7 + i) + 36 * u, 196 - 58 * u, 0.6 + 0.5 * u, (255, 190, 226) if i % 2 else (255, 226, 120))
        tp.rect(286, 316, 436, 352, fill=(255, 190, 226), outline=B, w=4, r=10)
        n = 1 + (t > TT["d"]) if TT else 1 + int(t) % 2
        tp.text(361, 334, "TOMA %d" % n, "arialblack", 21, B)
""",size=64,sfx="chime",tit="La Pantera Rosa se escribió para un solo músico 🎷",alts=("El ladrón en puntas de pie y su saxo","Dos tomas y quedó para siempre"),
 desc="Henry Mancini escribió el tema de La Pantera Rosa (1963) pensando en un ladrón elegante, y a la medida del sonido del saxofonista Plas Johnson. Johnson contaba que hicieron apenas dos tomas.",q="¿Con qué música caminás vos?",tags="#lapanterarosa #henrymancini #saxofon #jazz #curiosidadesdeguitarra",tt={"s":"sonido","d":"dos tomas"})

v(567,"La zamba prohibida que pidió el público","naranja","folk",
 "¡El autor de Zamba de mi esperanza era un empresario, no un músico! El mendocino Luis Profili la firmó con otro nombre. Después, la dictadura la prohibió. Pero en Cosquín, en enero de mil novecientos setenta y ocho, la gente se la pidió a gritos a Jorge Cafrune. ¡Y él la cantó igual! ¿Vos te la sabés entera?",
 ["LA ZAMBA","PROHIBIDA…","¡Y LA CANTÓ!"],"mendocino","empresario","¿¡UN EMPRESARIO!?",
 [(None,97),("Cosquin",103),("Jorge",93)],[(None,"señala"),("empresario","susto"),("mendocino","explica"),("prohibio","explica"),("canto igual","festeja"),("Vos te","señala")],
 [("mendocino","la dictadura","LUIS PROFILI,","CON SEUDÓNIMO"),("la dictadura","Jorge","PROHIBIDA POR","LA DICTADURA"),("Jorge","Vos te","JORGE CAFRUNE,","COSQUÍN 1978")],
 ("Vos te","¿Te la sabés","entera?"),"der","barrido","hojas","""
    k = P.fase(t, TT, ("p", "c"), 2.2)
    B = (58, 32, 20)
    P.tit(tp, w, ("¿QUIÉN LA ESCRIBIÓ?", "¡SHHH! PROHIBIDA", "¡Y LA CANTÓ!")[k], AC, m=38)
    if k == 0:
        tp.rect(28, 82, 452, 360, fill=(250, 220, 160))
        tp.poly([(28, 236), (96, 150), (150, 206), (222, 128), (300, 216), (372, 160), (452, 226), (452, 300), (28, 300)], fill=(176, 150, 170))
        for x, y in ((96, 150), (222, 128), (372, 160)):
            tp.poly([(x, y), (x + 21, y + 24), (x + 7, y + 19), (x - 4, y + 27), (x - 19, y + 24)], fill=WHITE)
        for r in range(3):
            for i in range(9):
                x, y = 46 + i * 48 + (r % 2) * 14, 262 + r * 13
                if x < 440:
                    tp.circle(x, y, 9, fill=(110, 150, 80))
        tp.rect(28, 300, 452, 360, fill=(160, 104, 66), outline=B, w=4)
        s = math.sin(t * 6)
        P.monigote(tp, 124, 302, 1.18, (60, 66, 90), pelo=(80, 60, 50), brazos=(20, 40), borde=B)
        tp.poly([(118, 218), (130, 218), (127, 256), (124, 262), (121, 256)], fill=(200, 60, 50), outline=B, w=2)
        z = P.giro(312, 262, 1, 4)
        tp.poly([z(-118, -62), z(118, -62), z(118, 74), z(-118, 74)], fill=(255, 250, 234), outline=B, w=5)
        tp.text(*z(0, -40), "ZAMBA DE MI ESPERANZA", "arialblack", 14, B)
        for i in range(3):
            tp.line([z(-98, -16 + i * 15), z(96 - i * 22, -16 + i * 15)], 3, (200, 180, 150))
        tp.text(*z(-66, 46), "FIRMA:", "arialblack", 13, (150, 120, 90))
        n = min(1, (t % 2.2) / 1.1) if not TT else min(1, max(0, (t - TT["f"]) / 0.9))
        m_ = "L. H. MORALES"[:int(13 * n + 0.01)]
        if m_:
            tp.text(*z(-34, 47), m_, "arialblack", 17, (40, 70, 170), anchor="lm")
        px, py = z(-30 + 134 * n, 38)
        tp.line([(px, py), (px + 22 + 3 * s, py - 36)], 7, B)
        tp.line([(px, py), (px + 22 + 3 * s, py - 36)], 3.5, (60, 110, 200))
    elif k == 1:
        tp.rect(28, 82, 452, 360, fill=(120, 110, 110))
        for i in range(12):
            tp.rect(28 + i * 36, 82, 28 + i * 36 + 18, 360, fill=(130, 120, 120)) if i < 11 else None
        z = P.giro(240, 220, 1, -3 + math.sin(t * 2))
        P.disco(tp, 240, 218, 112, (240, 150, 60), t, 0.25)
        tp.text(240, 205, "ZAMBA DE MI", "arialblack", 9.6, B)
        tp.text(240, 224, "ESPERANZA", "arialblack", 11.5, B)
        u = 1 + 0.5 * max(0, 1 - ((t - TT["p"]) if TT else (t % 2.2)) / 0.22)
        z = P.giro(240, 222, u, -2)
        tp.poly([z(-168, -34), z(168, -34), z(168, 34), z(-168, 34)], fill=(255, 246, 236), outline=(206, 40, 36), w=9)
        tp.text(*z(0, 0), "PROHIBIDA", "arialblack", 45 * u, (206, 40, 36))
    else:
        tp.rect(28, 82, 452, 360, fill=(44, 40, 90))
        for i in range(20):
            tp.circle(40 + (i * 83) % 400, 90 + (i * 37) % 100, 1.8, fill=(240, 236, 210))
        for x, d in ((64, 1), (416, -1)):
            tp.poly([(x - 7, 88), (x + 7, 88), (240 + d * 60 + 26, 306), (240 + d * 60 - 60, 306)], fill=(70, 62, 124))
        tp.rect(116, 90, 364, 124, fill=(240, 120, 50), outline=B, w=4, r=8)
        tp.text(240, 107, "COSQUÍN 1978", "arialblack", 24, WHITE)
        tp.rect(28, 300, 452, 322, fill=(170, 110, 70), outline=B, w=4)
        s = math.sin(t * 4)
        P.figura(tp, 240, 310, 0.78, (150, 50, 40), pelo=(36, 28, 26), brazos=(0, 0), boca=0.4 + 0.6 * abs(math.sin(t * 5)), barba=(36, 28, 26), falda=None, largo=False, pant=(40, 36, 50), sombrero=(50, 40, 40), guita="criolla", borde=B)
        P.notas(tp, t, 50, 130, 150, 270, 3, (255, 214, 110), 1.0)
        P.notas(tp, t + 1.5, 350, 430, 150, 270, 3, (255, 214, 110), 1.0)
        for i in range(11):
            x = 48 + i * 38.4
            y = 356 - 6 * abs(math.sin(t * 6 + i * 1.1))
            tp.circle(x, y - 14, 13, fill=((90, 60, 50), (50, 36, 40), (120, 80, 50))[i % 3], outline=B, w=3)
            for d in (-1, 1):
                tp.line([(x + d * 11, y - 2), (x + d * 15, y - 32)], 6, (226, 176, 140))
""",size=62,sfx="magia",tit="Estaba prohibida… ¡y Cafrune la cantó igual! 🎶🇦🇷",alts=("El empresario que escribió Zamba de mi esperanza","La canción que el público de Cosquín pidió a gritos"),
 desc="Zamba de mi esperanza es del empresario mendocino Luis Profili, que la registró en 1964 como Luis H. Morales. La dictadura la prohibió, pero en enero de 1978 el público de Cosquín se la pidió a Jorge Cafrune y él la cantó: «si mi pueblo me la pide, la voy a cantar».",q="¿Te la sabés entera?",tags="#folkloreargentino #cafrune #cosquin #zambademiesperanza #curiosidadesdeguitarra",tt={"f":"firmo","p":"prohibio","c":"Jorge"})

v(568,"Lo que quiere decir Kumbaya","verde","reggae",
 "¿Sabés qué quiere decir Kumbaya? ¡Vení para acá! Sale de come by here, una frase en inglés, dicha con el acento de los afroamericanos de la costa de Georgia. Era un ruego a Dios: Señor, acercate. La grabación más antigua que se conoce es de mil novecientos veintiséis, en un cilindro de cera. ¿La cantaste en algún fogón?",
 ["TODOS CANTAN","KUMBAYA…","¿QUÉ DICE?"],"come by","Veni para","¡VENÍ!",
 [(None,93),("Georgia",112),("grabacion",89)],[(None,"señala"),("Veni para","susto"),("come by","explica"),("ruego","explica"),("grabacion","festeja"),("cantaste","señala")],
 [("come by","ruego","KUMBAYA =","COME BY HERE"),("ruego","grabacion","UN RUEGO: «SEÑOR,","ACERCATE»"),("grabacion","cantaste","LA MÁS ANTIGUA:","AÑO 1926")],
 ("cantaste","¿La cantaste","en un fogón?"),"izq","fundido","notas","""
    k = P.fase(t, TT, ("g", "g"), 2.6) and 1
    B = (28, 40, 40)
    P.tit(tp, w, "CILINDRO DE CERA" if k else "KUM-BA-YA = VENÍ ACÁ", AC, m=36)
    if not k:
        tp.rect(28, 82, 452, 360, fill=(30, 46, 86))
        for i in range(18):
            tp.circle(40 + (i * 71) % 400, 92 + (i * 43) % 80, 1.6 + abs(math.sin(t * 2 + i)), fill=(240, 240, 210))
        for x, e in ((58, 1.0), (108, 0.8), (376, 0.85), (424, 1.05)):
            for i in range(3):
                q = (36 - i * 8) * e
                if x - q > 24 and x + q < 456:
                    tp.poly([(max(28, x - q), 250 - i * 34 * e), (min(452, x + q), 250 - i * 34 * e), (x, 196 - i * 34 * e)], fill=(24, 74, 70))
        tp.rect(28, 246, 452, 360, fill=(50, 84, 66))
        tp.ellipse(130, 286, 350, 356, fill=(214, 130, 70))
        tp.ellipse(160, 296, 320, 350, fill=(246, 176, 90))
        for d in (-1, 1):
            tp.line([(240 - d * 36, 340), (240 + d * 36, 318)], 13, B)
            tp.line([(240 - d * 36, 340), (240 + d * 36, 318)], 7, (140, 88, 56))
        for e, col in ((1.0, (240, 96, 50)), (0.72, (255, 160, 60)), (0.42, (255, 232, 140))):
            f = 6 * math.sin(t * 11 + e * 5)
            tp.poly(P.suave([(240 - 30 * e, 326), (240 - 33 * e, 296), (240 - 14 * e, 276), (240 - 8 * e + f, 326 - 100 * e), (240 + 12 * e, 282), (240 + 32 * e, 300), (240 + 30 * e, 326)]), fill=col)
        s = math.sin(t * 2.6)
        for i, (x, ro, pe, pi_, g) in enumerate(((78, (240, 170, 80), (60, 40, 34), (238, 194, 158), None), (146, (220, 90, 90), (30, 24, 26), (120, 80, 58), None), (334, (110, 180, 220), (190, 130, 60), (244, 204, 170), None), (402, (170, 130, 210), (34, 28, 30), (150, 104, 76), None))):
            P.figura(tp, x + 4 * s, 346, 0.68, ro, pelo=pe, piel=pi_, brazos=(60 + 8 * s, 60 - 8 * s), codos=(30, 30), boca=0.3 + 0.6 * abs(math.sin(t * 4 + i * 0.4)), falda="corta" if i % 2 else None, largo=i % 2 == 1, pant=(60, 66, 90), gira=3 * s, borde=B)
        n = int(t * 2.2) % 3
        for i, l in enumerate(("KUM", "BA", "YA")):
            tp.text(150 + i * 90, 122 - (7 if i == n else 0), l, "arialblack", 36 if i == n else 29, (255, 224, 110) if i == n else WHITE)
    else:
        tp.rect(28, 82, 452, 360, fill=(236, 214, 176))
        for i in range(7):
            tp.line([(28, 100 + i * 34), (452, 100 + i * 34)], 2, (224, 198, 156))
        tp.rect(28, 310, 452, 360, fill=(150, 98, 64), outline=B, w=4)
        tp.rect(70, 252, 290, 314, fill=(170, 104, 60), outline=B, w=5, r=6)
        tp.rect(84, 264, 276, 302, fill=(196, 130, 80), outline=B, w=3, r=4)
        tp.text(180, 283, "AÑO 1926", "arialblack", 24, (255, 236, 190))
        tp.line([(112, 252), (112, 214)], 9, B)
        tp.line([(244, 252), (244, 214)], 9, B)
        tp.rect(120, 186, 236, 236, fill=(240, 196, 90), outline=B, w=5, r=9)
        for i in range(13):
            x = 126 + ((i * 8.6 + t * 22) % 106)
            tp.line([(x, 189), (x, 233)], 2, (204, 150, 60))
        a = t * 5
        tp.line([(244, 212), (268, 212), (268 + 15 * math.cos(a), 212 + 15 * math.sin(a))], 7, B)
        tp.circle(268 + 15 * math.cos(a), 212 + 15 * math.sin(a), 7, fill=(206, 80, 60), outline=B, w=2)
        nx = 136 + (t * 9) % 84
        tp.line([(nx, 187), (nx + 12, 164), (nx + 40, 156)], 7, B)
        tp.poly([(nx + 34, 148), (nx + 34, 164), (min(438, nx + 180), 224), (min(438, nx + 180), 96)], fill=(230, 160, 70), outline=B, w=5)
        tp.ellipse(min(438, nx + 180) - 15, 96, min(438, nx + 180) + 10, 224, fill=(120, 70, 44), outline=B, w=4)
        for i in range(3):
            u = (t * 0.6 + i / 3) % 1
            P.nota(tp, 380 + 30 * u + 0, 300 - 40 * u, 0.9, (60, 130, 100)) if i == 9 else None
        P.notas(tp, t, 330, 440, 236, 306, 4, (40, 120, 90), 0.9)
""",size=72,sfx="magia",tit="¿Qué quiere decir KUMBAYA? 🔥🎶",alts=("La cantaste mil veces y no sabías esto","De un ruego en Georgia a todos los fogones"),
 desc="Kumbaya viene de «come by here» («vení para acá»), un canto espiritual afroamericano del sudeste de Estados Unidos. La grabación más antigua que se conoce la hizo Robert Winslow Gordon en Georgia, en 1926, en un cilindro de cera, y está en la Biblioteca del Congreso.",q="¿La cantaste en algún fogón?",tags="#kumbaya #fogon #campamento #musica #curiosidadesdeguitarra",tt={"g":"grabacion"})

v(569,"El disco de Bach hecho con cables","oro","pop",
 "¡El disco de música clásica que rompió todo se tocó con cables y perillas! En mil novecientos sesenta y ocho, Wendy Carlos grabó a Bach en un sintetizador Moog, capa por capa. Los puristas se agarraban la cabeza. Pero fue el primer disco clásico en llegar al platino, y ganó tres Grammys. ¿Vos sos de violín, o de sintetizador?",
 ["ESTE DISCO","DE BACH SE HIZO","CON CABLES"],"sesenta","cables","¡CABLES!",
 [(None,87),("Wendy",111),("primer disco",105)],[(None,"señala"),("cables","susto"),("sesenta","explica"),("puristas","explica"),("platino","festeja"),("violin","señala")],
 [("sesenta","puristas","WENDY CARLOS,","AÑO 1968"),("puristas","ganó","PRIMER CLÁSICO","EN LLEGAR A PLATINO"),("ganó","Vos sos","¡Y TRES","PREMIOS GRAMMY!")],
 ("Vos sos","¿Violín o","sintetizador?"),"der","circulo","luces","""
    k = P.fase(t, TT, ("x", "x"), 2.8) and 1
    B = (30, 22, 18)
    P.tit(tp, w, "¡DISCO DE PLATINO!" if k else "BACH, ENCHUFADO", AC, m=38)
    if not k:
        tp.rect(34, 82, 446, 360, fill=(120, 76, 50))
        tp.rect(150, 92, 438, 352, fill=(50, 46, 56), outline=B, w=5, r=6)
        for r in range(4):
            tp.line([(152, 92 + 65 * r), (436, 92 + 65 * r)], 3, (30, 28, 36)) if r else None
            for i in range(6):
                cx_, cy_ = 178 + i * 47, 114 + r * 65
                a = t * (0.8 + 0.3 * ((i + r) % 3)) + i + r * 2
                tp.circle(cx_, cy_, 13, fill=(226, 222, 210), outline=B, w=3)
                tp.line([(cx_, cy_), (cx_ + 11 * math.cos(a), cy_ + 11 * math.sin(a))], 3.5, (200, 60, 50))
                tp.circle(cx_, cy_ + 28, 6, fill=(20, 18, 24), outline=(170, 170, 180), w=3)
                if (i * 7 + r * 5 + int(t * 6)) % 6 == 0:
                    tp.circle(cx_ + 21, cy_ + 28, 4.5, fill=(255, 90, 80))
        n = 6 if not TT else min(6, max(1, int((t - 0.2) / 0.5)))
        for j, (a, b_, c_, d, col) in enumerate(((0, 0, 3, 1, (240, 90, 70)), (1, 1, 4, 2, (90, 190, 240)), (5, 0, 2, 2, (255, 210, 80)), (0, 2, 4, 0, (140, 220, 130)), (1, 3, 5, 2, (240, 140, 200)), (3, 3, 5, 1, (250, 170, 80)))):
            if j < n:
                x0, y0, x1, y1 = 178 + a * 47, 142 + b_ * 65, 178 + c_ * 47, 142 + d * 65
                pts = [(x0 + (x1 - x0) * q / 12, min(350, y0 + (y1 - y0) * q / 12 + (34 + 5 * math.sin(t * 2 + j)) * math.sin(math.pi * q / 12))) for q in range(13)]
                tp.line(pts, 8, B)
                tp.line(pts, 4.5, col)
        y = 218 + 3 * math.sin(t * 5)
        x = 92
        tp.poly(P.suave([(x - 50, 356), (x - 46, y + 74), (x, y + 52), (x + 46, y + 74), (x + 50, 356)]), fill=(236, 232, 222), outline=B, w=4)
        for d in (-1, 1):
            for i in range(5):
                tp.circle(x + d * 39, y - 22 + i * 17, 13, fill=(246, 242, 232), outline=B, w=3)
        tp.ellipse(x - 35, y - 40, x + 35, y + 52, fill=(240, 204, 172), outline=B, w=4)
        tp.poly(P.suave([(x - 37, y - 8), (x - 40, y - 44), (x, y - 62), (x + 40, y - 44), (x + 37, y - 8), (x + 22, y - 26), (x, y - 30), (x - 22, y - 26)]), fill=(246, 242, 232), outline=B, w=3)
        for d in (-1, 1):
            tp.circle(x + d * 13, y + 2, 4, fill=B)
            tp.line([(x + d * 7, y - 9), (x + d * 20, y - 12)], 4, (150, 130, 110))
        tp.arc(x, y + 20, 10, 20, 160, 4, (170, 80, 70))
        tp.arc(x, y - 14, 46, 180, 360, 8, (200, 50, 46))
        for d in (-1, 1):
            tp.ellipse(x + d * 44 - 11, y - 14, x + d * 44 + 11, y + 24, fill=(200, 50, 46), outline=B, w=4)
        P.notas(tp, t, 44, 134, 126, 156, 2, (255, 214, 110), 0.75)
    else:
        tp.rect(34, 82, 446, 360, fill=(90, 40, 50))
        P.rayos(tp, 176, 214, 116, 130, 26, (150, 80, 80), t * 0.5, 10)
        tp.rect(62, 104, 290, 326, fill=(250, 240, 214), outline=(214, 170, 90), w=9)
        P.disco(tp, 176, 204, 82, (120, 130, 150), t)
        tp.circle(176, 204, 82, outline=(236, 240, 246), w=9)
        tp.text(176, 204, "BACH", "arialblack", 15, B)
        tp.rect(100, 294, 252, 318, fill=(206, 212, 222), outline=B, w=3)
        tp.text(176, 306, "DISCO DE PLATINO", "arialblack", 12.5, B)
        n = 3 if not TT else sum(t > TT["g"] + i * 0.22 for i in range(3))
        for i in range(3):
            x, y = 366, 156 + i * 78
            if i < n:
                b = 3 * abs(math.sin(t * 5 + i))
                z = P.giro(x - 6, y - b, 0.72, -14)
                tp.rect(x - 32, y + 16, x + 24, y + 28, fill=(120, 72, 46), outline=B, w=3)
                tp.poly([z(-9, 16), z(9, 16), z(6, -12), z(-6, -12)], fill=(255, 206, 90), outline=B, w=3)
                tp.poly([z(-12, -10), z(12, -10), z(44, -52), z(-20, -48)], fill=(255, 206, 90), outline=B, w=3)
                tp.ellipse(z(12, -50)[0] - 24, z(12, -50)[1] - 9, z(12, -50)[0] + 24, z(12, -50)[1] + 9, fill=(190, 130, 50), outline=B, w=3)
            else:
                tp.text(x, y, "?", "arialblack", 34, (150, 80, 80))
""",size=68,sfx="magia",tit="Bach con cables: el disco que enfureció a los puristas 🎛️",alts=("El primer disco clásico de platino no tenía violines","Wendy Carlos enchufó a Bach"),
 desc="Switched-On Bach (1968), de Wendy Carlos, son obras de Bach tocadas en un sintetizador Moog y grabadas capa por capa. Fue el primer disco de música clásica en llegar al platino en Estados Unidos y ganó tres Grammys.",q="¿Sos de violín o de sintetizador?",tags="#bach #sintetizador #moog #musicaclasica #curiosidadesdeguitarra",tt={"x":"primer disco","g":"tres Grammys"})

v(570,"La canción más alegre se toca en los entierros","violeta","blues",
 "¡Una de las canciones más alegres del jazz se toca en los entierros! En Nueva Orleans, la banda acompaña el cajón hasta el cementerio, despacito y triste. Pero a la vuelta, la misma canción explota: trompetas, paraguas y todo el barrio bailando, para celebrar esa vida. Es When the Saints. ¿Vos llorarías, o bailarías?",
 ["LA CANCIÓN MÁS","ALEGRE SE TOCA","EN ENTIERROS"],"Orleans","entierros","¿¡ENTIERROS!?",
 [(None,98),("a la vuelta",161),("When",116)],[(None,"señala"),("entierros","susto"),("Orleans","explica"),("cementerio","explica"),("a la vuelta","festeja"),("llorarias","señala")],
 [("Orleans","a la vuelta","IDA AL CEMENTERIO:","LENTO Y TRISTE"),("a la vuelta","When","LA VUELTA:","¡PURA FIESTA!"),("When","Vos llorarias","WHEN THE SAINTS,","NUEVA ORLEANS")],
 ("Vos llorarias","¿Llorarías","o bailarías?"),"izq","persiana","notas","""
    k = P.fase(t, TT, ("v", "v"), 2.6) and 1
    B = (24, 16, 32)
    P.tit(tp, w, "¡LA VUELTA!" if k else "LA IDA…", AC, m=44)
    tp.rect(34, 82, 446, 360, fill=(250, 160, 90) if k else (74, 78, 110))
    if k:
        P.rayos(tp, 240, 190, 70, 98, 16, (255, 206, 110), t * 0.6, 12)
    for x, h, col, c2 in ((34, 150, (230, 110, 120), (96, 92, 124)), (136, 130, (110, 190, 190), (88, 88, 118)), (240, 156, (250, 214, 120), (100, 96, 128)), (346, 136, (170, 130, 210), (90, 90, 120))):
        tp.rect(x, 300 - h, x + 100, 306, fill=col if k else c2, outline=B, w=3)
        tp.rect(x + 4, 300 - h + 52, x + 96, 300 - h + 60, fill=B)
        for i in range(9):
            tp.line([(x + 8 + i * 10.6, 300 - h + 36), (x + 8 + i * 10.6, 300 - h + 52)], 2.5, B)
        tp.line([(x + 4, 300 - h + 36), (x + 96, 300 - h + 36)], 4, B)
        for d in (18, 62):
            tp.rect(x + d, 300 - h + 10, x + d + 20, 300 - h + 50, fill=(255, 236, 170) if k else (60, 60, 86), outline=B, w=3)
    tp.rect(34, 300, 446, 360, fill=(140, 96, 96) if k else (62, 62, 84))
    v_ = 9 if k else 2.6
    if not k:
        dx = 12 * math.sin(t * 0.8)
        y = 296 + 2 * math.sin(t * v_)
        tp.poly([(146 + dx, y - 40), (262 + dx, y - 40), (274 + dx, y - 22), (262 + dx, y), (146 + dx, y), (134 + dx, y - 22)], fill=(120, 74, 50), outline=B, w=5)
        tp.line([(140 + dx, y - 22), (268 + dx, y - 22)], 3, (170, 116, 80))
        for i in range(4):
            x = 162 + i * 28 + dx
            for q in range(5):
                tp.circle(x + 6 * math.cos(q * 1.257), y - 46 + 6 * math.sin(q * 1.257), 5, fill=(240, 236, 246))
            tp.circle(x, y - 46, 3.4, fill=(250, 210, 90))
        for i, x in enumerate((96, 146, 256, 304)):
            P.monigote(tp, x + dx, 354 - 2 * abs(math.sin(t * v_ + i)), 0.72, (34, 32, 46), pelo=(28, 24, 26), piel=((110, 72, 52), (150, 104, 76))[i % 2], brazos=(26, 26), boca=-0.8, borde=B)
        P.trompeta(tp, 366 + dx * 0.4, 288, 0.62, (206, 180, 110), B, 14)
        P.monigote(tp, 340 + dx * 0.4, 354, 0.78, (34, 32, 46), pelo=(28, 24, 26), piel=(110, 72, 52), brazos=(60, 66), boca=0.0, borde=B)
        u = (t * 0.25) % 1
        P.nota(tp, 404, 250 - 70 * u, 0.9, (170, 170, 210))
        P.nota(tp, 380, 214 - 60 * ((u + 0.5) % 1), 0.8, (170, 170, 210))
    else:
        for i, (x, ro, pi_) in enumerate(((78, (250, 220, 90), (110, 72, 52)), (160, (110, 210, 190), (240, 200, 166)), (242, (240, 90, 110), (90, 60, 46)), (324, (250, 250, 250), (150, 104, 76)), (404, (150, 120, 230), (110, 72, 52)))):
            s = math.sin(t * v_ + i * 1.3)
            y = 354 - 14 * abs(s)
            P.figura(tp, x + 6 * s, y, 0.72, ro, pelo=(30, 24, 26), piel=pi_, brazos=(120 + 20 * s, 60) if i % 2 else (60, 128 + 18 * s), codos=(16, 20), boca=0.9, falda="corta" if i in (0, 4) else None, largo=i in (0, 4), pant=(50, 50, 80), gira=6 * s, borde=B)
            if i in (0, 2, 4):
                ux, uy = x + 40 + 6 * s, y - 128
                if ux > 412:
                    ux = 404
                tp.line([(ux, uy - 34), (ux - 6, uy + 14)], 5, B)
                cs = [(ux - 34 + j * 13.6, uy - 24 - 22 * math.sin(math.pi * j / 5)) for j in range(6)]
                tp.poly(cs + [(ux + 34, uy - 18), (ux - 34, uy - 18)], fill=((240, 90, 110), (255, 226, 110), (250, 250, 250))[i // 2], outline=B, w=4)
        P.trompeta(tp, 196, 262 + 5 * math.sin(t * v_), 0.6, (255, 206, 90), B, -10)
        P.notas(tp, t * 1.6, 60, 420, 124, 200, 6, WHITE, 0.9)
""",size=66,sfx="magia",tit="La canción más alegre del jazz se toca en entierros 🎺☂️",alts=("A la ida llorás, a la vuelta bailás","Así despiden a los músicos en Nueva Orleans"),
 desc="When the Saints Go Marching In es un canto espiritual que en Nueva Orleans se toca en los funerales con banda: lento camino al cementerio, y a pura fiesta en el regreso, para celebrar la vida del que se fue. Louis Armstrong la hizo famosa en 1938.",q="¿Vos llorarías o bailarías?",tags="#nuevaorleans #jazz #louisarmstrong #trompeta #curiosidadesdeguitarra",tt={"v":"a la vuelta"})

v(571,"El cassette nació de un pedazo de madera","turquesa","rock",
 "¡El cassette nació de un pedacito de madera! El ingeniero Lou Ottens hizo cortar un bloque justo del tamaño del bolsillo de su saco: así de chico tenía que ser. Salió en mil novecientos sesenta y tres. ¿Y el bloque? ¡Lo usó para calzar el auto, cambiando una rueda, y lo perdió! ¿Llegaste a usar cassettes?",
 ["EL CASSETTE","NACIÓ DE UNA","MADERITA"],"ingeniero","madera","¿¡MADERA!?",
 [(None,120),("bolsillo",80),("Salio",87)],[(None,"señala"),("madera","susto"),("ingeniero","explica"),("cortar","explica"),("Salio","festeja"),("Llegaste","señala")],
 [("ingeniero","bolsillo","LOU OTTENS,","DE PHILIPS"),("bolsillo","Salio","TENÍA QUE ENTRAR","EN EL BOLSILLO"),("Salio","Llegaste","EL CASSETTE,","AÑO 1963")],
 ("Llegaste","¿Llegaste a","usar cassettes?"),"der","barrido","luces","""
    k = P.fase(t, TT, ("s", "a"), 2.3)
    B = (30, 40, 44)
    P.tit(tp, w, ("¿ENTRA O NO ENTRA?", "¡ENTRÓ LA MÚSICA!", "ADIÓS, BLOQUECITO")[k], AC, m=34)
    if k < 2:
        tp.rect(44, 82, 450, 360, fill=(150, 116, 90))
        for i in range(24):
            for j in range(16):
                if (i + j) % 2:
                    tp.rect(44 + i * 17, 82 + j * 17.4, min(450, 61 + i * 17), min(360, 99.4 + j * 17.4), fill=(140, 106, 82))
        tp.poly([(44, 82), (132, 82), (212, 360), (44, 360)], fill=(128, 96, 74), outline=B, w=4)
        tp.poly([(132, 82), (190, 82), (222, 170), (180, 196)], fill=(116, 86, 66), outline=B, w=4)
        c = (t * 0.55) % 1
        u = smooth(min(1, c / 0.4)) if c < 0.7 else 1 - smooth((c - 0.7) / 0.3)
        x, y = 336, 168 + 66 * u
        if k == 0:
            tp.rect(x - 62, y - 42, x + 62, y + 42, fill=(222, 176, 116), outline=B, w=5, r=5)
            for i in range(4):
                tp.line([(x - 54, y - 28 + i * 18), (x - 10, y - 32 + i * 18), (x + 54, y - 26 + i * 18)], 3, (190, 140, 84))
            tp.text(x, y - 4, "10 × 6 cm", "arialblack", 16, (120, 78, 44))
        else:
            tp.rect(x - 62, y - 42, x + 62, y + 42, fill=(240, 240, 236), outline=B, w=5, r=7)
            tp.rect(x - 52, y - 34, x + 52, y + 14, fill=(240, 120, 80), outline=B, w=3, r=4)
            tp.rect(x - 46, y - 30, x + 46, y - 16, fill=WHITE)
            tp.text(x, y - 23, "TEMAS LENTOS", "arialblack", 9.5, B)
            tp.rect(x - 34, y - 12, x + 34, y + 10, fill=(60, 50, 54), outline=B, w=2, r=8)
            for d in (-1, 1):
                tp.circle(x + d * 22, y - 1, 9, fill=WHITE, outline=B, w=2)
                for j in range(3):
                    a = t * 4 + j * 2.094
                    tp.line([(x + d * 22, y - 1), (x + d * 22 + 7 * math.cos(a), y - 1 + 7 * math.sin(a))], 2.5, B)
            tp.poly([(x - 32, y + 40), (x - 26, y + 22), (x + 26, y + 22), (x + 32, y + 40)], fill=(206, 206, 202), outline=B, w=3)
            P.notas(tp, t, 250, 430, 122, 176, 4, (255, 236, 170), 0.8)
        tp.poly([(256, 236), (416, 236), (416, 330), (336, 350), (256, 330)], fill=(160, 124, 96), outline=B, w=5)
        tp.rect(250, 226, 422, 252, fill=(172, 136, 106), outline=B, w=5, r=4)
        tp.circle(336, 240, 6, fill=(96, 70, 54), outline=B, w=2)
        for i in range(9):
            tp.line([(264 + i * 17, 262), (272 + i * 17, 262)], 2.5, (206, 172, 136))
    else:
        tp.rect(44, 82, 450, 360, fill=(170, 216, 232))
        tp.rect(44, 296, 450, 360, fill=(120, 122, 132))
        for i in range(4):
            tp.line([(60 + i * 104, 346), (110 + i * 104, 346)], 5, (240, 226, 140))
        b = 1.4 * math.sin(t * 7)
        x, y = 250, 262 + b
        tp.poly(P.suave([(x - 160, y + 14), (x - 162, y - 16), (x - 130, y - 32), (x - 84, y - 38), (x - 48, y - 84), (x + 56, y - 86), (x + 92, y - 38), (x + 150, y - 26), (x + 160, y - 2), (x + 154, y + 14)]), fill=(70, 150, 160), outline=B, w=5)
        tp.poly([(x - 66, y - 42), (x - 40, y - 74), (x, y - 75), (x, y - 42)], fill=(226, 244, 250), outline=B, w=4)
        tp.poly([(x + 10, y - 42), (x + 10, y - 75), (x + 48, y - 74), (x + 74, y - 42)], fill=(226, 244, 250), outline=B, w=4)
        tp.circle(x + 104, y + 18, 25, fill=(40, 42, 54), outline=B, w=3)
        tp.circle(x + 104, y + 18, 13, fill=(226, 230, 236))
        tp.circle(x - 98, y + 6, 27, outline=(40, 60, 66), w=7)
        tp.line([(x - 98, y + 18), (x - 98, 300)], 11, (90, 94, 106))
        tp.line([(x - 118, 300), (x - 78, 300)], 9, (90, 94, 106))
        tp.rect(x - 134, 302, x - 62, 326, fill=(222, 176, 116), outline=B, w=4, r=3)
        for i in range(2):
            tp.line([(x - 126, 309 + i * 9), (x - 72, 308 + i * 9)], 2, (190, 140, 84))
        P.rayos(tp, x - 98, 310, 38, 48, 12, (255, 230, 120), t, 5)
        tp.circle(70, 320, 23, fill=(40, 42, 54), outline=B, w=3)
        tp.circle(70, 320, 11, fill=(226, 230, 236))
        tp.rect(290, 96, 442, 146, fill=WHITE, outline=B, w=4, r=12)
        tp.text(366, 112, "¿DÓNDE LO", "arialblack", 17, B)
        tp.text(366, 132, "DEJÉ?", "arialblack", 17, (206, 60, 50))
""",size=64,sfx="magia",tit="El cassette nació de un pedacito de madera 📼🪵",alts=("La medida la puso el bolsillo de un saco","El bloque que terminó abajo de un auto"),
 desc="Lou Ottens, de Philips, hizo cortar un bloque de madera del tamaño del bolsillo de su saco: así de chico tenía que ser el aparato. El cassette se presentó en 1963. Según el Museo Philips, el bloque original se perdió cuando lo usó para apoyar el gato y cambiar una rueda.",q="¿Llegaste a usar cassettes?",tags="#cassette #nostalgia #anos80 #musica #curiosidadesdeguitarra",tt={"s":"Salio","a":"calzar"})

v(572,"La canción que hicieron con tres voces","rojo","rock",
 "¡El coro gigante de Bohemian Rhapsody eran tres personas! Freddie Mercury, Brian May y Roger Taylor grabaron su voz una y otra vez, unas ciento ochenta capas, durante tres semanas. La discográfica decía que era demasiado larga para la radio. Entonces, un locutor amigo la pasó catorce veces en un fin de semana. ¿Te sale el Galileo?",
 ["ESTE CORO","GIGANTE ERAN","TRES PERSONAS"],"Freddie","tres personas","¿¡SOLO TRES!?",
 [(None,103),("semanas",87),("locutor",117)],[(None,"señala"),("tres personas","susto"),("Freddie","explica"),("capas","explica"),("catorce","festeja"),("Te sale","señala")],
 [("Freddie","discografica","UNAS 180 CAPAS","DE VOCES"),("discografica","Entonces","«ES DEMASIADO","LARGA»: 5:55"),("Entonces","Te sale","14 VECES EN","UN FIN DE SEMANA")],
 ("Te sale","¿Te sale","el Galileo?"),"der","persiana","luces","""
    k = P.fase(t, TT, ("d", "l"), 2.3)
    B = (54, 20, 26)
    P.tit(tp, w, ("CORO DE TRES", "¿QUIÉN LA PASA?", "¡OTRA VEZ!")[k], AC, m=44)
    if k == 0:
        tp.rect(40, 82, 446, 360, fill=(48, 36, 74))
        q = min(1, max(0, (t - TT["f"]) / max(1, TT["c"] - TT["f"]))) if TT else (t % 2.3) / 2.3
        n = 3 + int(24 * q)
        for i in range(n - 1, -1, -1):
            f_ = i // 9
            c_ = i % 9
            x = 76 + c_ * 41 + (20 if f_ % 2 else 0)
            y = 330 - f_ * 62
            if x > 424:
                continue
            m = abs(math.sin(t * 5 + i * 0.7))
            j = i % 3
            e = 1.0 - f_ * 0.08
            tp.circle(x, y, 19 * e, fill=(240, 200, 168), outline=B, w=3)
            pe = ((34, 28, 30), (96, 62, 44), (236, 200, 120))[j]
            if j == 1:
                for a in range(8):
                    an = math.pi * (0.85 + a * 0.186)
                    tp.circle(x + 19 * e * math.cos(an), y - 3 + 18 * e * math.sin(an), 8 * e, fill=pe)
            else:
                tp.arc(x, y - 2, 17 * e, 180, 360, 9 * e, pe)
                for d in (-1, 1):
                    tp.line([(x + d * 17 * e, y - 3), (x + d * 18 * e, y + 13 * e)], 7 * e, pe)
            for d in (-1, 1):
                tp.circle(x + d * 6.5 * e, y - 1, 2.2, fill=B)
            tp.ellipse(x - 6 * e, y + 9 * e - 4 * m, x + 6 * e, y + 9 * e + 4 * m + 1, fill=(120, 30, 40))
        tp.rect(150, 92, 336, 132, fill=(255, 214, 90), outline=B, w=4, r=10)
        tp.text(243, 112, "%d VOCES" % (3 + int(177 * q)), "arialblack", 24, B)
    elif k == 1:
        tp.rect(40, 82, 446, 360, fill=(236, 206, 176))
        tp.rect(40, 318, 446, 360, fill=(150, 96, 66))
        P.disco(tp, 132, 220, 74, (220, 60, 60), t)
        tp.rect(228, 118, 432, 214, fill=(40, 40, 50), outline=B, w=5, r=8)
        s_ = int(t * 3) % 2
        tp.text(330, 150, "5:55", "arialblack", 48, (255, 90, 80) if s_ else (190, 60, 56))
        tp.text(330, 194, "LO NORMAL: 3:00", "arialblack", 14, (170, 220, 180))
        P.figura(tp, 330, 354, 0.62, (70, 74, 96), pelo=(150, 150, 156), brazos=(70, 70), codos=(60, 60), boca=-0.9, falda=None, largo=False, pant=(50, 52, 70), borde=B)
        tp.text(400, 262 - 4 * abs(math.sin(t * 6)), "¡NO!", "arialblack", 27, (206, 40, 40))
        tp.text(262, 262 - 4 * abs(math.sin(t * 6 + 1)), "¡NO!", "arialblack", 27, (206, 40, 40))
    else:
        tp.rect(40, 82, 446, 360, fill=(250, 210, 130))
        tp.rect(40, 310, 446, 360, fill=(120, 72, 60), outline=B, w=4)
        s = math.sin(t * 6)
        P.figura(tp, 128, 352, 1.0, (80, 170, 170), pelo=(110, 74, 50), brazos=(130 + 10 * s, 60), codos=(10, 30), boca=0.9, barba=(110, 74, 50), falda=None, largo=False, pant=(60, 60, 80), borde=B)
        tp.arc(128, 184, 34, 190, 350, 7, (60, 60, 70))
        for d in (-1, 1):
            tp.ellipse(128 + d * 33 - 9, 176, 128 + d * 33 + 9, 206, fill=(220, 60, 60), outline=B, w=3)
        tp.line([(210, 310), (200, 230)], 7, B)
        tp.circle(198, 224, 13, fill=(60, 60, 70), outline=B, w=3)
        n = min(14, max(1, 1 + int((t - TT["l"]) / 0.17))) if TT else 1 + int(t * 6) % 14
        for i in range(14):
            x, y = 262 + (i % 5) * 41, 122 + (i // 5) * 47
            on = i < n
            tp.circle(x, y, 18, fill=(40, 34, 44) if on else (238, 192, 112), outline=B if on else (206, 160, 90), w=3)
            if on:
                tp.circle(x, y, 7, fill=(220, 60, 60))
        tp.rect(258, 262, 432, 304, fill=WHITE, outline=B, w=4, r=10)
        tp.text(345, 283, "%d VECES" % n if n > 1 else "1 VEZ", "arialblack", 25, (206, 40, 40))
""",size=68,sfx="magia",tit="El coro gigante de Bohemian Rhapsody eran 3 personas 🎤",alts=("Ciento ochenta voces, tres cantantes","El locutor que la pasó 14 veces seguidas"),
 desc="Freddie Mercury, Brian May y Roger Taylor grabaron la parte de ópera de Bohemian Rhapsody (1975) encimando sus voces: se habla de unas 180 capas y tres semanas de trabajo. Les decían que duraba demasiado para la radio, hasta que el locutor Kenny Everett la pasó catorce veces en un fin de semana.",q="¿Te sale el Galileo?",tags="#queen #bohemianrhapsody #freddiemercury #rock #curiosidadesdeguitarra",tt={"f":"grabaron","c":"semanas","d":"discografica","l":"locutor"})
