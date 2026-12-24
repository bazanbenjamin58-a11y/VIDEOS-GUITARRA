v(250,"Bach caminó 400 kilómetros","turquesa","folk",
 "¡Caminó cuatrocientos kilómetros para escuchar a un músico! Bach tenía veinte años, y pidió cuatro semanas de permiso en el trabajo. Se fue a pie hasta Lübeck, para oír al organista Buxtehude. Le gustó tanto, que volvió… ¡tres meses tarde! ¿Por quién caminarías tanto vos?",
 ["CAMINÓ 400 KM","PARA ESCUCHAR","A UN MÚSICO"],"Bach","musico","¡A PIE!",
 [(None,85),("organista",108),("volvio",101)],[(None,"señala"),("musico","susto"),("Bach","explica"),("pie","explica"),("gusto","festeja"),("volvio","susto"),("Por quien","señala")],
 [("Bach","pie","BACH, 20 AÑOS:","4 SEMANAS DE PERMISO"),("pie","gusto","A PIE HASTA","LÜBECK"),("gusto","Por quien","VOLVIÓ","TRES MESES TARDE")],
 ("Por quien","¿Por quién","caminarías tanto?"),"der","barrido","hojas","""
    u = min(0.99, 0.893 * t / TT["x"]) if TT else (t * 0.19) % 1
    km = int(400 * min(1, u * 1.12))
    P.tit(tp, w, "%d KM" % km if km < 400 else "¡400 KM!", AC)
    tp.poly([(40, 300), (110, 236), (180, 276), (262, 220), (340, 270), (440, 232), (440, 300)], fill=(196, 226, 214))
    for i in range(6):
        x = 460 - ((i * 86 + t * 74) % 516)
        if 46 < x < 446:
            tp.line([(x, 306), (x, 268)], 8, (120, 78, 46))
            tp.circle(x, 246, 25, fill=((226, 130, 50), (214, 90, 50), (236, 170, 60))[i % 3])
            tp.circle(x - 12, 260, 17, fill=((214, 90, 50), (236, 170, 60), (226, 130, 50))[i % 3])
    tp.rect(36, 304, 452, 356, fill=(206, 178, 130), r=8)
    for i in range(9):
        x = 460 - ((i * 56 + t * 74) % 504)
        if 44 < x < 420:
            tp.line([(x, 332), (x + 22, 332)], 5, (170, 140, 96))
    if u > 0.8:
        z = min(1, (u - 0.8) * 9)
        x = 520 - 128 * z
        if x < 470:
            tp.rect(x - 34, 206, min(452, x + 34), 304, fill=(236, 220, 190), outline=TINTA, w=4)
            tp.poly([(x - 40, 206), (x, 140), (min(452, x + 40), 206)], fill=(170, 80, 56), outline=TINTA, w=4)
            tp.line([(x, 140), (x, 112)], 5, TINTA)
            tp.line([(x - 9, 122), (x + 9, 122)], 5, TINTA)
            tp.rect(x - 11, 260, x + 11, 304, fill=(90, 58, 36), r=10)
    b = 5 * abs(math.sin(t * 8))
    x, y = 190, 334 - b
    a = 26 * math.sin(t * 8)
    for d in (-1, 1):
        tp.line([(x, y - 44), (x + d * a * 0.7, y - 20), (x + d * a - 4, y + 2 + b * (d > 0))], 11, (60, 50, 70))
    tp.rect(x - 20, y - 98, x + 20, y - 38, fill=(150, 50, 56), outline=TINTA, w=4, r=11)
    tp.line([(x + 14, y - 84), (x + 34, y - 60 + a * 0.3)], 10, (150, 50, 56))
    tp.line([(x + 34, y - 104), (x + 36, y + 4)], 6, (120, 78, 46))
    tp.circle(x + 3, y - 118, 21, fill=(240, 196, 158), outline=TINTA, w=3)
    for c, d, r in ((-20, -124, 13), (-22, -106, 12), (-18, -92, 10), (-6, -136, 13), (8, -138, 11)):
        tp.circle(x + c, y + d, r, fill=(246, 244, 238), outline=(200, 196, 188), w=2)
    tp.circle(x + 13, y - 119, 2.8, fill=TINTA)
""",size=60,tit="Caminó 400 km para escuchar a un músico 🚶🎶",alts=("El viaje más loco de Bach","Pidió 4 semanas y volvió 3 meses tarde"),
 desc="En 1705, con 20 años, Johann Sebastian Bach caminó unos 400 km hasta Lübeck para escuchar al organista Dietrich Buxtehude. Tenía permiso por cuatro semanas y se quedó como tres meses más.",q="¿Por quién caminarías tanto vos?",tags="#bach #musicaclasica #musica #historiadelamusica #curiosidadesdeguitarra",tt={'x': 'Buxtehude'})

