v(166,"El inventor que no sabía tocar","azul","rock",
 "El que inventó la guitarra Stratocaster… ¡no sabía tocarla! Leo Fender arreglaba radios, y lo que tocaba era el saxo. Entonces les daba los prototipos a los músicos de la zona, y anotaba cada queja. Así, escuchando, nació una leyenda. ¿Vos qué le cambiarías a tu guitarra?",
 ["LA INVENTÓ","Y NO SABÍA","TOCARLA"],"Leo","sabia","¡NO TOCABA!",
 [(None,88),("Leo",96),("leyenda",103)],[(None,"señala"),("sabia","susto"),("Leo","explica"),("daba","explica"),("leyenda","festeja"),("cambiarias","señala")],
 [("Leo","daba","ARREGLABA RADIOS","Y TOCABA EL SAXO"),("daba","escuchando","LA PROBABAN","LOS MÚSICOS"),("escuchando","cambiarias","ANOTABA CADA QUEJA","Y LA MEJORABA")],
 ("cambiarias","¿Vos qué le","cambiarías?"),"izq","barrido","luces","""
    P.tit(tp, w, "EL PLANO", AC)
    tp.rect(40, 85, 440, 345, fill=(28, 78, 160), outline=TINTA, w=5, r=8)
    for i in range(1, 10):
        tp.line([(40 + i * 40, 88), (40 + i * 40, 342)], 1, (90, 140, 215))
    for i in range(1, 7):
        tp.line([(43, 85 + i * 38), (437, 85 + i * 38)], 1, (90, 140, 215))
    guitar(tp, 150, 208, 0.57, 90, "crema")
    k = (t * 0.5) % 1
    x = 80 + 320 * k
    tp.line([(80, 318), (x, 318)], 5, (255, 220, 90))
    tp.line([(x, 318), (x + 26, 284)], 11, (250, 180, 60))
    for a in (80, 400):
        tp.line([(a, 304), (a, 332)], 4, (255, 255, 255))
""",size=62,tit="Inventó la Stratocaster… ¡y no sabía tocar! 🤯🎸",alts=("El genio que no tocaba la guitarra","Leo Fender tocaba el saxo"),
 desc="Leo Fender nunca aprendió a tocar la guitarra: lo suyo era el saxo y arreglar radios. Por eso les daba los prototipos a los músicos y escuchaba qué había que mejorar.",q="¿Vos qué le cambiarías a tu guitarra?",tags="#guitarra #fender #stratocaster #historiadelaguitarra #curiosidadesdeguitarra")

v(167,"Nació hablando por teléfono","cian","lofi",
 "Este tema nació… ¡hablando por teléfono! James Hetfield, de Metallica, tenía el tubo en una mano, y con la otra tocaba las cuerdas al aire. Así empieza Nothing Else Matters: cuatro cuerdas sueltas, sin apretar nada. Probalo: sexta, tercera, segunda y primera. ¿Te salió?",
 ["ESTE TEMA NACIÓ","HABLANDO POR","TELÉFONO"],"James","telefono","¡AL TELÉFONO!",
 [(None,99),("James",82),("Probalo",102)],[(None,"señala"),("telefono","susto"),("James","explica"),("empieza","festeja"),("Probalo","explica"),("salio","señala")],
 [("James","empieza","UNA MANO OCUPADA","Y LA OTRA TOCANDO"),("empieza","Probalo","CUATRO CUERDAS","SIN APRETAR NADA"),("Probalo","salio","6ª, 3ª, 2ª Y 1ª","TODAS AL AIRE")],
 ("salio","¿Te","salió?"),"der","circulo","luces","""
    P.tit(tp, w, "CUERDAS AL AIRE", AC)
    orden = (6, 3, 2, 1)
    u = t * 1.6
    act, f = orden[int(u) % 4], u % 1
    for s in range(1, 7):
        y = 95 + (s - 1) * 44
        on = s == act
        P.vibra(tp, 90, 440, y, 13 * math.exp(-f * 2.2) if on else 0, t, 3 + s * 0.7, COLOR if on else (120, 126, 146))
        usa = s in orden
        tp.circle(52, y, 19, fill=(ROJO if on else AC) if usa else (54, 58, 74))
        tp.text(52, y, str(s), "arialblack", 24, WHITE)
    P.tit(tp, w, "6 - 3 - 2 - 1", TINTA, y=352, m=30)
""",size=60,tit="Este tema nació hablando por teléfono 📞🎸",alts=("Cuatro cuerdas al aire y un himno","La intro de Metallica con una sola mano"),
 desc="James Hetfield contó que hablaba por teléfono con la guitarra encima y tocaba las cuerdas al aire. Así salió el arranque de Nothing Else Matters: 6ª, 3ª, 2ª y 1ª, sin apretar nada.",q="¿Te salió?",tags="#guitarra #metallica #nothingelsematters #aprenderguitarra #curiosidadesdeguitarra")

v(168,"El bajo que no es un bajo","rojo","rock",
 "Este bajo lo cantó todo el mundo… ¡y no es un bajo! Es una guitarra. En Seven Nation Army, Jack White la pasó por un pedal que la baja una octava entera. Los White Stripes eran solo dos: guitarra y batería. ¿Vos también creías que era un bajo?",
 ["ESTE BAJO FAMOSO","NO ES","UN BAJO"],"Seven","bajo","¡ES GUITARRA!",
 [(None,103),("Seven",86),("Stripes",96)],[(None,"señala"),("guitarra","susto"),("Seven","explica"),("pedal","festeja"),("Stripes","explica"),("creias","señala")],
 [("Seven","pedal","JACK WHITE","CON UNA GUITARRA"),("pedal","Stripes","UN PEDAL LA BAJA","UNA OCTAVA"),("Stripes","creias","ERAN SOLO DOS:","GUITARRA Y BATERÍA")],
 ("creias","¿Vos creías que","era un bajo?"),"izq","persiana","luces","""
    P.tit(tp, w, "UNA OCTAVA ABAJO", AC)
    guitar(tp, 84, 200, 0.31, 50, "electrica")
    P.onda(tp, 215, 445, 130, 26, t, (225, 60, 60), 6, 0.13)
    tp.text(330, 182, "ENTRA", "arialblack", 24, TINTA)
    P.onda(tp, 215, 445, 290, 36, t, (120, 40, 60), 9, 0.05)
    tp.text(330, 350, "SALE", "arialblack", 24, TINTA)
    k = P.ida_vuelta(t, 0.4, 0.3)
    tp.rect(45, 262, 175, 345, fill=(200, 40, 50), outline=TINTA, w=5, r=10)
    tp.poly([(58, 275 + 10 * k), (162, 275 + 10 * k), (162, 312), (58, 312)], fill=(60, 30, 36))
    tp.circle(110, 329, 8, fill=(255, 220, 90) if k > 0.5 else (110, 40, 40))
""",size=60,sfx="boom",tit="Este bajo famoso NO es un bajo 😳🎸",alts=("El truco de Seven Nation Army","Una guitarra disfrazada de bajo"),
 desc="El riff de Seven Nation Army lo toca Jack White con una guitarra, pasada por un pedal Whammy que la baja una octava. En los White Stripes no había bajista.",q="¿Vos también creías que era un bajo?",tags="#guitarra #sevennationarmy #thewhitestripes #pedales #curiosidadesdeguitarra")

