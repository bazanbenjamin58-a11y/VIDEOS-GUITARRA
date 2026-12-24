v(214,"La guitarra que se llama como un barco","azul","epica",
 "Tu guitarra acústica se llama… ¡como un barco de guerra! Esa forma grandota es la dreadnought. Martin la creó en mil novecientos dieciséis, y le puso el nombre de un acorazado inglés. Su caja era mucho más grande que las otras, y sonaba más fuerte. ¿La tuya es así?",
 ["TU GUITARRA SE","LLAMA COMO UN","BARCO DE GUERRA"],"Esa","guerra","¡DE GUERRA!",
 [(None,131),("Martin",80),("Su caja",88)],[(None,"señala"),("guerra","susto"),("Esa","explica"),("Martin","explica"),("fuerte","festeja"),("tuya","señala")],
 [("Esa","Martin","ESA FORMA ES LA","DREADNOUGHT"),("Martin","Su caja","MARTIN, 1916:","NOMBRE DE ACORAZADO"),("Su caja","tuya","CAJA MÁS GRANDE,","MÁS VOLUMEN")],
 ("tuya","¿La tuya","es así?"),"izq","barrido","luces","""
    P.tit(tp, w, "DREADNOUGHT", AC)
    b = 5 * math.sin(t * 2)
    gris, osc = (138, 148, 164), (84, 94, 112)
    for j in range(5):
        u = (t * 0.5 + j / 5) % 1
        tp.circle(206 + 60 * u, 176 + b - 80 * u, 8 + 16 * u, fill=(205, 210, 220))
    tp.rect(150, 176 + b, 188, 240 + b, fill=gris, outline=TINTA, w=4, r=4)
    tp.rect(136, 196 + b, 200, 212 + b, fill=osc, outline=TINTA, w=3, r=3)
    tp.rect(196, 184 + b, 218, 240 + b, fill=osc, outline=TINTA, w=4, r=4)
    tiro = (t % 1.5) < 0.18
    for x0, x1, s in ((82, 126, -1), (228, 272, 1)):
        xb = x0 if s < 0 else x1
        for dy in (0, 9):
            tp.line([(xb, 224 + b + dy), (xb + s * 42, 212 + b + dy)], 6, TINTA)
        tp.rect(x0, 216 + b, x1, 242 + b, fill=gris, outline=TINTA, w=4, r=8)
        if tiro:
            tp.circle(xb + s * 54, 212 + b, 17, fill=(255, 150, 40))
            tp.circle(xb + s * 54, 212 + b, 9, fill=(255, 235, 140))
    tp.poly([(38, 240 + b), (318, 240 + b), (292, 310 + b), (64, 310 + b)], fill=gris, outline=TINTA, w=5)
    for i in range(7):
        tp.circle(82 + i * 32, 264 + b, 5, fill=osc)
    guitar(tp, 392, 250 - b, 0.37, 8, "acustica")
    for j, c in enumerate(((96, 168, 235), (54, 126, 210), (30, 90, 175))):
        y = 304 + j * 20
        tp.poly([(20, 362)] + [(20 + i * 22, y + 7 * math.sin(i * 0.9 + t * (2 + j) + j)) for i in range(21)] + [(460, 362)], fill=c)
""",size=62,sfx="boom",tit="Tu guitarra se llama como un barco de guerra 🚢🎸",alts=("Por qué se llama dreadnought","La guitarra más grande de 1916"),
 desc="Dreadnought era el nombre de un acorazado inglés de 1906. Martin lo usó en 1916 para bautizar una guitarra de caja mucho más grande y más sonora que las de esa época. Hoy es la forma de acústica más común.",q="¿La tuya es así?",tags="#guitarra #dreadnought #guitarraacustica #martinguitars #curiosidadesdeguitarra")

