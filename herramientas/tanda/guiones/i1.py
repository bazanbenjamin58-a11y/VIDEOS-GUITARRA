v(392,"La radio nació cantando en Nochebuena","azul","epica",
 "¡En Nochebuena de mil novecientos seis, la radio habría tocado música por primera vez! Reginald Fessenden contó que los barcos esperaban puntos y rayas… ¡y de golpe escucharon un violín! Tocó Oh santa noche, y leyó la Biblia: gloria a Dios en las alturas. ¿Vos qué escuchás esta noche?",
 ["LA PRIMERA","MÚSICA EN RADIO,","¡EN NOCHEBUENA!"],"Reginald","seis","¡EN 1906!",
 [(None,105),("golpe",136),("leyo",101)],[(None,"señala"),("seis","susto"),("Reginald","explica"),("golpe","festeja"),("leyo","explica"),("Vos","señala")],
 [("Reginald","golpe","LOS BARCOS ESPERABAN","PUNTOS Y RAYAS"),("golpe","leyo","¡UN VIOLÍN!","OH SANTA NOCHE"),("leyo","Vos","Y LEYÓ LA BIBLIA:","LUCAS 2:14")],
 ("Vos","¿Qué escuchás","esta noche?"),"izq","fundido","luces","""
    P.tit(tp, w, "NOCHEBUENA DE 1906", AC, m=38)
    B, cielo = (18, 22, 44), (22, 32, 78)
    tp.rect(28, 78, 452, 362, fill=cielo)
    for i in range(15):
        tp.circle(46 + (i * 151) % 388, 92 + (i * 67) % 94, 2 + 1.5 * abs(math.sin(t * 2 + i)), fill=(255, 244, 206))
    ax, ay = 392, 112
    for j in range(4):
        u = (t * 0.42 + j / 4) % 1
        r = 20 + 230 * u
        tp.arc(ax, ay, r, 134, 180 + min(16, math.degrees(math.asin(min(1, 26 / r)))), 5, P.lerp3((255, 214, 96), cielo, u))
    tp.poly([(28, 362)] + [(28 + i * 21.2, 316 + 5 * math.sin(i * 0.9 + t * 2.4)) for i in range(21)] + [(452, 362)], fill=(34, 92, 160))
    tp.poly([(300, 362), (326, 316), (376, 300), (452, 296), (452, 362)], fill=(70, 84, 74))
    tp.line([(364, 306), (ax, ay), (420, 304)], 6, (228, 234, 246))
    for k in range(1, 6):
        y = ay + k * 32
        a = (y - ay) * 0.15
        tp.line([(ax - a, y), (ax + a, y)], 4, (228, 234, 246))
    tp.circle(ax, ay, 9, fill=(255, 90, 70) if t % 0.7 < 0.35 else (255, 214, 96))
    b = 4 * math.sin(t * 2.4)
    tp.rect(108, 236 + b, 130, 268 + b, fill=(66, 72, 98), outline=B, w=4)
    tp.rect(80, 262 + b, 156, 296 + b, fill=(242, 238, 226), outline=B, w=4)
    for i in range(3):
        tp.circle(96 + i * 22, 279 + b, 7, fill=(255, 206, 80), outline=B, w=2)
    tp.poly([(48, 294 + b), (204, 294 + b), (184, 338 + b), (68, 338 + b)], fill=(200, 62, 54), outline=B, w=5)
    tp.poly([(28, 362)] + [(28 + i * 13, 340 + 4 * math.sin(i * 0.8 + t * 3)) for i in range(20)] + [(275, 362)], fill=(24, 72, 134))
    tp.poly([(106, 196), (136, 196), (120, 226)], fill=WHITE)
    tp.rect(44, 126, 216, 200, fill=WHITE, r=16)
    if P.paso(t, TT, "x") > 0.5:
        for j in range(3):
            P.nota(tp, 78 + j * 50, 180 + 7 * math.sin(t * 6 + j * 2), 0.74, (214, 60, 50))
    else:
        x = 60
        for j, c in enumerate("..-.-."):
            L = 9 if c == "." else 28
            tp.rect(x, 158, x + L, 170, fill=(30, 60, 150) if (t * 6) % 7 > j else (204, 212, 230), r=5)
            x += L + 11
""",size=66,sfx="magia",tit="La primera música en la radio… ¡fue en Nochebuena! 📻🎻",alts=("El violín que asustó a los barcos","Nochebuena de 1906: la radio cantó"),
 desc="Según contó el propio Reginald Fessenden, la Nochebuena de 1906 transmitió desde Brant Rock, Massachusetts: un disco, Oh santa noche en violín y un pasaje de Lucas 2. Los historiadores todavía lo discuten, porque no quedó registro de los barcos.",q="¿Qué escuchás esta noche?",tags="#nochebuena #navidad #radio #historiadelamusica #curiosidadesdeguitarra",tt={'x': 'de golpe'})

