v(226,"Una estrella que seguía tomando clases","lima","epica",
 "¡Tocaba con Ozzy… y seguía tomando clases! En plena gira, Randy Rhoads abría la guía de teléfonos de cada ciudad, buscaba un profesor de guitarra clásica, y se iba a estudiar. Ya era una estrella, y quería aprender más. ¿Y vos, hace cuánto que no tomás una clase?",
 ["TOCABA CON OZZY","Y SEGUÍA","TOMANDO CLASES"],"gira","clases","¡CLASES!",
 [(None,82),("buscaba",115),("estrella",103)],[(None,"señala"),("clases","susto"),("gira","explica"),("buscaba","explica"),("estrella","festeja"),("cuanto","señala")],
 [("gira","buscaba","RANDY RHOADS","EN PLENA GIRA"),("buscaba","estrella","BUSCABA PROFE","EN CADA CIUDAD"),("estrella","cuanto","YA ERA FAMOSO","Y QUERÍA MÁS")],
 ("cuanto","¿Hace cuánto no","tomás una clase?"),"izq","persiana","luces","""
    P.tit(tp, w, "LA GUÍA DE CADA CIUDAD", COLOR)
    u = (t * 0.55) % 1
    i = int(t * 0.55) % 3
    tp.poly([(60, 96), (420, 96), (420, 356), (60, 356)], fill=(200, 160, 30), outline=(70, 56, 10), w=5)
    tp.rect(72, 90, 408, 344, fill=(255, 222, 92), outline=(90, 72, 14), w=3)
    tp.text(240, 116, "PROFESORES", "arialblack", 30, (60, 46, 10))
    tp.line([(240, 138), (240, 336)], 3, (150, 122, 40))
    for c in (0, 1):
        for j in range(7):
            x, y = 88 + c * 164, 152 + j * 27
            tp.line([(x, y), (x + 78 + (j * 31 + c * 17) % 34, y)], 6, (120, 98, 34))
            tp.line([(x + 122, y), (x + 138, y)], 6, (150, 122, 40))
    c, j = ((0, 2), (1, 4), (0, 5))[i]
    x, y = 88 + c * 164, 152 + j * 27
    k = smooth(min(1, u * 3))
    tp.rect(x - 8, y - 17, x - 8 + 156 * k, y + 17, fill=(255, 90, 70), r=6)
    if k > 0.8:
        tp.text(x + 70, y, "GUITARRA", "arialblack", 23, WHITE)
    px, py = x + 120 - 40 * k + 5 * math.sin(t * 9), y + 26
    if u < 0.8:
        tp.poly([(px, py), (px + 15, py + 6), (px + 60, py + 74), (px + 34, py + 92), (px - 4, py + 18)], fill=(240, 192, 152), outline=(40, 30, 24), w=4)
    if u > 0.86:
        q = (u - 0.86) / 0.14
        tp.poly([(408 - 336 * q, 90 - 14 * math.sin(q * 3.14)), (408, 90), (408, 344), (408 - 336 * q, 344 + 10 * math.sin(q * 3.14))], fill=(255, 236, 150), outline=(90, 72, 14), w=3)
""",size=60,tit="Era una estrella y seguía tomando clases 📖🎸",alts=("El secreto de Randy Rhoads","Buscaba profe en cada ciudad"),
 desc="En plena gira con Ozzy Osbourne, Randy Rhoads buscaba en la guía profesores de guitarra clásica en cada ciudad para tomar clases. Ya era una estrella y nunca dejó de estudiar.",q="¿Y vos, hace cuánto que no tomás una clase?",tags="#guitarra #randyrhoads #ozzy #aprenderguitarra #curiosidadesdeguitarra")