v(251,"La sinfonía de la renuncia","oro","vals",
 "¡Esta sinfonía termina con los músicos yéndose! El príncipe no los dejaba volver a casa con sus familias. Entonces Haydn escribió un final donde cada uno termina su parte, apaga la vela y se va. Quedaron dos violines solos. ¡El príncipe entendió la indirecta! ¿Se lo harías a tu jefe?",
 ["LOS MÚSICOS SE","VAN EN MEDIO DE","LA SINFONÍA"],"principe","yendose","¡SE VAN!",
 [(None,132),("Haydn",91),("indirecta",100)],[(None,"señala"),("yendose","susto"),("principe","explica"),("Haydn","explica"),("Quedaron","susto"),("indirecta","festeja"),("jefe","señala")],
 [("principe","Entonces","NO LOS DEJABAN","VOLVER A CASA"),("Entonces","Quedaron","APAGAN LA VELA","Y SE VAN"),("Quedaron","harias","QUEDAN DOS VIOLINES","Y SILENCIO")],
 ("harias","¿Se lo harías","a tu jefe?"),"izq","fundido","luces","""
    u = max(0, min(0.9, 0.54 * (t - TT["a"]) / (TT["q"] - TT["a"]))) if TT else (t * 0.27) % 1
    n = max(2, 6 - int(u * 7.5))
    P.tit(tp, w, "QUEDAN %d" % n if n > 2 else "ADIÓS, HAYDN" if False else "QUEDAN 2", COLOR)
    cols = ((190, 60, 60), (70, 110, 180), (80, 150, 90), (200, 140, 50), (140, 80, 160), (60, 150, 160))
    for j in range(6):
        x, y = 72 + (j % 3) * 146, 200 + (j // 3) * 140
        orden = (0, 1, 5, 4, 3, 2)[j]
        vive = orden < n
        if vive:
            r = 46 + 3 * math.sin(t * 9 + j)
            for q in range(4):
                tp.circle(x + 44, y - 70, r - q * 10, fill=P.lerp3((34, 29, 22), (150, 106, 44), q / 3))
            a = 8 * math.sin(t * 7 + j)
            P.monigote(tp, x, y, 0.84, cols[j], pelo=(236, 232, 224), brazos=(60, 74 + a))
            f = P.giro(x - 12, y - 64, 0.5, -58)
            for q, (b, r_) in enumerate(((14, 21), (-14, 16))):
                tp.circle(*f(0, b), r_ * 0.62, fill=(176, 96, 46), outline=(40, 22, 14), w=2)
            tp.line([f(0, -22), f(0, -62)], 4, (50, 30, 20))
            tp.line([(x - 34, y - 86 + a), (x + 18, y - 54 - a)], 3, (240, 230, 210))
        else:
            v_ = 1 - min(1, max(0, (u * 7.5 - (6 - orden)) * 1.6)) if orden >= 2 else 0
            if v_ > 0:
                tp.circle(x + 44, y - 96 - 20 * (1 - v_), 7 + 6 * (1 - v_), fill=P.lerp3((34, 29, 22), (150, 150, 156), v_))
        tp.rect(x + 36, y - 60, x + 52, y - 8, fill=(238, 230, 210) if vive else (110, 104, 92), r=3)
        tp.line([(x + 44, y - 60), (x + 44, y - 68)], 3, (40, 34, 26))
        tp.rect(x + 28, y - 10, x + 60, y, fill=(214, 170, 70), r=4)
        if vive:
            k = 1 + 0.18 * math.sin(t * 15 + j * 2)
            tp.ellipse(x + 44 - 6, y - 70 - 16 * k, x + 44 + 6, y - 64, fill=(255, 170, 50))
            tp.ellipse(x + 44 - 3, y - 70 - 7 * k, x + 44 + 3, y - 65, fill=(255, 244, 180))
""",size=58,tit="La sinfonía donde los músicos se van 🕯️🚪",alts=("La indirecta más elegante de la historia","Haydn y la sinfonía de los adioses"),
 desc="En 1772 los músicos del príncipe Esterházy llevaban meses sin ver a sus familias. Haydn escribió la sinfonía de Los Adioses: al final cada uno apaga su vela y se va, hasta que quedan dos violines. Al otro día los dejaron volver.",q="¿Se lo harías a tu jefe?",tags="#haydn #musicaclasica #violin #historiadelamusica #curiosidadesdeguitarra",tt={'a': 'Entonces', 'q': 'Quedaron'})

v(252,"Lo dieron vuelta para que viera los aplausos","rojo","epica",
 "¡Lo tuvieron que dar vuelta para que viera los aplausos! En el estreno de la Novena, Beethoven ya estaba sordo. La sala explotó, y él seguía mirando a la orquesta. Una cantante lo tomó del brazo, y lo giró hacia la gente. No los escuchaba… pero los vio. ¿Ya tocaste para público?",
 ["NO ESCUCHABA","LOS APLAUSOS","Y LO GIRARON"],"estreno","aplausos","¡SORDO!",
 [(None,91),("cantante",90),("Ya tocaste",103)],[(None,"señala"),("aplausos","susto"),("estreno","explica"),("cantante","explica"),("vio","festeja"),("Ya tocaste","señala")],
 [("estreno","cantante","BEETHOVEN DIRIGIÓ","SIN ESCUCHAR"),("cantante","No los","UNA CANTANTE","LO DIO VUELTA"),("No los","Ya tocaste","VIENA, 1824:","LA SALA DE PIE")],
 ("Ya tocaste","¿Ya tocaste","para público?"),"der","circulo","luces","""
    k = P.paso(t, TT, "x")
    P.tit(tp, w, "SILENCIO…" if k < 0.5 else "¡BRAVO!", (130, 110, 110) if k < 0.5 else AC)
    tp.poly([(190, 80), (310, 80), (372, 300), (128, 300)], fill=(255, 236, 190))
    tp.ellipse(130, 284, 370, 318, fill=(214, 170, 120), outline=TINTA, w=4)
    s = abs(1 - 2 * k)
    x, y = 250, 304
    for d in (-1, 1):
        tp.line([(x + d * 11 * s, y - 60), (x + d * 12 * s, y - 6)], 17, (36, 34, 46))
    tp.poly([(x - 36 * s - 3, y - 128), (x + 36 * s + 3, y - 128), (x + 44 * s + 3, y - 40), (x - 44 * s - 3, y - 40)], fill=(46, 48, 70), outline=TINTA, w=4)
    pelo = (150, 142, 138)
    for a, b, r in ((-26, -170, 17), (26, -170, 17), (-20, -188, 17), (20, -188, 17), (0, -194, 18), (-28, -152, 13), (28, -152, 13)):
        tp.circle(x + a * s, y + b, r, fill=pelo)
    if k < 0.5:
        tp.circle(x, y - 162, 27, fill=pelo)
        q = 26 * math.sin(t * 5)
        tp.line([(x + 34 * s, y - 116), (x + 78 * s, y - 138 + q)], 13, (46, 48, 70))
        tp.line([(x + 78 * s, y - 138 + q), (x + 104 * s, y - 164 + 1.6 * q)], 4, (90, 60, 36))
        tp.line([(x - 34 * s, y - 116), (x - 74 * s, y - 128 - q)], 13, (46, 48, 70))
    else:
        tp.ellipse(x - 23 * s, y - 188, x + 23 * s, y - 136, fill=(238, 194, 158), outline=TINTA, w=3)
        tp.poly([(x - 12 * s, y - 128), (x, y - 100), (x + 12 * s, y - 128)], fill=WHITE)
        for d in (-1, 1):
            tp.circle(x + d * 8 * s, y - 164, 3, fill=TINTA)
            tp.line([(x + d * 3 * s, y - 173), (x + d * 13 * s, y - 175)], 4, (120, 112, 108))
            tp.line([(x + d * 34 * s, y - 116), (x + d * 54 * s, y - 76)], 13, (46, 48, 70))
        tp.arc(x, y - 156, 9 * s + 1, 20, 160, 4, (140, 50, 50))
    for i in range(8):
        a = 66 + i * 50
        b = 344 + (5 if i % 2 else 0) - 6 * abs(math.sin(t * 8 + i))
        g = 9 * abs(math.sin(t * 11 + i * 1.3))
        for d in (-1, 1):
            f = P.giro(a + d * (5 + g), b, 1, d * 12)
            tp.poly([f(-8, 14), f(-9, -10), f(-5, -24), f(5, -24), f(9, -10), f(8, 14)], fill=((240, 196, 158), (150, 100, 70), (214, 160, 120))[i % 3], outline=TINTA, w=3)
        if g < 3:
            for q in (-50, 0, 50):
                f = P.giro(a, b - 26, 1, q)
                tp.line([f(0, -4), f(0, -13)], 4, AC)
""",size=60,tit="Lo dieron vuelta para que viera los aplausos 😭👏",alts=("La noche más emocionante de Beethoven","Dirigió la Novena sin escuchar nada"),
 desc="El 7 de mayo de 1824, en el estreno de la Novena Sinfonía en Viena, Beethoven ya no oía. Fue la contralto Caroline Unger quien lo giró hacia el público para que viera la ovación.",q="¿Ya tocaste para público?",tags="#beethoven #novenasinfonia #musicaclasica #historiadelamusica #curiosidadesdeguitarra",tt={'x': 'lo giro'})