v(215,"La guitarra del fabricante de helicópteros","naranja","rock",
 "Esta guitarra la inventó… ¡un fabricante de helicópteros! Charles Kaman sabía controlar las vibraciones de una hélice, y además tocaba la guitarra. Entonces hizo una con la espalda redonda, de fibra, sin esquinas. ¡Nació la Ovation! ¿Alguna vez viste una de atrás?",
 ["LA INVENTÓ UN","FABRICANTE DE","HELICÓPTEROS"],"Charles","helicopteros","¡HELICÓPTEROS!",
 [(None,109),("Entonces",80),("Nacio",103)],[(None,"señala"),("helicopteros","susto"),("Charles","explica"),("Entonces","explica"),("Nacio","festeja"),("Alguna","señala")],
 [("Charles","Entonces","SABÍA CONTROLAR","VIBRACIONES"),("Entonces","Nacio","ESPALDA REDONDA","SIN ESQUINAS"),("Nacio","Alguna","OVATION","DESDE 1966")],
 ("Alguna","¿Viste una","de atrás?"),"der","circulo","luces","""
    P.tit(tp, w, "ESPALDA REDONDA", AC)
    y = 150 + 6 * math.sin(t * 2.4)
    tp.line([(150, y - 2), (288, y - 16)], 13, TINTA)
    tp.line([(150, y - 2), (288, y - 16)], 7, AC)
    tp.poly([(276, y - 16), (300, y - 48), (306, y - 12)], fill=AC, outline=TINTA, w=4)
    tp.ellipse(64, y - 36, 184, y + 40, fill=AC, outline=TINTA, w=5)
    tp.poly([(72, y + 8), (76, y - 14), (98, y - 28), (124, y - 30), (124, y + 8)], fill=(170, 225, 250), outline=TINTA, w=4)
    tp.line([(84, y + 62), (176, y + 62)], 7, TINTA)
    for x in (108, 152):
        tp.line([(x, y + 38), (x, y + 60)], 5, TINTA)
    tp.line([(130, y - 36), (130, y - 56)], 7, TINTA)
    c = abs(math.cos(t * 17))
    tp.line([(130 - 112 * c, y - 57), (130 + 112 * c, y - 57)], 7, TINTA)
    c = abs(math.sin(t * 23))
    tp.line([(300, y - 30 - 24 * c), (300, y - 30 + 24 * c)], 5, TINTA)
    a = 3 * math.sin(t * 30)
    tp.line([(40, 284), (262, 284)], 18, TINTA)
    tp.line([(42, 284), (262, 284)], 10, (120, 74, 40))
    tp.poly([(20, 272), (48, 276), (48, 294), (16, 300)], fill=(80, 46, 26), outline=TINTA, w=4)
    pts = [(250 + 196 * i / 20, 276 + 82 * math.sin(math.pi * i / 20) ** 0.62) for i in range(21)]
    tp.poly(pts, fill=(38, 34, 40), outline=TINTA, w=5)
    tp.line([(250, 276), (446, 276)], 11, (232, 180, 100))
    tp.line([(60, 270 + a * 0.4), (150, 268 + a), (404, 266)], 3, (120, 120, 130))
    for j in range(3):
        u = (t * 0.9 + j / 3) % 1
        tp.arc(348, 268, 26 + 62 * u, 212, 328, 5 * (1 - u) + 1, COLOR)
""",size=64,tit="La inventó un fabricante de helicópteros 🚁🎸",alts=("La historia de la Ovation","La guitarra con la espalda redonda"),
 desc="Charles Kaman fabricaba helicópteros y tocaba la guitarra. Usó lo que sabía de vibraciones y materiales compuestos para crear la Ovation, con la espalda redonda, que salió en 1966.",q="¿Alguna vez viste una de atrás?",tags="#guitarra #ovation #helicoptero #guitarraacustica #curiosidadesdeguitarra")

v(216,"La guitarra hecha con un pallet","verde","folk",
 "¡Esta guitarra salió de un pallet! Bob Taylor quería demostrar que no todo es la madera cara. Agarró un pallet viejo, de roble, y una tabla común de obra. Los trabajó como si fueran un tesoro, y armó una acústica de verdad. ¡Y sonaba bien! ¿Vos la comprarías?",
 ["ESTA GUITARRA","SALIÓ DE UN","PALLET"],"Bob","pallet","¡UN PALLET!",
 [(None,80),("Bob",158),("sonaba",87)],[(None,"señala"),("pallet","susto"),("Bob","explica"),("Agarro","explica"),("sonaba","festeja"),("comprarias","señala")],
 [("Bob","Agarro","NO TODO ES LA","MADERA CARA"),("Agarro","sonaba","ROBLE DE PALLET","Y TABLA DE OBRA"),("sonaba","comprarias","1995","Y SONABA BIEN")],
 ("comprarias","¿Vos la","comprarías?"),"izq","persiana","hojas","""
    k = P.paso(t, TT, "x")
    P.tit(tp, w, "ANTES" if k < 0.5 else "DESPUÉS", ROJO if k < 0.5 else AC)
    if k < 0.5:
        s = 1 - 2 * k
        f = P.giro(240, 222, s, 40 * k)
        for x in (-140, 0, 140):
            tp.poly([f(x - 14, -108), f(x + 14, -108), f(x + 14, 122), f(x - 14, 122)], fill=(140, 98, 54), outline=TINTA, w=4)
        for i in range(5):
            y = -92 + i * 47
            tp.poly([f(-172, y - 15), f(172, y - 15), f(172, y + 15), f(-172, y + 15)], fill=((206, 160, 100), (190, 142, 84), (214, 170, 112))[i % 3], outline=TINTA, w=4)
            for x in (-140, 0, 140):
                tp.circle(*f(x - 6, y), 3.5, fill=(80, 60, 44))
                tp.circle(*f(x + 6, y), 3.5, fill=(80, 60, 44))
            tp.line([f(-110, y + 4), f(-60, y + 1), f(-30, y + 5)], 2, (150, 108, 62))
    else:
        s = 2 * k - 1
        guitar(tp, 214, 276, 0.45 * s, 24, "acustica")
        for j in range(8):
            q = j * math.pi / 4 + t
            tp.line([(250 + 150 * s * math.cos(q), 220 + 118 * s * math.sin(q)), (250 + 176 * s * math.cos(q), 220 + 138 * s * math.sin(q))], 6, COLOR if j % 2 else AC)
        if s > 0.9:
            P.notas(tp, t, 60, 130, 330, 120, 3, AC)
""",size=66,tit="Hizo una guitarra con un pallet 🪵🎸",alts=("El experimento de Bob Taylor","¿La madera cara hace la diferencia?"),
 desc="En 1995 Bob Taylor armó una guitarra con el roble de un pallet y una tabla de construcción, para mostrar que el diseño y las manos pesan tanto como la madera. Hoy se la conoce como la pallet guitar.",q="¿Vos la comprarías?",tags="#guitarra #taylorguitars #luthier #reciclado #curiosidadesdeguitarra",tt={'x': 'Los trabajo'})

