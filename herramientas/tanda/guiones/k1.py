v(512,"El coro de 800 voces que lo despidió","lacre","epica",
 "¡Ochocientas voces lo despidieron cantando! Verdi compuso el coro de los esclavos de Babilonia, inspirado en el Salmo ciento treinta y siete: Va, pensiero. Casi sesenta años después, cuando murió, Milán salió a la calle, y ese mismo coro sonó para él, dirigido por Toscanini. ¿Lo escuchaste alguna vez?",
 ["800 VOCES LO","DESPIDIERON","CANTANDO"],"Verdi","voces","¡OCHOCIENTAS!",
 [(None,108),("esclavos",150),("Milan",98)],[(None,"señala"),("voces","susto"),("Verdi","explica"),("Salmo","explica"),("Milan","festeja"),("escuchaste","señala")],
 [("Verdi","Casi","VERDI, NABUCCO:","EL SALMO 137"),("Casi","ese mismo","MILÁN, 1901:","LA DESPEDIDA"),("ese mismo","escuchaste","VA, PENSIERO,","CON TOSCANINI")],
 ("escuchaste","¿Lo escuchaste","alguna vez?"),"izq","fundido","hojas","""
    k = P.paso(t, TT, "x", dur=0.5)
    B = (52, 26, 22)
    P.tit(tp, w, "800 VOCES" if k > 0.5 else "SALMO 137", (150, 40, 30), m=46)
    if k <= 0.5:
        tp.rect(40, 82, 440, 360, fill=(252, 216, 160))
        tp.circle(352, 128, 27, fill=(250, 176, 88))
        for i in range(5):
            tp.rect(258 + i * 17, 268 - i * 25, 422 - i * 17, 296 - i * 25, fill=(206, 142, 92) if i % 2 else (220, 158, 106), outline=(150, 92, 60), w=3)
        tp.rect(40, 292, 440, 360, fill=(96, 158, 196))
        for i in range(8):
            x = 52 + (i * 67 + t * 16) % 350
            tp.line([(x, 312 + (i % 3) * 16), (x + 16, 307 + (i % 3) * 16), (x + 32, 312 + (i % 3) * 16)], 3, (190, 226, 240))
        tp.poly(P.suave([(44, 296), (120, 280), (212, 288), (250, 304), (180, 322), (44, 318)]), fill=(150, 172, 90), outline=B, w=4)
        # el sauce con las arpas colgadas
        tp.line([(76, 300), (84, 220), (104, 158)], 26, B)
        tp.line([(76, 300), (84, 220), (104, 160)], 17, (134, 88, 56))
        tp.poly(P.suave([(48, 152), (70, 108), (126, 92), (186, 106), (204, 148), (160, 160), (110, 152), (76, 166)]), fill=(112, 150, 78), outline=B, w=4)
        for i in range(8):
            x = 56 + i * 20
            s = 6 * math.sin(t * 1.4 + i * 0.6)
            tp.line([(x, 150), (x + s * 0.4, 186), (x + s, 214 - 12 * (i % 3))], 5, (96, 132, 66))
        for j, (x, y) in enumerate(((146, 196), (190, 184))):
            f = P.giro(x, y - 30, 0.8, 7 * math.sin(t * 1.4 + j))
            tp.line([f(0, 0), f(0, 18)], 3, B)
            tp.poly(P.suave([f(-20, 20), f(-4, 14), f(20, 26), f(16, 40), f(-6, 78), f(-16, 74)]), fill=(240, 190, 80), outline=B, w=4)
            tp.poly(P.suave([f(-11, 28), f(10, 34), f(-6, 64)]), fill=(252, 216, 160), outline=B, w=2)
        for j, (x, c) in enumerate(((150, (178, 84, 62)), (206, (92, 104, 140)))):
            q = 2 * math.sin(t * 1.6 + j)
            tp.poly(P.suave([(x - 24, 312), (x - 20, 284), (x, 268), (x + 20, 284), (x + 28, 312)]), fill=c, outline=B, w=4)
            tp.circle(x + 5, 257 + q, 13, fill=(214, 160, 118), outline=B, w=3)
            tp.poly(P.suave([(x - 10, 262 + q), (x - 11, 244 + q), (x + 6, 238 + q), (x + 19, 250 + q), (x + 4, 252 + q)]), fill=c, outline=B, w=3)
    else:
        tp.rect(40, 82, 440, 360, fill=(116, 34, 42))
        for i in range(6):
            tp.rect(44 + i * 68, 82, 78 + i * 68, 360, fill=(134, 44, 52))
        n = 0
        ap = min(1, (t - TT["x"]) / 2.4) if TT else 1
        for f in range(4):
            y = 126 + f * 50
            m_ = 7 + (f % 2)
            for i in range(m_):
                x = 172 + (i - 0) * 36 - (18 if f % 2 else 0)
                n += 1
                if n / 30.0 > ap + 0.03 or x > 420:
                    continue
                c = ((40, 44, 70), (90, 30, 60), (50, 70, 60))[(i + f) % 3]
                tp.poly([(x - 17, y + 46), (x - 14, y + 20), (x + 14, y + 20), (x + 17, y + 46)], fill=c, outline=B, w=3)
                tp.circle(x, y, 15, fill=((236, 190, 150), (214, 160, 118), (246, 208, 172))[(i * 2 + f) % 3], outline=B, w=3)
                tp.poly(P.suave([(x - 15, y - 1), (x - 13, y - 13), (x, y - 17), (x + 13, y - 13), (x + 15, y - 1), (x + 6, y - 8), (x - 6, y - 8)]), fill=((50, 34, 28), (120, 80, 40), (190, 190, 196))[(i + 2 * f) % 3])
                a = 3 + 3.2 * abs(math.sin(t * 5 + f * 0.4))
                tp.ellipse(x - 4, y + 6 - a * 0.6, x + 4, y + 6 + a * 0.6, fill=(120, 24, 34))
        d = 36 * math.sin(t * 3)
        P.monigote(tp, 88, 356, 1.18, (30, 30, 42), pelo=(60, 50, 50), brazos=(74 + d * 0.5, 116 + d), pant=(24, 24, 34))
        tp.poly([(82, 234), (94, 234), (99, 239), (88, 237), (77, 239)], fill=(60, 50, 50))
        q = math.radians(116 + d)
        hx, hy = 88 + 1.18 * (18 + 36 * math.sin(q)), 356 - 1.18 * 84 + 1.18 * 36 * math.cos(q)
        tp.line([(hx, hy), (hx + 26, hy - 26)], 4, WHITE)
        P.notas(tp, t, 60, 150, 200, 100, 3, (255, 214, 120), 0.8)
""",size=68,sfx="chime",tit="800 voces lo despidieron cantando 🎶🇮🇹",alts=("El coro que nació de un salmo","La despedida más emocionante de la ópera"),
 desc="Va, pensiero, de la ópera Nabucco (1842), evoca el Salmo 137: los desterrados junto a los ríos de Babilonia. En 1901, unas 800 voces dirigidas por Toscanini la cantaron en Milán para despedir a Giuseppe Verdi.",q="¿Lo escuchaste alguna vez?",tags="#verdi #vapensiero #opera #salmos #curiosidadesdeguitarra",tt={"x":"ese mismo coro"})