v(227,"El profe de los mejores","pizarra","rock",
 "¡Un solo profe les enseñó a todos estos! A Steve Vai, a Kirk Hammett, el de Metallica, y al guitarrista de Testament. El profe era Joe Satriani, que daba clases en un local de música. Después, él también se hizo famoso. Un buen profe te ahorra años. ¿Vos tenés, o aprendés solo?",
 ["UN SOLO PROFE","LES ENSEÑÓ A","TODOS ESTOS"],"Steve","todos","¡UN SOLO PROFE!",
 [(None,96),("profe era",87),("famoso",128)],[(None,"señala"),("todos","susto"),("Steve","explica"),("profe era","festeja"),("famoso","explica"),("aprendes","señala")],
 [("Steve","profe era","VAI, HAMMETT","Y SKOLNICK"),("profe era","famoso","EL PROFE ERA","JOE SATRIANI"),("famoso","aprendes","UN BUEN PROFE","TE AHORRA AÑOS")],
 ("aprendes","¿Tenés profe o","aprendés solo?"),"der","barrido","notas","""
    P.tit(tp, w, "SATRIANI", COLOR)
    i = P.fase(t, TT, ("b", "c"), 0.9)
    xs = (92, 240, 388)
    tp.line([(240, 76), (240, 100)], 6, TIZA)
    for j, (x, a, b) in enumerate(zip(xs, ("VAI", "HAMMETT", "SKOLNICK"), ("Solista", "Metallica", "Testament"))):
        on = i == j
        c = COLOR if on else TIZA
        tp.line([(240, 100), (x, 100), (x, 132)], 6 if on else 4, c)
        tp.poly([(x - 9, 130), (x + 9, 130), (x, 144)], fill=c)
        z = 1.08 if on else 0.94
        guitar(tp, x, 262, 0.235 * z, 8 * math.sin(t * 5) if on else 0, ("electrica", "crema", "electrica")[j])
        tp.text(x, 312, a, "arialblack", (26 if len(a) < 5 else 23) * z, c)
        tp.text(x, 340, b, "arialblack", 18, c)
        if on:
            P.notas(tp, t, x - 50, x + 50, 240, 150, 2, COLOR, 0.7)
""",size=58,tit="Un solo profe les enseñó a todos estos 🤯🎸",alts=("Los alumnos de Joe Satriani","El profe de Vai y Hammett"),
 desc="Antes de ser famoso, Joe Satriani daba clases. Entre sus alumnos estuvieron Steve Vai, Kirk Hammett (Metallica), Alex Skolnick (Testament) y Larry LaLonde (Primus).",q="¿Vos tenés profe, o aprendés solo?",tags="#guitarra #joesatriani #stevevai #kirkhammett #curiosidadesdeguitarra",tt={'b': 'Kirk', 'c': 'Testament'})

v(228,"El solo que se salvó por teléfono","turquesa","reggae",
 "¡El solo de Hotel California se salvó por teléfono! En el estudio, Don Felder no se acordaba de lo que había grabado en su casa. Entonces llamó a la señora que limpiaba, y ella le puso el casete por el tubo. ¡Así lo sacó! ¿Vos grabás tus ideas?",
 ["HOTEL CALIFORNIA","SE SALVÓ POR","TELÉFONO"],"estudio","telefono","¡AL TELÉFONO!",
 [(None,92),("estudio",87),("llamo",120)],[(None,"señala"),("telefono","susto"),("estudio","explica"),("llamo","explica"),("saco","festeja"),("grabas","señala")],
 [("estudio","llamo","SE OLVIDÓ","SU PROPIO SOLO"),("llamo","Asi lo","LE PUSIERON EL","CASETE POR EL TUBO"),("Asi lo","grabas","GRABÁ SIEMPRE","TUS IDEAS")],
 ("grabas","¿Vos grabás","tus ideas?"),"izq","circulo","hojas","""
    P.tit(tp, w, "RING… RING…", AC)
    tp.rect(56, 176, 262, 322, fill=(44, 50, 62), outline=TINTA, w=5, r=12)
    tp.rect(72, 190, 246, 236, fill=(255, 196, 84), r=6)
    tp.text(159, 213, "DEMO", "arialblack", 28, (60, 40, 16))
    tp.rect(86, 246, 232, 296, fill=(24, 28, 36), r=22)
    for x, s in ((116, 1), (202, 1)):
        tp.circle(x, 271, 20, fill=(240, 240, 235))
        for j in range(3):
            q = t * 5 * s + j * 2.094
            tp.line([(x, 271), (x + 17 * math.cos(q), 271 + 17 * math.sin(q))], 5, (44, 50, 62))
        tp.circle(x, 271, 6, fill=(44, 50, 62))
    tp.poly([(96, 322), (110, 302), (208, 302), (222, 322)], fill=(66, 74, 90), outline=TINTA, w=3)
    for j in range(3):
        u = (t * 1.2 + j / 3) % 1
        tp.arc(258, 200, 20 + 62 * u, -52, 28, 7 * (1 - u) + 1, (0, 136, 142))
    a = 3 * math.sin(t * 34) if (t % 1.4) < 0.7 else 0
    f = P.giro(378, 214, 1.0, 24 + a)
    tp.poly([f(-24, -92), f(16, -92), f(24, 0), f(16, 92), f(-24, 92), f(-6, 0)], fill=(226, 60, 60), outline=TINTA, w=5)
    for y in (-92, 92):
        tp.poly([f(-52, y - 28), f(4, y - 30), f(18, y), f(4, y + 30), f(-52, y + 28)], fill=(226, 60, 60), outline=TINTA, w=5)
        for d in (-12, 0, 12):
            tp.circle(*f(-40, y + d), 4, fill=TINTA)
    pts = [f(6, 118)]
    for i in range(26):
        pts.append((372 - i * 5.4 + 9 * math.sin(i * 1.5), 326 + 9 * math.cos(i * 1.5)))
    tp.line(pts, 5, TINTA)
""",size=60,tit="El solo de Hotel California se salvó por teléfono 📞🌴",alts=("Don Felder se olvidó su propio solo","El casete que salvó un himno"),
 desc="En el estudio de Miami, Don Felder no recordaba los solos de su demo. Llamó a su casa y le pidió a la señora que trabajaba ahí que le pusiera el casete por teléfono para volver a sacarlos.",q="¿Vos grabás tus ideas?",tags="#guitarra #hotelcalifornia #eagles #solodeguitarra #curiosidadesdeguitarra")