v(393,"El riff que nació medio dormido","naranja","rock",
 "¡El riff más famoso de los Rolling Stones nació medio dormido! Keith Richards guardaba un grabador al lado de la cama. A la mañana siguiente, la cinta estaba terminada. La rebobinó, y ahí estaba el riff de Satisfaction… ¡y después, sus ronquidos! ¿Vos grabás tus ideas?",
 ["ESTE RIFF NACIÓ","MIENTRAS ÉL","¡DORMÍA!"],"Keith","dormido","¡DORMIDO!",
 [(None,120),("siguiente",114),("Satisfaction",103)],[(None,"señala"),("dormido","susto"),("Keith","explica"),("siguiente","explica"),("Satisfaction","festeja"),("Vos","señala")],
 [("Keith","siguiente","UN GRABADOR AL LADO","DE LA CAMA"),("siguiente","Satisfaction","LA CINTA ESTABA","TERMINADA"),("Satisfaction","Vos","PRIMERO, EL RIFF.","DESPUÉS, RONQUIDOS")],
 ("Vos","¿Grabás","tus ideas?"),"der","barrido","notas","""
    P.tit(tp, w, "GRABADO EN LA CAMA", AC, m=38)
    B, pared = (34, 22, 30), (66, 58, 112)
    tp.rect(28, 78, 452, 362, fill=pared)
    tp.rect(28, 326, 452, 362, fill=(120, 80, 52))
    tp.rect(50, 92, 130, 162, fill=(24, 30, 66), outline=(236, 226, 206), w=5)
    tp.circle(94, 122, 16, fill=(255, 240, 190))
    tp.circle(102, 116, 14, fill=(24, 30, 66))
    r = 3 * math.sin(t * 2.2)
    tp.rect(34, 206, 52, 348, fill=(104, 62, 38), outline=B, w=4, r=5)
    tp.rect(272, 272, 288, 348, fill=(104, 62, 38), outline=B, w=4, r=5)
    tp.rect(44, 296, 284, 334, fill=(236, 230, 244), outline=B, w=4, r=8)
    tp.rect(54, 262, 136, 302, fill=WHITE, outline=B, w=4, r=15)
    tp.circle(106, 256, 27, fill=(238, 190, 152), outline=B, w=4)
    tp.poly(P.suave([(78, 262), (76, 240), (92, 224), (116, 224), (134, 238), (118, 240), (100, 238), (88, 252)]), fill=(44, 32, 30))
    for x in (100, 120):
        tp.line([(x - 6, 256), (x, 260), (x + 6, 256)], 3, B)
    tp.ellipse(106, 266, 117, 266 + 8 + 2 * math.sin(t * 2.2), fill=(120, 40, 44))
    tp.poly(P.suave([(112, 304), (126, 282 - r), (170, 258 - r), (230, 262 - r), (276, 284), (284, 304), (276, 330), (124, 330)]), fill=(214, 74, 50), outline=B, w=4)
    tp.rect(306, 286, 440, 350, fill=(140, 90, 56), outline=B, w=4, r=4)
    tp.circle(373, 318, 6, fill=(240, 200, 90))
    tp.rect(312, 212, 434, 288, fill=(208, 212, 222), outline=B, w=4, r=9)
    tp.rect(324, 222, 422, 264, fill=(48, 50, 66), r=7)
    for x in (349, 397):
        tp.circle(x, 243, 16, fill=WHITE)
        for j in range(3):
            q = t * 4 + j * 2.094
            tp.line([(x, 243), (x + 13 * math.cos(q), 243 + 13 * math.sin(q))], 4, (48, 50, 66))
    for j in range(4):
        tp.rect(326 + j * 21, 270, 342 + j * 21, 280, fill=(226, 60, 50) if j == 0 else (110, 116, 132), r=2)
    tp.circle(416, 275, 5, fill=(255, 60, 50) if t % 1 < 0.5 else (120, 40, 40))
    riff = t % 4.6 < 2.5
    for j in range(3):
        u = (t * 0.4 + j / 3) % 1
        c = P.lerp3(WHITE, pared, max(0, u * 1.7 - 0.7))
        tp.text(140 + 46 * u + 8 * math.sin(u * 9), 232 - 112 * u, "Z", "arialblack", 16 + 20 * u, c)
        if not riff:
            tp.text(352 + 50 * u + 8 * math.sin(u * 9), 200 - 92 * u, "Z", "arialblack", 16 + 20 * u, P.lerp3((255, 204, 90), pared, max(0, u * 1.7 - 0.7)))
    if riff:
        P.notas(tp, t * 1.4, 326, 426, 196, 116, 3, (255, 204, 90), 0.85)
""",size=68,sfx="boom",tit="El riff que nació… ¡dormido! 😴🎸",alts=("La cinta tenía un riff y ronquidos","Por qué conviene grabar todo"),
 desc="Keith Richards contó que dejaba un grabador Philips al lado de la cama. Una mañana de 1965 encontró la cinta terminada: estaba el riff de Satisfaction y, después, sus ronquidos.",q="¿Vos grabás tus ideas?",tags="#rollingstones #keithrichards #riff #guitarra #curiosidadesdeguitarra")

