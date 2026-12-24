v(334,"El cuatro que tiene diez cuerdas","turquesa","reggae",
 "¡Se llama cuatro, y tiene diez cuerdas! Es el cuatro puertorriqueño. El más antiguo tenía cuatro cuerdas, pero le fueron sumando, hasta llegar a cinco pares, y el nombre quedó. Lo escuchaste mil veces: es el que suena en Despacito. ¿Cuántas cuerdas tiene tu guitarra?",
 ["SE LLAMA CUATRO","Y TIENE DIEZ","CUERDAS"],"Es el cuatro","diez","¡DIEZ!",
 [(None,138),("pero le",80),("Lo escuchaste",92)],[(None,"señala"),("diez","susto"),("Es el cuatro","explica"),("pero le","explica"),("Lo escuchaste","festeja"),("Cuantas","señala")],
 [("Es el cuatro","pero le","EL MÁS ANTIGUO","TENÍA CUATRO"),("pero le","Lo escuchaste","HOY: CINCO PARES","= DIEZ"),("Lo escuchaste","Cuantas","SUENA EN","DESPACITO")],
 ("Cuantas","¿Cuántas cuerdas","tiene la tuya?"),"izq","barrido","hojas","""
    n = [4, 4, 6, 8, 10, 10, 10][int(t * 1.6) % 7]
    P.tit(tp, w, "CUATRO CON %d" % n, AC, m=40)
    cx, cy = 224, 216
    cuerpo = P.suave([(cx + 26 + a, cy + b) for a, b in ((-120, 0), (-108, -56), (-66, -80), (-26, -58), (4, -44), (30, -60), (64, -70), (96, -44), (106, 0), (96, 44), (64, 70), (30, 60), (4, 44), (-26, 58), (-66, 80), (-108, 56))])
    tp.poly(cuerpo, fill=(196, 116, 52), outline=TINTA, w=6)
    tp.poly([(250 + (x - 250) * 0.86, cy + (y - cy) * 0.84) for x, y in cuerpo], fill=(226, 156, 84))
    tp.circle(270, cy, 27, fill=(60, 34, 20), outline=(255, 226, 160), w=5)
    tp.rect(296, cy - 25, 452, cy + 25, fill=(74, 46, 30), outline=TINTA, w=4)
    for i in range(6):
        tp.line([(318 + i * 23, cy - 23), (318 + i * 23, cy + 23)], 3, (206, 206, 214))
    tp.rect(166, cy - 34, 180, cy + 34, fill=(60, 34, 20), outline=TINTA, w=3, r=3)
    pares = 5 if n > 4 else 4
    for p in range(pares):
        y0 = cy + (p - (pares - 1) / 2) * 11
        doble = n > 4 and p < n - 5 if n < 10 else True
        for d in ((-2, 2) if doble and n > 4 else (0,)):
            a = 3 * math.sin(t * 40 + p * 2) * (1 if (int(t * 5) % pares) == p else 0.2)
            tp.line([(174 + k * 27.8, y0 + d + a * math.sin(math.pi * k / 10)) for k in range(11)], 2.4, WHITE)
    k = 1 + 0.14 * max(0, 1 - ((t * 1.6) % 1) * 4)
    tp.circle(92, 318, 34 * k, fill=(255, 92, 60), outline=TINTA, w=5)
    tp.text(92, 318, str(n), "arialblack", 38 * k, WHITE)
    tp.text(286, 324, "CUERDAS", "arialblack", 34, TINTA)
""",size=66,sfx="magia",tit="Se llama cuatro… y tiene 10 cuerdas 🇵🇷🎸",alts=("El instrumento con el nombre equivocado","El sonido de Despacito"),
 desc="El cuatro puertorriqueño tiene diez cuerdas en cinco pares. Las versiones más antiguas tenían cuatro, y el nombre quedó. Christian Nieves lo toca en Despacito.",q="¿Cuántas cuerdas tiene tu guitarra?",tags="#cuatropuertorriqueño #puertorico #despacito #guitarra #curiosidadesdeguitarra")

