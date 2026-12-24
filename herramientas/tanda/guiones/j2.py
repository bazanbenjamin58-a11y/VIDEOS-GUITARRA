v(440,"El artista revelación de setenta y dos años","oro","bossa",
 "¡Ganó el premio al mejor artista nuevo… a los setenta y dos años! Ibrahim Ferrer cantaba en Cuba desde chico, pero ya se había retirado, y lustraba zapatos. Un día lo buscaron para grabar con Buena Vista Social Club. ¡Y el mundo lo descubrió! ¿Todavía creés que es tarde?",
 ["ARTISTA NUEVO","¡A LOS SETENTA","Y DOS AÑOS!"],"Ibrahim","nuevo","¡A LOS 72!",
 [(None,98),("lustraba",100),("mundo",91)],[(None,"señala"),("nuevo","susto"),("Ibrahim","explica"),("lustraba","explica"),("mundo","festeja"),("Todavia","señala")],
 [("Ibrahim","lustraba","IBRAHIM FERRER,","CANTANTE CUBANO"),("lustraba","mundo","LUSTRABA ZAPATOS","Y LO LLAMARON"),("mundo","Todavia","LATIN GRAMMY 2000:","ARTISTA NUEVO")],
 ("Todavia","¿Todavía creés","que es tarde?"),"izq","circulo","luces","""
    c = t % 5
    a = t < TT["x"] - 0.1 if TT else c < 2.4
    P.tit(tp, w, "ANTES" if a else "¡DESPUÉS!", AC)
    B, piel = (24, 18, 14), (112, 74, 50)
    if a:
        tp.rect(34, 82, 446, 360, fill=(250, 214, 150))
        for x, col in ((34, (90, 180, 190)), (171, (240, 150, 110)), (308, (240, 200, 90))):
            tp.rect(x, 90, x + 138, 300, fill=col, outline=B, w=3)
            tp.rect(x + 42, 170, x + 96, 300, fill=P.lerp3(col, B, 0.45), outline=B, w=3, r=20)
            for d in (30, 84):
                tp.rect(x + d, 106, x + d + 24, 146, fill=(250, 244, 230), outline=B, w=3)
        tp.rect(34, 300, 446, 360, fill=(206, 176, 140))
        x, y = 150, 214
        tp.rect(x - 34, 292, x + 24, 318, fill=(120, 76, 44), outline=B, w=4, r=4)
        tp.line([(x - 6, 286), (x + 44, 296), (x + 40, 340), (x + 62, 342)], 17, B)
        tp.line([(x - 6, 286), (x + 44, 296), (x + 40, 340), (x + 58, 342)], 11, (110, 90, 70))
        tp.rect(x - 28, 226, x + 24, 294, fill=(250, 246, 236), outline=B, w=4, r=12)
        tp.circle(x + 4, 202, 25, fill=piel, outline=B, w=4)
        tp.poly(P.suave([(x - 24, 196), (x - 12, 172), (x + 14, 170), (x + 28, 186), (x + 44, 194), (x + 20, 198)]), fill=(90, 110, 130), outline=B, w=3)
        tp.circle(x + 14, 204, 3, fill=B)
        tp.arc(x + 12, 210, 8, 20, 130, 3, B)
        m = 15 * math.sin(t * 13)
        tp.line([(x + 6, 240), (x + 46, 268), (x + 96 + m, 292)], 14, B)
        tp.line([(x + 6, 240), (x + 46, 268), (x + 96 + m, 292)], 9, piel)
        tp.rect(262, 322, 372, 346, fill=(150, 98, 56), outline=B, w=4, r=4)
        z = P.suave([(262, 312), (268, 286), (300, 284), (316, 298), (352, 300), (362, 314), (360, 322), (264, 322)])
        tp.poly(z, fill=(70, 40, 30), outline=B, w=4)
        tp.line([(284, 294), (300, 292)], 5, (200, 160, 130))
        tp.rect(x + 84 + m, 280, x + 122 + m, 296, fill=(236, 200, 70), outline=B, w=3, r=6)
        if math.cos(t * 13) > 0.4:
            for i in range(4):
                q = i * math.pi / 2 + 0.4
                tp.line([(338 + 5 * math.cos(q), 282 + 5 * math.sin(q)), (338 + 14 * math.cos(q), 282 + 14 * math.sin(q))], 4, WHITE)
    else:
        tp.rect(34, 82, 446, 360, fill=(60, 26, 40))
        P.rayos(tp, 240, 214, 66, 118, 18, (120, 56, 50), t * 0.5, 14)
        tp.rect(34, 330, 446, 360, fill=(130, 74, 44))
        P.monigote(tp, 178, 346, 1.52, (250, 246, 236), pelo=(112, 74, 50), piel=piel, brazos=(20, 128 + 5 * math.sin(t * 5)), boca=0.4 + 0.5 * abs(math.sin(t * 7)), pant=(50, 50, 66))
        x, y = 178, 346 - 116 * 1.52
        tp.poly(P.suave([(x - 32, y - 6), (x - 26, y - 34), (x + 14, y - 40), (x + 32, y - 18), (x + 44, y - 8), (x + 10, y - 10)]), fill=(90, 110, 130), outline=B, w=4)
        tp.line([(x - 14, y + 13), (x + 14, y + 13)], 4, (240, 240, 240))
        g = 5 * math.sin(t * 4)
        x, y = 330, 236 + g
        tp.poly([(x - 26, y + 66), (x + 26, y + 66), (x + 34, y + 88), (x - 34, y + 88)], fill=(90, 56, 36), outline=B, w=4)
        tp.poly([(x - 9, y + 30), (x + 9, y + 30), (x + 16, y + 66), (x - 16, y + 66)], fill=(230, 170, 60), outline=B, w=3)
        tp.poly(P.suave([(x - 12, y + 34), (x - 20, y + 10), (x - 54, y - 34), (x - 40, y - 54), (x - 8, y - 48), (x + 34, y - 60), (x + 58, y - 40), (x + 22, y + 8), (x + 12, y + 34)]), fill=(255, 206, 80), outline=B, w=5)
        tp.ellipse(x - 38, y - 52, x + 44, y - 26, fill=(190, 130, 40), outline=B, w=3)
        tp.text(x, y + 78, "NUEVO", "arialblack", 14, (255, 226, 130))
        for i in range(7):
            u = (t * 0.6 + i / 7) % 1
            q = i * 0.9
            tp.circle(x + (30 + 56 * u) * math.cos(q), y - 20 + (30 + 56 * u) * math.sin(q) * 0.8, 4 * (1 - u) + 1, fill=(255, 236, 160))
""",size=66,sfx="boom",tit="Artista nuevo… ¡a los 72 años! 🎤👏",alts=("Lustraba zapatos y terminó ganando un Grammy","Nunca es tarde: la historia de Ibrahim Ferrer"),
 desc="Ibrahim Ferrer cantaba boleros y son en Cuba, pero se había alejado de la música y lustraba zapatos cuando lo llamaron para grabar con Buena Vista Social Club. En el año 2000 ganó el Latin Grammy a mejor artista nuevo, a los 72.",q="¿Todavía creés que es tarde para empezar?",tags="#ibrahimferrer #buenavistasocialclub #cuba #motivacion #curiosidadesdeguitarra",tt={'x': 'mundo'})

