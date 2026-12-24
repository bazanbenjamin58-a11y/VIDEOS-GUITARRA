v(528,"Renunció a Eurovisión por el idioma","rojo","pop",
 "¡No lo dejaron cantar en su idioma, y renunció a Eurovisión! En mil novecientos sesenta y ocho, Joan Manuel Serrat iba por España con La, la, la. Quiso cantarla en catalán, y le dijeron que no. A los pocos días lo reemplazó Massiel… ¡y ganó! Fue la primera victoria de España. ¿Vos qué habrías hecho?",
 ["NO LO DEJARON","CANTAR EN","SU IDIOMA"],"Serrat","idioma","¡RENUNCIÓ!",
 [(None,99),("catalan",117),("Massiel",91)],[(None,"señala"),("idioma","susto"),("Serrat","explica"),("catalan","explica"),("gano","festeja"),("habrias","señala")],
 [("Serrat","Quiso","JOAN MANUEL SERRAT,","EUROVISIÓN 1968"),("Quiso","reemplazo","PIDIÓ CANTARLA","EN CATALÁN"),("reemplazo","habrias","MASSIEL LA CANTÓ","¡Y GANÓ!")],
 ("habrias","¿Vos qué","habrías hecho?"),"izq","circulo","luces","""
    k = P.fase(t, TT, ("no", "mas"), 1.8)
    B = (50, 28, 34)
    P.tit(tp, w, ("«LA, LA, LA»", "¿EN CATALÁN? ¡NO!", "¡29 PUNTOS!")[k], AC, m=(44, 36, 44)[k])
    tp.rect(40, 84, 446, 352, fill=(252, 226, 214) if k < 2 else (70, 40, 96))
    if k < 2:
        for i in range(4):
            x0 = 84 + i * 108
            tp.poly([(x0 - 8, 84), (x0 + 8, 84), (x0 + 44, 330), (x0 - 44, 330)], fill=(255, 240, 220))
        tp.rect(40, 326, 446, 352, fill=(190, 130, 96), outline=B, w=4)
        x, y = 152, 330
        s = math.sin(t * 5)
        for d in (-1, 1):
            tp.line([(x + d * 13, y - 62), (x + d * 15, y - 6)], 24, B)
            tp.line([(x + d * 13, y - 62), (x + d * 15, y - 8)], 17, (40, 44, 62))
        tp.poly(P.suave([(x - 34, y - 60), (x - 36, y - 122), (x - 14, y - 138), (x + 14, y - 138), (x + 36, y - 122), (x + 34, y - 60)]), fill=(44, 48, 68), outline=B, w=5)
        tp.poly([(x - 12, y - 138), (x + 12, y - 138), (x, y - 112)], fill=WHITE, outline=B, w=3)
        tp.circle(x, y - 162, 27, fill=(238, 194, 158), outline=B, w=4)
        tp.poly(P.suave([(x - 29, y - 146), (x - 33, y - 172), (x - 18, y - 194), (x + 14, y - 196), (x + 32, y - 174), (x + 29, y - 146), (x + 20, y - 172), (x - 6, y - 180), (x - 20, y - 168)]), fill=(74, 48, 34), outline=B, w=3)
        for d in (-1, 1):
            tp.circle(x + d * 9, y - 160, 3, fill=B)
        if k == 0:
            tp.ellipse(x - 6, y - 150 - 3 * abs(s), x + 6, y - 146 + 4 * abs(s), fill=(150, 40, 50))
        else:
            tp.arc(x, y - 142, 7, 200, 340, 3, B)
        guitar(tp, x + 4, y - 86, 0.37, 68, "acustica")
        tp.line([(x - 32, y - 118), (x - 56, y - 88), (x - 12, y - 80 + (9 * s if k == 0 else 0))], 20, B)
        tp.line([(x - 32, y - 118), (x - 56, y - 88), (x - 14, y - 80 + (9 * s if k == 0 else 0))], 13, (44, 48, 68))
        tp.circle(x - 8, y - 80 + (9 * s if k == 0 else 0), 9, fill=(238, 194, 158), outline=B, w=3)
        # globo
        z = 1 + 0.03 * math.sin(t * 6)
        tp.poly([(252, 196), (222, 214), (274, 214)], fill=WHITE, outline=B, w=4)
        tp.rect(244, 108, 434, 208, fill=WHITE, outline=B, w=5, r=20)
        tp.poly([(254, 202), (228, 212), (272, 202)], fill=WHITE)
        if k == 0:
            tp.text(339, 142, "LA, LA, LA…", "arialblack", 26 * z, AC)
            for i in range(3):
                P.nota(tp, 290 + i * 48, 194 + 3 * math.sin(t * 5 + i), 0.4, B)
        else:
            tp.text(339, 138, "¿EN CATALÁN?", "arialblack", 22, B)
            f = P.giro(339, 176, 1 + 0.05 * math.sin(t * 9), -8)
            tp.poly([f(-52, -22), f(52, -22), f(52, 22), f(-52, 22)], fill=(214, 40, 50), outline=B, w=4)
            tp.text(*f(0, 0), "¡NO!", "arialblack", 30, WHITE)
        for i in range(3):
            tp.rect(262 + i * 62, 240, 300 + i * 62, 326, fill=((214, 80, 80), (250, 200, 80), (90, 150, 200))[i], outline=B, w=4)
            tp.circle(281 + i * 62, 262, 9, fill=B)
            tp.circle(281 + i * 62, 296, 14, fill=B)
            tp.circle(281 + i * 62, 296, 6 + 2 * abs(s), fill=(200, 200, 210))
    else:
        n = int(29 * min(1, (t - TT["mas"]) / max(0.6, TT["gan"] - TT["mas"]))) if TT else int(29 * min(1, (t % 1.8) / 1.2))
        for i in range(4):
            x0 = 84 + i * 108
            tp.poly([(x0 - 8, 84), (x0 + 8, 84), (x0 + 50, 340), (x0 - 50, 340)], fill=(92, 56, 122))
        tp.rect(40, 334, 446, 352, fill=(120, 74, 120), outline=B, w=3)
        tp.rect(226, 108, 434, 262, fill=(26, 22, 40), outline=(240, 200, 90), w=6, r=8)
        for i, (p, v_) in enumerate((("ESPAÑA", n), ("REINO UNIDO", min(28, n + 0)), ("FRANCIA", min(20, n)))):
            y = 138 + i * 44
            tp.text(244, y, p, "arialblack", 18, (255, 226, 130) if i == 0 else WHITE, anchor="lm")
            tp.text(416, y, str(v_), "arialblack", 26 if i == 0 else 21, (255, 226, 130) if i == 0 else WHITE, anchor="rm")
        # Massiel
        x, y = 132, 340
        s = math.sin(t * 6)
        for d in (-1, 1):
            tp.line([(x + d * 11, y - 76), (x + d * 13 + 3 * s, y - 6)], 17, B)
            tp.line([(x + d * 11, y - 76), (x + d * 13 + 3 * s, y - 8)], 10, (238, 194, 158))
            tp.poly([(x + d * 13 - 9 + 3 * s, y - 12), (x + d * 13 + 9 + 3 * s, y - 12), (x + d * 13 + 11 + 3 * s, y), (x + d * 13 - 11 + 3 * s, y)], fill=WHITE, outline=B, w=3)
        tp.poly(P.suave([(x - 22, y - 148), (x + 22, y - 148), (x + 24, y - 108), (x + 42 + 3 * s, y - 66), (x - 42 + 3 * s, y - 66), (x - 24, y - 108)]), fill=WHITE, outline=B, w=5)
        for i in range(6):
            tp.circle(x - 32 + i * 13 + 2 * s, y - 76, 5, fill=(250, 190, 210), outline=B, w=2)
        tp.circle(x, y - 172, 27, fill=(238, 194, 158), outline=B, w=4)
        tp.poly(P.suave([(x - 34, y - 140), (x - 34, y - 184), (x - 8, y - 206), (x + 22, y - 200), (x + 35, y - 176), (x + 34, y - 140), (x + 22, y - 168), (x, y - 188), (x - 20, y - 172)]), fill=(60, 38, 30), outline=B, w=3)
        for d in (-1, 1):
            tp.circle(x + d * 9, y - 170, 3.2, fill=B)
        a = 3 + 4 * abs(math.sin(t * 5))
        tp.ellipse(x - 6, y - 157 - a * 0.5, x + 6, y - 157 + a * 0.7, fill=(200, 40, 60))
        tp.line([(x + 21, y - 140), (x + 46, y - 122), (x + 20, y - 146)], 15, B)
        tp.line([(x + 21, y - 140), (x + 46, y - 122), (x + 21, y - 145)], 8, (238, 194, 158))
        tp.line([(x + 18, y - 146), (x + 9, y - 154)], 9, (110, 110, 120))
        tp.line([(x - 21, y - 140), (x - 46, y - 158 - 6 * s), (x - 56, y - 190 - 8 * s)], 15, B)
        tp.line([(x - 21, y - 140), (x - 46, y - 158 - 6 * s), (x - 56, y - 189 - 8 * s)], 8, (238, 194, 158))
        for i in range(14):
            u = (t * 0.5 + i * 0.173) % 1
            tp.rect(48 + (i * 97) % 380, 90 + 236 * u, 56 + (i * 97) % 380, 96 + 236 * u, fill=((250, 200, 80), (240, 100, 120), (120, 200, 220))[i % 3])
""",size=68,sfx="magia",tit="No lo dejaron cantar en su idioma y renunció 🎤🇪🇸",alts=("La canción que cambió de voz a último momento","Serrat, Massiel y el La, la, la"),
 desc="En 1968, Joan Manuel Serrat pidió cantar La, la, la en catalán en Eurovisión y no se lo permitieron. Lo reemplazó Massiel, que ganó en Londres con 29 puntos: la primera victoria de España.",q="¿Vos qué habrías hecho?",tags="#serrat #eurovision #massiel #historiadelamusica #curiosidadesdeguitarra",tt={"no":"en catalan","mas":"Massiel","gan":"gano"})