v(253,"El concierto que termina en 2640","cian","lofi",
 "¡Este concierto termina en el año dos mil seiscientos cuarenta! En una iglesia de Alemania, un órgano toca una obra de John Cage que se llama Lo Más Lento Posible. Cada acorde dura meses, o años. El próximo cambio es en octubre de dos mil veintisiete. ¿Irías a escucharlo?",
 ["ESTE CONCIERTO","TERMINA EN EL","AÑO 2640"],"iglesia","cuarenta","¡AÑO 2640!",
 [(None,108),("acorde",113),("octubre",132)],[(None,"señala"),("cuarenta","susto"),("iglesia","explica"),("acorde","explica"),("octubre","festeja"),("Irias","señala")],
 [("iglesia","acorde","JOHN CAGE:","LO MÁS LENTO POSIBLE"),("acorde","octubre","UN ACORDE","DURA AÑOS"),("octubre","Irias","PRÓXIMO CAMBIO:","OCTUBRE DE 2027")],
 ("Irias","¿Irías a","escucharlo?"),"izq","barrido","luces","""
    P.tit(tp, w, "LO MÁS LENTO POSIBLE", COLOR)
    xs = [92 + i * 37 for i in range(9)]
    for i, x in enumerate(xs):
        h_ = 134 - 19 * abs(i - 4)
        on = i in (1, 4, 6)
        c = (255, 214, 110) if on else (150, 164, 186)
        tp.rect(x - 14, 246 - h_, x + 14, 246, fill=c, outline=WHITE, w=3, r=5)
        tp.poly([(x - 14, 246), (x + 14, 246), (x + 5, 272), (x - 5, 272)], fill=c, outline=WHITE, w=3)
        tp.rect(x - 9, 224, x + 9, 233, fill=(24, 26, 38))
        if on:
            for q in range(2):
                u = (t * 0.7 + q / 2 + i * 0.1) % 1
                tp.arc(x, 238 - h_, 10 + 20 * u, 205, 335, 5 * (1 - u) + 1, (255, 214, 110))
    tp.rect(66, 270, 414, 286, fill=(120, 80, 48), outline=WHITE, w=3, r=4)
    tp.rect(60, 312, 420, 330, fill=(52, 60, 84), outline=WHITE, w=3, r=9)
    tp.rect(60, 312, 60 + 360 * 0.04 + 4, 330, fill=COLOR, r=9)
    x = 60 + 360 * 0.04
    b = 4 * abs(math.sin(t * 4))
    tp.poly([(x - 8, 298 - b), (x + 8, 298 - b), (x, 310 - b)], fill=COLOR)
    tp.text(72, 350, "2001", "arialblack", 21, WHITE)
    tp.text(146, 350, "HOY", "arialblack", 21, COLOR)
    tp.text(410, 350, "2640", "arialblack", 21, WHITE)
""",size=60,tit="Este concierto termina en el año 2640 ⏳🎹",alts=("La obra más lenta del mundo","Un acorde que dura años"),
 desc="En Halberstadt, Alemania, un órgano toca ORGAN2/ASLSP (As Slow as Possible), de John Cage, desde 2001. Está pensado para durar 639 años. El próximo cambio de acorde es el 5 de octubre de 2027.",q="¿Irías a escucharlo?",tags="#johncage #organo #musica #sabiasque #curiosidadesdeguitarra")

