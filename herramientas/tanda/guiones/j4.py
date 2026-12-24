v(456,"El color de tu guitarra salió de un auto","azul","rock",
 "¡El color de tu guitarra salió de un auto! En los años cincuenta, Fender usaba pintura de autos, porque aguantaba y era fácil de conseguir. El Fiesta Red era de un Ford Thunderbird, y el Olympic White, de un Cadillac. ¿De qué color es la tuya?",
 ["EL COLOR DE TU","GUITARRA SALIÓ","DE UN AUTO"],"cincuenta","auto","¡DE UN AUTO!",
 [(None,96),("Thunderbird",106),("Cadillac",147)],[(None,"señala"),("auto","susto"),("cincuenta","explica"),("Thunderbird","explica"),("Cadillac","festeja"),("De que color","señala")],
 [("cincuenta","Fiesta","FENDER USABA","PINTURA DE AUTOS"),("Fiesta","Olympic","FIESTA RED:","FORD THUNDERBIRD"),("Olympic","De que color","OLYMPIC WHITE:","CADILLAC")],
 ("De que color","¿De qué color","es la tuya?"),"izq","barrido","notas","""
    B = (26, 32, 50)
    cols = (("FIESTA RED", (236, 82, 62)), ("LAKE PLACID BLUE", (70, 130, 190)), ("OLYMPIC WHITE", (246, 240, 222)), ("SURF GREEN", (150, 214, 190)))
    k = int(t / 1.5) % 4
    f = (t / 1.5) % 1
    e = smooth(min(1, f / 0.25))
    col = P.lerp3(cols[k - 1][1], cols[k][1], e)
    if TT and t > TT["a"] - 0.1:
        k = 2 if t > TT["b"] - 0.1 else 0
        col = P.lerp3(cols[0][1] if k else cols[3][1], cols[k][1], (t - TT["b" if k else "a"] + 0.1) / 0.3)
    P.tit(tp, w, "MISMA PINTURA", AC, m=41)
    tp.rect(28, 80, 452, 362, fill=(255, 232, 196))
    tp.rect(28, 318, 452, 362, fill=(120, 124, 140))
    s = t * 120
    for i in range(6):
        x = 28 + (i * 88 - s) % 528 - 50
        a, b_ = max(30, x), min(450, x + 44)
        if b_ > a:
            tp.line([(a, 342), (b_, 342)], 5, (240, 226, 150))
    z = P.giro(100, 232, 0.82, 36)
    tp.line([z(0, -40), z(0, -168)], 17, B)
    tp.line([z(0, -40), z(0, -166)], 11, (222, 170, 100))
    for i in range(8):
        tp.line([z(-6, -52 - i * 13), z(6, -52 - i * 13)], 2, (150, 110, 60))
    tp.poly(P.suave([z(-9, -164), z(-10, -184), z(4, -206), z(15, -194), z(8, -166)]), fill=(222, 170, 100), outline=B, w=3)
    cu = P.suave([z(-14, -44), z(-40, -58), z(-50, -40), z(-38, -10), z(-46, 26), z(-34, 56), z(0, 62), z(36, 54), z(48, 24), z(38, -8), z(44, -34), z(30, -46), z(14, -38), z(10, -28), z(-10, -28)])
    tp.poly(cu, fill=col, outline=B, w=5)
    tp.poly(P.suave([z(-14, -30), z(14, -30), z(26, -4), z(30, 26), z(8, 34), z(-24, 14), z(-24, -14)]), fill=(252, 250, 244), outline=(160, 160, 170), w=2)
    for i, y in enumerate((-18, -2, 14)):
        tp.line([z(-13, y + (4 if i == 2 else 0)), z(13, y - (4 if i == 2 else 0))], 9, B)
        tp.line([z(-11, y + (4 if i == 2 else 0)), z(11, y - (4 if i == 2 else 0))], 5, WHITE)
    tp.line([z(-12, 40), z(12, 40)], 9, (190, 196, 210))
    for i in range(4):
        tp.line([z(-6 + i * 4, 38), z(-5 + i * 3.3, -168)], 1.3, (110, 110, 120))
    g = 1 - abs(2 * ((t * 0.7) % 1) - 1)
    tp.line([z(-36 + 8 * g, 44), z(-30 + 8 * g, 30)], 5, WHITE)
    b = 1.6 * math.sin(t * 30)
    y = 300 + b
    tp.poly(P.suave([(176, y + 20), (166, y + 2), (182, y - 14), (230, y - 20), (258, y - 50), (326, y - 52), (352, y - 20), (416, y - 14), (436, y + 2), (432, y + 20)]), fill=col, outline=B, w=5)
    tp.poly([(182, y - 14), (168, y - 26), (222, y - 20)], fill=col, outline=B, w=4)
    tp.poly([(250, y - 22), (268, y - 44), (292, y - 44), (292, y - 22)], fill=(190, 226, 246), outline=B, w=4)
    tp.poly([(301, y - 22), (301, y - 44), (322, y - 44), (340, y - 22)], fill=(190, 226, 246), outline=B, w=4)
    tp.line([(180, y + 6), (430, y + 6)], 4, (230, 234, 242))
    tp.circle(426, y - 2, 8, fill=(255, 244, 180), outline=B, w=3)
    for x in (222, 382):
        tp.circle(x, 322, 24, fill=(40, 42, 54), outline=B, w=3)
        tp.circle(x, 322, 14, fill=(250, 250, 252))
        for j in range(4):
            q = t * 12 + j * math.pi / 2
            tp.line([(x, 322), (x + 12 * math.cos(q), 322 + 12 * math.sin(q))], 3, (170, 176, 190))
    tp.rect(290, 92, 440, 166, fill=WHITE, outline=B, w=4, r=8)
    tp.rect(300, 102, 430, 132, fill=col, outline=B, w=3, r=4)
    n = cols[k][0]
    tp.text(365, 149, n, "arialblack", 17 if len(n) < 12 else 12.5, B)
""",size=66,sfx="magia",tit="El color de tu guitarra salió de un auto 🚗🎸",alts=("La Strato que se pintaba como un Cadillac","Por qué hay guitarras color Thunderbird"),
 desc="Fender usaba pinturas de DuPont hechas para autos: resistían bien y se conseguían en cualquier lado. Fiesta Red era de un Ford Thunderbird, y Olympic White y Lake Placid Blue, de Cadillac.",q="¿De qué color es la tuya?",tags="#fender #stratocaster #autos #guitarra #curiosidadesdeguitarra",tt={'a': 'Fiesta', 'b': 'Olympic'})

