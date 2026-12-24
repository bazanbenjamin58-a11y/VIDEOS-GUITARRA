v(504,"El cantante que multaba a su banda en vivo","oro","blues",
 "¡Este cantante multaba a su banda en pleno show! James Brown bailaba de espaldas al público, y con la mano abierta les marcaba la multa: cinco dólares. ¿Una nota mal? Cinco. ¿Los zapatos sin lustrar? Otros cinco. ¡Y la gente creía que era un paso de baile! ¿Cuánto deberías vos?",
 ["MULTABA A SU","BANDA EN","PLENO SHOW"],"James","multaba","¡CINCO!",
 [(None,161),("nota mal",91),("gente",104)],[(None,"señala"),("multaba","susto"),("James","explica"),("nota mal","explica"),("gente","festeja"),("deberias","señala")],
 [("James","nota mal","JAMES BROWN,","DE ESPALDAS"),("nota mal","gente","CADA ERROR,","5 DÓLARES"),("gente","deberias","PARECÍA UN","PASO DE BAILE")],
 ("deberias","¿Cuánto","deberías vos?"),"der","barrido","luces","""
    B = (40, 26, 10)
    if TT:
        n = 1 + (t > TT["mal"]) + (t > TT["zap"])
        ult = max(x_ for x_ in (TT["mano"], TT["mal"], TT["zap"], -9) if x_ <= t) if t >= TT["mano"] else -9
        n = 0 if t < TT["mano"] else n
    else:
        n = int(t / 1.4) % 4
        ult = t - (t % 1.4)
    P.tit(tp, w, "MULTA: $ %d" % (5 * n), AC, m=46)
    tp.rect(34, 82, 446, 360, fill=(60, 26, 50))
    for x, a in ((110, 0.10), (240, 0.0), (370, -0.10)):
        q = 0.06 * math.sin(t * 2 + x)
        tp.poly([(x - 12, 82), (x + 12, 82), (x + 70 + 300 * (a + q), 322), (x - 70 + 300 * (a + q), 322)], fill=(96, 44, 74))
    tp.rect(34, 318, 446, 360, fill=(150, 92, 52), outline=B, w=4)
    # la banda, mirando con miedo
    for i, x in enumerate((78, 146)):
        tp.poly([(x - 22, 318), (x - 19, 254), (x + 19, 254), (x + 22, 318)], fill=(50, 90, 170), outline=B, w=4)
        tp.circle(x, 234, 20, fill=(150, 98, 66), outline=B, w=4)
        tp.poly(P.suave([(x - 21, 230), (x - 18, 212), (x, 206), (x + 18, 212), (x + 21, 230), (x + 10, 220), (x - 10, 220)]), fill=(28, 22, 26))
        for d in (-1, 1):
            tp.circle(x + d * 7, 233, 5, fill=WHITE, outline=B, w=2)
            tp.circle(x + d * 7 + 2, 233, 2.2, fill=B)
        u = (t * 1.3 + i * 0.5) % 1
        tp.ellipse(x + 20, 214 + 22 * u, x + 27, 226 + 22 * u, fill=(150, 220, 250), outline=B, w=2)
        g = P.giro(x + (6 if i else 0), 262, 0.62, 12 + 3 * math.sin(t * 6 + i))
        tp.line([g(0, 4), g(64, -8)], 14, B)
        tp.line([g(0, 4), g(64, -8)], 8, (250, 200, 80))
        tp.poly([g(60, -8), g(88, -32), g(92, 14)], fill=(250, 200, 80), outline=B, w=4)
    # James Brown de espaldas, con la capa y la mano que marca
    x, y = 296, 322
    s = math.sin(t * 7)
    tp.line([(x - 12, y - 60), (x - 24 - 8 * s, y - 30), (x - 16 - 18 * s, y - 2)], 17, B)
    tp.line([(x + 12, y - 60), (x + 22 - 8 * s, y - 30), (x + 18 - 18 * s, y - 2)], 17, B)
    tp.line([(x - 12, y - 60), (x - 24 - 8 * s, y - 30), (x - 16 - 18 * s, y - 4)], 11, (210, 40, 50))
    tp.line([(x + 12, y - 60), (x + 22 - 8 * s, y - 30), (x + 18 - 18 * s, y - 4)], 11, (210, 40, 50))
    tp.poly(P.suave([(x - 32, y - 132), (x + 32, y - 132), (x + 40, y - 84), (x + 26, y - 50), (x - 26, y - 50), (x - 40, y - 84)]), fill=(210, 40, 50), outline=B, w=5)
    tp.line([(x, y - 128), (x, y - 54)], 3, (150, 20, 34))
    tp.circle(x, y - 160, 28, fill=(28, 22, 26), outline=B, w=4)
    tp.poly(P.suave([(x - 30, y - 152), (x - 32, y - 182), (x, y - 196), (x + 32, y - 182), (x + 30, y - 152)]), fill=(28, 22, 26))
    e = max(0, 1 - (t - ult) / 0.5)
    mx, my = x + 78, y - 176 - 8 * e
    tp.line([(x + 30, y - 122), (x + 66, y - 128), (mx, my + 34)], 19, B)
    tp.line([(x + 30, y - 122), (x + 66, y - 128), (mx, my + 32)], 12, (210, 40, 50))
    z = 1 + 0.28 * e
    ab = 1 if n else 0
    if ab:
        for k in range(5):
            a = math.radians(-162 + k * 33)
            L = (30 if k in (0, 4) else 40) * z
            tp.line([(mx, my + 8), (mx + L * math.cos(a), my + 8 + L * math.sin(a))], 15 * z, B)
            tp.line([(mx, my + 8), (mx + L * math.cos(a), my + 8 + L * math.sin(a))], 9 * z, (176, 118, 80))
    tp.circle(mx, my + 12, 18 * z, fill=(176, 118, 80), outline=B, w=4)
    if ab:
        tp.circle(mx, my + 12, 14 * z, fill=(176, 118, 80))
    if e > 0:
        P.rayos(tp, mx, my, 52, 66, 12, AC, t, 6)
""",size=70,sfx="buzz",tit="Multaba a su banda en pleno show 💵🎺",alts=("El paso de baile que costaba 5 dólares","James Brown y las multas en vivo"),
 desc="Los músicos de James Brown contaron que, si alguien se equivocaba o no estaba impecable, él les mostraba la mano abierta en medio del show: cinco dólares de multa. El público creía que era parte del baile.",q="¿Cuánto deberías vos?",tags="#jamesbrown #funk #soul #banda #curiosidadesdeguitarra",tt={"mano":"mano abierta","mal":"nota mal","zap":"zapatos"})

