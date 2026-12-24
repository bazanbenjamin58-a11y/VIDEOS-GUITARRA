v(480,"El aparatito que vuelve violín a tu guitarra","cian","rock",
 "¡Este aparatito hace que tu nota no se termine nunca! Se llama E-Bow, y lo inventó Greg Heet. No toca la cuerda: la mueve con un imán, como un arco invisible. Por eso suena como un violín. ¡Una banda, R.E.M., hasta lo puso en un título! ¿Lo probarías?",
 ["TU GUITARRA","PUEDE SONAR","COMO UN VIOLÍN"],"llama","nunca","¡INFINITA!",
 [(None,99),("iman",87),("banda",103)],[(None,"señala"),("nunca","susto"),("llama","explica"),("iman","explica"),("violin","festeja"),("probarias","señala")],
 [("llama","No toca","E-BOW, DE GREG HEET,","A LA VENTA EN 1976"),("No toca","Por eso","UN IMÁN MUEVE","LA CUERDA"),("Por eso","probarias","SUENA COMO","UN VIOLÍN")],
 ("probarias","¿Lo probarías","en la tuya?"),"izq","barrido","luces","""
    P.tit(tp, w, "SIN TOCARLA", AC, m=43)
    B = (14, 18, 34)
    tp.rect(34, 82, 446, 360, fill=(26, 34, 70))
    x0 = 150 + 110 * (0.5 + 0.5 * math.sin(t * 0.9))
    tp.rect(34, 206, 446, 324, fill=(120, 76, 50), outline=B, w=4)
    for i in range(5):
        x = 60 + i * 92
        tp.rect(x, 206, x + 7, 324, fill=(214, 220, 230), outline=B, w=2)
        if i in (1, 3):
            tp.circle(x - 42, 266, 9, fill=(240, 240, 244), outline=B, w=2)
    cu = 3
    for i in range(6):
        y = 222 + i * 18
        if i == cu:
            a = 7
            pts = [(38 + k * 6.8, y + a * math.sin(math.pi * k / 60) * math.sin(t * 46) * (1 if k % 2 else 0.86)) for k in range(61)]
            tp.line(pts, 8, (20, 90, 130))
            tp.line(pts, 4, AC)
        else:
            tp.line([(36, y), (444, y)], 2 + i * 0.4, (200, 206, 216))
    y = 222 + cu * 18
    for k in range(3):
        u = (t * 1.6 + k / 3) % 1
        r = 14 + 34 * u
        tp.arc(x0, y - 16, r, 30, 150, 4, P.lerp3(AC, (120, 76, 50), u))
    tp.poly([(x0 - 62, y - 96), (x0 + 56, y - 104), (x0 + 72, y - 86), (x0 + 66, y - 30), (x0 + 40, y - 16), (x0 - 44, y - 14), (x0 - 70, y - 30), (x0 - 72, y - 76)], fill=(206, 214, 228), outline=B, w=5)
    tp.line([(x0 - 54, y - 82), (x0 + 50, y - 89)], 6, (246, 250, 255))
    tp.rect(x0 - 52, y - 34, x0 + 50, y - 17, fill=(70, 78, 100), outline=B, w=3, r=5)
    b = 0.5 + 0.5 * math.sin(t * 5)
    tp.circle(x0 + 44, y - 58, 10, fill=P.lerp3((60, 110, 230), (190, 230, 255), b), outline=B, w=3)
    tp.text(x0 - 10, y - 56, "E-BOW", "arialblack", 23, B)
    for d, col in ((-26, (230, 70, 70)), (22, (70, 120, 230))):
        tp.rect(x0 + d - 12, y - 32, x0 + d + 12, y - 19, fill=col)
    vx, vy = 92, 152
    e = 0.70 + 0.02 * math.sin(t * 4)
    z = P.giro(vx, vy, e, 24)
    tp.line([z(0, -30), z(0, -84)], 12, B)
    tp.line([z(0, -30), z(0, -82)], 6, (110, 64, 36))
    tp.circle(*z(4, -88), 7, fill=(206, 116, 56), outline=B, w=3)
    tp.poly(P.suave([z(-20, -40), z(-30, -18), z(-16, 4), z(-36, 34), z(0, 62), z(36, 34), z(16, 4), z(30, -18), z(20, -40)]), fill=(206, 116, 56), outline=B, w=4)
    tp.line([z(0, 40), z(0, -78)], 2, (240, 230, 206))
    q = 14 * math.sin(t * 4)
    tp.line([z(-54 + q, 12), z(54 + q, -6)], 4, (250, 240, 214))
    P.notas(tp, t, 330, 430, 190, 104, 4, AC, 0.75)
    tp.rect(150, 334, 330, 356, fill=(16, 22, 48), r=5)
    L = 170
    tp.rect(155, 339, 155 + L, 351, fill=(50, 70, 110), r=3)
    tp.rect(155, 339, 155 + L * min(1, (t % 6) / 5.4), 351, fill=AC, r=3)
""",size=66,sfx="magia",tit="Este aparatito vuelve infinita una nota 🎸🧲",alts=("El arco invisible para tu eléctrica","Tu guitarra puede sonar como un violín"),
 desc="El E-Bow, inventado por Greg Heet y a la venta desde 1976, usa un campo magnético para mantener vibrando la cuerda sin tocarla. R.E.M. lo puso en el título de su tema «E-Bow the Letter», de 1996.",q="¿Lo probarías en la tuya?",tags="#ebow #guitarraelectrica #efectos #rock #curiosidadesdeguitarra")

