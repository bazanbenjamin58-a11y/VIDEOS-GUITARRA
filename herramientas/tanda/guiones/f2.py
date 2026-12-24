v(298,"Grabó el disco él solo","cian","rock",
 "¡Grabó un disco entero él solo, en seis días! En mil novecientos noventa y cuatro, Dave Grohl tocó la batería, el bajo, las guitarras, y también cantó. Repartió unos casetes, y para que nadie supiera que era él, lo firmó como una banda: ¡Foo Fighters! ¿Qué instrumento tocarías vos?",
 ["GRABÓ UN DISCO","ÉL SOLO, EN","SEIS DÍAS"],"Dave","solo","¡ÉL SOLO!",
 [(None,96),("Repartio",117),("Foo",103)],[(None,"señala"),("solo","susto"),("Dave","explica"),("Repartio","explica"),("Foo","festeja"),("Que instrumento","señala")],
 [("Dave","Repartio","DAVE GROHL TOCÓ","CASI TODO"),("Repartio","lo firmo","REPARTIÓ CASETES","DE INCÓGNITO"),("lo firmo","Que instrumento","PARECÍA UNA BANDA:","FOO FIGHTERS")],
 ("Que instrumento","¿Qué instrumento","tocarías vos?"),"izq","persiana","luces","""
    P.tit(tp, w, "BANDA DE UNO", AC)
    k = 1 + int((t % 4.2) / 0.55)
    ropa, pelo = (214, 62, 70), (74, 48, 32)
    for j, c in enumerate(((70, 220, 255), (255, 120, 200), (255, 214, 90))):
        x = 92 + j * 148
        tp.poly([(x - 10, 78), (x + 10, 78), (x + 58, 356), (x - 58, 356)], fill=P.lerp3(c, CARD, 0.82))
    g = 10 * math.sin(t * 11)
    if k >= 1:
        P.monigote(tp, 92, 330, 1.0, ropa, pelo, brazos=(62 + g, 62 - g), boca=0.2, borde=(12, 14, 20))
        for dx, dy, r in ((-46, 282, 20), (46, 282, 20)):
            tp.ellipse(92 + dx - r, dy - 9, 92 + dx + r, dy + 9, fill=(240, 240, 244), outline=(90, 200, 230), w=4)
        tp.circle(92, 322, 34, fill=(240, 240, 244), outline=(90, 200, 230), w=6)
        tp.text(92, 322, "1", "arialblack", 30, (30, 40, 60))
        for s in (-1, 1):
            tp.ellipse(92 + s * 56 - 22, 236 + s * 0.4 * g - 5, 92 + s * 56 + 22, 236 + s * 0.4 * g + 5, fill=(255, 210, 90))
    if k >= 2:
        P.monigote(tp, 240, 352, 1.12, ropa, pelo, brazos=(30, 150 + g), boca=0.5 + 0.4 * math.sin(t * 13), borde=(12, 14, 20))
        tp.line([(266, 352), (266, 232), (256, 222)], 5, (190, 196, 210))
        tp.circle(253, 219, 9, fill=(120, 126, 140))
    if k >= 3:
        P.monigote(tp, 388, 352, 1.12, ropa, pelo, brazos=(70, 40 + g), boca=0.3, borde=(12, 14, 20))
        guitar(tp, 384, 286, 0.18, 50, "crema")
    P.notas(tp, t, 150, 340, 200, 96, 4, AC, 0.6)
""",size=66,sfx="boom",tit="Grabó un disco él solo… en seis días 🥁🎸",alts=("La banda de una sola persona","Foo Fighters empezó siendo uno"),
 desc="En octubre de 1994, Dave Grohl se encerró seis días en un estudio de Seattle y grabó casi todo el primer disco de Foo Fighters él solo. Usó un nombre de banda para que no supieran que era él.",q="¿Qué instrumento tocarías vos?",tags="#guitarra #foofighters #davegrohl #rock #curiosidadesdeguitarra")