v(217,"El secreto del logo de Yamaha","violeta","pop",
 "¡Mirá bien el logo de tu Yamaha! No son flechas: son tres diapasones, los fierritos que se usan para afinar. Representan la melodía, la armonía y el ritmo. Y el fundador empezó arreglando el órgano de una escuela, en mil ochocientos ochenta y siete. ¿Lo habías notado?",
 ["EL LOGO DE TU","YAMAHA","TIENE UN SECRETO"],"diapasones","flechas","¡NO SON FLECHAS!",
 [(None,119),("Representan",87),("fundador",126)],[(None,"señala"),("flechas","susto"),("diapasones","explica"),("Representan","festeja"),("fundador","explica"),("habias","señala")],
 [("diapasones","Representan","SON TRES","DIAPASONES"),("Representan","fundador","MELODÍA, ARMONÍA","Y RITMO"),("fundador","habias","EMPEZÓ ARREGLANDO","UN ÓRGANO")],
 ("habias","¿Lo habías","notado?"),"der","circulo","notas","""
    i = int(t * 0.9) % 3
    nom = ("MELODÍA", "ARMONÍA", "RITMO")
    cols = ((255, 130, 230), (110, 220, 255), (255, 210, 90))
    P.tit(tp, w, nom[i], cols[i])
    tp.circle(240, 222, 134, outline=cols[i], w=6)
    for j in range(3):
        on = j == i
        f = P.giro(240, 222, 1, j * 120)
        d = 2.6 * math.sin(t * 60) if on else 0
        c = cols[j] if on else tuple(int(v * 0.5) for v in cols[j])
        tp.line([f(0, 22), f(0, -34)], 13, c)
        tp.line([f(-15 - d, -118), f(-15, -58), f(-12, -44), f(0, -34), f(12, -44), f(15, -58), f(15 + d, -118)], 11, c)
        tp.circle(*f(0, 26), 9, fill=c)
        if on:
            for r in (1, 2):
                u = (t * 1.6 + r / 2) % 1
                p = f(0, -118)
                tp.circle(p[0], p[1], 16 + 26 * u, outline=c + (int(230 * (1 - u)),), w=4)
""",size=62,tit="El logo de tu Yamaha esconde un secreto 🎵👀",alts=("No son flechas: son diapasones","La historia del logo de Yamaha"),
 desc="Los tres diapasones cruzados de Yamaha representan melodía, armonía y ritmo. Torakusu Yamaha reparaba equipos médicos y en 1887 arregló el órgano de una escuela: así empezó todo.",q="¿Lo habías notado?",tags="#yamaha #guitarra #musica #sabiasque #curiosidadesdeguitarra")

v(218,"Le quisieron prohibir hacer guitarras","lacre","vals",
 "¡Le quisieron prohibir hacer guitarras! En Alemania, los que hacían violines decían que solo ellos podían fabricarlas. Y Martin venía de una familia de carpinteros. ¿Qué hizo? En mil ochocientos treinta y tres agarró todo y se fue a Nueva York. Hoy su marca es leyenda. ¿Vos te hubieras ido?",
 ["LE QUISIERON","PROHIBIR HACER","GUITARRAS"],"Alemania","prohibir","¡PROHIBIDO!",
 [(None,132),("agarro",131),("leyenda",88)],[(None,"señala"),("prohibir","susto"),("Alemania","explica"),("carpinteros","explica"),("agarro","festeja"),("leyenda","festeja"),("hubieras","señala")],
 [("Alemania","carpinteros","SOLO PODÍAN LOS","VIOLINEROS"),("carpinteros","leyenda","1833: SE FUE","A NUEVA YORK"),("leyenda","hubieras","C. F. MARTIN","SIGUE HASTA HOY")],
 ("hubieras","¿Vos te","hubieras ido?"),"izq","barrido","hojas","""
    P.tit(tp, w, "POR ORDEN DEL GREMIO", TINTA)
    guitar(tp, 118, 216, 0.29, 0, "criolla")
    r = 82 + 3 * math.sin(t * 5)
    tp.circle(118, 182, r, outline=(196, 40, 34), w=15)
    q = math.radians(45)
    tp.line([(118 - r * math.cos(q), 182 - r * math.sin(q)), (118 + r * math.cos(q), 182 + r * math.sin(q))], 15, (196, 40, 34))
    for i, s in enumerate(("SOLO LOS", "VIOLINEROS", "PUEDEN")):
        tp.text(338, 104 + i * 32, s, "arialblack", 27, TINTA)
    k = (t * 0.8) % 1.6
    z = 1 + max(0, 0.7 - k * 4)
    P.cartel(tp, 338, 216, 196 * z, 50 * z, "PROHIBIDO", (244, 226, 184), (196, 40, 34), -9, 32 * z, (196, 40, 34))
    x = 40 + (t * 46) % 400
    y = 312 + 4 * math.sin(t * 2.6)
    tp.line([(x, y - 6), (x, y - 62)], 5, TINTA)
    tp.poly([(x + 5, y - 60), (x + 40, y - 16), (x + 5, y - 14)], fill=(255, 250, 235), outline=TINTA, w=3)
    tp.poly([(x - 5, y - 52), (x - 28, y - 16), (x - 5, y - 14)], fill=(255, 250, 235), outline=TINTA, w=3)
    tp.poly([(x - 36, y - 8), (x + 44, y - 8), (x + 30, y + 16), (x - 24, y + 16)], fill=(150, 86, 44), outline=TINTA, w=4)
    tp.poly([(22, 356)] + [(22 + i * 21.8, 326 + 5 * math.sin(i * 0.9 + t * 3)) for i in range(21)] + [(458, 356)], fill=(74, 130, 160))
""",size=60,sfx="buzz",tit="Le quisieron prohibir hacer guitarras 😤🎸",alts=("Por qué Martin se fue a Nueva York","La pelea entre violineros y guitarreros"),
 desc="El gremio de violineros de su pueblo quiso impedir que otros fabricaran guitarras. En 1833 C. F. Martin emigró a Estados Unidos y fundó la marca que hoy todos conocen.",q="¿Vos te hubieras ido?",tags="#guitarra #martinguitars #luthier #historiadelaguitarra #curiosidadesdeguitarra")