v(481,"El pedal verde que está en todos lados","verde","blues",
 "¡Este pedal verde hace gritar a las válvulas! El Tube Screamer nació en Japón, en mil novecientos setenta y nueve. Lo diseñó Susumu Tamura. No rompe el sonido: lo empuja, y levanta los medios. ¡Por eso tu solo se escucha arriba de la banda! ¿Cuál es tu pedal preferido?",
 ["EL PEDAL VERDE","QUE HACE GRITAR","A TU AMPLI"],"Tube","gritar","¡AAAAH!",
 [(None,87),("Japon",119),("banda",103)],[(None,"señala"),("gritar","susto"),("Tube","explica"),("rompe","explica"),("banda","festeja"),("Cual","señala")],
 [("Tube","rompe","TUBE SCREAMER,","JAPÓN, 1979"),("rompe","Por eso","EMPUJA EL SONIDO Y","LEVANTA LOS MEDIOS"),("Por eso","Cual","TU SOLO, ARRIBA","DE LA BANDA")],
 ("Cual","¿Cuál es tu","pedal preferido?"),"der","persiana","luces","""
    P.tit(tp, w, "¡LOS MEDIOS ARRIBA!", AC, m=36)
    B = (22, 40, 30)
    tp.rect(28, 80, 452, 362, fill=(226, 240, 220))
    c = (t % 4) / 4
    on = c > 0.22
    pis = max(0, 1 - abs(c - 0.2) / 0.09)
    x, y = 124, 228
    tp.poly([(x - 74, y - 128), (x + 74, y - 128), (x + 80, y + 122), (x - 80, y + 122)], fill=(70, 160, 90), outline=B, w=6)
    tp.line([(x - 64, y - 118), (x - 69, y + 112)], 5, (130, 206, 140))
    for d, a in ((-44, 40), (0, 120), (44, 80)):
        cy = y - 96 + (14 if d == 0 else 0)
        r = 17 if d else 14
        tp.circle(x + d, cy, r, fill=(34, 34, 40), outline=B, w=3)
        q = math.radians(-220 + a + (8 * math.sin(t * 2) if on else 0))
        tp.line([(x + d, cy), (x + d + (r - 3) * math.cos(q), cy + (r - 3) * math.sin(q))], 4, WHITE)
    tp.circle(x, y - 118 + 4, 6, fill=(255, 60, 50) if on else (110, 40, 40), outline=B, w=2)
    if on:
        P.rayos(tp, x, y - 114, 9, 16, 8, (255, 120, 90), t, 3)
    tp.text(x, y - 40, "TUBE", "arialblack", 25, WHITE)
    tp.text(x, y - 15, "SCREAMER", "arialblack", 20, WHITE)
    tp.rect(x - 60, y + 12 + 5 * pis, x + 60, y + 104, fill=(44, 60, 50), outline=B, w=5, r=9)
    for i in range(5):
        tp.line([(x - 46, y + 28 + i * 15 + 5 * pis), (x + 46, y + 28 + i * 15 + 5 * pis)], 5, (74, 96, 80))
    if c < 0.4:
        sy = y + 4 - 60 * (1 - pis) * (1 if c < 0.2 else smooth(min(1, (c - 0.2) / 0.15)))
        if sy > 130 or c < 0.4:
            P.zapatilla(tp, x + 6, sy, 0.82, -8, (230, 80, 70), B)
    for d in (-1, 1):
        x2 = x + d * 80
        tp.line([(x2, y - 74), (x2 + d * 12, y - 74)], 13, (60, 64, 74))
    tp.line(P.suave([(216, 154), (232, 160), (238, 178), (252, 190)])[:19], 6, (40, 44, 54))
    gx0, gx1, gy = 258, 440, 306
    tp.rect(246, 172, 444, 326, fill=(24, 36, 30), outline=B, w=5, r=10)
    for i in range(1, 4):
        tp.line([(256, 178 + i * 32), (434, 178 + i * 32)], 1.5, (54, 80, 64))
    e = smooth(min(1, max(0, (c - 0.22) / 0.14))) * (1 - smooth(min(1, max(0, (c - 0.94) / 0.06))))
    n = 11
    for i in range(n):
        q = i / (n - 1)
        base = 30 + 10 * math.sin(i * 1.7) + 6 * math.sin(t * 9 + i * 2.1)
        h = base * (1 - 0.35 * e * (abs(q - 0.5) * 2) ** 1.3) + 78 * e * math.exp(-((q - 0.5) / 0.17) ** 2)
        col = P.lerp3((110, 170, 120), (255, 200, 60), e * math.exp(-((q - 0.5) / 0.2) ** 2))
        xx = gx0 + i * 16.4
        tp.rect(xx, gy - h, xx + 11, gy, fill=col, r=2)
    for s, xx in (("GRAVES", 276), ("MEDIOS", 346), ("AGUDOS", 414)):
        tp.text(xx, 316, s, "arialblack", 10.5, (255, 214, 90) if (s == "MEDIOS" and e > 0.5) else (150, 190, 160))
    tp.rect(300, 92, 388, 162, fill=(250, 250, 244), outline=B, w=4, r=22)
    tp.poly([(312, 156), (300, 176), (330, 160)], fill=(250, 250, 244))
    g = 0.5 + 0.5 * math.sin(t * 24)
    tp.circle(344, 118, 21, fill=(255, 190, 80) if on else (220, 214, 200), outline=B, w=3)
    for d in (-8, 8):
        tp.circle(344 + d, 112, 3, fill=B)
    tp.ellipse(337, 119, 351, 122 + (13 + 2 * g if on else 3), fill=(150, 40, 40), outline=B, w=2)
    tp.rect(332, 140, 356, 154, fill=(150, 156, 170), outline=B, w=3)
    if on:
        P.rayos(tp, 344, 118, 26, 34, 10, (255, 150, 40), t * 2, 4)
""",size=66,sfx="boom",tit="El pedal verde que hace gritar a tu ampli 💚🎸",alts=("Tube Screamer: el que levanta los medios","El pedal japonés que está en todos lados"),
 desc="El Tube Screamer lo diseñó el ingeniero japonés Susumu Tamura en 1979 y lo vendió Ibanez. Recorta un poco los graves y realza los medios: por eso el solo se destaca en la banda. Stevie Ray Vaughan lo hizo famoso.",q="¿Cuál es tu pedal preferido?",tags="#tubescreamer #ibanez #pedales #guitarraelectrica #curiosidadesdeguitarra")