v(457,"El repuesto que terminó de cenicero","verde","blues",
 "¡Este repuesto de Fender terminó lleno de cenizas! La Telecaster venía con una tapa cromada sobre el puente. Pero molestaba para apoyar la mano, y casi todos la sacaban… ¡y la usaban de cenicero! Por eso se llama ashtray: cenicero, en inglés. ¿Vos se la dejarías puesta?",
 ["ESTA PIEZA DE","TU GUITARRA ERA","UN CENICERO"],"Telecaster","cenizas","¡CENIZAS!",
 [(None,88),("molestaba",80),("ashtray",102)],[(None,"señala"),("cenizas","susto"),("Telecaster","explica"),("molestaba","explica"),("ashtray","festeja"),("Vos","señala")],
 [("Telecaster","molestaba","TAPA CROMADA","SOBRE EL PUENTE"),("molestaba","ashtray","NO DEJABA APOYAR","LA MANO"),("ashtray","Vos","ASHTRAY =","CENICERO")],
 ("Vos","¿Se la dejarías","puesta?"),"der","persiana","notas","""
    c = P.tramo(t, TT, "x", 1.3, 5)
    a = smooth(min(1, max(0, (c - 1.3) / 0.9)))
    P.tit(tp, w, "ASÍ VENÍA" if c < 1.7 else "¡Y ASÍ TERMINÓ!", AC, m=40)
    B = (32, 40, 34)
    tp.rect(28, 80, 452, 362, fill=(240, 246, 232))
    tp.poly([(29, 81)] + [(196 + 92 * math.sin(math.pi * k / 16) ** 0.7, 81 + 17.5 * k) for k in range(17)] + [(29, 361)], fill=(236, 190, 90), outline=B, w=5)
    tp.poly(P.suave([(28, 92), (120, 92), (170, 120), (182, 178), (30, 178)], 2), fill=(40, 40, 46), outline=B, w=3) if False else None
    tp.rect(66, 142, 238, 300, fill=(206, 212, 220), outline=B, w=4, r=6)
    z = P.giro(152, 176, 1, -14)
    tp.poly([z(-62, -13), z(62, -13), z(62, 13), z(-62, 13)], fill=(40, 40, 46), outline=B, w=3)
    for i in range(6):
        tp.circle(*z(-48 + i * 19, 0), 5, fill=(214, 220, 228))
    for i in range(3):
        tp.rect(84 + i * 47, 226, 122 + i * 47, 248, fill=(240, 200, 90), outline=B, w=3, r=5)
    for i in range(6):
        x = 92 + i * 24
        v_ = 2 * math.sin(t * 60 + i) if c > 2.6 and int(t * 4) % 6 == i else 0
        tp.line([(x, 82), (x + v_, 160), (x, 226), (x, 284)], 2 + i * 0.3, (110, 114, 124))
        tp.circle(x, 286, 5, fill=(90, 94, 104))
    x, y = 152 + 206 * a, 214 + 66 * a - 90 * math.sin(math.pi * a)
    g = P.giro(x, y, 1 - 0.12 * a, 180 * a)
    if a < 0.5:
        pts = [g(-96, 84), g(-96, -56), g(-84, -76), g(84, -76), g(96, -56), g(96, 84)]
        tp.poly(pts, fill=(222, 228, 236), outline=B, w=5)
        tp.poly([g(-84, 76), g(-84, -50), g(-60, -50), g(-60, 76)], fill=(250, 252, 255))
        tp.poly([g(40, 76), g(40, -50), g(52, -50), g(52, 76)], fill=(196, 204, 216))
        tp.line([g(-84, -48), g(84, -48)], 4, (176, 184, 196))
        tp.text(g(0, 14)[0], g(0, 14)[1], "F", "arialblack", 44 * (1 - a), (176, 184, 196))
    else:
        s = 1 - 0.12 * a
        X, Y = x, y
        tp.poly([(X - 84 * s, Y - 34 * s), (X + 84 * s, Y - 34 * s), (X + 70 * s, Y + 44 * s), (X - 70 * s, Y + 44 * s)], fill=(222, 228, 236), outline=B, w=5)
        tp.poly([(X - 74 * s, Y - 24 * s), (X - 56 * s, Y - 24 * s), (X - 48 * s, Y + 36 * s), (X - 62 * s, Y + 36 * s)], fill=(250, 252, 255))
        tp.poly([(X + 30 * s, Y - 24 * s), (X + 42 * s, Y - 24 * s), (X + 36 * s, Y + 36 * s), (X + 26 * s, Y + 36 * s)], fill=(196, 204, 216))
        tp.ellipse(X - 84 * s, Y - 48 * s, X + 84 * s, Y - 22 * s, fill=(150, 154, 164), outline=B, w=5)
        tp.ellipse(X - 58 * s, Y - 46 * s, X + 52 * s, Y - 27 * s, fill=(96, 94, 98))
        for i in range(7):
            tp.circle(X - 42 * s + i * 13 * s, Y - 38 * s + 4 * math.sin(i * 2.2), 4, fill=(176, 172, 172))
        if a > 0.98:
            for j in range(2):
                pts = [(X - 14 + j * 30 + 9 * math.sin(k * 0.6 + t * 3 + j * 2) * k / 12, Y - 44 * s - k * 7) for k in range(15)]
                tp.line(pts, 5, (186, 194, 190))
    if c > 2.4:
        tp.rect(284, 334, 432, 358, fill=(255, 226, 120), outline=B, w=3, r=6)
        tp.text(358, 346, "DECÍA FENDER" if False else "ASHTRAY COVER", "arialblack", 14, B)
""",size=66,sfx="boom",tit="Esta pieza de la Telecaster terminó de cenicero 🎸😂",alts=("El repuesto que todos sacaban","Por qué a la tapa de la Tele le dicen ashtray"),
 desc="Las primeras Telecaster traían una tapa cromada sobre el puente. Como molestaba para apagar las cuerdas con la palma, casi todos la sacaban, y muchos la usaban de cenicero. Por eso en inglés le dicen «ashtray».",q="¿Vos se la dejarías puesta?",tags="#telecaster #fender #guitarraelectrica #curiosidades #curiosidadesdeguitarra",tt={'x': 'la usaban'})