v(394,"El micrófono hecho en un tocadiscos","turquesa","blues",
 "¡Este pibe arregló su guitarra con un tocadiscos! A Seymour Duncan, un amigo le rompió el micrófono de la Telecaster. Entonces montó la bobina sobre el plato y, al girar, el alambre se fue enrollando. Hoy sus micrófonos suenan en guitarras de todo el mundo. ¿Vos desarmarías la tuya?",
 ["ARREGLÓ SU","GUITARRA CON UN","TOCADISCOS"],"Seymour","tocadiscos","¡TOCADISCOS!",
 [(None,83),("Entonces",80),("Hoy",88)],[(None,"señala"),("tocadiscos","susto"),("Seymour","explica"),("Entonces","explica"),("Hoy","festeja"),("Vos","señala")],
 [("Seymour","Entonces","SEYMOUR DUNCAN:","MICRÓFONO ROTO"),("Entonces","Hoy","EL PLATO GIRA,","EL ALAMBRE SE ENROLLA"),("Hoy","Vos","SUS MICRÓFONOS HOY","SUENAN EN TODOS LADOS")],
 ("Vos","¿Desarmarías","la tuya?"),"izq","circulo","luces","""
    P.tit(tp, w, "BOBINA CASERA", AC)
    B, cobre = (24, 30, 40), (222, 128, 54)
    tp.rect(42, 88, 338, 356, fill=(168, 108, 62), outline=B, w=5, r=14)
    tp.rect(52, 98, 328, 346, outline=(140, 86, 46), w=3, r=10)
    cx, cy = 176, 224
    tp.circle(cx, cy, 108, fill=(40, 42, 56), outline=B, w=4)
    for k in (0.9, 0.78, 0.66):
        tp.circle(cx, cy, 108 * k, outline=(78, 82, 102), w=2)
    q = t * 3.4
    for j in range(8):
        a = q + j * math.pi / 4
        tp.circle(cx + 101 * math.cos(a), cy + 101 * math.sin(a), 3.4, fill=(214, 218, 228))
    f = P.giro(cx, cy, 1, math.degrees(q))
    g = (t * 0.2) % 1

    def E(L, a):
        return [f(math.copysign(L, math.cos(k)) + a * math.cos(k), a * math.sin(k)) for k in [i * math.pi / 12 + 0.01 for i in range(24)]]
    tp.poly([f(-34, -34), f(34, -34), f(34, 34), f(-34, 34)], fill=(214, 172, 116), outline=B, w=3)
    tp.poly(E(44, 26), fill=(26, 28, 38), outline=B, w=3)
    tp.poly(E(44, 10 + 13 * g), fill=cobre)
    for j in range(3):
        tp.line(E(44, 9 + 13 * g * (j + 1) / 3)[:23], 2, P.lerp3(cobre, (120, 60, 20), 0.45))
    tp.poly(E(44, 9), fill=(38, 40, 52))
    for j in range(6):
        tp.circle(*f(-40 + j * 16, 0), 5, fill=(226, 230, 238))
    a = min(range(24), key=lambda i: -(E(44, 10 + 13 * g)[i][0] + 0.4 * E(44, 10 + 13 * g)[i][1]))
    pa = E(44, 10 + 13 * g)[a]
    tp.line([pa, (396, 292)], 3, cobre)
    tp.rect(372, 262, 440, 272, fill=(214, 172, 116), outline=B, w=3, r=3)
    tp.rect(382, 272, 430, 330, fill=cobre, outline=B, w=3)
    for j in range(5):
        tp.line([(384, 280 + j * 11), (428, 276 + j * 11 + 4 * math.sin(t * 8))], 2, (150, 78, 26))
    tp.rect(372, 330, 440, 340, fill=(214, 172, 116), outline=B, w=3, r=3)
    tp.circle(306, 126, 15, fill=(206, 212, 222), outline=B, w=4)
    tp.line([(306, 126), (310, 262), (298, 300)], 9, (206, 212, 222))
    tp.rect(284, 296, 308, 328, fill=(46, 48, 62), outline=B, w=3, r=4)
    tp.rect(356, 92, 450, 240, fill=(255, 250, 236), outline=B, w=4, r=8)
    tp.text(403, 116, "VUELTAS", "arialblack", 16, TINTA)
    tp.text(403, 158, "%d" % (g * 8000 // 10 * 10), "arialblack", 30, AC)
    for j in range(6):
        tp.rect(372 + j * 11, 222 - 26 * abs(math.sin(t * 5 + j)), 379 + j * 11, 224, fill=AC)
""",size=64,sfx="boom",tit="Arregló su guitarra… ¡con un tocadiscos! 🎶🔧",alts=("El pibe que enrolló su propio micrófono","De un tocadiscos a guitarras de todo el mundo"),
 desc="De adolescente, a Seymour Duncan le rompieron el micrófono de su Telecaster 56. Lo volvió a bobinar usando el plato de un tocadiscos. Años después fundó una de las marcas de micrófonos más conocidas.",q="¿Vos desarmarías la tuya?",tags="#seymourduncan #telecaster #pickups #guitarra #curiosidadesdeguitarra")