v(441,"El merengue de las avispas de la Biblia","lima","reggae",
 "¡Este merengue cristiano está lleno de avispas, y salieron de la Biblia! En Éxodo, Dios promete mandar avispas delante de su pueblo, para espantar a los enemigos. Juan Luis Guerra la hizo canción en dos mil cuatro… ¡y ganó un Latin Grammy! ¿Ya la bailaste?",
 ["UN MERENGUE","CON AVISPAS","DE LA BIBLIA"],"Exodo","Biblia","¡AVISPAS!",
 [(None,92),("enemigos",94),("Guerra",128)],[(None,"señala"),("Biblia","susto"),("Exodo","explica"),("enemigos","explica"),("Guerra","festeja"),("bailaste","señala")],
 [("Exodo","enemigos","ÉXODO 23:28:","ENVIARÉ AVISPAS"),("enemigos","Guerra","ESPANTABAN A","LOS ENEMIGOS"),("Guerra","bailaste","JUAN LUIS GUERRA,","AÑO 2004")],
 ("bailaste","¿Ya la","bailaste?"),"der","persiana","hojas","""
    P.tit(tp, w, "ZZZ… ¡A CORRER!", AC, m=40)
    B = (30, 34, 16)
    tp.rect(32, 82, 448, 362, fill=(255, 226, 150))
    tp.circle(384, 130, 30, fill=(255, 246, 206))
    tp.poly([(32, 250), (110, 214), (200, 240), (300, 208), (400, 238), (448, 222), (448, 300), (32, 300)], fill=(226, 176, 110))
    tp.rect(32, 290, 448, 362, fill=(214, 156, 92))
    s = t * 170
    for i in range(6):
        x = 32 + (i * 90 - s) % 540 - 60
        if 40 < x < 420:
            tp.line([(x, 352), (x + 22, 352)], 4, (180, 124, 70))
    for i in range(3):
        x = 330 + i * 40 - (i % 2) * 4
        yb = 346 - 7 * abs(math.sin(t * 11 + i))
        p = math.sin(t * 11 + i)
        for d in (-1, 1):
            tp.line([(x, yb - 34), (x + d * 17 * p, yb - 14), (x + d * 17 * p - 9, yb)], 11, B)
            tp.line([(x, yb - 34), (x + d * 17 * p, yb - 14), (x + d * 17 * p - 9, yb)], 6, (150, 96, 70))
        col = ((150, 60, 60), (80, 90, 130), (120, 100, 60))[i]
        tp.poly([(x - 16, yb - 32), (x - 9, yb - 78), (x + 15, yb - 78), (x + 15, yb - 32)], fill=col, outline=B, w=4)
        for d in (-1, 1):
            tp.line([(x + 3, yb - 72), (x + 3 + d * 20, yb - 92 - 5 * p * d)], 9, B)
            tp.line([(x + 3, yb - 72), (x + 3 + d * 20, yb - 92 - 5 * p * d)], 5, (206, 150, 110))
        tp.circle(x + 5, yb - 96, 16, fill=(206, 150, 110), outline=B, w=4)
        tp.poly([(x - 13, yb - 98), (x - 8, yb - 118), (x + 18, yb - 118), (x + 23, yb - 98)], fill=(176, 180, 190), outline=B, w=3)
        tp.circle(x - 3, yb - 94, 3, fill=B)
        tp.circle(x + 7, yb - 94, 3, fill=B)
        tp.ellipse(x - 2, yb - 89, x + 7, yb - 82, fill=(150, 40, 40))
        tp.circle(x + 26, yb - 112 - 6 * abs(p), 4, fill=(120, 200, 240))
    for j, (cx, cy, e) in enumerate(((118, 160, 1.15), (204, 128, 0.9), (212, 206, 1.0), (108, 250, 0.85), (270, 166, 0.7), (160, 292, 0.62))):
        x, y = cx + 12 * math.sin(t * 5 + j * 1.7), cy + 9 * math.sin(t * 7 + j * 2.3)
        f = P.giro(x, y, e, 6 * math.sin(t * 6 + j))
        a = 1 if int(t * 24 + j) % 2 else 0.55
        for d in (-1, 1):
            tp.poly(P.suave([f(-4, -10), f(-22 + d * 12, -46 * a), f(-2 + d * 14, -52 * a), f(8, -12)]), fill=(236, 246, 255), outline=(120, 140, 160), w=2)
        tp.poly([f(-44, 2), f(-60, 6), f(-44, 9)], fill=B)
        tp.poly(P.suave([f(-46, 4), f(-30, -13), f(0, -15), f(16, 0), f(0, 15), f(-30, 17)]), fill=(255, 200, 30), outline=B, w=3)
        for d in (-34, -21, -8):
            tp.line([f(d, -13), f(d - 1, 15)], 6 * e, B)
        tp.circle(*f(20, -1), 13 * e, fill=(255, 200, 30), outline=B, w=3)
        tp.circle(*f(24, -4), 3.4 * e, fill=B)
        tp.line([f(17, -9), f(27, -10)], 3 * e, B)
        for d in (0, 8):
            tp.line([f(20 + d, -12), f(26 + d, -24)], 2.4 * e, B)
        tp.arc(*f(23, 3), 5 * e, 10, 150, 2.4 * e, B)
""",size=66,sfx="boom",tit="El merengue de las avispas salió de la Biblia 🐝🎶",alts=("Éxodo 23:28 hecho merengue","Las avispas que ganaron un Grammy"),
 desc="En Éxodo 23:28, Dios le dice a su pueblo que va a mandar avispas delante de ellos para echar a sus enemigos. Juan Luis Guerra tomó esa imagen para Las avispas, un merengue cristiano de 2004 que ganó el Latin Grammy a mejor canción tropical.",q="¿Ya la bailaste?",tags="#juanluisguerra #merengue #musicacristiana #biblia #curiosidadesdeguitarra")