v(458,"La canción que mantuvo una olla popular","lima","reggae",
 "¡Bob Marley puso a un amigo como autor de su tema más famoso! Vincent Ford tenía una olla popular en Trenchtown, el barrio de Bob. Con los derechos de No Woman No Cry, la olla siguió prendida, ¡y mucha gente comió gracias a eso! ¿A quién le regalarías una?",
 ["ESTA CANCIÓN","MANTUVO UNA","OLLA POPULAR"],"Vincent","amigo","¡PARA UN AMIGO!",
 [(None,92),("Trenchtown",115),("gente",137)],[(None,"señala"),("amigo","susto"),("Vincent","explica"),("Trenchtown","explica"),("gente","festeja"),("A quien","señala")],
 [("Vincent","derechos","VINCENT FORD Y SU","OLLA POPULAR"),("derechos","gente","NO WOMAN NO CRY,","AÑO 1974"),("gente","A quien","LOS DERECHOS","PAGABAN LA COMIDA")],
 ("A quien","¿A quién le","regalarías una?"),"izq","circulo","hojas","""
    P.tit(tp, w, "NOTAS A LA OLLA", AC, m=40)
    B = (24, 32, 18)
    tp.rect(32, 82, 448, 362, fill=(255, 220, 140))
    for i, (x, h, col) in enumerate(((32, 96, (220, 90, 70)), (122, 118, (90, 160, 90)), (300, 110, (240, 190, 70)), (376, 90, (90, 150, 190)))):
        x1 = min(448, x + 88)
        tp.rect(x, 290 - h, x1, 296, fill=col, outline=B, w=3)
        tp.poly([(x - 4 if x > 40 else x, 290 - h), (x1 + 4 if x1 < 444 else x1, 290 - h), (x1 - 8, 274 - h), (x + 8, 274 - h)], fill=(170, 176, 180), outline=B, w=3)
        tp.rect(x + 30, 246, x + 56, 296, fill=P.lerp3(col, B, 0.5), outline=B, w=3)
    tp.rect(32, 292, 448, 362, fill=(206, 160, 100))
    for i in range(3):
        q = t * 9 + i * 2
        tp.poly(P.suave([(204 + i * 34, 346), (194 + i * 34, 326), (206 + i * 34 + 5 * math.sin(q), 306), (218 + i * 34, 326)]), fill=(255, 140, 40), outline=(220, 70, 30), w=3)
    for d in (-60, 60):
        tp.line([(240 + d * 1.1, 350), (240 + d * 0.8, 318)], 9, B)
    tp.poly(P.suave([(166, 230), (314, 230), (320, 280), (296, 322), (240, 330), (184, 322), (160, 280)], 5), fill=(70, 74, 90), outline=B, w=6)
    tp.line([(178, 254), (184, 296)], 7, (140, 146, 166))
    for d in (-1, 1):
        tp.arc(240 + d * 82, 254, 13, 0, 360, 6, B)
    tp.ellipse(160, 216, 320, 246, fill=(236, 130, 50), outline=B, w=5)
    for i in range(5):
        u = (t * 0.8 + i * 0.21) % 1
        tp.circle(184 + i * 27, 231, 3 + 5 * u, fill=(255, 176, 90), outline=(210, 100, 30), w=2)
    m = 24 * math.sin(t * 2.6)
    tp.line([(240 + m, 230), (268 + m * 0.4, 156)], 9, B)
    tp.line([(240 + m, 230), (268 + m * 0.4, 156)], 5, (206, 156, 96))
    for i in range(5):
        u = (t * 0.42 + i / 5) % 1
        x = 76 + 164 * u
        y = 190 - 96 * math.sin(math.pi * u) + 34 * u
        e = 0.95 if u < 0.85 else 0.95 * (1 - u) / 0.15
        if e > 0.15:
            P.nota(tp, x, y + 10, e, ((200, 40, 40), (30, 130, 60), (240, 170, 30))[i % 3])
    guitar(tp, 74, 272, 0.24, 14, "criolla")
    for k, (x, ro, pi) in enumerate(((352, (230, 90, 60), (110, 72, 50)), (388, (250, 200, 60), (130, 86, 60)), (424, (80, 150, 100), (96, 62, 44)))):
        y = 356 - 3 * abs(math.sin(t * 5 + k))
        P.monigote(tp, x, y, 0.84, ro, pelo=(34, 26, 24), piel=pi, brazos=(70, 20), boca=0.5 * abs(math.sin(t * 4 + k)))
        if k == 0:
            tp.ellipse(x - 52, y - 62, x - 20, y - 48, fill=WHITE, outline=B, w=3)
            for j in range(2):
                p = [(x - 40 + j * 10 + 3 * math.sin(n * 0.8 + t * 4 + j), y - 66 - n * 4) for n in range(6)]
                tp.line(p, 3, (255, 250, 236))
""",size=66,sfx="magia",tit="La canción que mantuvo prendida una olla popular 🍲🎶",alts=("El amigo que figura como autor de No Woman No Cry","Una canción que dio de comer"),
 desc="No Woman No Cry (1974) está firmada por Vincent Ford, amigo de Bob Marley, que tenía una olla popular en Trenchtown, Kingston. Los derechos ayudaron a mantenerla. Hasta hoy se discute cuánto escribió cada uno.",q="¿A quién le regalarías una canción?",tags="#bobmarley #reggae #nowomannocry #musica #curiosidadesdeguitarra")