v(529,"Shazam nació antes que el iPhone","verde","lofi",
 "¡Shazam es cinco años más viejo que el iPhone! Arrancó en el Reino Unido, en dos mil dos. Marcabas dos, cinco, ocho, cero, acercabas el teléfono al parlante, y te llegaba un mensaje de texto con el nombre del tema. ¡Era la columna del medio del teclado! ¿Qué canción te volvió loco buscar?",
 ["SHAZAM ES MÁS","VIEJO QUE","EL IPHONE"],"Reino Unido","viejo","¡MÁS VIEJO!",
 [(None,142),("Marcabas",141),("columna",117)],[(None,"señala"),("viejo","susto"),("Reino Unido","explica"),("mensaje","festeja"),("columna","explica"),("volvio","señala")],
 [("Reino Unido","mensaje","MARCABAS 2-5-8-0","Y ESCUCHABA"),("mensaje","columna","LA RESPUESTA,","POR MENSAJE"),("columna","volvio","2580: LA COLUMNA","DEL MEDIO")],
 ("volvio","¿Qué canción te","volvió loco?"),"der","barrido","notas","""
    B = (24, 40, 34)
    if TT:
        seq = [TT["m"] + 0.55 + i * 0.32 for i in range(4)]
        n = sum(t >= q for q in seq)
        ult = max([q for q in seq if q <= t] or [-9])
        sms = P.paso(t, TT, "s", dur=0.3)
        col = t >= TT["c"]
    else:
        c = t % 5.0
        n = max(0, min(4, int((c - 0.4) / 0.4)))
        ult = t - ((c - 0.4) % 0.4) if 0.8 <= c < 2.4 else -9
        sms = 1 if 2.8 < c < 4.2 else 0
        col = c >= 4.2
    P.tit(tp, w, "¡LA DEL MEDIO!" if col else "¡TE LLEGÓ!" if sms > 0.5 else "MARCÁ 2 - 5 - 8 - 0", AC, m=36 if not col and sms <= 0.5 else 44)
    tp.rect(28, 82, 452, 362, fill=(214, 240, 226))
    # el teléfono
    x0, x1 = 170, 314
    tp.line([(x1 - 22, 96), (x1 - 22, 80)], 12, B)
    tp.rect(x0, 88, x1, 360, fill=(58, 84, 140), outline=B, w=6, r=26)
    tp.rect(x0 + 14, 104, x1 - 14, 180, fill=(176, 206, 130), outline=B, w=4, r=8)
    OS = (40, 60, 30)
    if sms > 0.5:
        tp.rect(x0 + 34, 114, x0 + 70, 138, fill=(176, 206, 130), outline=OS, w=3)
        tp.line([(x0 + 34, 114), (x0 + 52, 128), (x0 + 70, 114)], 3, OS)
        tp.text(x0 + 92, 126, "1", "arialblack", 18, OS)
        tp.text((x0 + x1) / 2, 153, "T. REX", "arialblack", 16, OS)
        tp.text((x0 + x1) / 2, 169, "JEEPSTER", "arialblack", 14, OS)
    else:
        tp.text((x0 + x1) / 2, 146, "2580"[:n] + ("_" if int(t * 3) % 2 and n < 4 else ""), "arialblack", 32, OS)
        for i in range(4):
            tp.rect(x0 + 22 + i * 7, 122 - i * 3, x0 + 27 + i * 7, 124, fill=OS)
    for i, c in enumerate("123456789*0#"):
        f, q = divmod(i, 3)
        x = x0 + 34 + q * 38
        y = 210 + f * 38
        on = c in "2580"[:n] or col and c in "2580"
        da = c == ("2580"[n - 1] if n else "") and t - ult < 0.18
        r = 16 + (4 if da else 0) + (1.5 * math.sin(t * 7 - f) if on else 0)
        tp.circle(x, y, r, fill=(255, 208, 70) if on else (226, 232, 240), outline=B, w=3)
        tp.text(x, y, c, "arialblack", 19 if on else 17, B)
    if col:
        tp.rect(x0 + 50, 190, x0 + 94, 346, outline=(230, 60, 60), w=6, r=20)
    # parlante y ondas
    tp.rect(48, 196, 128, 340, fill=(104, 66, 44), outline=B, w=5, r=6)
    g = abs(math.sin(t * 9))
    for y, r in ((228, 18), (290, 31)):
        tp.circle(88, y, r + 3, fill=B)
        tp.circle(88, y, r - 1 + 1.6 * g, fill=(214, 214, 220))
        tp.circle(88, y, r * 0.4, fill=(70, 70, 84))
    if n >= 4 and sms < 0.5 or col:
        for i in range(3):
            u = (t * 1.3 + i / 3) % 1
            tp.arc(120, 262, 22 + 40 * u, -34, 34, 5, AC)
    # la pregunta y la respuesta
    if sms > 0.5:
        for i in range(2):
            u = (t * 0.6 + i * 0.5) % 1
            P.nota(tp, 356 + i * 46 + 6 * math.sin(u * 7), 300 - 150 * u, 0.95, AC)
        tp.poly([(332, 176), (314, 190), (344, 194)], fill=WHITE, outline=B, w=4)
        tp.rect(328, 126, 444, 190, fill=WHITE, outline=B, w=5, r=12)
        tp.text(386, 158, "¡ES ESE!", "arialblack", 20, AC)
    else:
        z = P.giro(388, 200 + 4 * math.sin(t * 3), 1, 6 * math.sin(t * 2.4))
        tp.text(*z(0, 0), "?", "arialblack", 120, (110, 180, 140))
        tp.text(388, 300, "2002", "arialblack", 34, AC)
""",size=70,sfx="chime",tit="Shazam es más viejo que el iPhone 📱🎶",alts=("El número que adivinaba canciones","Así era Shazam antes de ser una app"),
 desc="Shazam arrancó en el Reino Unido en agosto de 2002: marcabas 2580, acercabas el teléfono al parlante y recibías un SMS con el tema. La primera canción que reconoció, según la empresa, fue Jeepster, de T. Rex.",q="¿Qué canción te volvió loco buscar?",tags="#shazam #tecnologia #musica #telefonos #curiosidadesdeguitarra",tt={"m":"Marcabas","s":"mensaje","c":"columna"})