v(169,"Un papel entre las cuerdas","pizarra","folk",
 "¿Un papel entre las cuerdas? ¡Johnny Cash lo hacía! En su banda no había baterista. Entonces pasaba un papel entre las cuerdas de su guitarra, y al rasguear sonaba seco, como un redoblante. Se escucha en I Walk the Line. Probá: pasá un papel doblado, y rasgueá. ¿Te animás?",
 ["UN PAPEL","ENTRE LAS","CUERDAS"],"banda","papel","¡UN PAPEL!",
 [(None,97),("banda",106),("Proba",91)],[(None,"señala"),("papel","susto"),("Johnny","festeja"),("banda","explica"),("redoblante","festeja"),("Proba","explica"),("animas","señala")],
 [("banda","pasaba","NO TENÍAN","BATERISTA"),("pasaba","Proba","SONABA SECO COMO","UN REDOBLANTE"),("Proba","animas","PASÁ EL PAPEL","Y RASGUEÁ")],
 ("animas","¿Te animás","a probarlo?"),"der","barrido","notas","""
    P.tit(tp, w, "CHIC - A - CHIC", AC)
    u = (t * 2.2) % 1
    for i in range(6):
        y = 105 + i * 38
        tp.line([(25, y), (455, y)], 2 + i * 0.7, (225, 215, 180))
    pts = []
    for i in range(13):
        pts.append((190 + 5 * math.sin(i * 1.4 + t * 20) * math.exp(-u * 4), 80 + i * 20))
    tp.poly(pts + [(x + 74, y) for x, y in reversed(pts)], fill=(250, 246, 230), outline=(120, 110, 90), w=4)
    for i in range(6):
        if i % 2 == 0:
            y = 105 + i * 38
            tp.line([(180, y), (275, y)], 2 + i * 0.7, (225, 215, 180))
    x = 360
    P.pua(tp, x, 100 + 190 * u, 1.1, (255, 170, 60), WHITE, 0)
    P.tit(tp, w, "GUITARRA CON BATERÍA", TINTA, y=354, m=28)
""",size=60,tit="El truco del papel de Johnny Cash 📄🎸",alts=("Guitarra que suena a batería","Un papel entre las cuerdas"),
 desc="Johnny Cash no tenía baterista: pasaba un papel entre las cuerdas y la guitarra sonaba seca, como un redoblante. Así suena I Walk the Line. Con cualquier papel doblado lo podés probar.",q="¿Te animás a probarlo?",tags="#guitarra #johnnycash #country #trucosdeguitarra #curiosidadesdeguitarra")

v(170,"El ringtone que era un vals","verde","folk",
 "El ringtone de Nokia… ¡es una pieza de guitarra! Se llama Gran Vals, y la escribió el español Francisco Tárrega, en mil novecientos dos. Unos noventa años después, usaron apenas un pedacito, y sonó en millones de bolsillos. ¿Tuviste uno de esos teléfonos?",
 ["ESTE RINGTONE","ES UNA PIEZA","DE GUITARRA"],"llama","guitarra","¡DE GUITARRA!",
 [(None,102),("llama",98),("noventa",90)],[(None,"señala"),("guitarra","susto"),("llama","explica"),("noventa","festeja"),("millones","festeja"),("Tuviste","señala")],
 [("llama","noventa","GRAN VALS","TÁRREGA, 1902"),("noventa","millones","90 AÑOS DESPUÉS","USARON UN PEDACITO"),("millones","Tuviste","SONÓ EN MILLONES","DE BOLSILLOS")],
 ("Tuviste","¿Tuviste uno","de esos?"),"izq","fundido","notas","""
    P.tit(tp, w, "GRAN VALS", AC)
    m = 5 * math.sin(t * 40) * (1 if t % 1.6 < 0.8 else 0)
    x = 130 + m
    tp.rect(x - 62, 88, x + 62, 345, fill=(52, 70, 104), outline=TINTA, w=6, r=26)
    tp.rect(x - 44, 112, x + 44, 192, fill=(176, 208, 120), outline=(30, 40, 60), w=4, r=6)
    P.nota(tp, x - 8, 166, 0.7, (40, 60, 30))
    for i in range(12):
        tp.rect(x - 44 + (i % 3) * 31, 212 + (i // 3) * 30, x - 20 + (i % 3) * 31, 232 + (i // 3) * 30, fill=(214, 222, 236), r=7)
    if m:
        for s in (-1, 1):
            tp.arc(x, 170, 84, -20 if s > 0 else 160, 20 if s > 0 else 200, 6, AC)
    guitar(tp, 345, 286, 0.41, 8, "criolla")
    P.notas(tp, t, 250, 440, 330, 95, 4, ROJO, 0.7)
""",size=62,tit="Este ringtone era una pieza de guitarra 📱🎸",alts=("El Gran Vals de Tárrega","La melodía más escuchada de 1902"),
 desc="El famoso Nokia tune es un fragmento de Gran Vals, que Francisco Tárrega escribió para guitarra en 1902.",q="¿Tuviste uno de esos teléfonos?",tags="#guitarra #tarrega #nokia #guitarraclasica #curiosidadesdeguitarra")

v(171,"El concierto de alguien que no tocaba","violeta","folk",
 "Una de las obras más famosas para guitarra… ¡la escribió alguien que no tocaba la guitarra! Joaquín Rodrigo era pianista, y había perdido la vista a los tres años. Se inspiró en los jardines de un palacio, y compuso el Concierto de Aranjuez. ¿Lo escuchaste alguna vez?",
 ["COMPUSO PARA","GUITARRA Y","NO TOCABA"],"Joaquin","tocaba","¡NO TOCABA!",
 [(None,95),("Joaquin",90),("inspiro",92)],[(None,"señala"),("tocaba","susto"),("Joaquin","explica"),("inspiro","festeja"),("Concierto","festeja"),("escuchaste","señala")],
 [("Joaquin","inspiro","JOAQUÍN RODRIGO","ERA PIANISTA"),("inspiro","Concierto","LOS JARDINES","DE UN PALACIO"),("Concierto","escuchaste","CONCIERTO DE","ARANJUEZ")],
 ("escuchaste","¿Lo escuchaste","alguna vez?"),"der","circulo","hojas","""
    P.tit(tp, w, "ARANJUEZ", AC)
    tp.rect(35, 95, 445, 345, fill=(48, 34, 80), r=10)
    tp.circle(385, 140, 26, fill=(255, 220, 130))
    for i in range(5):
        x = 80 + i * 80
        h = 34 + 8 * math.sin(t * 1.4 + i)
        tp.line([(x, 330), (x, 270)], 8, (130, 90, 70))
        tp.circle(x, 262, h * 0.8, fill=(70, 150, 100))
        tp.circle(x + 14, 246, h * 0.55, fill=(96, 184, 120))
    tp.line([(240, 300), (240, 180)], 10, (210, 205, 230))
    tp.ellipse(170, 288, 310, 326, fill=(120, 190, 240), outline=(210, 205, 230), w=5)
    for j in range(8):
        a = -1 + j * 2 / 7
        pts = [(240 + a * 74 * k / 8, 180 - 40 * (k / 8) * (2 - 3.4 * k / 8) + 0) for k in range(9)]
        tp.line(pts, 4, (150, 215, 255))
    P.notas(tp, t, 60, 420, 300, 105, 4, COLOR, 0.8)
""",size=58,tit="La escribió alguien que no tocaba la guitarra 🎼🎸",alts=("El secreto del Concierto de Aranjuez","Un pianista y la obra más famosa de guitarra"),
 desc="Joaquín Rodrigo era pianista y perdió la vista a los 3 años. No tocaba la guitarra, pero compuso el Concierto de Aranjuez, una de las obras más famosas para el instrumento.",q="¿Lo escuchaste alguna vez?",tags="#guitarra #conciertodearanjuez #joaquinrodrigo #guitarraclasica #curiosidadesdeguitarra")