v(395,"La guitarra millonaria olvidada en un tren","violeta","pop",
 "¡Se olvidó en un tren la guitarra de los dos mil millones de dólares! Es la de Nile Rodgers. Con ella grabó éxitos de Chic, Bowie y Madonna, y esa música vendió una fortuna. Avisó a los trenes… ¡y a las pocas horas apareció! ¿Vos qué te olvidaste viajando?",
 ["DEJÓ EN EL TREN","LA GUITARRA DE","2.000 MILLONES"],"Nile","tren","¡EN EL TREN!",
 [(None,97),("Bowie",100),("Aviso",134)],[(None,"señala"),("tren","susto"),("Nile","explica"),("Bowie","festeja"),("Aviso","explica"),("Vos","señala")],
 [("Nile","Bowie","NILE RODGERS","Y SU STRATOCASTER"),("Bowie","Aviso","ESA MÚSICA VENDIÓ","2.000 MILLONES"),("Aviso","Vos","EN POCAS HORAS","¡APARECIÓ!")],
 ("Vos","¿Qué te","olvidaste vos?"),"der","persiana","luces","""
    P.tit(tp, w, "¡CHAU, GUITARRA!", AC)
    B = (24, 20, 36)
    tp.rect(28, 78, 452, 362, fill=(255, 176, 120))
    tp.rect(28, 78, 452, 112, fill=(255, 150, 124))
    s = t * 130
    for i in range(5):
        x = 28 + (i * 104 - s * 0.35) % 520 - 48
        if 60 < x < 420:
            tp.poly([(x - 32, 176), (x - 32, 112), (x - 8, 112), (x - 8, 96), (x + 14, 96), (x + 14, 126), (x + 32, 126), (x + 32, 176)], fill=(214, 116, 122))
    tp.rect(28, 262, 452, 300, fill=(92, 78, 104))
    y0 = 1.6 * math.sin(t * 17)
    tp.rect(28, 124 + y0, 452, 262 + y0, fill=(216, 222, 234))
    tp.rect(28, 124 + y0, 452, 138 + y0, fill=(160, 168, 188))
    tp.rect(28, 226 + y0, 452, 240 + y0, fill=(214, 52, 110))
    for x in (34, 316, 392):
        tp.rect(x, 150 + y0, x + 58, 214 + y0, fill=(78, 104, 150), outline=B, w=4, r=8)
        tp.line([(x + 12, 204 + y0), (x + 34, 160 + y0)], 6, (120, 150, 196))
    tp.rect(108, 146 + y0, 300, 218 + y0, fill=(255, 232, 168), outline=B, w=5, r=10)
    guitar(tp, 152, 184 + y0, 0.25, 84, "crema")
    for i in range(6):
        x = 54 + i * 74
        tp.circle(x, 268, 19, fill=(52, 50, 66), outline=B, w=3)
        q = t * 9
        tp.line([(x - 13 * math.cos(q), 268 - 13 * math.sin(q)), (x + 13 * math.cos(q), 268 + 13 * math.sin(q))], 4, (190, 196, 210))
    tp.rect(28, 296, 452, 362, fill=(176, 162, 178))
    tp.rect(28, 296, 452, 304, fill=(255, 214, 90))
    a = 150 + 22 * math.sin(t * 9)
    P.monigote(tp, 372, 358, 0.86, (40, 160, 170), pelo=(30, 24, 30), piel=(150, 98, 66), brazos=(a, 330 - a), boca=0.9)
    for d in (-1, 1):
        tp.line([(372 + d * 34, 246), (372 + d * 46, 232)], 5, B)
    for j in range(3):
        u = (t * 1.6 + j / 3) % 1
        tp.line([(300 - 230 * u, 318 + j * 15), (262 - 230 * u if 262 - 230 * u > 30 else 30, 318 + j * 15)], 5, P.lerp3(WHITE, (176, 162, 178), u))
""",size=66,sfx="boom",tit="Dejó en el tren la guitarra de los 2.000 millones 🚆🎸",alts=("La Strat que casi se pierde para siempre","La guitarra de Chic, Bowie y Madonna"),
 desc="A la Stratocaster de Nile Rodgers le dicen The Hitmaker: se calcula que la música que grabó con ella vendió unos 2.000 millones de dólares. En octubre de 2013 se la olvidó en un tren y la recuperó a las pocas horas.",q="¿Vos qué te olvidaste viajando?",tags="#nilerodgers #stratocaster #guitarra #musica #curiosidadesdeguitarra")