v(513,"Se quedó sin canciones e inventó un himno","naranja","rock",
 "¡Se quedó sin canciones frente a una multitud, e improvisó un himno! Richie Havens abrió Woodstock porque los demás músicos no podían llegar: la ruta estaba tapada de autos. Le pedían que siguiera, y siguiera. Cuando ya no tenía más temas, repitió una sola palabra: ¡Freedom, libertad! ¿Qué habrías cantado vos?",
 ["SE QUEDÓ SIN","CANCIONES E","INVENTÓ UN HIMNO"],"Richie","canciones","¡SIN TEMAS!",
 [(None,110),("ruta",106),("Freedom",84)],[(None,"señala"),("canciones","susto"),("Richie","explica"),("ruta","explica"),("Freedom","festeja"),("habrias","señala")],
 [("Richie","Le pedian","RICHIE HAVENS","ABRIÓ WOODSTOCK"),("Le pedian","repitio","NO LLEGABA NADIE:","¡SEGUÍ TOCANDO!"),("repitio","habrias","IMPROVISÓ","FREEDOM")],
 ("habrias","¿Qué habrías","cantado vos?"),"der","barrido","notas","""
    k = P.paso(t, TT, "x", dur=0.35)
    B = (52, 30, 18)
    P.tit(tp, w, "¡FREEDOM!" if k > 0.5 else "¡SEGUÍ TOCANDO!", AC, m=43)
    tp.rect(28, 82, 452, 362, fill=(255, 222, 170))
    tp.circle(396, 118, 24, fill=(255, 190, 90))
    tp.poly([(28, 264)] + [(28 + i * 10.6, 200 + 14 * math.sin(i * 0.36 + 2.2)) for i in range(41)] + [(452, 264)], fill=(166, 190, 110))
    for f in range(3):
        for i in range(17):
            x = 42 + i * 25 + (12 if f % 2 else 0)
            y = 222 + f * 15 + 2.5 * math.sin(t * 6 + i + f)
            if x < 446:
                tp.circle(x, y, 8, fill=((206, 90, 70), (90, 130, 180), (240, 190, 90), (120, 90, 140))[(i * 3 + f) % 4])
                tp.circle(x, y - 6, 4.5, fill=((236, 190, 150), (180, 120, 84))[(i + f) % 2])
    tp.rect(28, 326, 452, 362, fill=(150, 96, 58))
    for i in range(7):
        tp.line([(40 + i * 64, 328), (32 + i * 66, 360)], 3, (120, 74, 44))
    # Richie Havens sentado
    x, y = 150, 336
    v_ = 11 if k > 0.5 else 8
    tp.rect(x - 30, y - 60, x + 30, y - 50, fill=(120, 70, 40), outline=B, w=4)
    for d in (-1, 1):
        tp.line([(x + d * 22, y - 50), (x + d * 28, y + 8)], 7, B)
    pi = 6 * abs(math.sin(t * v_ * 0.5))
    for d, px in ((-1, -34), (1, 40)):
        tp.line([(x + d * 12, y - 62), (x + px, y - 46), (x + px + d * 2, y - 4 - (pi if d > 0 else 0))], 22, B)
        tp.line([(x + d * 12, y - 62), (x + px, y - 46), (x + px + d * 2, y - 6 - (pi if d > 0 else 0))], 14, (236, 226, 204))
        tp.poly([(x + px - 10, y - 8 - (pi if d > 0 else 0)), (x + px + 16, y - 8 - (pi if d > 0 else 0)), (x + px + 18, y + 4 - (pi if d > 0 else 0)), (x + px - 10, y + 4 - (pi if d > 0 else 0))], fill=(120, 76, 46), outline=B, w=3)
    tp.poly(P.suave([(x - 40, y - 58), (x - 38, y - 128), (x - 16, y - 146), (x + 16, y - 146), (x + 38, y - 128), (x + 42, y - 58)]), fill=(240, 130, 40), outline=B, w=5)
    q = 3 * math.sin(t * v_ * 0.5)
    tp.circle(x + q, y - 170, 27, fill=(134, 86, 58), outline=B, w=4)
    tp.poly(P.suave([(x - 28 + q, y - 168), (x - 24 + q, y - 196), (x + q, y - 204), (x + 24 + q, y - 196), (x + 28 + q, y - 168), (x + 14 + q, y - 182), (x - 14 + q, y - 182)]), fill=(34, 26, 26))
    tp.poly(P.suave([(x - 25 + q, y - 166), (x - 20 + q, y - 140), (x + q, y - 128), (x + 20 + q, y - 140), (x + 25 + q, y - 166), (x + 10 + q, y - 160), (x - 10 + q, y - 160)]), fill=(34, 26, 26))
    bo = 3 + (6 if k > 0.5 else 3) * abs(math.sin(t * 6))
    tp.ellipse(x - 7 + q, y - 154 - bo * 0.5, x + 7 + q, y - 154 + bo * 0.8, fill=(170, 60, 60))
    for d in (-1, 1):
        tp.line([(x + d * 10 - 5 + q, y - 172), (x + d * 10 + 5 + q, y - 172)], 3, B)
    guitar(tp, x + 4, y - 92, 0.36, 68, "acustica")
    a = 13 * math.sin(t * v_ * 1.6)
    tp.line([(x - 34, y - 122), (x - 58, y - 92), (x - 14, y - 84 + a)], 21, B)
    tp.line([(x - 34, y - 122), (x - 58, y - 92), (x - 16, y - 84 + a)], 13, (240, 130, 40))
    tp.circle(x - 10, y - 84 + a, 9, fill=(134, 86, 58), outline=B, w=3)
    # la lista de temas se termina
    if k <= 0.5:
        g = P.giro(346, 212, 1, 5 + 1.5 * math.sin(t * 2))
        tp.poly([g(-74, -104), g(74, -104), g(74, 112), g(-74, 112)], fill=(255, 252, 240), outline=B, w=5)
        tp.text(*g(0, -80), "TEMAS", "arialblack", 26, AC)
        c = 6 * max(0, min(1, (t - 2.0) / max(0.5, TT["x"] - 3.4))) if TT else (t * 1.6) % 7
        for i in range(6):
            yy = -48 + i * 28
            tp.line([g(-54, yy), g(30 + 20 * ((i * 7) % 3) / 2, yy)], 7, (190, 176, 160))
            if c > i:
                z = min(1, c - i)
                tp.line([g(-62, yy + 5), g(-62 + 124 * z, yy + 5 - 10 * z)], 6, (214, 50, 50))
    else:
        z = 1 + 0.07 * math.sin(t * 12)
        P.rayos(tp, 340, 190, 92, 108, 16, AC, t, 6)
        tp.poly(P.suave([(340 - 92 * z, 190), (340 - 66 * z, 190 - 52 * z), (340, 190 - 64 * z), (340 + 66 * z, 190 - 52 * z), (340 + 92 * z, 190), (340 + 66 * z, 190 + 52 * z), (340, 190 + 64 * z), (340 - 66 * z, 190 + 52 * z)]), fill=WHITE, outline=B, w=5)
        tp.text(340, 178, "LIBERTAD,", "arialblack", 23, AC)
        tp.text(340, 210, "LIBERTAD…", "arialblack", 23, AC)
""",size=68,sfx="boom",tit="Se quedó sin temas… e inventó un himno ✊🎸",alts=("Así nació Freedom, en vivo y sin ensayo","El que abrió Woodstock por casualidad"),
 desc="Richie Havens abrió Woodstock en agosto de 1969 porque los otros músicos estaban atascados en el tránsito. Después de varios bises se quedó sin temas e improvisó Freedom sobre un viejo spiritual.",q="¿Qué habrías cantado vos?",tags="#woodstock #richiehavens #guitarra #improvisacion #curiosidadesdeguitarra",tt={"x":"Freedom"})