v(505,"El bajista que tocaba con un solo dedo","turquesa","pop",
 "¡Este bajista tocaba con un solo dedo! Era James Jamerson, el bajo de Motown. A su índice le decían El Gancho. Está en decenas de éxitos, pero en los discos no ponían su nombre. Y se cuenta que una vez grabó acostado en el piso, ¡y quedó en la historia! ¿Con cuántos dedos tocás vos?",
 ["TOCABA EL BAJO","CON UN SOLO","DEDO"],"Jamerson","solo","¡UNO SOLO!",
 [(None,87),("exitos",83),("acostado",96)],[(None,"señala"),("solo","susto"),("Jamerson","explica"),("exitos","explica"),("quedo","festeja"),("cuantos","señala")],
 [("Jamerson","decenas","JAMES JAMERSON,","EL BAJO DE MOTOWN"),("decenas","acostado","SIN SU NOMBRE","EN LOS DISCOS"),("acostado","cuantos","GRABÓ ACOSTADO","EN EL PISO")],
 ("cuantos","¿Con cuántos","dedos tocás?"),"izq","circulo","notas","""
    ac_ = P.paso(t, TT, "piso", dur=0.5)
    B = (24, 46, 52)
    P.tit(tp, w, "EL GANCHO" if ac_ < 0.5 else "ACOSTADO Y TODO", AC, m=42 if ac_ < 0.5 else 35)
    # cuerdas del bajo de costado a costado
    y0 = 118
    tp.rect(44, 92, 440, 236, fill=(226, 150, 80), outline=B, w=5, r=10)
    tp.rect(44, 92, 176, 236, fill=(96, 62, 44), outline=B, w=4)
    for x in (88, 132):
        tp.rect(x, 94, x + 6, 234, fill=(214, 220, 226))
    tp.rect(300, 100, 338, 230, fill=(50, 50, 58), outline=B, w=4, r=8)
    paso_ = (t * 3.2) % 1
    cu = (2, 2, 1, 2, 3, 2, 1, 0)[int(t * 3.2) % 8]
    for i in range(4):
        y = y0 + i * 31
        g = 9 - i * 1.6 if i != 9 else 5
        if i == cu:
            am = 7 * (1 - paso_)
            pts = [(46 + k * 9.8, y + am * math.sin(math.pi * k / 40) * math.sin(t * 60)) for k in range(41)]
            tp.line(pts, g + 2, B)
            tp.line(pts, g - 1, (250, 236, 190))
        else:
            tp.line([(46, y), (438, y)], g + 2, B)
            tp.line([(46, y), (438, y)], g - 1, (206, 206, 210))
    # el índice, en gancho
    yy = y0 + cu * 31
    d = 16 * smooth(min(1, paso_ * 2.2)) if paso_ < 0.45 else 16 * (1 - smooth((paso_ - 0.45) / 0.55))
    piel = (150, 98, 66)
    ded = [(330, 262), (282, 216 + (yy - 180) * 0.4), (242, yy + 26 - d * 0.2), (232 - d * 0.6, yy - 4 - d)]
    tp.line(ded, 36, B)
    tp.line(ded, 27, piel)
    tp.circle(ded[-1][0], ded[-1][1], 13.5, fill=piel)
    tp.ellipse(ded[-1][0] - 9, ded[-1][1] - 11, ded[-1][0] + 7, ded[-1][1] + 3, fill=(236, 196, 170), outline=B, w=2)
    tp.poly(P.suave([(304, 246), (372, 234), (436, 262), (440, 316), (360, 330), (312, 306)]), fill=piel, outline=B, w=5)
    for i in range(3):
        tp.line([(326 + i * 4, 270 + i * 17), (366 + i * 6, 266 + i * 17)], 5, B)
    # abajo: de pie o acostado
    tp.rect(40, 334, 300, 344, fill=(200, 170, 130), outline=B, w=3)
    if ac_ < 0.5:
        P.monigote(tp, 104, 336, 0.62, (240, 170, 60), pelo=(28, 22, 26), piel=piel, brazos=(40, 40), pant=(60, 60, 84))
        for i in range(3):
            P.disco(tp, 166 + i * 46, 306, 20, (230, 90, 80), t + i, 0.6)
            tp.text(166 + i * 46, 280, "?", "arialblack", 20, AC)
    else:
        x, y = 74, 322
        tp.circle(x, y - 8, 15, fill=piel, outline=B, w=3)
        tp.poly(P.suave([(x - 16, y - 4), (x - 17, y - 18), (x - 4, y - 25), (x + 8, y - 22), (x - 4, y - 16)]), fill=(28, 22, 26))
        tp.rect(x + 14, y - 20, x + 84, y + 10, fill=(240, 170, 60), outline=B, w=4, r=8)
        tp.rect(x + 82, y - 14, x + 156, y + 9, fill=(60, 60, 84), outline=B, w=4, r=6)
        tp.rect(x + 152, y - 24, x + 170, y + 9, fill=(40, 34, 34), outline=B, w=3, r=4)
        h = P.giro(x + 50, y - 30, 0.72, -8)
        tp.line([h(20, 0), h(120, 0)], 12, B)
        tp.line([h(20, 0), h(118, 0)], 6, (150, 100, 60))
        tp.poly(P.suave([h(-40, -20), h(-6, -24), h(26, -14), h(26, 14), h(-6, 24), h(-40, 20)]), fill=(210, 70, 60), outline=B, w=4)
        for i in range(2):
            u = (t * 0.7 + i * 0.5) % 1
            P.nota(tp, 70 + 40 * i + 8 * math.sin(u * 7), 292 - 40 * u, 0.5, AC)
""",size=70,sfx="boom",tit="Tocaba el bajo con un solo dedo 👆🎸",alts=("El Gancho: un dedo y decenas de hits","El bajista más escuchado sin nombre"),
 desc="James Jamerson, bajista de Motown, pulsaba solo con el dedo índice, al que llamaban «The Hook». Recién en 1971 su nombre apareció en un disco grande: What's Going On, de Marvin Gaye.",q="¿Con cuántos dedos tocás vos?",tags="#jamesjamerson #bajo #motown #soul #curiosidadesdeguitarra",tt={"piso":"acostado"})