v(396,"La guitarra que Prince tiró al aire","violeta","rock",
 "¡Esta guitarra voló por el aire y nadie la vio caer! Fue en dos mil cuatro, en el homenaje a George Harrison. Prince tocó un solo increíble, tiró la guitarra para arriba… ¡y desapareció! Se fue caminando como si nada. Cuentan que la atajó su asistente. ¿Viste ese video?",
 ["TIRÓ SU GUITARRA","AL AIRE Y NADIE","LA VIO CAER"],"Fue","caer","¿DÓNDE ESTÁ?",
 [(None,91),("Prince",103),("Cuentan",86)],[(None,"señala"),("caer","susto"),("Fue","explica"),("Prince","festeja"),("Cuentan","explica"),("Viste","señala")],
 [("Fue","Prince","HOMENAJE A GEORGE","HARRISON, 2004"),("Prince","Cuentan","PRINCE LA TIRÓ","Y SE FUE CAMINANDO"),("Cuentan","Viste","DICEN QUE LA ATAJÓ","SU ASISTENTE")],
 ("Viste","¿Viste","ese video?"),"izq","circulo","luces","""
    P.tit(tp, w, "¿DÓNDE CAYÓ?", AC)
    B = (20, 14, 34)
    tp.rect(28, 78, 452, 362, fill=(44, 26, 82))
    for x, d in ((90, 70), (390, -70)):
        tp.poly([(x - 14, 78), (x + 14, 78), (x + d + 60, 336), (x + d - 60, 336)], fill=(62, 38, 112))
    tp.poly([(204, 78), (276, 78), (352, 336), (128, 336)], fill=(104, 66, 176))
    tp.rect(28, 330, 452, 362, fill=(120, 74, 56))
    tp.rect(28, 326, 452, 334, fill=(255, 190, 90))
    u = (t % 3.4) / 3.4
    x = 170 + 210 * smooth(max(0, (u - 0.3) / 0.7))
    tira = u < 0.26
    P.monigote(tp, x, 346, 0.98, (150, 60, 190), pelo=(26, 20, 26), piel=(178, 120, 84), brazos=(165, 195) if tira else (16 + 14 * math.sin(t * 9), 16 - 14 * math.sin(t * 9)))
    tp.ellipse(x - 34, 206, x + 34, 222, fill=(206, 40, 60), outline=B, w=3)
    tp.poly([(x - 20, 212), (x - 17, 190), (x + 17, 190), (x + 20, 212)], fill=(206, 40, 60), outline=B, w=3)
    if u < 0.5:
        k = u / 0.5
        guitar(tp, 238 + 6 * k, 236 - 116 * smooth(k), 0.30 * (1 - 0.86 * k), 420 * k, "electrica")
    else:
        k = min(1, (u - 0.5) / 0.12)
        for j, dx in enumerate((-64, 0, 64)):
            s = 40 * k + 5 * math.sin(t * 7 + j)
            if s > 6:
                tp.text(238 + dx, 134 + (10 if j != 1 else 0), "?", "arialblack", s, (255, 220, 90))
    for j in range(5):
        q = (t * 0.7 + j * 0.2) % 1
        tp.circle(240 + 80 * math.sin(j * 2.1), 100 + 210 * q, 3, fill=(190, 150, 240))
""",size=66,sfx="magia",tit="Tiró la guitarra al aire… ¡y nadie la vio caer! 😳🎸",alts=("El truco de magia de Prince","El solo de 2004 que nadie olvida"),
 desc="En 2004, durante While My Guitar Gently Weeps en el Salón de la Fama del Rock, Prince cerró su solo tirando la guitarra para arriba. En el video no se la ve caer; según contaron, la atajó un asistente.",q="¿Viste ese video?",tags="#prince #solodeguitarra #guitarra #rock #curiosidadesdeguitarra")