v(514,"El primer cantante latino en el Madison","oro","pop",
 "¡Un chico de Valentín Alsina fue el primer cantante latino en el Madison Square Garden! Era Sandro, el once de abril de mil novecientos setenta, en la sala Felt Forum. ¡Y el show salió por satélite! ¿Y cómo había empezado? Con una guitarra, imitando a Elvis. ¿Cuál es tu tema preferido de él?",
 ["UN ARGENTINO,","EL PRIMERO EN","EL MADISON"],"Era Sandro","Madison","¡EL PRIMERO!",
 [(None,147),("satelite",78),("empezado",96)],[(None,"señala"),("Madison","susto"),("Era Sandro","explica"),("satelite","festeja"),("empezado","explica"),("preferido","señala")],
 [("Era Sandro","el show","SANDRO, FELT FORUM,","11 DE ABRIL DE 1970"),("el show","empezado","TRANSMITIDO","POR SATÉLITE"),("empezado","preferido","EMPEZÓ IMITANDO","A ELVIS")],
 ("preferido","¿Cuál es tu","tema preferido?"),"izq","circulo","luces","""
    k = P.fase(t, TT, ("sat", "gui"), 1.8)
    B = (40, 26, 10)
    P.tit(tp, w, ("¡HOY, SANDRO!", "¡POR SATÉLITE!", "IMITABA A ELVIS")[k], AC, m=42)
    tp.rect(34, 82, 446, 360, fill=((30, 26, 66), (18, 20, 50), (74, 34, 60))[k])
    if k == 0:
        for i, (x, h) in enumerate(((36, 120), (84, 176), (354, 168), (402, 128))):
            tp.rect(x, 332 - h, x + 42, 332, fill=(50, 44, 100))
            for a in range(2):
                for b in range(h // 26 - 1):
                    tp.rect(x + 8 + a * 16, 340 - h + b * 26, x + 17 + a * 16, 352 - h + b * 26, fill=(255, 220, 120) if (i + a * 2 + b + int(t * 1.5)) % 4 else (80, 72, 130))
        tp.rect(34, 330, 446, 360, fill=(70, 64, 92))
        tp.poly([(150, 178), (330, 178), (356, 346), (124, 346)], fill=(255, 224, 140))
        tp.rect(92, 92, 388, 180, fill=(196, 34, 56), outline=B, w=5, r=8)
        tp.rect(106, 106, 374, 166, fill=(255, 250, 232), outline=B, w=3)
        tp.text(240, 120, "MADISON SQUARE GARDEN", "arialblack", 16, B)
        tp.text(240, 148, "SANDRO", "arialblack", 32, (196, 34, 56))
        for i in range(12):
            for y in (99, 173):
                tp.circle(108 + i * 24, y, 4.2, fill=(255, 240, 170) if (i + int(t * 6)) % 2 else (240, 150, 60))
    if k == 1:
        for i in range(22):
            tp.circle(40 + (i * 79) % 400, 90 + (i * 47) % 150, 1.6 + (i + int(t * 3)) % 3 * 0.6, fill=(230, 230, 255))
        tp.poly([(34, 360)] + [(34 + i * 10.3, 306 - 46 * math.sin(math.pi * i / 40)) for i in range(41)] + [(446, 360)], fill=(60, 130, 200), outline=B, w=4)
        tp.poly(P.suave([(150, 290), (196, 268), (230, 280), (214, 306), (240, 326), (226, 356), (190, 356), (180, 320), (152, 312)]), fill=(110, 180, 90))
        f = P.giro(240, 142 + 4 * math.sin(t * 2), 1, -14 + 4 * math.sin(t))
        for d in (-1, 1):
            tp.poly([f(d * 26, -15), f(d * 84, -15), f(d * 84, 15), f(d * 26, 15)], fill=(70, 120, 220), outline=B, w=4)
            for i in range(3):
                tp.line([f(d * (40 + i * 15), -14), f(d * (40 + i * 15), 14)], 3, (170, 200, 250))
        tp.poly([f(-24, -22), f(24, -22), f(24, 22), f(-24, 22)], fill=(220, 220, 230), outline=B, w=4)
        tp.poly(P.suave([f(-16, 24), f(16, 24), f(9, 38), f(-9, 38)]), fill=(250, 210, 90), outline=B, w=3)
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            r = 34 + 74 * u
            tp.arc(240, 176, r, 52, 128, 5, AC)
        for i, x in enumerate((84, 240, 396)):
            y = 318 - (22 if i == 1 else 0)
            tp.rect(x - 32, y - 24, x + 32, y + 24, fill=(120, 72, 44), outline=B, w=4, r=6)
            tp.rect(x - 25, y - 18, x + 25, y + 18, fill=(196, 226, 240), outline=B, w=2, r=4)
            s = 2.5 * math.sin(t * 6)
            tp.rect(x - 6 + s, y - 4, x + 6 + s, y + 17, fill=(210, 30, 50))
            tp.circle(x + s, y - 9, 6, fill=(236, 190, 150))
            tp.ellipse(x - 7 + s, y - 17, x + 7 + s, y - 8, fill=(26, 20, 24))
    if k != 1:
        # Sandro
        s = math.sin(t * 6.4)
        x, y = 240 + 4 * s, 352
        z = 1.2 if k == 0 else 1.42
        bata = (210, 30, 50) if k == 0 else (60, 90, 190)
        if k == 2:
            for i in range(3):
                x0 = 110 + i * 130
                tp.poly([(x0 - 10, 82), (x0 + 10, 82), (x0 + 50, 360), (x0 - 50, 360)], fill=(104, 50, 80))
            tp.rect(34, 344, 446, 360, fill=(140, 86, 54))
        for d in (-1, 1):
            tp.line([(x + d * 11, y - 50 * z), (x + d * 22 - 12 * s, y - 26 * z), (x + d * 19, y - 3)], 21, B)
            tp.line([(x + d * 11, y - 50 * z), (x + d * 22 - 12 * s, y - 26 * z), (x + d * 19, y - 5)], 14, (34, 30, 44))
        tp.poly(P.suave([(x - 27 * z, y - 96 * z), (x + 27 * z, y - 96 * z), (x + 24 * z + 5 * s, y - 34 * z), (x - 24 * z + 5 * s, y - 34 * z)]), fill=bata, outline=B, w=5)
        tp.poly([(x - 11 * z, y - 98 * z), (x + 11 * z, y - 98 * z), (x, y - 66 * z)], fill=(236, 190, 150), outline=B, w=3)
        tp.circle(x, y - 118 * z, 21 * z, fill=(236, 190, 150), outline=B, w=4)
        tp.poly(P.suave([(x - 23 * z, y - 104 * z), (x - 25 * z, y - 130 * z), (x - 6 * z, y - 146 * z), (x + 20 * z, y - 140 * z), (x + 25 * z, y - 122 * z), (x + 23 * z, y - 104 * z), (x + 17 * z, y - 122 * z), (x - 4 * z, y - 128 * z), (x - 17 * z, y - 120 * z)]), fill=(24, 18, 24), outline=B, w=2)
        for d in (-1, 1):
            tp.circle(x + d * 7 * z, y - 117 * z, 2.6 * z, fill=B)
        a = 3 + 3 * abs(math.sin(t * 5))
        tp.ellipse(x - 5, y - 107 * z - a * 0.6, x + 5, y - 107 * z + a * 0.6, fill=(150, 40, 50))
        if k == 0:
            tp.line([(x + 24 * z, y - 88 * z), (x + 42 * z, y - 72 * z), (x + 17 * z, y - 96 * z)], 17, B)
            tp.line([(x + 24 * z, y - 88 * z), (x + 42 * z, y - 72 * z), (x + 18 * z, y - 95 * z)], 10, bata)
            tp.circle(x + 15 * z, y - 99 * z, 8, fill=(236, 190, 150), outline=B, w=3)
            tp.line([(x + 15 * z, y - 99 * z), (x + 8 * z, y - 105 * z)], 9, (70, 70, 80))
            tp.line([(x - 24 * z, y - 88 * z), (x - 48 * z, y - 104 * z - 6 * s), (x - 56 * z, y - 128 * z - 8 * s)], 17, B)
            tp.line([(x - 24 * z, y - 88 * z), (x - 48 * z, y - 104 * z - 6 * s), (x - 56 * z, y - 127 * z - 8 * s)], 10, bata)
            tp.circle(x - 57 * z, y - 131 * z - 8 * s, 8, fill=(236, 190, 150), outline=B, w=3)
            for i in range(4):
                u = (t * 0.6 + i * 0.25) % 1
                d = 1 if i % 2 else -1
                rx, ry = 240 + d * (176 - 96 * u), 340 - 210 * u * (1 - u) * 1.5
                tp.line([(rx, ry), (rx + d * 14, ry + 14)], 4, (60, 150, 80))
                tp.circle(rx, ry, 8, fill=(230, 40, 70), outline=B, w=2)
        else:
            guitar(tp, x + 6, y - 66 * z, 0.36, 66, "acustica")
            tp.line([(x - 26 * z, y - 88 * z), (x - 44 * z, y - 64 * z), (x - 8, y - 62 * z + 12 * s)], 18, B)
            tp.line([(x - 26 * z, y - 88 * z), (x - 44 * z, y - 64 * z), (x - 10, y - 62 * z + 12 * s)], 11, bata)
            tp.circle(x - 6, y - 62 * z + 12 * s, 9, fill=(236, 190, 150), outline=B, w=3)
            P.notas(tp, t, 60, 130, 300, 120, 3, AC, 0.9)
            P.notas(tp, t + 0.5, 360, 420, 300, 120, 3, AC, 0.9)
""",size=70,sfx="magia",tit="El argentino que llegó primero al Madison 🌹🎤",alts=("De Valentín Alsina al Madison Square Garden","Sandro y el show por satélite"),
 desc="El 11 de abril de 1970, Sandro cantó en el Felt Forum, la sala del Madison Square Garden, en Nueva York, en un show transmitido por satélite. Fue el primer cantante latinoamericano en hacerlo.",q="¿Cuál es tu tema preferido de Sandro?",tags="#sandro #musicaargentina #madisonsquaregarden #baladas #curiosidadesdeguitarra",tt={"sat":"satelite","gui":"una guitarra"})