v(442,"El recital mudo de la Antártida","azul","rock",
 "¡Metallica tocó en una base argentina, y afuera no se escuchaba nada! Fue en la Antártida, en la Base Carlini, en dos mil trece. Tocaron dentro de una cúpula, sin amplificadores, y las ciento veinte personas usaban auriculares… ¡para no molestar a la fauna! ¿Vos dónde tocarías?",
 ["METALLICA TOCÓ","EN SILENCIO EN","LA ANTÁRTIDA"],"Antartida","nada","¡SILENCIO!",
 [(None,101),("cupula",135),("auriculares",163)],[(None,"señala"),("nada","susto"),("Antartida","explica"),("cupula","explica"),("auriculares","festeja"),("Vos","señala")],
 [("Antartida","cupula","BASE CARLINI,","DICIEMBRE DE 2013"),("cupula","personas","SIN AMPLIFICADORES,","EN UNA CÚPULA"),("personas","Vos","TODOS CON","AURICULARES")],
 ("Vos","¿Vos dónde","tocarías?"),"izq","fundido","notas","""
    P.tit(tp, w, "SHOW SIN RUIDO", AC, m=41)
    B = (24, 34, 60)
    tp.rect(28, 80, 452, 362, fill=(160, 206, 240))
    tp.poly([(28, 236), (86, 150), (130, 200), (190, 128), (250, 206), (330, 140), (392, 204), (452, 158), (452, 280), (28, 280)], fill=(120, 160, 206))
    for x, y in ((86, 150), (190, 128), (330, 140)):
        tp.poly([(x, y), (x - 22, y + 32), (x - 6, y + 24), (x + 6, y + 36), (x + 22, y + 28)], fill=WHITE)
    tp.rect(28, 268, 452, 362, fill=(240, 248, 255))
    cx, cy, R = 262, 326, 142
    D = [(cx + R * math.cos(math.radians(a)), cy + R * 1.06 * math.sin(math.radians(a))) for a in range(180, 361, 6)]
    tp.poly(D, fill=(44, 40, 84), outline=B, w=6)
    P.rayos(tp, cx, cy - 40, 30, 74, 12, (90, 70, 160), t * 0.7, 10)
    tp.line([(cx - R, cy), (cx + R, cy)], 7, B)
    for a in range(200, 341, 20):
        x, y = cx + R * math.cos(math.radians(a)), cy + R * 1.06 * math.sin(math.radians(a))
        tp.circle(x, y, 5, fill=(255, 226, 130))
    for i, (x, col, an) in enumerate(((cx - 74, (30, 30, 38), -62), (cx - 10, (30, 30, 38), 62), (cx + 52, (30, 30, 38), -60))):
        b = 4 * abs(math.sin(t * 9 + i))
        P.monigote(tp, x, 306 - b, 0.86, col, pelo=((120, 70, 40), (40, 30, 28), (30, 26, 30))[i], brazos=(62, 80), pant=(50, 54, 74), boca=0.7 * abs(math.sin(t * 7 + i)))
        guitar(tp, x + 4, 306 - b - 52, 0.17, an if an > 0 else 62, ("electrica", "crema", "electrica")[i])
    tp.rect(cx + 82, 262, cx + 124, 300, fill=(220, 60, 60), outline=B, w=4, r=8)
    tp.ellipse(cx + 82, 254, cx + 124, 270, fill=(250, 246, 240), outline=B, w=3)
    for i in range(7):
        x = cx - 111 + i * 37
        y = 344 - 3 * abs(math.sin(t * 6 + i))
        tp.rect(x - 14, y + 8, x + 14, 362, fill=((236, 90, 60), (250, 160, 40))[i % 2], outline=B, w=3, r=8)
        tp.circle(x, y, 13, fill=((240, 194, 156), (200, 150, 112), (120, 80, 56))[i % 3], outline=B, w=3)
        tp.arc(x, y - 1, 16, 190, 350, 5, B)
        for d in (-1, 1):
            tp.circle(x + d * 14, y + 1, 5.5, fill=(60, 200, 230), outline=B, w=2)
    for i, (x, e) in enumerate(((62, 1.0), (98, 0.76), (430, 0.86))):
        y = 356
        m = 3 * math.sin(t * 2.4 + i)
        tp.ellipse(x - 17 * e, y - 56 * e, x + 17 * e, y, fill=(34, 38, 56), outline=B, w=2)
        tp.ellipse(x - 11 * e, y - 40 * e, x + 11 * e, y - 3, fill=WHITE)
        tp.circle(x + m * 0.4, y - 56 * e, 13 * e, fill=(34, 38, 56))
        for d in (-1, 1):
            tp.ellipse(x + m * 0.4 + d * 5 * e - 4 * e, y - 61 * e, x + m * 0.4 + d * 5 * e + 4 * e, y - 53 * e, fill=WHITE)
            tp.circle(x + m * 0.6 + d * 5 * e, y - 57 * e, 1.8 * e, fill=B)
            tp.ellipse(x + d * 8 * e - 7 * e, y - 5, x + d * 8 * e + 7 * e, y + 2, fill=(255, 160, 40))
        tp.poly([(x + m * 0.4 - 4 * e, y - 52 * e), (x + m * 0.4 + 4 * e, y - 52 * e), (x + m * 0.4, y - 45 * e)], fill=(255, 160, 40))
    tp.rect(40, 92, 128, 128, fill=WHITE, outline=B, w=3, r=12)
    tp.poly([(66, 126), (84, 126), (66, 142)], fill=WHITE)
    tp.text(84, 111, "¿TOCAN?", "arialblack", 14, B)
    for i in range(14):
        u = (t * 0.22 + i * 0.173) % 1
        tp.circle(36 + (i * 61) % 408 + 8 * math.sin(u * 8 + i), 88 + 170 * u, 2.6, fill=WHITE)
""",size=66,sfx="boom",tit="Metallica tocó en silencio en la Antártida 🐧🤘",alts=("El recital que solo se oía con auriculares","Metallica en una base argentina"),
 desc="El 8 de diciembre de 2013, Metallica tocó en la Base Carlini, una base argentina en la Antártida, para unas 120 personas, dentro de una cúpula, sin amplificadores y con auriculares, para cuidar el ambiente. Fue la primera banda en tocar en los siete continentes.",q="¿En qué lugar raro tocarías vos?",tags="#metallica #antartida #argentina #rock #curiosidadesdeguitarra")