v(229,"La que salió a tapar un hueco","azul","folk",
 "¡Salió a tapar un hueco… y el mundo la descubrió! En mil novecientos ochenta y ocho, en el festival por Mandela, Stevie Wonder no pudo tocar: le faltaba un disco de su equipo. Entonces mandaron a Tracy Chapman, sola, con su guitarra. Cantó Fast Car… ¡y explotó! ¿La sabés tocar?",
 ["SALIÓ A TAPAR","UN HUECO Y","EXPLOTÓ"],"festival","hueco","¡AL ESCENARIO!",
 [(None,103),("mandaron",106),("exploto",89)],[(None,"señala"),("hueco","susto"),("festival","explica"),("mandaron","explica"),("exploto","festeja"),("sabes","señala")],
 [("festival","mandaron","STEVIE WONDER","NO PUDO TOCAR"),("mandaron","Canto","TRACY CHAPMAN,","SOLA Y SU GUITARRA"),("Canto","sabes","FAST CAR","EXPLOTÓ EN EL MUNDO")],
 ("sabes","¿La sabés","tocar?"),"der","fundido","luces","""
    tp.rect(24, 78, 456, 352, fill=(18, 24, 52), r=10)
    P.tit(tp, w, "WEMBLEY, 1988", AC)
    a = 0.5 + 0.5 * math.sin(t * 1.5)
    tp.poly([(214, 80), (266, 80), (334, 304), (146, 304)], fill=P.lerp3((74, 76, 86), (118, 112, 96), a))
    for x in range(48, 450, 38):
        tp.circle(x, 92, 8, fill=(255, 230, 150) if (x // 38 + int(t * 3)) % 2 else (120, 130, 180))
    tp.ellipse(150, 284, 330, 320, fill=(255, 240, 190))
    tp.rect(24, 304, 456, 330, fill=(60, 70, 120))
    P.monigote(tp, 240, 302, 1.22, (60, 60, 74), pelo=(24, 18, 16), piel=(120, 78, 52), brazos=(28, 34), boca=0.4 + 0.5 * abs(math.sin(t * 5)), pant=(40, 60, 110))
    guitar(tp, 232, 238, 0.2, 66, "acustica")
    tp.line([(276, 304), (276, 176), (262, 168)], 4, (190, 196, 210))
    tp.circle(260, 168, 7, fill=(190, 196, 210))
    for i in range(23):
        x = 32 + i * 19
        y = 344 + 5 * math.sin(t * 6 + i * 1.7)
        tp.circle(x, y, 10, fill=(10, 14, 32))
        if i % 3 == int(t * 2) % 3:
            tp.line([(x + 5, y - 2), (x + 9, y - 24)], 5, (10, 14, 32))
""",size=58,tit="Salió a tapar un hueco y se hizo famosa 🌍🎸",alts=("La noche de Fast Car","Sola frente a todo Wembley"),
 desc="El 11 de junio de 1988, en el concierto por los 70 años de Mandela, a Stevie Wonder le faltó un disco con su programación. Para cubrir el lugar volvió a salir Tracy Chapman, sola con su guitarra, y Fast Car llegó al puesto 6 en Estados Unidos.",q="¿La sabés tocar?",tags="#guitarra #tracychapman #fastcar #guitarraacustica #curiosidadesdeguitarra")