v(219,"La marca japonesa con apellido español","rojo","rock",
 "Ibanez es una marca japonesa… ¡con apellido español! Salvador Ibáñez hacía guitarras en Valencia. En mil novecientos veintinueve, una empresa de Japón empezó a importarlas, y unos años después fabricó las suyas… ¡con el mismo apellido! Eso sí: en el viaje perdió la eñe. ¿Vos lo sabías?",
 ["IBANEZ: JAPONESA","CON APELLIDO","ESPAÑOL"],"Salvador","espanol","¡ESPAÑOL!",
 [(None,98),("importarlas",126),("fabrico",119)],[(None,"señala"),("espanol","susto"),("Salvador","explica"),("importarlas","explica"),("fabrico","festeja"),("sabias","señala")],
 [("Salvador","importarlas","SALVADOR IBÁÑEZ","LUTHIER DE VALENCIA"),("importarlas","viaje","JAPÓN LAS IMPORTÓ","Y COPIÓ EL NOMBRE"),("viaje","sabias","EN EL VIAJE","PERDIÓ LA EÑE")],
 ("sabias","¿Vos lo","sabías?"),"der","persiana","luces","""
    k = P.paso(t, TT, "x")
    P.tit(tp, w, "VALENCIA" if k < 0.5 else "JAPÓN", TINTA)
    x = [70, 134, 208, 284, 356, 420]
    for a, ch in zip(x, "IBANEZ"):
        tp.text(a, 176, ch, "arialblack", 80, AC)
    f = P.giro(x[2] + 6, 116 + 200 * k * k, 1, 260 * k)
    if k < 0.97:
        tp.line([f(-8, 9), f(10, -9)], 11, TINTA)
        f = P.giro(x[3], 114 + 205 * k * k, 1, -200 * k)
        tp.line([f(-26 + i * 4.4, 7 * math.sin(i * 0.56 + 3.3)) for i in range(13)], 10, TINTA)
    guitar(tp, 128, 292, 0.36, 90, "electrica")
    if k >= 0.5:
        r = 34 * min(1, (k - 0.5) * 4)
        tp.rect(370, 240, 456, 300, fill=WHITE, outline=TINTA, w=4, r=5)
        tp.circle(413, 270, r * 0.62, fill=(205, 30, 50))
    else:
        tp.rect(370, 240, 456, 300, fill=(250, 200, 40), outline=TINTA, w=4, r=5)
        for i in range(4):
            tp.rect(374, 246 + i * 14, 452, 252 + i * 14, fill=(205, 30, 45))
""",size=58,tit="Tu Ibanez japonesa tiene apellido español 🇪🇸🇯🇵",alts=("De Valencia a Japón","La marca que perdió la eñe"),
 desc="La marca Ibanez lleva el apellido de Salvador Ibáñez, un luthier de Valencia. La empresa japonesa Hoshino importaba sus guitarras desde 1929, y a mediados de los 30 empezó a fabricar las propias con ese nombre.",q="¿Vos lo sabías?",tags="#guitarra #ibanez #guitarraelectrica #historiadelaguitarra #curiosidadesdeguitarra",tt={'x': 'empresa'})