v(515,"El lunar de Cielito lindo","verde","vals",
 "¡El lunar de Cielito lindo habría existido de verdad! Quirino Mendoza la escribió en mil ochocientos ochenta y dos. Y cuentan que era para su esposa, que tenía un lunar junto a la boca. Más de cien años después, la canta una cancha entera: ¡ay, ay, ay, ay! ¿La cantaste alguna vez?",
 ["EL LUNAR DE","CIELITO LINDO","EXISTIÓ"],"Quirino","lunar","¡ESE LUNAR!",
 [(None,116),("esposa",142),("cancha",103)],[(None,"señala"),("lunar","susto"),("Quirino","explica"),("esposa","explica"),("cancha","festeja"),("cantaste","señala")],
 [("Quirino","cuentan","QUIRINO MENDOZA,","MÉXICO, 1882"),("cuentan","Mas de","PARA SU ESPOSA,","SEGÚN SE CUENTA"),("Mas de","cantaste","HOY LA CANTA","TODA LA CANCHA")],
 ("cantaste","¿La cantaste","alguna vez?"),"der","persiana","hojas","""
    k = P.paso(t, TT, "x", dur=0.4)
    B = (30, 44, 34)
    P.tit(tp, w, "¡AY, AY, AY, AY!" if k > 0.5 else "ESE LUNAR", AC, m=42)
    if k <= 0.5:
        tp.rect(28, 82, 452, 362, fill=(255, 230, 190))
        for i in range(9):
            x = 32 + i * 47
            c = ((230, 70, 110), (250, 180, 50), (70, 170, 200), (130, 190, 80))[i % 4]
            s = 3 * math.sin(t * 2.6 + i)
            tp.poly([(x, 84), (x + 42, 84), (x + 42 + s, 112), (x + 31 + s, 105), (x + 21 + s, 114), (x + 11 + s, 105), (x + s, 112)], fill=c)
        x, y = 288, 214 + 2 * math.sin(t * 2)
        pe = (44, 30, 32)
        for d in (-1, 1):
            q = 3 * math.sin(t * 2 + d)
            for i in range(6):
                tp.circle(x + d * (72 + 6 * math.sin(i * 0.8)) + q * i * 0.3, y + 4 + i * 21, 17 - i * 0.8, fill=pe, outline=B, w=3)
            tp.circle(x + d * 74 + q * 2, y + 130 - 6, 11, fill=(230, 60, 90), outline=B, w=3)
        tp.poly(P.suave([(x - 84, 360), (x - 62, y + 98), (x, y + 84), (x + 62, y + 98), (x + 84, 360)]), fill=(220, 50, 80), outline=B, w=5)
        tp.poly(P.suave([(x - 34, y + 92), (x, y + 122), (x + 34, y + 92), (x + 24, y + 78), (x - 24, y + 78)]), fill=(232, 180, 140), outline=B, w=4)
        tp.circle(x, y + 8, 74, fill=(232, 180, 140), outline=B, w=5)
        tp.poly(P.suave([(x - 77, y + 10), (x - 70, y - 48), (x, y - 78), (x + 70, y - 48), (x + 77, y + 10), (x + 52, y - 24), (x, y - 46), (x - 52, y - 24)]), fill=pe, outline=B, w=3)
        tp.line([(x, y - 74), (x, y - 46)], 3, (110, 80, 80))
        for i in range(5):
            a = i * 2 * math.pi / 5 + 0.3 * math.sin(t)
            tp.circle(x + 52 + 13 * math.cos(a), y - 50 + 13 * math.sin(a), 9, fill=(255, 120, 150), outline=B, w=2)
        tp.circle(x + 52, y - 50, 8, fill=(255, 214, 90), outline=B, w=2)
        ci = (t % 3.2) > 3.0
        for d in (-1, 1):
            if ci:
                tp.line([(x + d * 28 - 12, y + 2), (x + d * 28 + 12, y + 2)], 5, B)
            else:
                tp.ellipse(x + d * 28 - 12, y - 10, x + d * 28 + 12, y + 12, fill=WHITE, outline=B, w=3)
                tp.circle(x + d * 28, y + 2, 7, fill=(70, 44, 30))
                tp.circle(x + d * 28 + 2, y - 1, 2.4, fill=WHITE)
            tp.line([(x + d * 14, y - 20), (x + d * 28, y - 25), (x + d * 43, y - 19)], 5, pe)
            tp.circle(x + d * 46, y + 28, 10, fill=(244, 150, 130))
        tp.poly(P.suave([(x - 21, y + 42), (x - 8, y + 36), (x, y + 39), (x + 8, y + 36), (x + 21, y + 42), (x, y + 56)]), fill=(210, 40, 70), outline=B, w=3)
        lx, ly = x + 34, y + 47
        z = 1 + 0.25 * math.sin(t * 5)
        tp.circle(lx, ly, 5.4, fill=(50, 26, 22))
        P.rayos(tp, lx, ly, 11 * z + 2, 21 * z, 8, AC, t, 4)
        guitar(tp, 96, 286, 0.44, -12 + 3 * math.sin(t * 4), "acustica")
        for i in range(3):
            u = (t * 0.5 + i / 3) % 1
            P.corazon(tp, 130 + 26 * i + 7 * math.sin(u * 8), 226 - 86 * u, 9 + 5 * u, (230, 60, 90))
    else:
        tp.rect(28, 82, 452, 362, fill=(150, 206, 240))
        for f in range(5):
            y = 134 + f * 27
            tp.poly([(28, y - 8), (452, y - 8), (452, y + 22), (28, y + 22)], fill=((110, 120, 140), (126, 136, 156))[f % 2])
            for i in range(16):
                x = 42 + i * 26.4
                o = max(0, math.sin(t * 4.2 - i * 0.42))
                c = ((30, 130, 70), WHITE, (206, 40, 50))[(i + f) % 3]
                yy = y - 9 * o
                if o > 0.3:
                    for d in (-1, 1):
                        tp.line([(x + d * 6, yy + 4), (x + d * 10, yy - 12)], 4, (222, 170, 130))
                tp.rect(x - 8, yy, x + 8, yy + 18, fill=c, r=4)
                tp.circle(x, yy - 5, 6.5, fill=((232, 184, 146), (200, 146, 106))[(i * 3 + f) % 2])
        tp.rect(28, 272, 452, 362, fill=(84, 170, 84))
        for i in range(4):
            tp.rect(28 + i * 106, 272, 81 + i * 106, 362, fill=(96, 184, 94))
        tp.line([(28, 276), (452, 276)], 5, WHITE)
        tp.arc(240, 362, 60, 180, 360, 5, WHITE)
        n = int(t * 1.9) % 5
        for i in range(4):
            if i < n:
                x = 82 + i * 105
                z = 1 + 0.12 * math.sin(t * 9 + i)
                tp.rect(x - 38, 294 - 6 * (i % 2), x + 38, 344 - 6 * (i % 2), fill=WHITE, outline=B, w=4, r=14)
                tp.text(x, 319 - 6 * (i % 2), "¡AY!", "arialblack", 29 * z, AC)
""",size=68,sfx="chime",tit="El lunar de Cielito lindo habría existido 💋🇲🇽",alts=("¿De quién era ese lunar?","La canción de 1882 que canta la cancha"),
 desc="Cielito lindo se le atribuye al mexicano Quirino Mendoza y Cortés, que la habría escrito en 1882. Según se cuenta, el lunar junto a la boca era el de su esposa. Hoy es el canto de la hinchada mexicana.",q="¿La cantaste alguna vez?",tags="#cielitolindo #mexico #mariachi #cancionero #curiosidadesdeguitarra",tt={"x":"cancha"})