v(254,"Cantar el Feliz Cumpleaños costaba plata","violeta","pop",
 "¡Cantar el Feliz Cumpleaños costaba plata! Durante décadas, si aparecía en una película, había que pagar. Juntaba unos dos millones de dólares por año. Hasta que un juez dijo basta, y en dos mil dieciséis quedó libre para todos. ¿Ya lo sacaste en la guitarra?",
 ["CANTAR EL","FELIZ CUMPLEAÑOS","COSTABA PLATA"],"Durante","plata","¡A PAGAR!",
 [(None,128),("pelicula",104),("juez",107)],[(None,"señala"),("plata","susto"),("Durante","explica"),("Juntaba","susto"),("libre","festeja"),("sacaste","señala")],
 [("Durante","Juntaba","EN UNA PELÍCULA,","HABÍA QUE PAGAR"),("Juntaba","juez","2 MILLONES","POR AÑO"),("juez","sacaste","DESDE 2016","ES DE TODOS")],
 ("sacaste","¿Ya lo sacaste","en la guitarra?"),"der","persiana","notas","""
    k = P.paso(t, TT, "x")
    P.tit(tp, w, "¡QUE LOS CUMPLAS!", COLOR)
    tp.ellipse(56, 330, 336, 360, fill=(210, 214, 230), outline=WHITE, w=3)
    tp.rect(84, 254, 308, 344, fill=(255, 176, 200), outline=WHITE, w=4, r=8)
    tp.rect(116, 184, 276, 256, fill=(190, 226, 255), outline=WHITE, w=4, r=8)
    for i in range(8):
        a = 98 + i * 28
        tp.circle(a, 262, 15, fill=(255, 250, 244))
        if i < 6:
            tp.circle(a + 28, 192, 13, fill=(255, 250, 244))
    for i, c in enumerate(((255, 110, 110), (255, 210, 90), (120, 220, 140), (130, 170, 255))):
        x = 142 + i * 36
        tp.rect(x - 6, 136, x + 6, 184, fill=c)
        z = 1 + 0.2 * math.sin(t * 13 + i * 2)
        tp.ellipse(x - 8, 128 - 24 * z, x + 8, 134, fill=(255, 170, 50))
        tp.ellipse(x - 4, 130 - 12 * z, x + 4, 133, fill=(255, 246, 180))
    s = abs(1 - 2 * k)
    f = P.giro(384, 212, 1, 8 + 5 * math.sin(t * 3))
    c = (255, 90, 90) if k < 0.5 else (110, 220, 130)
    tp.poly([f(0, -92 * s - 4), f(62, -52 * s), f(62, 82 * s), f(-62, 82 * s), f(-62, -52 * s)], fill=c, outline=WHITE, w=5)
    tp.circle(*f(0, -62 * s), 8 * s + 1, fill=(32, 20, 52))
    if s > 0.3:
        tp.text(*f(0, 16 * s), "$ $ $" if k < 0.5 else "GRATIS", "arialblack", (40 if k < 0.5 else 27) * s, WHITE if k < 0.5 else (24, 60, 34))
""",size=60,tit="Cantar el Feliz Cumpleaños costaba plata 🎂💸",alts=("La canción más cara de la fiesta","El juicio por el Feliz Cumpleaños"),
 desc="La editorial que decía ser dueña de Happy Birthday to You cobraba unos 2 millones de dólares por año en licencias. Un juez dijo que no le correspondía, y en 2016 pasó a dominio público.",q="¿Ya lo sacaste en la guitarra?",tags="#felizcumpleaños #guitarra #derechosdeautor #sabiasque #curiosidadesdeguitarra",tt={'x': 'un juez'})

v(255,"El mundial de guitarra sin guitarra","lima","rock",
 "¡Hay un mundial de guitarra sin guitarra! Es en Finlandia, desde mil novecientos noventa y seis. Tocan en el aire, y un jurado les pone puntaje. ¿El premio? ¡Una guitarra de verdad! Dicen que el que toca en el aire no puede agarrar un arma. ¿Te anotás?",
 ["HAY UN MUNDIAL","DE GUITARRA","SIN GUITARRA"],"Finlandia","sin guitarra","¡EN EL AIRE!",
 [(None,103),("Finlandia",101),("premio",128)],[(None,"señala"),("sin guitarra","susto"),("Finlandia","explica"),("jurado","explica"),("premio","festeja"),("anotas","señala")],
 [("Finlandia","premio","FINLANDIA,","DESDE 1996"),("premio","Dicen","EL PREMIO: UNA","GUITARRA DE VERDAD"),("Dicen","anotas","EL LEMA","ES LA PAZ")],
 ("anotas","¿Te","anotás?"),"izq","circulo","luces","""
    P.tit(tp, w, "AIR GUITAR", COLOR)
    b = 8 * abs(math.sin(t * 6))
    x, y = 166, 350 - b
    P.rayos(tp, x, 226, 128, 146, 14, (90, 130, 60), t, 6)
    q = 22 * math.sin(t * 12)
    pi, ro, pa, bo = (236, 188, 150), (230, 60, 70), (50, 70, 130), (20, 22, 26)
    for d, a in ((-1, 30), (1, 34)):
        tp.line([(x, y - 74), (x + d * a, y - 38), (x + d * a * 1.3, y)], 21, WHITE)
        tp.line([(x, y - 74), (x + d * a, y - 38), (x + d * a * 1.3, y)], 15, pa)
    tp.rect(x - 26, y - 146, x + 26, y - 66, fill=ro, outline=WHITE, w=4, r=13)
    for i in range(16):
        a0 = i * 22.5
        tp.arc(x + 4, y - 88, 34, a0, a0 + 12, 4, COLOR)
        tp.arc(x + 36, y - 108, 24, a0, a0 + 14, 4, COLOR)
    f = P.giro(x + 50, y - 118, 1, 62)
    for i in range(7):
        for d in (-7, 7):
            tp.line([f(d, -8 - i * 17), f(d, -17 - i * 17)], 4, COLOR)
    tp.line([(x - 22, y - 132), (x - 44, y - 104), (x + 2 + q * 0.2, y - 86 + q)], 14, pi)
    tp.circle(x + 2 + q * 0.2, y - 86 + q, 9, fill=pi)
    tp.line([(x + 22, y - 132), (x + 62, y - 122), (x + 112 + 8 * math.sin(t * 4), y - 162)], 14, pi)
    tp.circle(x + 112 + 8 * math.sin(t * 4), y - 162, 9, fill=pi)
    h_ = 7 * math.sin(t * 6)
    for i in range(7):
        tp.line([(x - 20 + i * 6, y - 186), (x - 40 + i * 7 - h_ * 2, y - 152 + (i % 2) * 8)], 9, (120, 70, 30))
    tp.circle(x + h_, y - 172, 25, fill=pi, outline=WHITE, w=3)
    tp.poly([(x + h_ + 26 * math.cos(a), y - 176 + 25 * math.sin(a)) for a in [math.pi + i * math.pi / 12 for i in range(13)]], fill=(120, 70, 30))
    tp.line([(x + h_ - 13, y - 170), (x + h_ - 5, y - 170)], 4, bo)
    tp.line([(x + h_ + 5, y - 170), (x + h_ + 13, y - 170)], 4, bo)
    tp.ellipse(x + h_ - 7, y - 163, x + h_ + 7, y - 152, fill=(120, 24, 34))
    u = (t * 0.5) % 1.5
    for i, s in enumerate(("5.9", "6.0", "5.8")):
        z = smooth(min(1, max(0, (u - 0.12 - i * 0.16) * 6)))
        if z > 0.05:
            a = 392
            c = 128 + i * 84
            tp.line([(a, c), (a, c + 38 * z)], 8, (190, 150, 90))
            tp.rect(a - 46 * z, c - 31 * z, a + 46 * z, c + 31 * z, fill=WHITE, outline=COLOR, w=5, r=8)
            tp.text(a, c, s, "arialblack", 34 * z + 1, (30, 40, 34))
""",size=62,tit="Hay un mundial de guitarra… sin guitarra 🤘😂",alts=("El campeonato mundial de air guitar","Tocan en el aire y ganan una guitarra de verdad"),
 desc="El Air Guitar World Championships se hace en Oulu, Finlandia, desde 1996. El ganador se lleva una guitarra de verdad, y el lema es la paz: con una guitarra de aire en las manos no se puede sostener un arma.",q="¿Te anotás?",tags="#airguitar #guitarra #finlandia #rock #curiosidadesdeguitarra")