v(482,"Los que tocan con números","pizarra","folk",
 "¡En Nashville graban canciones que escucharon una sola vez! El truco: en lugar de acordes, anotan números. El uno es el acorde principal; el cuatro y el cinco lo acompañan. Si piden otro tono, ¡el papel no cambia! Con uno, cuatro y cinco tenés miles de temas. ¿Lo probaste?",
 ["TOCAN SIN","ACORDES: SOLO","CON NÚMEROS"],"truco","sola","¡A LA PRIMERA!",
 [(None,87),("piden",82),("miles",88)],[(None,"señala"),("sola","susto"),("truco","explica"),("piden","explica"),("papel","festeja"),("Lo probaste","señala")],
 [("truco","piden","1 = EL ACORDE","PRINCIPAL"),("piden","miles","OTRO TONO,","MISMO PAPEL"),("miles","Lo probaste","1 - 4 - 5: MILES","DE TEMAS")],
 ("Lo probaste","¿Lo","probaste?"),"izq","fundido","notas","""
    tonos = (("SOL", ("Sol", "Do", "Re")), ("DO", ("Do", "Fa", "Sol")), ("LA", ("La", "Re", "Mi")))
    k = P.fase(t, TT, ("b", "c"), 3)
    f = max(0, min(0.99, (t - (0, TT.get("b", 3), TT.get("c", 6))[k]) / 3))
    P.tit(tp, w, "TONO: " + tonos[k][0], AC, m=44)
    B = (20, 40, 32)
    cols = ((255, 214, 90), (130, 220, 255), (255, 150, 130))
    pas = int(t * 2) % 4
    seq = (0, 1, 2, 0)
    for i in range(4):
        x = 78 + i * 108
        n = seq[i]
        on = i == pas
        r = 40 + (5 if on else 0)
        tp.rect(x - r, 142 - r, x + r, 142 + r, fill=cols[n] if on else (40, 70, 56), outline=cols[n], w=5, r=13)
        tp.text(x, 141, str((1, 4, 5)[n]), "arialblack", 56 if on else 50, B if on else cols[n])
        tp.poly([(x - 9, 196), (x + 9, 196), (x, 208)], fill=(170, 200, 180))
        e = smooth(min(1, max(0, f / 0.18)))
        a = tonos[k][1][n]
        tp.rect(x - 41, 216, x + 41, 262, fill=P.lerp3((255, 255, 250), (226, 240, 230), 1 - e), outline=cols[n], w=4, r=9)
        tp.text(x, 239, a, "arialblack", 28 * (0.7 + 0.3 * e), (30, 50, 44))
    tp.line([(36, 284), (444, 284)], 3, (90, 130, 108))
    for i, (tx, x) in enumerate((("EL PAPEL NO CAMBIA", 306),)):
        tp.text(x, 304, tx, "arialblack", 19, WHITE)
        tp.text(x, 330, "CAMBIAN LOS ACORDES", "arialblack", 16, (170, 220, 190))
    guitar(tp, 86, 340, 0.13, 90, "acustica") if False else None
    z = 1 + 0.05 * math.sin(t * 8)
    tp.circle(104, 322, 26 * z, fill=(240, 196, 160), outline=B, w=4)
    tp.poly([(58, 306), (150, 306), (134, 298), (126, 276), (82, 276), (74, 298)], fill=(190, 140, 80), outline=B, w=4)
    tp.line([(76, 298), (132, 298)], 6, (120, 60, 40))
    for d in (-9, 9):
        tp.arc(104 + d, 322, 4.5, 200, 340, 3, B)
    tp.arc(104, 330, 8, 10, 170, 3, B)
    P.nota(tp, 160, 334 - 6 * abs(math.sin(t * 4)), 0.7, AC)
""",size=66,sfx="magia",tit="En Nashville tocan sin acordes: solo números 🔢🎸",alts=("El papel que sirve para cualquier tono","1 - 4 - 5: el truco de los músicos de sesión"),
 desc="El sistema de números de Nashville reemplaza los acordes por su lugar en la escala. Lo empezó Neal Matthews, de los Jordanaires, a fines de los cincuenta, y se volvió la forma de anotar de los estudios: si cambia el tono, el papel sirve igual.",q="¿Lo probaste alguna vez?",tags="#nashville #acordes #teoriamusical #guitarra #curiosidadesdeguitarra",tt={'b': 'piden otro', 'c': 'Con uno'})