v(443,"El grito del chamamé tiene nombre","verde","milonga",
 "¡Ese grito del chamamé no es un grito cualquiera! Se llama sapucay, viene del guaraní, y puede ser de alegría, de tristeza o de coraje. En dos mil veinte, la Unesco declaró al chamamé Patrimonio Cultural de la Humanidad. ¡Con acordeón, guitarra y grito! ¿Te sale el sapucay?",
 ["ESTE GRITO ES","PATRIMONIO DE","LA HUMANIDAD"],"sapucay","grito","¡SAPUCAY!",
 [(None,133),("Unesco",142),("acordeon",143)],[(None,"señala"),("grito","festeja"),("sapucay","explica"),("Unesco","explica"),("acordeon","festeja"),("Te sale","señala")],
 [("sapucay","Unesco","VIENE DEL","GUARANÍ"),("Unesco","acordeon","PATRIMONIO DE LA","HUMANIDAD, 2020"),("acordeon","Te sale","ACORDEÓN, GUITARRA","Y SAPUCAY")],
 ("Te sale","¿Te sale","el sapucay?"),"der","barrido","hojas","""
    P.tit(tp, w, "¡PIIIU… JU JUUU!", AC, m=40)
    B = (30, 44, 30)
    tp.rect(28, 80, 452, 362, fill=(255, 206, 140))
    tp.circle(352, 214, 56, fill=(255, 240, 190))
    for i in range(6):
        x = 58 + i * 71
        h = 44 + (i * 17) % 30
        tp.line([(x, 262), (x + 4, 262 - h)], 7, (90, 110, 60))
        for a in range(200, 345, 28):
            q = math.radians(a)
            tp.line([(x + 4, 262 - h), (x + 4 + 24 * math.cos(q), 262 - h + 20 * math.sin(q) + 3)], 6, (100, 140, 70))
    tp.rect(28, 258, 452, 300, fill=(120, 180, 190))
    for i in range(6):
        x = 40 + (i * 76 + t * 14) % 400
        tp.line([(x, 270 + (i % 3) * 9), (min(450, x + 28), 270 + (i % 3) * 9)], 3, (200, 230, 226))
    tp.rect(28, 294, 452, 362, fill=(140, 180, 90))
    b = 5 * abs(math.sin(t * 5))
    x = 118
    P.monigote(tp, x, 356 - b * 0.4, 1.12, (200, 60, 50), pelo=(40, 30, 28), brazos=(26, 26), pant=(110, 90, 70))
    y = 356 - b * 0.4 - 116 * 1.12
    tp.poly([(x - 42, y - 10), (x + 42, y - 10), (x + 32, y - 21), (x - 32, y - 21)], fill=(70, 50, 40), outline=B, w=3)
    tp.poly([(x - 20, y - 18), (x - 14, y - 40), (x + 14, y - 40), (x + 20, y - 18)], fill=(70, 50, 40), outline=B, w=3)
    k = 1 + 0.32 * math.sin(t * 5)
    x0, x1 = x - 26 - 14 * k, x + 26 + 14 * k
    y0 = y + 34
    n = 9
    pts = [(x0 + (x1 - x0) * i / n, y0 + (0 if i % 2 else 6)) for i in range(n + 1)]
    tp.poly(pts + [(px, 2 * y0 + 56 - py) for px, py in pts[::-1]], fill=(230, 60, 60), outline=B, w=3)
    for i in range(1, n):
        px = x0 + (x1 - x0) * i / n
        tp.line([(px, y0 + 4), (px, y0 + 52)], 3, (150, 30, 40))
    for d, xx in ((-1, x0), (1, x1)):
        tp.rect(xx - 11, y0 - 6, xx + 11, y0 + 62, fill=(250, 246, 236), outline=B, w=4, r=5)
        for i in range(5):
            tp.circle(xx, y0 + 5 + i * 12, 3.4, fill=B)
        tp.circle(xx + d * 6, y0 + 28, 9, fill=(240, 194, 156), outline=B, w=3)
    x = 336
    g = (t * 0.55) % 1
    a = 1 if g < 0.62 else 0
    y = 356 - (13 * math.sin(math.pi * g / 0.62) if a else 0)
    P.monigote(tp, x, y, 1.22, (40, 110, 80), pelo=(40, 30, 28), brazos=(150, 26) if a else (60, 26), boca=1 if a else 0, pant=(110, 90, 70))
    yh = y - 116 * 1.22
    hx, hy = (x - 60, yh - 34) if a else (x - 2, yh - 14)
    if a:
        f = P.giro(hx, hy, 1, -24 + 12 * math.sin(t * 9))
        tp.poly([f(-40, 4), f(40, 4), f(30, -8), f(-30, -8)], fill=(90, 64, 44), outline=B, w=3)
        tp.poly([f(-19, -6), f(-13, -28), f(13, -28), f(19, -6)], fill=(90, 64, 44), outline=B, w=3)
        for j in range(3):
            u = (g / 0.62 + j / 3) % 1
            tp.arc(x + 10, yh + 8, 28 + 56 * u, -58, 8, 6 * (1 - u) + 2, P.lerp3((210, 50, 40), (255, 206, 140), u))
        tp.text(402, 112, "¡IUJUUU!", "arialblack", 17, (200, 40, 40))
    else:
        tp.poly([(x - 44, yh - 10), (x + 44, yh - 10), (x + 34, yh - 22), (x - 34, yh - 22)], fill=(90, 64, 44), outline=B, w=3)
        tp.poly([(x - 21, yh - 19), (x - 14, yh - 42), (x + 14, yh - 42), (x + 21, yh - 19)], fill=(90, 64, 44), outline=B, w=3)
    P.notas(tp, t, 160, 250, 236, 100, 4, (30, 120, 60), 0.7)
""",size=66,sfx="magia",tit="Este grito es Patrimonio de la Humanidad 🗣️🪗",alts=("Qué significa el sapucay","El chamamé, con grito y todo"),
 desc="El sapukái o sapucay es el grito del chamamé: en guaraní, un grito que puede expresar alegría, tristeza, dolor o valentía. En diciembre de 2020, la Unesco declaró al chamamé Patrimonio Cultural Inmaterial de la Humanidad.",q="¿Te sale el sapucay?",tags="#chamame #sapucay #corrientes #folklore #curiosidadesdeguitarra")