v(299,"Vendió sus guitarras por el clima","verde","blues",
 "¡Vendió sus guitarras por veintiún millones de dólares, y no se quedó con nada! David Gilmour, de Pink Floyd, subastó más de ciento veinte. La Strato negra sola se fue en casi cuatro millones. ¡Y donó todo para cuidar el clima! ¿Vos podrías soltar la tuya?",
 ["VENDIÓ SUS","GUITARRAS Y","DONÓ TODO"],"David","nada","¡NADA!",
 [(None,91),("La Strato",88),("dono",121)],[(None,"señala"),("nada","susto"),("David","explica"),("La Strato","explica"),("dono","festeja"),("Vos","señala")],
 [("David","La Strato","GILMOUR SUBASTÓ","MÁS DE 120"),("La Strato","dono","LA STRATO NEGRA:","CASI 4 MILLONES"),("dono","Vos","TODO PARA CUIDAR","EL CLIMA")],
 ("Vos","¿Podrías","soltar la tuya?"),"der","circulo","hojas","""
    P.tit(tp, w, "21 MILLONES", AC)
    guitar(tp, 104, 262, 0.36, 8 + 3 * math.sin(t * 2.2), "crema")
    cx, cy = 340, 236
    r = 96 + 3 * math.sin(t * 5)
    P.rayos(tp, cx, cy, 104, 118, 20, COLOR, t, 6)
    tp.circle(cx, cy, r, fill=(66, 150, 226), outline=TINTA, w=5)
    q = (t * 26) % 192
    for bx, by, m in ((-110, -34, 1.0), (-14, 26, 0.9), (82, -34, 1.0), (178, 26, 0.9)):
        x = bx + q - 60
        pts = []
        for a, b in ((-30, -26), (-6, -36), (24, -24), (30, 2), (10, 30), (-14, 22), (-34, 4)):
            px, py = (x + a * m), (by + b * m)
            d = math.hypot(px, py)
            f = min(1, (r - 7) / d) if d else 1
            pts.append((cx + px * f, cy + py * f))
        if abs(x) < 118:
            tp.poly(pts, fill=(92, 186, 84))
    P.corazon(tp, cx, cy, 40 + 5 * math.sin(t * 5), (232, 60, 70))
    for j in range(6):
        u = (t * 0.55 + j / 6) % 1
        x, y = 128 + 176 * u, 214 - 100 * math.sin(math.pi * u)
        tp.circle(x, y, 13, fill=(255, 206, 70), outline=(170, 120, 20), w=4)
        tp.text(x, y, "$", "arialblack", 16, (130, 86, 10))
""",size=68,sfx="chime",tit="Vendió sus guitarras… y donó todo 🌎🎸",alts=("21 millones para cuidar el clima","La subasta de David Gilmour"),
 desc="En 2019, David Gilmour subastó más de 120 guitarras en Nueva York. Juntaron US$ 21,5 millones; la famosa Strato negra se vendió en casi 4 millones. Todo fue a ClientEarth, una organización que trabaja por el clima.",q="¿Vos podrías soltar la tuya?",tags="#guitarra #davidgilmour #pinkfloyd #stratocaster #curiosidadesdeguitarra")

v(300,"Casi ocho mil guitarras a la vez","rojo","rock",
 "¡Casi ocho mil guitarras tocando el mismo tema a la vez! Pasó en Breslavia, Polonia, el primero de mayo de dos mil veintitrés. Todos los años la plaza se llena para tocar Hey Joe, el clásico de Hendrix. ¡Esa vez fueron siete mil novecientos sesenta y siete! ¿Vos irías?",
 ["CASI 8 MIL","GUITARRAS","A LA VEZ"],"Paso","mil","¡OCHO MIL!",
 [(None,145),("Todos",84),("Esa vez",103)],[(None,"señala"),("mil","susto"),("Paso","explica"),("Todos","explica"),("Esa vez","festeja"),("Vos","señala")],
 [("Paso","Todos","BRESLAVIA, POLONIA","1 DE MAYO DE 2023"),("Todos","Esa vez","LA PLAZA ENTERA","TOCA HEY JOE"),("Esa vez","Vos","7.967 GUITARRAS","AL MISMO TIEMPO")],
 ("Vos","¿Vos","irías?"),"izq","barrido","notas","""
    P.tit(tp, w, "¡TODOS JUNTOS!", AC, m=38)
    s = math.sin(t * 6.3)
    for f in range(2):
        for i in range(6):
            x = 82 + i * 67 + (14 if f else 0)
            y = 170 + f * 102
            guitar(tp, x, y + 4 * abs(s), 0.185, 14 * s + (4 if i % 2 else -4), ("electrica", "acustica", "crema")[(i + f) % 3])
    k = min(0.8, 0.8 * t / TT["x"]) + 0.2 * smooth(max(0, min(1, (t - TT["x"]) / 1.8))) if TT else smooth((t % 5.0) / 3.2)
    n = min(7967, int(7967 * k + 0.5))
    tx = "%d.%03d" % (n // 1000, n % 1000) if n > 999 else str(n)
    tp.rect(122, 312, 358, 362, fill=AC, outline=TINTA, w=4, r=14)
    tp.text(240, 337, tx, "arialblack", 38, WHITE)
""",size=74,sfx="boom",tit="Casi 8 mil guitarras tocando a la vez 😱🎸",alts=("La plaza que toca Hey Joe","7.967 guitarristas, un solo tema"),
 desc="Cada 1 de mayo, la plaza de Breslavia (Polonia) se llena de guitarristas que tocan juntos Hey Joe, el clásico de Jimi Hendrix. En 2023 se juntaron 7.967.",q="¿Vos irías?",tags="#guitarra #heyjoe #jimihendrix #polonia #curiosidadesdeguitarra",tt={'x': 'siete mil'})