v(172,"El riff que salió probando sonido","cian","rock",
 "Uno de los riffs más cantados en español… ¡salió en una prueba de sonido! Soda Stereo estaba de gira por México, y Gustavo Cerati se puso a improvisar antes del show. Como grababan todas las pruebas, quedó guardado. Era De Música Ligera. ¿La sabés tocar?",
 ["SALIÓ EN UNA","PRUEBA DE SONIDO","Y ES UN HIMNO"],"Soda","salio","¡IMPROVISANDO!",
 [(None,103),("Soda",91),("grababan",87)],[(None,"señala"),("salio","susto"),("Soda","explica"),("improvisar","festeja"),("grababan","explica"),("Musica","festeja"),("sabes","señala")],
 [("Soda","improvisar","SODA STEREO","DE GIRA EN MÉXICO"),("improvisar","grababan","CERATI IMPROVISÓ","ANTES DEL SHOW"),("grababan","sabes","GRABABAN TODAS","LAS PRUEBAS")],
 ("sabes","¿La sabés","tocar?"),"izq","persiana","luces","""
    P.tit(tp, w, "GRABANDO", AC)
    if t % 1 < 0.6:
        tp.circle(60, 46, 14, fill=(255, 50, 50))
    tp.rect(45, 95, 435, 330, fill=(44, 48, 66), outline=AC, w=5, r=18)
    tp.rect(75, 120, 405, 285, fill=(236, 230, 214), r=10)
    P.tit(tp, w, "PRUEBA DE SONIDO", (40, 44, 60), y=145, m=26)
    tp.rect(120, 168, 360, 262, fill=(30, 32, 44), r=44)
    for x in (172, 308):
        tp.circle(x, 215, 36, fill=(250, 246, 235))
        for j in range(3):
            q = t * 3 + j * 2.094
            tp.line([(x + 12 * math.cos(q), 215 + 12 * math.sin(q)), (x + 33 * math.cos(q), 215 + 33 * math.sin(q))], 8, (30, 32, 44))
    P.onda(tp, 218, 262, 215, 9, t, COLOR, 4, 0.3)
    for i in range(24):
        h = 8 + 22 * abs(math.sin(i * 1.7 + t * 7))
        tp.line([(60 + i * 15.6, 352 - h / 2), (60 + i * 15.6, 352 + h / 2)], 6, AC)
""",size=60,tit="Este himno salió en una prueba de sonido 🎙️🎸",alts=("Cómo nació De Música Ligera","El riff que Cerati encontró improvisando"),
 desc="Soda Stereo estaba de gira por México y grababa todas las pruebas de sonido. En una, Cerati improvisó el riff de De Música Ligera, que salió en Canción Animal (1990).",q="¿La sabés tocar?",tags="#guitarra #sodastereo #cerati #rockargentino #demusicaligera")

v(173,"El rock argentino nació en un baño","rojo","folk",
 "El tema que abrió el rock argentino… ¡se terminó en un baño! Fue en el bar La Perla, en Once, en mil novecientos sesenta y siete. Litto Nebbia y Tanguito estaban ahí de madrugada, con una guitarra. Así nació La Balsa. Vendió más de doscientos mil discos. ¿La conocías?",
 ["EL ROCK ARGENTINO","NACIÓ EN","UN BAÑO"],"Perla","bano","¡EN EL BAÑO!",
 [(None,102),("Perla",98),("Balsa",100)],[(None,"señala"),("bano","susto"),("Perla","explica"),("Litto","explica"),("Balsa","festeja"),("conocias","señala")],
 [("Perla","Litto","BAR LA PERLA","ONCE, 1967"),("Litto","Balsa","LITTO NEBBIA","Y TANGUITO"),("Balsa","conocias","MÁS DE 200.000","DISCOS VENDIDOS")],
 ("conocias","¿La","conocías?"),"der","barrido","luces","""
    P.tit(tp, w, "LA BALSA", AC)
    m = 6 * math.sin(t * 2)
    a = 0.05 * math.sin(t * 1.6)
    for j in range(3):
        y = 262 + j * 32
        tp.poly([(25, 350)] + [(25 + i * 43, y + 9 * math.sin(i * 1.1 + t * (2.4 - j * 0.5) + j)) for i in range(11)] + [(455, 350)], fill=((90, 170, 220), (60, 140, 200), (36, 108, 172))[j])
        if j == 0:
            def R(px, py):
                return (240 + px * math.cos(a) - py * math.sin(a), 262 + m + px * math.sin(a) + py * math.cos(a))
            tp.line([R(0, 0), R(0, -160)], 9, (110, 70, 40))
            tp.poly([R(8, -156), R(8, -40), R(92, -50)], fill=(250, 240, 215), outline=TINTA, w=4)
            for i in range(6):
                tp.line([R(-115, -4 + i * 5), R(115, -4 + i * 5)], 7, ((176, 116, 66), (142, 88, 48))[i % 2])
            guitar(tp, *R(-62, -52), 0.24, 14, "criolla")
""",size=58,tit="El rock argentino nació en un baño 🚽🎸",alts=("La historia de La Balsa","Una guitarra, una madrugada y un bar de Once"),
 desc="Litto Nebbia y Tanguito terminaron La Balsa en el baño del bar La Perla, en Once, en mayo de 1967. La grabaron Los Gatos y vendió más de 200.000 discos.",q="¿La conocías?",tags="#guitarra #labalsa #rocknacional #rockargentino #littonebbia")

v(174,"El riff que habla de un incendio","rojo","rock",
 "Este riff lo aprende todo el mundo… ¡y habla de un incendio real! Deep Purple iba a grabar en un casino de Suiza. Pero en un show, alguien del público tiró una bengala, y se quemó todo. El humo sobre el lago les dio el título: Smoke on the Water. ¿Lo tocás?",
 ["EL RIFF QUE","CUENTA UN","INCENDIO REAL"],"Deep","incendio","¡FUE REAL!",
 [(None,86),("Deep",101),("humo",105)],[(None,"señala"),("incendio","susto"),("Deep","explica"),("bengala","susto"),("humo","explica"),(("tocas",0,"exact"),"señala")],
 [("Deep","bengala","IBAN A GRABAR","EN UN CASINO"),("bengala","humo","ALGUIEN TIRÓ","UNA BENGALA"),("humo",("tocas",0,"exact"),"HUMO SOBRE EL LAGO","SUIZA, 1971")],
 (("tocas",0,"exact"),"¿Lo tocás","vos también?"),"izq","persiana","luces","""
    P.tit(tp, w, "MONTREUX, 1971", AC)
    tp.rect(35, 85, 445, 345, fill=(40, 34, 60), r=10)
    for j in range(9):
        u = (t * 0.25 + j / 9) % 1
        tp.circle(215 + 60 * math.sin(j * 2.1) + 110 * u, 200 - 95 * u, 16 + 26 * u, fill=(118 - int(40 * u), 108 - int(36 * u), 128 - int(36 * u)))
    tp.poly([(110, 268), (110, 190), (215, 150), (320, 190), (320, 268)], fill=(90, 50, 50), outline=(30, 20, 30), w=4)
    for i in range(4):
        tp.rect(128 + i * 48, 208, 156 + i * 48, 244, fill=(255, 190, 70))
    for i in range(7):
        h = 34 + 22 * math.sin(t * 11 + i * 1.9)
        x = 124 + i * 30
        tp.poly([(x - 17, 190), (x + 4 * math.sin(t * 9 + i), 190 - h), (x + 17, 190)], fill=(255, 130, 30))
        tp.poly([(x - 9, 190), (x, 190 - h * 0.55), (x + 9, 190)], fill=(255, 225, 90))
    tp.rect(35, 268, 445, 345, fill=(44, 82, 140))
    for j in range(4):
        P.onda(tp, 45, 435, 284 + j * 16, 3, t * (0.5 + 0.1 * j), (255, 160, 70) if j % 2 else (90, 140, 200), 4, 0.05)
""",size=58,sfx="boom",tit="El riff más famoso habla de un incendio real 🔥🎸",alts=("La historia de Smoke on the Water","Una bengala, un casino y un riff"),
 desc="El 4 de diciembre de 1971, en un show de Frank Zappa, alguien tiró una bengala y se incendió el casino de Montreux. Deep Purple, que iba a grabar ahí, lo contó en Smoke on the Water.",q="¿Lo tocás vos también?",tags="#guitarra #smokeonthewater #deeppurple #riff #historiadelrock")