v(335,"El banjo no nació en el campo","lacre","folk",
 "¡El banjo no lo inventaron los vaqueros! Lo crearon africanos esclavizados en América, recordando los instrumentos de su tierra. Uno de sus parientes es el akonting: una calabaza con cuero, un palo y tres cuerdas. Con los siglos, llegó a todo el mundo. ¡Y su raíz es africana! ¿Lo sabías?",
 ["EL BANJO NO LO","INVENTARON LOS","VAQUEROS"],"Lo crearon","vaqueros","¡NO, NO!",
 [(None,130),("Uno de sus",160),("Con los siglos",110)],[(None,"señala"),("vaqueros","susto"),("Lo crearon","explica"),("Uno de sus","explica"),("Y su raiz","festeja"),("Lo sabias","señala")],
 [("Lo crearon","Uno de sus","LO CREARON","AFRICANOS EN AMÉRICA"),("Uno de sus","Con los siglos","EL AKONTING:","CALABAZA Y CUERO"),("Con los siglos","Lo sabias","SU RAÍZ","ES AFRICANA")],
 ("Lo sabias","¿Lo","sabías?"),"der","persiana","hojas","""
    P.tit(tp, w, "PARIENTES", AC)

    def inst(x, y, viejo, ang):
        f = P.giro(x, y, 1, ang)
        tp.line([f(0, -30), f(0, -178)], 15 if viejo else 19, TINTA)
        tp.line([f(0, -30), f(0, -176)], 9 if viejo else 13, (150, 100, 56) if viejo else (96, 58, 36))
        if not viejo:
            tp.poly([f(-13, -176), f(13, -176), f(17, -206), f(-17, -206)], fill=(96, 58, 36), outline=TINTA, w=4)
            for s in (-1, 1):
                for k in (184, 198):
                    tp.circle(*f(s * 20, -k), 5, fill=(236, 226, 200), outline=TINTA, w=2)
        tp.circle(*f(0, 0), 62, fill=(206, 140, 66) if viejo else (190, 196, 208), outline=TINTA, w=5)
        if viejo:
            for i in range(14):
                q = i * math.pi / 7
                tp.line([f(48 * math.cos(q), 48 * math.sin(q)), f(56 * math.cos(q), 56 * math.sin(q))], 4, (110, 64, 26))
        else:
            for i in range(14):
                q = i * math.pi / 7
                tp.circle(*f(56 * math.cos(q), 56 * math.sin(q)), 4, fill=(120, 126, 140))
        tp.circle(*f(0, 0), 47, fill=(250, 240, 216), outline=TINTA, w=3)
        tp.poly([f(-20, 22), f(20, 22), f(20, 29), f(-20, 29)], fill=(110, 64, 26))
        m = 3 if viejo else 5
        for i in range(m):
            dx = (i - (m - 1) / 2) * (6 if viejo else 4.6)
            a = 2.4 * math.sin(t * 44 + i * 1.6)
            tp.line([f(dx * (1.4 - 0.05 * k) + a * math.sin(math.pi * k / 8), 25 - 24.5 * k) for k in range(9)], 2, TINTA)
    s = 4 * math.sin(t * 2.4)
    inst(120, 280, True, -8 + s)
    inst(348, 280, False, 8 - s)
    u = (t * 0.8) % 1
    for j in range(3):
        x = 206 + 22 * j
        on = int(t * 4) % 3 == j
        tp.poly([(x, 196), (x + 18, 210), (x, 224)], fill=AC if on else (214, 176, 130))
""",size=72,sfx="chime",tit="El banjo NO lo inventaron los vaqueros 🪕🌍",alts=("La raíz africana del banjo","De una calabaza al country"),
 desc="El banjo lo crearon africanos esclavizados y sus descendientes en el Caribe y Norteamérica, a partir de instrumentos de África Occidental como el akonting, hecho con una calabaza, cuero, un palo y tres cuerdas.",q="¿Lo sabías?",tags="#banjo #africa #historiadelamusica #musica #curiosidadesdeguitarra")

v(336,"Cien metrónomos y ningún músico","pizarra","lofi",
 "¡Esta obra la tocan cien metrónomos, y ni un solo músico! Es de György Ligeti, y se estrenó en Holanda, en mil novecientos sesenta y tres. Les dan cuerda a todos, los sueltan juntos, y se van apagando de a uno, hasta que queda el silencio. ¿Es música, o no?",
 ["CIEN METRÓNOMOS","Y NI UN SOLO","MÚSICO"],"Es de","musico","¡NI UNO!",
 [(None,146),("Les dan",91),("hasta",89)],[(None,"señala"),("musico","susto"),("Es de","explica"),("Les dan","explica"),("hasta","susto"),("Es musica","señala")],
 [("Es de","Les dan","GYÖRGY LIGETI,","HOLANDA, 1963"),("Les dan","hasta","LOS SUELTAN","TODOS JUNTOS"),("hasta","Es musica","GANA EL ÚLTIMO","QUE SE APAGA")],
 ("Es musica","¿Es música,","o no?"),"izq","circulo","notas","""
    c = max(0, min(1, (t - TT["a"]) / max(0.6, TT["s"] - TT["a"]))) if TT else (t % 5.5) / 5.5
    N = 15
    orden = [(i * 7 + 3) % N for i in range(N)]
    vivos = max(0 if TT else 1, N - int(max(0, c - 0.02) / 0.96 * N))
    P.tit(tp, w, "SILENCIO…" if vivos == 0 else "SUENAN 100" if vivos == N else "QUEDAN %d" % max(1, round(100 * (vivos / N) ** 1.4)), AC)
    for i in range(N):
        x, y = 74 + (i % 5) * 83, 138 + (i // 5) * 90
        v = orden[i] < vivos
        col = ((206, 104, 62), (90, 150, 210), (226, 178, 70), (150, 110, 190), (100, 180, 120))[(i * 2 + i // 5) % 5] if v else (92, 112, 104)
        tp.poly([(x - 13, y - 48), (x + 13, y - 48), (x + 27, y + 24), (x - 27, y + 24)], fill=col, outline=(20, 34, 28), w=4)
        tp.poly([(x - 7, y - 38), (x + 7, y - 38), (x + 15, y + 6), (x - 15, y + 6)], fill=(240, 232, 208) if v else (124, 142, 134))
        q = math.radians(30 * math.sin(t * (5.4 + 0.37 * ((i * 5) % 11)) + i)) if v else 0
        tp.line([(x, y + 8), (x + 62 * math.sin(q), y + 8 - 62 * math.cos(q))], 4, (20, 34, 28))
        tp.circle(x + 40 * math.sin(q), y + 8 - 40 * math.cos(q), 6, fill=(20, 34, 28))
""",size=62,sfx="boom",tit="Cien metrónomos… y ni un solo músico ⏱️🎶",alts=("La obra que se apaga sola","¿Esto es música?"),
 desc="Poème symphonique, de György Ligeti, es para 100 metrónomos. Se estrenó en Hilversum, Holanda, en 1963: arrancan todos juntos y se van quedando sin cuerda hasta que suena uno solo.",q="¿Es música, o no?",tags="#metronomo #ligeti #musicacontemporanea #musica #curiosidadesdeguitarra",tt={'a': 'apagando', 's': 'silencio'})