v(301,"El riff que sigue las piñas","naranja","epica",
 "¡Este riff copia los golpes de una pelea! Stallone quería un tema de Queen para Rocky tres, pero no consiguió el permiso. Entonces llamó a Survivor. Ellos miraron la película, y pusieron cada acorde justo con una piña. ¡Eye of the Tiger fue número uno! ¿Lo usás para entrenar?",
 ["ESTE RIFF COPIA","LOS GOLPES DE","UNA PELEA"],"Stallone","golpes","¡PIÑAS!",
 [(None,140),("Entonces",104),("Eye",117)],[(None,"señala"),("golpes","susto"),("Stallone","explica"),("Entonces","explica"),("Eye","festeja"),("Lo usas","señala")],
 [("Stallone","Entonces","QUERÍA UN TEMA","DE QUEEN"),("Entonces","Eye","UN ACORDE","POR CADA PIÑA"),("Eye","Lo usas","EYE OF THE TIGER:","NÚMERO UNO")],
 ("Lo usas","¿Lo usás","para entrenar?"),"der","persiana","luces","""
    P.tit(tp, w, "¡PUM! ¡PUM! ¡PUM!", AC)
    c = t % 1.9
    g = max([0] + [1 - abs(c - q) / 0.13 for q in (0.12, 0.72, 0.98, 1.24)])
    k = smooth(max(0, min(1, g)))
    sx = 7 * k * math.sin(t * 70)
    tp.rect(306 + sx + 10 * k, 132, 446 + sx + 10 * k, 344, fill=(62, 56, 60), outline=TINTA, w=6, r=12)
    tp.rect(318 + sx + 10 * k, 144, 434 + sx + 10 * k, 332, fill=(206, 188, 150), r=6)
    for dy in (192, 284):
        tp.circle(376 + sx + 10 * k, dy, 40 + 5 * k, fill=(54, 50, 54), outline=TINTA, w=5)
        tp.circle(376 + sx + 10 * k, dy, 16 + 5 * k, fill=(150, 144, 150))
    x = 128 + 92 * k
    y = 238
    tp.line([(46, y + 34), (x - 74, y + 14)], 40, (190, 140, 104))
    tp.rect(x - 86, y - 36, x - 36, y + 48, fill=WHITE, outline=TINTA, w=5, r=8)
    tp.line([(x - 60, y - 32), (x - 60, y + 44)], 5, COLOR)
    tp.ellipse(x - 58, y - 66, x + 66, y + 56, fill=(214, 40, 48), outline=TINTA, w=6)
    tp.ellipse(x - 30, y - 74, x + 40, y - 20, fill=(236, 74, 76), outline=TINTA, w=5)
    tp.line([(x + 30, y - 30), (x + 48, y - 6), (x + 50, y + 16)], 6, (250, 150, 150))
    if k > 0.35:
        e = []
        for i in range(18):
            r = (58 if i % 2 == 0 else 30) * (0.7 + 0.4 * k)
            q = i * math.pi / 9
            e.append((290 + r * math.cos(q), 128 + r * math.sin(q)))
        tp.poly(e, fill=(255, 220, 70), outline=TINTA, w=5)
        tp.text(290, 128, "¡PUM!", "arialblack", 20, (190, 30, 40))
""",size=62,sfx="boom",tit="Este riff copia los golpes de una pelea 🥊🎸",alts=("Cada acorde es una piña","Rocky quería un tema de Queen"),
 desc="Stallone quería usar Another One Bites the Dust en Rocky III, pero no pudo. Survivor compuso Eye of the Tiger mirando la película, y armó el riff para que cayera con las piñas. Estuvo seis semanas en el número uno de Estados Unidos.",q="¿Lo usás para entrenar?",tags="#guitarra #eyeofthetiger #rocky #survivor #curiosidadesdeguitarra")

v(302,"Suena en casamientos y no es de amor","violeta","pop",
 "¡La ponen en los casamientos, y no es una canción de amor! Every Breath You Take habla de alguien obsesionado, que vigila cada paso que das. Lo contó el mismo Sting. Y la guitarra de Andy Summers salió en una sola toma. ¿Qué tema pondrías en tu casamiento?",
 ["SUENA EN LOS","CASAMIENTOS Y","NO ES DE AMOR"],"Every","amor","¡NO ES DE AMOR!",
 [(None,121),("Every",113),("Y la",87)],[(None,"señala"),("amor","susto"),("Every","explica"),("Lo conto","explica"),("Y la","festeja"),("Que tema","señala")],
 [("Every","Lo conto","HABLA DE ALGUIEN","QUE VIGILA"),("Lo conto","Y la","LO CONTÓ","EL PROPIO STING"),("Y la","Que tema","ANDY SUMMERS:","UNA SOLA TOMA")],
 ("Que tema","¿Qué tema pondrías","en tu casamiento?"),"izq","circulo","luces","""
    P.tit(tp, w, "TE ESTÁ MIRANDO", AC)
    x = 240 + 130 * math.sin(t * 0.9)
    v = 130 * 0.9 * math.cos(t * 0.9)
    ab = 1 - 0.92 * max(0, 1 - abs((t % 3.1) - 2.9) / 0.13)
    cx, cy = 240, 156
    arr = [(cx - 118 + 236 * i / 24, cy - 62 * ab * math.sin(math.pi * i / 24)) for i in range(25)]
    aba = [(cx + 118 - 236 * i / 24, cy + 50 * ab * math.sin(math.pi * i / 24)) for i in range(25)]
    tp.poly(arr + aba, fill=(250, 246, 255), outline=AC, w=7)
    if ab > 0.55:
        ix, iy = cx + (x - 240) * 0.36, cy + 10
        tp.circle(ix, iy, 38, fill=(120, 70, 210), outline=(70, 34, 140), w=5)
        tp.circle(ix, iy, 19, fill=(18, 10, 30))
        tp.circle(ix + 12, iy - 12, 7, fill=WHITE)
    for i in range(5):
        a = math.pi * (0.2 + 0.15 * i)
        tp.line([(cx - 104 * math.cos(a), cy - 62 * ab * math.sin(a) - 7), (cx - 126 * math.cos(a), cy - 62 * ab * math.sin(a) - 24)], 6, AC)
    b = 3 * abs(math.sin(t * 7))
    P.monigote(tp, x - 24, 358 - b, 0.86, (34, 34, 48), pelo=(40, 28, 22), brazos=(24, 34), borde=(236, 220, 255), boca=0.0)
    tp.poly([(x + 14, 292 - b), (x + 38, 292 - b), (x + 58, 358 - b), (x - 4, 358 - b)], fill=WHITE, outline=(200, 180, 224), w=4)
    P.monigote(tp, x + 26, 358 - b, 0.86, (250, 250, 255), pelo=(150, 96, 50), brazos=(34, 24), borde=(120, 96, 150), pant=(240, 240, 250))
    P.corazon(tp, x + 1, 268 + 5 * math.sin(t * 5), 13, (240, 70, 110))
""",size=64,sfx="boom",tit="La ponen en los casamientos… y no es de amor 👁️🎸",alts=("El tema de amor que da miedo","Every Breath You Take no dice lo que creés"),
 desc="Sting contó que Every Breath You Take habla de celos, vigilancia y control, aunque muchos la elijan para su casamiento. El arpegio de Andy Summers quedó en la primera toma.",q="¿Qué tema pondrías en tu casamiento?",tags="#guitarra #thepolice #everybreathyoutake #sting #curiosidadesdeguitarra")