v(220,"El baterista que creó el Marshall","oro","rock",
 "El creador del Marshall… ¡era baterista! Jim Marshall daba clases de batería, y en mil novecientos sesenta abrió un local de música en Londres. Los guitarristas le pedían un equipo que sonara más fuerte. Entonces estudió un Fender, y armó el suyo. ¡Nació el sonido del rock! ¿Vos tocaste con uno?",
 ["EL CREADOR DEL","MARSHALL ERA","BATERISTA"],"Jim","baterista","¡BATERISTA!",
 [(None,86),("abrio",83),("sonido",103)],[(None,"señala"),("baterista","susto"),("Jim","explica"),("guitarristas","explica"),("sonido","festeja"),("tocaste","señala")],
 [("Jim","guitarristas","DABA CLASES DE","BATERÍA"),("guitarristas","sonido","LE PEDÍAN","MÁS VOLUMEN"),("sonido","tocaste","ASÍ NACIÓ","EL MARSHALL")],
 ("tocaste","¿Vos tocaste","con uno?"),"izq","barrido","luces","""
    P.tit(tp, w, "JIM MARSHALL", COLOR)
    u = (t * 2.2) % 1
    g = max(0, 1 - u * 3)
    tp.line([(52, 350), (52, 150)], 5, (150, 150, 160))
    tp.ellipse(18, 138 + 5 * g, 104, 156 - 5 * g, fill=(240, 200, 90), outline=(120, 90, 30), w=3)
    tp.circle(138, 278, 74, fill=(200, 44, 50), outline=WHITE, w=5)
    tp.circle(138, 278, 60 + 3 * g, fill=(245, 240, 228))
    tp.text(138, 280, "J.M.", "arialblack", 36, (40, 34, 30))
    tp.rect(96, 176 + 3 * g, 186, 212, fill=(200, 44, 50), outline=WHITE, w=4, r=6)
    tp.rect(92, 170 + 3 * g, 190, 182 + 3 * g, fill=(235, 235, 240), r=5)
    for s, x in ((0, 112), (0.5, 170)):
        v = (t * 2.2 + s) % 1
        h = 66 * abs(math.cos(math.pi * v))
        tp.line([(x, 168 - 4), (x + (40 if s else -34), 168 - 26 - h)], 8, (226, 180, 116))
    for i in range(2):
        y = 212 + i * 74
        tp.rect(300, y, 446, y + 70, fill=(22, 22, 26), outline=(214, 176, 90), w=5, r=6)
        for a in (337, 409):
            tp.circle(a, y + 35, 25 + 3 * g, fill=(52, 50, 56), outline=(100, 96, 104), w=3)
            tp.circle(a, y + 35, 9 + 2 * g, fill=(24, 24, 28))
    tp.rect(300, 152, 446, 208, fill=(22, 22, 26), outline=(214, 176, 90), w=5, r=6)
    tp.rect(312, 180, 434, 200, fill=(214, 176, 90), r=3)
    for i in range(6):
        tp.circle(324 + i * 20, 190, 6.5, fill=(30, 26, 22))
    for j in range(3):
        v = (t * 1.4 + j / 3) % 1
        tp.arc(300, 250, 18 + 62 * v, 145, 215, 6 * (1 - v) + 1, COLOR)
""",size=60,sfx="boom",tit="El creador del Marshall era baterista 🥁🔊",alts=("Cómo nació el sonido del rock","El profe de batería que cambió la guitarra"),
 desc="Jim Marshall era baterista y profesor. En 1960 abrió su local en Londres, y los guitarristas le pedían más volumen. Con un Fender Bassman como punto de partida nació el primer Marshall.",q="¿Vos tocaste con uno?",tags="#guitarra #marshall #amplificador #rock #curiosidadesdeguitarra")

v(221,"El señor Gibson nunca la escuchó","pizarra","blues",
 "El señor Gibson… ¡nunca escuchó una guitarra eléctrica! Orville Gibson hacía mandolinas y guitarras talladas a mano, como si fueran violines. Murió en mil novecientos dieciocho, y la primera eléctrica de su marca salió casi veinte años después. ¿Te imaginás su cara si escuchara una Les Paul?",
 ["EL SEÑOR GIBSON","NUNCA ESCUCHÓ","UNA ELÉCTRICA"],"Orville","electrica","¡NUNCA!",
 [(None,107),("Murio",80),("imaginas",86)],[(None,"señala"),("electrica","susto"),("Orville","explica"),("Murio","explica"),("salio","festeja"),("imaginas","señala")],
 [("Orville","Murio","TALLABA MANDOLINAS","A MANO"),("Murio","salio","ORVILLE GIBSON","MURIÓ EN 1918"),("salio","imaginas","LA ELÉCTRICA LLEGÓ","CASI 20 AÑOS DESPUÉS")],
 ("imaginas","¿Qué cara","pondría?"),"der","circulo","notas","""
    P.tit(tp, w, "LA LÍNEA DE TIEMPO", COLOR, m=36)
    tp.line([(50, 290), (430, 290)], 5, TIZA)
    k = P.ida_vuelta(t, 0.7, 1.3)
    x = 60 + 360 * k
    for a, s in ((60, "1902"), (240, "1918"), (420, "1936")):
        tp.line([(a, 278), (a, 302)], 5, TIZA)
        tp.text(a, 326, s, "arialblack", 26, COLOR if abs(x - a) < 60 else TIZA)
    tp.circle(x, 290, 13, fill=COLOR)
    f = P.giro(98, 190, 0.92, -14)
    pts = [f(46 * math.sin(a) * (1 - 0.42 * (math.cos(a) > 0) * math.cos(a)), 12 - 56 * math.cos(a)) for a in [i * math.pi / 16 for i in range(33)]]
    tp.poly([f(-7, -40), f(-7, -98), f(7, -98), f(7, -40)], fill=(120, 74, 40), outline=TIZA, w=3)
    tp.poly([f(-14, -96), f(-10, -126), f(10, -126), f(14, -96)], fill=(120, 74, 40), outline=TIZA, w=3)
    tp.poly(pts, fill=(214, 140, 70), outline=TIZA, w=4)
    tp.circle(*f(0, 6), 13, fill=(50, 30, 20))
    q = 6 * math.sin(t * 6)
    tp.line([f(26 + q, 74), f(66 + q, 34)], 9, (220, 220, 225))
    tp.line([f(66 + q, 34), f(86 + q, 14)], 15, (170, 110, 60))
    tp.rect(196, 118, 284, 236, fill=(120, 84, 48), outline=TIZA, w=5, r=6)
    tp.rect(208, 130, 272, 224, fill=(232, 220, 190), r=3)
    tp.poly([(214, 224), (218, 206), (240, 198), (262, 206), (266, 224)], fill=(50, 50, 60))
    tp.circle(240, 174, 22, fill=(236, 194, 156))
    tp.poly([(218, 172), (220, 156), (240, 148), (260, 156), (262, 172), (252, 160), (228, 160)], fill=(70, 50, 36))
    for d in (-1, 1):
        tp.circle(240 + d * 8, 172, 2.6, fill=(40, 34, 30))
        tp.line([(240, 183), (240 + d * 13, 187), (240 + d * 19, 181)], 5, (70, 50, 36))
    tp.line([(240, 238), (240, 276)], 3, TIZA)
    if k > 0.86:
        guitar(tp, 382, 230, 0.29, 14, "electrica")
        P.rayos(tp, 390, 192, 68, 82, 9, COLOR, t, 5)
    else:
        for i in range(9):
            a = i * math.pi / 4.5 + t * 0.4
            tp.arc(396, 186, 58, math.degrees(a), math.degrees(a) + 22, 5, TIZA)
        tp.text(396, 188, "?", "arialblack", 62, TIZA)
""",size=60,tit="El señor Gibson nunca escuchó una eléctrica 😮🎸",alts=("La Gibson que Gibson no conoció","Orville hacía mandolinas"),
 desc="Orville Gibson patentó sus mandolinas talladas y murió en 1918. La primera guitarra eléctrica de la marca llegó a mediados de los años 30, casi veinte años después.",q="¿Te imaginás su cara si escuchara una Les Paul?",tags="#guitarra #gibson #lespaul #historiadelaguitarra #curiosidadesdeguitarra")