v(230,"El himno que salió mirando la tele","violeta","folk",
 "¡Este himno salió mirando la tele! Peter Buck, de R.E.M., se había comprado una mandolina, y practicaba en el sillón mientras grababa todo. Al otro día escuchó la cinta, y entre un montón de pruebas estaba el riff de Losing My Religion. ¿Vos tocás mirando la tele?",
 ["ESTE HIMNO SALIÓ","MIRANDO","LA TELE"],"Peter","tele","¡MIRANDO TELE!",
 [(None,120),("otro dia",87),("Losing",104)],[(None,"señala"),("tele","susto"),("Peter","explica"),("otro dia","explica"),("Losing","festeja"),("Vos","señala")],
 [("Peter","otro dia","PETER BUCK","Y SU MANDOLINA NUEVA"),("otro dia","Losing","ESCUCHÓ LA CINTA","Y AHÍ ESTABA"),("Losing","Vos","LOSING MY","RELIGION")],
 ("Vos","¿Vos tocás","mirando la tele?"),"izq","persiana","notas","""
    P.tit(tp, w, "GRABANDO…", COLOR)
    if int(t * 2) % 2 == 0:
        tp.circle(64, 46, 12, fill=(255, 60, 70))
    for s in (-1, 1):
        tp.line([(316, 126), (316 + s * 42, 84)], 5, (180, 176, 200))
        tp.circle(316 + s * 42, 84, 6, fill=(180, 176, 200))
    tp.rect(204, 126, 440, 304, fill=(150, 92, 56), outline=(60, 34, 22), w=5, r=16)
    tp.rect(220, 140, 380, 290, fill=(30, 40, 60), outline=(60, 34, 22), w=4, r=20)
    i = int(t * 1.2) % 3
    c = ((90, 190, 230), (250, 150, 90), (140, 220, 130))[i]
    tp.rect(228, 148, 372, 282, fill=c, r=16)
    if i == 0:
        tp.circle(300 + 40 * math.sin(t * 3), 226 - 40 * abs(math.sin(t * 5)), 17, fill=WHITE, outline=(40, 40, 60), w=4)
        tp.line([(240, 256), (360, 256)], 6, (50, 130, 70))
    elif i == 1:
        P.carita(tp, 300, 216, 40, (255, 224, 120), 0.8)
    else:
        P.corazon(tp, 300, 214, 34 + 5 * math.sin(t * 8), (230, 60, 90))
    for y in (166, 206):
        tp.circle(410, y, 13, fill=(236, 214, 170), outline=(60, 34, 22), w=3)
        tp.line([(410, y), (410 + 9 * math.cos(t + y), y + 9 * math.sin(t + y))], 4, (60, 34, 22))
    for j in range(4):
        tp.line([(396, 240 + j * 12), (424, 240 + j * 12)], 4, (60, 34, 22))
    for x in (236, 408):
        tp.line([(x, 304), (x - 8, 334)], 9, (60, 34, 22))
    f = P.giro(108, 254, 1.18, 22 + 3 * math.sin(t * 9))
    pts = [f(46 * math.sin(a) * (1 - 0.42 * (math.cos(a) > 0) * math.cos(a)), 12 - 56 * math.cos(a)) for a in [i_ * math.pi / 16 for i_ in range(33)]]
    tp.poly([f(-7, -40), f(-7, -104), f(7, -104), f(7, -40)], fill=(96, 58, 34), outline=WHITE, w=3)
    tp.poly([f(-14, -102), f(-10, -132), f(10, -132), f(14, -102)], fill=(96, 58, 34), outline=WHITE, w=3)
    tp.poly(pts, fill=(222, 146, 72), outline=WHITE, w=4)
    tp.circle(*f(0, 4), 13, fill=(50, 30, 20))
    for d in (-6, -2, 2, 6):
        tp.line([f(d, -100), f(d, 48)], 1.6, (240, 240, 240))
""",size=60,tit="Este himno salió mirando la tele 📺🎶",alts=("Cómo nació Losing My Religion","Una mandolina, un sillón y un casete"),
 desc="Peter Buck (R.E.M.) recién se había comprado una mandolina y aprendía a tocarla mirando la tele, con el grabador prendido. Al día siguiente encontró en la cinta el riff de Losing My Religion.",q="¿Vos tocás mirando la tele?",tags="#guitarra #mandolina #rem #losingmyreligion #curiosidadesdeguitarra")

v(231,"La balada que empieza con dos errores","verde","pop",
 "¡Esta canción empieza con dos errores! En Good Riddance, el guitarrista de Green Day arranca, se equivoca, para, y arranca otra vez. ¡Y lo dejaron en el disco! Hoy suena en todas las despedidas. A veces, el error la hace más humana. ¿Vos subirías una toma con un error?",
 ["ESTA CANCIÓN","EMPIEZA CON","DOS ERRORES"],"Good","errores","¡DOS ERRORES!",
 [(None,87),("despedidas",97),("humana",102)],[(None,"señala"),("errores","susto"),("Good","explica"),("disco","festeja"),("despedidas","explica"),("subirias","señala")],
 [("Good","dejaron","GREEN DAY","SE EQUIVOCA Y SIGUE"),("dejaron","A veces","LO DEJARON","EN EL DISCO"),("A veces","subirias","EL ERROR LA HACE","MÁS HUMANA")],
 ("subirias","¿Subirías una","toma con error?"),"der","barrido","luces","""
    u = (t * 0.36) % 1
    x = 44 + 392 * u
    e1, e2 = 128, 226
    est = "TOMA 1" if x < e1 else ("TOMA 2" if x < e2 else "TOMA 3")
    P.tit(tp, w, est, ROJO if x < e2 else AC)
    tp.rect(32, 92, 448, 268, fill=(18, 44, 34), outline=TINTA, w=5, r=12)
    for i in range(60):
        a = 40 + i * 6.7
        if e1 - 8 < a < e1 + 20 or e2 - 8 < a < e2 + 20:
            g = 3
        else:
            g = 16 + 46 * abs(math.sin(i * 0.83) * math.cos(i * 0.31 + 1))
        c = COLOR if a < x else (70, 110, 90)
        tp.line([(a, 180 - g), (a, 180 + g)], 4, c)
    for e in (e1, e2):
        if x > e:
            z = 1 + max(0, 0.8 - (x - e) / 26)
            for s in (-1, 1):
                tp.line([(e + 6 - 17 * z, 180 - s * 17 * z), (e + 6 + 17 * z, 180 + s * 17 * z)], 10, ROJO)
    tp.line([(x, 84), (x, 276)], 5, WHITE)
    tp.poly([(x - 12, 78), (x + 12, 78), (x, 96)], fill=WHITE, outline=TINTA, w=3)
    if x > 300:
        z = min(1, (x - 300) / 20)
        tp.line([(350, 312), (350 + 22 * z, 334), (350 + 66 * z, 334 - 48 * z)], 13, AC)
        tp.text(200, 316, "¡QUEDÓ!", "arialblack", 38 * z + 2, AC)
    else:
        tp.text(240, 316, "UY…" if x > e1 and (x - e1) % 98 < 40 else "GRABANDO", "arialblack", 34, TINTA)
""",size=60,sfx="buzz",tit="Esta canción empieza con dos errores ❌❌✅",alts=("El error que Green Day dejó en el disco","Good Riddance y la toma imperfecta"),
 desc="Al principio de Good Riddance (Time of Your Life) se escucha a Billie Joe Armstrong equivocarse dos veces antes de arrancar. Lo dejaron en la versión final del disco.",q="¿Vos subirías una toma con un error?",tags="#guitarra #greenday #goodriddance #guitarraacustica #curiosidadesdeguitarra")

