v(369,"Cuatro acordes y ya sonás flamenco","rojo","folk",
 "¡Con cuatro acordes ya sonás flamenco! La menor, Sol, Fa y Mi. Siempre para abajo, como bajando una escalera. Se llama cadencia andaluza, y está en miles de canciones. El secreto es quedarse en el Mi, como si faltara algo. ¡Esa tensión es puro flamenco! ¿La probás ahora?",
 ["CUATRO ACORDES","Y YA SONÁS","FLAMENCO"],"La menor","flamenco","¡OLÉ!",
 [(None,156),("Se llama",93),("El secreto",88)],[(None,"señala"),("flamenco","susto"),("La menor","explica"),("Se llama","explica"),("Esa tension","festeja"),("La probas","señala")],
 [("La menor","Se llama","LAm · SOL","FA · MI"),("Se llama","El secreto","CADENCIA","ANDALUZA"),("El secreto","La probas","QUEDATE EN EL MI,","CON TENSIÓN")],
 ("La probas","¿La probás","ahora?"),"izq","barrido","luces","""
    P.tit(tp, w, "LA ESCALERA", AC, m=40)
    v = (t * 0.95) % 5
    n = min(3, int(v))
    f = v - int(v)
    for i, a in enumerate(("LAm", "SOL", "FA", "MI")):
        x, y = 48 + i * 101, 156 + i * 48
        on = i == n
        tp.rect(x, y, x + 101, 352, fill=((206, 60, 50), (226, 110, 50), (240, 160, 50), (110, 30, 50))[i] if on else ((236, 170, 160), (244, 196, 164), (250, 220, 170), (196, 150, 160))[i], outline=TINTA, w=5 if on else 3)
        tp.text(x + 50, y + 30, a, "arialblack", 32 if on else 27, WHITE if on else TINTA)
    xa, ya = 98 + n * 101, 156 + n * 48
    if n < 3 and v < 4:
        x = xa + 101 * smooth(f)
        y = ya + 48 * smooth(f) - 58 * math.sin(math.pi * f) - 20
    else:
        x, y = xa, ya - 20 - 22 * abs(math.sin(t * 7))
    f2 = P.giro(x, y, 1, 200 * (n + f) if v < 3 else 12 * math.sin(t * 7))
    tp.circle(x, y, 19, fill=(255, 214, 90), outline=TINTA, w=4)
    for q in range(5):
        a = q * 2 * math.pi / 5
        tp.circle(*f2(9 * math.cos(a), 9 * math.sin(a)), 3, fill=(206, 60, 50))
    g = 0.72 + 0.16 * math.sin(t * 3)
    cx, cy = 372, 172
    for i in range(9):
        a0, a1 = math.pi + g * (i - 4.5) * 0.36 + math.pi / 2, math.pi + g * (i - 3.5) * 0.36 + math.pi / 2
        tp.poly([(cx, cy), (cx + 78 * math.cos(a0), cy + 78 * math.sin(a0)), (cx + 82 * math.cos((a0 + a1) / 2), cy + 82 * math.sin((a0 + a1) / 2)), (cx + 78 * math.cos(a1), cy + 78 * math.sin(a1))], fill=(206, 40, 50) if i % 2 else (250, 230, 210), outline=TINTA, w=2)
    tp.circle(cx, cy, 6, fill=TINTA)
""",size=68,sfx="magia",tit="Con 4 acordes ya sonás flamenco 💃🎸",alts=("La cadencia andaluza","Una escalera que baja y suena a España"),
 desc="La cadencia andaluza baja por cuatro acordes: LAm, SOL, FA y MI. Se usa en el flamenco y en montones de canciones de pop y rock.",q="¿La probás ahora?",tags="#guitarra #flamenco #acordes #aprenderguitarra #curiosidadesdeguitarra")

v(370,"Si decís chocolate tocás semicorcheas","naranja","pop",
 "¡Si podés decir chocolate, podés tocar semicorcheas! Son cuatro sílabas parejas, en un solo golpe de pie. Ahora decí mamá: dos sonidos. Y pan: uno solo. Mezclalos: pan, mamá, chocolate, pan. ¡Eso ya es un ritmo de guitarra! ¿Qué otra palabra usarías vos?",
 ["DECÍ CHOCOLATE","Y YA TENÉS","RITMO"],"Son cuatro","chocolate","¡CHOCOLATE!",
 [(None,102),("Ahora",120),("Mezclalos",96)],[(None,"señala"),("chocolate","susto"),("Son cuatro","explica"),("Ahora","explica"),("Eso ya","festeja"),("Que otra","señala")],
 [("Son cuatro","Ahora","CHO-CO-LA-TE:","4 POR GOLPE"),("Ahora","Mezclalos","MA-MÁ: 2","PAN: 1"),("Mezclalos","Que otra","PAN, MAMÁ,","CHOCOLATE, PAN")],
 ("Que otra","¿Qué otra palabra","usarías?"),"der","circulo","hojas","""
    P.tit(tp, w, "1 GOLPE, 4 SÍLABAS", AC)
    v = t * 1.5
    n = int(v * 4) % 4
    f = (v * 4) % 1
    for i, s in enumerate(("CHO", "CO", "LA", "TE")):
        x, y = 40 + i * 102, 96
        on = i == n
        e = 7 * (1 - f) if on else 0
        c = (120, 66, 36) if on else (150, 92, 56)
        tp.rect(x - e, y - e, x + 94 + e, y + 84 + e, fill=c, outline=(70, 36, 18), w=5, r=9)
        tp.rect(x + 12, y + 12, x + 82, y + 72, fill=P.lerp3(c, (255, 220, 180), 0.22 if on else 0.12), outline=(94, 50, 26), w=3, r=6)
        tp.text(x + 47, y + 42, s, "arialblack", 27 if on else 23, WHITE)
    for fila, (par, y) in enumerate(((("MA", "MÁ"), 200), (("PAN",), 262))):
        a = 402 / len(par)
        for i, s in enumerate(par):
            on = int((v % 1) * len(par)) == i
            tp.rect(40 + i * a, y, 40 + i * a + a - 8, y + 52, fill=((255, 170, 130), (250, 210, 120))[fila] if on else ((255, 222, 204), (252, 236, 196))[fila], outline=TINTA, w=4, r=9)
            tp.text(40 + i * a + a / 2 - 4, y + 26, s, "arialblack", 28, TINTA)
    k = v % 1
    al = 16 * max(0, math.sin(math.pi * k))
    P.zapatilla(tp, 212, 350, 0.56, -al, (60, 110, 200), TINTA)
    tp.line([(200, 354), (276, 354)], 5, TINTA)
    if k < 0.2:
        for d in (-1, 1):
            tp.line([(246 + d * 42, 344), (246 + d * 58, 334)], 5, AC)
""",size=66,sfx="chime",tit="Si decís CHOCOLATE, ya tocás semicorcheas 🍫🎸",alts=("Ritmo con palabras","Pan, mamá, chocolate, pan"),
 desc="Un truco para el ritmo: pan es una negra, ma-má son dos corcheas y cho-co-la-te son cuatro semicorcheas. Todas entran en el mismo golpe de pie.",q="¿Qué otra palabra usarías vos?",tags="#ritmo #guitarra #aprenderguitarra #musica #curiosidadesdeguitarra")