v(337,"El poema que no era para la banda","rojo","rock",
 "¡La balada más famosa de los Red Hot Chili Peppers no era para la banda! Anthony Kiedis la tenía como un poema, en su cuaderno. El productor Rick Rubin la encontró, y le dijo: mostrásela a los demás. Se las cantó, y salieron corriendo a buscar sus instrumentos. ¿Qué hay en tu cuaderno?",
 ["ESTA BALADA NO","ERA PARA LOS","RED HOT"],"Anthony","banda","¡NO ERA!",
 [(None,89),("El productor",87),("Se las canto",96)],[(None,"señala"),("banda","susto"),("Anthony","explica"),("El productor","explica"),("Se las canto","festeja"),("Que hay","señala")],
 [("Anthony","El productor","UN POEMA EN","SU CUADERNO"),("El productor","Se las canto","RICK RUBIN:","MOSTRÁSELA"),("Se las canto","Que hay","ASÍ NACIÓ","UNDER THE BRIDGE")],
 ("Que hay","¿Qué hay en","tu cuaderno?"),"der","fundido","luces","""
    P.tit(tp, w, "UNDER THE BRIDGE", AC, m=36)
    tp.ellipse(292, 84, 352, 144, fill=(255, 214, 120))
    for i, (x, a) in enumerate(((60, 74), (100, 104), (142, 66), (180, 92), (222, 58), (262, 84), (304, 62), (344, 98), (390, 70))):
        tp.rect(x, 262 - a, x + 34, 262, fill=(196, 170, 176))
        for k in range(int(a // 24)):
            if (i * 3 + k * 5 + int(t * 1.5)) % 4:
                tp.rect(x + 7, 262 - a + 10 + k * 22, x + 14, 262 - a + 20 + k * 22, fill=(255, 238, 180))
                tp.rect(x + 20, 262 - a + 10 + k * 22, x + 27, 262 - a + 20 + k * 22, fill=(255, 238, 180))
    tp.rect(46, 226, 452, 246, fill=(120, 70, 74), outline=TINTA, w=4)
    arco = [(82, 356)] + [(250 - 148 * math.cos(q), 356 - 104 * math.sin(q)) for q in [i * math.pi / 16 for i in range(17)]] + [(418, 356)]
    tp.poly([(46, 244), (452, 244), (452, 356)] + arco[::-1] + [(46, 356)], fill=(160, 100, 98), outline=TINTA, w=4)
    f = P.giro(250, 312, 1, 4 * math.sin(t * 2))
    tp.poly([f(-62, -34), f(0, -28), f(62, -34), f(62, 34), f(0, 40), f(-62, 34)], fill=(255, 250, 236), outline=TINTA, w=4)
    tp.line([f(0, -28), f(0, 40)], 4, TINTA)
    n = (t * 5) % 12
    for i in range(8):
        k = max(0, min(1, n - i))
        x0 = -53 if i < 4 else 9
        y0 = -20 + (i % 4) * 14
        if k > 0:
            tp.line([f(x0, y0), f(x0 + (42 - (i * 11) % 14) * k, y0 + 2)], 4, (90, 100, 170))
    P.corazon(tp, 250, 262 + 3 * math.sin(t * 5), 10, AC)
    P.notas(tp, t, 120, 380, 218, 118, 3, TINTA, 0.7)
""",size=70,sfx="magia",tit="Esta balada NO era para los Red Hot 🌉🎸",alts=("El poema que encontró Rick Rubin","Cómo nació Under the Bridge"),
 desc="Under the Bridge era un poema personal de Anthony Kiedis, que pensaba que no iba con los Red Hot Chili Peppers. El productor Rick Rubin lo leyó en su cuaderno y le insistió para que se lo mostrara a la banda.",q="¿Qué hay en tu cuaderno?",tags="#guitarra #redhotchilipeppers #underthebridge #rock #curiosidadesdeguitarra")

v(338,"El número uno que fue relleno","oro","bossa",
 "¡El tema más famoso de Paco de Lucía salió para rellenar! Al disco Fuente y caudal le faltaba una canción, en mil novecientos setenta y tres. Se pusieron a improvisar en el estudio, sobre una rumba. ¡Así nació Entre dos aguas, y llegó al número uno! ¿Vos improvisás, o no te animás?",
 ["EL TEMA MÁS","FAMOSO DE PACO","FUE RELLENO"],"Al disco","rellenar","¡DE RELLENO!",
 [(None,92),("Se pusieron",87),("Asi nacio",98)],[(None,"señala"),("rellenar","susto"),("Al disco","explica"),("Se pusieron","explica"),("Asi nacio","festeja"),("Vos","señala")],
 [("Al disco","Se pusieron","FUENTE Y CAUDAL,","1973"),("Se pusieron","Asi nacio","IMPROVISARON","EN EL ESTUDIO"),("Asi nacio","Vos","NÚMERO UNO","EN ESPAÑA")],
 ("Vos","¿Vos improvisás,","o no te animás?"),"izq","barrido","luces","""
    P.tit(tp, w, "ENTRE DOS AGUAS", AC)
    g = 7 * math.sin(t * 2.1)
    guitar(tp, 212, 214 + 7 * math.sin(t * 2.1 + 1), 0.48, 76 + g, "criolla")
    for lado, cols in ((0, ((26, 78, 150), (44, 116, 196), (92, 170, 232))), (1, ((14, 96, 84), (26, 140, 118), (92, 206, 170)))):
        for j, c in enumerate(cols):
            if lado == 0:
                y = 138 - j * 17
                pts = [(24 + i * 14.4, y + 9 * math.sin(i * 0.62 + t * (2.4 - 0.4 * j) + j)) for i in range(31)]
                pts = [(x, max(y2, 82 + j * 0)) for x, y2 in pts]
                tp.poly([(24, 76)] + pts + [(456, 76)], fill=c)
            else:
                y = 290 + j * 18
                pts = [(24 + i * 14.4, y + 9 * math.sin(i * 0.58 - t * (2.2 - 0.4 * j) + j)) for i in range(31)]
                tp.poly([(24, 356)] + pts + [(456, 356)], fill=c)
    for j in range(6):
        k = 0.5 + 0.5 * math.sin(t * 6 + j * 1.7)
        tp.circle(56 + (j * 83) % 380, 326 + (j * 11) % 22, 2 + 3 * k, fill=(226, 255, 246))
    P.notas(tp, t, 52, 104, 262, 186, 2, AC, 0.8)
""",size=68,sfx="chime",tit="El tema más famoso de Paco de Lucía fue relleno 🌊🎸",alts=("Improvisado en el estudio… y número uno","Cómo nació Entre dos aguas"),
 desc="A Paco de Lucía le faltaba un tema para completar Fuente y caudal (1973). Improvisaron una rumba en el estudio, la llamaron Entre dos aguas y terminó siendo número uno en España.",q="¿Vos improvisás, o no te animás?",tags="#guitarra #pacodelucia #flamenco #entredosaguas #curiosidadesdeguitarra")