v(530,"El nombre que escondía a su mamá","cian","blues",
 "¡Se cambió el nombre para que su mamá no se enterara! Eunice Waymon quería ser pianista clásica. En mil novecientos cincuenta y cuatro consiguió trabajo en un bar, y para su mamá, que era pastora, eso era música del diablo. Así nació Nina Simone: el apellido, por una actriz francesa. ¿Cuál sería tu nombre artístico?",
 ["SE CAMBIÓ","EL NOMBRE POR","SU MAMÁ"],"Eunice","nombre","¡QUE NO SE ENTERE!",
 [(None,90),("trabajo",161),("Nina",86)],[(None,"señala"),("nombre","susto"),("Eunice","explica"),("trabajo","explica"),("Nina","festeja"),("artistico","señala")],
 [("Eunice","trabajo","EUNICE WAYMON,","PIANISTA CLÁSICA"),("trabajo","Asi nacio","1954: UN BAR EN","ATLANTIC CITY"),("Asi nacio","artistico","NACE","NINA SIMONE")],
 ("artistico","¿Tu nombre","artístico?"),"izq","persiana","notas","""
    c = P.paso(t, TT, "x", dur=0.5)
    B = (8, 14, 28)
    P.tit(tp, w, "NINA SIMONE" if c > 0.5 else "EUNICE WAYMON", COLOR, m=40)
    tp.rect(34, 82, 446, 360, fill=(30, 38, 66))
    for f in range(7):
        for i in range(9):
            x = 34 + i * 48 - (24 if f % 2 else 0)
            tp.rect(max(36, x + 2), 86 + f * 26, min(444, x + 45), 108 + f * 26, fill=(38, 48, 80))
    tp.rect(34, 318, 446, 360, fill=(86, 54, 46))
    # cartel del bar
    if c > 0.5:
        par = 1 if (t * 7) % 9 > 0.6 else 0.35
        a_ = P.lerp3((60, 50, 80), (255, 110, 190), par)
        tp.rect(44, 90, 220, 140, fill=(20, 24, 44), outline=a_, w=6, r=14)
        tp.text(132, 115, "NINA", "arialblack", 36, P.lerp3((70, 60, 90), (255, 200, 230), par))
    else:
        g = P.giro(130, 114, 1, 1.4 * math.sin(t * 2))
        tp.poly([g(-88, -26), g(88, -26), g(88, 26), g(-88, 26)], fill=(250, 236, 200), outline=B, w=5)
        tp.text(*g(0, -11), "HOY AL PIANO:", "arialblack", 15, (90, 60, 50))
        tp.text(*g(0, 11), "¿QUIÉN?", "arialblack", 20, (190, 50, 60))
    # la ventana con la mamá
    tp.rect(332, 100, 432, 206, fill=(90, 120, 180), outline=B, w=5)
    m_ = 0 if c > 0.5 else 1
    y = 176 + (1 - m_) * 60
    if m_:
        q = 3 * math.sin(t * 2.2)
        tp.poly(P.suave([(352 + q, 204), (360 + q, y + 14), (382 + q, y + 6), (404 + q, y + 14), (412 + q, 204)]), fill=(60, 60, 78))
        tp.circle(382 + q, y - 12, 23, fill=(116, 74, 50), outline=B, w=3)
        tp.poly(P.suave([(356 + q, y - 20), (362 + q, y - 40), (382 + q, y - 46), (402 + q, y - 40), (408 + q, y - 20), (382 + q, y - 28)]), fill=(70, 80, 130), outline=B, w=3)
        for d in (-1, 1):
            tp.circle(382 + q + d * 9, y - 13, 3, fill=WHITE)
            tp.line([(382 + q + d * 4, y - 20), (382 + q + d * 15, y - 23)], 3, B)
        tp.line([(376 + q, y), (388 + q, y)], 3, B)
    else:
        for i in range(5):
            tp.circle(346 + (i * 37) % 76, 112 + (i * 29) % 60, 2.4, fill=WHITE)
        tp.circle(402, 130, 13, fill=(250, 240, 200))
    tp.line([(382, 100), (382, 206)], 4, B)
    tp.line([(332, 153), (432, 153)], 4, B)
    tp.rect(324, 204, 440, 216, fill=(120, 80, 60), outline=B, w=3)
    # piano vertical y pianista de perfil
    tp.rect(262, 214, 392, 330, fill=(120, 66, 46), outline=B, w=5, r=4)
    tp.rect(254, 206, 400, 220, fill=(150, 86, 58), outline=B, w=4)
    tp.rect(232, 262, 300, 278, fill=(150, 86, 58), outline=B, w=4)
    for i in range(8):
        on = int(t * 7) % 8 == (i * 3) % 8
        tp.rect(234 + i * 8, 255, 241 + i * 8, 264, fill=(255, 200, 90) if on else WHITE, outline=B, w=1)
    tp.rect(238, 278, 248, 330, fill=(120, 66, 46), outline=B, w=3)
    tp.rect(136, 292, 204, 304, fill=(170, 50, 70), outline=B, w=4, r=4)
    for x in (146, 188):
        tp.rect(x, 304, x + 7, 334, fill=(60, 44, 40))
    s = 2.4 * math.sin(t * 3)
    tp.poly(P.suave([(144, 296), (142, 236), (156, 204 + s), (184, 202 + s), (196, 232), (204, 268), (250, 276), (262, 330), (214, 332), (196, 304)]), fill=(200, 60, 90) if c <= 0.5 else (250, 190, 70), outline=B, w=5)
    for q in range(2):
        a = 6 * math.sin(t * 8 + q * 2)
        tp.line([(174, 224 + s), (206, 250), (246 + a, 250)], 17, B)
        tp.line([(174, 224 + s), (206, 250), (245 + a, 250)], 10, (124, 80, 54))
    tp.circle(178, 176 + s, 26, fill=(124, 80, 54), outline=B, w=4)
    tp.poly(P.suave([(152, 184 + s), (146, 156 + s), (160, 130 + s), (186, 124 + s), (204, 146 + s), (200, 160 + s), (182, 156 + s), (168, 170 + s), (162, 190 + s)]), fill=(24, 20, 28), outline=B, w=3)
    tp.circle(192, 174 + s, 3, fill=B)
    tp.circle(170, 184 + s, 5, fill=COLOR)
    tp.arc(192, 184 + s, 7, 10, 110, 3, (190, 50, 70))
    P.notas(tp, t, 280, 316, 196, 96, 3, COLOR, 0.8)
    # copas del bar
    for x in (64, 104):
        tp.line([(x, 338), (x, 316)], 4, (200, 220, 236))
        tp.poly([(x - 13, 292), (x + 13, 292), (x, 317)], fill=(180, 90, 130) if x == 64 else (240, 190, 90), outline=(200, 220, 236), w=3)
    tp.rect(44, 338, 126, 346, fill=(150, 96, 66), outline=B, w=3)
""",size=66,sfx="chime",tit="Se cambió el nombre para que su mamá no se entere 🎹🤫",alts=("Cómo nació Nina Simone","El secreto de una pianista de bar"),
 desc="Eunice Waymon empezó a tocar en un bar de Atlantic City en 1954. Para que su mamá, pastora metodista, no lo supiera, eligió un nombre artístico: Nina, y Simone por la actriz Simone Signoret.",q="¿Cuál sería tu nombre artístico?",tags="#ninasimone #jazz #piano #soul #curiosidadesdeguitarra",tt={"x":"Nina Simone"})