v(459,"La orquesta de elefantes","naranja","folk",
 "¡Hay una orquesta de elefantes, y ya grabó tres discos! En Tailandia, un compositor y un cuidador les hicieron instrumentos gigantes: tambores, xilofones, gongs. Las personas solo les marcan cuándo empezar y cuándo parar. ¡El resto lo improvisan ellos, con la trompa! ¿Irías a verlos en vivo?",
 ["ESTA ORQUESTA","TOCA CON","LA TROMPA"],"Tailandia","elefantes","¡ELEFANTES!",
 [(None,133),("tambores",85),("improvisan",123)],[(None,"señala"),("elefantes","susto"),("Tailandia","explica"),("tambores","explica"),("improvisan","festeja"),("Irias","señala")],
 [("Tailandia","tambores","THAI ELEPHANT","ORCHESTRA"),("tambores","improvisan","INSTRUMENTOS","GIGANTES"),("improvisan","Irias","ELLOS ELIGEN","QUÉ TOCAR")],
 ("Irias","¿Irías a","verlos?"),"der","fundido","hojas","""
    P.tit(tp, w, "SOLO DE TROMPA", AC, m=41)
    B, gr, gr2 = (50, 42, 50), (156, 164, 184), (128, 136, 158)
    tp.rect(28, 80, 452, 362, fill=(255, 232, 170))
    for x, h in ((60, 150), (240, 120), (416, 160)):
        tp.line([(x, 320), (x + 6, 320 - h)], 13, (150, 104, 60))
        for a in range(190, 351, 32):
            q = math.radians(a + 4 * math.sin(t * 2 + a))
            p = [(x + 6 + r * math.cos(q), 320 - h + r * math.sin(q) + (r / 40) ** 2 * 11) for r in (0, 16, 30, 44)]
            tp.line([(min(449, max(31, c)), max(84, d)) for c, d in p], 9, (90, 170, 80))
    tp.rect(28, 316, 452, 362, fill=(200, 170, 100))
    b = t * 3.4
    def ele(x, y, s, d, k):
        f = (b + k * 0.5) % 1
        g = abs(math.sin(math.pi * f))
        z = lambda p, q: (x + d * p * s, y + q * s)
        for p in (-58, -26, 14, 44):
            tp.rect(min(z(p, 0)[0], z(p + 22, 0)[0]), z(0, -44)[1], max(z(p, 0)[0], z(p + 22, 0)[0]), y, fill=gr2 if p in (-26, 44) else gr, outline=B, w=4, r=7 * s)
        tp.poly(P.suave([z(-70, -60), z(-60, -108), z(-10, -122), z(50, -110), z(68, -70), z(56, -34), z(-54, -34)]), fill=gr, outline=B, w=5)
        tp.line([z(-68, -80), z(-84, -58 + 8 * math.sin(t * 5))], 5, B)
        tp.circle(*z(72, -106), 38 * s, fill=gr, outline=B, w=5)
        o = 6 * math.sin(t * 3 + k)
        tp.poly(P.suave([z(58, -132), z(26 - o, -140), z(12 - o, -108), z(26 - o, -76), z(54, -80)]), fill=gr2, outline=B, w=4)
        tp.poly(P.suave([z(50, -122), z(33 - o, -126), z(25 - o, -108), z(33 - o, -90), z(50, -94)]), fill=(236, 176, 176))
        tp.circle(*z(84, -112), 4 * s + 1, fill=B)
        tp.line([z(80, -124), z(92, -122)], 3, B)
        tip = z(136, -58 - 46 * g)
        tr = P.suave([z(98, -104), z(124, -88), z(130, -60), z(122, -52 - 20 * g), tip], 5) if False else [z(96, -104), z(116, -92), z(126, -76), z(130, -66 - 20 * g), tip]
        tp.line(tr, 25 * s, B)
        tp.line(tr, 17 * s, gr)
        tp.poly([z(92, -84), z(104, -70), z(118, -74), z(100, -90)], fill=WHITE, outline=B, w=2)
        fin = z(166, -40 - 62 * g)
        tp.line([tip, fin], 8, B)
        tp.line([tip, fin], 4, (206, 156, 96))
        tp.circle(*fin, 11 * s, fill=(226, 60, 60), outline=B, w=3)
        return f, fin
    f, p = ele(98, 352, 0.92, 1, 0)
    tp.poly([(204, 322), (290, 322), (278, 356), (216, 356)], fill=(196, 60, 50), outline=B, w=5)
    tp.ellipse(204, 308, 290, 336, fill=P.lerp3((250, 236, 204), WHITE, 1 - f), outline=B, w=5)
    tp.line([(212, 344), (282, 344)], 5, (250, 200, 80))
    for d in range(2):
        if f < 0.6:
            tp.arc(247, 318, 46 + 20 * d + 24 * f, 214, 326, 4, P.lerp3((220, 70, 40), (255, 232, 170), f / 0.6))
    g, p = ele(398, 300, 0.62, -1, 1)
    for i in range(6):
        on = i == int(b) * 2 % 6 and g < 0.6
        tp.rect(300 + i * 25, 306 + i, 321 + i * 25, 352 - i * 3, fill=(255, 206, 80) if on else (190, 120, 60), outline=B, w=3, r=3)
    P.notas(tp, t, 214, 320, 262, 100, 5, (220, 90, 30), 0.85)
""",size=66,sfx="boom",tit="La orquesta de elefantes que grabó tres discos 🐘🥁",alts=("Tocan con la trompa y nadie les dice qué","La banda más pesada del mundo"),
 desc="La Thai Elephant Orchestra nació cerca del año 2000 en Lampang, Tailandia, con el compositor Dave Soldier y el conservacionista Richard Lair. Llegó a tener 16 elefantes con instrumentos gigantes y grabó tres discos.",q="¿Irías a verlos en vivo?",tags="#elefantes #tailandia #orquesta #musica #curiosidadesdeguitarra")