v(303,"Abrió un libro y salió un clásico","oro","folk",
 "¡Abrió un libro en cualquier página, y le salió un clásico! George Harrison se propuso escribir con lo primero que leyera. Le tocó: llora suavemente. Así nació While My Guitar Gently Weeps, ¡con un solo de su amigo Eric Clapton! Abrí un libro ahora: ¿qué te salió?",
 ["ABRIÓ UN LIBRO","AL AZAR Y SALIÓ","UN CLÁSICO"],"George","clasico","¡AL AZAR!",
 [(None,107),("Le toco",120),("con un",102)],[(None,"señala"),("clasico","susto"),("George","explica"),("Le toco","explica"),("con un","festeja"),("Abri un","señala")],
 [("George","Le toco","HARRISON ESCRIBIÓ","CON LO QUE LEYÓ"),("Le toco","con un","DOS PALABRAS:","LLORA SUAVEMENTE"),("con un","Abri un","EL SOLO LO HIZO","ERIC CLAPTON")],
 ("Abri un","Abrí un libro:","¿qué te salió?"),"der","fundido","notas","""
    P.tit(tp, w, "LO PRIMERO QUE VIO", AC)
    P.libro(tp, 240, 218, 1.0, (["", "LLORA", ""], ["", "SUAVE", ""]), (150, 60, 40), size=34)
    u = (t % 4.0) / 1.1
    if u < 1:
        q = math.pi * u
        x = 240 + 160 * math.cos(q)
        y = 40 * math.sin(q)
        tp.poly([(240, 138), (x, 122 - y), (x, 300 - y), (240, 314)], fill=(255, 250, 236), outline=(190, 176, 146), w=3)
        for i in range(4):
            tp.line([(240 + (x - 240) * 0.2, 172 + i * 32 - y * 0.2), (240 + (x - 240) * 0.85, 166 + i * 32 - y * 0.85)], 4, (206, 194, 168))
    for j in range(4):
        v = (t * 0.55 + j / 4) % 1
        gx, gy = (134, 186, 292, 346)[j], 246 + 96 * v * v
        r = 9 * min(1, v * 5)
        tp.circle(gx, gy, r, fill=(110, 190, 250))
        tp.poly([(gx - r * 0.86, gy - r * 0.5), (gx, gy - r * 2.3), (gx + r * 0.86, gy - r * 0.5)], fill=(110, 190, 250))
    P.notas(tp, t, 60, 420, 120, 92, 3, AC, 0.5)
""",size=64,sfx="magia",tit="Abrió un libro al azar… y salió un clásico 📖🎸",alts=("Dos palabras y un solo de Clapton","Así nació While My Guitar Gently Weeps"),
 desc="George Harrison estaba en la casa de sus padres y decidió escribir una canción con lo primero que viera en un libro. Leyó gently weeps (llora suavemente) y nació While My Guitar Gently Weeps. El solo lo tocó Eric Clapton.",q="Abrí un libro: ¿qué palabra te salió?",tags="#guitarra #thebeatles #georgeharrison #ericclapton #curiosidadesdeguitarra")