v(483,"Una cuerda para encontrar todos los acordes","verde","rock",
 "¡Con una sola cuerda encontrás cualquier acorde mayor! En la sexta: traste uno, Fa. Tres, Sol. Cinco, La. Siete, Si. Ocho, Do. Diez, Re. Poné ahí la cejilla con la forma de Mi mayor, ¡y listo: ese es tu acorde! La misma mano, siete acordes. ¿Cuál te sale mejor?",
 ["APRENDETE ESTA","CUERDA Y TENÉS","TODO EL MÁSTIL"],"sexta","sola","¡UNA SOLA!",
 [(None,99),("Pone ahi",114),("misma mano",109)],[(None,"señala"),("sola","susto"),("sexta","explica"),("Pone ahi","explica"),("misma mano","festeja"),("Cual te","señala")],
 [("sexta","Pone ahi","LA SEXTA CUERDA","TE DA EL NOMBRE"),("Pone ahi","misma mano","CEJILLA + FORMA","DE MI MAYOR"),("misma mano","Cual te","LA MISMA MANO,","SIETE ACORDES")],
 ("Cual te","¿Cuál te sale","mejor?"),"der","barrido","notas","""
    B = (24, 44, 34)
    L = ((1, "Fa"), (3, "Sol"), (5, "La"), (7, "Si"), (8, "Do"), (10, "Re"))
    k, f = int(t / 1.25) % 6, (t / 1.25) % 1
    if TT:
        ks = [TT[c] - 0.05 for c in "abcdef"]
        k, f = int(t / 0.9) % 6, (t / 0.9) % 1
        if ks[0] < t < TT["z"]:
            k = sum(t > q for q in ks) - 1
            f = min(1, (t - ks[k]) / 0.8)
    P.tit(tp, w, "TRASTE %d = %s" % (L[k][0], L[k][1].upper()), AC, m=42)
    x0, x1, y0, y1 = 34, 446, 118, 268
    fx = lambda n: x0 + (x1 - x0) * n / 11
    tp.rect(x0, y0 - 16, x1, y1 + 16, fill=(112, 70, 44), outline=B, w=5, r=5)
    for n in range(12):
        tp.line([(fx(n), y0 - 14), (fx(n), y1 + 14)], 9 if n == 0 else 4, (222, 226, 232))
    for n in (3, 5, 7, 9):
        tp.circle(fx(n - 0.5), (y0 + y1) / 2 + 14, 6, fill=(238, 232, 214))
    yy = lambda s: y0 + (s - 1) * (y1 - y0) / 5
    for s in range(1, 7):
        tp.line([(x0, yy(s)), (x1, yy(s))], 1.8 + s * 0.6, (240, 216, 160) if s == 6 else (206, 206, 206))
    p0 = L[k - 1][0] if k else L[-1][0]
    e = smooth(min(1, f / 0.3))
    n = p0 + (L[k][0] - p0) * e
    cx = fx(n - 0.5)
    tp.line([(cx, yy(1)), (cx, yy(6))], 25, B)
    tp.line([(cx, yy(1)), (cx, yy(6))], 18, (255, 206, 90))
    for s, d in ((3, 1), (5, 2), (4, 2)):
        q = min(fx(10.9) - 4, fx(n - 0.5 + d))
        tp.circle(q, yy(s), 12, fill=(90, 190, 240), outline=B, w=3)
    tp.circle(cx, yy(6), 18, fill=(230, 60, 60), outline=WHITE, w=4)
    tp.text(cx, yy(6) - 1, str(L[k][0]), "arialblack", 20 if L[k][0] < 10 else 17, WHITE)
    for i, (tr, no) in enumerate(L):
        on = i == k
        x = fx(tr - 0.5)
        yb = 314 if i % 2 == 0 or True else 314
        r = 21 if on else 17
        tp.rect(x - r, yb - r + 2, x + r, yb + r - 2, fill=(230, 60, 60) if on else (226, 240, 228), outline=B, w=3, r=7)
        tp.text(x, yb, no, "arialblack", 17 if on else 14, WHITE if on else B)
    tp.text(240, 350, "SEXTA CUERDA (LA MÁS GRUESA)", "arialblack", 15, B)
""",size=66,sfx="magia",tit="Una sola cuerda y encontrás cualquier acorde 🎸🗺️",alts=("El mapa que te falta para usar la cejilla","Siete acordes con la misma mano"),
 desc="Con la forma de Mi mayor y cejilla, la nota de la sexta cuerda le pone el nombre al acorde: traste 1 es Fa, 3 es Sol, 5 es La, 7 es Si, 8 es Do y 10 es Re. Al aire, Mi.",q="¿Cuál te sale mejor?",tags="#cejilla #acordes #guitarraprincipiante #clasesdeguitarra #curiosidadesdeguitarra",tt={'a': 'uno', 'b': 'Tres', 'c': 'Cinco', 'd': 'Siete', 'e': 'Ocho', 'f': 'Diez', 'z': 'Pone ahi'})