v(175,"El pedal que nació por accidente","violeta","blues",
 "Este pedal que parece hablar… ¡nació por accidente! Un ingeniero de Vox probaba una pieza para un amplificador, y cuando giró la perilla, sonó como una voz. Le pusieron un pedal, y nació el wah-wah. Y al principio, ¡se lo vendían a los trompetistas! ¿Lo usaste alguna vez?",
 ["ESTE PEDAL","NACIÓ POR","ACCIDENTE"],"ingeniero","accidente","¡DE CASUALIDAD!",
 [(None,87),("ingeniero",96),("trompetistas",86)],[(None,"señala"),("accidente","susto"),("ingeniero","explica"),("voz","festeja"),("trompetistas","susto"),("usaste","señala")],
 [("ingeniero","pusieron","PROBABA UNA PIEZA","DE UN AMPLI, 1966"),("pusieron","principio","LE PUSO VOZ","A LA GUITARRA"),("principio","usaste","ERA PARA","TROMPETISTAS")],
 ("usaste","¿Lo usaste","alguna vez?"),"der","circulo","luces","""
    k = 0.5 + 0.5 * math.sin(t * 5)
    P.tit(tp, w, "UAAA" if k > 0.5 else "UUUU", AC)
    a = -0.28 + 0.42 * k
    tp.rect(60, 306, 420, 342, fill=(70, 66, 92), outline=(16, 12, 26), w=5, r=8)
    tp.poly([(225, 308), (255, 308), (248, 270), (232, 270)], fill=(120, 116, 146))

    def R(px, py):
        return (240 + px * math.cos(a) - py * math.sin(a), 258 + px * math.sin(a) + py * math.cos(a))
    tp.poly([R(-165, -14), R(165, -14), R(165, 16), R(-165, 16)], fill=(36, 34, 50), outline=(230, 225, 245), w=4)
    for i in range(13):
        tp.line([R(-150 + i * 25, -14), R(-150 + i * 25, 2)], 5, COLOR)
    r = 14 + 26 * k
    tp.ellipse(240 - 60, 150 - r, 240 + 60, 150 + r, fill=(210, 50, 80), outline=(255, 190, 210), w=6)
    for s in (-1, 1):
        for j in range(3):
            tp.arc(240 + s * 70, 150, 24 + j * 22 + 6 * k, -40 if s > 0 else 140, 40 if s > 0 else 220, 5, COLOR)
""",size=60,tit="Este pedal nació por accidente 😲🎸",alts=("El origen del wah-wah","El pedal que era para trompetas"),
 desc="En 1966, un ingeniero de Thomas Organ (Vox) probaba un circuito para un ampli y, al girar la perilla, sonó como una voz. Le pusieron un pedal: así nació el wah-wah, que al principio se promocionaba para trompeta.",q="¿Lo usaste alguna vez?",tags="#guitarra #wahwah #pedales #guitarraelectrica #curiosidadesdeguitarra")

v(176,"La guitarra de trece metros","azul","pop",
 "La guitarra más grande del mundo mide trece metros… ¡y se puede tocar! Es una copia gigante de una Flying V, doce veces más grande que la original. La armaron estudiantes de Texas, y pesa más de novecientos kilos. ¡Imaginate la púa! ¿Qué tema tocarías ahí?",
 ["MIDE 13 METROS","Y SE PUEDE","TOCAR"],"copia","tocar","¡SÍ, SUENA!",
 [(None,84),("copia",106),("pesa",79)],[(None,"señala"),("tocar","festeja"),("copia","explica"),("pesa","susto"),("Imaginate","festeja"),("tema","señala")],
 [("copia","armaron","12 VECES MÁS","GRANDE"),("armaron","Imaginate","LA HICIERON","ESTUDIANTES"),("Imaginate","tema","PESA MÁS DE","900 KILOS")],
 ("tema","¿Qué tema","tocarías ahí?"),"izq","barrido","hojas","""
    P.tit(tp, w, "13,29 METROS", AC)
    tp.poly([(238, 268), (160, 352), (112, 352), (196, 210), (222, 200), (258, 200), (284, 210), (368, 352), (320, 352), (242, 268)], fill=(214, 40, 57), outline=TINTA, w=6)
    tp.rect(228, 96, 252, 240, fill=(105, 65, 40), outline=TINTA, w=4)
    tp.poly([(224, 98), (240, 72), (256, 98)], fill=(40, 34, 40))
    for i in range(6):
        tp.line([(230, 108 + i * 18), (250, 108 + i * 18)], 3, (225, 225, 230))
    for i in range(4):
        a = 2.5 * math.sin(t * 40 + i) * (1 if t % 1.4 < 0.8 else 0)
        tp.line([(233 + i * 5, 96), (233 + i * 5 + a, 180), (233 + i * 5, 262)], 2, (245, 245, 250))
    x = 418
    tp.circle(x, 302, 9, fill=TINTA)
    tp.line([(x, 312), (x, 334)], 6, TINTA)
    tp.line([(x, 334), (x - 8, 352)], 5, TINTA)
    tp.line([(x, 334), (x + 8, 352)], 5, TINTA)
    b = 8 * math.sin(t * 6)
    tp.line([(x - 14, 308 - b), (x, 318), (x + 14, 308 + b)], 5, TINTA)
    tp.text(x, 276, "¡VOS!", "arialblack", 24, ROJO)
    tp.line([(62, 74), (62, 352)], 5, AC)
    for y in (74, 352):
        tp.line([(48, y), (76, y)], 5, AC)
""",size=62,tit="Mide 13 metros… ¡y se puede tocar! 😱🎸",alts=("La guitarra más grande del mundo","Una Flying V de 900 kilos"),
 desc="Según Guinness, la guitarra eléctrica más grande que se puede tocar mide 13,29 metros y pesa unos 907 kilos. La hicieron estudiantes de Conroe, Texas, y es una copia 12 a 1 de una Gibson Flying V de 1967.",q="¿Qué tema tocarías ahí?",tags="#guitarra #guinness #recordmundial #flyingv #curiosidadesdeguitarra")

v(177,"Slash no soportaba su riff","rojo","rock",
 "¡Slash no soportaba uno de sus riffs más famosos! El de Sweet Child O' Mine. Decía que parecía música de circo. Pero Izzy le puso los acordes, Axl le escribió la letra, y fue número uno en Estados Unidos. ¿Qué tema tuyo no te gusta, y a los demás sí?",
 ["SLASH NO","SOPORTABA","ESTE RIFF"],"Sweet","soportaba","¡LO ODIABA!",
 [(None,103),("Sweet",104),("numero",91)],[(None,"señala"),("soportaba","susto"),("Sweet","explica"),("circo","festeja"),("numero","festeja"),("tuyo","señala")],
 [("Sweet","Izzy","PARECÍA MÚSICA","DE CIRCO"),("Izzy","numero","LA BANDA LE SUMÓ","ACORDES Y LETRA"),("numero","tuyo","NÚMERO UNO","EN 1988")],
 ("tuyo","¿Qué tema tuyo","no te gusta?"),"der","persiana","luces","""
    P.tit(tp, w, "¿MÚSICA DE CIRCO?", AC)
    for i in range(8):
        x0, x1 = 60 + i * 45, 105 + i * 45
        tp.poly([(240, 82), (x0, 190), (x1, 190)], fill=(225, 50, 55) if i % 2 else (252, 244, 228))
        tp.rect(x0, 206, x1, 345, fill=(180, 34, 44) if i % 2 else (238, 226, 204))
        tp.circle((x0 + x1) / 2, 196, 23, fill=(225, 50, 55) if i % 2 else (252, 244, 228))
    tp.poly([(178, 345), (205, 222), (275, 222), (302, 345)], fill=(58, 20, 32))
    m = 3 * math.sin(t * 3)
    tp.line([(240, 84), (240, 66)], 4, TINTA)
    tp.poly([(240, 66), (272, 72 + m), (240, 80)], fill=(255, 200, 60))
    guitar(tp, 240, 300, 0.27, 6 * math.sin(t * 8), "electrica")
    for j in range(3):
        q = t * 2.4 + j * 2.094
        tp.circle(240 + 128 * math.cos(q), 262 + 46 * math.sin(q), 13, fill=((255, 200, 60), (70, 170, 230), (90, 200, 110))[j], outline=TINTA, w=3)
""",size=60,tit="Slash no soportaba este riff 🎪🎸",alts=("El riff que le sonaba a circo","Sweet Child O' Mine: del chiste al número uno"),
 desc="Slash comparó la melodía de Sweet Child O' Mine con música de circo y contó que no la soportó durante años. Fue número uno en Estados Unidos en 1988.",q="¿Qué tema tuyo no te gusta y a los demás sí?",tags="#guitarra #slash #gunsnroses #sweetchildomine #riff")