v(531,"La canción que avisaba del peligro","oro","folk",
 "¡Cuentan que esta canción avisaba si había peligro! Harriet Tubman escapó de la esclavitud, y volvió muchas veces para rescatar a otros. Según su primera biografía, cantaba Go Down, Moses, y los que estaban escondidos entendían la señal. ¡Por eso a ella le decían Moisés! ¿Qué canción usarías vos como clave?",
 ["ESTA CANCIÓN","AVISABA SI","HABÍA PELIGRO"],"Harriet","peligro","¡SHHH!",
 [(None,124),("biografia",107),("Moises",85)],[(None,"señala"),("peligro","susto"),("Harriet","explica"),("cantaba","explica"),("Moises","festeja"),("clave","señala")],
 [("Harriet","biografia","HARRIET TUBMAN,","SIGLO DIECINUEVE"),("biografia","Por eso","GO DOWN, MOSES,","COMO SEÑAL"),("Por eso","clave","LE DECÍAN","MOISÉS")],
 ("clave","¿Qué canción","de clave?"),"der","fundido","hojas","""
    c = P.paso(t, TT, "x", dur=0.8)
    B = (10, 12, 22)
    P.tit(tp, w, "¡CAMINO LIBRE!" if c > 0.5 else "ESCONDIDOS…", AC, m=43)
    tp.rect(34, 82, 446, 360, fill=(26, 34, 66))
    for i in range(20):
        tp.circle(40 + (i * 83) % 398, 88 + (i * 41) % 110, 1.6 + (i + int(t * 3)) % 3 * 0.5, fill=(220, 226, 250))
    # la estrella del norte
    z = 1 + 0.18 * math.sin(t * 4)
    x, y = 366, 118
    tp.poly([(x, y - 22 * z), (x + 5, y - 5), (x + 22 * z, y), (x + 5, y + 5), (x, y + 22 * z), (x - 5, y + 5), (x - 22 * z, y), (x - 5, y - 5)], fill=(255, 236, 150))
    tp.poly([(34, 260)] + [(34 + i * 10.3, 246 - 16 * math.sin(i * 0.3 + 1)) for i in range(41)] + [(446, 260), (446, 360), (34, 360)], fill=(26, 60, 58))
    tp.rect(34, 306, 446, 360, fill=(36, 78, 62))
    for i, (x, h_) in enumerate(((56, 170), (118, 130), (428, 160), (300, 112), (244, 96))):
        tp.rect(x - 7, 306 - h_ * 0.4, x + 7, 312, fill=(50, 38, 42))
        for q in range(3):
            r = h_ * (0.34 - q * 0.07)
            yy = 306 - h_ * (0.34 + q * 0.22)
            tp.poly([(max(34, x - r), yy), (min(446, x + r), yy), (x, yy - h_ * 0.34)], fill=((20, 54, 50), (26, 66, 58))[i % 2])
    # Harriet con el farol
    x, y = 150 + (26 * min(1, max(0, (t - TT["x"]) / 4)) if TT else 0), 348
    s = math.sin(t * 4)
    lx, ly = x + 54, y - 76 + 3 * s
    for r, col in ((62, (52, 62, 70)), (44, (92, 86, 70)), (28, (160, 132, 74))):
        tp.circle(lx, ly, r + 2 * s, fill=col)
    tp.poly(P.suave([(x - 42, y), (x - 30, y - 62), (x - 24, y - 100), (x - 8, y - 114), (x + 10, y - 114), (x + 24, y - 100), (x + 28, y - 62), (x + 40, y)]), fill=(110, 74, 96), outline=B, w=5)
    tp.poly([(x - 21, y - 108), (x + 22, y - 108), (x + 30, y - 78), (x, y - 62), (x - 30, y - 78)], fill=(196, 160, 110), outline=B, w=4)
    tp.line([(x + 20, y - 92), (x + 42, y - 88), (lx, ly - 22)], 17, B)
    tp.line([(x + 20, y - 92), (x + 42, y - 88), (lx, ly - 21)], 10, (110, 74, 96))
    tp.circle(lx, ly - 24, 7, fill=(120, 76, 50), outline=B, w=3)
    tp.rect(lx - 11, ly - 14, lx + 11, ly + 16, fill=(255, 226, 120), outline=B, w=4, r=4)
    tp.line([(lx - 13, ly + 16), (lx + 13, ly + 16)], 6, B)
    tp.circle(x, y - 136, 25, fill=(120, 76, 50), outline=B, w=4)
    tp.poly(P.suave([(x - 28, y - 132), (x - 26, y - 158), (x, y - 168), (x + 26, y - 158), (x + 28, y - 132), (x + 12, y - 148), (x - 12, y - 148)]), fill=(200, 70, 60), outline=B, w=4)
    tp.circle(x + 25, y - 128, 7, fill=(200, 70, 60), outline=B, w=3)
    for d in (-1, 1):
        tp.circle(x + d * 9 + 2, y - 137, 3, fill=B)
    g = abs(math.sin(t * 4.4))
    tp.ellipse(x - 5, y - 124 - 2 * g, x + 7, y - 122 + 4 * g, fill=(170, 50, 50))
    for i in range(4):
        u = (t * 0.42 + i * 0.25) % 1
        P.nota(tp, x + 40 + 210 * u, y - 168 - 20 * math.sin(u * 7), 0.82, P.lerp3(AC, (120, 110, 90), u * 0.7))
    # los que esperan entre los arbustos
    for i, x in enumerate((276, 340, 404)):
        sub = c * (1 if i != 1 else 0.86)
        y = 352 - 56 * sub
        pi = ((120, 76, 50), (150, 98, 66), (104, 64, 44))[i]
        ro = ((90, 130, 170), (210, 150, 70), (150, 80, 80))[i]
        if sub > 0.05:
            tp.poly([(x - 19, 352), (x - 16, y + 24), (x + 16, y + 24), (x + 19, 352)], fill=ro, outline=B, w=4)
        tp.circle(x, y + 6 - 8 * (1 - sub), 17, fill=pi, outline=B, w=4)
        tp.poly(P.suave([(x - 18, y + 2 - 8 * (1 - sub)), (x - 14, y - 12 - 8 * (1 - sub)), (x, y - 17 - 8 * (1 - sub)), (x + 14, y - 12 - 8 * (1 - sub)), (x + 18, y + 2 - 8 * (1 - sub)), (x, y - 5 - 8 * (1 - sub))]), fill=(24, 20, 24))
        par = (t + i * 0.9) % 2.6 > 2.4
        for d in (-1, 1):
            if par:
                tp.line([(x + d * 7 - 3, y + 5 - 8 * (1 - sub)), (x + d * 7 + 3, y + 5 - 8 * (1 - sub))], 3, B)
            else:
                tp.circle(x + d * 7, y + 5 - 8 * (1 - sub), 4.4, fill=WHITE)
                tp.circle(x + d * 7 - 1.4, y + 5 - 8 * (1 - sub), 2.2, fill=B)
        if sub > 0.6:
            tp.arc(x, y + 9, 6, 20, 160, 3, B)
        for a, b, r in ((-22, 0, 17), (0, -4, 20), (22, 0, 17)):
            tp.circle(max(34 + r, min(446 - r, x + a)), 352 + b + 6, r * 0.9, fill=((40, 104, 76), (48, 118, 84))[(i + (a > 0)) % 2], outline=(18, 50, 42), w=3)
    tp.rect(34, 356, 446, 360, fill=(36, 78, 62))
""",size=66,sfx="chime",tit="La canción que avisaba del peligro 🌙🕯️",alts=("El spiritual que usaban como clave","Por qué le decían Moisés"),
 desc="Harriet Tubman escapó de la esclavitud y guió a decenas de personas hacia la libertad. Su biografía de 1869, escrita por Sarah Bradford, cuenta que usaba Go Down, Moses como señal.",q="¿Qué canción usarías vos como clave?",tags="#harriettubman #gospel #historia #libertad #curiosidadesdeguitarra",tt={"x":"entendian"})