v(484,"Tu oído ya sabe intervalos","pizarra","pop",
 "¡Tu oído ya reconoce intervalos, y no lo sabías! La marcha de la novia arranca con una cuarta. Estrellita, ¿dónde estás?, salta una quinta. Y el Feliz cumpleaños sube apenas un tono. Cantala en tu cabeza, ¡y encontrás la distancia en la guitarra! ¿Qué canción te sirve a vos?",
 ["TU OÍDO SABE","MÁS MÚSICA DE","LA QUE CREÉS"],"novia","reconoce","¡YA LO SABÉS!",
 [(None,102),("Estrellita",125),("Canta",109)],[(None,"señala"),("reconoce","festeja"),("novia","explica"),("Estrellita","explica"),("encontras","festeja"),("Que cancion","señala")],
 [("novia","Estrellita","MARCHA DE LA NOVIA:","CUARTA"),("Estrellita","cumpleaños","ESTRELLITA:","QUINTA"),("cumpleaños","Que cancion","FELIZ CUMPLEAÑOS:","UN TONO")],
 ("Que cancion","¿Qué canción","te sirve?"),"der","circulo","notas","""
    casos = (("CUARTA: DO - FA", "¡AHÍ VIENE LA NOVIA!", 5, (255, 170, 200)), ("QUINTA: DO - SOL", "ESTRELLITA…", 7, (255, 222, 110)), ("UN TONO: DO - RE", "¡QUE LOS CUMPLAS!", 2, (130, 220, 255)))
    k = P.fase(t, TT, ("b", "c"), 3)
    f = ((t - (0, TT.get("b", 3), TT.get("c", 6))[k]) / 3) % 1
    ti, so, st, col = casos[k]
    P.tit(tp, w, ti, col, m=38)
    B = (20, 40, 32)
    nom = ("Do", "", "Re", "", "Mi", "Fa", "", "Sol")
    alto = lambda s: 316 - s * 25
    x = 60
    for s in range(8):
        y = alto(s)
        on0 = s == 0
        on1 = s == st and f > 0.3
        cc = col if (on0 or on1) else (50, 84, 68)
        X = x + s * 31
        tp.rect(X, y, X + 31, 346, fill=cc, outline=B, w=3)
        if nom[s]:
            tp.text(X + 15.5, 333, nom[s], "arialblack", 14 if len(nom[s]) < 3 else 12, B if (on0 or on1) else (170, 200, 180))
    if f < 0.3:
        bx, by = x + 15.5, alto(0) - 17
    elif f < 0.45:
        u = (f - 0.3) / 0.15
        bx = x + 15.5 + 31 * st * u
        by = alto(st * u) - 17 - (24 + 5 * st) * math.sin(math.pi * u)
    else:
        bx, by = x + 15.5 + 31 * st, alto(st) - 17 - 3 * abs(math.sin(t * 6))
    tp.circle(bx, by, 15, fill=col, outline=WHITE, w=4)
    tp.circle(bx - 5, by - 3, 2.5, fill=B)
    tp.circle(bx + 5, by - 3, 2.5, fill=B)
    tp.arc(bx, by + 2, 5, 20, 160, 2.5, B)
    cx, cy = 376, 226
    if k == 0:
        tp.poly(P.suave([(cx - 10, cy - 24), (cx + 10, cy - 24), (cx + 52, cy + 92), (cx - 52, cy + 92)], 4), fill=WHITE, outline=B, w=4)
        for d in (-22, 0, 22):
            tp.line([(cx + d * 0.4, cy + 14), (cx + d, cy + 84)], 3, (220, 224, 232))
        tp.poly(P.suave([(cx - 20, cy - 62), (cx + 20, cy - 62), (cx + 48, cy + 20), (cx - 48, cy + 20)], 4), fill=(236, 242, 250), outline=B, w=3)
        tp.circle(cx, cy - 46, 23, fill=(240, 196, 160), outline=B, w=4)
        tp.poly(P.suave([(cx - 24, cy - 44), (cx - 18, cy - 66), (cx + 18, cy - 66), (cx + 24, cy - 44), (cx, cy - 56)]), fill=(90, 56, 40))
        for d in (-8, 8):
            tp.arc(cx + d, cy - 45, 4, 200, 340, 3, B)
        tp.arc(cx, cy - 37, 6, 20, 160, 3, B)
        for j in range(5):
            q = j * 1.26 + 0.3
            tp.circle(cx + 13 * math.cos(q), cy + 22 + 11 * math.sin(q), 8, fill=((255, 120, 150), (255, 200, 220), (255, 150, 90), (255, 120, 150), (255, 220, 120))[j], outline=B, w=2)
    elif k == 1:
        r = 52 + 4 * math.sin(t * 5)
        pts = [(cx + (r if j % 2 == 0 else r * 0.5) * math.sin(j * math.pi / 5 + 0.08 * math.sin(t * 3)), cy + 6 - (r if j % 2 == 0 else r * 0.5) * math.cos(j * math.pi / 5 + 0.08 * math.sin(t * 3))) for j in range(10)]
        tp.poly(pts, fill=col, outline=B, w=5)
        for d in (-11, 11):
            tp.circle(cx + d, cy + 2, 4, fill=B)
        tp.arc(cx, cy + 10, 9, 15, 165, 4, B)
        for j in range(5):
            tp.circle(330 + (j * 53) % 110, 116 + (j * 31) % 60, 3 + 2 * abs(math.sin(t * 3 + j)), fill=WHITE)
    else:
        tp.rect(cx - 52, cy + 26, cx + 52, cy + 84, fill=(255, 190, 200), outline=B, w=4, r=7)
        tp.poly(P.suave([(cx - 52, cy + 26), (cx + 52, cy + 26), (cx + 46, cy + 44), (cx + 24, cy + 36), (cx + 4, cy + 50), (cx - 18, cy + 36), (cx - 40, cy + 48)]), fill=WHITE, outline=B, w=3)
        tp.rect(cx - 64, cy + 82, cx + 64, cy + 92, fill=(200, 214, 224), outline=B, w=3, r=4)
        for d in (-28, 0, 28):
            tp.rect(cx + d - 5, cy - 12, cx + d + 5, cy + 28, fill=(120, 200, 250), outline=B, w=3)
            tp.poly(P.suave([(cx + d - 7, cy - 18), (cx + d + 2 * math.sin(t * 9 + d), cy - 38), (cx + d + 7, cy - 18), (cx + d, cy - 12)]), fill=(255, 190, 60), outline=(230, 110, 40), w=2)
    tp.text(196 if len(so) > 14 else 170, 98, so, "arialblack", 17, WHITE)
""",size=66,sfx="magia",tit="Tu oído ya sabe intervalos (y no te diste cuenta) 👂🎶",alts=("Tres canciones que te afinan el oído","De la marcha nupcial a tu guitarra"),
 desc="Un truco clásico para reconocer distancias entre notas: la marcha de la novia empieza con una cuarta justa, «Estrellita, ¿dónde estás?» salta una quinta y el Feliz cumpleaños sube un tono.",q="¿Qué canción te sirve a vos?",tags="#intervalos #oidomusical #teoriamusical #aprenderguitarra #curiosidadesdeguitarra",tt={'b': 'Estrellita', 'c': 'Feliz'})