v(397,"Se vengó de la aerolínea con una canción","azul","folk",
 "¡Una aerolínea le rompió la guitarra, y él se vengó con una canción! Dave Carroll reclamó meses, y le dijeron que no. Entonces escribió United rompe guitarras, y la subió a internet. ¡Un millón de vistas en cuatro días! Ahí sí lo llamaron para disculparse. ¿Te pasó algo así?",
 ["LE ROMPIERON LA","GUITARRA Y SE","VENGÓ CANTANDO"],"Dave","cancion","¡VENGANZA!",
 [(None,109),("Entonces",82),("millon",89)],[(None,"señala"),("cancion","susto"),("Dave","explica"),("Entonces","explica"),("millon","festeja"),("Te paso","señala")],
 [("Dave","Entonces","RECLAMÓ MESES:","LE DIJERON QUE NO"),("Entonces","millon","ESCRIBIÓ UNA CANCIÓN","Y LA SUBIÓ"),("millon","Te paso","1 MILLÓN DE VISTAS","EN 4 DÍAS")],
 ("Te paso","¿Te pasó","algo así?"),"der","barrido","notas","""
    P.tit(tp, w, "SE HIZO VIRAL", AC)
    B = (22, 28, 48)
    tp.rect(44, 80, 436, 300, fill=B, r=18)
    tp.rect(56, 92, 424, 288, fill=(150, 206, 246))
    for i, (x, y) in enumerate(((110, 128), (330, 146), (214, 112))):
        x += 12 * math.sin(t * 0.7 + i)
        for dx, r in ((-16, 11), (0, 16), (17, 12)):
            tp.circle(x + dx, y, r, fill=WHITE)
    u = (t * 0.24) % 1
    x, y = 120 + 230 * u, 150 - 24 * math.sin(math.pi * u)
    tp.poly([(x - 48, y), (x - 62, y - 26), (x - 48, y - 26), (x - 30, y - 6)], fill=(40, 90, 190))
    tp.poly(P.suave([(x - 52, y), (x - 40, y - 10), (x + 30, y - 11), (x + 52, y), (x + 30, y + 10), (x - 40, y + 8)]), fill=WHITE, outline=B, w=3)
    tp.poly([(x - 6, y + 2), (x + 14, y + 2), (x - 14, y + 26), (x - 26, y + 26)], fill=(190, 200, 216), outline=B, w=3)
    for j in range(5):
        tp.circle(x - 22 + j * 12, y - 3, 2.6, fill=(40, 90, 190))
    tp.rect(56, 250, 424, 288, fill=(128, 134, 146))
    for j in range(4):
        tp.rect(74 + j * 92, 267, 122 + j * 92, 272, fill=(240, 240, 232))
    P.monigote(tp, 240, 284, 0.94, (206, 74, 60), brazos=(52, 58), boca=abs(math.sin(t * 8)))
    f = P.giro(240, 218, 1, -8)
    for a, r in ((-14, 25), (17, 19)):
        tp.circle(*f(a, 0), r + 3, fill=B)
    for a, r in ((-14, 25), (17, 19)):
        tp.circle(*f(a, 0), r, fill=(226, 158, 82))
    tp.circle(*f(8, 0), 8, fill=(70, 40, 24))
    tp.line([f(-24, -10), f(-24, 10)], 5, (70, 40, 24))
    g = P.giro(*f(34, -2), 1, 34 + 10 * math.sin(t * 5))
    tp.poly([g(0, -7), g(8, -2), g(4, 3), g(10, 8), g(62, 7), g(64, 10), g(84, 10), g(84, -10), g(64, -10), g(62, -6), g(6, -7)], fill=(110, 68, 40), outline=B, w=3)
    for j in range(3):
        tp.line([f(34 + 4 * j, -8 + 6 * j), g(6 + 5 * j, 12 + 9 * j)], 2, (226, 230, 238))
    n = min(1.0, ((t * 0.3) % 1.4))
    if TT:
        n = 1 if t < TT["d"] - 0.1 else max(0, min(1, (t - TT["s"]) / max(0.4, TT["m"] - TT["s"])))
    tp.rect(44, 310, 436, 322, fill=(214, 222, 236), r=6)
    tp.rect(44, 310, 52 + 384 * n, 322, fill=ROJO, r=6)
    tp.text(240, 345, "{:,} VISTAS".format(int(1000000 * n)).replace(",", "."), "arialblack", 29, TINTA)
""",size=66,sfx="boom",tit="Le rompieron la guitarra y se vengó cantando ✈️🎸",alts=("La canción que le ganó a una aerolínea","1 millón de vistas en 4 días"),
 desc="En 2008 a Dave Carroll le rompieron su guitarra Taylor en un vuelo y le negaron el reclamo. En julio de 2009 subió la canción United Breaks Guitars: un millón de vistas en cuatro días.",q="¿Te pasó algo así?",tags="#guitarra #musicos #viajes #historiasdemusica #curiosidadesdeguitarra",tt={'d': 'Dave', 's': 'la subio', 'm': 'millon'})