v(232,"La canción que investigó el FBI","oro","blues",
 "¡El FBI investigó esta canción durante dos años! En Louie Louie no se entiende lo que canta, y en mil novecientos sesenta y cuatro corrió el rumor de que decía groserías. La escucharon rápida, lenta y al derecho. ¿El veredicto? Imposible de entender. ¿Qué tema cantás sin saber la letra?",
 ["EL FBI INVESTIGÓ","ESTA CANCIÓN","DOS AÑOS"],"Louie","investigo","¡CASO ABIERTO!",
 [(None,117),("rumor",107),("veredicto",86)],[(None,"señala"),("investigo","susto"),("Louie","explica"),("rumor","explica"),("veredicto","festeja"),("sin saber","señala")],
 [("Louie","escucharon","LOUIE LOUIE","NO SE ENTENDÍA NADA"),("escucharon","veredicto","LA ESCUCHARON A","TODA VELOCIDAD"),("veredicto","sin saber","VEREDICTO: IMPOSIBLE","DE ENTENDER")],
 ("sin saber","¿Qué tema cantás","sin saber la letra?"),"izq","circulo","luces","""
    i = int(t * 0.8) % 3
    P.tit(tp, w, ("NORMAL", "MÁS LENTO", "MÁS RÁPIDO")[i], COLOR)
    P.disco(tp, 162, 224, 122, (226, 70, 60), t, (0.5, 0.18, 1.6)[i])
    x = 170 + 62 * math.sin(t * 1.3)
    y = 214 + 40 * math.cos(t * 1.7)
    q = math.radians(48)
    tp.line([(x + 62 * math.cos(q), y + 62 * math.sin(q)), (x + 126 * math.cos(q), y + 126 * math.sin(q))], 26, (30, 24, 18))
    tp.line([(x + 62 * math.cos(q), y + 62 * math.sin(q)), (x + 124 * math.cos(q), y + 124 * math.sin(q))], 17, (190, 120, 60))
    tp.circle(x, y, 60, fill=(150, 196, 224), outline=(255, 240, 200), w=10)
    tp.text(x, y, "¿?", "arialblack", 44, WHITE)
    f = P.giro(376, 196, 1, 5)
    tp.poly([f(-72, -94), f(-20, -94), f(-8, -78), f(74, -78), f(74, 96), f(-72, 96)], fill=(222, 184, 116), outline=(60, 44, 20), w=5)
    tp.text(*f(0, -44), "CASO", "arialblack", 28, (60, 44, 20))
    for j in range(3):
        tp.line([f(-50, -10 + j * 24), f(50 - j * 16, -10 + j * 24)], 6, (150, 116, 62))
    if (t * 0.8) % 1 > 0.35:
        P.cartel(tp, *f(0, 66), 126, 38, "SECRETO", (222, 184, 116), (200, 36, 30), -8, 24, (200, 36, 30))
""",size=60,sfx="buzz",tit="El FBI investigó esta canción dos años 🕵️🎶",alts=("El misterio de Louie Louie","La letra que nadie entendió"),
 desc="Entre 1964 y 1965 el FBI analizó Louie Louie, de The Kingsmen, porque decían que la letra era obscena. La escucharon a distintas velocidades y concluyeron que era ininteligible a cualquiera de ellas.",q="¿Qué tema cantás sin saber la letra?",tags="#guitarra #louielouie #rock #historiasdelrock #curiosidadesdeguitarra")