v(304,"La melodía que tenía dueño","turquesa","folk",
 "¡Paul Simon creyó que esta melodía no tenía dueño! Le dijeron que era música tradicional de los Andes. Pero El Cóndor Pasa la escribió Daniel Alomía Robles, un compositor peruano, para una obra de mil novecientos trece. El hijo reclamó, ¡y ganó! ¿La sacaste alguna vez en guitarra?",
 ["CREYÓ QUE ESTA","MELODÍA NO","TENÍA DUEÑO"],"Le dijeron","dueno","¡TENÍA DUEÑO!",
 [(None,79),("Pero",98),("El hijo",133)],[(None,"señala"),("dueno","susto"),("Le dijeron","explica"),("Pero","explica"),("gano","festeja"),("La sacaste","señala")],
 [("Le dijeron","Pero","PARECÍA","TRADICIONAL"),("Pero","El hijo","ALOMÍA ROBLES,","PERÚ, 1913"),("El hijo","La sacaste","EL HIJO RECLAMÓ","Y GANÓ")],
 ("La sacaste","¿La sacaste","en guitarra?"),"izq","barrido","hojas","""
    P.tit(tp, w, "EL CÓNDOR PASA", AC, m=38)
    tp.circle(382, 128, 34, fill=(255, 208, 92))
    for pts, c in ((((46, 330), (150, 178), (252, 330)), (120, 170, 176)), (((190, 330), (312, 160), (440, 330)), (92, 146, 156)), (((46, 330), (92, 262), (170, 330)), (70, 122, 132))):
        tp.poly(pts, fill=c)
    tp.poly([(150, 178), (124, 216), (140, 210), (152, 222), (164, 208), (178, 218)], fill=WHITE)
    tp.poly([(312, 160), (276, 210), (296, 202), (312, 216), (328, 200), (350, 210)], fill=WHITE)
    tp.rect(46, 326, 450, 352, fill=(122, 172, 88), r=6)
    x = 240 + 118 * math.sin(t * 0.8)
    y = 142 + 16 * math.sin(t * 1.7)
    a = math.sin(t * 5)
    for s in (-1, 1):
        ala = [(x, y - 8), (x + s * 52, y - 20 - 26 * a), (x + s * 104, y - 8 - 44 * a)]
        for i in range(5):
            ala += [(x + s * (112 - i * 9), y + 4 + i * 5 - 40 * a + i * 6 * a), (x + s * (99 - i * 9), y + 2 + i * 4 - 36 * a + i * 6 * a)]
        ala += [(x + s * 30, y + 20), (x, y + 14)]
        tp.poly(ala, fill=(30, 32, 40))
        tp.line([(x + s * 22, y + 4 - 6 * a), (x + s * 66, y + 1 - 24 * a)], 7, (226, 228, 234))
    tp.ellipse(x - 14, y - 16, x + 14, y + 34, fill=(30, 32, 40))
    tp.poly([(x - 12, y + 26), (x + 12, y + 26), (x + 16, y + 50), (x - 16, y + 50)], fill=(30, 32, 40))
    tp.circle(x, y - 26, 9, fill=(206, 96, 84), outline=(30, 32, 40), w=3)
    tp.ellipse(x - 15, y - 23, x + 15, y - 7, fill=(236, 238, 244), outline=(30, 32, 40), w=3)
    P.notas(tp, t, 70, 420, 312, 236, 4, AC, 0.6)
""",size=66,sfx="magia",tit="Creyó que El Cóndor Pasa no tenía dueño 🦅🎸",alts=("El hijo reclamó y ganó","La melodía peruana más famosa"),
 desc="Daniel Alomía Robles estrenó El Cóndor Pasa en Lima en 1913. A Paul Simon le dijeron que era tradicional; el hijo del compositor reclamó la autoría y se la reconocieron. Él mismo lo llamó un malentendido.",q="¿La sacaste alguna vez en guitarra?",tags="#guitarra #elcondorpasa #peru #musicaandina #curiosidadesdeguitarra")

v(305,"El clásico que sale de un salmo","azul","pop",
 "¡Este clásico de amor sale de la Biblia! Ben E. King se inspiró en un viejo canto de iglesia. Y cuando dice que no tendrá miedo, aunque las montañas se caigan al mar, está usando el Salmo cuarenta y seis. ¡Stand By Me tiene raíz de góspel! ¿Vos lo sabías?",
 ["ESTE CLÁSICO","DE AMOR SALE","DE LA BIBLIA"],"Ben","Biblia","¡DE UN SALMO!",
 [(None,89),("Y cuando",105),("Stand",81)],[(None,"señala"),("Biblia","susto"),("Ben","explica"),("Y cuando","explica"),("Stand","festeja"),("Vos","señala")],
 [("Ben","Y cuando","BEN E. KING:","UN CANTO DE IGLESIA"),("Y cuando","Stand","SALMO 46:2","MONTAÑAS AL MAR"),("Stand","Vos","STAND BY ME:","RAÍZ DE GÓSPEL")],
 ("Vos","¿Vos","lo sabías?"),"der","circulo","luces","""
    P.tit(tp, w, "SALMO 46:2", AC)
    d = 62 * P.ida_vuelta(t, 0.6, 1.4)
    te = 3 * math.sin(t * 40) * (1 if 2 < d < 60 else 0)
    tp.poly([(30 + te, 330 + d), (128 + te, 116 + d), (236 + te, 330 + d)], fill=(124, 112, 140), outline=TINTA, w=5)
    tp.poly([(128 + te, 116 + d), (100 + te, 178 + d), (118 + te, 170 + d), (130 + te, 186 + d), (142 + te, 168 + d), (160 + te, 180 + d)], fill=WHITE)
    tp.poly([(130 + te, 330 + d), (204 + te, 196 + d), (286 + te, 330 + d)], fill=(96, 86, 116), outline=TINTA, w=5)
    for j in range(8):
        u = (t * 1.3 + j / 8) % 1
        tp.circle(64 + j * 28 + 14 * (u - 0.5), 286 - 54 * u * (1 - u) * (d / 26), 6 + 3 * u, fill=(150, 210, 250))
    for j, c in enumerate(((104, 188, 240), (56, 140, 220), (28, 96, 186))):
        yb = 286 + j * 24
        tp.poly([(22, 362)] + [(22 + i * 14.5, yb + 8 * math.sin(i * 0.62 + t * (2.4 + j) + j * 2)) for i in range(31)] + [(457, 362)], fill=c)
    tp.poly([(296, 362), (312, 308), (350, 290), (420, 290), (446, 312), (457, 362)], fill=(150, 120, 90), outline=TINTA, w=5)
    P.monigote(tp, 358, 294, 0.92, (214, 60, 60), pelo=(44, 30, 24), piel=(150, 104, 76), brazos=(20, 50), boca=0.3)
    P.monigote(tp, 412, 294, 0.92, (255, 190, 60), pelo=(30, 22, 20), piel=(176, 124, 90), brazos=(50, 20), boca=0.3)
    P.corazon(tp, 385, 156 + 5 * math.sin(t * 4), 17, (226, 50, 80))
""",size=68,sfx="magia",tit="Este clásico de amor sale de la Biblia 📖🎸",alts=("Stand By Me y el Salmo 46","Montañas que caen al mar"),
 desc="Ben E. King tomó la idea de Stand By Me de un canto góspel. La parte de las montañas que se desmoronan en el mar viene del Salmo 46:2: no temeremos, aunque los montes se hundan en el fondo del mar.",q="¿Vos lo sabías?",tags="#guitarra #standbyme #salmos #gospel #curiosidadesdeguitarra")