v(516,"La chica de Ipanema fue a juicio","azul","bossa",
 "¡La chica de Ipanema existe, y fue a juicio por usar ese nombre! Se llama Helô Pinheiro. De adolescente pasaba por el bar donde se juntaban Jobim y Vinicius. Décadas después le puso Garota de Ipanema a su negocio, los herederos la demandaron, ¡y ganó ella! ¿Te escribieron una canción alguna vez?",
 ["LA CHICA DE","IPANEMA FUE","A JUICIO"],"Helo","juicio","¡A JUICIO!",
 [(None,92),("bar",102),("Decadas",147)],[(None,"señala"),("juicio","susto"),("Helo","explica"),("bar","explica"),("gano","festeja"),("escribieron","señala")],
 [("Helo","Decadas","HELÔ PINHEIRO,","RÍO DE JANEIRO"),("Decadas","demandaron","LE PUSO ESE NOMBRE","A SU NEGOCIO"),("demandaron","escribieron","LA DEMANDARON…","¡Y GANÓ ELLA!")],
 ("escribieron","¿Te escribieron","una canción?"),"izq","circulo","notas","""
    k = P.fase(t, TT, ("neg", "gan"), 1.8)
    B = (26, 40, 64)
    P.tit(tp, w, ("PASABA POR EL BAR", "SU NEGOCIO", "¡GANÓ ELLA!")[k], AC, m=(37, 44, 44)[k])
    tp.rect(28, 82, 452, 362, fill=(255, 226, 180) if k == 0 else (214, 232, 250))

    def ella(x, y, z, anda):
        s = math.sin(t * 5.2) if anda else 0
        for d in (-1, 1):
            f = d * 15 * s
            tp.line([(x + d * 5 * z, y - 50 * z), (x + f * 0.6 * z, y - 26 * z), (x + f * z, y - 2)], 13 * z, B)
            tp.line([(x + d * 5 * z, y - 50 * z), (x + f * 0.6 * z, y - 26 * z), (x + f * z, y - 3)], 8 * z, (222, 160, 116))
        q = 3 * s
        tp.poly(P.suave([(x - 26 * z, y - 126 * z), (x - 20 * z, y - 146 * z), (x, y - 152 * z), (x + 20 * z, y - 146 * z), (x + 26 * z, y - 126 * z), (x + 24 * z + q, y - 84 * z), (x - 24 * z + q, y - 84 * z)]), fill=(104, 62, 36), outline=B, w=4)
        tp.poly(P.suave([(x - 15 * z, y - 100 * z), (x + 15 * z, y - 100 * z), (x + 13 * z + q, y - 74 * z), (x + 26 * z + q, y - 40 * z), (x - 26 * z + q, y - 40 * z), (x - 13 * z + q, y - 74 * z)]), fill=(250, 200, 60), outline=B, w=4)
        for i in range(5):
            tp.circle(x - 14 * z + q + i * 7 * z, y - (52 if i % 2 else 64) * z, 3 * z, fill=(240, 100, 80))
        for d in (-1, 1):
            a = d * 13 * s
            tp.line([(x + d * 16 * z, y - 93 * z), (x + d * 25 * z + a * 0.5, y - 74 * z), (x + d * 24 * z + a, y - 56 * z)], 11 * z, B)
            tp.line([(x + d * 16 * z, y - 93 * z), (x + d * 25 * z + a * 0.5, y - 74 * z), (x + d * 24 * z + a, y - 57 * z)], 6 * z, (222, 160, 116))
        tp.circle(x, y - 122 * z, 20 * z, fill=(222, 160, 116), outline=B, w=4)
        tp.poly(P.suave([(x - 21 * z, y - 120 * z), (x - 16 * z, y - 142 * z), (x + 10 * z, y - 143 * z), (x + 21 * z, y - 122 * z), (x + 6 * z, y - 134 * z)]), fill=(104, 62, 36))
        for d in (-1, 1):
            tp.circle(x + d * 7 * z, y - 121 * z, 2.6 * z, fill=B)
        tp.arc(x, y - 118 * z, 8 * z, 30, 150, 3, (180, 50, 60))
    if k == 0:
        tp.circle(236, 150, 30, fill=(255, 176, 90))
        tp.poly(P.suave([(150, 214), (190, 168), (214, 162), (236, 200), (262, 214)]), fill=(104, 140, 130))
        tp.poly([(262, 214)] + [(262 + i * 9.5, 212 - 26 * math.sin(math.pi * min(1, i / 9)) ** 0.8 + (0 if i < 9 else 0) - (24 * math.sin((i - 9) * 0.26) if i > 9 else 0)) for i in range(21)] + [(452, 214)], fill=(126, 160, 144))
        tp.rect(28, 212, 452, 262, fill=(84, 170, 210))
        for i in range(6):
            x = 40 + (i * 80 + t * 14) % 390
            tp.line([(x, 228 + (i % 2) * 16), (x + 14, 224 + (i % 2) * 16), (x + 26, 228 + (i % 2) * 16)], 3, WHITE)
        tp.rect(28, 260, 452, 304, fill=(250, 226, 170))
        tp.rect(28, 302, 452, 362, fill=(236, 232, 224))
        for i in range(9):
            x = 28 + (i * 60 - t * 48) % 480
            pts = [(x + a, 332 + 13 * math.sin(a * 0.105)) for a in range(0, 61, 6)]
            pts = [(max(32, min(448, a)), b) for a, b in pts]
            tp.line(pts, 11, (64, 70, 84))
        # la mesa del bar
        for x in (64, 158):
            tp.rect(x - 5, 250, x + 5, 330, fill=(120, 74, 44))
        for i, (x, pe, ro) in enumerate(((70, (70, 46, 32), (90, 140, 200)), (152, (200, 200, 206), (244, 244, 248)))):
            tp.poly(P.suave([(x - 24, 306), (x - 22, 252), (x, 240), (x + 22, 252), (x + 24, 306)]), fill=ro, outline=B, w=4)
            tp.circle(x + 3, 224, 19, fill=(236, 190, 150), outline=B, w=4)
            tp.poly(P.suave([(x - 17, 224), (x - 17, 206), (x, 200), (x + 20, 206), (x + 21, 218), (x + 4, 212), (x - 8, 214)]), fill=pe)
            for d in (3, 14):
                tp.circle(x + d, 224, 2.6, fill=B)
            if i:
                tp.line([(x - 3, 217), (x + 20, 217)], 3, B)
        tp.poly([(44, 274), (180, 274), (190, 288), (34, 288)], fill=(170, 104, 60), outline=B, w=4)
        tp.rect(106, 288, 118, 340, fill=(120, 74, 44), outline=B, w=3)
        for x in (94, 126):
            tp.poly([(x - 7, 248), (x + 7, 248), (x + 5, 274), (x - 5, 274)], fill=(255, 210, 90), outline=B, w=3)
        P.notas(tp, t, 90, 180, 196, 96, 3, AC, 0.8)
        ella(338, 344, 1.18, True)
    else:
        tp.rect(28, 322, 452, 362, fill=(206, 200, 200))
        tp.rect(44, 138, 330, 332, fill=(255, 244, 224), outline=B, w=5)
        tp.rect(36, 100, 338, 150, fill=(40, 130, 200), outline=B, w=5, r=6)
        tp.text(187, 125, "GAROTA DE IPANEMA", "arialblack", 22, WHITE)
        for i in range(8):
            x = 40 + i * 37
            tp.poly([(x, 150), (x + 37, 150), (x + 37, 170), (x + 18, 180), (x, 170)], fill=(250, 120, 90) if i % 2 else WHITE, outline=B, w=3)
        tp.rect(60, 194, 224, 306, fill=(190, 226, 246), outline=B, w=4)
        for i, c in enumerate(((250, 200, 60), (240, 100, 120), (80, 180, 160))):
            x = 90 + i * 51
            tp.line([(x - 13, 208), (x + 13, 208)], 3, B)
            tp.poly(P.suave([(x - 10, 212), (x + 10, 212), (x + 8, 234), (x + 18, 272), (x - 18, 272), (x - 8, 234)]), fill=c, outline=B, w=3)
        tp.rect(244, 196, 314, 332, fill=(150, 92, 56), outline=B, w=4)
        tp.circle(302, 268, 5, fill=(250, 210, 90))
        ella(384, 350, 1.2, False)
        if k == 2:
            g = P.giro(210, 250, 1, -10 - 26 * abs(math.sin(t * 4)))
            tp.rect(150, 300, 270, 318, fill=(110, 66, 40), outline=B, w=5, r=5)
            tp.line([g(20, 0), g(110, -8)], 16, B)
            tp.line([g(20, 0), g(108, -8)], 9, (190, 120, 70))
            tp.poly([g(-26, -40), g(26, -40), g(26, 40), g(-26, 40)], fill=(160, 96, 56), outline=B, w=5)
            for q in (-28, 28):
                tp.line([g(-27, q), g(27, q)], 6, (240, 200, 90))
            P.rayos(tp, 384, 200, 56, 72, 14, (250, 190, 40), t, 6)
        elif k == 1:
            for i in range(3):
                u = (t * 0.7 + i / 3) % 1
                P.corazon(tp, 366 + 20 * i, 170 - 60 * u, 8, (240, 90, 110))
""",size=68,sfx="buzz",tit="La chica de Ipanema existe… y fue a juicio 🏖️⚖️",alts=("Ella inspiró la canción, y la demandaron por el nombre","La verdadera chica de Ipanema"),
 desc="Helô Pinheiro inspiró Garota de Ipanema, de Tom Jobim y Vinicius de Moraes. En 2001, los herederos le hicieron juicio por usar el nombre en su tienda, y la Justicia le dio la razón a ella.",q="¿Te escribieron una canción alguna vez?",tags="#garotadeipanema #bossanova #brasil #jobim #curiosidadesdeguitarra",tt={"neg":"negocio","gan":"gano ella"})