v(339,"La novia que corrigió a Spinetta","violeta","vals",
 "¡La novia de Spinetta le corrigió la letra de Muchacha ojos de papel! Él tenía diecinueve años, y la escribió para ella: Cristina Bustamante. Cuando se la cantó, ella le dijo que una parte sonaba a catálogo de ropa interior. ¡Y la cambiaron entre los dos! ¿A quién le mostrás tus temas primero?",
 ["LA NOVIA LE","CORRIGIÓ LA","LETRA A SPINETTA"],"El tenia","corrigio","¡CORREGIDA!",
 [(None,120),("Cuando",115),("la cambiaron",114)],[(None,"señala"),("corrigio","susto"),("El tenia","explica"),("Cuando","susto"),("la cambiaron","festeja"),("A quien","señala")],
 [("El tenia","Cuando","19 AÑOS Y","ENAMORADO"),("Cuando","la cambiaron","¿CATÁLOGO DE","ROPA INTERIOR?"),("la cambiaron","A quien","QUEDÓ UN CLÁSICO","DEL ROCK NACIONAL")],
 ("A quien","¿A quién le mostrás","tus temas?"),"der","circulo","luces","""
    P.tit(tp, w, "OJOS DE PAPEL", AC)
    papel, som = (250, 244, 228), (214, 200, 178)
    b = 1 if (t * 0.7) % 1 < 0.9 else 0.12
    cx, cy = 134, 216
    tp.poly([(cx - 78, 352), (cx - 92, 250), (cx - 80, 150), (cx - 40, 102), (cx, 92), (cx + 40, 102), (cx + 80, 150), (cx + 92, 250), (cx + 78, 352)], fill=(120, 64, 60), outline=(255, 160, 240), w=4)
    tp.ellipse(cx - 56, cy - 76, cx + 56, cy + 76, fill=(238, 196, 164), outline=(60, 34, 40), w=4)
    tp.poly([(cx - 60, cy - 24), (cx - 48, cy - 74), (cx, cy - 92), (cx + 48, cy - 74), (cx + 60, cy - 24), (cx + 22, cy - 52), (cx - 6, cy - 46)], fill=(120, 64, 60))
    for s in (-1, 1):
        x = cx + s * 25
        tp.poly([(x - 21, cy), (x - 8, cy - 14 * b - 2), (x + 8, cy - 14 * b - 2), (x + 21, cy), (x + 8, cy + 14 * b + 2), (x - 8, cy + 14 * b + 2)], fill=papel, outline=som, w=3)
        if b > 0.5:
            tp.circle(x + 5 * math.sin(t * 1.4), cy, 8, fill=(90, 60, 170))
            tp.circle(x + 5 * math.sin(t * 1.4) + 3, cy - 3, 2.6, fill=WHITE)
        for k in (-1, 0, 1):
            tp.line([(x + k * 9, cy - 14 * b - 3), (x + k * 13, cy - 24 * b - 5)], 3, papel)
    tp.poly([(cx - 5, cy + 22), (cx + 7, cy + 22), (cx + 1, cy + 10)], fill=(222, 170, 140))
    tp.ellipse(cx - 15, cy + 38, cx + 15, cy + 50, fill=(210, 80, 90))
    tp.rect(258, 104, 442, 336, fill=papel, outline=som, w=4, r=5)
    k = P.paso(t, TT, "x", dur=1.2)
    for i in range(6):
        y = 132 + i * 34
        tp.line([(276, y), (276 + (146 - (i * 37) % 50), y)], 7, (170, 160, 176))
    y = 132 + 2 * 34
    tp.line([(270, y + 5), (270 + 158 * k, y - 5)], 7, (226, 50, 70))
    px, py = 270 + 158 * k, y - 5
    tp.poly([(px, py), (px + 9, py - 22), (px + 22, py - 10)], fill=(240, 210, 160), outline=(60, 34, 40), w=2)
    tp.poly([(px + 9, py - 22), (px + 38, py - 56), (px + 53, py - 43), (px + 22, py - 10)], fill=(255, 190, 60), outline=(60, 34, 40), w=3)
    if k > 0.9:
        P.corazon(tp, 408, 310, 14 + 2 * math.sin(t * 6), (226, 50, 70))
""",size=62,sfx="magia",tit="La novia le corrigió la letra a Spinetta 📝🎸",alts=("¿Catálogo de ropa interior?","La historia de Muchacha ojos de papel"),
 desc="Luis Alberto Spinetta tenía 19 años cuando grabó Muchacha (ojos de papel), dedicada a su novia Cristina Bustamante. Ella contó que una imagen de la letra le sonaba a catálogo de ropa interior, y lo ayudó con la versión final.",q="¿A quién le mostrás tus temas primero?",tags="#guitarra #spinetta #almendra #rocknacional #curiosidadesdeguitarra",tt={'x': 'la cambiaron'})