v(460,"La partitura que pide cañones","lacre","epica",
 "¡Esta música tiene cañones en la partitura! Chaikovski escribió la Obertura 1812 para festejar que Rusia frenó a Napoleón. En el final anotó dieciséis cañonazos, y muchas orquestas los hacen de verdad, al aire libre. ¡Y a él no le gustaba su propia obra! ¿Qué instrumento loco sumarías vos?",
 ["ESTA MÚSICA","SE TOCA CON","CAÑONES"],"Chaikovski","canones","¡CAÑONES!",
 [(None,132),("Napoleon",112),("libre",116)],[(None,"señala"),("canones","susto"),("Chaikovski","explica"),("Napoleon","explica"),("canonazos","festeja"),("Que instrumento","señala")],
 [("Chaikovski","final","OBERTURA 1812,","DE CHAIKOVSKI"),("final","gustaba","16 CAÑONAZOS","ESCRITOS"),("gustaba","Que instrumento","¡NO LE GUSTABA","SU PROPIA OBRA!")],
 ("Que instrumento","¿Qué instrumento","sumarías?"),"izq","persiana","luces","""
    P.tit(tp, w, "¡PUM! EN LA MENOR", AC, m=37)
    B = (58, 32, 18)
    tp.rect(40, 84, 440, 356, fill=(190, 214, 230))
    tp.poly([(40, 290), (110, 250), (190, 282), (280, 244), (360, 280), (440, 254), (440, 300), (40, 300)], fill=(150, 176, 130))
    tp.rect(40, 292, 440, 356, fill=(196, 170, 110))
    c = (t % 1.7) / 1.7
    r = 16 * max(0, 1 - c / 0.25) if c < 0.25 else 0
    z = P.giro(302 + r, 262, 1, -14)
    tp.poly(P.suave([z(56, -26), z(74, -8), z(74, 12), z(54, 28)], 3), fill=(70, 72, 84), outline=B, w=4)
    tp.circle(*z(78, 2), 9, fill=(70, 72, 84), outline=B, w=4)
    tp.poly([z(-92, -17), z(56, -27), z(56, 27), z(-92, 19)], fill=(90, 94, 110), outline=B, w=5)
    tp.poly([z(-100, -23), z(-84, -23), z(-84, 25), z(-100, 25)], fill=(70, 72, 84), outline=B, w=4)
    tp.line([z(-20, -23), z(-20, 24)], 7, (70, 72, 84))
    tp.line([z(-70, -10), z(40, -16)], 5, (150, 156, 176))
    tp.poly([(306 + r, 270), (410 + r * 0.6, 336), (384 + r * 0.6, 340), (292 + r, 292)], fill=(140, 86, 46), outline=B, w=4)
    tp.circle(316 + r, 306, 38, fill=(170, 110, 60), outline=B, w=5)
    tp.circle(316 + r, 306, 27, fill=(206, 180, 120), outline=B, w=3)
    for i in range(8):
        q = i * math.pi / 4 + r * 0.03
        tp.line([(316 + r, 306), (316 + r + 28 * math.cos(q), 306 + 28 * math.sin(q))], 5, (140, 86, 46))
    tp.circle(316 + r, 306, 8, fill=B)
    m = z(-108, 1)
    if c < 0.7:
        u = c / 0.7
        for i, (a, e) in enumerate(((0, 1), (22, 0.8), (-24, 0.8), (8, 0.62), (-10, 0.55))):
            q = math.radians(194 + a)
            d = (24 + 78 * u) * (1 if i < 3 else 1.5)
            R = (15 + 22 * u) * e * (1 - 0.55 * max(0, u - 0.6) / 0.4)
            x, y = m[0] + d * math.cos(q), m[1] + d * math.sin(q) - 26 * u
            if x - R > 44 and y - R > 88:
                tp.circle(x, y, R, fill=P.lerp3((255, 252, 246), (214, 226, 234), u), outline=(176, 180, 186), w=3)
        if u < 0.3:
            P.rayos(tp, m[0] - 10, m[1] - 2, 12, 40, 9, (255, 170, 40), 0, 8)
            tp.circle(m[0] - 8, m[1] - 2, 15, fill=(255, 220, 90))
        x, y = m[0] - 36 - 60 * u, m[1] - 40 - 74 * u
        if x > 60 and y - 30 > 84:
            P.nota(tp, x, y, 1.0 - 0.4 * u, AC)
    an = 40 + 60 * math.sin(t * 2 * math.pi / 1.7)
    P.monigote(tp, 84, 352, 1.06, (36, 34, 46), pelo=(206, 206, 212), brazos=(40 + an * 0.4, 70 + an * 0.7), pant=(36, 34, 46))
    y = 352 - 116 * 1.06
    tp.poly(P.suave([(66, y + 6), (102, y + 6), (98, y + 24), (84, y + 30), (70, y + 24)]), fill=(206, 206, 212), outline=B, w=2)
    q = math.radians(70 + an * 0.7)
    tp.rect(166, 300, 238, 350, fill=(255, 250, 236), outline=B, w=4, r=4)
    n = int(t / 1.7) % 16 + 1
    tp.text(202, 315, "CAÑÓN", "arialblack", 14, B)
    tp.text(202, 334, "%d / 16" % n, "arialblack", 17, AC)
""",size=66,sfx="boom",tit="La obra clásica que se toca con cañones 💥🎻",alts=("Dieciséis cañonazos en la partitura","La obra que su autor no quería"),
 desc="Chaikovski escribió la Obertura 1812 en 1880 para recordar la resistencia rusa frente a Napoleón. La partitura marca 16 disparos de cañón: 5 en la batalla y 11 en el final. A él no le parecía una gran obra.",q="¿Qué instrumento loco sumarías a tu banda?",tags="#tchaikovsky #obertura1812 #musicaclasica #orquesta #curiosidadesdeguitarra")