v(517,"Tocó en dos continentes el mismo día","cian","rock",
 "¡Tocó en dos continentes el mismo día! Fue el trece de julio de mil novecientos ochenta y cinco, en Live Aid. Phil Collins cantó en Londres, se subió a un helicóptero y después al Concorde. Cruzó el Atlántico y llegó a Filadelfia: ¡tocó sus temas, y la batería con Led Zeppelin! ¿Qué concierto soñás ver?",
 ["DOS CONTINENTES","EL MISMO DÍA:","¿CÓMO HIZO?"],"Collins","dos","¡EL MISMO DÍA!",
 [(None,103),("helicoptero",109),("Filadelfia",147)],[(None,"señala"),("dos","susto"),("Collins","explica"),("Concorde","explica"),("Filadelfia","festeja"),("soñas","señala")],
 [("Collins","Concorde","PHIL COLLINS,","LONDRES, 1985"),("Concorde","Filadelfia","CRUZÓ EL ATLÁNTICO","EN EL CONCORDE"),("Filadelfia","concierto","TOCÓ CON","LED ZEPPELIN")],
 ("concierto","¿Qué concierto","soñás ver?"),"der","barrido","luces","""
    B = (8, 18, 34)
    if TT:
        u = max(0, min(1, (t - TT["con"]) / max(0.8, TT["fil"] - TT["con"])))
        h = max(0, min(1, (t - TT["hel"] + 0.1) / 0.4)) * (1 - max(0, min(1, (t - TT["con"] + 0.1) / 0.3)))
        lle = t >= TT["fil"]
    else:
        c = t % 6.0
        u = max(0, min(1, (c - 1.8) / 2.2))
        h = 1 if 0.8 < c < 1.7 else 0
        lle = c > 4.0
    u = smooth(u)
    P.tit(tp, w, "¡Y LLEGÓ!" if lle else "LONDRES → FILADELFIA" if u > 0.01 else "PRIMERO, LONDRES", AC, m=44 if lle else 34 if u > 0.01 else 40)
    tp.rect(34, 82, 446, 360, fill=(20, 62, 104))
    for i in range(12):
        x = 170 + (i * 61 + t * 8) % 150
        y = 150 + (i * 43) % 190
        tp.line([(x, y), (x + 9, y - 4), (x + 18, y)], 2, (54, 112, 160))
    tie = (58, 142, 110)
    tp.poly(P.suave([(40, 90), (128, 90), (148, 118), (116, 146), (132, 168), (112, 196), (98, 236), (108, 272), (86, 300), (62, 288), (44, 256), (40, 180)]), fill=tie, outline=(18, 40, 60), w=4)
    tp.poly(P.suave([(330, 124), (348, 112), (360, 130), (352, 150), (362, 168), (340, 176), (330, 156)]), fill=tie, outline=(18, 40, 60), w=4)
    tp.poly(P.suave([(382, 150), (418, 128), (440, 140), (440, 262), (412, 268), (392, 292), (360, 284), (352, 248), (374, 226), (366, 194)]), fill=tie, outline=(18, 40, 60), w=4)
    lon, fil = (348, 158), (108, 190)
    n = 30
    pts = [(lon[0] + (fil[0] - lon[0]) * q / n, lon[1] + (fil[1] - lon[1]) * q / n - 62 * math.sin(math.pi * q / n)) for q in range(n + 1)]
    for q in range(0, n, 2):
        tp.line([pts[q], pts[q + 1]], 4, AC if q / n < u else (110, 160, 190))
    for (x, y), s, on in ((lon, "LONDRES", True), (fil, "FILADELFIA", lle)):
        r = 9 + (3 * math.sin(t * 6) if on else 0)
        tp.circle(x, y, r, fill=(255, 90, 90) if on else (200, 210, 220), outline=B, w=3)
    tp.text(352, 200, "LONDRES", "arialblack", 17, WHITE)
    tp.text(104, 216, "FILADELFIA", "arialblack", 16, WHITE)
    if h > 0.05:
        x, y = 348, 128 - 10 * h + 2 * math.sin(t * 14)
        tp.line([(x + 14, y), (x + 40, y - 6)], 8, B)
        tp.line([(x + 14, y), (x + 39, y - 6)], 4, (240, 200, 80))
        tp.ellipse(x - 20, y - 13, x + 20, y + 13, fill=(240, 200, 80), outline=B, w=3)
        tp.ellipse(x - 17, y - 8, x - 2, y + 6, fill=(200, 236, 250), outline=B, w=2)
        L = 34 * abs(math.cos(t * 26)) + 6
        tp.line([(x - L, y - 19), (x + L, y - 19)], 4, WHITE)
        tp.line([(x, y - 19), (x, y - 12)], 4, B)
    if 0.01 < u < 0.995:
        q = u * n
        i = min(n - 1, int(q))
        x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * (q - i)
        y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * (q - i)
        an = math.degrees(math.atan2(pts[i + 1][1] - pts[i][1], pts[i + 1][0] - pts[i][0]))
        f = P.giro(x, y, 0.78, an)
        tp.poly([f(8, 0), f(-46, -34), f(-50, -30), f(-40, 0), f(-50, 30), f(-46, 34)], fill=(230, 236, 244), outline=B, w=3)
        tp.poly([f(62, 0), f(40, -6), f(-48, -7), f(-60, 0), f(-48, 7), f(40, 6)], fill=WHITE, outline=B, w=3)
    # la batería
    x, y = 262, 296
    g = 1 if lle else 0
    s = math.sin(t * 13)
    for d, r0 in ((-1, 0), (1, 1.6)):
        tp.line([(x + d * 74, 344), (x + d * 66, y - 40)], 4, (190, 200, 214))
        a = (5 * math.sin(t * 13 + r0)) if g else 0
        tp.line([(x + d * 66 - 26, y - 40 - a), (x + d * 66 + 26, y - 40 + a)], 8, B)
        tp.line([(x + d * 66 - 24, y - 40 - a), (x + d * 66 + 24, y - 40 + a)], 5, (250, 206, 80))
    P.monigote(tp, x, 336, 0.78, (230, 230, 236), pelo=(120, 84, 50), brazos=((96 + 34 * s) if g else 24, (96 - 34 * s) if g else 24), boca=0.7 * abs(s) * g)
    for d in (-1, 1):
        tp.rect(x + d * 28 - 17, y - 20, x + d * 28 + 17, y + 4, fill=(230, 60, 70), outline=B, w=3, r=5)
    tp.circle(x, y + 26, 31 + (2 * abs(s) if g else 0), fill=(230, 60, 70), outline=B, w=4)
    tp.circle(x, y + 26, 23, fill=(250, 246, 236), outline=B, w=3)
    tp.text(x, y + 26, "1985", "arialblack", 15, B)
    if g:
        P.rayos(tp, x, y - 40, 78, 92, 14, AC, t, 5)
""",size=68,sfx="boom",tit="Tocó en dos continentes el mismo día ✈️🥁",alts=("Phil Collins, el Concorde y dos shows en un día","De Londres a Filadelfia… ¡entre tema y tema!"),
 desc="El 13 de julio de 1985, Phil Collins tocó en el Live Aid de Londres, viajó en helicóptero y en Concorde, y ese mismo día tocó en el Live Aid de Filadelfia, también como baterista de Eric Clapton y de Led Zeppelin.",q="¿Qué concierto soñás ver?",tags="#philcollins #liveaid #bateria #concorde #curiosidadesdeguitarra",tt={"hel":"helicoptero","con":"Concorde","fil":"Filadelfia"})