v(256,"La guitarra del tamaño de una célula","cian","lofi",
 "¡Esta guitarra mide lo mismo que una célula! La hicieron en la universidad de Cornell, en mil novecientos noventa y siete, tallada en silicio. Tiene seis cuerdas, y cada una es de unos cien átomos de ancho. En el grosor de un pelo entran varias. ¿Cómo harías para afinarla?",
 ["UNA GUITARRA","DEL TAMAÑO DE","UNA CÉLULA"],"hicieron","celula","¡MICROSCÓPICA!",
 [(None,111),("cuerdas",88),("pelo",99)],[(None,"señala"),("celula","susto"),("hicieron","explica"),("cuerdas","explica"),("pelo","festeja"),("afinarla","señala")],
 [("hicieron","cuerdas","CORNELL, 1997:","TALLADA EN SILICIO"),("cuerdas","pelo","CADA CUERDA:","100 ÁTOMOS"),("pelo","afinarla","ENTRAN VARIAS","EN UN PELO")],
 ("afinarla","¿Cómo harías","para afinarla?"),"der","circulo","luces","""
    k = P.ida_vuelta(t, 0.8, 1.0)
    P.tit(tp, w, "ZOOM x%d" % (10 ** int(1 + 3.99 * k)), COLOR)
    x, y, r = 240, 216, 128
    tp.circle(x, y, r, fill=(196, 232, 240), outline=WHITE, w=9)
    for i in range(9):
        a = i * 2.4 + 0.12 * t
        d = (22 + i * 11) * (1 + 0.9 * k)
        px, py = x + d * math.cos(a), y + d * math.sin(a)
        q = 9 + 17 * k
        if math.hypot(px - x, py - y) + q < r - 6:
            tp.circle(px, py, q, fill=(240, 170, 190), outline=(214, 110, 140), w=3)
            tp.circle(px, py, q * 0.36, fill=(190, 70, 110))
    guitar(tp, x - 6, y + 10 + 24 * k, 0.03 + 0.31 * k, 14, "acustica")
    tp.circle(x, y, r, outline=WHITE, w=9)
    tp.line([(x - r - 26, y), (x - r - 4, y)], 5, COLOR)
    tp.line([(x + r + 4, y), (x + r + 26, y)], 5, COLOR)
    tp.line([(168, 352), (312, 352)], 5, WHITE)
    for a in (168, 312):
        tp.line([(a, 343), (a, 361)], 5, WHITE)
    tp.text(394, 334, "10 micrones", "arialblack", 19, WHITE)
""",size=60,tit="La guitarra del tamaño de una célula 🔬🎸",alts=("La guitarra más chica que podés imaginar","Seis cuerdas de cien átomos"),
 desc="En 1997, científicos de Cornell tallaron en silicio una guitarra de 10 micrones de largo, como una célula. Sus seis cuerdas tienen unos 50 nanómetros de ancho: cerca de cien átomos.",q="¿Cómo harías para afinarla?",tags="#guitarra #ciencia #nanotecnologia #sabiasque #curiosidadesdeguitarra")

v(257,"La guitarra con trastes de Lego","azul","pop",
 "¡Esta guitarra tiene trastes de Lego! Un guitarrista turco quería tocar notas que no entran en un mástil común. Entonces su hijo, de diez años, le armó uno con ladrillitos, y ahí los trastes se cambian de lugar. ¡Ganaron un premio internacional! ¿Vos con qué armarías la tuya?",
 ["TRASTES DE","LEGO EN UNA","GUITARRA"],"turco","Lego","¡DE LEGO!",
 [(None,99),("hijo",96),("premio",128)],[(None,"señala"),("Lego","festeja"),("turco","explica"),("hijo","explica"),("premio","festeja"),("armarias","señala")],
 [("turco","hijo","BUSCABA NOTAS","ENTRE LAS NOTAS"),("hijo","premio","SU HIJO DE 10 AÑOS","TUVO LA IDEA"),("premio","armarias","PREMIO GUTHMAN","2021")],
 ("armarias","¿Con qué","armarías la tuya?"),"izq","barrido","luces","""
    P.tit(tp, w, "TRASTES QUE SE MUEVEN", AC)
    tp.rect(24, 96, 456, 326, fill=(60, 64, 76), outline=TINTA, w=5, r=8)
    for i in range(12):
        for j in range(6):
            tp.circle(46 + i * 35.4, 116 + j * 38, 8, fill=(80, 85, 100))
    cols = ((226, 50, 46), (250, 200, 40), (40, 130, 220), (60, 170, 80), (240, 130, 40), (240, 240, 244))
    for i in range(5):
        for j in range(6):
            f = (t * 0.5 + i * 0.23 + j * 0.11) % 1
            mv = 35.4 * (smooth(min(1, f * 5)) if f < 0.5 else 1 - smooth(min(1, (f - 0.5) * 5)))
            mv = mv if (i + j) % 3 == 0 else 0
            x, y = 64 + i * 82 + mv, 97 + j * 38
            c = cols[(i * 2 + j) % 6]
            tp.rect(x, y, x + 25, y + 37, fill=c, outline=(24, 26, 34), w=3, r=4)
            tp.circle(x + 12.5, y + 18.5, 8, fill=tuple(min(255, int(v * 1.12 + 14)) for v in c), outline=(24, 26, 34), w=2)
    s = int(t * 2.4) % 6
    u = (t * 2.4) % 1
    for j in range(6):
        P.vibra(tp, 26, 454, 116 + j * 38, 7 * math.exp(-u * 2.4) if j == s else 0, t, 2.2 + j * 0.6, (235, 236, 240))
    tp.text(240, 348, "FA - FA Y MEDIO - FA#" if False else "¡NOTAS NUEVAS!", "arialblack", 26, TINTA)
""",size=60,tit="Una guitarra con trastes de Lego 🧱🎸",alts=("El invento de un nene de 10 años","Trastes que se cambian de lugar"),
 desc="Atlas, de 10 años, y su papá, el guitarrista turco Tolgahan Çoğulu, armaron un diapasón con piezas de Lego para mover los trastes y tocar microtonos. Ganaron el premio del público en la competencia Guthman 2021.",q="¿Vos con qué armarías la tuya?",tags="#guitarra #lego #microtonal #inventos #curiosidadesdeguitarra")