v(461,"La canción hecha para relajarte","cian","lofi",
 "¡Hicieron una canción solo para que te relajes! Weightless, de Marconi Union, se armó con terapeutas del sonido. Arranca a sesenta pulsos por minuto, y baja despacito hasta cincuenta. En un estudio chico, la ansiedad bajó un sesenta y cinco por ciento. ¿Qué canción te calma a vos?",
 ["ESTA CANCIÓN","FUE HECHA PARA","RELAJARTE"],"Weightless","relajes","¡RESPIRÁ!",
 [(None,84),("pulsos",126),("ansiedad",163)],[(None,"señala"),("relajes","festeja"),("Weightless","explica"),("pulsos","explica"),("ansiedad","explica"),("Que cancion","señala")],
 [("Weightless","pulsos","WEIGHTLESS, DE","MARCONI UNION"),("pulsos","estudio","DE 60 A 50 PULSOS","POR MINUTO"),("estudio","Que cancion","LA ANSIEDAD BAJÓ","UN 65 %")],
 ("Que cancion","¿Qué canción","te calma?"),"der","fundido","luces","""
    P.tit(tp, w, "RESPIRÁ HONDO…", AC, m=41)
    B = (14, 18, 34)
    c = min(1, max(0, (t - TT["a"]) / max(1, TT["b"] - TT["a"]))) if TT else (t % 8) / 8
    bpm = 60 - 10 * c
    tp.rect(34, 82, 446, 360, fill=(34, 44, 92))
    tp.circle(376, 134, 28, fill=(255, 244, 206))
    tp.circle(366, 126, 24, fill=(34, 44, 92))
    for i in range(18):
        x, y = 48 + (i * 137) % 384, 92 + (i * 59) % 130
        tp.circle(x, y, 1.6 + 1.3 * abs(math.sin(t * 1.4 + i)), fill=(220, 230, 255))
    fl = 8 * math.sin(t * 1.3)
    x, y = 190, 214 + fl
    for a, b_, r in ((-104, 22, 26), (-70, 8, 34), (-26, 16, 38), (22, 14, 38), (66, 8, 34), (102, 22, 26)):
        tp.circle(x + a, y + b_ + 14, r, fill=(150, 170, 226))
    for a, b_, r in ((-104, 22, 26), (-70, 8, 34), (-26, 16, 38), (22, 14, 38), (66, 8, 34), (102, 22, 26)):
        tp.circle(x + a, y + b_ + 8, r, fill=(226, 234, 255))
    tp.line([(x + 30, y - 22), (x + 84, y - 26)], 27, B)
    tp.line([(x + 30, y - 22), (x + 84, y - 26)], 19, (70, 80, 130))
    tp.line([(x - 40, y - 26), (x + 30, y - 22)], 40, B)
    re = 3 * math.sin(t * 1.6)
    tp.line([(x - 40, y - 26 - re * 0.4), (x + 30, y - 22 - re * 0.2)], 32, (70, 200, 190))
    tp.ellipse(x + 82, y - 48, x + 104, y - 18, fill=(250, 246, 236), outline=B, w=3)
    tp.circle(x - 72, y - 34, 24, fill=(240, 194, 156), outline=B, w=4)
    tp.poly(P.suave([(x - 97, y - 30), (x - 94, y - 54), (x - 70, y - 62), (x - 52, y - 50), (x - 70, y - 50), (x - 86, y - 36)]), fill=(70, 46, 36), outline=B, w=2)
    tp.arc(x - 66, y - 36, 5, 20, 160, 3, B)
    tp.arc(x - 60, y - 27, 5, 20, 150, 3, B)
    tp.arc(x - 72, y - 36, 27, 200, 330, 5, (255, 140, 90))
    tp.circle(x - 78, y - 28, 9, fill=(255, 140, 90), outline=B, w=3)
    for j in range(3):
        u = (t * 0.22 + j / 3) % 1
        tp.text(x - 44 + 40 * u, y - 70 - 46 * u, "z", "arialblack", 13 + 13 * u, P.lerp3((170, 220, 255), (34, 44, 92), max(0, u - 0.5) * 1.8))
    tp.rect(46, 292, 434, 350, fill=(14, 20, 44), outline=(70, 120, 180), w=3, r=10)
    ph = lambda s: s * (1.0 - 0.06 * s / 8)
    pts = []
    for i in range(62):
        s = (t % 8) - (61 - i) * 0.05
        q = ph(max(0, s)) % 1 if s > 0 else 0.5
        pts.append((56 + i * 4.3, 322 - 20 * math.exp(-((q - 0.3) / 0.05) ** 2) + 9 * math.exp(-((q - 0.42) / 0.05) ** 2)))
    tp.line(pts, 4, AC)
    b = ph(t % 8) % 1
    e = 1 + 0.2 * math.exp(-((b - 0.3) / 0.12) ** 2)
    P.corazon(tp, 352, 321, 13 * e, (255, 90, 120))
    tp.text(402, 315, "%d" % round(bpm), "arialblack", 27, WHITE)
    tp.text(402, 337, "PULSOS", "arialblack", 11.5, (160, 190, 230))
""",size=66,sfx="magia",tit="Hicieron una canción solo para relajarte 😌🎧",alts=("De 60 a 50 pulsos por minuto","La canción que armaron con terapeutas"),
 desc="Weightless, de Marconi Union, se compuso en 2011 junto a la Academia Británica de Terapia del Sonido. En un estudio chico, encargado por una marca, 40 mujeres mostraron un 65 % menos de ansiedad al escucharla. No es un tratamiento médico, pero vale la siesta.",q="¿Qué canción te calma a vos?",tags="#weightless #relax #musicaparadormir #ansiedad #curiosidadesdeguitarra",tt={'a': 'sesenta', 'b': 'cincuenta'})