v(340,"El videojuego que entró a la biblioteca","lima","pop",
 "¡La música de Mario Bros está guardada en la Biblioteca del Congreso de Estados Unidos! La compuso Koji Kondo, en mil novecientos ochenta y cinco, para una consola con apenas cinco canales de sonido. En dos mil veintitrés fue la primera música de un videojuego en entrar al registro. ¿La tarareaste recién?",
 ["LA MÚSICA DE","MARIO ENTRÓ A LA","BIBLIOTECA"],"La compuso","Congreso","¡EN SERIO!",
 [(None,141),("para una",119),("En dos",107)],[(None,"señala"),("Congreso","susto"),("La compuso","explica"),("para una","explica"),("En dos","festeja"),("La tarareaste","señala")],
 [("La compuso","para una","KOJI KONDO,","1985"),("para una","En dos","SOLO CINCO CANALES","DE SONIDO"),("En dos","La tarareaste","LA PRIMERA DE","UN VIDEOJUEGO")],
 ("La tarareaste","¿La tarareaste","recién?"),"izq","persiana","luces","""
    P.tit(tp, w, "NIVEL 1", AC)
    s = 9
    for i in range(48):
        for k in range(3):
            c = (190, 104, 52) if (i + k * 2) % 4 else (120, 60, 30)
            tp.rect(24 + i * s, 328 + k * s, 24 + i * s + s - 1, 328 + k * s + s - 1, fill=c)
    v = (t * 1.25) % 1
    alto = 4 * v * (1 - v)
    golpe = max(0, 1 - abs(v - 0.5) * 7)
    for j, x in enumerate((168, 222, 276)):
        y = 158 - (12 * golpe if j == 1 else 0)
        tp.rect(x, y, x + 52, y + 52, fill=(255, 190, 50) if j == 1 else (206, 116, 58), outline=(20, 28, 22), w=4)
        if j == 1:
            tp.circle(x + 20, y + 36, 7, fill=(120, 60, 10))
            tp.rect(x + 24, y + 12, x + 29, y + 36, fill=(120, 60, 10))
            tp.rect(x + 24, y + 12, x + 39, y + 18, fill=(120, 60, 10))
        else:
            tp.line([(x, y + 26), (x + 52, y + 26)], 3, (120, 60, 30))
            tp.line([(x + 26, y), (x + 26, y + 26)], 3, (120, 60, 30))
    px = ["..RRRRR...", ".RRRRRRRR.", ".MMPPNP...", "MPMPPPNPP.", ".MPPPPNN..", "..PPPPP...", ".AABAAB...", "AAABBBBAA.", "PPBBBBBBPP", "..BB..BB..", ".MMM..MMM."]
    col = {"R": (70, 130, 240), "M": (90, 52, 28), "P": (244, 200, 156), "N": (30, 24, 24), "A": (255, 150, 60), "B": (60, 180, 110)}
    x0, y0 = 248 - 35, 251 - 40 * alto + 0
    for r, fila in enumerate(px):
        for q, ch in enumerate(fila):
            if ch in col:
                tp.rect(x0 + q * 7, y0 + r * 7, x0 + q * 7 + 7, y0 + r * 7 + 7, fill=col[ch])
    if v > 0.5:
        k = (v - 0.5) / 0.5
        P.nota(tp, 246 + 40 * k, 140 - 6 * math.sin(math.pi * k), 0.9, AC)
    for j in range(3):
        k = abs(math.cos(t * 4 + j))
        tp.ellipse(82 + j * 0 - 15 * k, 128 + j * 58 - 18, 82 + 15 * k, 128 + j * 58 + 18, fill=(255, 214, 70), outline=(150, 100, 20), w=3)
    tp.rect(372, 236, 424, 328, fill=(60, 190, 90), outline=(20, 28, 22), w=4)
    tp.rect(362, 214, 434, 242, fill=(60, 190, 90), outline=(20, 28, 22), w=4)
    tp.rect(380, 246, 390, 326, fill=(150, 236, 150))
    tp.text(398, 120, "x%02d" % (int(t * 4) % 100), "arialblack", 34, (255, 214, 70))
""",size=60,sfx="chime",tit="La música de Mario entró a la Biblioteca del Congreso 🍄🎶",alts=("La primera de un videojuego","Cinco canales y un clásico eterno"),
 desc="El tema de Super Mario Bros. (1985), de Koji Kondo, fue en 2023 la primera música de un videojuego elegida para el Registro Nacional de Grabaciones de la Biblioteca del Congreso de Estados Unidos.",q="¿La tarareaste recién?",tags="#mariobros #kojikondo #videojuegos #musica #curiosidadesdeguitarra")

v(341,"El tubito que hace hablar a la guitarra","cian","rock",
 "¡A Jon Bon Jovi no le gustaba Livin' on a Prayer! La primera versión le parecía floja, y casi la deja afuera. Richie Sambora lo convenció de insistir. Cambiaron el bajo, y sumaron un tubito que va a la boca, y hace hablar a la guitarra. ¡Fue número uno! ¿Hacés el guau guau?",
 ["A BON JOVI NO LE","GUSTABA SU TEMA","MÁS FAMOSO"],"La primera","gustaba","¿EN SERIO?",
 [(None,103),("Richie",96),("sumaron",91)],[(None,"señala"),("gustaba","susto"),("La primera","explica"),("Richie","explica"),("Fue numero","festeja"),("Haces","señala")],
 [("La primera","Richie","CASI LA","DEJA AFUERA"),("Richie","sumaron","SAMBORA INSISTIÓ","Y CAMBIÓ EL BAJO"),("sumaron","Haces","EL TALK BOX:","UN TUBITO EN LA BOCA")],
 ("Haces","¿Hacés el","guau guau?"),"der","barrido","luces","""
    P.tit(tp, w, "TALK BOX", AC)
    guitar(tp, 96, 272, 0.36, -14 + 3 * math.sin(t * 5), "electrica")
    tp.rect(182, 270, 288, 346, fill=(60, 66, 84), outline=WHITE, w=5, r=10)
    tp.circle(235, 308, 24, fill=(24, 28, 38), outline=(150, 160, 184), w=4)
    tp.circle(235, 308, 9 + 4 * abs(math.sin(t * 9)), fill=AC)
    tp.line([(124, 306), (150, 332), (182, 326)], 6, (230, 90, 70))
    p0, p1, p2, p3 = (262, 272), (246, 96), (300, 262), (354, 232)

    def bez(u):
        a = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        return tuple(a[0] * p0[i] + a[1] * p1[i] + a[2] * p2[i] + a[3] * p3[i] for i in (0, 1))
    m = abs(math.sin(t * 6))
    cx, cy = 376, 204
    tp.circle(cx, cy, 62, fill=(238, 194, 158), outline=(12, 14, 20), w=5)
    tp.poly([(cx + 64 * math.cos(q), cy + 64 * math.sin(q)) for q in [math.pi * 1.0 + i * math.pi * 1.1 / 14 for i in range(15)]] + [(cx + 30, cy - 18), (cx + 6, cy - 34), (cx - 30, cy - 24)], fill=(120, 74, 36))
    for d in (-20, 16):
        tp.circle(cx + d, cy - 6, 6, fill=(12, 14, 20))
    tp.ellipse(cx - 34, cy + 26 - 5 - 15 * m, cx + 2, cy + 26 + 5 + 15 * m, fill=(110, 24, 40), outline=(12, 14, 20), w=3)
    pts = [bez(i / 30) for i in range(31)]
    tp.line(pts, 19, (150, 210, 226))
    tp.line(pts, 12, (30, 52, 66))
    for j in range(4):
        u = (t * 0.7 + j / 4) % 1
        tp.circle(*bez(u), 6.5, fill=(255, 210, 90))
    tp.text(376, 312, "GUAU" if m > 0.5 else "GÜIU", "arialblack", 34 + 8 * m, (255, 210, 90))
""",size=66,sfx="boom",tit="A Bon Jovi NO le gustaba su tema más famoso 🎤🎸",alts=("El tubito que hace hablar a la guitarra","Casi deja afuera Livin' on a Prayer"),
 desc="A Jon Bon Jovi no lo convencía la primera versión de Livin' on a Prayer. Richie Sambora insistió, cambiaron la línea de bajo y sumaron el talk box: un tubo que lleva el sonido de la guitarra a la boca.",q="¿Hacés el guau guau con la boca?",tags="#guitarra #bonjovi #talkbox #rock #curiosidadesdeguitarra")