v(532,"El himno que no tiene letra","naranja","epica",
 "¡El himno de España no tiene letra! Es la Marcha Real, y suena sin palabras hace más de dos siglos y medio. En dos mil siete hicieron un concurso para ponerle una. Eligieron la ganadora… ¡y a los pocos días la retiraron! Por eso, en la cancha, la gente canta: ¡lo, lo, lo! ¿Qué letra le pondrías vos?",
 ["ESTE HIMNO","NO TIENE","LETRA"],"Marcha","letra","¿Y LA LETRA?",
 [(None,103),("concurso",107),("cancha",103)],[(None,"señala"),("letra","susto"),("Marcha","explica"),("concurso","explica"),("cancha","festeja"),("pondrias","señala")],
 [("Marcha","concurso","LA MARCHA REAL,","DE 1770"),("concurso","Por eso","UN CONCURSO PARA","PONERLE LETRA"),("Por eso","pondrias","LA GENTE LA","TARAREA")],
 ("pondrias","¿Qué letra","le pondrías?"),"izq","barrido","luces","""
    k = P.fase(t, TT, ("con", "can"), 1.8)
    B = (52, 32, 20)
    P.tit(tp, w, ("¿Y LA LETRA?", "EL CONCURSO", "¡LO, LO, LO!")[k], AC, m=44)
    if k < 2:
        tp.rect(28, 82, 452, 362, fill=(255, 232, 196))
        g = P.giro(226, 222, 1, -3 + 1.2 * math.sin(t * 2))
        tp.poly([g(-164, -122), g(164, -122), g(164, 122), g(-164, 122)], fill=(255, 253, 244), outline=B, w=5)
        tp.text(*g(0, -98), "MARCHA REAL", "arialblack", 22, B)
        for f in range(2):
            y0 = -66 + f * 96
            for i in range(5):
                tp.line([g(-146, y0 + i * 9), g(146, y0 + i * 9)], 2, (150, 130, 110))
            for i in range(7):
                yy = y0 + (36, 27, 18, 27, 9, 18, 0)[(i + f * 2) % 7]
                on = int(t * 3.2) % 14 == i + 7 * f
                co = AC if on else B
                a, b = g(-120 + i * 40, yy)
                tp.ellipse(a - 8, b - 6, a + 8, b + 6, fill=co)
                tp.line([(a + 7, b), (a + 7, b - 30)], 3.4, co)
            if k == 0:
                for i in range(5):
                    tp.line([g(-138 + i * 58, y0 + 58), g(-98 + i * 58, y0 + 58)], 5, (220, 200, 176))
            else:
                e = (t - TT["con"]) if TT else (t % 1.8)
                for i in range(5):
                    u = max(0, min(1, e * 2.4 - i * 0.5 - f * 1.6))
                    if u > 0:
                        pts = [g(-138 + i * 58 + 42 * q / 8 * u, y0 + 58 + 4 * math.sin(q * 1.9 + i)) for q in range(9)]
                        tp.line(pts, 4, (60, 90, 190))
        r_ = P.paso(t, TT, "ret", dur=0.18) if TT else (1 if (t % 1.8) > 1.1 and k == 1 else 0)
        if r_ > 0.05 and k == 1:
            z = P.giro(232, 226, 2.2 - 1.2 * r_, -14)
            tp.poly([z(-132, -36), z(132, -36), z(132, 36), z(-132, 36)], fill=(255, 253, 244), outline=(214, 40, 50), w=8)
            tp.text(*z(0, 0), "RETIRADA", "arialblack", 40 * (2.2 - 1.2 * r_), (214, 40, 50))
        else:
            f = P.giro(414, 316 + 3 * math.sin(t * 6), 1, 34)
            tp.poly([f(-7, -56), f(7, -56), f(7, 10), f(0, 28), f(-7, 10)], fill=(250, 200, 70), outline=B, w=4)
            tp.poly([f(-3, 20), f(3, 20), f(0, 28)], fill=B)
    else:
        tp.rect(28, 82, 452, 362, fill=(170, 212, 240))
        for f in range(4):
            y = 118 + f * 24
            tp.rect(28, y, 452, y + 26, fill=((130, 60, 60), (150, 70, 66))[f % 2])
            for i in range(17):
                x = 40 + i * 25
                o = abs(math.sin(t * 3.4 + i * 0.3 + f))
                tp.circle(x, y + 8 - 4 * o, 8, fill=((230, 180, 60), (206, 50, 50), (250, 236, 210))[(i + f) % 3])
                tp.circle(x, y - 1 - 4 * o, 5, fill=((236, 190, 150), (200, 146, 106))[(i * 3 + f) % 2])
        tp.rect(28, 214, 452, 362, fill=(96, 176, 92))
        for i in range(4):
            tp.rect(28 + i * 106, 214, 81 + i * 106, 362, fill=(108, 190, 102))
        for i in range(5):
            x = 80 + i * 80
            P.monigote(tp, x, 350, 0.98, (206, 40, 48), pelo=((60, 40, 30), (30, 24, 26), (190, 150, 80), (90, 56, 34), (40, 30, 30))[i], piel=((236, 190, 150), (170, 114, 78), (240, 204, 172), (224, 172, 130), (120, 78, 52))[i], brazos=(18, 34), boca=0.35 + 0.65 * abs(math.sin(t * 5.4 + i * 0.5)), pant=(44, 60, 130))
            tp.circle(x + 7, 350 - 76, 5, fill=(250, 210, 70), outline=B, w=1)
        n = int(t * 2.6) % 4
        for i in range(3):
            if i < n:
                x = 122 + i * 118
                z = 1 + 0.1 * math.sin(t * 9 + i)
                tp.rect(x - 42, 150 - 6 * (i % 2), x + 42, 200 - 6 * (i % 2), fill=WHITE, outline=B, w=4, r=14)
                tp.text(x, 175 - 6 * (i % 2), "¡LO!", "arialblack", 30 * z, AC)
""",size=70,sfx="buzz",tit="El himno que no tiene letra 🇪🇸🎶",alts=("¿Por qué los jugadores no lo cantan?","Hicieron un concurso y lo cancelaron"),
 desc="La Marcha Real, himno de España, no tiene letra oficial. En 2007 hubo un concurso del Comité Olímpico para ponerle una; la elegida se conoció en enero de 2008 y se retiró a los pocos días.",q="¿Qué letra le pondrías vos?",tags="#himnos #españa #futbol #historia #curiosidadesdeguitarra",tt={"con":"concurso","ret":"retiraron","can":"cancha"})