v(506,"Por qué ABBA se vestía tan raro","violeta","pop",
 "¡ABBA se vestía raro para pagar menos impuestos! En Suecia, la ropa de trabajo se podía descontar, pero solo si no servía para la calle. ¿La solución? Lentejuelas, capas, botas plateadas y hasta gatos gigantes en el vestido. ¡Nadie iba a ir así al súper! Lo contó Björn, uno de los cuatro. ¿Te lo pondrías?",
 ["SE VESTÍAN","RARO PARA","PAGAR MENOS"],"Suecia","impuestos","¡NI AL SÚPER!",
 [(None,99),("Suecia",101),("super",147)],[(None,"señala"),("impuestos","susto"),("Suecia","explica"),("solucion","explica"),("super","festeja"),("pondrias","señala")],
 [("Suecia","solucion","SI SIRVE PARA LA","CALLE, NO DESCUENTA"),("solucion","super","LENTEJUELAS, CAPAS","Y BOTAS PLATEADAS"),("super","pondrias","LO CONTÓ BJÖRN,","DE ABBA")],
 ("pondrias","¿Te lo","pondrías?"),"der","persiana","luces","""
    k = P.paso(t, TT, "x", dur=0.6)
    B = (26, 14, 44)
    P.tit(tp, w, "NO SIRVE PARA LA CALLE" if k > 0.5 else "¿SIRVE PARA LA CALLE?", COLOR, m=33)
    tp.rect(34, 82, 446, 360, fill=(44, 28, 78))
    for i in range(5):
        for j in range(3):
            q = 0.5 + 0.5 * math.sin(t * 5 + i * 1.3 + j * 2.1)
            x, y = 66 + i * 87, 106 + j * 88
            tp.poly([(x, y - 9 * q), (x + 3 * q, y - 3 * q), (x + 9 * q, y), (x + 3 * q, y + 3 * q), (x, y + 9 * q), (x - 3 * q, y + 3 * q), (x - 9 * q, y), (x - 3 * q, y - 3 * q)], fill=(150, 120, 210))
    # percha con el traje
    x, y = 160, 118
    s = 3 * math.sin(t * 2.4)
    f = P.giro(x, y, 1, s)
    tp.arc(*f(0, -14), 10, 120, 400, 5, (220, 220, 232))
    tp.line([f(0, -4), f(-56, 22)], 6, (220, 220, 232))
    tp.line([f(0, -4), f(56, 22)], 6, (220, 220, 232))
    if k < 0.5:
        tp.poly([f(-58, 18), f(58, 18), f(74, 92), f(48, 98), f(44, 74), f(46, 206), f(-46, 206), f(-44, 74), f(-48, 98), f(-74, 92)], fill=(150, 156, 170), outline=B, w=5)
        tp.poly([f(-14, 18), f(14, 18), f(0, 56)], fill=WHITE, outline=B, w=3)
        tp.poly([f(-5, 26), f(5, 26), f(7, 84), f(0, 94), f(-7, 84)], fill=(60, 70, 100), outline=B, w=2)
        for q in range(3):
            tp.circle(*f(16, 108 + q * 26), 4, fill=(60, 64, 80))
    else:
        for d in (-1, 1):
            tp.poly(P.suave([f(d * 50, 18), f(d * 104, 96), f(d * 96, 190), f(d * 40, 176)]), fill=(90, 60, 190), outline=B, w=4)
        tp.poly(P.suave([f(-46, 16), f(46, 16), f(40, 86), f(66, 206), f(-66, 206), f(-40, 86)]), fill=(250, 214, 70), outline=B, w=5)
        cx, cy = f(0, 118)
        tp.poly([(cx - 30, cy - 14), (cx - 32, cy - 44), (cx - 10, cy - 27)], fill=(70, 120, 230), outline=B, w=3)
        tp.poly([(cx + 30, cy - 14), (cx + 32, cy - 44), (cx + 10, cy - 27)], fill=(70, 120, 230), outline=B, w=3)
        tp.circle(cx, cy, 32, fill=(70, 120, 230), outline=B, w=4)
        for d in (-1, 1):
            tp.ellipse(cx + d * 13 - 7, cy - 12, cx + d * 13 + 7, cy + 4, fill=(250, 250, 210), outline=B, w=2)
            tp.rect(cx + d * 13 - 1.5, cy - 10, cx + d * 13 + 1.5, cy + 2, fill=B)
            for r in (-4, 3):
                tp.line([(cx + d * 8, cy + 10 + r * 0.4), (cx + d * 34, cy + 8 + r * 1.6)], 2, WHITE)
        tp.poly([(cx - 5, cy + 5), (cx + 5, cy + 5), (cx, cy + 11)], fill=(250, 130, 150))
        for q in range(16):
            a = f(-40 + (q * 37) % 82, 36 + (q * 53) % 160)
            if (a[0] - cx) ** 2 + (a[1] - cy) ** 2 > 1500 and int(t * 6 + q) % 3:
                tp.circle(a[0], a[1], 3.4, fill=WHITE)
        for d in (-1, 1):
            bx = x + d * 26
            tp.poly([(bx - 13, 320), (bx + 13, 320), (bx + 13, 346), (bx + d * 24 + 6, 354), (bx + d * 24 - 6 if d < 0 else bx - 13, 358), (bx - 13, 358)], fill=(214, 220, 236), outline=B, w=3)
    # formulario
    h = P.giro(354, 226, 1, 5)
    tp.poly([h(-72, -112), h(72, -112), h(72, 112), h(-72, 112)], fill=(250, 248, 240), outline=B, w=5)
    tp.text(*h(0, -88), "IMPUESTOS", "arialblack", 20, B)
    for i, l in enumerate(("TRAJE", "CAPA", "BOTAS")):
        yy = -50 + i * 34
        tp.poly([h(-60, yy - 11), h(-38, yy - 11), h(-38, yy + 11), h(-60, yy + 11)], fill=WHITE, outline=B, w=3)
        tp.text(*h(12, yy), l, "arialblack", 19, B)
        if k > 0.5:
            tp.line([h(-57, yy), h(-50, yy + 8), h(-36, yy - 13)], 6, (40, 160, 80))
    z = P.giro(*h(0, 76), 1 + 0.04 * math.sin(t * 6), -8)
    co = (40, 160, 80) if k > 0.5 else (210, 50, 60)
    tp.poly([z(-60, -20), z(60, -20), z(60, 20), z(-60, 20)], fill=(250, 248, 240), outline=co, w=5)
    tp.text(*z(0, 0), "DESCUENTA" if k > 0.5 else "NO VALE", "arialblack", 16 if k > 0.5 else 19, co)
""",size=70,sfx="magia",tit="ABBA se vestía raro… ¡por los impuestos! 🕺🧾",alts=("El secreto de los trajes de ABBA","Cuanto más ridículo, mejor: el truco de ABBA"),
 desc="Björn Ulvaeus contó que en Suecia el vestuario se podía deducir de impuestos solo si era tan llamativo que nadie pudiera usarlo en la calle. Por eso los trajes de ABBA eran así.",q="¿Te pondrías uno?",tags="#abba #moda #pop #suecia #curiosidadesdeguitarra",tt={"x":"solucion"})