v(178,"La guitarra que volvió 30 años después","azul","blues",
 "Perdió su guitarra en un accidente de avión… ¡y volvió treinta años después! Era la Les Paul negra de Peter Frampton. En mil novecientos ochenta la creyeron quemada. Pero alguien la había rescatado, y apareció en la isla de Curazao, con marcas del fuego. ¿La restaurarías o la dejarías así?",
 ["LA CREYÓ PERDIDA","Y VOLVIÓ","30 AÑOS DESPUÉS"],"Peter","volvio","¡VOLVIÓ!",
 [(None,100),("Peter",91),("aparecio",92)],[(None,"señala"),("volvio","susto"),("Peter","explica"),("rescatado","festeja"),("aparecio","festeja"),("restaurarias","señala")],
 [("Peter","rescatado","LA LES PAUL DE","PETER FRAMPTON"),("rescatado","marcas","ALGUIEN LA","RESCATÓ"),("marcas","restaurarias","VOLVIÓ CON MARCAS","DEL FUEGO")],
 ("restaurarias","¿La restaurarías","o la dejás así?"),"izq","fundido","luces","""
    P.tit(tp, w, "1980 - 2011", AC)
    k = smooth(ramp(t % 4.5, 0.4, 2.2))
    tp.rect(35, 85, 445, 345, fill=(200, 226, 240), r=12)
    tp.poly([(35, 345), (35, 270), (120, 250), (190, 290), (190, 345)], fill=(120, 180, 110))
    tp.poly([(445, 345), (445, 285), (380, 262), (320, 300), (320, 345)], fill=(230, 205, 140))
    tp.text(98, 322, "1980", "arialblack", 26, TINTA)
    tp.text(386, 322, "2011", "arialblack", 26, TINTA)
    pts = [(105 + 275 * i / 20, 250 - 54 * math.sin(math.pi * i / 20)) for i in range(21)]
    for i in range(0, 20, 2):
        tp.line([pts[i], pts[i + 1]], 5, (120, 140, 170))
    x, y = 105 + 275 * k, 250 - 54 * math.sin(math.pi * k)
    P.rayos(tp, x, y, 44, 58, 10, (255, 190, 60), t, 5)
    guitar(tp, x, y + 12, 0.22, 20 * math.sin(t * 2), "electrica")
""",size=58,tit="Perdió su guitarra y volvió 30 años después 😭🎸",alts=("La Les Paul que renació del fuego","La guitarra perdida de Peter Frampton"),
 desc="La Les Paul de Peter Frampton iba en un avión de carga que se accidentó en Venezuela, en 1980. La dieron por perdida, pero alguien la rescató: apareció en Curazao y volvió a sus manos en 2011.",q="¿La restaurarías o la dejarías así?",tags="#guitarra #peterframpton #lespaul #historiasdeguitarra #curiosidadesdeguitarra")

v(179,"Un solo de guitarra en el espacio","cian","lofi",
 "Hay un solo de guitarra viajando por el espacio… ¡ahora mismo! Las sondas Voyager llevan un disco de oro con música de la Tierra. Y hay un solo tema de rock: Johnny B. Goode, de Chuck Berry. Si alguien lo encuentra, va a escuchar ese riff. ¿Vos qué tema mandarías?",
 ["UN SOLO DE GUITARRA","VIAJA POR","EL ESPACIO"],"sondas","espacio","¡AHORA MISMO!",
 [(None,78),("sondas",125),("Johnny",83)],[(None,"señala"),("espacio","susto"),("sondas","explica"),("Johnny","festeja"),("encuentra","explica"),("mandarias","señala")],
 [("sondas","Johnny","UN DISCO DE ORO","DE LA TIERRA"),("Johnny","encuentra","EL ÚNICO TEMA","DE ROCK"),("encuentra","mandarias","VIAJA DESDE","1977")],
 ("mandarias","¿Vos qué tema","mandarías?"),"der","circulo","luces","""
    P.tit(tp, w, "EL DISCO DE ORO", AC)
    for j in range(34):
        x, y = (j * 97) % 430 + 25, (j * 53 + 30) % 262 + 82
        tp.circle(x, y, 1.6 + (1.8 if (int(t * 3) + j) % 6 == 0 else 0), fill=(200, 220, 255))
    x, y = 240, 215 + 6 * math.sin(t * 1.3)
    tp.circle(x, y, 118, fill=(214, 164, 52), outline=(255, 222, 130), w=6)
    for r in (100, 84, 68, 52):
        tp.circle(x, y, r, outline=(176, 128, 32), w=3)
    tp.circle(x, y, 36, fill=(250, 220, 130))
    q = t * 2
    for j in range(2):
        a = q + j * math.pi
        tp.arc(x, y, 92, math.degrees(a), math.degrees(a) + 34, 9, (255, 240, 190))
    tp.circle(x, y, 6, fill=(60, 44, 12))
    P.nota(tp, x - 5, y + 14 - 4, 0.45, (120, 80, 10))
    for j in range(3):
        u = (t * 0.4 + j / 3) % 1
        P.nota(tp, x + 125 + 60 * u, y - 60 - 40 * u + 20 * j, 0.8 * (1 - u * 0.5), COLOR)
""",size=58,tit="Hay un solo de guitarra viajando por el espacio 🛰️🎸",alts=("El único rock que viaja en la Voyager","Johnny B. Goode, rumbo a las estrellas"),
 desc="Las sondas Voyager, lanzadas en 1977, llevan un disco de oro con música de la Tierra. El único tema de rock and roll es Johnny B. Goode, de Chuck Berry.",q="¿Vos qué tema mandarías?",tags="#guitarra #voyager #chuckberry #johnnybgoode #curiosidadesdeguitarra")

v(180,"El secreto de Paganini","pizarra","folk",
 "El violinista más temido de su época… ¡tenía un secreto con seis cuerdas! Niccolò Paganini tocaba la guitarra en privado, casi nunca en público. Y compuso más de cien piezas para guitarra sola. Le regaló una a Berlioz, ¡y los dos la firmaron! ¿Sabías que tocaba las dos?",
 ["EL GENIO DEL VIOLÍN","TOCABA EN SECRETO","LA GUITARRA"],"Niccolo","secreto","¡GUITARRISTA!",
 [(None,132),("Niccolo",80),("Berlioz",107)],[(None,"señala"),("secreto","susto"),("Niccolo","explica"),("cien","festeja"),("Berlioz","explica"),("Sabias","señala")],
 [("Niccolo","compuso","LA TOCABA","EN PRIVADO"),("compuso","Berlioz","MÁS DE 100 PIEZAS","PARA GUITARRA"),("Berlioz","Sabias","UNA QUEDÓ FIRMADA","POR LOS DOS")],
 ("Sabias","¿Sabías que","tocaba las dos?"),"izq","fundido","notas","""
    P.tit(tp, w, "PAGANINI", AC)
    k = P.ida_vuelta(t, 1.0, 0.5)
    tp.rect(35, 88, 445, 345, fill=(30, 52, 42), outline=TIZA, w=4, r=8)

    def violin(x, y, s, al):
        c = (170, 84, 36)
        for dy, r in ((38, 42), (-30, 33)):
            tp.circle(x, y + dy * s, r * s, fill=c, outline=(60, 26, 12), w=4)
        tp.rect(x - 20 * s, y - 14 * s, x + 20 * s, y + 18 * s, fill=c)
        tp.rect(x - 8 * s, y - 142 * s, x + 8 * s, y + 10 * s, fill=(36, 22, 16), outline=(176, 128, 84), w=3)
        for q in (-1, 1):
            tp.line([(x + q * 17 * s, y - 8 * s), (x + q * 13 * s, y + 4 * s), (x + q * 19 * s, y + 18 * s)], 4, (40, 18, 10))
        b = 34 * math.sin(al * 6)
        tp.line([(x - 90 * s + b, y + 26 * s), (x + 96 * s + b, y - 26 * s)], 6, (240, 225, 190))
    violin(135, 262, 0.95, t)
    guitar(tp, 345, 280, 0.34, 4 * math.sin(t * 2.2), "criolla")
    x = lerp(135, 345, k)
    tp.poly([(x - 15, 93), (x + 15, 93), (x, 115)], fill=(255, 170, 60))
""",size=58,tit="El genio del violín tocaba la guitarra en secreto 🎻🎸",alts=("El secreto de Paganini","Más de cien piezas para guitarra"),
 desc="Niccolò Paganini, el violinista más famoso de su época, también tocaba la guitarra, casi siempre en privado. Escribió más de cien piezas para guitarra sola y le regaló una guitarra a Berlioz, firmada por los dos.",q="¿Sabías que tocaba las dos?",tags="#guitarra #paganini #violin #musicaclasica #curiosidadesdeguitarra")