v(533,"Faltó el bajista y ella hizo historia","violeta","pop",
 "¡Un día faltó el bajista, y ella agarró el bajo! Carol Kaye era guitarrista de sesión en Los Ángeles. En mil novecientos sesenta y tres la pusieron a cubrir ese hueco, y no lo soltó más. Se calcula que grabó unas diez mil sesiones: ¡seguro la escuchaste sin saberlo! ¿Qué instrumento te tocó de casualidad?",
 ["FALTÓ EL BAJISTA","Y ELLA HIZO","HISTORIA"],"Carol","falto","¡FALTÓ!",
 [(None,87),("cubrir",99),("diez mil",83)],[(None,"señala"),("falto","susto"),("Carol","explica"),("cubrir","explica"),("diez mil","festeja"),("instrumento","señala")],
 [("Carol","cubrir","CAROL KAYE,","LOS ÁNGELES, 1963"),("cubrir","calcula","DE LA GUITARRA","AL BAJO"),("calcula","instrumento","UNAS 10.000","SESIONES")],
 ("instrumento","¿Qué instrumento","de casualidad?"),"der","persiana","luces","""
    k = P.fase(t, TT, ("cub", "mil"), 1.8)
    B = (22, 12, 40)
    P.tit(tp, w, ("¿Y EL BAJISTA?", "¡LO TOCA ELLA!", "10.000 SESIONES")[k], COLOR, m=(42, 42, 37)[k])
    tp.rect(34, 82, 446, 360, fill=(48, 34, 84))
    for f in range(4):
        for i in range(10):
            x, y = 40 + i * 41, 88 + f * 40
            tp.poly([(x, y + 36), (x + 19, y + 2), (x + 38, y + 36)], fill=(58, 42, 98) if (i + f) % 2 else (54, 38, 92))
    tp.rect(34, 326, 446, 360, fill=(110, 70, 66))
    s = math.sin(t * 6)

    def bajo(x, y, e, a):
        f = P.giro(x, y, e, a)
        tp.line([f(40, 0), f(196, 0)], 22 * e, B)
        tp.line([f(40, 0), f(194, 0)], 14 * e, (196, 140, 84))
        for i in range(7):
            tp.line([f(66 + i * 19, -7), f(66 + i * 19, 7)], 2.4 * e, (230, 230, 236))
        tp.poly(P.suave([f(194, -14), f(236, -22), f(240, 8), f(196, 14)]), fill=(196, 140, 84), outline=B, w=4)
        for i in range(4):
            tp.circle(*f(202 + i * 11, -22), 5 * e, fill=(230, 230, 236), outline=B, w=2)
        tp.poly(P.suave([f(-78, -4), f(-70, -44), f(-24, -40), f(18, -50), f(62, -40), f(44, -14), f(44, 14), f(74, 44), f(20, 42), f(-24, 40), f(-66, 46)]), fill=(250, 176, 70), outline=B, w=5)
        tp.poly(P.suave([f(-30, -26), f(22, -28), f(36, -6), f(36, 10), f(10, 28), f(-34, 24)]), fill=(250, 244, 230), outline=B, w=3)
        tp.rect(f(-2, 0)[0] - 7, f(-2, 0)[1] - 13, f(-2, 0)[0] + 7, f(-2, 0)[1] + 13, fill=(50, 44, 60), outline=B, w=2)
        for i in range(4):
            am = 2.4 * math.sin(t * 40 + i) if k else 0
            tp.line([f(-56, -8 + i * 5.4), f(60, -7 + i * 4.8 + am), f(200, -6 + i * 4)], 2, (240, 240, 246))
        return f
    if k == 0:
        # banqueta vacía con el bajo solo
        tp.poly([(196, 90), (284, 90), (344, 340), (136, 340)], fill=(72, 54, 116))
        tp.ellipse(186, 262, 294, 284, fill=(170, 60, 90), outline=B, w=4)
        for d in (-1, 1):
            tp.line([(240 + d * 38, 280), (240 + d * 50, 344)], 7, B)
        tp.line([(206, 316), (274, 316)], 6, B)
        bajo(198, 274, 0.78, -56)
        q = 1 + 0.07 * math.sin(t * 6)
        for i, x in enumerate((92, 388)):
            tp.text(x, 176 + 5 * math.sin(t * 4 + i * 2), "?", "arialblack", 84 * q, COLOR)
        for i, x in enumerate((92, 388)):
            tp.rect(x - 34, 262, x + 34, 344, fill=(40, 28, 62), outline=B, w=4, r=6)
            tp.circle(x, 306, 24, fill=(26, 18, 44), outline=(120, 92, 170), w=4)
            tp.circle(x, 306, 9, fill=(120, 92, 170))
    else:
        x, y = (240 if k == 1 else 142), 344
        z = 1.0
        for d in (-1, 1):
            tp.line([(x + d * 13, y - 74), (x + d * 17, y - 6)], 25, B)
            tp.line([(x + d * 13, y - 74), (x + d * 17, y - 8)], 17, (46, 50, 74))
        tp.poly(P.suave([(x - 32, y - 70), (x - 34, y - 130), (x - 14, y - 146), (x + 14, y - 146), (x + 34, y - 130), (x + 32, y - 70)]), fill=(80, 170, 190), outline=B, w=5)
        tp.circle(x + 2 * s, y - 172, 27, fill=(244, 204, 172), outline=B, w=4)
        tp.poly(P.suave([(x - 32 + 2 * s, y - 150), (x - 36 + 2 * s, y - 178), (x - 22 + 2 * s, y - 206), (x + 10 + 2 * s, y - 210), (x + 34 + 2 * s, y - 188), (x + 35 + 2 * s, y - 156), (x + 24 + 2 * s, y - 180), (x - 4 + 2 * s, y - 190), (x - 22 + 2 * s, y - 174)]), fill=(246, 214, 120), outline=B, w=3)
        for d in (-1, 1):
            tp.circle(x + d * 11 + 2 * s, y - 170, 9, outline=B, w=3)
            tp.circle(x + d * 11 + 2 * s, y - 170, 3, fill=B)
        tp.line([(x - 3 + 2 * s, y - 170), (x + 3 + 2 * s, y - 170)], 3, B)
        tp.arc(x + 2 * s, y - 160, 9, 25, 155, 3, (190, 60, 80))
        f = bajo(x - 4, y - 88, 0.72, -14)
        a = 6 * s
        tp.line([(x - 30, y - 124), (x - 56, y - 96), (f(-6, 0)[0], f(-6, 0)[1] + a)], 19, B)
        tp.line([(x - 30, y - 124), (x - 56, y - 96), (f(-6, 0)[0], f(-6, 0)[1] + a)], 12, (80, 170, 190))
        tp.circle(f(-6, 0)[0], f(-6, 0)[1] + a, 9, fill=(244, 204, 172), outline=B, w=3)
        h = f(118 + 14 * math.sin(t * 2), 0)
        tp.line([(x + 30, y - 124), (x + 50, y - 96), h], 19, B)
        tp.line([(x + 30, y - 124), (x + 50, y - 96), h], 12, (80, 170, 190))
        tp.circle(h[0], h[1], 9, fill=(244, 204, 172), outline=B, w=3)
        if k == 1:
            P.notas(tp, t, 60, 130, 280, 110, 3, COLOR, 1.0)
            P.notas(tp, t + 0.6, 370, 424, 280, 110, 3, COLOR, 1.0)
        else:
            u = min(1, (t - TT["mil"]) / 1.3) if TT else min(1, (t % 1.8) / 1.2)
            n = int(10000 * smooth(u))
            m_ = int(9 * u) + 1
            for i in range(m_):
                P.disco(tp, 306 + (i % 3) * 56, 158 + (i // 3) * 54, 25, ((240, 90, 110), (250, 200, 80), (110, 200, 190))[(i * 2) % 3], t + i, 0.5)
            tp.rect(276, 304, 444, 346, fill=COLOR, outline=B, w=4, r=10)
            tp.text(360, 325, ("%d.%03d" % (n // 1000, n % 1000)) if n > 999 else str(n), "arialblack", 28, B)
""",size=66,sfx="magia",tit="Faltó el bajista y ella hizo historia 🎸👓",alts=("La bajista que escuchaste mil veces","Diez mil sesiones por una ausencia"),
 desc="Carol Kaye era guitarrista de sesión en Los Ángeles. En 1963 cubrió la ausencia de un bajista y se quedó con el bajo: se le calculan unas 10.000 sesiones de grabación.",q="¿Qué instrumento te tocó de casualidad?",tags="#carolkaye #bajo #mujeresenlamusica #estudio #curiosidadesdeguitarra",tt={"cub":"cubrir","mil":"diez mil"})