v(485,"La correa que te arruina el Fa","rojo","rock",
 "¡Tu Fa suena mal por culpa de la correa! Si la guitarra cuelga muy abajo, la muñeca se dobla de más, y los dedos no llegan. Hacé esto: sentate, mirá a qué altura queda, y ajustá la correa para que parado quede igual. ¡Notás la diferencia hoy mismo! ¿Vos dónde la usás?",
 ["TU ACORDE SUENA","MAL POR CULPA","DE LA CORREA"],"cuelga","culpa","¡MUY ABAJO!",
 [(None,96),("sentate",120),("diferencia",103)],[(None,"señala"),("culpa","susto"),("cuelga","explica"),("Hace esto","explica"),("diferencia","festeja"),("Vos donde","señala")],
 [("cuelga","Hace esto","MUY ABAJO: LA","MUÑECA SE DOBLA"),("Hace esto","diferencia","SENTADO Y PARADO,","LA MISMA ALTURA"),("diferencia","Vos donde","LOS DEDOS","LLEGAN SOLOS")],
 ("Vos donde","¿Vos dónde","la usás?"),"izq","persiana","luces","""
    c = P.tramo(t, TT, "x", 2, 4.65) / 5
    e = smooth(min(1, max(0, (c - 0.4) / 0.14))) * (1 - smooth(min(1, max(0, (c - 0.94) / 0.06))))
    P.tit(tp, w, "FACHERO… E INCÓMODO" if e < 0.5 else "¡AHORA SÍ LLEGÁS!", AC if e < 0.5 else (30, 140, 80), m=31 if e < 0.5 else 36)
    B = (50, 24, 28)
    tp.rect(44, 82, 450, 362, fill=(255, 232, 214))
    tp.rect(44, 336, 450, 362, fill=(214, 170, 140))
    x, y = 170, 148
    for d in (-17, 17):
        tp.line([(x + d, 254), (x + d * 1.3, 344)], 27, B)
        tp.line([(x + d, 254), (x + d * 1.3, 342)], 19, (60, 70, 110))
        tp.ellipse(x + d * 1.3 - 19, 334, x + d * 1.3 + 17, 352, fill=WHITE, outline=B, w=4)
    tp.poly(P.suave([(x - 42, y + 38), (x + 42, y + 38), (x + 36, 262), (x - 36, 262)], 4), fill=(40, 40, 50), outline=B, w=5)
    gy = 292 - 76 * e
    tp.line([(x - 34, y + 38), (x + 40, gy - 6)], 13, B)
    tp.line([(x - 34, y + 38), (x + 40, gy - 6)], 8, AC)
    tp.circle(x, y, 34, fill=(240, 196, 160), outline=B, w=5)
    tp.poly(P.suave([(x - 36, y + 2), (x - 36, y - 20), (x - 14, y - 42), (x + 18, y - 40), (x + 36, y - 16), (x + 34, y + 2), (x + 16, y - 16), (x - 16, y - 14)]), fill=(52, 34, 26), outline=B, w=3)
    for d in (-12, 12):
        tp.circle(x + d, y - 1, 4, fill=B)
        tp.line([(x + d - 7, y - 12 + (4 if d < 0 else 0) * (1 - e)), (x + d + 7, y - 12 + (0 if d < 0 else 4) * (1 - e))], 3, B)
    if e < 0.5:
        tp.line([(x - 9 + i * 4.5, y + 15 + (3 if i % 2 else -2)) for i in range(5)], 3, B)
        u = (t * 0.9) % 1
        tp.poly(P.suave([(x + 38, y - 16 + 18 * u), (x + 33, y - 6 + 18 * u), (x + 38, y - 1 + 18 * u), (x + 43, y - 6 + 18 * u)]), fill=(90, 170, 230), outline=B, w=2)
    else:
        tp.arc(x, y + 9, 10, 15, 165, 4, B)
    guitar(tp, x - 6, gy, 0.37, 72 - 14 * e, "electrica")
    ang = math.radians(72 - 14 * e)
    hx, hy = x - 6 + 116 * math.sin(ang), gy - 116 * math.cos(ang)
    cod = (x + 74 - 10 * e, y + 104 - 8 * e)
    tp.line([(x + 36, y + 50), cod, (hx, hy)], 21, B)
    tp.line([(x + 36, y + 50), cod], 14, (40, 40, 50))
    tp.line([cod, (hx, hy)], 14, (240, 196, 160))
    tp.circle(hx, hy, 12, fill=(240, 196, 160), outline=B, w=4)
    tp.line([(x - 38, y + 50), (x - 52, y + 96), (x - 4, gy + 3 + 4 * math.sin(t * 9))], 21, B)
    tp.line([(x - 38, y + 50), (x - 52, y + 96)], 14, (40, 40, 50))
    tp.line([(x - 52, y + 96), (x - 4, gy + 3 + 4 * math.sin(t * 9))], 14, (240, 196, 160))
    cx, cy = 372, 186
    tp.circle(cx, cy, 68, fill=WHITE, outline=(220, 50, 60) if e < 0.5 else (40, 160, 90), w=8)
    an = 74 * (1 - e) + 8 * e
    p0 = (cx - 46, cy + 34)
    p1 = (cx - 4, cy + 12)
    q = math.radians(-24 - an * 0.95)
    p2 = (p1[0] + 34 * math.cos(q), p1[1] + 34 * math.sin(q))
    tp.line([p0, p1], 25, B)
    tp.line([p0, p1], 17, (240, 196, 160))
    tp.line([p1, p2], 23, B)
    tp.line([p1, p2], 15, (240, 196, 160))
    for j in range(3):
        r = q + math.radians(30 + j * 14) * (1 if e < 0.5 else 0.5)
        tp.line([p2, (p2[0] + 17 * math.cos(r), p2[1] + 17 * math.sin(r))], 9, B)
        tp.line([p2, (p2[0] + 17 * math.cos(r), p2[1] + 17 * math.sin(r))], 5, (240, 196, 160))
    if e < 0.5:
        P.rayos(tp, p1[0], p1[1], 17, 27, 8, (230, 50, 50), t * 2, 4)
    tp.text(cx, 278, "MUÑECA", "arialblack", 19, B)
    tp.text(cx, 302, "DOBLADA" if e < 0.5 else "RECTA", "arialblack", 21, (210, 40, 50) if e < 0.5 else (30, 140, 80))
""",size=66,sfx="boom",tit="Tu Fa suena mal… ¿y si es la correa? 🎸📏",alts=("La altura justa para que los dedos lleguen","Muy facha, muy incómodo"),
 desc="Con la guitarra muy baja, la muñeca de la mano izquierda se dobla de más y cuesta llegar a la cejilla. Un truco: sentate, mirá a qué altura te queda cómoda, y ajustá la correa para que parado quede igual.",q="¿Vos dónde la usás: alta, media o baja?",tags="#correa #postura #guitarraprincipiante #tipsdeguitarra #curiosidadesdeguitarra",tt={'x': 'ajusta'})