v(371,"Una guitarra que suena como dos","verde","folk",
 "¡Una sola guitarra que suena como dos! El pulgar hace de bajista: va y viene entre dos cuerdas graves, parejo como un reloj. Y arriba, los otros dedos cantan la melodía. Se llama Travis picking, por Merle Travis. Empezá solo con el pulgar, bien lento. ¿Te sale que no se frene?",
 ["UNA GUITARRA","QUE SUENA","COMO DOS"],"El pulgar","dos","¿SON DOS?",
 [(None,101),("Y arriba",85),("Empeza",114)],[(None,"señala"),("dos","susto"),("El pulgar","explica"),("Y arriba","explica"),("Empeza","festeja"),("Te sale","señala")],
 [("El pulgar","Y arriba","EL PULGAR ES","EL BAJISTA"),("Y arriba","Empeza","LOS DEDOS SON","EL CANTANTE"),("Empeza","Te sale","PRIMERO, SOLO","EL PULGAR")],
 ("Te sale","¿Te sale que","no se frene?"),"izq","persiana","hojas","""
    P.tit(tp, w, "TRAVIS PICKING", AC)
    v = t * 4
    n = int(v) % 8
    f = v % 1
    cuerdas = [104 + i * 32 for i in range(6)]
    tp.rect(40, 86, 440, 284, fill=(236, 204, 150), outline=TINTA, w=5, r=14)
    bajo = {0: 5, 2: 3, 4: 4, 6: 3}
    agudo = {0: 1, 3: 0, 5: 1, 7: 2}
    for i, y in enumerate(cuerdas):
        vib = 0
        if bajo.get(n) == i or agudo.get(n) == i:
            vib = 6 * (1 - f)
        tp.line([(46 + k * 19.4, y + vib * math.sin(math.pi * k / 20) * math.sin(t * 60 + k)) for k in range(21)], 2.4 + i * 0.9, (120, 84, 50) if i > 2 else (150, 150, 160))
    for k in range(8):
        x = 78 + k * 46
        if k in bajo:
            on = k == n
            tp.circle(x, cuerdas[bajo[k]], 19 if on else 14, fill=(30, 110, 190) if on else (120, 170, 214), outline=TINTA, w=3)
            tp.text(x, cuerdas[bajo[k]], "P", "arialblack", 19 if on else 15, WHITE)
        if k in agudo:
            on = k == n
            tp.circle(x, cuerdas[agudo[k]], 17 if on else 12, fill=(240, 110, 50) if on else (248, 184, 140), outline=TINTA, w=3)
    x = 78 + n * 46
    tp.poly([(x - 10, 290), (x + 10, 290), (x, 276)], fill=AC)
    b = 1 if n % 2 == 0 else -1
    for j, (cx, c, s) in enumerate(((132, (30, 110, 190), "BAJO"), (334, (240, 110, 50), "MELODÍA"))):
        tp.circle(cx - (44 if j == 0 else 76), 326 + (3 * b if j == 0 else 0), 14, fill=c, outline=TINTA, w=3)
        tp.text(cx + 14, 326, s, "arialblack", 26, c)
""",size=74,sfx="magia",tit="Una guitarra que suena como DOS 🎸🎸",alts=("El pulgar bajista","Travis picking para empezar"),
 desc="En el Travis picking, llamado así por Merle Travis, el pulgar alterna dos cuerdas graves con un pulso parejo mientras los otros dedos tocan la melodía. Conviene arrancar solo con el pulgar.",q="¿Te sale que no se frene?",tags="#guitarra #fingerpicking #travispicking #aprenderguitarra #curiosidadesdeguitarra")