v(444,"Los tambores que hablan entre sí","naranja","milonga",
 "¡En Montevideo hay barrios que se reconocen por el tambor! El candombe usa tres: el chico, que no para nunca; el repique, que improvisa; y el piano, el más grave, que sostiene todo. Lo crearon los africanos esclavizados, y cada barrio guarda su toque. ¿Cuál tocarías vos?",
 ["TRES TAMBORES","QUE HABLAN","ENTRE SÍ"],"candombe","barrios","¡CANDOMBE!",
 [(None,98),("repique",144),("africanos",115)],[(None,"señala"),("barrios","festeja"),("candombe","explica"),("repique","explica"),("africanos","explica"),("Cual","señala")],
 [("candombe","repique","CHICO: EL PULSO,","NO PARA NUNCA"),("repique","africanos","REPIQUE: IMPROVISA.","PIANO: SOSTIENE"),("africanos","Cual","CADA BARRIO GUARDA","SU PROPIO TOQUE")],
 ("Cual","¿Cuál tocarías","vos?"),"izq","persiana","luces","""
    P.tit(tp, w, "CHICO, REPIQUE Y PIANO", AC, m=34)
    B = (52, 30, 22)
    tp.rect(28, 80, 452, 362, fill=(255, 190, 140))
    for i, (x, h, col) in enumerate(((28, 150, (110, 170, 200)), (118, 176, (240, 214, 120)), (206, 140, (220, 120, 110)), (292, 170, (130, 190, 140)), (378, 150, (190, 150, 210)))):
        x1 = min(452, x + 90)
        tp.rect(x, 300 - h, x1, 306, fill=col, outline=B, w=3)
        for a in (16, 52):
            if x + a + 22 < 452:
                tp.rect(x + a, 312 - h, x + a + 22, 346 - h, fill=(255, 236, 160) if (i + a) % 3 else (90, 80, 100), outline=B, w=3)
        tp.line([(x + 8, 354 - h), (x1 - 8, 354 - h)], 4, B)
    tp.rect(28, 304, 452, 362, fill=(150, 130, 130))
    for i in range(12):
        tp.line([(34 + i * 37, 332), (52 + i * 37, 332)], 3, (128, 108, 110))
    bpm = t * 3.6
    pat = ((0, 1, 1, 1), (1, 0, 1, 1), (1, 0, 0, 1))
    for k, (x, r, y0, y1, nom, col) in enumerate(((104, 31, 236, 340, "CHICO", (236, 90, 50)), (236, 40, 226, 344, "REPIQUE", (250, 196, 60)), (378, 53, 214, 348, "PIANO", (60, 130, 200)))):
        s = int(bpm) % 4
        f = bpm % 1
        on = pat[k][s]
        e = max(0, 1 - f * 2.2) if on else 0
        piel, ro = ((120, 80, 56), (206, 150, 110), (150, 100, 72))[k], ((250, 246, 236), (90, 170, 110), (230, 90, 110))[k]
        tp.rect(x - 24, y0 - 56, x + 24, y0 + 34, fill=ro, outline=B, w=4, r=12)
        yc = y0 - 76 + 2 * math.sin(t * 7 + k)
        tp.circle(x, yc, 20, fill=piel, outline=B, w=4)
        tp.poly([(x - 21, yc - 3), (x - 16, yc - 20), (x + 16, yc - 20), (x + 21, yc - 3)], fill=(250, 246, 236) if k == 1 else (70, 60, 90), outline=B, w=3)
        for d in (-7, 7):
            tp.circle(x + d, yc + 3, 2.6, fill=B)
        tp.arc(x, yc + 8, 6, 15, 165, 3, B)
        tp.poly([(x - r * 0.72, y0)] + P.suave([(x - r * 0.72, y0), (x - r, (y0 + y1) / 2 - 8), (x - r * 0.56, y1)])[:16] + [(x - r * 0.56, y1), (x + r * 0.56, y1)] + P.suave([(x + r * 0.56, y1), (x + r, (y0 + y1) / 2 - 8), (x + r * 0.72, y0)])[:16] + [(x + r * 0.72, y0)], fill=col, outline=B, w=4)
        for a in (0.28, 0.72):
            yy = y0 + (y1 - y0) * a
            tp.line([(x - r * 0.86, yy), (x + r * 0.86, yy)], 5, (90, 60, 44))
        tp.ellipse(x - r * 0.8, y0 - 11, x + r * 0.8, y0 + 11, fill=P.lerp3((250, 238, 214), WHITE, e), outline=B, w=4)
        hy = y0 - 6 - 36 * (min(1, f * 1.6) if on else 1)
        q = (x - r * 0.3 - 22, hy - 24)
        tp.line([(x - r * 0.3, hy), q], 8, B)
        tp.line([(x - r * 0.3, hy), q], 4, (222, 176, 110))
        for g, cc in ((14, B), (9, piel)):
            tp.line([(x - 18, y0 - 42), ((x - 18 + q[0]) / 2 - 8, (y0 - 42 + q[1]) / 2 + 12), q], g, cc)
        tp.circle(*q, 8, fill=piel, outline=B, w=3)
        m = pat[(k + 1) % 3][(s + 2) % 4]
        my = y0 - 8 - 26 * (min(1, f * 1.6) if m else 1)
        for g, cc in ((14, B), (9, piel)):
            tp.line([(x + 18, y0 - 42), (x + r * 0.36 + 26, (y0 - 42 + my) / 2 + 4), (x + r * 0.36 + 4, my)], g, cc)
        tp.ellipse(x + r * 0.36 - 13, my - 6, x + r * 0.36 + 11, my + 7, fill=piel, outline=B, w=3)
        if e > 0.1:
            for d in (1, 2):
                tp.arc(x, y0, r * 0.8 + 12 * d * (1 + f), 200, 340, 4, P.lerp3((255, 190, 140), (200, 50, 30), e))
        tp.rect(x - 46, 338 - 14, x + 46, 354 - 4, fill=WHITE, outline=B, w=3, r=7)
        tp.text(x, 337, nom, "arialblack", 16, B)
""",size=66,sfx="boom",tit="Tres tambores que hablan entre sí 🥁🇺🇾",alts=("El barrio que se reconoce por su tambor","Chico, repique y piano: así funciona el candombe"),
 desc="El candombe nació entre los africanos esclavizados en Montevideo y se toca con tres tambores: chico, repique y piano. Los barrios Sur, Palermo y Cordón tienen cada uno su toque. La Unesco lo declaró Patrimonio de la Humanidad en 2009.",q="¿Cuál tocarías vos?",tags="#candombe #uruguay #montevideo #tambores #curiosidadesdeguitarra")