v(258,"Las vacas que dan más leche con música","verde","bossa",
 "¡Las vacas dan más leche con música lenta! Lo midieron en la universidad de Leicester, en Inglaterra. Con temas tranquilos, daban hasta un tres por ciento más. Con temas rápidos, nada. La idea es que la música suave las relaja. ¿Qué tema les tocarías vos?",
 ["LAS VACAS DAN","MÁS LECHE CON","MÚSICA LENTA"],"midieron","lenta","¡MÁS LECHE!",
 [(None,110),("universidad",111),("relaja",121)],[(None,"señala"),("lenta","festeja"),("midieron","explica"),("tranquilos","explica"),("nada","susto"),("relaja","festeja"),("tocarias","señala")],
 [("midieron","rapidos","CON TEMAS LENTOS:","HASTA +3 %"),("rapidos","idea","CON TEMAS RÁPIDOS:","NADA"),("idea","tocarias","RELAJADA","DA MÁS LECHE")],
 ("tocarias","¿Qué tema les","tocarías vos?"),"der","fundido","hojas","""
    r = P.paso(t, TT, "r", "s") > 0.5
    P.tit(tp, w, "+0 % DE LECHE" if r else "+3 % DE LECHE", ROJO if r else AC)
    tp.poly([(22, 362), (22, 316), (140, 300), (300, 306), (458, 296), (458, 362)], fill=(150, 206, 110))
    b = 3 * math.sin(t * 2.2)
    bl, ne, ro = (250, 248, 242), (40, 36, 40), (244, 170, 170)
    for x in (112, 142, 226, 254):
        tp.rect(x, 250, x + 19, 326, fill=bl, outline=TINTA, w=4, r=5)
        tp.rect(x, 314, x + 19, 328, fill=ne, r=4)
    tp.line([(92, 184), (72, 210), (74 + 9 * math.sin(t * 3), 256)], 7, TINTA)
    tp.circle(74 + 9 * math.sin(t * 3), 260, 9, fill=ne)
    tp.ellipse(178, 246, 226, 288, fill=ro, outline=TINTA, w=4)
    tp.rect(90, 156 + b * 0.4, 288, 270, fill=bl, outline=TINTA, w=5, r=46)
    for a, c, r1, r2 in ((136, 192, 28, 22), (206, 232, 32, 20), (244, 182, 20, 16)):
        tp.ellipse(a - r1, c - r2, a + r1, c + r2, fill=ne)
    hx, hy = 312, 158 + b
    tp.poly([(262, 176), (290, 134 + b), (330, 172 + b), (288, 236)], fill=bl)
    for d in (-1, 1):
        f = P.giro(hx + d * 34, hy - 16, 1, d * (24 + 4 * math.sin(t * 5)))
        tp.ellipse(f(0, 0)[0] - 19 + d * 9, f(0, 0)[1] - 9, f(0, 0)[0] + 19 + d * 9, f(0, 0)[1] + 11, fill=ne, outline=TINTA, w=3)
        tp.line([(hx + d * 15, hy - 36), (hx + d * 22, hy - 56)], 8, (226, 206, 150))
    tp.ellipse(hx - 34, hy - 42, hx + 34, hy + 42, fill=bl, outline=TINTA, w=5)
    tp.ellipse(hx - 30, hy + 10, hx + 30, hy + 50, fill=ro, outline=TINTA, w=4)
    for d in (-1, 1):
        tp.circle(hx + d * 10, hy + 28, 4, fill=(170, 80, 90))
        tp.arc(hx + d * 14, hy - 8, 7, 200, 340, 4, TINTA)
        tp.rect(hx + d * 38 - 9, hy - 20, hx + d * 38 + 9, hy + 14, fill=(226, 60, 70), outline=TINTA, w=3, r=8)
    tp.arc(hx, hy - 12, 42, 196, 344, 8, (226, 60, 70))
    P.notas(tp, t * (3 if r else 1), 384, 444, 200, 92, 2, ROJO if r else AC, 0.8)
    n = 0.25 if r else (t * 0.3) % 1
    tp.poly([(366, 256), (448, 256), (438, 340), (376, 340)], fill=(196, 206, 216), outline=TINTA, w=5)
    y = 334 - 66 * n
    e = (y - 256) / 84 * 10
    tp.poly([(369 + e, y), (445 - e, y), (436, 336), (378, 336)], fill=(255, 255, 252))
    tp.arc(407, 256, 40, 180, 360, 5, TINTA)
    tp.text(407, 306, "+0%" if r else "+3%", "arialblack", 24, ROJO if r else AC)
""",size=60,tit="Las vacas dan más leche con música lenta 🐄🎶",alts=("El experimento de las vacas y la música","¿Qué le tocarías a una vaca?"),
 desc="En 2001, psicólogos de la Universidad de Leicester midieron que las vacas daban hasta un 3 % más de leche con música lenta que con música rápida. Es un estudio puntual, pero quedó en la historia.",q="¿Qué tema les tocarías vos?",tags="#guitarra #musica #vacas #ciencia #curiosidadesdeguitarra",tt={'r': 'Con temas rapidos', 's': 'La idea'})