v(372,"El funk se toca con silencios","violeta","pop",
 "¡El secreto del funk no son las notas: son los silencios! Apoyá la mano izquierda sobre las cuerdas, sin apretar, y rasgueá: suena chic, chic, chic. Ahora apretá solo un golpe de cada cuatro. La derecha no para nunca, ¡y la izquierda decide qué suena! ¿Te sale el chiqui chiqui?",
 ["EL FUNK SE TOCA","CON LO QUE","NO SUENA"],"Apoya","silencios","¡SHHH!",
 [(None,99),("Ahora",96),("La derecha",128)],[(None,"señala"),("silencios","susto"),("Apoya","explica"),("Ahora","explica"),("y la izquierda","festeja"),("Te sale","señala")],
 [("Apoya","Ahora","APOYÁ SIN","APRETAR: CHIC"),("Ahora","La derecha","APRETÁ UNO","DE CADA CUATRO"),("La derecha","Te sale","LA DERECHA","NUNCA PARA")],
 ("Te sale","¿Te sale el","chiqui chiqui?"),"der","barrido","luces","""
    P.tit(tp, w, "CHIC CHIC CHIC ¡TA!", AC)
    v = t * 6
    n = int(v) % 8
    f = v % 1
    for i in range(8):
        x = 38 + i * 51.5
        ta = i % 4 == 3
        on = i == n
        c = (255, 200, 80) if ta else (80, 64, 120)
        e = 6 * (1 - f) if on else 0
        tp.rect(x - e, 92 - e, x + 45 + e, 152 + e, fill=c, outline=WHITE if on else (140, 120, 190), w=5 if on else 2, r=8)
        tp.text(x + 22, 122, "TA" if ta else "X", "arialblack", 24, (50, 30, 20) if ta else (190, 176, 230))
    ap = n % 4 == 3
    for s in range(6):
        y = 196 + s * 24
        a = 5 * (1 - f) if ap else 1.6 * (1 - f)
        tp.line([(40 + k * 20, y + a * math.sin(math.pi * k / 20) * math.sin(t * 70 + k * (1 if ap else 3))) for k in range(21)], 2 + s * 0.7, (255, 214, 130) if ap else (130, 116, 170))
    d = 0 if ap else -10
    hx = 128
    for i in range(4):
        x = hx + i * 27
        tp.rect(x - 12, 176 + d + 6 * abs(i - 1.5), x + 12, 330 + d, fill=(236, 188, 150), outline=(40, 26, 60), w=3, r=11)
    tp.text(306, 344, "APRETÁ" if ap else "SOLO APOYÁ", "arialblack", 26, (255, 214, 130) if ap else (190, 176, 230))
    px = 366 + 4 * math.sin(v * math.pi)
    py = 256 + 62 * math.sin(v * math.pi)
    P.pua(tp, px, py, 1.0, AC, WHITE, 0)
""",size=66,sfx="boom",tit="El secreto del funk son los silencios 🤫🎸",alts=("Apoyá sin apretar","Tu mano derecha nunca para"),
 desc="En el rasguido funk, la mano derecha se mueve siempre en semicorcheas y la izquierda decide: si solo apoya, suena un golpe seco; si aprieta, suena el acorde.",q="¿Te sale el chiqui chiqui?",tags="#guitarra #funk #ritmo #aprenderguitarra #curiosidadesdeguitarra")

v(373,"Un Do en cinco lugares","azul","rock",
 "¡Un mismo acorde se puede tocar en cinco lugares! Son cinco formas que ya conocés: Do, La, Sol, Mi y Re. En inglés se escriben C, A, G, E, D: ¡caged, enjaulado! Las corrés con cejilla, y cada una se engancha con la que sigue. ¿Cuál de las cinco te cuesta más?",
 ["UN ACORDE EN","CINCO LUGARES","DISTINTOS"],"Son cinco","lugares","¡CINCO!",
 [(None,88),("En ingles",107),("Las corres",87)],[(None,"señala"),("lugares","susto"),("Son cinco","explica"),("En ingles","explica"),("Las corres","festeja"),("Cual","señala")],
 [("Son cinco","En ingles","DO, LA, SOL,","MI Y RE"),("En ingles","Las corres","C-A-G-E-D:","ENJAULADO"),("Las corres","Cual","SE ENGANCHAN","UNA CON OTRA")],
 ("Cual","¿Cuál de las cinco","te cuesta más?"),"izq","fundido","notas","""
    P.tit(tp, w, "TODOS SON UN DO", AC, m=41)
    x0, x1, y0, dy = 34, 446, 128, 23
    dx = (x1 - x0) / 13
    tp.rect(x0, y0 - 14, x1, y0 + 5 * dy + 14, fill=(105, 65, 40), r=6)
    d = t - TT["x"] if TT else t % 5
    n = 0 if d < 0 else min(4, int(d / 0.5)) if d < 3 else int(d * 1.1) % 5
    formas = (("C", 0, 3, ((5, 3), (4, 2), (2, 1)), (230, 70, 60)), ("A", 3, 5, ((5, 3), (4, 5), (3, 5), (2, 5), (1, 3)), (245, 150, 40)), ("G", 5, 8, ((6, 8), (5, 7), (4, 5), (3, 5), (2, 5), (1, 8)), (60, 170, 90)), ("E", 8, 10, ((6, 8), (5, 10), (4, 10), (3, 9), (2, 8), (1, 8)), (40, 130, 220)), ("D", 10, 13, ((4, 10), (3, 12), (2, 13), (1, 12)), (150, 80, 200)))
    a, b, c = formas[n][1], formas[n][2], formas[n][4]
    tp.rect(x0 + max(0, a - 1) * dx + 2, y0 - 12, x0 + b * dx - 2, y0 + 5 * dy + 12, fill=P.lerp3((105, 65, 40), c, 0.55), r=5)
    for i in range(14):
        tp.line([(x0 + i * dx, y0 - 14), (x0 + i * dx, y0 + 5 * dy + 14)], 7 if i == 0 else 3, (225, 225, 230))
    for s in range(6):
        tp.line([(x0, y0 + s * dy), (x1, y0 + s * dy)], 1.6 + s * 0.5, (235, 215, 170))
    for s, fr in formas[n][3]:
        tp.circle(x0 + (fr - 0.5) * dx, y0 + (s - 1) * dy, 11, fill=c, outline=WHITE, w=3)
    for i, (l, a, b, _, c) in enumerate(formas):
        on = i == n
        x = 66 + i * 87
        r = 38 if on else 29
        tp.circle(x, 318, r, fill=c if on else P.lerp3(c, WHITE, 0.55), outline=TINTA, w=5 if on else 3)
        tp.text(x, 318, l, "arialblack", 40 if on else 28, WHITE if on else TINTA)
    for fr in (3, 5, 7, 9, 12):
        tp.circle(x0 + (fr - 0.5) * dx, y0 + 5 * dy + 26, 4, fill=TINTA)
""",size=70,sfx="magia",tit="Un mismo acorde en 5 lugares del mástil 🔓🎸",alts=("El sistema CAGED en 20 segundos","Cinco formas para todo el mástil"),
 desc="Las formas abiertas de DO, LA, SOL, MI y RE (C-A-G-E-D) se pueden correr con cejilla. Encadenadas en ese orden cubren todo el mástil para un mismo acorde.",q="¿Cuál de las cinco te cuesta más?",tags="#guitarra #caged #mastil #aprenderguitarra #curiosidadesdeguitarra",tt={'x': 'Do'})