v(222,"La guitarra que pagaron los amigos","turquesa","blues",
 "¡No le alcanzaba para esta guitarra! Costaba trescientos cincuenta dólares, y Stevie Ray Vaughan la vio en una casa de empeño. Entonces su esposa juntó a los amigos: pusieron cincuenta cada uno, y se la regalaron. Esa misma noche le compuso un tema, Lenny. ¿A vos quién te regaló la tuya?",
 ["NO LE ALCANZABA","PARA ESTA","GUITARRA"],"Costaba","alcanzaba","¡350 DÓLARES!",
 [(None,88),("esposa",102),("noche",89)],[(None,"señala"),("alcanzaba","susto"),("Costaba","explica"),("esposa","festeja"),("noche","explica"),("quien","señala")],
 [("Costaba","esposa","STEVIE RAY VAUGHAN","NO LLEGABA"),("esposa","noche","50 CADA UNO","ENTRE AMIGOS"),("noche","quien","ESA NOCHE ESCRIBIÓ","LENNY")],
 ("quien","¿Quién te","regaló la tuya?"),"izq","fundido","luces","""
    u = (t * 0.62) % 1.35
    n = min(7, int(u * 8))
    P.tit(tp, w, "$ %d" % (50 * n) if n < 7 else "¡LLEGARON!", AC if n < 7 else (30, 150, 80))
    guitar(tp, 366, 262, 0.38, 14, "electrica")
    if n == 7:
        P.corazon(tp, 296, 140 + 6 * math.sin(t * 6), 30, (225, 50, 80))
    for i in range(n):
        f = P.giro(146 + (6 if i % 2 else -6), 318 - i * 22, 1, (i * 37) % 13 - 6)
        tp.poly([f(-72, -20), f(72, -20), f(72, 20), f(-72, 20)], fill=(150, 205, 160), outline=TINTA, w=4)
        tp.circle(*f(0, 0), 13, fill=(215, 238, 214))
        tp.text(*f(0, 0), "50", "arialblack", 17, TINTA)
    if n < 7:
        v = (u * 8) % 1
        y = 90 + (318 - n * 22 - 90) * v * v
        f = P.giro(146 + 34 * (1 - v), y, 1, 40 * (1 - v))
        tp.poly([f(-72, -20), f(72, -20), f(72, 20), f(-72, 20)], fill=(170, 220, 178), outline=TINTA, w=4)
        tp.text(*f(0, 0), "50", "arialblack", 20, TINTA)
""",size=60,tit="Sus amigos le pagaron la guitarra ❤️🎸",alts=("La historia de Lenny","350 dólares entre siete"),
 desc="Stevie Ray Vaughan vio esa Strat en una casa de empeño y no llegaba. Su esposa Lenora juntó 350 dólares entre amigos y se la regaló. Esa noche él le compuso Lenny. En 2004 se remató en 623.500 dólares.",q="¿A vos quién te regaló la tuya?",tags="#guitarra #stevierayvaughan #blues #stratocaster #curiosidadesdeguitarra")