v(181,"El cajón flamenco es peruano","rojo","folk",
 "Este instrumento parece flamenco de toda la vida… ¡pero es peruano! El cajón nació en la costa del Perú. En los setenta, el guitarrista Paco de Lucía lo escuchó en Lima, quedó fascinado, y se llevó uno a España. Hoy suena en todo el flamenco. ¿Lo tocaste alguna vez?",
 ["PARECE FLAMENCO","Y ES","PERUANO"],"nacio","peruano","¡DE PERÚ!",
 [(None,98),("nacio",92),("Hoy",93)],[(None,"señala"),("peruano","susto"),("nacio","explica"),("Paco","explica"),("llevo","festeja"),("tocaste","señala")],
 [("nacio","Paco","NACIÓ EN LA COSTA","DEL PERÚ"),("Paco","Hoy","PACO DE LUCÍA","LO LLEVÓ A ESPAÑA"),("Hoy","tocaste","HOY SUENA EN","TODO EL FLAMENCO")],
 ("tocaste","¿Lo tocaste","alguna vez?"),"der","barrido","luces","""
    P.tit(tp, w, "EL CAJÓN", AC)
    u = (t * 2.4) % 1
    g = math.exp(-u * 5)
    lado = int(t * 2.4) % 2
    tp.poly([(150, 112), (330, 112), (372, 92), (196, 92)], fill=(214, 150, 90), outline=TINTA, w=4)
    tp.poly([(330, 112), (372, 92), (372, 318), (330, 345)], fill=(140, 84, 44), outline=TINTA, w=4)
    tp.rect(150, 112, 330, 345, fill=(188, 122, 66), outline=TINTA, w=5)
    for i in range(5):
        tp.line([(162, 140 + i * 46), (240, 136 + i * 46), (318, 142 + i * 46)], 3, (160, 98, 50))
    for x, y in ((162, 124), (318, 124), (162, 333), (318, 333)):
        tp.circle(x, y, 5, fill=(90, 54, 30))
    for s in (0, 1):
        on = s == lado
        x, y = 195 + 90 * s, 158 + (0 if on else -52)
        if on:
            for r in (32, 54, 76):
                tp.circle(x, y, r + 22 * u, outline=(255, 215, 130), w=max(1, int(6 * g)))
        tp.circle(x, y, 23, fill=(236, 188, 150), outline=TINTA, w=4)
        for j in range(4):
            tp.line([(x - 16 + j * 11, y + 12), (x - 18 + j * 12, y + 38)], 9, (236, 188, 150))
""",size=58,tit="El cajón flamenco… ¡es peruano! 🇵🇪🎶",alts=("Cómo llegó el cajón al flamenco","El instrumento que Paco de Lucía llevó a España"),
 desc="El cajón nació en la costa del Perú. A fines de los 70, Paco de Lucía lo conoció en Lima, tocado por Caitro Soto, y lo llevó a España. Hoy es parte del flamenco.",q="¿Lo tocaste alguna vez?",tags="#cajonperuano #flamenco #pacodelucia #guitarra #curiosidadesmusicales")

v(182,"Significa pulga saltarina","verde","pop",
 "El nombre de este instrumento significa… ¡pulga saltarina! Eso quiere decir ukelele, en hawaiano. Nació de una guitarrita que llevaron inmigrantes portugueses, en mil ochocientos setenta y nueve. Una teoría dice que los dedos parecían pulgas saltando. ¿Ukelele o guitarra?",
 ["SU NOMBRE","SIGNIFICA","PULGA SALTARINA"],"decir","pulga","¡UNA PULGA!",
 [(None,92),("decir",133),("teoria",131)],[(None,"señala"),("pulga","susto"),("decir","explica"),("portugueses","explica"),("saltando","festeja"),(("guitarra",0,"exact"),"señala")],
 [("decir","portugueses","UKELELE","EN HAWAIANO"),("portugueses","teoria","LLEGÓ EN BARCO","EN 1879"),("teoria",("guitarra",0,"exact"),"DEDOS QUE SALTAN","COMO PULGAS")],
 (("guitarra",0,"exact"),"¿Ukelele","o guitarra?"),"izq","circulo","hojas","""
    P.tit(tp, w, "UKELELE", AC)
    x, y = 150, 268
    for dy, r in ((30, 62), (-36, 47)):
        tp.circle(x, y + dy, r + 5, fill=TINTA)
    tp.rect(x - 15, 92, x + 15, 220, fill=TINTA)
    for dy, r in ((30, 62), (-36, 47)):
        tp.circle(x, y + dy, r, fill=(222, 150, 74))
    tp.rect(x - 11, 96, x + 11, 240, fill=(110, 66, 38))
    tp.circle(x, y - 14, 20, fill=(50, 28, 16))
    tp.rect(x - 24, y + 48, x + 24, y + 58, fill=(70, 40, 24))
    for i in range(4):
        tp.line([(x - 8 + i * 5.4, 98), (x - 8 + i * 5.4, y + 52)], 2, (250, 246, 230))
    for j in range(3):
        u = (t * 1.3 + j * 0.33) % 1
        px, py = 255 + 170 * u, 318 - 130 * math.sin(math.pi * u) - j * 14
        tp.ellipse(px - 15, py - 11, px + 15, py + 11, fill=(96, 52, 30))
        tp.circle(px + 13, py - 6, 8, fill=(96, 52, 30))
        tp.circle(px + 15, py - 8, 3, fill=WHITE)
        for q in (-8, 0, 8):
            tp.line([(px + q, py + 8), (px + q - 6, py + 20)], 3, (96, 52, 30))
    tp.text(345, 350, "¡BOING!", "arialblack", 26, ROJO)
""",size=60,tit="Su nombre significa pulga saltarina 🦟🎶",alts=("De dónde viene la palabra ukelele","La guitarrita que llegó a Hawái"),
 desc="En hawaiano, ukulele suele traducirse como pulga saltarina. Nació del machete, una guitarrita que llevaron inmigrantes de Madeira a Hawái en 1879. Sobre el porqué del nombre hay varias teorías.",q="¿Ukelele o guitarra?",tags="#ukelele #ukulele #hawaii #guitarra #curiosidadesmusicales")

v(183,"Se llamaba huevos revueltos","azul","pop",
 "Una de las canciones más versionadas del mundo… ¡se llamaba Huevos Revueltos! Paul McCartney soñó la melodía, se despertó, y la tocó en el piano. Como no tenía letra, le cantaba eso. Y preguntó durante semanas si ya existía. Era Yesterday. ¿Alguna vez soñaste una canción?",
 ["ESTE CLÁSICO","SE LLAMABA","HUEVOS REVUELTOS"],"Paul","huevos","¿¡HUEVOS!?",
 [(None,99),("Paul",90),("pregunto",102)],[(None,"señala"),("huevos","susto"),("Paul","explica"),("pregunto","explica"),("Yesterday","festeja"),("sonaste","señala")],
 [("Paul","letra","SOÑÓ LA MELODÍA","COMPLETA"),("letra","pregunto","SIN LETRA, CANTABA","CUALQUIER COSA"),("pregunto","sonaste","CREÍA QUE YA","EXISTÍA")],
 ("sonaste","¿Soñaste alguna","canción?"),"der","fundido","notas","""
    P.tit(tp, w, "HUEVOS REVUELTOS", AC)
    tp.ellipse(70, 232, 360, 340, fill=(52, 56, 70), outline=(26, 28, 38), w=6)
    tp.line([(350, 282), (452, 262)], 22, (26, 28, 38))
    b = 1 + 0.04 * math.sin(t * 5)
    for x, y, r in ((150, 280, 46), (205, 292, 50), (262, 276, 44), (205, 262, 42)):
        tp.ellipse(x - r * 1.15 * b, y - r * 0.62, x + r * 1.15 * b, y + r * 0.62, fill=(255, 238, 190))
    for x, y, r in ((170, 276, 24), (232, 286, 27), (262, 266, 18), (200, 258, 16)):
        tp.ellipse(x - r * 1.2, y - r * 0.7, x + r * 1.2, y + r * 0.7, fill=(255, 200, 60))
    for j in range(3):
        u = (t * 0.5 + j / 3) % 1
        x = 130 + j * 80
        tp.line([(x + 9 * math.sin(k * 0.8 + t * 3), 220 - 90 * u - k * 6) for k in range(7)], 5, (190, 200, 220))
    P.notas(tp, t, 90, 340, 215, 85, 3, ROJO, 0.75)
""",size=58,tit="Este clásico se llamaba Huevos Revueltos 🍳🎶",alts=("La canción que Paul soñó","Yesterday antes de tener letra"),
 desc="Paul McCartney soñó la melodía de Yesterday y, mientras no tenía letra, la llamaba Scrambled Eggs (huevos revueltos). Les preguntó a sus conocidos si la melodía ya existía, porque no creía que fuera suya.",q="¿Alguna vez soñaste una canción?",tags="#thebeatles #yesterday #paulmccartney #historiasdecanciones #curiosidadesmusicales")