v(374,"Dos notas que dan miedo","cian","lofi",
 "¡Dos notas que suenan a película de terror! Tocá juntas la quinta cuerda al aire, y la cuarta en el primer traste. ¿Escuchás la tensión? Se llama tritono. Ahora corré ese dedo un solo traste: ¡se va el monstruo, y vuelve la calma! ¿Con qué película lo asociás vos?",
 ["DOS NOTAS QUE","SUENAN A","TERROR"],"Toca","terror","¡AAAH!",
 [(None,132),("Se llama",104),("Ahora",157)],[(None,"señala"),("terror","susto"),("Toca","explica"),("Se llama","explica"),("se va","festeja"),("Con que","señala")],
 [("Toca","Se llama","5ª AL AIRE +","4ª EN EL TRASTE 1"),("Se llama","Ahora","EL TRITONO:","PURA TENSIÓN"),("Ahora","Con que","TRASTE 2:","VUELVE LA CALMA")],
 ("Con que","¿Con qué película","lo asociás?"),"der","persiana","luces","""
    calma = int(P.paso(t, TT, "x") > 0.5)
    P.tit(tp, w, "TRASTE 2: PAZ" if calma else "TRASTE 1: MIEDO", (120, 236, 160) if calma else (255, 110, 110), m=42)
    c = (90, 210, 130) if calma else (236, 70, 80)
    P.diagrama(tp, [(4, 2 if calma else 1, "", c)], (226, 236, 246), x0=62, y0=140, dx=35, dy=52, trastes=4, arriba=[(6, "X", (120, 130, 150)), (5, "O", c), (3, "X", (120, 130, 150)), (2, "X", (120, 130, 150)), (1, "X", (120, 130, 150))])
    for s, amp in ((5, 1), (4, 1)):
        x = 62 + (6 - s) * 35
        y0 = 140 if s == 5 else 140 + (2 if calma else 1) * 52 - 20
        a = 4 if calma else 6
        tp.line([(x + a * math.sin(math.pi * k / 12) * math.sin(t * (40 if calma else 53) + k), y0 + (348 - y0) * k / 12) for k in range(13)], 4, c)
    tp.circle(62 + 2 * 35, 140 + ((2 if calma else 1) - 0.5) * 52, 21, fill=c, outline=WHITE, w=3)
    tp.text(62 + 2 * 35, 140 + ((2 if calma else 1) - 0.5) * 52, "1" if not calma else "2", "arialblack", 24, WHITE)
    cx, cy = 356, 226
    if calma:
        cy += 4 * math.sin(t * 2)
        tp.circle(cx, cy, 72, fill=(255, 214, 90), outline=(20, 24, 34), w=5)
        for s in (-1, 1):
            tp.line([(cx + s * 26 - 12, cy - 12), (cx + s * 26, cy - 20), (cx + s * 26 + 12, cy - 12)], 6, (20, 24, 34))
        tp.line([(cx + 34 * math.cos(q), cy + 14 + 22 * math.sin(q)) for q in [i * math.pi / 10 for i in range(11)]], 7, (20, 24, 34))
    else:
        j = 3 * math.sin(t * 38)
        fan = [(cx + j + 70 * math.cos(q), cy - 20 + 74 * math.sin(q)) for q in [math.pi + i * math.pi / 14 for i in range(15)]]
        fan += [(cx + j + 70 - i * 17.5, cy + 78 + 12 * math.sin(i * 1.57 + t * 8)) for i in range(9)]
        tp.poly(fan, fill=(236, 240, 252), outline=(150, 160, 190), w=5)
        for s in (-1, 1):
            tp.ellipse(cx + j + s * 26 - 13, cy - 40, cx + j + s * 26 + 13, cy - 6, fill=(20, 24, 34))
            tp.circle(cx + j + s * 26 + 3, cy - 28, 4, fill=WHITE)
        tp.ellipse(cx + j - 18, cy + 8, cx + j + 18, cy + 50, fill=(20, 24, 34))
""",size=74,sfx="boom",tit="Dos notas que suenan a película de terror 👻🎸",alts=("El tritono en tu guitarra","Un traste entre el miedo y la calma"),
 desc="El tritono son dos notas separadas por tres tonos, como LA y RE sostenido: 5ª cuerda al aire y 4ª en el traste 1. Si corrés el dedo al traste 2 queda una quinta justa y la tensión desaparece.",q="¿Con qué película lo asociás vos?",tags="#guitarra #tritono #terror #teoriamusical #curiosidadesdeguitarra",tt={'x': 'Ahora'})