v(398,"Cincuenta años sin hacer un solo","oro","blues",
 "¡Cincuenta años en la misma banda, y casi nunca hizo un solo! Freddie Green tocaba la guitarra con Count Basie. Nada de lucirse: cuatro golpes por compás, parejos como un reloj. Por eso lo llamaban Míster Ritmo. ¿Vos sos más de ritmo o de solos?",
 ["50 AÑOS TOCANDO","Y CASI NUNCA","HIZO UN SOLO"],"Freddie","nunca","¿NUNCA?",
 [(None,91),("Nada",146),("Por eso",130)],[(None,"señala"),("nunca","susto"),("Freddie","explica"),("Nada","explica"),("Por eso","festeja"),("Vos","señala")],
 [("Freddie","Nada","FREDDIE GREEN,","CON COUNT BASIE"),("Nada","Por eso","4 GOLPES POR COMPÁS","COMO UN RELOJ"),("Por eso","Vos","LE DECÍAN","MÍSTER RITMO")],
 ("Vos","¿Sos de ritmo","o de solos?"),"izq","persiana","luces","""
    P.tit(tp, w, "EL RELOJ DE LA BANDA", AC, m=36)
    B = (24, 18, 14)
    k = int(t * 2.5) % 4
    f = (t * 2.5) % 1
    cx, cy = 142, 200
    tp.rect(cx - 11, cy - 116, cx + 11, cy - 92, fill=(214, 160, 60), r=4)
    tp.circle(cx, cy, 100, fill=(214, 160, 60))
    tp.circle(cx, cy, 88, fill=(252, 246, 230))
    for i in range(12):
        a = i * math.pi / 6
        tp.line([(cx + 78 * math.cos(a), cy + 78 * math.sin(a)), (cx + 84 * math.cos(a), cy + 84 * math.sin(a))], 4, (150, 130, 100))
    for i in range(4):
        a = math.radians(-90 + i * 90)
        x, y = cx + 57 * math.cos(a), cy + 57 * math.sin(a)
        if i == k:
            tp.circle(x, y, 20 + 5 * (1 - f), fill=(224, 70, 44))
        tp.text(x, y, str(i + 1), "arialblack", 27, WHITE if i == k else B)
    a = math.radians(-90 + 90 * (k - 1 + smooth(min(1, f * 5))))
    tp.line([(cx - 12 * math.cos(a), cy - 12 * math.sin(a)), (cx + 36 * math.cos(a), cy + 36 * math.sin(a))], 7, B)
    tp.circle(cx, cy, 9, fill=(224, 70, 44))
    guitar(tp, 346, 244, 0.35, 12, "acustica")
    y = 214 + 62 * min(1, f * 3)
    if f < 0.6:
        for j in range(3):
            tp.arc(338, 232, 48 + j * 13 + 20 * f, 150, 210, 4, P.lerp3(AC, (32, 27, 20), f / 0.6))
        P.pua(tp, 316, y, 0.42, (255, 246, 226), ang=100)
    for i in range(4):
        x = 84 + i * 104
        on = i == k
        c = AC if on else (104, 92, 70)
        g = 13 if on else 9
        tp.line([(x - 13, 354), (x + 13, 322)], g, c)
        tp.circle(x + 34, 340, 4, fill=(104, 92, 70)) if i < 3 else None
""",size=68,sfx="boom",tit="50 años tocando… ¡y casi sin un solo! ⏱️🎸",alts=("El guitarrista que era un reloj","Míster Ritmo: el arte de acompañar"),
 desc="Freddie Green tocó en la orquesta de Count Basie desde 1937 hasta 1987. Casi nunca hizo solos: marcaba los cuatro tiempos en una guitarra acústica archtop y sostenía a toda la banda.",q="¿Vos sos más de ritmo o de solos?",tags="#jazz #countbasie #guitarraritmica #guitarra #curiosidadesdeguitarra")