v(445,"La argentina que llevó la guitarra a Moscú","lacre","vals",
 "¡Una argentina hizo sonar la guitarra en la Unión Soviética! María Luisa Anido nació en Morón, y empezó a tocar de chica. A los dieciocho ya hacía dúo con Miguel Llobet, un maestro español. En una época con casi todos guitarristas hombres, ¡ella recorrió el mundo! ¿La conocías?",
 ["LA ARGENTINA QUE","CONQUISTÓ MOSCÚ","CON SU GUITARRA"],"Moron","Union","¡EN MOSCÚ!",
 [(None,101),("Llobet",91),("epoca",97)],[(None,"señala"),("Union","susto"),("Moron","explica"),("Llobet","explica"),("epoca","festeja"),("La conocias","señala")],
 [("Moron","Llobet","MARÍA LUISA ANIDO,","NACIDA EN 1907"),("Llobet","epoca","A LOS 18, DÚO CON","MIGUEL LLOBET"),("epoca","La conocias","CONCIERTOS POR","TODO EL MUNDO")],
 ("La conocias","¿La","conocías?"),"der","fundido","notas","""
    P.tit(tp, w, "DE MORÓN A MOSCÚ", AC, m=36)
    B = (58, 32, 18)
    tp.rect(40, 82, 440, 254, fill=(160, 200, 226))
    for i in range(12):
        u = (t * 0.2 + i * 0.149) % 1
        tp.circle(50 + (i * 73) % 384 + 7 * math.sin(u * 8 + i), 88 + 160 * u, 3, fill=WHITE)
    def cup(x, y, s, c1, c2):
        tp.rect(x - 15 * s, y, x + 15 * s, 254, fill=(236, 206, 160), outline=B, w=3)
        tp.rect(x - 6 * s, y + 22 * s, x + 6 * s, y + 44 * s, fill=(110, 70, 50), outline=B, w=2, r=5)
        P_ = P.suave([(x - 13 * s, y), (x - 25 * s, y - 20 * s), (x - 12 * s, y - 42 * s), (x, y - 62 * s), (x + 12 * s, y - 42 * s), (x + 25 * s, y - 20 * s), (x + 13 * s, y)], 5)
        tp.poly(P_, fill=c1, outline=B, w=3)
        for d in (-12, 0, 12):
            tp.line([(x + d * s, y - 4), (x + d * 1.3 * s, y - 24 * s), (x + d * 0.5 * s, y - 42 * s)], 4 * s, c2)
        tp.line([(x, y - 60 * s), (x, y - 76 * s)], 4, (230, 180, 60))
        tp.circle(x, y - 78 * s, 4 * s, fill=(230, 180, 60))
    for d in ((292, 206, 0.76, (60, 150, 110), (240, 220, 120)), (412, 206, 0.76, (210, 110, 40), (90, 60, 140)), (322, 190, 0.94, (70, 120, 200), WHITE), (384, 190, 0.94, (200, 50, 60), WHITE), (353, 188, 1.12, (230, 170, 60), (180, 60, 40))):
        cup(*d)
    tp.rect(40, 250, 440, 356, fill=(240, 246, 250), outline=None)
    tp.poly(P.suave([(40, 262), (130, 250), (250, 262), (360, 252), (440, 262)])[:33] + [(440, 356), (40, 356)], fill=(250, 252, 255))
    x, y = 142, 200 + 1.5 * math.sin(t * 3)
    tp.rect(x - 34, 306, x + 40, 326, fill=(130, 82, 46), outline=B, w=4, r=4)
    for d in (-28, 34):
        tp.line([(x + d, 326), (x + d, 352)], 6, B)
    tp.poly(P.suave([(x - 26, 250), (x - 34, 300), (x - 30, 344), (x + 52, 344), (x + 50, 300), (x + 24, 250)], 5), fill=(120, 40, 70), outline=B, w=4)
    tp.rect(x - 24, 226, x + 24, 286, fill=(120, 40, 70), outline=B, w=4, r=12)
    tp.poly(P.suave([(x - 27, y + 6), (x - 28, y - 22), (x, y - 36), (x + 28, y - 22), (x + 27, y + 6), (x, y + 16)]), fill=(70, 44, 32), outline=B, w=3)
    tp.circle(x, y, 21, fill=(240, 204, 172), outline=B, w=3)
    tp.poly([(x - 21, y - 4), (x - 14, y - 20), (x + 6, y - 22), (x + 21, y - 6), (x + 2, y - 10)], fill=(70, 44, 32))
    for d in (-7, 8):
        tp.arc(x + d, y + 2, 4, 200, 340, 3, B)
    tp.arc(x, y + 7, 6, 20, 160, 3, (190, 50, 70))
    guitar(tp, x + 6, 286, 0.36, 64, "criolla")
    m = 6 * math.sin(t * 9)
    tp.line([(x - 18, 238), (x - 34, 266), (x + 4, 280 + m)], 13, B)
    tp.line([(x - 18, 238), (x - 34, 266), (x + 4, 280 + m)], 8, (120, 40, 70))
    tp.circle(x + 6, 280 + m, 8, fill=(240, 204, 172), outline=B, w=3)
    tp.line([(x + 20, 238), (x + 58, 262), (x + 96, 246)], 13, B)
    tp.line([(x + 20, 238), (x + 58, 262), (x + 96, 246)], 8, (120, 40, 70))
    tp.circle(x + 98 + m * 0.6, 245, 8, fill=(240, 204, 172), outline=B, w=3)
    P.notas(tp, t, 182, 270, 220, 104, 4, AC, 0.8)
    tp.rect(262, 300, 432, 344, fill=(255, 248, 226), outline=B, w=4, r=8)
    tp.text(347, 322, "1907 – 1996", "arialblack", 23, B)
""",size=62,sfx="magia",tit="La argentina que llevó la guitarra hasta Moscú 🎸❄️",alts=("María Luisa Anido, la gran dama de la guitarra","De Morón al mundo con una guitarra criolla"),
 desc="María Luisa Anido nació en Morón, Buenos Aires, en 1907. Desde 1925 hizo dúo con Miguel Llobet, dio conciertos y clases en la Unión Soviética y enseñó en Cuba. Murió en Tarragona, España, en 1996.",q="¿La conocías?",tags="#marialuisaanido #guitarraclasica #mujeresenlamusica #argentina #curiosidadesdeguitarra")