v(223,"Le robaron la guitarra y apareció en una zanja","cian","blues",
 "¡Le robaron la guitarra, y apareció en una zanja! A Rory Gallagher, el irlandés del blues, le sacaron su Strat del sesenta y uno. Días después la encontraron tirada, bajo la lluvia. La pintura se le fue saliendo con los años, y él la dejó así. ¡Quedó única! ¿Vos la hubieras pintado?",
 ["SE LA ROBARON","Y APARECIÓ EN","UNA ZANJA"],"Rory","zanja","¡EN UNA ZANJA!",
 [(None,106),("pintura",96),("unica",103)],[(None,"señala"),("zanja","susto"),("Rory","explica"),("Dias","susto"),("pintura","explica"),("unica","festeja"),("hubieras","señala")],
 [("Rory","Dias","RORY GALLAGHER","SU STRAT DEL 61"),("Dias","pintura","TIRADA","BAJO LA LLUVIA"),("pintura","hubieras","PERDIÓ LA PINTURA","Y QUEDÓ ÚNICA")],
 ("hubieras","¿Vos la","hubieras pintado?"),"der","barrido","luces","""
    P.tit(tp, w, "BAJO LA LLUVIA", COLOR)
    for j, (x, y, r) in enumerate(((150, 122, 26), (194, 114, 33), (240, 122, 28), (322, 120, 22), (356, 113, 28), (390, 122, 21))):
        tp.circle(x + 6 * math.sin(t), y, r, fill=(92, 104, 128))
    for i in range(34):
        x = 30 + (i * 67) % 424
        u = (t * 1.7 + i * 0.37) % 1
        y = 136 + 204 * u
        tp.line([(x, y), (x - 6, y + 20)], 3, (120, 200, 250))
    tp.poly([(20, 362), (20, 300), (90, 322), (240, 336), (390, 320), (460, 296), (460, 362)], fill=(54, 84, 52))
    T = guitar(tp, 176, 270, 0.62, 72, "electrica")
    for a, b, r in ((-40, 60, 26), (46, 70, 22), (-60, -70, 18), (30, 100, 18), (-70, 20, 14)):
        tp.poly(T([(a + r * (1 + 0.25 * math.sin(i * 2.1 + a)) * math.cos(i * math.pi / 6), b + r * (1 + 0.25 * math.cos(i * 1.7 + b)) * math.sin(i * math.pi / 6)) for i in range(12)]), fill=(206, 158, 100))
    for i in range(6):
        u = (t * 0.6 + i / 6) % 1
        f = P.giro(120 + i * 22 + 16 * math.sin(u * 7 + i), 236 + 100 * u, 1 - u * 0.5, 300 * u + i * 50)
        tp.poly([f(-8, -5), f(7, -7), f(9, 5), f(-5, 8)], fill=(214, 40, 57))
    for i in range(16):
        x = 26 + i * 29
        a = 5 * math.sin(t * 3 + i)
        for d in (-7, 0, 7):
            tp.line([(x + d, 364), (x + d * 1.7 + a, 336 - (i * 13) % 14)], 4, (96, 150, 76) if d else (70, 118, 58))
    for i in range(4):
        u = (t * 1.3 + i * 0.25) % 1
        tp.ellipse(300 + i * 34 - 16 * u, 346 - 5 * u, 300 + i * 34 + 16 * u, 346 + 5 * u, outline=(150, 210, 250), w=2)
""",size=58,sfx="buzz",tit="Se la robaron y apareció en una zanja 🌧️🎸",alts=("La Strat de Rory Gallagher","La guitarra que perdió la pintura"),
 desc="A Rory Gallagher le robaron su Stratocaster de 1961 y apareció días después, tirada bajo la lluvia. La pintura se fue saliendo con los años y él nunca la disimuló. En 2024 se remató por 700.000 libras.",q="¿Vos la hubieras pintado?",tags="#guitarra #rorygallagher #blues #stratocaster #curiosidadesdeguitarra")