v(233,"El acorde que resolvió un matemático","cian","pop",
 "¡Nadie podía sacar este acorde, y lo resolvió un matemático! Es el golpe con el que empieza A Hard Day's Night, de los Beatles. Durante cuarenta años todos discutieron. Hasta que Jason Brown midió cada frecuencia con una fórmula, ¡y encontró que también había un piano! ¿Lo reconocés cuando suena?",
 ["ESTE ACORDE LO","RESOLVIÓ UN","MATEMÁTICO"],"golpe","matematico","¡FÓRMULA!",
 [(None,111),("Beatles",87),("piano",90)],[(None,"señala"),("matematico","susto"),("golpe","explica"),("Jason","explica"),("piano","festeja"),("reconoces","señala")],
 [("golpe","Jason","A HARD DAY'S NIGHT","ARRANCA CON UN GOLPE"),("Jason","encontro","MIDIÓ CADA","FRECUENCIA"),("encontro","reconoces","NO SOLO GUITARRAS:","HAY UN PIANO")],
 ("reconoces","¿Lo reconocés","cuando suena?"),"der","persiana","luces","""
    u = 0.42 * P.tramo(t, TT, "x", 0.62 / 0.42, 1 / 0.42, True)
    P.tit(tp, w, "¿QUÉ NOTAS SON?" if u < 0.62 else "¡HAY UN PIANO!", COLOR)
    tp.line([(44, 262), (440, 262)], 4, WHITE)
    tp.line([(44, 262), (44, 92)], 4, WHITE)
    pic = {4: 0.8, 9: 1.0, 13: 0.62, 18: 0.9, 23: 0.7, 28: 0.55, 33: 0.42}
    g = 0.55 + 0.45 * math.exp(-u * 1.6)
    for i in range(38):
        h_ = 8 + 7 * abs(math.sin(i * 2.3 + t * 7))
        k = pic.get(i)
        if k:
            h_ = 150 * k * g * (0.94 + 0.06 * math.sin(t * 20 + i))
        c = (255, 190, 70) if k and u >= 0.62 and i in (13, 23, 33) else (COLOR if k else (60, 96, 120))
        tp.line([(56 + i * 10, 260), (56 + i * 10, 260 - h_)], 7, c, cap=False)
    x = 50 + 390 * min(1, u / 0.6)
    if u < 0.62:
        tp.circle(x, 150, 34, outline=WHITE, w=6)
        tp.line([(x + 24, 174), (x + 50, 200)], 9, WHITE)
    act = [2, 5, 9] if u >= 0.62 else []
    P.teclado(tp, 60, 288, 424, 356, 13, act, (255, 190, 70))
""",size=58,tit="El acorde que resolvió un matemático 🧮🎸",alts=("El misterio de A Hard Day's Night","40 años discutiendo un acorde"),
 desc="El matemático Jason Brown analizó con transformadas de Fourier el primer acorde de A Hard Day's Night, y concluyó que ahí también suena un piano, tocado por George Martin.",q="¿Lo reconocés cuando suena?",tags="#guitarra #beatles #acordes #matematica #curiosidadesdeguitarra",tt={'x': 'tambien habia'})

v(234,"Hallelujah te dicta los acordes","naranja","vals",
 "¡La letra de Hallelujah te dicta los acordes! Escuchala bien: nombra la cuarta, la quinta, la menor que cae y la mayor que sube. Y justo ahí suenan Fa, Sol, La menor y Fa. Leonard Cohen escondió una clase de armonía adentro de la canción. ¿Te animás a tocarla?",
 ["HALLELUJAH","TE DICTA SUS","ACORDES"],"Escuchala","acordes","¡ESCUCHÁ LA LETRA!",
 [(None,108),("suenan",157),("Leonard",89)],[(None,"señala"),("acordes","festeja"),("Escuchala","explica"),("suenan","explica"),("Leonard","festeja"),("animas","señala")],
 [("Escuchala","suenan","CUARTA, QUINTA,","MENOR Y MAYOR"),("suenan","Leonard","FA - SOL - LAm - FA","EN TONO DE DO"),("Leonard","animas","UNA CLASE ADENTRO","DE LA CANCIÓN")],
 ("animas","¿Te animás a","tocarla?"),"izq","fundido","luces","""
    P.tit(tp, w, "EN DO MAYOR", AC)
    i = P.fase(t, TT, ("b", "c", "d"), 1.05) if not TT or t < TT["e"] else int((t - TT["e"]) * 1.6) % 4
    u = (t * 0.95) % 1
    for j, (a, b, c) in enumerate((("4ª", "FA", (240, 170, 50)), ("5ª", "SOL", (60, 160, 90)), ("MENOR", "LAm", (90, 110, 200)), ("MAYOR", "FA", (226, 80, 60)))):
        x = 74 + j * 111
        on = i == j
        y = 196 + (22 if j == 2 else (-22 if j == 3 else 0)) - (12 * math.sin(math.pi * u) if on else 0)
        z = 1.1 if on else 0.94
        tp.rect(x - 48 * z, y - 52 * z, x + 48 * z, y + 52 * z, fill=c if on else tuple(int(v * 0.35 + 165) for v in c), outline=TINTA, w=6 if on else 4, r=16)
        tp.text(x, y - 4, b, "arialblack", 36 * z, WHITE)
        tp.text(x, y - 80, a, "arialblack", 25 if len(a) < 4 else 21, TINTA if on else (150, 130, 116))
        if on:
            P.notas(tp, t, x - 30, x + 30, 330, 270, 2, c, 0.8)
    P.vibra(tp, 40, 440, 336, 7 * math.exp(-u * 2.4), t, 5, TINTA)
""",size=60,tit="Hallelujah te dicta los acordes 🤯🎶",alts=("La clase escondida en Hallelujah","Fa, Sol, La menor, Fa: está en la letra"),
 desc="Leonard Cohen describe la armonía en la propia letra de Hallelujah: cuando nombra la cuarta, la quinta, la menor y la mayor, suenan justo esos acordes. En tono de Do: Fa, Sol, La menor y Fa.",q="¿Te animás a tocarla?",tags="#guitarra #hallelujah #leonardcohen #acordes #curiosidadesdeguitarra",tt={'b': 'la quinta', 'c': 'la menor', 'd': 'la mayor', 'e': 'suenan'})