v(486,"Lo que nunca le tenés que poner a la guitarra","naranja","pop",
 "¡No le pongas aceite de cocina a tu guitarra! Se pone rancio, queda pegajoso, y junta mugre. Si el diapasón es de madera oscura, usá aceite para diapasón: dos gotitas, un trapo, y sacás lo que sobra. Si es claro y laqueado, ¡alcanza un trapito! ¿Cada cuánto limpiás la tuya?",
 ["ESTO DE TU","COCINA ARRUINA","LA GUITARRA"],"rancio","cocina","¡ESE NO!",
 [(None,120),("oscura",80),("claro",102)],[(None,"señala"),("cocina","susto"),("rancio","explica"),("oscura","explica"),("trapito","festeja"),("Cada cuanto","señala")],
 [("rancio","oscura","SE PONE RANCIO","Y PEGAJOSO"),("oscura","claro","DOS GOTITAS DE","ACEITE PARA DIAPASÓN"),("claro","Cada cuanto","CLARO Y LAQUEADO:","SOLO UN TRAPITO")],
 ("Cada cuanto","¿Cada cuánto","la limpiás?"),"der","barrido","luces","""
    c = P.tramo(t, TT, "x", 2.76, 6) / 6
    b_ = c >= 0.46
    P.tit(tp, w, "¡PUAJ, PEGAJOSO!" if not b_ else "¡COMO NUEVO!", (200, 60, 30) if not b_ else (40, 140, 70), m=40)
    B = (60, 36, 20)
    tp.rect(28, 80, 452, 362, fill=(255, 238, 206))
    y0, y1 = 236, 330
    tp.rect(28, y0, 452, y1, fill=(74, 46, 36) if not b_ else (92, 56, 40), outline=B, w=5)
    if b_:
        g = 40 + ((t * 170) % 460)
        for d in (0, 22):
            a = g + d
            if 34 < a < 430:
                tp.poly([(a, y0 + 4), (a + 10, y0 + 4), (max(32, a - 24), y1 - 4), (max(32, a - 34), y1 - 4)], fill=(134, 88, 62))
    for i in range(5):
        x = 66 + i * 88
        tp.rect(x, y0, x + 8, y1, fill=(220, 224, 232), outline=B, w=2)
    for i in (1, 3):
        tp.circle(26 + 44 + i * 88 - 44 + 40, (y0 + y1) / 2, 9, fill=(240, 236, 222))
    for s in range(6):
        y = y0 + 10 + s * 15
        tp.line([(30, y), (450, y)], 1.6 + s * 0.5, (206, 206, 210))
    if not b_:
        k = min(1, c / 0.3)
        for i, (x, y, r) in enumerate(((116, 262, 22), (170, 296, 26), (236, 268, 24), (300, 300, 22), (356, 262, 20))):
            if k > i / 6:
                e = smooth(min(1, (k - i / 6) * 4))
                tp.ellipse(x - r * 1.3 * e, y - r * 0.7 * e, x + r * 1.3 * e, y + r * 0.7 * e, fill=(214, 190, 60), outline=(150, 126, 30), w=3)
                tp.circle(x - r * 0.5 * e, y - r * 0.2 * e, 4 * e, fill=(250, 240, 160))
        z = P.giro(300 + 6 * math.sin(t * 2), 150, 1, -112)
        tp.poly([z(-24, -20), z(24, -20), z(24, 58), z(-24, 58)], fill=(196, 206, 80), outline=B, w=5)
        tp.poly([z(-24, -20), z(24, -20), z(10, -42), z(10, -60), z(-10, -60), z(-10, -42)], fill=(196, 206, 80), outline=B, w=5)
        tp.poly([z(-24, -2), z(24, -2), z(24, 40), z(-24, 40)], fill=WHITE, outline=B, w=3)
        tp.ellipse(z(0, 19)[0] - 11, z(0, 19)[1] - 8, z(0, 19)[0] + 11, z(0, 19)[1] + 8, fill=(110, 150, 50), outline=B, w=3)
        px, py = z(0, -62)
        tp.line([(px, py), (px - 5, py + 22), (px - 6, 262)], 10, (206, 190, 60))
        for i in range(3):
            q = t * 5 + i * 2.1
            fx, fy = 150 + 70 * math.cos(q * 0.7 + i), 150 + 26 * math.sin(q)
            tp.ellipse(fx - 9, fy - 11, fx - 1, fy - 1, fill=(210, 226, 236), outline=B, w=1.5)
            tp.ellipse(fx + 1, fy - 11, fx + 9, fy - 1, fill=(210, 226, 236), outline=B, w=1.5)
            tp.ellipse(fx - 8, fy - 5, fx + 8, fy + 5, fill=(50, 50, 56))
        tp.line([(376, 104), (430, 158)], 12, (220, 50, 40))
        tp.line([(430, 104), (376, 158)], 12, (220, 50, 40))
    else:
        u = (c - 0.46) / 0.54
        tp.rect(66, 122, 118, 212, fill=(150, 90, 40), outline=B, w=5, r=8)
        tp.rect(80, 100, 104, 124, fill=(50, 46, 50), outline=B, w=4, r=3)
        tp.rect(70, 146, 114, 190, fill=WHITE, outline=B, w=3)
        z = P.giro(92, 176, 0.13, 40)
        tp.text(92, 160, "PARA", "arialblack", 9, B)
        tp.text(92, 174, "DIAPA-", "arialblack", 9, B)
        tp.text(92, 184, "SÓN", "arialblack", 9, B)
        for i in range(2):
            v_ = (t * 0.9 + i * 0.5) % 1
            gx, gy = 158 + i * 26, 124 + 106 * v_
            tp.poly(P.suave([(gx, gy - 12), (gx - 8, gy + 2), (gx, gy + 9), (gx + 8, gy + 2)]), fill=(236, 170, 60), outline=B, w=2)
        tp.text(171, 104, "2 GOTITAS", "arialblack", 15, B)
        x = 300 + 78 * math.sin(t * 3.6)
        tp.line([(x + 26, 236), (min(440, x + 74), 150)], 33, B)
        tp.line([(x + 26, 236), (min(440, x + 74), 150)], 24, (240, 196, 160))
        tp.poly(P.suave([(x - 40, 252), (x - 22, 232), (x + 12, 226), (x + 42, 240), (x + 46, 268), (x + 14, 280), (x - 24, 276)]), fill=(120, 190, 240), outline=B, w=4)
        for i in range(4):
            tp.line([(x + 2 + i * 10, 236), (x - 4 + i * 11, 258)], 12, B)
            tp.line([(x + 2 + i * 10, 236), (x - 4 + i * 11, 258)], 8, (240, 196, 160))
        for i, (sx, sy) in enumerate(((210, 206), (258, 178), (406, 214))):
            r = 7 + 5 * abs(math.sin(t * 4 + i * 1.3))
            tp.poly([(sx, sy - r), (sx + r * 0.28, sy - r * 0.28), (sx + r, sy), (sx + r * 0.28, sy + r * 0.28), (sx, sy + r), (sx - r * 0.28, sy + r * 0.28), (sx - r, sy), (sx - r * 0.28, sy - r * 0.28)], fill=(255, 190, 50))
""",size=66,sfx="boom",tit="Esto de tu cocina arruina la guitarra 🫒🚫🎸",alts=("Por qué no va aceite de oliva en el diapasón","Dos gotitas y un trapo: así se limpia"),
 desc="Los aceites de cocina se ponen rancios, quedan pegajosos y juntan suciedad. Para diapasones de madera sin laca, como palisandro o ébano, van aceites hechos para eso, en poca cantidad. El arce laqueado se limpia con un paño apenas húmedo.",q="¿Cada cuánto limpiás la tuya?",tags="#mantenimiento #diapason #guitarra #tipsdeguitarra #curiosidadesdeguitarra",tt={'x': 'usa aceite'})