v(259,"A los perros les gusta el reggae","naranja","reggae",
 "¡A los perros les gusta el reggae! En la universidad de Glasgow les pusieron distintos estilos a los perros de un refugio, y les midieron el corazón. Con reggae y rock suave se relajaban más que con los otros. Probalo con el tuyo: tocale lento y suave. ¿Qué hace tu perro cuando tocás?",
 ["A LOS PERROS","LES GUSTA","EL REGGAE"],"Glasgow","reggae","¡REGGAE!",
 [(None,92),("Glasgow",111),("Probalo",120)],[(None,"señala"),("reggae","festeja"),("Glasgow","explica"),("corazon","explica"),("relajaban","festeja"),("Probalo","explica"),("Que hace","señala")],
 [("Glasgow","relajaban","LES MIDIERON","EL CORAZÓN"),("relajaban","Probalo","REGGAE Y","ROCK SUAVE"),("Probalo","Que hace","TOCALE LENTO","Y SUAVE")],
 ("Que hace","¿Qué hace tu perro","cuando tocás?"),"izq","persiana","hojas","""
    P.tit(tp, w, "MODO RELAX", AC)
    for i, c in enumerate(((226, 60, 50), (250, 200, 50), (60, 160, 80))):
        tp.rect(24, 88 + i * 13, 456, 101 + i * 13, fill=c)
    b = 4 * math.sin(t * 3.1)
    pe, os_, cl = (206, 140, 76), (150, 92, 46), (250, 232, 206)
    q = 24 * math.sin(t * 9)
    tp.line([(104, 298), (72, 268), (58 + q, 234)], 17, TINTA)
    tp.line([(104, 298), (72, 268), (58 + q, 234)], 10, pe)
    tp.ellipse(88, 214, 236, 350, fill=pe, outline=TINTA, w=5)
    tp.ellipse(134, 246, 206, 346, fill=cl)
    for x in (128, 184):
        tp.rect(x, 316, x + 42, 354, fill=pe, outline=TINTA, w=4, r=14)
    hx, hy = 164 + b, 194
    tp.ellipse(hx - 56, hy - 54, hx + 56, hy + 48, fill=pe, outline=TINTA, w=5)
    for d in (-1, 1):
        f = P.giro(hx + d * 46, hy - 34, 1, -d * (18 + 5 * math.sin(t * 3)))
        tp.poly([f(-14, -10), f(14, -10), f(20, 40), f(0, 62), f(-20, 40)], fill=os_, outline=TINTA, w=4)
        tp.arc(hx + d * 20, hy - 8, 10, 195, 345, 5, TINTA)
        tp.rect(hx + d * 60 - 11, hy - 26, hx + d * 60 + 11, hy + 16, fill=(60, 160, 80), outline=TINTA, w=3, r=9)
    tp.arc(hx, hy - 20, 63, 190, 350, 9, (60, 160, 80))
    tp.ellipse(hx - 26, hy + 2, hx + 26, hy + 42, fill=cl)
    tp.ellipse(hx - 12, hy + 2, hx + 12, hy + 18, fill=TINTA)
    tp.arc(hx, hy + 20, 11, 20, 160, 4, TINTA)
    tp.poly([(hx - 7, hy + 30), (hx + 7, hy + 30), (hx + 6, hy + 46), (hx, hy + 51), (hx - 6, hy + 46)], fill=(240, 110, 120))
    tp.rect(268, 156, 452, 262, fill=(24, 32, 38), outline=TINTA, w=4, r=10)
    pts = []
    for i in range(60):
        a = i / 59
        v_ = (a * 2.2 - t * 0.55) % 1
        y = 212
        if 0.44 < v_ < 0.5:
            y -= 620 * (v_ - 0.44)
        elif 0.5 <= v_ < 0.56:
            y -= 37 - 860 * (v_ - 0.5)
        elif 0.56 <= v_ < 0.6:
            y += 14 - 350 * (v_ - 0.56)
        pts.append((276 + 168 * a, y))
    tp.line(pts, 5, (120, 240, 140))
    P.corazon(tp, 290, 306, 21 + 4 * max(0, math.sin(t * 3.4)), (226, 60, 70))
    tp.text(388, 306, "TRANQUI", "arialblack", 25, TINTA)
    P.notas(tp, t, 36, 84, 210, 128, 2, AC, 0.7)
""",size=60,tit="A los perros les gusta el reggae 🐶🎶",alts=("La música que relaja a tu perro","El estudio de los perros y el reggae"),
 desc="La Universidad de Glasgow y la protectora escocesa SPCA midieron en 2017 cómo reaccionan los perros de un refugio a distintos estilos: con reggae y soft rock mostraron más signos de relajación.",q="¿Qué hace tu perro cuando tocás?",tags="#perros #guitarra #reggae #mascotas #curiosidadesdeguitarra")