v(507,"La isla donde se habla silbando","verde","folk",
 "¡En esta isla hablan silbando! En La Gomera, en Canarias, los barrancos son tan hondos que era más fácil silbar que caminar. Y no son señales: ¡es español, dicho con silbidos! Dos sonidos hacen de vocales, y cuatro, de consonantes. Hoy los chicos lo aprenden en la escuela. ¿Qué silbarías vos?",
 ["EN ESTA ISLA","HABLAN","SILBANDO"],"Gomera","silbando","¡FIUUU!",
 [(None,133),("Canarias",160),("escuela",107)],[(None,"señala"),("silbando","susto"),("Gomera","explica"),("señales","festeja"),("Dos sonidos","explica"),("silbarias","señala")],
 [("Gomera","señales","LA GOMERA,","ISLAS CANARIAS"),("señales","Hoy","2 SILBIDOS: VOCALES","4: CONSONANTES"),("Hoy","silbarias","SE ENSEÑA EN","LAS ESCUELAS")],
 ("silbarias","¿Qué","silbarías vos?"),"izq","fundido","hojas","""
    B = (24, 52, 36)
    k = P.paso(t, TT, "x", dur=0.4)
    P.tit(tp, w, "DE BARRANCO A BARRANCO", AC, m=31)
    tp.rect(28, 82, 452, 362, fill=(186, 226, 244))
    tp.circle(238, 132, 25 + 1.5 * math.sin(t * 2), fill=(255, 224, 120))
    tp.poly([(150, 362), (190, 206), (240, 170), (296, 214), (330, 362)], fill=(150, 196, 170))
    tp.poly([(28, 214), (92, 206), (146, 226), (168, 280), (196, 362), (28, 362)], fill=(94, 160, 92), outline=B, w=4)
    tp.poly([(452, 206), (392, 200), (336, 222), (312, 284), (284, 362), (452, 362)], fill=(94, 160, 92), outline=B, w=4)
    for y in (252, 292, 330):
        tp.line([(30, y), (140 + (y - 252) * 0.45, y + 4)], 3, (70, 130, 74))
        tp.line([(450, y), (346 - (y - 252) * 0.42, y + 4)], 3, (70, 130, 74))
    tp.poly([(196, 362), (232, 340), (258, 346), (284, 362)], fill=(90, 160, 210))
    ida = (t % 5.0) < 2.5
    u = (t % 2.5) / 2.5
    # los dos silbadores
    for i, (x, y, ro, d) in enumerate(((84, 210, (220, 90, 60), 1), (398, 204, (70, 110, 190), -1))):
        act = ida == (i == 0) and u < 0.72
        P.monigote(tp, x, y, 0.86, ro, pelo=((70, 46, 30), (40, 30, 26))[i], brazos=(22, 118) if d > 0 else (118, 22), boca=0, pant=(110, 90, 70))
        tp.circle(x + d * 6, y - 76 + 1, 4 + (1.5 * math.sin(t * 30) if act else 0), fill=(150, 60, 60), outline=B, w=2)
        if act:
            for r in (14, 24, 34):
                tp.arc(x + d * 8, y - 76, r + 4 * ((t * 4) % 1), -32 if d > 0 else 148, 32 if d > 0 else 212, 4, AC)
    # el silbido cruza
    x0, x1 = (126, 352) if ida else (352, 126)
    fr = min(1, u / 0.72)
    n = 34
    fre = ("SÍ", "¿VENÍS?")[ida]
    pts = []
    for q in range(n + 1):
        v_ = q / n
        if v_ <= fr:
            pts.append((x0 + (x1 - x0) * v_, 150 - 34 * math.sin(math.pi * v_) + 12 * math.sin(v_ * 22 + (0 if ida else 2)) * (1 - 0.3 * v_)))
    if len(pts) > 1:
        tp.line(pts, 9, WHITE)
        tp.line(pts, 5, AC)
    if u > 0.5:
        cx = 316 if ida else 164
        tp.rect(cx - 62, 226, cx + 62, 268, fill=WHITE, outline=B, w=4, r=12)
        tp.text(cx, 247, fre, "arialblack", 25, B)
    if k > 0.5:
        for i in range(6):
            cx = 66 + i * 70
            tp.circle(cx, 334, 19, fill=(255, 214, 90) if i < 2 else (110, 190, 240), outline=B, w=4)
            tp.line([(cx - 10, 334 + (4 if i % 2 else -4)), (cx, 334 - (5 if i % 3 else -5)), (cx + 10, 334 + (-4 if i % 2 else 4))], 4, B)
""",size=70,sfx="chime",tit="En esta isla hablan silbando 😗⛰️",alts=("Un idioma entero hecho de silbidos","Español… ¡pero silbado!"),
 desc="El silbo gomero, de la isla de La Gomera, en Canarias, reproduce el español con silbidos: dos reemplazan a las cinco vocales y cuatro a las consonantes. Es Patrimonio de la Humanidad desde 2009.",q="¿Qué silbarías vos?",tags="#silbogomero #lagomera #canarias #idiomas #curiosidadesdeguitarra",tt={"x":"Dos sonidos"})