v(184,"Se te pegó una canción","violeta","pop",
 "¿Se te pegó una canción y no se va? ¡Masticá chicle! Lo probaron en la Universidad de Reading, en Inglaterra. Al masticar usás los mismos músculos que para hablar, y a tu cabeza le cuesta seguir cantando. Y la canción sonó un tercio menos. ¿Cuál tenés pegada ahora?",
 ["¿SE TE PEGÓ","UNA CANCIÓN?","HACÉ ESTO"],"probaron","chicle","¡CHICLE!",
 [(None,82),("probaron",111),("tercio",83)],[(None,"señala"),("chicle","festeja"),("probaron","explica"),("musculos","explica"),("tercio","festeja"),("Cual","señala")],
 [("probaron","masticar","LO PROBARON EN","UNA UNIVERSIDAD"),("masticar",("cancion",1),"TU CABEZA NO PUEDE","SEGUIR CANTANDO"),(("cancion",1),"Cual","SONÓ UN TERCIO","MENOS")],
 ("Cual","¿Cuál tenés","pegada ahora?"),"izq","persiana","notas","""
    k = 0.5 + 0.5 * math.sin(t * 7)
    P.tit(tp, w, "¡A MASTICAR!", AC)
    tp.circle(180, 218, 108, fill=(255, 205, 120), outline=(60, 30, 50), w=6)
    for x in (142, 208):
        tp.circle(x, 186, 14, fill=(50, 26, 46))
        tp.circle(x + 5, 181, 5, fill=WHITE)
    tp.ellipse(140, 246 - 6 * k, 222, 266 + 14 * k, fill=(120, 30, 60))
    tp.circle(208 + 2, 256, 14 + 26 * ((t * 0.45) % 1), fill=(255, 130, 200), outline=(255, 190, 230), w=4)
    for j in range(3):
        u = (t * 0.6 + j / 3) % 1
        x, y = 318 + 100 * u, 130 + 70 * j - 14 * math.sin(u * 6)
        P.nota(tp, x, y, 1.0 * (1 - 0.6 * u), COLOR if u < 0.5 else (110, 80, 130))
""",size=60,tit="¿Se te pegó una canción? Masticá chicle 🫧🎶",alts=("El truco para sacarte una canción","Ciencia contra la canción pegadiza"),
 desc="En 2015, la Universidad de Reading probó con 98 voluntarios: los que masticaban chicle escuchaban en su cabeza la canción pegadiza cerca de un tercio menos.",q="¿Cuál tenés pegada ahora?",tags="#cancionpegadiza #musica #ciencia #curiosidadesmusicales #guitarra")

v(185,"El colegial del rock","cian","rock",
 "¿Por qué Angus Young toca vestido de colegial? ¡Por su hermana! Antes había probado disfraces de gorila, de Zorro y de Superman. Margaret le propuso el uniforme de la escuela. ¡Y el nombre de la banda también fue idea de ella! ¿Vos de qué te disfrazarías?",
 ["¿POR QUÉ TOCA","VESTIDO DE","COLEGIAL?"],"gorila","hermana","¡LA HERMANA!",
 [(None,103),("gorila",91),("banda",104)],[(None,"señala"),("hermana","festeja"),("gorila","susto"),("Margaret","explica"),("banda","festeja"),("disfrazarias","señala")],
 [("gorila","Margaret","PROBÓ DE GORILA,","ZORRO Y SUPERMAN"),("Margaret","banda","MARGARET LE HIZO","EL UNIFORME"),("banda","disfrazarias","EL NOMBRE AC/DC","TAMBIÉN FUE DE ELLA")],
 ("disfrazarias","¿Vos de qué te","disfrazarías?"),"der","barrido","luces","""
    P.tit(tp, w, "EL UNIFORME", AC)
    m = 3 * math.sin(t * 5)
    az, bl = (40, 56, 120), (246, 246, 250)
    tp.poly([(150, 150), (205, 118), (275, 118), (330, 150), (350, 300), (300, 306), (292, 200), (292, 322), (188, 322), (188, 200), (180, 306), (130, 300)], fill=az, outline=(180, 200, 255), w=4)
    tp.poly([(212, 118), (268, 118), (240, 200)], fill=bl)
    tp.poly([(233, 128), (247, 128), (254 + m, 214), (240 + m, 236), (226 + m, 214)], fill=ROJO)
    for i in range(4):
        tp.line([(230 + m * i / 4, 150 + i * 18), (250 + m * i / 4, 142 + i * 18)], 5, (255, 220, 90))
    tp.rect(262, 226, 284, 250, fill=(255, 220, 90), r=4)
    for y in (250, 284):
        tp.circle(240, y, 7, fill=(255, 220, 90))
    tp.ellipse(196, 78, 284, 118, fill=az, outline=(180, 200, 255), w=4)
    tp.line([(262, 108), (308, 118)], 11, az)
    guitar(tp, 405, 268, 0.33, 8 * math.sin(t * 6), "electrica")
    guitar(tp, 72, 268, 0.33, -8 * math.sin(t * 6), "electrica")
""",size=58,sfx="boom",tit="¿Por qué Angus Young toca vestido de colegial? 🎒⚡",alts=("La idea de la hermana de Angus","Antes del uniforme probó con un gorila"),
 desc="La idea del uniforme de colegio fue de Margaret, la hermana de Angus Young, que también propuso el nombre AC/DC. Antes él había probado con disfraces de gorila, Zorro y Superman.",q="¿Vos de qué te disfrazarías?",tags="#guitarra #acdc #angusyoung #rock #curiosidadesdeguitarra")

v(186,"Dios le pidió una canción","pizarra","folk",
 "En la Biblia, Dios le pidió a Moisés… ¡que escribiera una canción! Está en Deuteronomio treinta y uno. El pueblo iba a entrar a la tierra prometida, y era para que no se olvidaran. Porque lo que cantás, no se te borra. ¿Qué canción te enseñaron de chico?",
 ["DIOS LE PIDIÓ","A MOISÉS","UNA CANCIÓN"],"Deuteronomio","cancion","¡UNA CANCIÓN!",
 [(None,94),("Deuteronomio",123),("cantas",93)],[(None,"señala"),("cancion","festeja"),("Deuteronomio","explica"),("olvidaran","explica"),("cantas","festeja"),("ensenaron","señala")],
 [("Deuteronomio","olvidaran","DEUTERONOMIO 31","VERSÍCULO 19"),("olvidaran","cantas","PARA QUE NADIE","SE OLVIDARA"),("cantas","ensenaron","LO QUE CANTÁS","NO SE BORRA")],
 ("ensenaron","¿Qué canción te","enseñaron?"),"izq","fundido","notas","""
    P.tit(tp, w, "ESCRIBAN ESTA CANCIÓN", AC)
    P.rollo(tp, 80, 105, 330, 330, [])
    k = (t * 0.36) % 1 * 6
    for i in range(6):
        f = max(0, min(1, k - i))
        y = 138 + i * 32
        if f > 0:
            tp.line([(100 + j * 6, y + 5 * math.sin(j * 1.9 + i * 2)) for j in range(int(2 + 33 * f))], 5, (80, 50, 24))
            if f < 1:
                x = 100 + 200 * f
                tp.line([(x, y), (x + 34, y - 58)], 5, (90, 60, 30))
                tp.poly([(x + 16, y - 34), (x + 24, y - 88), (x + 56, y - 98), (x + 40, y - 48)], fill=(250, 246, 235))
    P.notas(tp, t, 370, 440, 330, 100, 3, (255, 170, 60), 0.9)
""",size=60,tit="Dios le pidió que escribiera una canción 📜🎶",alts=("La canción que no había que olvidar","Deuteronomio 31: una canción para recordar"),
 desc="En Deuteronomio 31:19, Dios le dice a Moisés que escriba un cántico y se lo enseñe al pueblo, para que lo recordaran. La canción está completa en el capítulo 32.",q="¿Qué canción te enseñaron de chico?",tags="#biblia #musicacristiana #moises #historiasbiblicas #musica")