v(399,"El himno que se llama como un desodorante","lima","rock",
 "¡El himno de Nirvana se llama como un desodorante! Una amiga de Kurt Cobain escribió en su pared: Kurt huele a Teen Spirit. Él pensó que era una frase rebelde, y la usó de título. Meses después se enteró: ¡era el desodorante de su novia! ¿Vos lo sabías?",
 ["EL HIMNO DE","NIRVANA ES… ¡UN","DESODORANTE!"],"amiga","desodorante","¡DESODORANTE!",
 [(None,141),("penso",96),("Meses",103)],[(None,"señala"),("desodorante","susto"),("amiga","explica"),("penso","explica"),("Meses","festeja"),("Vos","señala")],
 [("amiga","penso","EN SU PARED DECÍA:","KURT HUELE A…"),("penso","Meses","ÉL CREYÓ QUE ERA","UNA FRASE REBELDE"),("Meses","Vos","ERA EL DESODORANTE","DE SU NOVIA")],
 ("Vos","¿Vos","lo sabías?"),"der","circulo","luces","""
    u = P.paso(t, TT, "x")
    P.tit(tp, w, "¿FRASE REBELDE?" if u < 0.5 else "¡ERA UNA MARCA!", AC, m=40)
    B = (22, 20, 26)
    tp.rect(28, 78, 452, 362, fill=(74, 48, 48))
    for r in range(8):
        y = 82 + r * 35
        for j in range(7):
            x0 = 28 + j * 72 - (36 if r % 2 else 0)
            a, b = max(31, x0 + 3), min(449, x0 + 69)
            if b - a > 8:
                c = 8 * ((r * 5 + j * 3) % 4)
                tp.rect(a, y, b, min(y + 31, 359), fill=(150 - c, 84 - c, 72 - c // 2), r=3)
    col = (240, 244, 236)
    for i, (s, x, y, m) in enumerate((("KURT", 126, 132, 62), ("HUELE A", 158, 206, 52), ("TEEN SPIRIT", 188, 280, 44))):
        n = len(s) if t > 0.2 else 0
        tp.text(x + 3, y + 4, s[:n], "arialblack", m, B)
        tp.text(x, y, s[:n], "arialblack", m, col)
        for j in range(3):
            xx = x - 60 + j * 52
            L = 12 + 10 * ((i + j) % 3) + 5 * math.sin(t + i + j)
            tp.line([(xx, y + m * 0.34), (xx, y + m * 0.34 + L)], 5, col)
    if u > 0.05:
        X, Y = 366, 216
        f = P.giro(X, Y, u, -8 + 4 * math.sin(t * 5))

        def R(a, b, c, d, fill, r=0):
            tp.poly(P.suave([f(a, b), f(c, b), f(c, d), f(a, d)], 4) if r else [f(a, b), f(c, b), f(c, d), f(a, d)], fill=fill, outline=B, w=4)
        R(-38, -96, 38, -30, (250, 250, 244), 1)
        R(-46, -46, 46, 96, (255, 130, 190))
        R(-46, 96, 46, 116, (120, 60, 160))
        R(-46, -14, 46, 58, (250, 250, 250))
        if u > 0.6:
            tp.text(X, Y + 12 * u, "TEEN", "arialblack", 24 * u, (120, 60, 160))
            tp.text(X, Y + 36 * u, "SPIRIT", "arialblack", 20 * u, (214, 50, 130))
            for j in range(3):
                q = (t * 0.8 + j / 3) % 1
                tp.circle(X - 30 + j * 30 + 8 * math.sin(q * 6), Y - 98 - 26 * q, 5 + 5 * q, fill=P.lerp3((255, 214, 236), (150, 84, 72), q))
""",size=66,sfx="boom",tit="El himno de Nirvana es… ¡un desodorante! 🧴🎸",alts=("Kurt Cobain no sabía de dónde salía el título","La pared que le puso nombre a un himno"),
 desc="Kathleen Hanna escribió Kurt smells like Teen Spirit en la pared de Kurt Cobain. Él lo tomó como un lema rebelde y lo usó de título. Después supo que Teen Spirit era una marca de desodorante.",q="¿Vos lo sabías?",tags="#nirvana #kurtcobain #grunge #guitarra #curiosidadesdeguitarra",tt={'x': 'era el desodorante'})