v(342,"La tormenta que terminó en canción","azul","folk",
 "¡Una tormenta inspiró Cuán grande es Él! En mil ochocientos ochenta y cinco, el sueco Carl Boberg volvía a su casa, y lo agarraron los truenos. Cuando paró, abrió la ventana: la bahía estaba quieta, y sonaban campanas. Esa noche escribió la letra. ¿Qué tormenta te hizo cantar a vos?",
 ["UNA TORMENTA","INSPIRÓ ESTA","CANCIÓN"],"En mil","tormenta","¡CON TRUENOS!",
 [(None,85),("Cuando paro",105),("Esa noche",101)],[(None,"señala"),("tormenta","susto"),("En mil","explica"),("Cuando paro","explica"),("Esa noche","festeja"),("Que tormenta","señala")],
 [("En mil","Cuando paro","CARL BOBERG,","SUECIA, 1885"),("Cuando paro","Esa noche","CALMA, Y","CAMPANAS DE FONDO"),("Esa noche","Que tormenta","CUÁN GRANDE","ES ÉL")],
 ("Que tormenta","¿Qué tormenta","te hizo cantar?"),"izq","fundido","luces","""
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "DESPUÉS, LA CALMA" if u > 0.6 else "PRIMERO, EL TRUENO", AC, m=40)
    cielo = P.lerp3((70, 84, 120), (160, 218, 250), u)
    tp.rect(24, 84, 456, 270, fill=cielo)
    if u > 0.3:
        r = 34 * min(1, (u - 0.3) / 0.6)
        P.rayos(tp, 372, 136, r + 6, r + 18, 12, (255, 206, 80), t, 5)
        tp.circle(372, 136, r, fill=(255, 214, 90))
    tp.rect(24, 262, 456, 356, fill=P.lerp3((38, 60, 96), (74, 154, 206), u))
    for j in range(3):
        y = 280 + j * 26
        a = 10 - 8 * u
        tp.line([(30 + i * 14, y + a * math.sin(i * 0.8 + t * 4 + j * 2)) for i in range(31)], 4, P.lerp3((90, 120, 160), (190, 230, 250), u))
    tp.poly([(24, 268), (24, 214), (96, 196), (178, 222), (232, 268)], fill=P.lerp3((40, 70, 60), (96, 176, 96), u))
    x, y = 116, 204
    tp.rect(x - 26, y - 36, x + 26, y + 14, fill=(250, 246, 236), outline=TINTA, w=4)
    tp.poly([(x - 34, y - 34), (x, y - 62), (x + 34, y - 34)], fill=(200, 70, 60), outline=TINTA, w=4)
    tp.rect(x + 14, y - 92, x + 40, y + 14, fill=(250, 246, 236), outline=TINTA, w=4)
    tp.poly([(x + 9, y - 90), (x + 27, y - 116), (x + 45, y - 90)], fill=(200, 70, 60), outline=TINTA, w=4)
    q = 0.5 * math.sin(t * 6) * u
    tp.poly([(x + 27 + 9 * math.sin(q) - 7, y - 64), (x + 27, y - 82), (x + 27 + 9 * math.sin(q) + 7, y - 64)], fill=(255, 200, 60), outline=TINTA, w=2)
    if u < 0.5:
        for dx, dy, r in ((210, 124, 24), (246, 120, 32), (286, 122, 29), (322, 128, 22)):
            tp.circle(dx, dy, r, fill=(48, 56, 80))
        for i in range(26):
            k = (t * 2.4 + i * 0.137) % 1
            gx = 40 + (i * 47) % 400
            tp.line([(gx, 142 + 116 * k), (gx - 6, 156 + 116 * k)], 3, (170, 196, 230))
        if (t * 1.7) % 1 < 0.45:
            tp.poly([(276, 134), (250, 190), (272, 190), (246, 252), (306, 176), (280, 176), (300, 134)], fill=(255, 230, 110), outline=(255, 250, 220), w=3)
    else:
        P.notas(tp, t, 190, 320, 220, 128, 3, WHITE, 0.8)
""",size=66,sfx="boom",tit="Una tormenta inspiró Cuán grande es Él ⛈️🎶",alts=("Primero el trueno, después la canción","El poema de Carl Boberg"),
 desc="En 1885, el sueco Carl Boberg volvía de una reunión cuando lo sorprendió una tormenta. Al pasar, vio la bahía en calma y escuchó campanas. Esa noche escribió el poema que hoy conocemos como Cuán grande es Él.",q="¿Qué tormenta te hizo cantar a vos?",tags="#cuangrandeesel #musicacristiana #historiasdecanciones #guitarra #curiosidadesdeguitarra",tt={'x': 'Cuando paro'})