v(235,"El número uno que sale de la Biblia","lacre","folk",
 "¡Este número uno lo escribieron hace más de dos mil años! La letra de Turn, Turn, Turn, de los Byrds, sale casi toda de Eclesiastés: tiempo de llorar, tiempo de reír, tiempo de paz. Pete Seeger le puso la música, y en mil novecientos sesenta y cinco llegó al uno. ¿La escuchaste?",
 ["ESTE NÚMERO UNO","TIENE MÁS DE","2000 AÑOS"],"Turn","dos mil","¡DE LA BIBLIA!",
 [(None,117),("Eclesiastes",153),("Pete",93)],[(None,"señala"),("dos mil","susto"),("Turn","explica"),("Eclesiastes","explica"),("llego","festeja"),("escuchaste","señala")],
 [("Turn","Pete","ECLESIASTÉS 3:","TODO TIENE SU TIEMPO"),("Pete","llego","PETE SEEGER","LE PUSO MÚSICA"),("llego","escuchaste","THE BYRDS, 1965:","NÚMERO UNO")],
 ("escuchaste","¿La","escuchaste?"),"der","circulo","hojas","""
    P.tit(tp, w, "ECLESIASTÉS 3", AC)
    i = int(t * 0.75) % 4
    u = (t * 0.75) % 1
    par = (("LLORAR", "REÍR"), ("CALLAR", "HABLAR"), ("PLANTAR", "COSECHAR"), ("GUERRA", "PAZ"))[i]
    tp.text(240, 92, "TIEMPO DE", "arialblack", 27, TINTA)
    k = smooth(min(1, u * 4))
    for d, s, c in ((-1, par[0], (92, 112, 150)), (1, par[1], (196, 128, 30))):
        x = 240 + d * 118
        tp.rect(x - 100 * k, 116, x + 100 * k, 164, fill=c, outline=TINTA, w=4, r=10)
        if k > 0.7:
            tp.text(x, 140, s, "arialblack", min(30, 176 / (0.7 * len(s))), WHITE)
    tp.poly([(188, 186), (292, 186), (246, 262), (292, 338), (188, 338), (234, 262)], fill=(255, 250, 232), outline=TINTA, w=5)
    v_ = (t * 0.19) % 1
    a = 34 * (1 - v_)
    tp.poly([(240 - a, 252 - 60 * (1 - v_)), (240 + a, 252 - 60 * (1 - v_)), (240, 256)], fill=(224, 170, 70))
    b = 40 * math.sqrt(v_)
    tp.poly([(240 - b, 334), (240 + b, 334), (240, 334 - 54 * v_)], fill=(224, 170, 70))
    tp.line([(240, 256), (240, 332)], 3, (224, 170, 70))
    for y in (182, 342):
        tp.rect(172, y - 9, 308, y + 9, fill=(140, 84, 44), outline=TINTA, w=4, r=6)
    P.disco(tp, 390, 262, 58, (196, 60, 40), t, 0.55)
    P.notas(tp, t, 60, 130, 336, 190, 3, AC, 0.9)
""",size=60,tit="Un número uno con más de 2000 años 📜🎶",alts=("El hit que salió de Eclesiastés","De la Biblia al número uno"),
 desc="Turn! Turn! Turn! toma su letra casi entera de Eclesiastés 3. Pete Seeger le puso música a fines de los 50, y la versión de The Byrds llegó al número uno en Estados Unidos en diciembre de 1965.",q="¿La escuchaste?",tags="#guitarra #biblia #eclesiastes #thebyrds #curiosidadesdeguitarra")