v(534,"Una persona que canta dos notas a la vez","turquesa","folk",
 "¡Una sola persona, y dos notas a la vez! No es un truco de grabación: es el canto de Tuvá, una región de Siberia. Sostienen un sonido grave, y con la lengua y los labios hacen resaltar otro muy agudo, como un silbido que flota arriba. Hasta lo estudiaron con resonancia magnética. ¿Te animás a probarlo?",
 ["UNA PERSONA,","DOS NOTAS","A LA VEZ"],"Tuva","dos","¡DOS NOTAS!",
 [(None,79),("grave",101),("resonancia",111)],[(None,"señala"),("dos","susto"),("Tuva","explica"),("grave","explica"),("silbido","festeja"),("animas","señala")],
 [("Tuva","Sostienen","EL CANTO DE TUVÁ,","EN SIBERIA"),("Sostienen","Hasta","UN GRAVE LARGO","Y UN SILBIDO"),("Hasta","animas","LO VIERON CON","RESONANCIA")],
 ("animas","¿Te animás","a probarlo?"),"izq","circulo","hojas","""
    a1 = P.paso(t, TT, "gr", dur=0.4)
    a2 = P.paso(t, TT, "si", dur=0.4) if TT else (1 if (t % 4) > 2 else 0)
    B = (24, 46, 52)
    P.tit(tp, w, "¡Y LAS DOS JUNTAS!" if a2 > 0.5 else "UNA NOTA GRAVE…", AC, m=36)
    tp.rect(42, 84, 446, 352, fill=(196, 230, 240))
    tp.poly([(42, 262), (92, 176), (136, 226), (196, 136), (262, 236), (326, 166), (392, 240), (446, 190), (446, 300), (42, 300)], fill=(150, 184, 200))
    for a, b in ((196, 136), (326, 166), (92, 176)):
        tp.poly([(a, b), (a - 17, b + 26), (a - 6, b + 20), (a + 4, b + 30), (a + 18, b + 26)], fill=WHITE)
    tp.poly([(42, 300)] + [(42 + i * 10.1, 282 - 10 * math.sin(i * 0.32)) for i in range(41)] + [(446, 300), (446, 352), (42, 352)], fill=(150, 184, 110))
    # yurta
    tp.poly([(356, 300), (362, 262), (400, 240), (434, 262), (440, 300)], fill=(250, 244, 230), outline=B, w=4)
    tp.rect(388, 268, 410, 300, fill=(200, 90, 60), outline=B, w=3)
    tp.line([(362, 264), (434, 264)], 4, (200, 90, 60))
    # cantor de perfil
    x, y = 132, 250
    q = 1.6 * math.sin(t * 3)
    tp.poly(P.suave([(x - 74, 350), (x - 62, 300), (x - 22, 282), (x + 26, 284), (x + 60, 304), (x + 70, 350)]), fill=(60, 90, 170), outline=B, w=5)
    tp.line([(x + 8, 286), (x - 6, 318), (x + 10, 350)], 8, (240, 190, 80))
    tp.poly(P.suave([(x - 40, y + 30), (x - 50, y - 16 + q), (x - 36, y - 60 + q), (x + 6, y - 74 + q), (x + 38, y - 54 + q), (x + 44, y - 26 + q), (x + 60, y - 6 + q), (x + 48, y + 4 + q), (x + 50, y + 14 + q), (x + 46, y + 30 + q), (x + 24, y + 42), (x + 12, y + 54), (x - 30, y + 54)]), fill=(222, 170, 122), outline=B, w=5)
    m_ = 5 + 2 * math.sin(t * 6)
    tp.ellipse(x + 34, y + 12 - m_ + q, x + 56, y + 12 + m_ + q, fill=(120, 40, 44), outline=B, w=3)
    tp.line([(x + 14, y - 24 + q), (x + 32, y - 22 + q)], 5, B)
    tp.line([(x + 10, y - 36 + q), (x + 34, y - 37 + q)], 6, (40, 30, 30))
    tp.arc(x - 14, y - 6 + q, 11, 60, 300, 5, B)
    tp.poly(P.suave([(x - 56, y - 30 + q), (x - 50, y - 74 + q), (x, y - 104 + q), (x + 46, y - 72 + q), (x + 48, y - 42 + q), (x, y - 50 + q)]), fill=(180, 50, 50), outline=B, w=5)
    tp.poly(P.suave([(x - 60, y - 24 + q), (x - 56, y - 46 + q), (x, y - 60 + q), (x + 52, y - 44 + q), (x + 54, y - 28 + q), (x, y - 38 + q)]), fill=(120, 80, 54), outline=B, w=4)
    tp.circle(x - 2, y - 106 + q, 9, fill=(240, 190, 80), outline=B, w=3)
    # onda grave
    bx = x + 62
    L = 238
    if a1 > 0.05 or not TT:
        A = 26 * (a1 if TT else 1)
        pts = [(bx + i * 5, 262 + q + A * min(1, i / 6) * math.sin(i * 0.36 - t * 7)) for i in range(int(L / 5 * (a1 if TT else 1)) + 2)]
        tp.line(pts, 15, B)
        tp.line(pts, 9, (230, 120, 50))
    if a2 > 0.05:
        n = int(L / 3 * a2) + 2
        pts = [(bx + i * 3, 180 + q - 26 * math.sin(i / 80 * math.pi) + 12 * min(1, i / 10) * math.sin(i * 0.85 - t * 16)) for i in range(n)]
        pts = [(a, b) for a, b in pts if a < 440]
        tp.line(pts, 9, B)
        tp.line(pts, 4.6, (250, 210, 60))
        tp.rect(286, 96, 440, 132, fill=(250, 210, 60), outline=B, w=4, r=10)
        tp.text(363, 114, "AGUDA", "arialblack", 23, B)
    if a1 > 0.5 or not TT:
        tp.rect(236, 312, 372, 346, fill=(230, 120, 50), outline=B, w=4, r=10)
        tp.text(304, 329, "GRAVE", "arialblack", 23, WHITE)
""",size=68,sfx="magia",tit="Una persona y dos notas a la vez 🗣️🎶",alts=("El canto que parece imposible","Cómo cantar dos notas al mismo tiempo"),
 desc="El canto difónico de Tuvá, en Siberia, deja oír a la vez un sonido grave y un armónico agudo. En 2020, un equipo de la Universidad de Arizona publicó cómo lo logran, con ayuda de resonancia magnética.",q="¿Te animás a probarlo?",tags="#tuva #cantodifonico #voz #ciencia #curiosidadesdeguitarra",tt={"gr":"grave","si":"silbido"})