v(518,"El paso de baile que tiene patente","pizarra","pop",
 "¡Este paso de baile tiene patente! Michael Jackson se inclinaba hacia adelante y no se caía. ¿El truco? El zapato tenía una ranura en el taco, y se enganchaba en una clavija que salía del piso. Lo patentó en mil novecientos noventa y tres. ¡Así que no lo pruebes en tu casa! ¿Vos lo sabías?",
 ["ESTE PASO DE","BAILE TIENE","PATENTE"],"truco","patente","¡PATENTADO!",
 [(None,91),("truco",99),("casa",120)],[(None,"señala"),("patente","susto"),("truco","explica"),("clavija","explica"),("Lo patento","festeja"),("sabias","señala")],
 [("truco","clavija","UNA RANURA","EN EL TACO"),("clavija","Lo patento","SE ENGANCHA EN UNA","CLAVIJA DEL PISO"),("Lo patento","sabias","PATENTE 5.255.452,","AÑO 1993")],
 ("sabias","¿Vos lo","sabías?"),"izq","persiana","luces","""
    k = P.paso(t, TT, "x", dur=0.7)
    OS = (30, 58, 46)
    P.tit(tp, w, "¡45 GRADOS!" if k > 0.5 else "MIRÁ EL TACO", COLOR, m=44)
    # el piso
    tp.line([(40, 330), (440, 330)], 6, TIZA)
    for i in range(11):
        tp.line([(54 + i * 37, 332), (42 + i * 37, 346)], 3, (150, 176, 160))
    # el bailarín, con pivote en los pies
    an = 44 * k
    f = P.giro(92, 328, 1.0, an)
    if k > 0.3:
        tp.line([(92, 328), (92, 118)], 3, (150, 176, 160))
        tp.arc(92, 328, 150, -90, -90 + an, 4, COLOR)
    for d in (-1, 1):
        tp.line([f(d * 8, -8), f(d * 7, -84)], 15, TIZA)
        tp.line([f(d * 8, -10), f(d * 7, -84)], 9, (60, 66, 84))
        tp.line([f(d * 8, -8), f(d * 8, -17)], 10, WHITE)
        tp.poly([f(d * 8 - 9, 0), f(d * 8 - 9, -10), f(d * 8 + 6, -10), f(d * 8 + 19, 0)], fill=(20, 22, 30), outline=TIZA, w=2)
    tp.poly(P.suave([f(-20, -148), f(20, -148), f(17, -80), f(-17, -80)]), fill=(240, 240, 236), outline=OS, w=4)
    tp.line([f(0, -146), f(0, -84)], 3, OS)
    for d in (-1, 1):
        tp.line([f(d * 20, -140), f(d * 27, -112), f(d * 24, -86)], 13, OS)
        tp.line([f(d * 20, -140), f(d * 27, -112), f(d * 24, -87)], 8, (240, 240, 236))
        tp.circle(*f(d * 24, -83), 6, fill=(214, 160, 118))
    tp.circle(*f(0, -166), 18, fill=(214, 160, 118), outline=OS, w=3)
    for d in (3, 11):
        tp.circle(*f(d, -166), 2.4, fill=OS)
    tp.poly(P.suave([f(-19, -160), f(-20, -178), f(-4, -184), f(-8, -164), f(-14, -150)]), fill=(24, 20, 24))
    tp.poly([f(-32, -176), f(32, -176), f(32, -181), f(-32, -181)], fill=(240, 240, 236), outline=OS, w=2)
    tp.poly(P.suave([f(-18, -181), f(-16, -200), f(0, -196), f(16, -200), f(18, -181)]), fill=(240, 240, 236), outline=OS, w=3)
    tp.line([f(-18, -183), f(18, -183)], 5, (30, 30, 36))
    # lupa con el taco
    cx, cy, r = 328, 210, 96
    tp.line([(cx - 62, cy + 74), (cx - 96, cy + 112)], 17, COLOR)
    tp.circle(cx, cy, r, fill=(44, 78, 64), outline=COLOR, w=8)
    pis = cy + 46
    tp.poly([(cx + (r - 6) * math.cos(a), cy + (r - 6) * math.sin(a)) for a in [math.asin(46 / (r - 6)) + i * (math.pi - 2 * math.asin(46 / (r - 6))) / 20 for i in range(21)]], fill=(120, 92, 66))
    en = k
    cl = 26 * (0.45 + 0.55 * en)
    zx = 26 * (1 - en)
    # clavija del piso
    tp.rect(cx - 45, pis - cl, cx - 33, pis + 4, fill=(230, 230, 236), outline=OS, w=2)
    tp.circle(cx - 39, pis - cl, 11, fill=(230, 230, 236), outline=OS, w=3)
    # zapato
    tp.poly(P.suave([(cx - 66 + zx, pis - 30), (cx - 64 + zx, pis - 84), (cx - 20 + zx, pis - 88), (cx - 6 + zx, pis - 58), (cx + 36 + zx * 0.7, pis - 42), (cx + 62 + zx * 0.4, pis - 22), (cx + 60 + zx * 0.4, pis - 8), (cx - 4 + zx, pis - 12), (cx - 12 + zx, pis - 28)]), fill=(26, 28, 36), outline=TIZA, w=4)
    tp.poly([(cx - 66 + zx, pis - 30), (cx - 50 + zx, pis - 30), (cx - 50 + zx, pis - 2), (cx - 66 + zx, pis - 2)], fill=(26, 28, 36), outline=TIZA, w=3)
    tp.poly([(cx - 28 + zx, pis - 30), (cx - 12 + zx, pis - 30), (cx - 12 + zx, pis - 2), (cx - 28 + zx, pis - 2)], fill=(26, 28, 36), outline=TIZA, w=3)
    tp.rect(cx - 64 + zx, pis - 89, cx - 22 + zx, pis - 78, fill=WHITE, outline=OS, w=2)
    if k >= 0.5:
        P.rayos(tp, cx - 39, pis - 22, 22, 32, 9, COLOR, t, 4)
    tp.text(cx, cy - 74, "RANURA" if k < 0.5 else "¡CLIC!", "arialblack", 19, TIZA)
""",size=68,sfx="boom",tit="Este paso de baile tiene patente 🕺📜",alts=("El truco de los zapatos de Michael Jackson","Cómo se inclinaba sin caerse"),
 desc="Michael Jackson y dos de sus colaboradores patentaron en 1993 (US 5.255.452) un zapato con una ranura en el taco que se engancha en una clavija del piso, para inclinarse en vivo. En el video original habían usado cables.",q="¿Vos lo sabías?",tags="#michaeljackson #baile #patente #pop #curiosidadesdeguitarra",tt={"x":"enganchaba"})