v(375,"Bajá tres cuerdas y sonás a Irlanda","verde","folk",
 "¡Aflojá tres cuerdas, y tu guitarra suena a castillo! Bajá un tono la sexta, la segunda y la primera. Te queda Re, La, Re, Sol, La, Re. Rasgueá todo al aire, sin poner un dedo: ¡ya es una película! La hizo famosa el inglés Davey Graham, en los sesenta. ¿Te animás a desafinarla?",
 ["AFLOJÁ TRES","CUERDAS Y SONÁS","A CASTILLO"],"Baja","castillo","¡A CASTILLO!",
 [(None,132),("Rasguea",133),("La hizo",117)],[(None,"señala"),("castillo","susto"),("Baja","explica"),("Rasguea","festeja"),("La hizo","explica"),("Te animas","señala")],
 [("Baja","Te queda","UN TONO ABAJO:","6ª, 2ª Y 1ª"),("Te queda","La hizo","RE LA RE","SOL LA RE"),("La hizo","Te animas","DAVEY GRAHAM,","AÑOS SESENTA")],
 ("Te animas","¿Te animás a","desafinarla?"),"izq","circulo","hojas","""
    P.tit(tp, w, "RE LA RE SOL LA RE", AC)
    u = P.paso(t, TT, "x", dur=1.3)
    viejo, nuevo = "MI LA RE SOL SI MI".split(), "RE LA RE SOL LA RE".split()
    tp.rect(40, 176, 440, 356, fill=(236, 204, 150), outline=TINTA, w=5, r=12)
    tp.rect(40, 176, 440, 196, fill=(90, 54, 34), outline=TINTA, w=3)
    g = (t * 1.2) % 1
    for i in range(6):
        x = 76 + i * 66
        cambia = viejo[i] != nuevo[i]
        a = 6 * (1 - g) * (1 if u > 0.8 or u < 0.2 else 0.2)
        tp.line([(x + a * math.sin(math.pi * k / 14) * math.sin(t * 50 + i + k), 188 + 164 * k / 14) for k in range(15)], 6 - i * 0.7, (130, 90, 50) if i < 3 else (150, 150, 160))
        y = 118 + (14 * u if cambia else 0)
        col = P.lerp3((250, 250, 244), (255, 200, 80), u) if cambia else (230, 238, 228)
        tp.circle(x, y, 29, fill=col, outline=AC if cambia else TINTA, w=5 if cambia else 3)
        tp.text(x, y, nuevo[i] if u > 0.5 else viejo[i], "arialblack", 21, TINTA)
        if cambia:
            k = (t * 1.4) % 1
            tp.poly([(x - 10, 158 + 6 * k), (x + 10, 158 + 6 * k), (x, 171 + 6 * k)], fill=(220, 70, 50))
""",size=66,sfx="magia",tit="Aflojá 3 cuerdas y sonás a castillo 🏰🎸",alts=("La afinación que suena a Irlanda","DADGAD: rasgueá al aire y listo"),
 desc="La afinación DADGAD (RE LA RE SOL LA RE) baja un tono la 6ª, la 2ª y la 1ª. La popularizó el guitarrista inglés Davey Graham en los años sesenta y se usa mucho en la música celta.",q="¿Te animás a desafinarla?",tags="#guitarra #dadgad #afinacion #musicacelta #curiosidadesdeguitarra",tt={'x': 'Baja un tono'})

v(376,"Cómo hacer chillar la guitarra","oro","rock",
 "¿Cómo hacen los rockeros para que la guitarra chille? Agarrá la púa bien cortita, que casi no asome. Cuando pegás, rozá la cuerda con el costado del pulgar, apenas. Con distorsión, ¡sale un chillido! Movés la mano un centímetro, y cambia la nota. ¿Te salió, o seguís peleando?",
 ["¿CÓMO HACEN","CHILLAR LA","GUITARRA?"],"Agarra","chille","¡IIIIH!",
 [(None,103),("Con distorsion",96),("Moves",87)],[(None,"señala"),("chille","susto"),("Agarra","explica"),("Con distorsion","festeja"),("Moves","explica"),("Te salio","señala")],
 [("Agarra","Con distorsion","PÚA CORTITA +","ROCE DEL PULGAR"),("Con distorsion","Moves","CON DISTORSIÓN","SALE EL CHILLIDO"),("Moves","Te salio","1 CENTÍMETRO,","OTRA NOTA")],
 ("Te salio","¿Te salió, o","seguís peleando?"),"der","barrido","luces","""
    P.tit(tp, w, "¡QUE CHILLE!", AC)
    c = (t * 1.1) % 1
    y0 = 256
    hit = c > 0.35
    g = max(0, 1 - (c - 0.35) / 0.65) if hit else 0
    tp.line([(26, y0)] + [(26 + k * 10.75, y0 + 15 * g * math.sin(k * 0.95 + t * 60) * math.sin(math.pi * k / 40)) for k in range(41)], 7, (255, 236, 190))
    d = -22 * (1 - smooth(min(1, c / 0.35))) + (16 * smooth(min(1, (c - 0.35) * 4)) if hit else 0)
    x, y = 232, y0 - 6 + d
    if hit:
        for i in range(9):
            q = i * 2 * math.pi / 9 + 0.3
            r0, r1 = 24 + 40 * (1 - g), 34 + 74 * (1 - g)
            tp.line([(x + 8 + r0 * math.cos(q), y0 + r0 * math.sin(q)), (x + 8 + r1 * math.cos(q), y0 + r1 * math.sin(q))], 7, P.lerp3(CARD, (255, 214, 90), g))
        s = 26 + 22 * g
        tp.text(362, 170 - 26 * (1 - g), "¡IIIH!", "arialblack", s, P.lerp3((120, 100, 60), (255, 214, 90), g))
    f = P.giro(x, y, 1, 14)
    tp.poly([f(-22, -34), f(22, -34), f(16, -10), f(0, 10), f(-16, -10)], fill=(226, 60, 70), outline=(24, 18, 10), w=3)
    tp.poly(P.suave([f(-104, -128), f(-30, -120), f(24, -84), f(38, -44), f(24, -20), f(2, -16), f(-24, -30), f(-60, -56), f(-116, -70)]), fill=(236, 188, 150), outline=(24, 18, 10), w=4)
    tp.poly(P.suave([f(24, -76), f(38, -48), f(28, -24), f(10, -26), f(10, -56)]), fill=(250, 220, 196), outline=(24, 18, 10), w=2)
    tp.text(240, 334, "PÚA + PULGAR A LA VEZ", "arialblack", 26, WHITE)
""",size=74,sfx="magia",tit="Cómo hacer CHILLAR la guitarra 🔥🎸",alts=("El armónico que suena a grito","Púa cortita y roce del pulgar"),
 desc="El armónico artificial con púa (pinch harmonic) sale cuando el costado del pulgar roza la cuerda justo después de la púa. Con distorsión se escucha mucho más, y según el punto donde pegás cambia la nota.",q="¿Te salió, o seguís peleando?",tags="#guitarraelectrica #pinchharmonic #rock #aprenderguitarra #curiosidadesdeguitarra")