v(535,"La kalimba tiene más de mil años de historia","lima","lofi",
 "¡El instrumento de los videos relajantes tiene más de mil años de historia! La kalimba es la versión moderna de la mbira, de Zimbabue, que suena en ceremonias de toda la noche. Un inglés, Hugh Tracey, la adaptó y la vendió desde los años cincuenta. ¿Y cómo se toca? ¡Con los pulgares! ¿Tuviste una en la mano?",
 ["LA KALIMBA","TIENE MÁS DE","MIL AÑOS"],"mbira","mil","¡MIL AÑOS!",
 [(None,126),("Zimbabue",93),("Tracey",80)],[(None,"señala"),("mil","susto"),("mbira","explica"),("Zimbabue","explica"),("pulgares","festeja"),("Tuviste","señala")],
 [("mbira","Un ingles","LA MBIRA, EN","ZIMBABUE"),("Un ingles","como","HUGH TRACEY LA","LLEVÓ AL MUNDO"),("como","Tuviste","SE TOCA CON","LOS PULGARES")],
 ("Tuviste","¿Tuviste una","en la mano?"),"der","fundido","notas","""
    c = P.paso(t, TT, "x", dur=0.6)
    B = (16, 26, 16)
    P.tit(tp, w, "KALIMBA, AÑOS 50" if c > 0.5 else "MBIRA, ZIMBABUE", COLOR, m=36)
    tp.rect(34, 82, 446, 360, fill=(34, 56, 44))
    for i in range(18):
        a = i * 2 * math.pi / 18 + t * 0.12
        tp.poly([(240, 232), (240 + 132 * math.cos(a), 232 + 116 * math.sin(a)), (240 + 132 * math.cos(a + 0.17), 232 + 116 * math.sin(a + 0.17))], fill=(42, 68, 52))
    n = 11
    paso_ = t * 4.2
    act = (5, 7, 3, 8, 4, 6, 2, 9)[int(paso_) % 8]
    f_ = 1 - paso_ % 1
    if c <= 0.5:
        # la calabaza que amplifica
        tp.circle(240, 236, 122, fill=(196, 120, 60), outline=B, w=6)
        tp.circle(240, 236, 104, fill=(120, 70, 38), outline=B, w=4)
        for i in range(16):
            a = i * math.pi / 8
            j = 2 * math.sin(t * 30 + i) * f_
            tp.circle(240 + 113 * math.cos(a) + j, 236 + 113 * math.sin(a), 7.5, fill=(236, 226, 200), outline=B, w=2)
        x0, x1, y0, y1 = 166, 314, 150, 326
        tp.poly([(x0, y0), (x1, y0), (x1 + 2, y1), (x0 - 2, y1)], fill=(176, 110, 62), outline=B, w=5)
        for i in range(3):
            tp.line([(x0 + 8, y1 - 18 + i * 6), (x1 - 8, y1 - 18 + i * 6)], 2, (140, 84, 46))
        met = (126, 130, 140)
    else:
        x0, x1, y0, y1 = 150, 330, 122, 340
        tp.rect(x0, y0, x1, y1, fill=(226, 156, 84), outline=B, w=6, r=18)
        tp.rect(x0 + 10, y0 + 10, x1 - 10, y1 - 10, outline=(196, 126, 62), w=3, r=12)
        tp.circle(240, 292, 23, fill=(60, 36, 24), outline=B, w=4)
        met = (214, 220, 230)
    pu = y0 + 34
    tp.rect(x0 + 8, pu - 6, x1 - 8, pu + 6, fill=(90, 94, 104), outline=B, w=3, r=4)
    for i in range(n):
        x = x0 + 16 + i * (x1 - x0 - 32) / (n - 1)
        L = 96 - 9 * abs(i - (n - 1) / 2) - (6 if c <= 0.5 else 0)
        am = 6 * f_ * math.sin(t * 60) if i == act else 0
        co = COLOR if i == act and f_ > 0.25 else met
        tp.line([(x, y0 + 12), (x, pu + 40), (x + am, pu + L)], 10, B)
        tp.line([(x, y0 + 13), (x, pu + 40), (x + am, pu + L - 1)], 6, co)
    # los pulgares
    piel = (124, 80, 54) if c <= 0.5 else (236, 190, 150)
    for d in (-1, 1):
        lado = (act < 5.5) == (d < 0)
        tx = x0 + 16 + (act if lado else (3 if d < 0 else 7)) * (x1 - x0 - 32) / (n - 1)
        b = 10 * f_ if lado else 0
        ty = pu + 78 - b
        ox = 240 + d * 168
        tp.poly(P.suave([(ox + d * 32, 356), (ox + d * 34, 262), (ox + d * 6, 228), (240 + d * (x1 - 240 + 12), 236), (240 + d * (x1 - 240 + 4), 300), (240 + d * (x1 - 240 + 14), 352)]), fill=piel, outline=B, w=5)
        for q in range(3):
            yy = 262 + q * 24
            tp.line([(240 + d * (x1 - 240 + 26), yy), (240 + d * (x1 - 240 - 6), yy + 3)], 20, B)
            tp.line([(240 + d * (x1 - 240 + 28), yy), (240 + d * (x1 - 240 - 5), yy + 3)], 13, piel)
        tp.line([(ox - d * 6, 246), (240 + d * (x1 - 240 - 6), 236), (tx, ty)], 27, B)
        tp.line([(ox - d * 6, 246), (240 + d * (x1 - 240 - 6), 236), (tx, ty)], 19, piel)
        tp.ellipse(tx - 6, ty - 8, tx + 6, ty + 5, fill=(250, 226, 208) if c > 0.5 else (206, 160, 130), outline=B, w=2)
    P.notas(tp, t, 48, 96, 210, 96, 3, COLOR, 0.8)
    P.notas(tp, t + 0.5, 384, 430, 210, 96, 3, COLOR, 0.8)
""",size=70,sfx="chime",tit="La kalimba tiene más de mil años de historia 👍🎶",alts=("De las ceremonias de África a tu celular","El instrumento que se toca con los pulgares"),
 desc="La kalimba moderna la adaptó Hugh Tracey en los años cincuenta a partir de instrumentos africanos como la mbira, de Zimbabue. Las versiones con lengüetas de metal tienen unos 1.300 años.",q="¿Tuviste una en la mano?",tags="#kalimba #mbira #africa #instrumentos #curiosidadesdeguitarra",tt={"x":"Tracey"})