v(224,"Cincuenta años en un altillo","naranja","folk",
 "¡Estuvo cincuenta años olvidada en un altillo! Era una guitarra de doce cuerdas de John Lennon, de la época de los Beatles. Todos la daban por perdida, hasta que alguien se puso a ordenar para mudarse. En dos mil veinticuatro la remataron… ¡en casi tres millones de dólares! ¿Qué hay en tu altillo?",
 ["50 AÑOS TIRADA","EN UN ALTILLO","Y VALÍA MILLONES"],"Era","altillo","¡EN UN ALTILLO!",
 [(None,114),("Lennon",87),("remataron",91)],[(None,"señala"),("altillo","susto"),("Era","explica"),("perdida","explica"),("remataron","festeja"),("Que hay","señala")],
 [("Era","perdida","LA DE 12 CUERDAS","DE JOHN LENNON"),("perdida","remataron","LA ENCONTRARON","POR UNA MUDANZA"),("remataron","Que hay","CASI 3 MILLONES","DE DÓLARES")],
 ("Que hay","¿Qué hay en","tu altillo?"),"izq","circulo","luces","""
    k = P.paso(t, TT, "x", dur=2.0)
    m = int(2857500 * k)
    P.tit(tp, w, "US$ " + f"{m:,}".replace(",", ".") if k > 0 else "¿QUÉ HAY ADENTRO?", AC, m=44 if k > 0 else 38)
    if k == 0:
        for j in range(3):
            tp.text(150 + 90 * j, 150 - 14 * math.sin(t * 3 + j * 1.3), "?", "arialblack", 54 + 8 * math.sin(t * 4 + j), P.lerp3(AC, WHITE, 0.25 * j))
    if k > 0.05:
        for j in range(9):
            a = math.radians(-170 + j * 20 + 4 * math.sin(t * 2))
            tp.poly([(240 + 40 * math.cos(a), 262), (240 + 230 * k * math.cos(a - 0.06), 262 + 178 * k * math.sin(a - 0.06)), (240 + 230 * k * math.cos(a + 0.06), 262 + 178 * k * math.sin(a + 0.06))], fill=(255, 224, 130))
    if k >= 0.5:
        a = 92 * (2 * k - 1)
        tp.poly([(92, 262), (104, 262 - a), (376, 262 - a), (388, 262)], fill=(112, 60, 30), outline=TINTA, w=5)
    guitar(tp, 240, 330 - 92 * k, 0.1 + 0.24 * k, 0, "acustica")
    if k < 0.5:
        c = 1 - 2 * k
        tp.poly([(92, 262), (92, 262 - 34 * c), (122, 262 - 54 * c), (358, 262 - 54 * c), (388, 262 - 34 * c), (388, 262)], fill=(168, 96, 48), outline=TINTA, w=5)
        for x in (144, 328):
            tp.rect(x, 262 - 54 * c, x + 18, 262, fill=(226, 176, 80), outline=TINTA, w=3)
    tp.rect(92, 262, 388, 356, fill=(150, 82, 40), outline=TINTA, w=5, r=6)
    for x in (144, 328):
        tp.rect(x, 262, x + 18, 356, fill=(226, 176, 80), outline=TINTA, w=3)
    tp.rect(222, 254, 258, 292, fill=(226, 176, 80), outline=TINTA, w=4, r=5)
    tp.circle(240, 276, 5, fill=TINTA)
    for i in range(10):
        u = (t * 0.25 + i * 0.1) % 1
        tp.circle(40 + (i * 97) % 400, 340 - 240 * u, 3, fill=(200, 170, 130))
""",size=60,tit="50 años en un altillo… y valía millones 😱🎸",alts=("La guitarra perdida de Lennon","La encontraron por una mudanza"),
 desc="La Framus de 12 cuerdas que John Lennon usó en los 60 apareció en un altillo después de medio siglo. En mayo de 2024 se remató en 2,85 millones de dólares.",q="¿Qué hay en tu altillo?",tags="#guitarra #johnlennon #beatles #guitarrafamosa #curiosidadesdeguitarra",tt={'x': 'la remataron'})

v(225,"El tema que era aburrido","rojo","pop",
 "Este temazo… ¡al principio era aburrido! Mark Knopfler compuso Sultans of Swing en una guitarra de metal, y le parecía soso. Un día se compró una Strat, la enchufó… ¡y el tema cobró vida! A veces no falta talento: falta cambiar algo. ¿Te pasó con un tema tuyo?",
 ["ESTE TEMAZO","AL PRINCIPIO ERA","ABURRIDO"],"Mark","aburrido","¡ABURRIDO!",
 [(None,102),("Strat",86),("talento",96)],[(None,"señala"),("aburrido","susto"),("Mark","explica"),("Strat","festeja"),("talento","explica"),("paso","señala")],
 [("Mark","Strat","SULTANS OF SWING","SONABA SOSO"),("Strat","talento","LA TOCÓ EN UNA STRAT","Y COBRÓ VIDA"),("talento","paso","A VECES FALTA","CAMBIAR ALGO")],
 ("paso","¿Te pasó con","un tema tuyo?"),"der","persiana","notas","""
    k = P.paso(t, TT, "x")
    v_ = k > 0.5
    P.tit(tp, w, "¡COBRÓ VIDA!" if v_ else "MMM… SOSO", AC if v_ else (120, 120, 130))
    s = abs(1 - 2 * k)
    if v_:
        P.rayos(tp, 150, 226, 98, 120, 14, (255, 190, 60), t, 7)
        guitar(tp, 150, 264, 0.38 * (0.4 + 0.6 * s), 12 + 5 * math.sin(t * 7), "electrica")
    else:
        T = guitar(tp, 150, 264, 0.38 * (0.4 + 0.6 * s), 12, "acustica")
        for a, b, r in ((0, 45, 100), (0, -65, 76)):
            tp.poly(T([(a + r * math.cos(i * math.pi / 15), b + r * math.sin(i * math.pi / 15)) for i in range(30)]), fill=(178, 184, 194))
        tp.poly(T([(52 * math.cos(i * math.pi / 15), 40 + 52 * math.sin(i * math.pi / 15)) for i in range(30)]), fill=(140, 146, 158))
        for i in range(12):
            tp.poly(T([(36 * math.cos(i * math.pi / 6) + 6 * math.cos(j), 40 + 36 * math.sin(i * math.pi / 6) + 6 * math.sin(j)) for j in range(6)]), fill=(96, 100, 112))
    a = 7 + 44 * k
    P.onda(tp, 262, 452, 170, a, t if v_ else t * 0.2, AC if v_ else (150, 150, 160), 9, 0.07)
    P.carita(tp, 356, 290, 46, (255, 210, 80) if v_ else (200, 200, 206), 1.0 if v_ else -0.35)
""",size=62,tit="Sultans of Swing al principio era aburrida 😴➡️🔥",alts=("El día que Knopfler cambió de guitarra","Un tema soso que se volvió himno"),
 desc="Mark Knopfler contó que compuso Sultans of Swing en una National de metal y le parecía sosa. Cuando la tocó en su Stratocaster de 1961, en 1977, el tema cobró vida.",q="¿Te pasó con un tema tuyo?",tags="#guitarra #direstraits #markknopfler #sultansofswing #curiosidadesdeguitarra",tt={'x': 'cobro'})