v(306,"El coro de iglesia que llegó al ranking","naranja","pop",
 "¡Lo grabaron en su iglesia, y terminó en los rankings del mundo! A fines de los sesenta, Edwin Hawkins le puso ritmo a un himno viejo, para su coro de jóvenes en California. Una radio lo pasó, ¡y Oh Happy Day explotó! Hasta ganó un Grammy. ¿La cantaron en tu iglesia?",
 ["LO GRABARON EN","SU IGLESIA Y FUE","ÉXITO MUNDIAL"],"Edwin","iglesia","¡EN LA IGLESIA!",
 [(None,81),("Una radio",117),("Hasta",91)],[(None,"señala"),("iglesia","susto"),("Edwin","explica"),("Una radio","explica"),("exploto","festeja"),("La cantaron","señala")],
 [("Edwin","Una radio","UN HIMNO VIEJO","CON RITMO NUEVO"),("Una radio","Hasta","OH HAPPY DAY","EXPLOTÓ"),("Hasta","La cantaron","GANÓ UN GRAMMY","EN 1970")],
 ("La cantaron","¿La cantaron","en tu iglesia?"),"izq","persiana","luces","""
    P.tit(tp, w, "OH HAPPY DAY", AC)
    tp.circle(240, 190, 58, fill=(255, 220, 110))
    P.rayos(tp, 240, 190, 68, 104 + 8 * math.sin(t * 6), 20, (255, 206, 90), t * 0.7, 8)
    s = math.sin(t * 5.4)
    P2 = ((78, 344, (120, 78, 56)), (159, 332, (176, 124, 90)), (240, 344, (96, 62, 46)), (321, 332, (150, 104, 76)), (402, 344, (120, 78, 56)))
    pal = abs(math.sin(t * 5.4 + 0.5))
    for i, (x, y, piel) in enumerate(P2):
        x += 9 * s
        P.monigote(tp, x, y, 1.12, (128, 44, 130) if i % 2 == 0 else (226, 96, 22), pelo=(28, 20, 20), piel=piel, brazos=(118 + 34 * pal, 118 + 34 * pal), boca=0.45 + 0.45 * math.sin(t * 8 + i), pant=(70, 24, 74) if i % 2 == 0 else (150, 60, 12))
        tp.poly([(x - 24, y - 52), (x + 24, y - 52), (x + 31, y - 12), (x - 31, y - 12)], fill=(128, 44, 130) if i % 2 == 0 else (226, 96, 22), outline=TINTA, w=4)
        tp.line([(x - 12, y - 104), (x, y - 72), (x + 12, y - 104)], 6, (255, 222, 120))
""",size=62,sfx="magia",tit="Lo grabaron en la iglesia y dio la vuelta al mundo 🙌🎶",alts=("El coro que entró al ranking","La historia de Oh Happy Day"),
 desc="El coro de Edwin Hawkins grabó Oh Happy Day en una iglesia de Berkeley, California. Una radio empezó a pasarla, llegó al puesto 4 en Estados Unidos en 1969 y ganó un Grammy en 1970.",q="¿La cantaron en tu iglesia?",tags="#gospel #ohhappyday #musicacristiana #coro #curiosidadesdeguitarra")