v(446,"La Macarena en realidad era Diana","rojo","pop",
 "¡La Macarena en realidad se llamaba Diana! Los del Río, un dúo español, estaban en una fiesta en Caracas. Vieron bailar a Diana Patricia Cubillán, y uno le improvisó un piropo. Después le cambiaron el nombre… ¡y fue catorce semanas número uno! ¿Te acordás los pasos?",
 ["LA MACARENA NO","SE LLAMABA","MACARENA"],"Caracas","Diana","¡ERA DIANA!",
 [(None,144),("improviso",156),("catorce",103)],[(None,"señala"),("Diana","susto"),("Caracas","explica"),("improviso","explica"),("catorce","festeja"),("Te acordas","señala")],
 [("Caracas","improviso","UNA FIESTA EN","CARACAS, 1992"),("improviso","catorce","LE IMPROVISARON","EL ESTRIBILLO"),("catorce","Te acordas","14 SEMANAS","NÚMERO UNO")],
 ("Te acordas","¿Te acordás","los pasos?"),"izq","circulo","luces","""
    P.tit(tp, w, "¡EEEH… DIANA!", AC)
    B = (56, 22, 28)
    tp.rect(44, 82, 450, 362, fill=(255, 214, 190))
    n = int(t * 2.2)
    for r in range(3):
        for i in range(8):
            c = ((250, 120, 90), (255, 190, 70), (240, 90, 130), (120, 200, 190))[(i + r * 3 + n) % 4]
            tp.poly([(44 + i * 50.75, 300 + r * 21), (44 + (i + 1) * 50.75, 300 + r * 21), (44 + (i + 1) * 50.75, 321 + r * 21), (44 + i * 50.75, 321 + r * 21)], fill=c, outline=(255, 236, 220), w=2)
    tp.line([(247, 82), (247, 98)], 3, B)
    tp.circle(247, 118, 21, fill=(206, 214, 232), outline=B, w=3)
    for a in range(3):
        tp.line([(228, 110 + a * 9), (266, 110 + a * 9)], 2, (150, 160, 190))
        tp.line([(238 + a * 9, 99), (238 + a * 9, 138)], 2, (150, 160, 190))
    P.rayos(tp, 247, 118, 27, 40, 10, (255, 250, 230), t * 2, 5)
    pasos = ((90, 24), (90, 90), (128, 90), (128, 128), (164, 128), (164, 164), (30, 164), (30, 30))
    p = int(t * 2.6) % 8
    for i, (x, col, pl, e) in enumerate(((112, (250, 170, 40), (60, 36, 28), 1.0), (247, (220, 40, 70), (40, 26, 26), 1.22), (382, (90, 120, 210), (170, 100, 40), 1.0))):
        q = pasos[(p + (0 if i == 1 else 0)) % 8]
        b = 4 * abs(math.sin(t * 8.2))
        mv = 5 * math.sin(t * 8.2)
        yb = 354 - b
        P.monigote(tp, x + mv * 0.4, yb, e, col, pelo=pl, brazos=q, boca=0.6 * abs(math.sin(t * 8.2)), pant=(240, 196, 160))
        xx = x + mv * 0.4
        tp.poly(P.suave([(xx - 21 * e, yb - 48 * e), (xx + 21 * e, yb - 48 * e), (xx + (34 + mv) * e, yb - 20 * e), (xx + (12 + mv) * e, yb - 14 * e), (xx - (12 - mv) * e, yb - 18 * e), (xx - (34 - mv) * e, yb - 20 * e)], 5), fill=col, outline=B, w=3)
        yh = yb - 116 * e
        for d in (-1, 1):
            tp.poly(P.suave([(xx + d * 19 * e, yh - 8 * e), (xx + d * 29 * e, yh + 8 * e), (xx + d * 26 * e, yh + 27 * e), (xx + d * 17 * e, yh + 14 * e)]), fill=pl, outline=B, w=2)
        if i == 1:
            tp.circle(xx + 18 * e, yh - 16 * e, 9 * e, fill=(255, 206, 70), outline=B, w=2)
    P.notas(tp, t, 160, 210, 190, 100, 2, AC, 0.7)
    P.notas(tp, t + 0.4, 300, 344, 190, 100, 2, AC, 0.7)
""",size=66,sfx="boom",tit="La Macarena no se llamaba Macarena 💃🎶",alts=("Se llamaba Diana y vivía en Caracas","El piropo que fue 14 semanas número uno"),
 desc="En 1992, Los del Río improvisaron unos versos para la bailaora Diana Patricia Cubillán en una fiesta en Caracas. Después la canción pasó a llamarse Macarena y, en 1996, el remix de Bayside Boys estuvo 14 semanas en el número 1 en Estados Unidos.",q="¿Te acordás los pasos?",tags="#macarena #losdelrio #90s #musica #curiosidadesdeguitarra")