v(377,"La media para practicar de noche","azul","lofi",
 "¡Una media te deja practicar de noche sin despertar a nadie! Metela abajo de las cuerdas, bien pegada al puente. El sonido queda seco y cortito, como de violín pellizcado. Vos escuchás cada nota, y los vecinos ni se enteran. ¡Y encima se nota enseguida si tocás desparejo! ¿A qué hora practicás vos?",
 ["UNA MEDIA PARA","PRACTICAR DE","NOCHE"],"Metela","media","¿UNA MEDIA?",
 [(None,120),("El sonido",89),("Y encima",114)],[(None,"señala"),("media","susto"),("Metela","explica"),("El sonido","explica"),("Y encima","festeja"),("A que","señala")],
 [("Metela","El sonido","ABAJO, PEGADA","AL PUENTE"),("El sonido","Y encima","SECO Y CORTITO,","PIZZICATO"),("Y encima","A que","SE NOTA SI TOCÁS","DESPAREJO")],
 ("A que","¿A qué hora","practicás?"),"izq","fundido","luces","""
    P.tit(tp, w, "MODO NOCHE", AC)
    tp.rect(24, 84, 456, 356, fill=(206, 146, 84))
    for i in range(7):
        tp.line([(24, 104 + i * 40), (456, 108 + i * 40 + 5 * math.sin(i))], 2, (188, 128, 68))
    for r, c in ((78, (110, 66, 34)), (71, (240, 206, 150)), (64, (110, 66, 34)), (57, (40, 24, 18))):
        tp.circle(78, 220, r, fill=c) if r < 60 else tp.ellipse(max(24, 78 - r), 220 - r, 78 + r, 220 + r, fill=c)
    tp.rect(392, 146, 424, 294, fill=(74, 42, 26), outline=TINTA, w=4, r=6)
    m = 6 * math.sin(t * 2)
    tp.poly(P.suave([(300, 128 + m * 0.3), (340, 122 + m * 0.3), (356, 160), (352, 230), (366, 288), (344, 318), (298, 312), (274, 296), (300, 270), (308, 210), (298, 158)]), fill=(236, 80, 90), outline=TINTA, w=4)
    for y in (150, 182, 214, 246):
        tp.line([(306, y), (350, y - 2)], 9, (255, 240, 226))
    tp.poly(P.suave([(276, 296), (300, 286), (308, 312), (290, 314)]), fill=(255, 240, 226), outline=TINTA, w=2)
    n = int(t * 4) % 6
    f = (t * 4) % 1
    for s in range(6):
        y = 166 + s * 21.6
        a = 5 * max(0, 1 - f * 2.4) if s == n else 0
        tp.line([(24 + k * 19, y + a * math.sin(math.pi * k / 20) * math.sin(t * 60 + k)) for k in range(21)], 2 + s * 0.7, (250, 244, 226))
    x = 198
    tp.circle(x, 166 + n * 21.6, 15 - 6 * f, fill=(255, 214, 90), outline=TINTA, w=3)
    tp.circle(414, 112, 20, fill=(255, 236, 170))
    tp.circle(423, 106, 17, fill=(206, 146, 84))
    for j in range(3):
        k = (t * 0.5 + j / 3) % 1
        tp.text(204 + 60 * k + j * 5, 136 - 34 * k, "Z", "arialblack", 16 + 16 * k, (90, 56, 34))
""",size=68,sfx="chime",tit="Una media para practicar de noche 🧦🎸",alts=("Que los vecinos ni se enteren","El truco del sonido cortito"),
 desc="Poné una media o un pañuelo abajo de las cuerdas, pegado al puente: apaga la vibración y queda un sonido corto y bajito, ideal para practicar técnica sin molestar.",q="¿A qué hora practicás vos?",tags="#guitarra #practicar #trucosdeguitarra #aprenderguitarra #curiosidadesdeguitarra")