v(307,"El autor que perdió La cumparsita","lacre","milonga",
 "¡El autor del tango más famoso lo vendió, y perdió la plata en las carreras! Gerardo Matos Rodríguez era un estudiante uruguayo, de unos veinte años. Escribió La cumparsita como marcha, para una comparsa de carnaval. Después peleó años para recuperar los derechos. ¿Te la sabés en guitarra?",
 ["VENDIÓ EL TANGO","MÁS FAMOSO Y","LO PERDIÓ TODO"],"Gerardo","plata","¡PERDIÓ TODO!",
 [(None,143),("Escribio",144),("Despues",115)],[(None,"señala"),("plata","susto"),("Gerardo","explica"),("Escribio","festeja"),("Despues","explica"),("Te la","señala")],
 [("Gerardo","Escribio","UN ESTUDIANTE","DE MONTEVIDEO"),("Escribio","Despues","NACIÓ COMO MARCHA","DE CARNAVAL"),("Despues","Te la","AÑOS PELEANDO","POR SUS DERECHOS")],
 ("Te la","¿Te la sabés","en guitarra?"),"der","barrido","notas","""
    P.tit(tp, w, "LA CUMPARSITA", AC)
    tp.rect(30, 326, 450, 350, fill=(196, 150, 96))
    for i in range(9):
        x = 36 + (i * 52 - t * 210) % 412
        tp.line([(x, 338), (min(x + 20, 446), 338)], 5, (150, 104, 60))
    tp.line([(30, 296), (450, 296)], 7, WHITE)
    for i in range(6):
        x = 34 + (i * 80 - t * 210) % 412
        tp.line([(x, 292), (x, 326)], 7, WHITE)

    def caballo(x, y, s, col, crin, num, f):
        c = t * 13 + f
        y += 6 * s * math.sin(c)
        for j, (dx, fa) in enumerate(((-34, 0.0), (-26, 0.7), (28, 2.6), (36, 3.3))):
            q = 0.75 * math.sin(c + fa)
            rx, ry = x + (dx + 26 * math.sin(q)) * s, y + (18 + 26 * math.cos(q)) * s
            q2 = q - 0.7 * max(0, math.cos(c + fa))
            tp.line([(x + dx * s, y + 10 * s), (rx, ry), (rx + 22 * math.sin(q2) * s, ry + 22 * math.cos(q2) * s)], 9 * s, TINTA if j % 3 else crin)
        tp.poly([(x - 44 * s, y - 8 * s), (x - 74 * s, y - 16 * s + 5 * math.sin(c)), (x - 82 * s, y + 6 * s), (x - 46 * s, y + 4 * s)], fill=crin)
        tp.ellipse(x - 50 * s, y - 24 * s, x + 46 * s, y + 24 * s, fill=col, outline=TINTA, w=4)
        tp.poly([(x + 22 * s, y - 16 * s), (x + 58 * s, y - 60 * s), (x + 98 * s, y - 46 * s), (x + 94 * s, y - 32 * s), (x + 66 * s, y - 34 * s), (x + 46 * s, y + 8 * s)], fill=col, outline=TINTA, w=4)
        tp.line([(x + 22 * s, y - 20 * s), (x + 54 * s, y - 60 * s)], 9 * s, crin)
        tp.poly([(x + 54 * s, y - 60 * s), (x + 58 * s, y - 76 * s), (x + 68 * s, y - 58 * s)], fill=col, outline=TINTA, w=3)
        tp.circle(x + 74 * s, y - 46 * s, 3.4 * s, fill=TINTA)
        tp.rect(x - 22 * s, y - 24 * s, x + 14 * s, y + 6 * s, fill=WHITE, outline=TINTA, w=3, r=4)
        tp.text(x - 4 * s, y - 9 * s, num, "arialblack", 22 * s, AC)
    caballo(196 + 26 * math.sin(t * 1.1), 200, 0.95, (120, 74, 44), (60, 36, 22), "1", 0)
    caballo(262 + 34 * math.sin(t * 0.8 + 2), 252, 1.15, (222, 206, 176), (120, 90, 60), "7", 2)
    for j in range(6):
        u = (t * 0.6 + j / 6) % 1
        f = P.giro(176 - 146 * u, 112 + 60 * math.sin(j * 2.2) * 0.5 + 60 * u + 18 * math.sin(t * 5 + j), 1, 40 * math.sin(t * 4 + j))
        if u < 0.94:
            tp.poly([f(-20, -11), f(20, -11), f(20, 11), f(-20, 11)], fill=(128, 176, 104), outline=(60, 100, 50), w=3)
            tp.circle(*f(0, 0), 6, fill=(214, 236, 190))
""",size=62,sfx="boom",tit="Vendió el tango más famoso… y perdió la plata 🐎🎶",alts=("El estudiante que hizo La cumparsita","De marcha de carnaval a himno del tango"),
 desc="Gerardo Matos Rodríguez, estudiante de Montevideo, compuso La cumparsita como marcha para una comparsa. Vendió los derechos y contó que perdió la plata en las carreras de caballos. Después litigó durante años para recuperarlos.",q="¿Te la sabés en guitarra?",tags="#guitarra #tango #lacumparsita #uruguay #curiosidadesdeguitarra")