v(343,"Tres hermanos y veinticinco países","naranja","pop",
 "¡Tres hermanos de Guatemala pusieron a cantar a más de veinticinco países! Josh, Luis y Samy Morales arrancaron en el año dos mil, en la ciudad de San Marcos. Así nació Miel San Marcos. Hoy sus canciones se cantan en iglesias de todo el continente. ¿Qué tema de ellos tocás vos?",
 ["TRES HERMANOS,","25 PAÍSES Y UNA","SOLA BANDA"],"Josh","veinticinco","¡25 PAÍSES!",
 [(None,103),("Asi nacio",139),("Hoy sus",91)],[(None,"señala"),("veinticinco","susto"),("Josh","explica"),("Asi nacio","explica"),("Hoy sus","festeja"),("Que tema","señala")],
 [("Josh","Asi nacio","SAN MARCOS,","GUATEMALA, 2000"),("Asi nacio","Hoy sus","NACE MIEL","SAN MARCOS"),("Hoy sus","Que tema","SE CANTAN EN","TODO EL CONTINENTE")],
 ("Que tema","¿Qué tema de ellos","tocás vos?"),"der","circulo","luces","""
    P.tit(tp, w, "TRES HERMANOS", AC, m=42)
    for i in range(8):
        for j in range(4):
            x = 44 + i * 56 + (28 if j % 2 else 0)
            y = 110 + j * 48
            if 50 < x < 432:
                k = 0.5 + 0.5 * math.sin(t * 2.4 + i * 0.8 - j)
                tp.poly([(x + 29 * math.cos(math.radians(60 * q + 30)), y + 29 * math.sin(math.radians(60 * q + 30))) for q in range(6)], fill=P.lerp3((255, 236, 190), (255, 196, 74), k), outline=(236, 160, 40), w=3)
    tp.rect(24, 330, 456, 356, fill=(112, 62, 24))
    b = 4 * abs(math.sin(t * 5))
    P.monigote(tp, 104, 338 - b, 1.2, (40, 60, 110), pelo=(34, 24, 20), brazos=(70, 40), boca=0.3)
    guitar(tp, 112, 290 - b, 0.23, 58, "acustica")
    P.monigote(tp, 240, 338 - b, 1.3, (200, 50, 50), pelo=(34, 24, 20), brazos=(150 + 14 * math.sin(t * 5), 60), boca=0.6 + 0.4 * abs(math.sin(t * 8)))
    tp.line([(284, 244 - b), (262, 226 - b)], 9, (40, 42, 52))
    tp.circle(262, 224 - b, 9, fill=(150, 156, 170), outline=TINTA, w=3)
    P.monigote(tp, 374, 338 - b, 1.2, (60, 130, 90), pelo=(34, 24, 20), brazos=(60 + 40 * math.sin(t * 10), 60 - 40 * math.sin(t * 10)), boca=0.3)
    for dx, r, c in ((-26, 26, (226, 60, 60)), (28, 26, (226, 60, 60))):
        tp.ellipse(374 + dx - r, 276, 374 + dx + r, 296, fill=WHITE, outline=TINTA, w=4)
        tp.rect(374 + dx - r, 286, 374 + dx + r, 318, fill=c, outline=TINTA, w=4, r=4)
""",size=66,sfx="magia",tit="Tres hermanos que hacen cantar a 25 países 🇬🇹🎶",alts=("Así nació Miel San Marcos","De San Marcos al mundo"),
 desc="Miel San Marcos arrancó en el año 2000 con los hermanos Josh, Luis y Samy Morales, en San Marcos, Guatemala. Desde entonces llevaron su música a más de 25 países.",q="¿Qué tema de ellos tocás vos?",tags="#mielsanmarcos #musicacristiana #adoracion #guatemala #curiosidadesdeguitarra")