v(519,"La corneta de cinco dólares","rojo","blues",
 "¡Su primera corneta costó cinco dólares! Louis Armstrong era un nene pobre de Nueva Orleans, y trabajaba en el carro de los Karnofsky, una familia judía que le daba de comer. Ellos le adelantaron la plata. Y él nunca lo olvidó: de grande llevaba una Estrella de David al cuello. ¿Quién te regaló tu primer instrumento?",
 ["SU PRIMERA","CORNETA COSTÓ","CINCO DÓLARES"],"Louis","cinco","¡CINCO!",
 [(None,146),("Orleans",147),("grande",161)],[(None,"señala"),("cinco","susto"),("Louis","explica"),("Karnofsky","explica"),("Estrella","festeja"),("regalo","señala")],
 [("Louis","Ellos","LOUIS ARMSTRONG,","NUEVA ORLEANS"),("Ellos","grande","LOS KARNOFSKY LE","PRESTARON LA PLATA"),("grande","regalo","LLEVABA UNA","ESTRELLA DE DAVID")],
 ("regalo","¿Quién te regaló","el primero?"),"der","circulo","notas","""
    k = P.fase(t, TT, ("pla", "est"), 1.8)
    B = (50, 28, 28)
    P.tit(tp, w, ("EL CARRO", "¡CINCO DÓLARES!", "NUNCA LO OLVIDÓ")[k], AC, m=(44, 40, 40)[k])
    piel = (124, 78, 52)
    oro = (244, 190, 70)

    def corneta(x, y, s, ang, bri=0):
        f = P.giro(x, y, s, ang)
        tp.line([f(-78, 0), f(60, 0)], 17 * s, B)
        tp.poly(P.suave([f(-40, 4), f(-36, 34), f(30, 34), f(34, 4), f(22, 6), f(18, 22), f(-24, 22), f(-28, 6)]), fill=oro, outline=B, w=4)
        for i in range(3):
            tp.line([f(-18 + i * 17, 28), f(-18 + i * 17, -20 + (7 if int(t * 6) % 3 == i else 0))], 11 * s, B)
            tp.line([f(-18 + i * 17, 26), f(-18 + i * 17, -12)], 6 * s, (255, 220, 130))
            tp.circle(*f(-18 + i * 17, -22 + (7 if int(t * 6) % 3 == i else 0)), 6 * s, fill=(255, 220, 130), outline=B, w=2)
        tp.line([f(-76, 0), f(58, 0)], 10 * s, oro)
        tp.poly([f(52, -6), f(82, -16), f(104, -40), f(108, 0), f(104, 40), f(82, 16), f(52, 6)], fill=oro, outline=B, w=4)
        tp.poly([f(-90, -8), f(-76, -4), f(-76, 4), f(-90, 8)], fill=(255, 226, 150), outline=B, w=3)
        return f
    if k == 0:
        tp.rect(40, 90, 446, 330, fill=(250, 224, 186))
        for i, (x, c) in enumerate(((46, (226, 150, 120)), (150, (170, 196, 180)), (254, (236, 196, 130)), (358, (190, 160, 190)))):
            tp.rect(x, 122, x + 86, 300, fill=c)
            for a in range(2):
                tp.rect(x + 14 + a * 36, 138, x + 36 + a * 36, 174, fill=(120, 160, 190), outline=B, w=2)
            tp.rect(x, 184, x + 86, 190, fill=B)
            for a in range(8):
                tp.line([(x + 5 + a * 11, 190), (x + 5 + a * 11, 206)], 2, B)
        tp.rect(40, 298, 446, 352, fill=(196, 170, 140))
        b = 2.5 * abs(math.sin(t * 7))
        # carro
        tp.poly([(104, 240 - b), (330, 240 - b), (316, 296 - b), (118, 296 - b)], fill=(176, 104, 60), outline=B, w=5)
        tp.line([(112, 266 - b), (324, 266 - b)], 4, B)
        tp.line([(326, 278 - b), (434, 262 - b)], 9, B)
        tp.line([(326, 278 - b), (432, 262 - b)], 4, (200, 130, 80))
        for i, c in enumerate(((120, 140, 170), (210, 180, 90), (140, 90, 70), (170, 180, 190))):
            tp.circle(140 + i * 22, 236 - b - (i % 2) * 8, 13, fill=c, outline=B, w=3)
        for x in (156, 276):
            tp.circle(x, 306, 36, fill=(250, 224, 186), outline=B, w=6)
            for i in range(4):
                a = t * 3 + i * math.pi / 4
                tp.line([(x - 33 * math.cos(a), 306 - 33 * math.sin(a)), (x + 33 * math.cos(a), 306 + 33 * math.sin(a))], 4, B)
            tp.circle(x, 306, 8, fill=(176, 104, 60), outline=B, w=3)
        P.monigote(tp, 268, 250 - b, 0.94, (90, 140, 200), pelo=(26, 20, 22), piel=piel, brazos=(20, 128), pant=(110, 90, 70))
        tp.poly([(254, 128 - b), (282, 128 - b), (290, 134 - b), (250, 134 - b)], fill=(120, 90, 60), outline=B, w=3)
        f = P.giro(310, 148 - b, 0.62, -14)
        tp.line([f(-54, 0), f(40, 0)], 10, B)
        tp.line([f(-52, 0), f(40, 0)], 5, (200, 206, 214))
        tp.poly([f(36, -4), f(70, -22), f(70, 22), f(36, 4)], fill=(200, 206, 214), outline=B, w=3)
        for r in (14, 26, 38):
            tp.arc(*f(74, 0), r + 5 * ((t * 3) % 1), -50, 22, 4, AC)
    elif k == 1:
        tp.rect(40, 90, 446, 352, fill=(120, 74, 60))
        tp.rect(62, 106, 424, 300, fill=(255, 238, 200), outline=B, w=6)
        tp.rect(62, 288, 424, 306, fill=(176, 104, 60), outline=B, w=4)
        corneta(232, 214 + 3 * math.sin(t * 2), 1.36, -8)
        f = P.giro(120, 150, 1, -10 + 3 * math.sin(t * 3))
        tp.poly([f(-44, -24), f(36, -24), f(54, 0), f(36, 24), f(-44, 24)], fill=(214, 50, 60), outline=B, w=4)
        tp.text(*f(-6, 0), "$ 5", "arialblack", 32, WHITE)
        for i in range(5):
            u = min(1, max(0, ((t - TT["pla"]) if TT else t % 1.8) * 2.4 - i * 0.55))
            if u > 0:
                x = 150 + i * 46
                tp.circle(x, 330 - 60 * (1 - u), 17, fill=(214, 218, 226), outline=B, w=4)
                tp.text(x, 330 - 60 * (1 - u), "$", "arialblack", 18, B)
    else:
        tp.rect(40, 90, 446, 352, fill=(60, 34, 60))
        for i in range(3):
            x0 = 100 + i * 140
            tp.poly([(x0 - 8, 90), (x0 + 8, 90), (x0 + 58, 352), (x0 - 58, 352)], fill=(86, 50, 80))
        x, y = 166, 352
        tp.poly(P.suave([(x - 92, 350), (x - 74, 272), (x - 28, 252), (x + 28, 252), (x + 74, 272), (x + 92, 350)]), fill=(40, 44, 66), outline=B, w=5)
        tp.poly([(x - 30, 256), (x + 30, 256), (x, 340)], fill=(248, 246, 240), outline=B, w=3)
        tp.circle(x, 196, 58, fill=piel, outline=B, w=5)
        tp.poly(P.suave([(x - 60, 194), (x - 56, 156), (x, 134), (x + 56, 156), (x + 60, 194), (x + 38, 164), (x - 38, 164)]), fill=(26, 20, 22))
        for d in (-1, 1):
            tp.arc(x + d * 22, 194, 11, 200, 340, 5, B)
        tp.poly(P.suave([(x - 32, 214), (x, 220), (x + 32, 214), (x + 20, 236), (x, 242), (x - 20, 236)]), fill=WHITE, outline=B, w=4)
        z = 1 + 0.06 * math.sin(t * 5)
        sx, sy = x, 292
        tp.line([(x - 30, 252), (sx, sy - 20)], 4, oro)
        tp.line([(x + 30, 252), (sx, sy - 20)], 4, oro)
        for q in (0, 1):
            pts = [(sx + 24 * z * math.sin(math.pi * q + i * 2 * math.pi / 3), sy - 24 * z * math.cos(math.pi * q + i * 2 * math.pi / 3)) for i in range(3)]
            tp.line(pts + [pts[0], pts[1]], 9, B)
        for q in (0, 1):
            pts = [(sx + 24 * z * math.sin(math.pi * q + i * 2 * math.pi / 3), sy - 24 * z * math.cos(math.pi * q + i * 2 * math.pi / 3)) for i in range(3)]
            tp.line(pts + [pts[0], pts[1]], 5, oro)
        P.rayos(tp, sx, sy, 34, 44, 12, oro, t, 4)
        corneta(336, 236, 0.98, -24 + 4 * math.sin(t * 3))
        P.notas(tp, t, 300, 420, 190, 116, 4, (255, 214, 120), 0.9)
""",size=68,sfx="chime",tit="La corneta de 5 dólares que cambió la música 🎺✡️",alts=("Quién ayudó a Louis Armstrong de chico","Por qué llevaba una Estrella de David"),
 desc="De chico, Louis Armstrong trabajó con los Karnofsky, una familia de inmigrantes judíos de Nueva Orleans que le adelantó plata para comprar su primera corneta. De grande llevó una Estrella de David.",q="¿Quién te regaló tu primer instrumento?",tags="#louisarmstrong #jazz #trompeta #nuevaorleans #curiosidadesdeguitarra",tt={"pla":"adelantaron","est":"Estrella"})