v(378,"Por qué dice PIMA","turquesa","vals",
 "¿Por qué las partituras de guitarra dicen pima? Pulgar, índice, medio, anular: ¡P, I, M, A! El pulgar se ocupa de las tres cuerdas graves. Los otros tres, cada uno con la suya: tercera, segunda y primera. Repetí pima, pima, pima, ¡y ya tenés tu primer arpegio! ¿Te obedece el anular?",
 ["¿POR QUÉ LAS","PARTITURAS","DICEN PIMA?"],"Pulgar","pima","¿PIMA?",
 [(None,107),("El pulgar",80),("Repeti",156)],[(None,"señala"),("pima","susto"),("Pulgar","explica"),("El pulgar","explica"),("Repeti","festeja"),("Te obedece","señala")],
 [("Pulgar","El pulgar","PULGAR, ÍNDICE,","MEDIO, ANULAR"),("El pulgar","Repeti","CADA DEDO CON","SU CUERDA"),("Repeti","Te obedece","PIMA, PIMA, PIMA:","TU PRIMER ARPEGIO")],
 ("Te obedece","¿Te obedece","el anular?"),"izq","barrido","notas","""
    P.tit(tp, w, "P · I · M · A", AC, m=44)
    n = int(t * 3) % 4 if not TT or t >= TT["r"] or TT["a"] + 0.55 <= t < TT["g"] else 0 if t < TT["i"] or TT["g"] <= t < TT["o"] else 1 + int((t - TT["o"]) * 1.1) % 3 if t >= TT["o"] else 1 + (t >= TT["m"]) + (t >= TT["a"])
    f = (t * 3) % 1
    piel, som = (240, 196, 160), (206, 150, 116)
    for s in range(6):
        y = 104 + (5 - s) * 21
        toca = (3, 2, 1, 0)[n]
        on = (s == 4 and n == 0) or (s == 2 and n == 1) or (s == 1 and n == 2) or (s == 0 and n == 3)
        a = 5 * (1 - f) if on else 0
        tp.line([(306 + k * 9.4, 104 + s * 21 + a * math.sin(math.pi * k / 15) * math.sin(t * 50 + k)) for k in range(16)], 2 + s * 0.8, AC if on else (170, 176, 184))
    for i, (k, x, y, ang, L) in enumerate(((1, 194, 224, 8, 104), (2, 152, 216, 0, 120), (3, 111, 226, -9, 104), (0, 236, 268, 48, 86))):
        on = k == n
        b = 9 * math.sin(math.pi * f) if on else 0
        g = P.giro(x, y, 1, ang)
        tp.line([g(0, 8), g(0, -L + b)], 44, TINTA)
        tp.line([g(0, 10), g(0, -L + b)], 35, piel if not on else (255, 214, 150))
        px, py = g(0, -L + b + 2)
        tp.circle(px, py, 17, fill=((60, 130, 220), (236, 90, 70), (250, 170, 50), (150, 90, 200))[k] if on else som)
        tp.text(px, py, "PIMA"[k], "arialblack", 22, WHITE)
    tp.poly(P.suave([(92, 350), (84, 286), (90, 226), (140, 208), (206, 212), (244, 240), (250, 300), (236, 350)]), fill=piel, outline=TINTA, w=5)
    for i, l in enumerate("PIMA"):
        on = i == n
        tp.rect(300 + i * 38, 262, 334 + i * 38, 306, fill=((60, 130, 220), (236, 90, 70), (250, 170, 50), (150, 90, 200))[i] if on else (226, 230, 232), outline=TINTA, w=3, r=6)
        tp.text(317 + i * 38, 284, l, "arialblack", 26 if on else 21, WHITE if on else TINTA)
    tp.text(376, 334, ("PULGAR", "ÍNDICE", "MEDIO", "ANULAR")[n], "arialblack", 24, TINTA)
""",size=70,sfx="magia",tit="¿Por qué las partituras dicen PIMA? ✋🎸",alts=("Los nombres de tus dedos","Tu primer arpegio en 20 segundos"),
 desc="P, I, M y A son pulgar, índice, medio y anular. Regla básica: el pulgar toca las cuerdas 6, 5 y 4; el índice la 3, el medio la 2 y el anular la 1.",q="¿Te obedece el anular?",tags="#guitarra #arpegios #guitarraclasica #aprenderguitarra #curiosidadesdeguitarra",tt={'i': 'indice', 'm': 'medio', 'a': 'anular', 'g': 'El pulgar', 'o': 'Los otros', 'r': 'Repeti'})