v(508,"La C del pentagrama no es una letra","pizarra","lofi",
 "¡Esa C del pentagrama no es una letra! Muchos creen que es la C de compás. En realidad es un círculo roto. Hace siglos, el círculo entero marcaba el tres, que era el tiempo perfecto. Y el círculo cortado marcaba el dos: el imperfecto. ¡Hoy quedó para el cuatro cuartos! ¿Vos qué creías que era?",
 ["ESTA C NO ES","UNA LETRA:","ESTÁ ROTA"],"circulo","letra","¡CRAC!",
 [(None,107),("siglos",157),("Hoy",87)],[(None,"señala"),("letra","susto"),("circulo","explica"),("siglos","explica"),("Hoy","festeja"),("creias","señala")],
 [("circulo","siglos","NO ES UNA C:","ES UN CÍRCULO ROTO"),("siglos","Hoy","ENTERO: 3, PERFECTO","ROTO: 2, IMPERFECTO"),("Hoy","creias","HOY QUIERE DECIR","CUATRO CUARTOS")],
 ("creias","¿Vos qué","creías que era?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("ent", "cor", "hoy"), 1.5)
    P.tit(tp, w, ("¿UNA LETRA?", "ENTERO = 3", "ROTO = 2", "HOY = 4/4")[k], COLOR, m=44)
    y0, dy = 154, 30
    for i in range(5):
        tp.line([(42, y0 + i * dy), (438, y0 + i * dy)], 4, TIZA)
    tp.line([(42, y0), (42, y0 + 4 * dy)], 6, TIZA)
    tp.line([(438, y0), (438, y0 + 4 * dy)], 6, TIZA)
    # el círculo: entero o abierto
    cx, cy, r = 120, y0 + 2 * dy, 56
    if TT:
        ab = 1 - P.paso(t, TT, "ent", dur=0.5) + P.paso(t, TT, "cor", dur=0.25)
    else:
        ab = (1, 0, 1, 1)[k]
    ab = max(0, min(1, ab))
    a0 = 46 * ab
    pts = [(cx + r * math.cos(math.radians(q)), cy + r * math.sin(math.radians(q))) for q in [a0 + (360 - 2 * a0) * z_ / 48 for z_ in range(49)]]
    tp.line(pts, 21, (30, 58, 46))
    tp.line(pts, 13, COLOR)
    if ab > 0.9:
        for q in (pts[0], pts[-1]):
            tp.circle(q[0], q[1], 6.5, fill=COLOR)
        if k == 2 or (k == 0 and not TT):
            u = (t * 1.2) % 1
            for d, e in ((26, -16), (32, 4), (24, 20)):
                tp.poly([(cx + r + 6 + d * u, cy + e - 5), (cx + r + 16 + d * u, cy + e), (cx + r + 6 + d * u, cy + e + 6)], fill=COLOR)
    # tiempos que se encienden
    n = (0, 3, 2, 4)[k]
    if n:
        b = int(t * 2.2) % n
        an = 216 / n
        for i in range(n):
            x = 212 + an * (i + 0.5) - (0 if n != 4 else 0)
            e = 1 if i == b else 0
            f_ = 1 - (t * 2.2) % 1
            yy = y0 + 2 * dy + 16 - (14 * f_ if e else 0)
            tp.line([(x + 11, yy), (x + 11, yy - 66)], 6, COLOR if e else TIZA)
            tp.ellipse(x - 14, yy - 11, x + 13, yy + 11, fill=COLOR if e else TIZA)
            tp.text(x, y0 + 4 * dy + 36, str(i + 1), "arialblack", 34 if e else 27, COLOR if e else TIZA)
    else:
        tp.text(320, y0 + 2 * dy, "¿C?", "arialblack", 76 + 5 * math.sin(t * 5), COLOR)
    m_ = ("", "TIEMPO PERFECTO", "TIEMPO IMPERFECTO", "")[k]
    if m_:
        tp.text(240, 116, m_, "arialblack", 24, TIZA)
    elif k == 3:
        tp.text(240, 116, "4 NEGRAS POR COMPÁS", "arialblack", 23, TIZA)
""",size=70,sfx="boom",tit="Esa C del pentagrama no es una letra ⭕🎼",alts=("El círculo roto que usás todos los días","Lo que de verdad significa la C del compás"),
 desc="En la notación antigua, el círculo completo indicaba tiempo perfecto (de a tres) y el círculo cortado, tiempo imperfecto (de a dos). Ese círculo roto quedó como símbolo del compás de cuatro cuartos.",q="¿Vos qué creías que era?",tags="#teoriamusical #pentagrama #compas #musica #curiosidadesdeguitarra",tt={"ent":"circulo entero","cor":"circulo cortado","hoy":"quedo para"})

v(509,"El concierto que se tocó con campanas","lacre","folk",
 "¡Dio un concierto con las campanas de una iglesia! El Cuchi Leguizamón, el de las grandes zambas salteñas, lo hizo en Tucumán, en mil novecientos ochenta y uno. Desde el campanario de La Merced sonaron una baguala, un carnavalito, una chacarera y una cueca. ¿Qué tema tocarías vos con campanas?",
 ["UN CONCIERTO","CON CAMPANAS","DE IGLESIA"],"Leguizamon","campanas","¡TALÁN!",
 [(None,81),("Tucuman",98),("baguala",138)],[(None,"señala"),("campanas","susto"),("Leguizamon","explica"),("Tucuman","explica"),("chacarera","festeja"),("tocarias","señala")],
 [("Leguizamon","Tucuman","EL CUCHI LEGUIZAMÓN,","ZAMBAS SALTEÑAS"),("Tucuman","baguala","IGLESIA LA MERCED,","TUCUMÁN, 1981"),("baguala","tocarias","BAGUALA, CHACARERA,","CARNAVALITO Y CUECA")],
 ("tocarias","¿Qué tema con","campanas?"),"izq","barrido","hojas","""
    B = (52, 26, 22)
    k = P.fase(t, TT, ("bag", "car", "cha", "cue"), 1.2) if TT else int(t / 1.2) % 5
    P.tit(tp, w, ("LA MERCED, 1981", "BAGUALA", "CARNAVALITO", "CHACARERA", "CUECA")[k], (150, 40, 30), m=40)
    tp.rect(40, 82, 440, 360, fill=(250, 214, 160))
    tp.poly([(40, 262), (110, 214), (176, 252), (250, 206), (330, 250), (440, 212), (440, 360), (40, 360)], fill=(214, 160, 120))
    # campanario
    tp.rect(116, 132, 364, 360, fill=(250, 240, 220), outline=B, w=5)
    tp.poly([(102, 134), (240, 84), (378, 134)], fill=(200, 90, 60), outline=B, w=5)
    tp.rect(102, 130, 378, 144, fill=(236, 214, 180), outline=B, w=4)
    vel = (2.2, 3.0, 5.4, 6.4, 5.0)[k]
    notas_ = []
    for i, (x, y, s) in enumerate(((170, 176, 0.92), (240, 176, 1.1), (310, 176, 0.92))):
        tp.poly([(x - 34, 268), (x - 34, 184)] + [(x - 34 * math.cos(math.pi * q / 10), 184 - 34 * math.sin(math.pi * q / 10)) for q in range(11)] + [(x + 34, 268)], fill=(110, 70, 60), outline=B, w=4)
        fa = t * vel + i * 1.3
        a = 24 * math.sin(fa)
        g = P.giro(x, y, s, a)
        tp.rect(x - 30, y - 5, x + 30, y + 3, fill=(120, 80, 50), outline=B, w=3)
        tp.circle(*g(2.2 * a * 0.4, 68), 8, fill=(110, 80, 50), outline=B, w=3)
        tp.poly(P.suave([g(-9, 6), g(9, 6), g(18, 36), g(32, 62), g(-32, 62), g(-18, 36)]), fill=(240, 180, 60), outline=B, w=4)
        tp.line([g(-9, 18), g(-18, 50)], 5, (255, 226, 140))
        if abs(math.sin(fa)) > 0.86:
            for d in (-1, 1):
                tp.arc(x, y + 40, 46, -24 if d > 0 else 156, 24 if d > 0 else 204, 4, (200, 60, 40))
    for i in range(6):
        for j in range(2):
            tp.rect(126 + i * 40 + 10 * j, 282 + j * 22, 156 + i * 40 + 10 * j, 298 + j * 22, fill=(238, 222, 194)) if 126 + i * 40 + 10 * j < 326 else None
    # el Cuchi dirige
    x, y = 74, 356
    d = 34 * math.sin(t * vel)
    P.monigote(tp, x, y, 0.98, (60, 60, 84), pelo=(210, 210, 214), brazos=(30, 118 + d), pant=(46, 44, 60))
    for s in (-1, 1):
        tp.circle(x + s * 7, y - 88, 6, outline=B, w=2)
    P.notas(tp, t, 384, 432, 330, 130, 4, (200, 60, 40), 0.7)
    P.notas(tp, t + 0.7, 52, 104, 230, 100, 3, (200, 60, 40), 0.7)
""",size=68,sfx="chime",tit="Un concierto con campanas de iglesia 🔔🎶",alts=("El Cuchi Leguizamón y su concierto de campanas","Zambas, cuecas… ¡y campanazos!"),
 desc="Gustavo «Cuchi» Leguizamón, compositor salteño, dio en septiembre de 1981 un concierto con las campanas de la iglesia La Merced, en San Miguel de Tucumán: sonaron una baguala, un carnavalito, una chacarera y una cueca.",q="¿Qué tema tocarías vos con campanas?",tags="#cuchileguizamon #folklore #tucuman #musicaargentina #curiosidadesdeguitarra",tt={"bag":"baguala","car":"carnavalito","cha":"chacarera","cue":"cueca"})

v(510,"El camión de basura que toca Beethoven","naranja","pop",
 "¡En Taiwán, si suena Beethoven, sacá la basura! Los camiones pasan con Para Elisa a todo volumen, o con La plegaria de una virgen. Nadie deja la bolsa en la vereda: escuchan la música, salen corriendo y la tiran ellos mismos. ¿Por qué esos temas? Hay varias versiones, y ninguna segura. ¿Vos cuál le pondrías?",
 ["SI SUENA","BEETHOVEN, SACÁ","LA BASURA"],"camiones","basura","¡CORRÉ!",
 [(None,119),("vereda",147),("versiones",119)],[(None,"señala"),("basura","susto"),("camiones","explica"),("vereda","explica"),("corriendo","festeja"),("pondrias","señala")],
 [("camiones","Nadie","SUENA PARA ELISA,","A TODO VOLUMEN"),("Nadie","temas","CADA UNO TIRA","SU BOLSA"),("temas","pondrias","NADIE SABE BIEN","POR QUÉ ESOS")],
 ("pondrias","¿Vos cuál","le pondrías?"),"der","persiana","notas","""
    c = P.paso(t, TT, "x", dur=0.4)
    B = (52, 32, 18)
    P.tit(tp, w, "¡AHÍ VIENE!" if c < 0.5 else "¡CORRÉ, CORRÉ!", AC, m=44)
    tp.rect(28, 82, 452, 362, fill=(255, 224, 180))
    for i, (x, h, col) in enumerate(((36, 120, (240, 190, 150)), (110, 158, (226, 170, 140)), (190, 104, (244, 200, 160)), (268, 146, (230, 176, 144)), (352, 116, (242, 194, 154)))):
        tp.rect(x, 292 - h - 20, x + 72, 292, fill=col)
        for a in range(2):
            for b in range(3):
                tp.rect(x + 13 + a * 28, 292 - h - 6 + b * 34, x + 31 + a * 28, 292 - h + 14 + b * 34, fill=(255, 240, 190) if (i + a + b) % 3 else (190, 140, 120))
    tp.rect(28, 290, 452, 362, fill=(120, 112, 118))
    for i in range(6):
        x = 40 + (i * 84 - (t * 60) % 84)
        if 30 < x < 408:
            tp.rect(x, 338, x + 42, 344, fill=(250, 240, 200))
    # camión amarillo
    b = 2 * math.sin(t * 16)
    x, y = 250, 206 + b
    tp.rect(x - 62, y - 62, x + 100, y + 92, fill=(255, 200, 50), outline=B, w=5, r=10)
    for i in range(4):
        tp.line([(x - 40 + i * 32, y - 54), (x - 40 + i * 32, y + 84)], 4, (226, 160, 30))
    tp.poly([(x + 100, y - 24), (x + 148, y - 24), (x + 176, y + 24), (x + 178, y + 92), (x + 100, y + 92)], fill=(255, 200, 50), outline=B, w=5)
    tp.poly([(x + 112, y - 14), (x + 142, y - 14), (x + 160, y + 22), (x + 112, y + 22)], fill=(180, 226, 250), outline=B, w=4)
    tp.circle(x + 130, y + 8, 10, fill=(240, 202, 166), outline=B, w=3)
    tp.rect(x - 78, y - 30, x - 58, y + 88, fill=(90, 90, 100), outline=B, w=5, r=4)
    for wx in (x - 22, x + 130):
        tp.circle(wx, y + 96 - b, 27, fill=(50, 46, 52), outline=B, w=5)
        tp.circle(wx, y + 96 - b, 11, fill=(210, 210, 218))
        a = t * 5
        tp.line([(wx - 9 * math.cos(a), y + 96 - b - 9 * math.sin(a)), (wx + 9 * math.cos(a), y + 96 - b + 9 * math.sin(a))], 3, B)
    # parlante arriba
    tp.poly([(x + 28, y - 66), (x + 46, y - 66), (x + 78, y - 98), (x + 78, y - 48 + 4), (x + 46, y - 62)], fill=(90, 90, 100), outline=B, w=4)
    for r in (18, 32, 46):
        tp.arc(x + 78, y - 72, r + 5 * ((t * 3) % 1), -42, 42, 5, AC)
    P.notas(tp, t, 340, 430, 176, 100, 4, AC, 0.85)
    # la gente con bolsas
    for i, (ro, pe, v_) in enumerate((((90, 140, 220), (40, 30, 28), 0.0), ((210, 90, 130), (80, 50, 30), 0.5))):
        if c > 0.5:
            u = (t * 0.55 + v_) % 1
            px = 42 + 128 * min(1, u / 0.7)
        else:
            u = 0
            px = 62 + i * 52
        if c > 0.5 and u > 0.94:
            continue
        P.monigote(tp, px, 352 - (5 * abs(math.sin(t * 12 + i)) if c > 0.5 else 0), 0.86, ro, pelo=pe, brazos=(20, 78 if c > 0.5 else 24), boca=0.6 if c > 0.5 else 0, pant=(70, 70, 90))
        if u < 0.72:
            bx, by = (px + 37, 300) if c > 0.5 else (px + 21, 326)
        else:
            z = (u - 0.72) / 0.22
            bx, by = px + 37 + 24 * min(1, z), 300 - 52 * math.sin(math.pi * min(1, z) * 0.62)
        tp.poly(P.suave([(bx - 4, by - 17), (bx + 4, by - 17), (bx + 15, by + 4), (bx + 9, by + 16), (bx - 9, by + 16), (bx - 15, by + 4)]), fill=(70, 150, 90), outline=B, w=3)
        tp.line([(bx - 6, by - 20), (bx + 6, by - 20)], 4, B)
""",size=66,sfx="chime",tit="Si suena Beethoven, ¡sacá la basura! 🗑️🎹",alts=("El camión de basura más musical del mundo","En Taiwán la basura tiene banda sonora"),
 desc="En Taiwán, los camiones recolectores anuncian su paso con «Para Elisa», de Beethoven, o «La plegaria de una virgen», de Tekla Bądarzewska. Los vecinos salen a la calle y tiran la bolsa ellos mismos.",q="¿Vos qué tema le pondrías?",tags="#taiwan #paraelisa #beethoven #ciudades #curiosidadesdeguitarra",tt={"x":"salen corriendo"})

v(511,"El pianista que siguió con una sola mano","azul","vals",
 "¡Perdió un brazo en la guerra, y siguió dando conciertos de piano! Paul Wittgenstein perdió el derecho en la Primera Guerra Mundial. Practicó hasta dominar la mano izquierda, y les encargó obras a los mejores. ¡Ravel le escribió un concierto entero para esa mano! ¿Qué habrías hecho vos en su lugar?",
 ["PERDIÓ UN BRAZO","Y SIGUIÓ","CON EL PIANO"],"Wittgenstein","guerra","¡CON UNA MANO!",
 [(None,90),("Primera",148),("Ravel",142)],[(None,"señala"),("guerra","susto"),("Wittgenstein","explica"),("Practico","explica"),("Ravel","festeja"),("habrias","señala")],
 [("Wittgenstein","Practico","PAUL WITTGENSTEIN,","PIANISTA"),("Practico","Ravel","SOLO LA MANO","IZQUIERDA"),("Ravel","habrias","UN CONCIERTO","PARA ESA MANO")],
 ("habrias","¿Qué habrías","hecho vos?"),"izq","fundido","hojas","""
    c = P.paso(t, TT, "x", dur=0.6)
    B = (26, 34, 58)
    P.tit(tp, w, "SOLO LA IZQUIERDA" if c < 0.5 else "PARA LA IZQUIERDA", AC, m=38)
    tp.rect(34, 82, 446, 360, fill=(232, 238, 250))
    tp.rect(34, 322, 446, 360, fill=(190, 160, 140))
    # piano de cola de costado
    tp.poly(P.suave([(222, 176), (300, 160), (400, 168), (436, 200), (430, 236), (222, 236)]), fill=(40, 42, 58), outline=B, w=4)
    tp.poly([(232, 172), (420, 96), (432, 106), (424, 190)], fill=(62, 66, 90), outline=B, w=4)
    tp.line([(318, 168), (330, 136)], 5, (210, 180, 90))
    tp.rect(196, 214, 300, 236, fill=(40, 42, 58), outline=B, w=4)
    for i in range(12):
        on = int(t * 6) % 12 == (i * 5) % 12
        tp.rect(200 + i * 7.6, 204, 207 + i * 7.6, 216, fill=(255, 200, 90) if on else WHITE, outline=B, w=1)
    for x in (240, 404):
        tp.rect(x, 236, x + 12, 330, fill=(40, 42, 58), outline=B, w=3)
        tp.circle(x + 6, 334, 7, fill=(210, 180, 90), outline=B, w=3)
    # banqueta y pianista de perfil
    tp.rect(100, 286, 172, 300, fill=(150, 60, 60), outline=B, w=4, r=5)
    for x in (110, 158):
        tp.rect(x, 300, x + 7, 336, fill=(60, 44, 40))
    m = 2.5 * math.sin(t * 3)
    tp.line([(134, 280), (190, 284), (200, 330)], 25, B)
    tp.line([(134, 280), (190, 284), (200, 328)], 17, (44, 48, 70))
    tp.poly([(196, 324), (226, 326), (226, 338), (190, 338)], fill=B)
    tp.poly(P.suave([(108, 288), (106, 226), (120, 188 + m), (150, 184 + m), (166, 214), (162, 288)]), fill=(52, 58, 88), outline=B, w=5)
    # manga vacía prendida
    tp.poly([(136, 200 + m), (158, 206 + m), (160, 246), (142, 250)], fill=(76, 84, 122), outline=B, w=4)
    tp.circle(151, 246, 4, fill=(250, 210, 90), outline=B, w=2)
    # brazo izquierdo
    q = 9 * math.sin(t * 9)
    tp.line([(140, 206 + m), (176, 236), (222 + q, 206)], 21, B)
    tp.line([(140, 206 + m), (176, 236), (220 + q, 207)], 13, (52, 58, 88))
    tp.circle(226 + q, 202 - 3 * abs(math.sin(t * 12)), 11, fill=(240, 204, 172), outline=B, w=4)
    tp.circle(150, 156 + m, 27, fill=(240, 204, 172), outline=B, w=4)
    tp.poly(P.suave([(124, 160 + m), (122, 138 + m), (140, 124 + m), (166, 128 + m), (176, 142 + m), (158, 142 + m), (142, 146 + m), (136, 162 + m)]), fill=(70, 50, 40), outline=B, w=3)
    tp.circle(164, 154 + m, 3, fill=B)
    tp.arc(166, 162 + m, 7, 30, 120, 3, B)
    # partitura de Ravel
    if c > 0.2:
        z = P.giro(84, 134, 0.92 * smooth(c), -8)
        tp.poly([z(-42, -44), z(42, -44), z(42, 44), z(-42, 44)], fill=(255, 252, 240), outline=B, w=4)
        for i in range(3):
            tp.line([z(-32, -24 + i * 14), z(32, -24 + i * 14)], 2, (150, 150, 170))
            tp.circle(*z(-18 + i * 17, -21 + i * 11), 4, fill=B)
        tp.text(*z(0, 28), "RAVEL", "arialblack", 18 * max(0.3, smooth(c)), AC)
    P.notas(tp, t, 300, 430, 150, 96, 4, AC, 0.75)
""",size=66,sfx="boom",tit="Perdió un brazo y siguió tocando el piano 🎹🖐️",alts=("Un concierto entero para la mano izquierda","El pianista que no se rindió"),
 desc="El pianista austríaco Paul Wittgenstein perdió el brazo derecho en la Primera Guerra Mundial. Encargó obras para la mano izquierda, y Maurice Ravel compuso para él un concierto entre 1929 y 1930.",q="¿Qué habrías hecho vos en su lugar?",tags="#piano #ravel #superacion #musicaclasica #curiosidadesdeguitarra",tt={"x":"Ravel"})