v(236,"U2 cerraba con un salmo","rojo","epica",
 "¡U2 cerraba los recitales cantando un salmo! Les faltaba un tema para terminar el disco War, y se les acababa el tiempo de estudio. Bono abrió la Biblia en el salmo cuarenta, y lo grabaron en un ratito. Le pusieron, simplemente, Cuarenta. ¡Y la gente se iba cantándolo! ¿Lo conocías?",
 ["U2 CERRABA","LOS RECITALES CON","UN SALMO"],"faltaba","salmo","¡UN SALMO!",
 [(None,103),("faltaba",87),("gente",89)],[(None,"señala"),("salmo","susto"),("faltaba","explica"),("Bono","explica"),("gente","festeja"),("conocias","señala")],
 [("faltaba","Bono","LES FALTABA","UN TEMA"),("Bono","gente","ABRIERON LA BIBLIA:","SALMO 40"),("gente","conocias","TODO EL ESTADIO","LO CANTABA")],
 ("conocias","¿Lo","conocías?"),"izq","barrido","luces","""
    P.tit(tp, w, "SALMO 40", AC)
    P.libro(tp, 250, 192, 0.88, (("", "", ""), ("“40”", "")), (120, 30, 40), size=52)
    g = 10 * math.sin(t * 3)
    for i in range(12):
        x = 60 + i * 34
        a = 14 * math.sin(t * 2.4)
        y = 338 + (6 if i % 2 else 0)
        tp.line([(x, y), (x + a, y - 38)], 8, (60, 30, 40))
        tp.circle(x, y + 8, 13, fill=(60, 30, 40))
        tp.rect(x + a - 5, y - 54, x + a + 5, y - 38, fill=(240, 240, 240), r=2)
        k = 1 + 0.2 * math.sin(t * 9 + i * 2)
        tp.ellipse(x + a - 6 * k, y - 74 * k + (k - 1) * 40, x + a + 6 * k, y - 54, fill=(255, 170, 50))
        tp.ellipse(x + a - 3, y - 66, x + a + 3, y - 55, fill=(255, 240, 160))
""",size=60,tit="U2 cerraba los recitales con un salmo 🙌🎸",alts=("La historia de “40”","El salmo que cantaba todo el estadio"),
 desc="“40”, el último tema del disco War (1983), está basado en el Salmo 40 y se armó en las últimas horas de estudio. U2 lo usó durante años para cerrar los shows, con la gente cantando mientras se iba.",q="¿Lo conocías?",tags="#guitarra #u2 #salmos #biblia #curiosidadesdeguitarra")

v(237,"Los tres Grammy de Elvis","verde","blues",
 "¡El rey del rock ganó tres Grammy, y ninguno fue por el rock! Los tres de Elvis fueron por música góspel, la que cantaba de chico en la iglesia. Y dos de esos premios fueron por el mismo himno: Cuán Grande es Él. ¿Sabías que Elvis cantaba góspel?",
 ["EL REY DEL ROCK","NO GANÓ NI UN","GRAMMY DE ROCK"],"Los tres","ninguno","¡NINGUNO!",
 [(None,91),("chico",81),("himno",108)],[(None,"señala"),("ninguno","susto"),("Los tres","explica"),("chico","explica"),("himno","festeja"),("Sabias","señala")],
 [("Los tres","dos de","LOS TRES FUERON","POR GÓSPEL"),("dos de","himno","DOS, POR EL","MISMO HIMNO"),("himno","Sabias","CUÁN GRANDE","ES ÉL")],
 ("Sabias","¿Sabías que","cantaba góspel?"),"der","fundido","notas","""
    P.tit(tp, w, "3 DE 3: GÓSPEL", AC)
    i = int(t * 1.2) % 3
    for j, (x, a) in enumerate(((92, "1967"), (240, "1972"), (388, "1974"))):
        on = i == j
        z = 1.12 if on else 0.96
        f = P.giro(x, 226, z, 3 * math.sin(t * 8) if on else 0)
        if on:
            P.rayos(tp, x, 196, 74, 92, 10, (255, 205, 80), t, 6)
        oro, som = (244, 194, 66), (186, 130, 30)
        tp.poly([f(-40, 48), f(40, 48), f(46, 84), f(-46, 84)], fill=(66, 44, 30), outline=TINTA, w=4)
        tp.poly([f(-26, 26), f(26, 26), f(30, 48), f(-30, 48)], fill=som, outline=TINTA, w=4)
        tp.line([f(0, 26), f(6, 6), f(-6, -10)], 11 * z, TINTA)
        tp.line([f(0, 26), f(6, 6), f(-6, -10)], 6 * z, oro)
        tp.poly([f(-6, 0), f(-16, -14), f(2, -74), f(52, -60), f(46, -20)], fill=oro, outline=TINTA, w=4)
        q = f(28, -50)
        tp.circle(q[0], q[1], 27 * z, fill=som, outline=TINTA, w=4)
        tp.circle(q[0], q[1], 13 * z, fill=(110, 74, 20))
        tp.text(x, 338, a, "arialblack", 27 * z, AC if on else (140, 150, 146))
""",size=62,tit="El rey del rock no ganó ni un Grammy de rock 👑🙏",alts=("Los tres Grammy de Elvis fueron por góspel","Elvis y Cuán Grande es Él"),
 desc="Elvis Presley ganó tres Grammy y los tres fueron por grabaciones de góspel: el disco How Great Thou Art, el disco He Touched Me y una versión en vivo de How Great Thou Art (Cuán Grande es Él).",q="¿Sabías que Elvis cantaba góspel?",tags="#elvis #gospel #musicacristiana #cuangrandeesel #curiosidadesdeguitarra")