v(462,"El que leía la música con los dedos","oro","blues",
 "¡Ray Charles leía la música con los dedos! Quedó ciego a los siete años, y aprendió piano en braille: leía con una mano, mientras tocaba con la otra. Después las cambiaba. Tenía que memorizar cada compás… ¡y recién ahí juntaba las dos! ¿Vos tocás de memoria, o leyendo?",
 ["LEÍA LA MÚSICA","SIN VERLA:","CON LOS DEDOS"],"Quedo","dedos","¡CON LOS DEDOS!",
 [(None,90),("braille",107),("memorizar",91)],[(None,"señala"),("dedos","susto"),("Quedo","explica"),("braille","explica"),("juntaba","festeja"),("Vos","señala")],
 [("Quedo","leia con","CIEGO DESDE LOS","SIETE AÑOS"),("leia con","memorizar","UNA MANO LEE,","LA OTRA TOCA"),("memorizar","Vos","DESPUÉS JUNTABA","TODO DE MEMORIA")],
 ("Vos","¿De memoria","o leyendo?"),"izq","circulo","luces","""
    c = (t % 6) / 6
    cam = 1 if c >= 0.5 else 0
    P.tit(tp, w, "LEE LA IZQUIERDA" if not cam else "LEE LA DERECHA", AC, m=38)
    B = (20, 16, 12)
    piel = (124, 80, 54)
    tp.rect(34, 82, 446, 360, fill=(92, 58, 40))
    for i in range(5):
        tp.line([(34, 112 + i * 14), (446, 114 + i * 14)], 2, (78, 48, 32))
    x0 = 52 if not cam else 250
    X = 145 if not cam else 343
    tp.poly([(x0, 100), (x0 + 186, 100), (x0 + 178, 232), (x0 + 8, 232)], fill=(252, 246, 228), outline=B, w=4)
    pat = (0b101101, 0b110100, 0b100110, 0b111010, 0b010110, 0b101010, 0b110010, 0b011011, 0b100101, 0b111100)
    u = (t * 0.45) % 1
    lin = int(t * 0.45) % 3
    for r in range(3):
        for k in range(6):
            cx, cy = x0 + 26 + k * 27, 118 + r * 38
            leido = r < lin or (r == lin and k / 6 < u)
            for d in range(6):
                px, py = cx + (d // 3) * 9, cy + (d % 3) * 9
                on = pat[(r * 6 + k) % 10] >> d & 1
                tp.circle(px, py, 3.6 if on else 1.6, fill=((214, 130, 30) if leido else B) if on else (206, 196, 170))
    kx = lambda i: 44 + i * 28.2
    act = (int(t * 3.3) * 3) % 7 + (0 if cam else 7)
    ac2 = (act + 2) if act + 2 < 14 else act - 2
    f = (t * 3.3) % 1
    for i in range(14):
        on = i in (act, ac2) and f < 0.7
        tp.rect(kx(i), 262 + (4 if on else 0), kx(i) + 28.2, 350 + (3 if on else 0), fill=(255, 226, 140) if on else (252, 250, 244), outline=B, w=3, r=4)
    for i in range(13):
        if i % 7 not in (2, 6):
            tp.rect(kx(i) + 19, 262, kx(i) + 37, 314, fill=B, r=3)
    tp.rect(38, 246, 442, 264, fill=(60, 36, 24), outline=B, w=4)
    hx, hy = x0 + 18 + 158 * u, 128 + lin * 38
    d = -1 if not cam else 1
    def mano(px, py, dd, ap):
        tp.line([(px + dd * 6, py + 44), (px + dd * 30, py + 96)], 33, B)
        tp.line([(px + dd * 6, py + 44), (px + dd * 30, py + 96)], 25, (40, 60, 120))
        tp.ellipse(px - 23, py + 10, px + 25, py + 56, fill=piel, outline=B, w=4)
        for j in range(4):
            q = -18 + j * 12
            L = (4 if ap[j] else 13)
            tp.line([(px + q, py + 26), (px + q * 1.12, py - L + 4)], 15, B)
            tp.line([(px + q, py + 26), (px + q * 1.12, py - L + 4)], 10, piel)
        tp.ellipse(px - 19, py + 16, px + 21, py + 48, fill=piel)
    mano(min(410, max(66, hx)), hy + 6, d, (0, 0, 1, 1))
    tx = (kx(act) + kx(ac2)) / 2 + 14
    mano(tx, 306 + (3 if f < 0.7 else -5) - 8, 0.4 * -d, (0 if f < 0.7 else 1, 1, 0 if f < 0.7 else 1, 1)) if False else None
    for i in (act, ac2):
        px = kx(i) + 14
        py = 322 + (0 if f < 0.7 else -10)
        tp.line([(px, py), (px + (tx - px) * 0.4, 356)], 17, B)
        tp.line([(px, py), (px + (tx - px) * 0.4, 356)], 11, piel)
    if f < 0.8:
        P.nota(tp, tx, 236 - 40 * f, 0.9 * (1 - 0.5 * f), (255, 206, 90))
    gx = 343 if not cam else 137
    y = 168 + 2 * math.sin(t * 4)
    tp.poly(P.suave([(gx - 24, y + 36), (gx + 24, y + 36), (gx + 56, y + 50), (gx + 60, 246), (gx - 60, 246), (gx - 56, y + 50)], 5), fill=(44, 40, 66), outline=B, w=4)
    tp.poly([(gx - 14, y + 36), (gx + 14, y + 36), (gx, 244)], fill=WHITE)
    tp.poly([(gx, y + 44), (gx - 15, y + 36), (gx - 15, y + 52)], fill=(200, 40, 50), outline=B, w=2)
    tp.poly([(gx, y + 44), (gx + 15, y + 36), (gx + 15, y + 52)], fill=(200, 40, 50), outline=B, w=2)
    tp.circle(gx, y, 34, fill=piel, outline=B, w=4)
    tp.poly(P.suave([(gx - 35, y - 6), (gx - 28, y - 32), (gx, y - 42), (gx + 28, y - 32), (gx + 35, y - 6), (gx + 20, y - 22), (gx - 20, y - 22)]), fill=(30, 24, 22), outline=B, w=2)
    tp.rect(gx - 29, y - 11, gx - 3, y + 8, fill=B, r=6)
    tp.rect(gx + 3, y - 11, gx + 29, y + 8, fill=B, r=6)
    tp.line([(gx - 34, y - 4), (gx + 34, y - 4)], 5, B)
    tp.line([(gx - 23, y - 6), (gx - 15, y - 6)], 3, (150, 170, 200))
    tp.line([(gx + 9, y - 6), (gx + 17, y - 6)], 3, (150, 170, 200))
    tp.poly([(gx - 14, y + 15), (gx + 14, y + 15), (gx + 7, y + 25), (gx - 7, y + 25)], fill=WHITE, outline=B, w=3)
""",size=66,sfx="magia",tit="Leía la música con los dedos: así aprendió Ray Charles 🎹⠗",alts=("Una mano leía y la otra tocaba","El piano aprendido en braille"),
 desc="Ray Charles quedó ciego a los siete años y aprendió piano en una escuela para ciegos con partituras en braille: leía con una mano mientras tocaba con la otra, después al revés, y juntaba todo de memoria.",q="¿Vos tocás de memoria o leyendo?",tags="#raycharles #braille #piano #soul #curiosidadesdeguitarra")