v(187,"El código de las trompetas","azul","rock",
 "La Biblia tiene… ¡un código de trompetas! Está en Números diez. Eran dos, de plata. Si sonaban las dos, se juntaba todo el pueblo. Si sonaba una sola, venían los jefes. Y con el toque de alarma, ¡a levantar el campamento! Era como un mensaje de grupo. ¿Lo sabías?",
 ["LA BIBLIA TIENE","UN CÓDIGO DE","TROMPETAS"],"Numeros","codigo","¡UN CÓDIGO!",
 [(None,94),("Numeros",95),("alarma",124)],[(None,"señala"),("codigo","susto"),("Numeros","explica"),("jefes","explica"),("alarma","festeja"),("sabias","señala")],
 [("Numeros","jefes","SI SUENAN LAS DOS,","VIENEN TODOS"),("jefes","alarma","SI SUENA UNA,","VIENEN LOS JEFES"),("alarma","sabias","TOQUE DE ALARMA:","¡EN MARCHA!")],
 ("sabias","¿Lo","sabías?"),"der","barrido","luces","""
    u = t % 3.6
    dos = u < 1.8
    P.tit(tp, w, "¡TODOS!" if dos else "LOS JEFES", AC)
    n = 11 if dos else 3
    for i, y in enumerate((130, 205)):
        on = dos or i == 0
        P.trompeta(tp, 165, y, 0.95, (214, 222, 236) if on else (150, 158, 176), TINTA)
        if on:
            for j in range(3):
                tp.arc(290, y, 18 + j * 24 + 10 * math.sin(t * 9), -34, 34, 6, (255, 190, 60))
    for i in range(n):
        x = 240 + (i - (n - 1) / 2) * (38 if dos else 80)
        b = 5 * abs(math.sin(t * 6 + i))
        tp.circle(x, 288 - b, 13, fill=((225, 90, 70), (70, 150, 220), (90, 180, 110))[i % 3])
        tp.poly([(x - 16, 345), (x + 16, 345), (x + 9, 302 - b), (x - 9, 302 - b)], fill=((225, 90, 70), (70, 150, 220), (90, 180, 110))[i % 3])
""",size=60,sfx="boom",tit="El código de trompetas de la Biblia 🎺📖",alts=("Dos trompetas de plata y un mensaje","Números 10: el grupo de WhatsApp del desierto"),
 desc="Números 10 describe dos trompetas de plata: si sonaban las dos se reunía todo el pueblo, si sonaba una venían los jefes, y con el toque de alarma se movía el campamento.",q="¿Lo sabías?",tags="#biblia #trompetas #historiasbiblicas #musica #curiosidadesbiblicas")

v(188,"Dios también canta","violeta","lofi",
 "¿Sabías que en la Biblia Dios también canta? Está en Sofonías tres, diecisiete. Dice que se alegra por vos con cánticos. Siempre pensamos en cantarle nosotros a Él. Pero en ese versículo es al revés: ¡el que canta es Él! ¿Lo habías leído alguna vez?",
 ["EN LA BIBLIA","DIOS TAMBIÉN","CANTA"],"Sofonias","canta","¡CANTA!",
 [(None,105),("Sofonias",164),("reves",85)],[(None,"señala"),("canta","susto"),("Sofonias","explica"),("alegra","festeja"),("reves","explica"),("leido","señala")],
 [("Sofonias","pensamos","SOFONÍAS 3:17","SE ALEGRA POR VOS"),("pensamos","reves","SIEMPRE LE","CANTAMOS NOSOTROS"),("reves","leido","ACÁ ES AL REVÉS:","CANTA ÉL")],
 ("leido","¿Lo habías","leído?"),"izq","circulo","luces","""
    P.tit(tp, w, "SOFONÍAS 3:17", AC)
    P.rayos(tp, 240, 232, 96, 124, 16, (120, 84, 170), t * 0.6, 9)
    a = 6 * math.sin(t * 1.5)
    for s in (-1, 1):
        tp.poly([(240, 172), (240 + s * 128, 156 + a * 0.4), (240 + s * 128, 296 + a * 0.4), (240, 318)], fill=(250, 244, 226), outline=(90, 50, 30), w=5)
        for i in range(5):
            y = 190 + i * 23
            tp.line([(240 + s * 18, y + 6), (240 + s * 108, y - 4)], 4, (190, 176, 150))
    tp.line([(240, 172), (240, 318)], 6, (90, 50, 30))
    P.notas(tp, t, 130, 350, 225, 142, 5, COLOR, 0.85)
    P.corazon(tp, 240, 250 + 4 * math.sin(t * 5), 26 + 3 * math.sin(t * 5), (235, 70, 110))
""",size=60,tit="En la Biblia, Dios también canta 🎶🙏",alts=("El versículo donde el que canta es Él","Sofonías 3:17"),
 desc="Sofonías 3:17 dice que Dios se alegra por su pueblo con cánticos. Solemos pensar en cantarle nosotros a Él, y ahí es al revés.",q="¿Lo habías leído alguna vez?",tags="#biblia #sofonias #musicacristiana #adoracion #versiculos")

v(189,"El estribillo que suena 26 veces","verde","folk",
 "¿El estribillo más repetido de la Biblia? ¡Suena veintiséis veces! Es el Salmo ciento treinta y seis. Todos los versículos terminan igual: porque para siempre es su misericordia. Se cree que uno cantaba, y el pueblo respondía. ¡Como en un recital de hoy! ¿Qué estribillo cantás siempre?",
 ["EL ESTRIBILLO QUE","SUENA 26 VECES","EN LA BIBLIA"],"Salmo","veintiseis","¡26 VECES!",
 [(None,153),("Salmo",108),("recital",103)],[(None,"señala"),("veintiseis","susto"),("Salmo","explica"),("respondia","festeja"),("recital","festeja"),(("que",1,"exact"),"señala")],
 [("Salmo","cree","SALMO 136: TODOS","TERMINAN IGUAL"),("cree","recital","UNO CANTABA","TODOS RESPONDÍAN"),("recital","cantas","IGUAL QUE EN","UN RECITAL")],
 ("cantas","¿Qué estribillo","cantás siempre?"),"der","persiana","notas","""
    n = min(26, int((t % 6.5) * 5) + 1)
    P.tit(tp, w, "SALMO 136", AC)
    s = 1 + 0.18 * math.exp(-((t * 5) % 1) * 5)
    tp.text(118, 200, str(n), "arialblack", 108 * s, ROJO)
    tp.text(118, 285, "VECES", "arialblack", 34, TINTA)
    for i in range(26):
        x, y = 232 + (i % 6) * 40, 112 + (i // 6) * 54
        on = i < n
        tp.circle(x, y, 15, fill=(35, 130, 50) if on else (214, 222, 210))
        if on:
            P.nota(tp, x - 4, y + 5, 0.32, WHITE)
""",size=58,tit="El estribillo que suena 26 veces en la Biblia 🔁🎶",alts=("El Salmo que se cantaba a coro","Salmo 136: uno canta, todos responden"),
 desc="El Salmo 136 tiene 26 versículos y todos terminan igual: porque para siempre es su misericordia. Se cree que uno cantaba la primera parte y el pueblo respondía con el estribillo.",q="¿Qué estribillo cantás siempre?",tags="#biblia #salmo136 #salmos #musicacristiana #curiosidadesbiblicas")