v(344,"El tango y el reggaetón son primos","verde","milonga",
 "¡El tango y el reggaetón comparten el mismo ritmo! Contá hasta ocho, y aplaudí en el uno, el cuatro y el siete. Tres, más tres, más dos. Está en la milonga, en la habanera cubana, y en casi todo el reggaetón. ¡Son primos lejanos! ¿Te animás a rasguearlo?",
 ["EL TANGO Y EL","REGGAETÓN SON","PRIMOS"],"Conta","mismo","¡EL MISMO!",
 [(None,143),("Conta",92),("Son primos",128)],[(None,"señala"),("mismo","susto"),("Conta","explica"),("Esta en","explica"),("Son primos","festeja"),("Te animas","señala")],
 [("Conta","Tres","CONTÁ HASTA 8:","EL 1, EL 4 Y EL 7"),("Tres","Son primos","3 + 3 + 2","EN TODOS LADOS"),("Son primos","Te animas","PRIMOS","LEJANOS")],
 ("Te animas","¿Te animás a","rasguearlo?"),"izq","barrido","luces","""
    P.tit(tp, w, "3 + 3 + 2", AC)
    n = int(t * 4) % 8
    f = (t * 4) % 1
    cols = ((226, 60, 60), (40, 130, 220), (255, 170, 40))
    for i in range(8):
        g = 0 if i < 3 else 1 if i < 6 else 2
        fuerte = i in (0, 3, 6)
        x = 34 + i * 52.4
        on = i == n
        e = 7 * (1 - f) if on and fuerte else 0
        c = cols[g] if fuerte else P.lerp3(cols[g], (255, 255, 255), 0.68)
        tp.rect(x - e, 92 - e, x + 45 + e, 150 + e, fill=c, outline=TINTA if on else P.lerp3(cols[g], (0, 0, 0), 0.25), w=6 if on else 3, r=9)
        tp.text(x + 22.5, 122, str(i + 1), "arialblack", 32 if fuerte else 25, WHITE if fuerte else cols[g])
    for g, (a, b, s) in enumerate(((34, 184, "3"), (191, 341, "3"), (348, 446, "2"))):
        tp.line([(a, 164), (a, 172), (b, 172), (b, 164)], 4, cols[g])
    p = 1 if n in (0, 1, 2, 6, 7) else -1
    g = 10 * math.sin(t * math.pi)
    P.monigote(tp, 104 + g * 0.3, 352, 1.18, (40, 42, 54), pelo=(24, 20, 20), brazos=(100, 74), pant=(40, 42, 54))
    P.monigote(tp, 148 + g * 0.3, 352, 1.12, (206, 40, 56), pelo=(70, 36, 24), brazos=(74, 104), pant=(206, 40, 56))
    b = 8 * abs(math.sin(t * math.pi * 2))
    P.monigote(tp, 312, 352 - b, 1.18, (255, 180, 40), pelo=(30, 22, 20), piel=(196, 140, 100), brazos=(60 + 30 * p, 60 - 30 * p), boca=0.4, pant=(60, 80, 140))
    P.monigote(tp, 384, 352 - b, 1.12, (150, 80, 210), pelo=(60, 34, 24), piel=(150, 100, 70), brazos=(60 - 30 * p, 60 + 30 * p), boca=0.4, pant=(40, 44, 60))
""",size=74,sfx="boom",tit="El tango y el reggaetón comparten el ritmo 💃🔥",alts=("3 + 3 + 2: el secreto que los une","Primos lejanos"),
 desc="El patrón 3+3+2 (tresillo) aparece en la habanera, en la milonga, en el tango y en el ritmo base del reggaetón. Contá hasta ocho y marcá el 1, el 4 y el 7.",q="¿Te animás a rasguearlo?",tags="#ritmo #tango #reggaeton #guitarra #curiosidadesdeguitarra")

v(345,"Por qué la orquesta afina con el oboe","cian","vals",
 "¿Por qué toda la orquesta afina con el oboe? Porque su sonido es brillante y parejo, y se escucha por encima de todos. Además, es difícil corregirlo en el momento: ¡así que los demás lo siguen a él! Toca un La, y se acomodan cien músicos. ¿Vos afinás de oído, o con el celular?",
 ["¿POR QUÉ TODOS","AFINAN CON","EL OBOE?"],"Porque","oboe","¿EL OBOE?",
 [(None,91),("Ademas",80),("Toca un",90)],[(None,"señala"),("oboe","susto"),("Porque","explica"),("Ademas","explica"),("Toca un","festeja"),("Vos","señala")],
 [("Porque","Ademas","SUENA BRILLANTE","Y PAREJO"),("Ademas","Toca un","ES DIFÍCIL","CORREGIRLO"),("Toca un","Vos","TOCA UN LA Y","CIEN LO SIGUEN")],
 ("Vos","¿Vos de oído,","o con el celular?"),"der","persiana","notas","""
    P.tit(tp, w, "TODOS CON EL LA", AC)
    u = P.ida_vuelta(t, 0.9, 0.9)
    f = P.giro(110, 224, 1, 14 + 2 * math.sin(t * 2.4))
    tp.line([f(0, -134), f(0, -112)], 6, (240, 214, 150))
    tp.poly([f(-7, -114), f(7, -114), f(12, 86), f(-12, 86)], fill=(52, 40, 46), outline=(200, 206, 220), w=4)
    tp.poly([f(-13, 84), f(13, 84), f(27, 126), f(-27, 126)], fill=(52, 40, 46), outline=(200, 206, 220), w=4)
    n = int(t * 4) % 7
    for i in range(7):
        tp.circle(*f(0, -88 + i * 25), 8, fill=(255, 226, 140) if i == n else (206, 212, 226), outline=(20, 22, 30), w=3)
        if i % 2:
            tp.line([f(9, -88 + i * 25), f(18, -78 + i * 25)], 4, (206, 212, 226))
    for k in range(4):
        r = 30 + ((t * 60 + k * 34) % 136)
        tp.line([(118 + r * math.cos(q), 200 + r * math.sin(q)) for q in [math.radians(d) for d in range(-42, 43, 12)]], 6, P.lerp3(AC, CARD, r / 166))
    tp.text(204, 112, "LA", "arialblack", 42, (255, 226, 140))
    for i in range(12):
        x, y = 296 + (i % 3) * 58, 118 + (i // 3) * 64
        fase = (i * 1.9) * (1 - u)
        d = 13 * math.sin(t * 6 + fase)
        c = P.lerp3(((230, 90, 80), (120, 150, 240), (240, 170, 70), (180, 120, 230))[i % 4], (110, 226, 150), u)
        g = P.giro(x, y + d * 0.4, 0.74, 24 + d)
        tp.line([g(0, -16), g(0, -48)], 5, (236, 214, 170))
        for yy, r in ((-7, 16), (16, 21)):
            tp.circle(*g(0, yy), r * 0.74 + 3, fill=(14, 16, 24))
        for yy, r in ((-7, 16), (16, 21)):
            tp.circle(*g(0, yy), r * 0.74, fill=c)
""",size=66,sfx="chime",tit="¿Por qué la orquesta afina con el oboe? 🎼🎶",alts=("El instrumento al que siguen todos","El La que ordena a cien músicos"),
 desc="Antes de cada concierto, el oboe da el La. Su sonido es brillante y estable, todos lo distinguen, y además cuesta corregir su afinación en el momento, así que el resto se acomoda a él.",q="¿Vos afinás de oído, o con el celular?",tags="#orquesta #oboe #afinacion #musica #curiosidadesdeguitarra")