v(463,"El primer ídolo que hizo desmayar gente","violeta","vals",
 "¡El primer ídolo con fans que se desmayaban tocaba el piano! Franz Liszt, hace casi doscientos años. La gente se peleaba por sus guantes y sus pañuelos, y hacía pulseras con las cuerdas rotas de su piano. ¡La locura hasta tuvo nombre: lisztomanía! ¿De quién fuiste fan así vos?",
 ["TENÍA FANS QUE","SE DESMAYABAN…","¡HACE 180 AÑOS!"],"Liszt","desmayaban","¡LISZTOMANÍA!",
 [(None,91),("panuelos",142),("locura",132)],[(None,"señala"),("desmayaban","susto"),("Liszt","explica"),("panuelos","explica"),("locura","festeja"),("De quien","señala")],
 [("Liszt","panuelos","FRANZ LISZT,","PIANISTA HÚNGARO"),("panuelos","locura","PULSERAS CON CUERDAS","ROTAS DE SU PIANO"),("locura","De quien","LE DECÍAN","LISZTOMANÍA")],
 ("De quien","¿De quién fuiste","fan así?"),"der","persiana","luces","""
    P.tit(tp, w, "¡AAAAAH, FRANZ!", AC, m=41)
    B = (22, 14, 40)
    tp.rect(34, 82, 446, 360, fill=(74, 30, 84))
    P.rayos(tp, 240, 172, 70, 120 if False else 88, 16, (120, 60, 130), t * 0.4, 12)
    for d in (0, 1):
        for i in range(4):
            x = 42 + i * 14 if d == 0 else 438 - i * 14
            tp.line([(x, 84), (x + (5 if d == 0 else -5) * math.sin(t * 1.5 + i), 268)], 15, (200, 50, 80) if i % 2 else (160, 34, 66))
    tp.rect(34, 264, 446, 278, fill=(206, 150, 80), outline=B, w=3)
    m = 7 * math.sin(t * 7)
    x, y = 168, 172 + 0.5 * m
    tp.rect(x - 26, 246, x + 24, 256, fill=(60, 36, 40), outline=B, w=3)
    for d in (-20, 18):
        tp.line([(x + d, 256), (x + d, 266)], 5, B)
    tp.poly([(x - 26, 194), (x + 22, 194), (x + 24, 248), (x - 28, 248)], fill=(34, 32, 48), outline=B, w=4)
    tp.poly([(x - 24, 232), (x - 6, 250), (x - 24, 266), (x - 36, 262)], fill=(34, 32, 48), outline=B, w=3)
    tp.poly(P.suave([(x - 22, y - 18), (x + 4, y - 27), (x + 20, y - 16), (x + 12, y - 8), (x - 6, y - 4), (x - 10, y + 22), (x - 32 - m, y + 26), (x - 36 - m, y)]), fill=(206, 170, 120), outline=B, w=3)
    tp.circle(x + 6, y, 19, fill=(246, 212, 184), outline=B, w=3)
    tp.poly(P.suave([(x - 14, y - 8), (x - 2, y - 24), (x + 20, y - 18), (x + 24, y - 8), (x + 4, y - 9), (x - 8, y + 14), (x - 20 - m * 0.6, y + 20)]), fill=(206, 170, 120))
    tp.arc(x + 14, y + 1, 4, 200, 340, 3, B)
    tp.arc(x + 12, y + 7, 5, 20, 150, 3, B)
    for k in (0, 1):
        g = 8 * abs(math.sin(t * 9 + k * 1.6))
        L = [(x + 8, 204), (x + 30, 226), (x + 60 + 12 * k, 224 - g)]
        tp.line(L, 13, B)
        tp.line(L, 8, (34, 32, 48))
        tp.circle(x + 62 + 12 * k, 224 - g, 7, fill=(246, 212, 184), outline=B, w=2)
    tp.rect(222, 228, 256, 240, fill=WHITE, outline=B, w=3)
    tp.poly([(246, 214), (376, 206), (384, 240), (246, 242)], fill=(26, 22, 34), outline=B, w=4)
    tp.poly(P.suave([(256, 212), (272, 130), (330, 118), (388, 150), (380, 206)], 4), fill=(44, 38, 56), outline=B, w=4)
    tp.line([(300, 208), (308, 160)], 4, (206, 150, 80))
    for d in (262, 366):
        tp.line([(d, 240), (d, 264)], 7, B)
    if (t * 0.9) % 1 < 0.6:
        u = (t * 0.9) % 1 / 0.6
        p = [(330 + 5 * k + 14 * u * k / 6, 196 - 44 * u - 12 * math.sin(k * 0.7 + u * 5)) for k in range(12)]
        tp.line([(min(436, a), max(90, b_)) for a, b_ in p], 3, (255, 226, 130))
    for i in range(5):
        u = (t * 0.5 + i / 5) % 1
        xx = 66 + i * 86 + 20 * math.sin(u * 5 + i)
        yy = 300 - 180 * math.sin(math.pi * u)
        if 50 < xx < 430 and yy > 96:
            if i % 3 == 0:
                P.corazon(tp, xx, yy, 9, (255, 90, 140))
            elif i % 3 == 1:
                z = P.giro(xx, yy, 0.8, t * 200)
                tp.poly([z(-14, -12), z(14, -9), z(11, 13), z(-13, 11)], fill=WHITE, outline=B, w=2)
            else:
                z = P.giro(xx, yy, 0.8, t * 160)
                tp.line([z(0, 0), z(0, 14)], 15, B)
                tp.line([z(0, 0), z(0, 14)], 11, WHITE)
                for a in (-6, -2, 2, 6):
                    tp.line([z(a, 0), z(a * 1.3, -13)], 4, WHITE)
    for i in range(7):
        xx = 62 + i * 59
        b = 7 * abs(math.sin(t * 6 + i * 1.3))
        des = i == 5 and t % 3 > 1.2
        pl = ((90, 50, 30), (220, 170, 80), (40, 28, 30), (180, 90, 40), (70, 44, 36), (230, 190, 110), (50, 34, 40))[i]
        ro = ((240, 120, 160), (120, 190, 240), (250, 200, 90), (160, 220, 150), (240, 140, 90), (200, 160, 240), (120, 220, 210))[i]
        if des:
            z = P.giro(xx + 6, 344, 1, 62)
            tp.circle(*z(0, -22), 16, fill=(246, 212, 184), outline=B, w=3)
            tp.poly([z(-16, -6), z(16, -6), z(20, 20), z(-20, 20)], fill=ro, outline=B, w=3)
            for d in (-6, 6):
                tp.line([z(d - 3, -26), z(d + 3, -20)], 2.4, B)
                tp.line([z(d + 3, -26), z(d - 3, -20)], 2.4, B)
            continue
        for d in (-1, 1):
            tp.line([(xx + d * 12, 340 - b), (xx + d * 23, 300 - b)], 10, B)
            tp.line([(xx + d * 12, 340 - b), (xx + d * 23, 300 - b)], 6, (246, 212, 184))
        tp.poly([(xx - 19, 360), (xx - 16, 336 - b), (xx + 16, 336 - b), (xx + 19, 360)], fill=ro, outline=B, w=3)
        tp.poly(P.suave([(xx - 17, 332 - b), (xx - 18, 312 - b), (xx, 302 - b), (xx + 18, 312 - b), (xx + 17, 332 - b)]), fill=pl, outline=B, w=2)
        tp.circle(xx, 320 - b, 13, fill=pl)
        tp.circle(xx, 303 - b, 7, fill=pl, outline=B, w=2)
""",size=62,sfx="boom",tit="El primer ídolo con fans que se desmayaban 🎹😱",alts=("Lisztomanía: la locura de hace 180 años","Pulseras hechas con cuerdas de piano"),
 desc="En la década de 1840, los conciertos de Franz Liszt volvían loco al público: se peleaban por sus guantes y pañuelos, y hacían pulseras con las cuerdas que se rompían en su piano. El poeta Heine lo llamó lisztomanía.",q="¿De quién fuiste fan así vos?",tags="#liszt #piano #musicaclasica #fans #curiosidadesdeguitarra")