v(260,"El agujero negro que toca un Si bemol","violeta","epica",
 "¡Un agujero negro está tocando un Si bemol! Está en el cúmulo de Perseo, y la NASA descubrió sus ondas en el gas que lo rodea. Pero es tan grave, que suena cincuenta y siete octavas por debajo del Do central. Ningún oído lo podría escuchar. ¿Cuál es la nota más grave que tocás vos?",
 ["UN AGUJERO","NEGRO TOCA UN","SI BEMOL"],"Perseo","bemol","¡SI BEMOL!",
 [(None,113),("NASA",78),("oido",125)],[(None,"señala"),("bemol","susto"),("Perseo","explica"),("NASA","explica"),("octavas","festeja"),("Cual es","señala")],
 [("Perseo","grave","CÚMULO DE PERSEO:","ONDAS EN EL GAS"),("grave","Ningun","57 OCTAVAS","MÁS GRAVE"),("Ningun","Cual es","NADIE LO PUEDE","ESCUCHAR")],
 ("Cual es","¿Cuál es tu nota","más grave?"),"der","circulo","luces","""
    P.tit(tp, w, "SI BEMOL", COLOR)
    rnd = random.Random(7)
    for i in range(46):
        a, b = rnd.uniform(26, 454), rnd.uniform(84, 358)
        s = 1.6 + 1.4 * abs(math.sin(t * 2 + i))
        tp.circle(a, b, s, fill=(230, 220, 255))
    x, y = 214, 220
    for j in range(5):
        u = (t * 0.32 + j / 5) % 1
        r = 60 + 122 * u
        tp.ellipse(x - r, y - r * 0.68, x + r, y + r * 0.68, outline=P.lerp3((190, 120, 255), (34, 22, 54), u), w=5)
    for j in range(22):
        a = j * 0.2856 + t * 1.5
        c = P.lerp3((255, 120, 60), (255, 230, 150), 0.5 + 0.5 * math.sin(a * 2))
        px, py = x + 104 * math.cos(a), y + 30 * math.sin(a)
        if math.sin(a) < 0:
            tp.line([(px, py), (x + 104 * math.cos(a + 0.3), y + 30 * math.sin(a + 0.3))], 15, c)
    tp.circle(x, y, 62, fill=(255, 170, 90))
    tp.circle(x, y, 55, fill=(6, 4, 12))
    for j in range(22):
        a = j * 0.2856 + t * 1.5
        c = P.lerp3((255, 120, 60), (255, 230, 150), 0.5 + 0.5 * math.sin(a * 2))
        if math.sin(a) >= 0:
            tp.line([(x + 104 * math.cos(a), y + 30 * math.sin(a)), (x + 104 * math.cos(a + 0.3), y + 30 * math.sin(a + 0.3))], 15, c)
    z = 1 + 0.06 * math.sin(t * 6)
    tp.circle(404, 146, 39 * z, fill=(60, 34, 96), outline=COLOR, w=5)
    tp.text(396, 146, "SI", "arialblack", 31 * z, WHITE)
    tp.line([(422, 128), (422, 158)], 4, COLOR)
    tp.arc(427, 151, 6, -90, 120, 4, COLOR)
    tp.rect(64, 320, 416, 358, fill=(34, 22, 54), r=8)
    tp.text(240, 339, "57 OCTAVAS ABAJO", "arialblack", 29, (255, 225, 120))
""",size=60,sfx="boom",tit="Un agujero negro está tocando un Si bemol 🕳️🎵",alts=("La nota más grave del universo","57 octavas por debajo del Do central"),
 desc="En 2003, el telescopio Chandra de la NASA encontró ondas de presión alrededor del agujero negro del cúmulo de Perseo. Equivalen a un Si bemol, 57 octavas por debajo del Do central.",q="¿Cuál es la nota más grave que tocás vos?",tags="#agujeronegro #nasa #musica #sabiasque #curiosidadesdeguitarra")

v(261,"Inventó el karaoke y nunca lo patentó","rojo","pop",
 "¡Inventó el karaoke, y nunca lo patentó! Daisuke Inoue era un músico japonés que acompañaba a los que cantaban en los bares. Un día no pudo ir, y dejó la música grabada. Karaoke quiere decir orquesta vacía. ¡Y después lo copió todo el planeta! ¿Qué tema cantás siempre?",
 ["INVENTÓ EL","KARAOKE Y NO","LO PATENTÓ"],"Daisuke","patento","¡NO LO PATENTÓ!",
 [(None,119),("bares",102),("planeta",128)],[(None,"señala"),("patento","susto"),("Daisuke","explica"),("grabada","explica"),("vacia","festeja"),("planeta","festeja"),("cantas","señala")],
 [("Daisuke","quiere","UN DÍA NO PUDO IR","Y DEJÓ LA CINTA"),("quiere","planeta","KARAOKE: ORQUESTA","VACÍA"),("planeta","cantas","LO COPIÓ","TODO EL PLANETA")],
 ("cantas","¿Qué tema","cantás siempre?"),"izq","persiana","luces","""
    P.tit(tp, w, "ORQUESTA VACÍA", AC, m=39)
    tp.rect(56, 88, 446, 262, fill=(30, 26, 60), outline=TINTA, w=7, r=12)
    for i in range(7):
        a = 90 + i * 54
        h_ = 26 + 40 * abs(math.sin(t * 3 + i * 1.1))
        tp.rect(a - 15, 166 - h_, a + 15, 166, fill=((255, 100, 120), (255, 190, 80), (120, 210, 255))[i % 3], r=4)
    u = (t * 0.5) % 1
    s = "LA LA LA LA"
    tp.text(251, 212, s, "arialblack", 42, (236, 232, 250))
    x0, x1 = 104, 398
    pos = x0 + (x1 - x0) * u
    for i, ch in enumerate(("LA", "LA", "LA", "LA")):
        cx = 139 + i * 75
        if cx < pos + 10:
            tp.text(cx, 212, ch, "arialblack", 42, (255, 214, 70))
    j = min(3, int(u * 4))
    v_ = (u * 4) % 1
    bx = 139 + 75 * (j + v_)
    tp.circle(min(bx, 430), 180 - 26 * abs(math.sin(math.pi * v_)), 10, fill=(255, 90, 90), outline=WHITE, w=3)
    f = P.giro(250, 316, 1.15, 64 + 5 * math.sin(t * 5))
    tp.poly([f(-11, -8), f(11, -8), f(7, 92), f(-7, 92)], fill=(44, 44, 56), outline=TINTA, w=4)
    tp.circle(*f(0, -26), 28, fill=(196, 200, 212), outline=TINTA, w=4)
    for d in (-12, 0, 12):
        tp.line([f(d, -48 + abs(d) * 0.4), f(d, -8)], 2.4, (120, 126, 140))
        tp.line([f(-22, -26 + d), f(22, -26 + d)], 2.4, (120, 126, 140))
    tp.rect(*f(-14, -8), *f(14, 2), fill=(200, 44, 50)) if False else tp.line([f(-13, -2), f(13, -2)], 9, (210, 60, 60))
    P.notas(tp, t, 320, 440, 346, 280, 3, AC, 0.75)
""",size=60,tit="Inventó el karaoke y nunca lo patentó 🎤😅",alts=("El músico que inventó el karaoke","Karaoke significa orquesta vacía"),
 desc="En 1971, el músico japonés Daisuke Inoue armó la primera máquina con pistas grabadas para que la gente cantara en los bares de Kobe. Nunca la patentó. Karaoke une dos palabras: vacío y orquesta.",q="¿Qué tema cantás siempre?",tags="#karaoke #japon #musica #inventos #curiosidadesdeguitarra")