v(487,"El rasgueo de la cumbia","lima","reggae",
 "¡La cumbia se toca más con la mano izquierda que con la derecha! La derecha hace: bajo con el pulgar, y dos golpecitos, abajo, arriba. El secreto es la izquierda: apenas suena, aflojás los dedos, ¡y se corta! Chun, taca. Chun, taca. ¿Con qué cumbia vas a probar?",
 ["ASÍ SUENA UNA","CUMBIA EN TU","GUITARRA"],"derecha hace","izquierda","¡LA OTRA MANO!",
 [(None,128),("secreto",98),("Chun",137)],[(None,"señala"),("izquierda","susto"),("derecha hace","explica"),("secreto","explica"),("Chun","festeja"),("Con que","señala")],
 [("derecha hace","secreto","BAJO CON EL PULGAR","+ ABAJO, ARRIBA"),("secreto","Chun","AFLOJÁS LOS DEDOS","Y SE CORTA"),("Chun","Con que","CHUN, TACA,","CHUN, TACA")],
 ("Con que","¿Con qué cumbia","lo probás?"),"izq","circulo","luces","""
    P.tit(tp, w, "CHUN… ¡TACA!", AC, m=45)
    B = (18, 28, 16)
    tp.rect(32, 82, 448, 362, fill=(38, 58, 40))
    p = (t * 1.5) % 1
    act = 0 if p < 0.5 else (1 if p < 0.75 else 2)
    f = (p / 0.5) if act == 0 else ((p - 0.5) / 0.25 if act == 1 else (p - 0.75) / 0.25)
    cols = ((255, 190, 60), (110, 220, 255), (255, 130, 170))
    X = (98, 232, 366)
    for i in range(3):
        on = i == act
        k = 1 + 0.10 * max(0, 1 - f * 2) if on else 1
        x, y = X[i], 156
        r = 56 * k
        tp.rect(x - r, y - r, x + r, y + r, fill=cols[i] if on else (58, 84, 58), outline=cols[i], w=5, r=16)
        c1 = B if on else cols[i]
        if i == 0:
            tp.line([(x - 14, y + 24), (x - 6, y - 8), (x + 8, y - 28)], 25, c1)
            tp.circle(x + 8, y - 28, 12, fill=c1)
            tp.ellipse(x + 1, y - 38, x + 15, y - 24, fill=cols[i] if on else (58, 84, 58))
        else:
            d = 1 if i == 1 else -1
            tp.line([(x, y - 26 * d), (x, y + 8 * d)], 16, c1)
            tp.poly([(x - 22, y + 4 * d), (x + 22, y + 4 * d), (x, y + 32 * d)], fill=c1)
        tp.text(x, 232, ("CHUN", "TA", "CA")[i], "arialblack", 30 if on else 25, cols[i] if on else (150, 180, 150))
    tp.rect(46, 262, 262, 350, fill=(110, 68, 42), outline=B, w=4, r=5)
    for i in range(4):
        tp.line([(80 + i * 56, 264), (80 + i * 56, 348)], 5, (216, 220, 228))
    suena = 1 if (act == 0 and f < 0.7) or (act > 0 and f < 0.45) else 0
    for s in range(6):
        yy = 273 + s * 13.2
        a = 2.4 * suena * math.sin(t * 60 + s)
        if act == 0 and s < 4:
            a = 0
        tp.line([(48, yy), (156, yy + a), (260, yy)], 1.6 + s * 0.4, (240, 220, 170) if a else (190, 190, 186))
    al = 0 if suena else 7
    for j, (s, tr) in enumerate(((1, 2), (3, 1), (4, 1))):
        x, y = 108 + tr * 56 - 28 - 28, 273 + s * 13.2 - al
        if al:
            tp.circle(x + 2, y + al + 3, 12, fill=(74, 46, 32))
        tp.circle(x, y, 13, fill=(240, 196, 160), outline=B, w=4)
    tp.text(356, 284, "IZQUIERDA:", "arialblack", 19, WHITE)
    tp.rect(282, 300, 430, 342, fill=(60, 170, 80) if suena else (210, 60, 70), outline=B, w=4, r=10)
    tp.text(356, 320, "APRETÁ" if suena else "¡SOLTÁ!", "arialblack", 25, WHITE)
""",size=66,sfx="magia",tit="Así suena una cumbia en tu guitarra 💃🎸",alts=("El secreto de la cumbia está en la otra mano","Chun, taca: el rasgueo que hace bailar"),
 desc="Para que un rasgueo suene a cumbia: bajo con el pulgar en el primer tiempo, dos rasgueos cortos (abajo y arriba) en el segundo, y la mano izquierda aflojando la presión para cortar el sonido.",q="¿Con qué cumbia lo vas a probar?",tags="#cumbia #rasgueo #guitarra #clasesdeguitarra #curiosidadesdeguitarra")