v(379,"El reggae toca donde los demás callan","lima","reggae",
 "¿Por qué el reggae da ganas de moverse? ¡Porque la guitarra toca justo donde los demás callan! Contá uno, dos, tres, cuatro, y rasgueá en el dos y en el cuatro, cortito, soltando la mano enseguida. Y el bombo cae en el tres. ¡Ya estás en la playa! ¿Te sale sin acelerarte?",
 ["EL REGGAE TOCA","DONDE LOS DEMÁS","CALLAN"],"Conta","callan","¡AL REVÉS!",
 [(None,92),("Conta",91),("Ya estas",123)],[(None,"señala"),("callan","susto"),("Conta","explica"),("Y el bombo","explica"),("Ya estas","festeja"),("Te sale","señala")],
 [("Conta","Y el bombo","RASGUEÁ EN EL 2","Y EN EL 4"),("Y el bombo","Ya estas","EL BOMBO CAE","EN EL 3"),("Ya estas","Te sale","CORTITO Y","SIN APURO")],
 ("Te sale","¿Te sale sin","acelerarte?"),"der","circulo","hojas","""
    P.tit(tp, w, "UNO ¡CHAC! TRES ¡CHAC!", AC)
    v = t * 2.4
    n = int(v) % 4
    f = v % 1
    for i in range(4):
        x = 42 + i * 101
        on = i == n
        c = (60, 180, 90) if i % 2 else ((250, 206, 60) if i == 0 else (226, 60, 60))
        e = 8 * (1 - f) if on else 0
        tp.rect(x - e, 96 - e, x + 92 + e, 188 + e, fill=c if on else P.lerp3(c, (20, 30, 24), 0.62), outline=WHITE if on else P.lerp3(c, (20, 30, 24), 0.3), w=5 if on else 3, r=14)
        tp.text(x + 46, 128, str(i + 1), "arialblack", 40, WHITE)
        tp.text(x + 46, 166, ("...", "CHAC", "BOMBO", "CHAC")[i], "arialblack", 19, WHITE)
    toca = n % 2 == 1
    for s in range(6):
        y = 222 + s * 16
        a = 6 * max(0, 1 - f * 3) if toca else 0
        tp.line([(44 + k * 11.6, y + a * math.sin(math.pi * k / 20) * math.sin(t * 70 + k)) for k in range(21)], 2 + s * 0.6, (250, 240, 200) if toca and f < 0.4 else (110, 130, 116))
    P.pua(tp, 160, 262 + (40 * f if toca and f < 0.5 else 0) - 20, 1.0, AC, WHITE, 0)
    g = max(0, 1 - f * 3) if n == 2 else 0
    tp.circle(372, 268, 60 + 5 * g, fill=(226, 60, 60), outline=WHITE, w=6)
    tp.circle(372, 268, 45 + 4 * g, fill=(250, 244, 226), outline=(20, 30, 24), w=3)
    tp.circle(372, 268, 15 + 5 * g, fill=(60, 180, 90))
    if g > 0:
        for s in (-1, 1):
            tp.line([(372 + s * 78, 240), (372 + s * 78, 296)], 6, P.lerp3(CARD, (255, 220, 120), g)) if 372 + s * 78 < 452 else None
    tp.text(160, 338, "CORTITO", "arialblack", 27, AC)
""",size=62,sfx="chime",tit="El reggae toca donde los demás callan 🌴🎸",alts=("Uno, chac, tres, chac","El golpe que te hace mover"),
 desc="En el reggae la guitarra marca el 2 y el 4 con golpes cortos (skank), y en el ritmo one drop el bombo cae en el 3. Rasgueá y soltá la presión enseguida para que quede corto.",q="¿Te sale sin acelerarte?",tags="#guitarra #reggae #ritmo #aprenderguitarra #curiosidadesdeguitarra")

v(380,"La chacarera cuenta dos cosas a la vez","rojo","folk",
 "¡La chacarera te hace contar dos cosas a la vez! En el mismo tiempo, la mano da tres golpes, y el pie da dos. Se cruzan, y por eso dan ganas de zapatear. Probá: palmeá tres parejos, y meté el pie en dos. ¡Tu cabeza va a protestar! ¿Te salen las dos juntas?",
 ["LA CHACARERA","TE HACE CONTAR","DOBLE"],"En el mismo","dos","¡A LA VEZ!",
 [(None,138),("Se cruzan",93),("Proba",110)],[(None,"señala"),("dos","susto"),("En el mismo","explica"),("Se cruzan","explica"),("Tu cabeza","festeja"),("Te salen","señala")],
 [("En el mismo","Se cruzan","LA MANO: TRES","EL PIE: DOS"),("Se cruzan","Proba","POR ESO DAN","GANAS DE ZAPATEAR"),("Proba","Te salen","PALMAS EN 3,","PIE EN 2")],
 ("Te salen","¿Te salen las","dos juntas?"),"izq","persiana","hojas","""
    P.tit(tp, w, "3 CONTRA 2", AC)
    v = (t * 3.6) % 6
    n = int(v)
    f = v - n
    x = lambda k: 176 + k * 45
    cx = x(0) + 45 * v
    tp.line([(min(cx, x(5) + 28), 96), (min(cx, x(5) + 28), 268)], 5, TINTA)
    for fila, (y, marca, c, nom) in enumerate(((130, (0, 2, 4), (226, 60, 60), "MANO"), (232, (0, 3), (40, 110, 190), "PIE"))):
        tp.text(92, y, nom, "arialblack", 26, c)
        tp.line([(x(0), y), (x(5) + 30, y)], 4, (196, 180, 176))
        for k in range(6):
            fuerte = k in marca
            on = k == n
            r = (25 + 7 * (1 - f) if on else 21) if fuerte else 7
            tp.circle(x(k), y, r, fill=c if fuerte else (196, 180, 176), outline=TINTA if fuerte else None, w=4 if on else 3)
            if fuerte:
                tp.text(x(k), y, str(marca.index(k) + 1), "arialblack", 24, WHITE)
    p = 14 * max(0, 1 - f * 2.5) if n in (0, 2, 4) else 0
    a = 26 - p
    for s in (-1, 1):
        f2 = P.giro(176 + s * a, 320, 1, s * 14)
        tp.poly(P.suave([f2(-13, 26), f2(-15, -8), f2(-9, -30), f2(9, -30), f2(15, -8), f2(13, 26)]), fill=(240, 196, 160), outline=TINTA, w=3)
    if p > 6:
        for s in (-1, 1):
            tp.line([(176 + s * 44, 290), (176 + s * 58, 278)], 5, (226, 60, 60))
    al = 0 if (n in (0, 3) and f < 0.6) else 15
    P.zapatilla(tp, 318, 344, 0.95, -al, (120, 70, 40), TINTA)
    tp.line([(300, 348), (420, 348)], 6, TINTA)
""",size=66,sfx="boom",tit="La chacarera te hace contar DOS cosas a la vez 🇦🇷🥁",alts=("Tres contra dos","Por qué da ganas de zapatear"),
 desc="La chacarera combina 6/8 y 3/4: en el mismo compás conviven dos golpes y tres golpes. Ese cruce es el que le da el empuje.",q="¿Te salen las dos juntas?",tags="#chacarera #folklore #ritmo #guitarra #curiosidadesdeguitarra")