v(447,"La cuerda que dirige una pelea","lima","reggae",
 "¡Un instrumento de una sola cuerda manda en esta pelea! El berimbau es un arco con un alambre, a veces sacado de un neumático viejo, y una calabaza que hace de caja. En la capoeira, si toca lento, juegan lento. ¡Si acelera, a volar! ¿Te animás con una cuerda?",
 ["UNA SOLA CUERDA","MANDA EN","ESTA PELEA"],"berimbau","cuerda","¡UNA CUERDA!",
 [(None,92),("calabaza",85),("capoeira",98)],[(None,"señala"),("cuerda","susto"),("berimbau","explica"),("calabaza","explica"),("acelera","festeja"),("Te animas","señala")],
 [("berimbau","calabaza","UN ARCO CON ALAMBRE","DE NEUMÁTICO"),("calabaza","capoeira","LA CALABAZA HACE","DE CAJA"),("capoeira","Te animas","EL BERIMBAU MARCA","LA VELOCIDAD")],
 ("Te animas","¿Te animás con","una cuerda?"),"der","barrido","hojas","""
    lento = P.paso(t, TT, "x") < 0.5
    P.tit(tp, w, "TOCA LENTO…" if lento else "¡TOCA RÁPIDO!", AC)
    B = (28, 32, 16)
    tp.rect(32, 82, 448, 362, fill=(255, 224, 150))
    tp.poly([(32, 270)] + [(32 + i * 20.8, 238 + 5 * math.sin(i * 0.9 + t * 2)) for i in range(21)] + [(448, 270)], fill=(70, 180, 200))
    tp.rect(32, 262, 448, 362, fill=(240, 196, 120))
    tp.ellipse(196, 318, 444, 358, fill=(226, 176, 98))
    v_ = 5 if lento else 17
    g = math.sin(t * v_)
    f = P.giro(112, 226, 1, 9)
    arco = [f(34 - 34 * math.cos(math.radians(a)) - 34, a * 1.42) for a in range(-84, 85, 7)]
    arco = [f(-46 * math.cos(math.radians(a * 1.03)) + 8, a * 1.5) for a in range(-84, 85, 7)]
    m = 4 * g
    tp.line([arco[0], f(12 + m, 0), arco[-1]], 3.4, (120, 130, 140))
    tp.line(arco, 13, B)
    tp.line(arco, 8, (196, 130, 60))
    c = f(-28, 78)
    tp.poly(P.suave([(c[0] - 6, c[1] - 30), (c[0] - 44, c[1] - 16), (c[0] - 46, c[1] + 24), (c[0] - 6, c[1] + 36), (c[0] + 6, c[1] + 4)]), fill=(236, 150, 50), outline=B, w=4)
    tp.ellipse(c[0] - 9, c[1] - 28, c[0] + 11, c[1] + 34, fill=(110, 64, 30), outline=B, w=3)
    hx = 178 - 26 * max(0, g)
    tp.line([(hx, 214), (hx + 58, 176)], 8, B)
    tp.line([(hx, 214), (hx + 58, 176)], 4, (230, 190, 110))
    for j in range(2 if lento else 4):
        u = (t * (0.5 if lento else 1.6) + j / (2 if lento else 4)) % 1
        tp.arc(118, 214, 24 + 60 * u, -50, 14, 5 * (1 - u) + 1.5, P.lerp3((200, 80, 30), (255, 224, 150), u))
    k = t * (1.6 if lento else 5.2)
    for d, x, col, piel in ((1, 262, (250, 250, 250), (110, 72, 50)), (-1, 388, (250, 250, 250), (206, 150, 110))):
        q = math.sin(k + (0 if d > 0 else math.pi))
        if lento or d > 0:
            y = 268 + 8 * abs(q)
            x2 = x + 14 * q
            tp.line([(x2, y + 24), (x2 + d * 26, y + 48), (x2 + d * 18, 346)], 17, B)
            tp.line([(x2, y + 24), (x2 + d * 26, y + 48), (x2 + d * 18, 346)], 11, col)
            tp.line([(x2, y + 24), (x2 - d * 30, y + 46), (x2 - d * (50 + 8 * q), 348)], 17, B)
            tp.line([(x2, y + 24), (x2 - d * 30, y + 46), (x2 - d * (50 + 8 * q), 348)], 11, col)
            tp.line([(x2, y + 22), (x2 + d * 6, y - 22)], 32, B)
            tp.line([(x2, y + 22), (x2 + d * 6, y - 22)], 25, piel)
            tp.line([(x2 + d * 6, y - 16), (x2 + d * 34, y - 4), (x2 + d * 30, y - 32)], 13, B)
            tp.line([(x2 + d * 6, y - 16), (x2 + d * 34, y - 4), (x2 + d * 30, y - 32)], 8, piel)
            tp.line([(x2 + d * 2, y - 14), (x2 - d * 26, y + 4 * q)], 13, B)
            tp.line([(x2 + d * 2, y - 14), (x2 - d * 26, y + 4 * q)], 8, piel)
            tp.circle(x2 + d * 12, y - 44, 17, fill=piel, outline=B, w=4)
            tp.circle(x2 + d * 18, y - 46, 2.8, fill=B)
            tp.poly([(x2 + d * 12 - 17, y - 46), (x2 + d * 12 - 10, y - 60), (x2 + d * 12 + 10, y - 60), (x2 + d * 12 + 17, y - 46)], fill=(40, 28, 26))
        else:
            a = (t * 230) % 360
            z = P.giro(x - 8, 262, 1, a)
            for s in (-1, 1):
                tp.line([z(0, -20), z(s * 26, -46), z(s * 34, -74)], 17, B)
                tp.line([z(0, -20), z(s * 26, -46), z(s * 34, -74)], 11, col)
                tp.line([z(0, 18), z(s * 26, 50)], 13, B)
                tp.line([z(0, 18), z(s * 26, 50)], 8, piel)
            tp.line([z(0, -20), z(0, 22)], 32, B)
            tp.line([z(0, -20), z(0, 22)], 25, piel)
            tp.circle(*z(0, 40), 17, fill=piel, outline=B, w=4)
            tp.arc(x - 8, 262, 88, a, a + 70, 4, (214, 150, 70)) if x + 80 < 440 else None
""",size=64,sfx="boom",tit="Una sola cuerda dirige esta pelea 🎶🥋",alts=("El instrumento que manda en la capoeira","Un arco, un alambre y una calabaza"),
 desc="El berimbau tiene una sola cuerda, un alambre que muchas veces se saca de neumáticos viejos, y una calabaza como caja. En la roda de capoeira, su toque marca el estilo y la velocidad del juego.",q="¿Te animás a tocar con una sola cuerda?",tags="#berimbau #capoeira #brasil #percusion #curiosidadesdeguitarra",tt={'x': 'Si acelera'})