v(308,"Misión Imposible es argentina","lima","epica",
 "¡El tema de Misión Imposible lo escribió un argentino! Lalo Schifrin, de Buenos Aires. Va en cinco tiempos, y por eso te empuja para adelante. Además, el ritmo dice M, I, en código morse: dos rayas, dos puntos. ¡Largo, largo, corto, corto! ¿Te animás a marcarlo con la púa?",
 ["MISIÓN IMPOSIBLE","LA ESCRIBIÓ UN","ARGENTINO"],"Lalo","argentino","¡ARGENTINO!",
 [(None,111),("Ademas",117),("Largo",104)],[(None,"señala"),("argentino","susto"),("Lalo","explica"),("Ademas","explica"),("Largo","festeja"),("Te animas","señala")],
 [("Lalo","Ademas","LALO SCHIFRIN:","CINCO TIEMPOS"),("Ademas","Largo","M: DOS RAYAS","I: DOS PUNTOS"),("Largo","Te animas","LARGO, LARGO,","CORTO, CORTO")],
 ("Te animas","¿Te animás","a marcarlo?"),"izq","persiana","luces","""
    P.tit(tp, w, "M · I EN MORSE", AC)
    c = (t * 4.6) % 10
    act = 0 if c < 3 else 1 if c < 6 else 2 if c < 8 else 3
    for j, (x, a) in enumerate(((84, 52), (212, 52), (314, 17), (388, 17))):
        on = j == act
        col = AC if on else (62, 84, 66)
        e = 6 if on else 0
        tp.rect(x - a - e, 172 - 17 - e, x + a + e, 172 + 17 + e, fill=col, r=17 + e)
    tp.text(148, 112, "M", "arialblack", 40, WHITE if act < 2 else (120, 146, 122))
    tp.text(351, 112, "I", "arialblack", 40, WHITE if act > 1 else (120, 146, 122))
    for i in range(10):
        x = 66 + i * 39
        g = i in (0, 3, 6, 8)
        tp.circle(x, 232, 11 if g else 6, fill=AC if i == int(c) else ((150, 190, 130) if g else (62, 84, 66)))
    u = (t * 0.22) % 1
    pts = [(40 + i * 5, 312 + 17 * math.sin(i * 0.16)) for i in range(81)]
    k = int(80 * u)
    if k < 79:
        tp.line(pts[k:], 11, (206, 178, 130))
        tp.line(pts[k:], 4, (150, 120, 80))
    x, y = pts[k]
    for j in range(9):
        q = j * 2 * math.pi / 9 + t * 9
        r = 17 + 11 * math.sin(t * 31 + j * 2.1)
        tp.line([(x, y), (x + r * math.cos(q), y + r * math.sin(q))], 5, (255, 200, 70) if j % 2 else (255, 120, 40))
    tp.circle(x, y, 9, fill=(255, 250, 210))
""",size=60,sfx="boom",tit="Misión Imposible la escribió un argentino 💣🎸",alts=("El riff que habla en morse","Lalo Schifrin, de Buenos Aires"),
 desc="Lalo Schifrin, nacido en Buenos Aires, compuso el tema de Misión Imposible en compás de 5/4. El ritmo (largo, largo, corto, corto) coincide con las letras M e I en código morse.",q="¿Te animás a marcarlo con la púa?",tags="#guitarra #misionimposible #laloschifrin #argentina #curiosidadesdeguitarra")

v(309,"El nene que corrigió al maestro","pizarra","folk",
 "¡Un nene le dijo a un maestro de la guitarra que estaba desafinado! Eduardo Falú estaba tocando, y el chico lo corrigió. Falú se fijó, ¡y tenía razón! El nene tenía oído absoluto: sabía cada nota con solo escucharla. ¡Era Charly García! ¿Vos tenés buen oído?",
 ["UN NENE LE DIJO","AL MAESTRO:","ESTÁS DESAFINADO"],"Eduardo","desafinado","¡DESAFINADO!",
 [(None,93),("El nene",90),("Era Charly",103)],[(None,"señala"),("desafinado","susto"),("Eduardo","explica"),("El nene","explica"),("Era Charly","festeja"),("Vos","señala")],
 [("Eduardo","El nene","EDUARDO FALÚ","REVISÓ, Y ERA CIERTO"),("El nene","Era Charly","OÍDO ABSOLUTO:","SABE CADA NOTA"),("Era Charly","Vos","ESE NENE ERA","CHARLY GARCÍA")],
 ("Vos","¿Vos tenés","buen oído?"),"der","fundido","notas","""
    u = P.paso(t, TT, "x")
    ok = u > 0.9
    col = (130, 220, 120) if ok else (255, 120, 90)
    P.tit(tp, w, "¡AHORA SÍ!" if ok else "DESAFINADA", col)
    cx, cy, r = 236, 268, 128
    for i in range(21):
        q = math.radians(200 + i * 7)
        m = i % 5 == 0
        c = (130, 220, 120) if 9 <= i <= 11 else (250, 246, 232)
        tp.line([(cx + (r - (24 if m else 14)) * math.cos(q), cy + (r - (24 if m else 14)) * math.sin(q)), (cx + r * math.cos(q), cy + r * math.sin(q))], 7 if m else 4, c)
    a = 270 - 46 * (1 - u) + 1.6 * math.sin(t * 13) * (1 - u * 0.7)
    q = math.radians(a)
    tp.line([(cx, cy), (cx + 100 * math.cos(q), cy + 100 * math.sin(q))], 8, col)
    tp.circle(cx, cy, 14, fill=col, outline=(30, 44, 38), w=4)
    tp.text(cx, cy + 40, "LA" if ok else "LA -40", "arialblack", 30, WHITE)
    P.monigote(tp, 88, 354, 0.88, (70, 130, 220), pelo=(30, 22, 20), brazos=(20, 108 + 10 * math.sin(t * 8)), boca=0.5 + 0.4 * math.sin(t * 10) if not ok else 0.0, borde=(20, 28, 24))
    guitar(tp, 402, 296, 0.27, -8 + 2 * math.sin(t * 6), "criolla")
""",size=58,sfx="chime",tit="El nene que le dijo al maestro: estás desafinado 👂🎸",alts=("Tenía razón, y se llamaba Charly","El oído absoluto de un nene"),
 desc="Se cuenta que de chico Charly García le avisó a Eduardo Falú que su guitarra estaba desafinada. Falú revisó y tenía razón: el nene tenía oído absoluto, o sea que reconocía cada nota sin comparar con otra.",q="¿Vos tenés buen oído?",tags="#guitarra #charlygarcia #eduardofalu #oidoabsoluto #curiosidadesdeguitarra",tt={'x': 'razon'})
