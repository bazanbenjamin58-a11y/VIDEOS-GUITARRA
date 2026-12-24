v(464,"El romano que descubrió que cantaban","lacre","epica",
 "¡Un gobernador romano investigó a los cristianos, y descubrió que cantaban! Plinio le escribió al emperador Trajano, cerca del año ciento doce. Contaba que se juntaban antes del amanecer, y le cantaban himnos a Cristo. ¡Es una de las noticias más antiguas sobre ellos! ¿Cantarías a esa hora?",
 ["UN ROMANO LOS","ESPIÓ… ¡Y ELLOS","CANTABAN!"],"Plinio","cantaban","¡CANTABAN!",
 [(None,95),("Trajano",129),("amanecer",122)],[(None,"señala"),("cantaban","susto"),("Plinio","explica"),("Trajano","explica"),("himnos","festeja"),("Cantarias","señala")],
 [("Plinio","juntaban","CARTA A TRAJANO,","CERCA DEL AÑO 112"),("juntaban","noticias","HIMNOS A CRISTO","ANTES DEL AMANECER"),("noticias","Cantarias","DE LAS NOTICIAS","MÁS ANTIGUAS")],
 ("Cantarias","¿Cantarías","a esa hora?"),"izq","fundido","luces","""
    P.tit(tp, w, "INFORME SECRETO", AC, m=38)
    B = (58, 32, 18)
    al = 0.5 + 0.5 * math.sin(t * 0.8)
    tp.rect(40, 84, 440, 356, fill=(48, 50, 96))
    for i in range(6):
        tp.rect(40, 188 + i * 12, 440, 201 + i * 12, fill=P.lerp3((48, 50, 96), (250, 160, 100), (i + 1) / 7 * (0.6 + 0.4 * al)))
    for i in range(12):
        tp.circle(56 + (i * 131) % 376, 94 + (i * 43) % 70, 1.8, fill=(230, 230, 250))
    tp.poly([(40, 262), (150, 236), (260, 254), (360, 230), (440, 250), (440, 300), (40, 300)], fill=(70, 60, 90))
    tp.rect(40, 292, 440, 356, fill=(110, 86, 80))
    cx, cy = 312, 318
    for r in (76, 58, 40):
        tp.circle(cx, 292, r, fill=P.lerp3((90, 74, 88), (255, 200, 110), (90 - r) / 74 * (0.75 + 0.15 * math.sin(t * 7))))
    tp.rect(40, 292, 440, 356, fill=(110, 86, 80))
    for k, (x, y, e, ro, pe) in enumerate(((258, 322, 0.92, (150, 70, 60), (60, 40, 30)), (372, 322, 0.92, (70, 110, 110), (40, 30, 28)), (296, 312, 0.88, (190, 150, 90), (120, 80, 50)), (336, 312, 0.88, (100, 80, 130), (190, 180, 170)), (228, 344, 1.0, (90, 100, 60), (30, 24, 22)), (404, 344, 1.0, (170, 110, 60), (80, 50, 36)))):
        yy = y - 2 * abs(math.sin(t * 3 + k))
        tp.poly(P.suave([(x - 17 * e, yy - 46 * e), (x + 17 * e, yy - 46 * e), (x + 22 * e, y + 8), (x - 22 * e, y + 8)], 4), fill=ro, outline=B, w=3)
        tp.circle(x, yy - 62 * e, 16 * e, fill=(226, 180, 140), outline=B, w=3)
        tp.poly(P.suave([(x - 17 * e, yy - 62 * e), (x - 13 * e, yy - 78 * e), (x + 13 * e, yy - 78 * e), (x + 17 * e, yy - 62 * e), (x, yy - 71 * e)]), fill=pe)
        tp.ellipse(x - 5, yy - 58 * e, x + 5, yy - 55 * e + 6 * abs(math.sin(t * 5 + k * 0.7)), fill=(140, 40, 40))
        for d in (-6, 6):
            tp.circle(x + d * e, yy - 64 * e, 2, fill=B)
    tp.ellipse(292, 334, 332, 350, fill=(190, 110, 60), outline=B, w=3)
    tp.poly(P.suave([(306, 336), (303, 322), (312 + 3 * math.sin(t * 9), 306), (321, 322), (318, 336)]), fill=(255, 210, 90), outline=(230, 120, 40), w=3)
    P.notas(tp, t, 236, 400, 236, 120, 5, (255, 226, 150), 0.75)
    tp.rect(118, 100, 160, 336, fill=(226, 214, 196), outline=B, w=4)
    for d in (128, 139, 150):
        tp.line([(d, 118), (d, 324)], 3, (190, 176, 156))
    tp.rect(108, 88, 170, 112, fill=(240, 230, 212), outline=B, w=4, r=3)
    tp.rect(108, 324, 170, 348, fill=(240, 230, 212), outline=B, w=4, r=3)
    a = 5 * math.sin(t * 1.7)
    x, y = 92 + a, 196
    tp.poly(P.suave([(x - 22, y + 24), (x + 18, y + 24), (x + 22, 348), (x - 32, 348)], 4), fill=(250, 246, 238), outline=B, w=4)
    tp.poly([(x + 14, y + 26), (x - 24, y + 90), (x - 30, y + 70), (x - 4, y + 24)], fill=(180, 40, 50), outline=B, w=3)
    tp.circle(x, y, 23, fill=(236, 196, 160), outline=B, w=4)
    tp.poly(P.suave([(x - 24, y - 2), (x - 18, y - 22), (x + 8, y - 24), (x + 20, y - 12), (x + 2, y - 12), (x - 14, y - 2)]), fill=(120, 100, 84), outline=B, w=2)
    for j in range(4):
        tp.ellipse(x - 21 + j * 9, y - 22 - (j % 2) * 4, x - 11 + j * 9, y - 12 - (j % 2) * 4, fill=(110, 160, 80), outline=(50, 90, 40), w=2)
    tp.circle(x + 12, y - 1, 3.4, fill=B)
    tp.line([(x + 5, y - 10), (x + 17, y - 8)], 3, B)
    tp.poly([(46, 268), (110, 262), (112, 318), (50, 324)], fill=(255, 246, 220), outline=B, w=3)
    n = int(t * 3) % 6
    for i in range(min(n, 4)):
        tp.line([(56, 278 + i * 11), (100, 274 + i * 11)], 3, (120, 90, 60))
    m = 3 * math.sin(t * 14)
    tp.line([(84 + m, 296), (104 + m, 256)], 4, (90, 110, 160))
""",size=62,sfx="magia",tit="Un romano los investigó… y descubrió que cantaban 📜🎶",alts=("La carta más antigua sobre los cristianos que cantan","Himnos antes del amanecer"),
 desc="Cerca del año 112, Plinio el Joven le escribió al emperador Trajano que los cristianos se reunían un día fijo antes del amanecer y le cantaban himnos a Cristo «como a un dios». Es una de las referencias más antiguas a ellos fuera de la Biblia.",q="¿Cantarías a esa hora?",tags="#historia #cristianos #himnos #biblia #curiosidadesdeguitarra")

v(465,"El cuerno que inventó la palabra jubileo","naranja","folk",
 "¡La palabra jubileo salió de un cuerno de carnero! En Levítico, cada cincuenta años se tocaba el cuerno por todo el país: se devolvían las tierras, y los esclavos quedaban libres. A ese cuerno le decían yobel. ¡De ahí viene jubileo! ¿Qué deuda te gustaría que te perdonen?",
 ["ESTE CUERNO","BORRABA TODAS","LAS DEUDAS"],"Levitico","cuerno","¡UN CUERNO!",
 [(None,164),("tierras",94),("yobel",153)],[(None,"señala"),("cuerno","susto"),("Levitico","explica"),("libres","festeja"),("yobel","explica"),("Que deuda","señala")],
 [("Levitico","devolvian","LEVÍTICO 25:","CADA 50 AÑOS"),("devolvian","yobel","TIERRAS DEVUELTAS","Y ESCLAVOS LIBRES"),("yobel","Que deuda","YOBEL:","CUERNO DE CARNERO")],
 ("Que deuda","¿Qué deuda te","perdonarían?"),"der","barrido","luces","""
    P.tit(tp, w, "YOBEL = JUBILEO", AC, m=39)
    B = (62, 34, 18)
    tp.rect(28, 80, 452, 362, fill=(255, 226, 160))
    P.rayos(tp, 316, 170, 60, 116 if False else 86, 16, (255, 240, 200), t * 0.4, 14)
    tp.poly([(28, 300), (120, 268), (220, 292), (330, 262), (452, 290), (452, 362), (28, 362)], fill=(232, 178, 104))
    s = 1 + 0.03 * math.sin(t * 9)
    g = P.giro(180, 246, s * 0.9, -4)
    ext = [(-128, 58), (-96, 66), (-52, 58), (-8, 36), (30, 0), (56, -42), (72, -74)]
    inn = [(126, -94), (104, -44), (72, 10), (30, 54), (-24, 84), (-84, 90), (-126, 74)]
    tp.poly([g(*p) for p in P.suave([(-130, 60), (-96, 66), (-52, 58), (-8, 36), (30, 0), (56, -42), (70, -78)], 9)[:49]] + [g(*p) for p in P.suave([(128, -96), (106, -44), (72, 12), (30, 54), (-24, 84), (-84, 90), (-130, 76)], 9)[:49]], fill=(196, 146, 92), outline=B, w=5)
    for k in range(8):
        a, b_ = ext[min(6, k * 6 // 7)], inn[6 - min(6, k * 6 // 7)]
    for (a, b_), (c, d) in (((-92, 66), (-88, 90)), ((-50, 58), (-28, 84)), ((-8, 37), (28, 55)), ((28, 2), (71, 12)), ((52, -36), (102, -38))):
        tp.line([g(a, b_), g((a + c) / 2 + 5, (b_ + d) / 2 + 4), g(c, d)], 4, (150, 104, 60))
    z = P.giro(*g(99, -87), s, -8 - 10)
    tp.poly([z(32 * math.cos(math.radians(q)), 13 * math.sin(math.radians(q))) for q in range(0, 360, 15)], fill=(90, 54, 34), outline=B, w=4)
    tp.circle(*g(-130, 68), 9, fill=(236, 206, 150), outline=B, w=4)
    mx, my = g(104, -100)
    for j in range(3):
        u = (t * 0.9 + j / 3) % 1
        tp.arc(mx, my + 8, 20 + 34 * u, -84, 0, 8 * (1 - u) + 2, P.lerp3(AC, (255, 226, 160), u))
    c = (t % 3) / 3
    ab = smooth(min(1, max(0, (t - TT["a"]) / 0.5 if TT else (c - 0.35) / 0.2)))
    c = 0 if TT and not 0 < t - TT["a"] < 1.3 else 0.5 if TT else c
    for k, d in enumerate((-1, 1)):
        x, y = 330 + d * (24 + 34 * ab), 306 - 20 * math.sin(math.pi * ab) + 14 * ab
        q = P.giro(x, y, 1, d * 50 * ab)
        tp.circle(*q(0, 0), 23, outline=B, w=15)
        tp.circle(*q(0, 0), 23, outline=(150, 156, 172), w=8)
        for i in range(1, 3):
            tp.ellipse(q(d * (18 + i * 17), 0)[0] - 12, q(d * (18 + i * 17), 0)[1] - 7, q(d * (18 + i * 17), 0)[0] + 12, q(d * (18 + i * 17), 0)[1] + 7, outline=B, w=7)
            tp.ellipse(q(d * (18 + i * 17), 0)[0] - 11, q(d * (18 + i * 17), 0)[1] - 6, q(d * (18 + i * 17), 0)[0] + 11, q(d * (18 + i * 17), 0)[1] + 6, outline=(176, 182, 196), w=3)
    if 0 < ab < 1 or 0.4 < c < 0.7:
        P.rayos(tp, 330, 300, 12, 36, 10, (255, 250, 230), 0, 6)
    tp.rect(40, 92, 148, 156, fill=WHITE, outline=B, w=4, r=10)
    tp.text(94, 113, "CADA", "arialblack", 16, B)
    tp.text(94, 137, "50 AÑOS", "arialblack", 17.5, AC)
""",size=66,sfx="boom",tit="El cuerno que borraba todas las deudas 📯",alts=("De dónde salió la palabra jubileo","Cada cincuenta años sonaba la libertad"),
 desc="En Levítico 25, cada cincuenta años sonaba el cuerno por todo Israel: las tierras volvían a sus dueños y los esclavos quedaban libres. La palabra jubileo viene del hebreo yobel, el cuerno de carnero.",q="¿Qué deuda te gustaría que te perdonen?",tags="#jubileo #levitico #biblia #shofar #curiosidadesdeguitarra",tt={'a': 'libres'})

v(466,"El rey que no quiso música","violeta","lofi",
 "¡Un rey apagó la música por una noche entera! Daniel estaba en el foso de los leones, y Darío no podía dormir. No quiso comer, ni oír instrumentos. A la mañana salió corriendo… ¡y Daniel estaba vivo! ¿A vos la preocupación también te apaga la música?",
 ["ESTE REY APAGÓ","LA MÚSICA POR","UNA NOCHE"],"Daniel","musica","¡SILENCIO!",
 [(None,154),("dormir",150),("corriendo",151)],[(None,"señala"),("musica","susto"),("Daniel","explica"),("dormir","explica"),("vivo","festeja"),("A vos","señala")],
 [("Daniel","quiso","DANIEL 6: EN EL","FOSO DE LOS LEONES"),("quiso","corriendo","SIN COMIDA, SIN","SUEÑO, SIN MÚSICA"),("corriendo","A vos","¡DANIEL","ESTABA VIVO!")],
 ("A vos","¿A vos te","pasa igual?"),"izq","circulo","luces","""
    P.tit(tp, w, "NOCHE SIN MÚSICA", AC, m=38)
    B = (20, 14, 36)
    tp.rect(34, 82, 446, 360, fill=(50, 38, 88))
    for i in range(6):
        for j in range(3):
            tp.rect(34 + i * 69 + (34 if j % 2 else 0), 82 + j * 40, min(446, 102 + i * 69 + (34 if j % 2 else 0)), 122 + j * 40, outline=(62, 48, 104), w=2) if 34 + i * 69 + (34 if j % 2 else 0) < 440 else None
    tp.rect(48, 96, 140, 206, fill=(24, 26, 64), outline=(206, 150, 80), w=6, r=40)
    tp.circle(106, 132, 15, fill=(255, 244, 206))
    for x, y in ((70, 126), (82, 164), (118, 176)):
        tp.circle(x, y, 2.4, fill=(230, 230, 255))
    tp.rect(34, 322, 446, 360, fill=(70, 46, 70))
    tp.rect(150, 246, 172, 344, fill=(206, 150, 80), outline=B, w=4, r=6)
    tp.rect(150, 296, 440, 330, fill=(206, 150, 80), outline=B, w=4, r=6)
    tp.poly(P.suave([(176, 262), (226, 252), (240, 270), (232, 296), (178, 298)]), fill=(250, 246, 252), outline=B, w=4)
    re = 2.5 * math.sin(t * 2)
    tp.poly(P.suave([(222, 298), (232, 262 - re), (300, 250 - re), (380, 262 - re), (434, 276), (438, 300)], 5), fill=(170, 50, 90), outline=B, w=4)
    for i in range(4):
        tp.line([(254 + i * 48, 260 - re), (262 + i * 48, 296)], 4, (240, 190, 90))
    x, y = 212, 256
    tp.circle(x, y, 27, fill=(226, 176, 134), outline=B, w=4)
    tp.poly(P.suave([(x - 24, y + 8), (x - 14, y + 26), (x + 4, y + 36), (x + 22, y + 26), (x + 26, y + 8), (x + 6, y + 18)]), fill=(50, 34, 36), outline=B, w=3)
    tp.poly([(x - 26, y - 14), (x - 30, y - 38), (x - 14, y - 27), (x, y - 44), (x + 14, y - 27), (x + 30, y - 38), (x + 26, y - 14)], fill=(255, 206, 80), outline=B, w=4)
    par = (t % 2.6) > 2.45
    look = 4 * math.sin(t * 1.4)
    for d in (-10, 10):
        if par:
            tp.line([(x + d - 7, y - 1), (x + d + 7, y - 1)], 4, B)
        else:
            tp.circle(x + d, y - 1, 8.5, fill=WHITE, outline=B, w=3)
            tp.circle(x + d + look, y - 1, 3.6, fill=B)
        tp.arc(x + d, y + 8, 7, 20, 160, 2, (170, 110, 90))
    tp.line([(x - 5, y + 14), (x + 6, y + 12)], 3, B)
    for j, r in enumerate((4, 6.5)):
        tp.circle(236 + j * 13, 212 - j * 12, r, fill=WHITE, outline=B, w=2)
    tp.poly(P.suave([(262, 180), (262, 116), (300, 94), (380, 94), (430, 118), (430, 178), (390, 198), (300, 198)]), fill=WHITE, outline=B, w=4)
    lx, ly = 316, 148
    for a in range(0, 360, 36):
        q = math.radians(a + 5 * math.sin(t * 2))
        tp.circle(lx + 27 * math.cos(q), ly + 25 * math.sin(q), 12, fill=(196, 110, 40), outline=B, w=2)
    tp.circle(lx, ly, 25, fill=(250, 190, 90), outline=B, w=3)
    for d in (-9, 9):
        tp.circle(lx + d, ly - 5, 3, fill=B)
    tp.poly([(lx - 6, ly + 2), (lx + 6, ly + 2), (lx, ly + 9)], fill=B)
    ab = 5 + 5 * abs(math.sin(t * 2.4))
    tp.ellipse(lx - 9, ly + 10, lx + 9, ly + 12 + ab, fill=(150, 40, 50), outline=B, w=2)
    P.monigote(tp, 392, 190, 0.6, (90, 120, 200), pelo=(90, 60, 40), piel=(226, 176, 134), brazos=(150, 150))
    ax = 86
    tp.poly([(ax - 30, 338), (ax + 22, 338), (ax + 16, 346), (ax - 28, 346)], fill=(150, 100, 60), outline=B, w=3)
    tp.line(P.suave([(ax - 26, 338), (ax - 30, 280), (ax - 14, 246), (ax + 12, 258), (ax + 30, 244)])[:33], 9, B)
    tp.line(P.suave([(ax - 26, 338), (ax - 30, 280), (ax - 14, 246), (ax + 12, 258), (ax + 30, 244)])[:33], 5, (230, 170, 80))
    tp.line([(ax + 18, 338), (ax + 30, 246)], 7, (230, 170, 80))
    for i in range(5):
        tp.line([(ax - 20 + i * 8, 336), (ax - 14 + i * 9, 262 - (i % 2) * 2)], 2, (250, 244, 230))
    k = 1 + 0.06 * math.sin(t * 5)
    for d in (-1, 1):
        tp.line([(ax - 30 * k, 296 - d * 32 * k), (ax + 32 * k, 296 + d * 32 * k)], 11, (230, 50, 80))
""",size=66,sfx="magia",tit="El rey que apagó la música por una noche 🦁🤫",alts=("Darío no pudo dormir ni escuchar música","La noche más silenciosa del palacio"),
 desc="En Daniel 6:18, el rey Darío pasa la noche sin comer, sin dormir y sin que le lleven instrumentos de música, preocupado por Daniel en el foso de los leones. A la mañana corre a buscarlo y lo encuentra vivo.",q="¿A vos la preocupación también te apaga la música?",tags="#daniel #biblia #leones #musica #curiosidadesdeguitarra")

v(467,"Los músicos que Jesús mandó afuera","turquesa","folk",
 "¡Jesús mandó afuera a los músicos de una casa! En Mateo nueve, una nena había muerto, y los flautistas tocaban para llorarla: era la costumbre. Jesús dijo que salieran, que ella dormía. Se rieron de él… ¡pero la tomó de la mano, y se levantó! ¿Lo sabías?",
 ["JESÚS MANDÓ","AFUERA A LOS","MÚSICOS"],"Mateo","musicos","¡AFUERA!",
 [(None,162),("flautistas",137),("levanto",159)],[(None,"señala"),("musicos","susto"),("Mateo","explica"),("flautistas","explica"),("levanto","festeja"),("Lo sabias","señala")],
 [("Mateo","dijo","FLAUTAS PARA LLORAR:","ERA LA COSTUMBRE"),("dijo","tomo","«LA NENA NO ESTÁ","MUERTA: DUERME»"),("tomo","Lo sabias","¡Y SE LEVANTÓ!","MATEO 9:23-25")],
 ("Lo sabias","¿Conocías","este detalle?"),"der","persiana","notas","""
    P.tit(tp, w, "¡SE LEVANTÓ!" if TT and t > TT["b"] + 0.2 else "SHHH… ESTÁ DORMIDA", AC, m=30)
    B = (30, 34, 44)
    c = (t % 5) / 5
    tp.rect(44, 82, 450, 362, fill=(222, 190, 146))
    for r in range(5):
        for i in range(6):
            x = 44 + i * 74 - (37 if r % 2 else 0)
            tp.rect(max(44, x), 82 + r * 46, min(450, x + 74), 128 + r * 46, outline=(200, 166, 122), w=2)
    tp.rect(44, 310, 450, 362, fill=(176, 130, 86))
    tp.poly([(286, 310), (286, 150)] + [(286 + 71 * (1 - math.cos(math.pi * k / 10)), 150 - 46 * math.sin(math.pi * k / 10)) for k in range(11)] + [(428, 310)], fill=(255, 236, 180), outline=B, w=5)
    P.rayos(tp, 357, 206, 40, 62, 12, (255, 250, 226), t * 0.5, 9)
    tp.rect(304, 280, 412, 298, fill=(150, 100, 60), outline=B, w=4, r=4)
    for d in (314, 402):
        tp.line([(d, 298), (d, 310)], 6, B)
    le = smooth(min(1, max(0, (t - TT["b"]) / 0.7 if TT else (c - 0.55) / 0.2)))
    an = -90 + 74 * le
    z = P.giro(396 - 40 * le * 0.2, 276, 1, 0)
    q = P.giro(388, 276, 1, -(90 - 82 * le))
    tp.poly([q(-15, 4), q(15, 4), q(13, -34), q(-13, -34)], fill=(240, 130, 150), outline=B, w=3)
    tp.poly(P.suave([q(-18, -36), q(-19, -62), q(0, -72), q(19, -62), q(18, -36), q(0, -34)]), fill=(70, 44, 32), outline=B, w=3)
    tp.circle(*q(0, -50), 15, fill=(236, 196, 160), outline=B, w=3)
    for d in (-5, 5):
        if le < 0.6:
            tp.line([q(d - 3, -50), q(d + 3, -50)], 2.6, B)
        else:
            tp.circle(*q(d, -51), 2.2, fill=B)
    tp.arc(*q(0, -46), 5, 20, 160, 2.6, B)
    tp.poly(P.suave([(306, 280), (312, 268), (344, 264), (384, 266 - 4 * le), (400, 280)], 4), fill=(110, 170, 190), outline=B, w=3)
    if le < 0.1:
        for j in range(2):
            u = (t * 0.5 + j / 2) % 1
            tp.text(330 + 14 * u, 246 - 40 * u, "z", "arialblack", 12 + 9 * u, P.lerp3((90, 110, 150), (255, 236, 180), u))
    elif le > 0.9:
        P.rayos(tp, *q(0, -50), 24, 34, 10, (255, 200, 60), t, 4)
    s = min(1, max(0, (t - TT["a"]) / 1.8)) if TT else min(1, c / 0.55)
    for k in range(3):
        x = 246 - k * 58 - 34 * s
        pa = math.sin(t * 7 + k) * (1 if 0 < s < 1 else 0.1)
        y = 352 - 2 * abs(pa)
        for d in (-1, 1):
            tp.line([(x, y - 30), (x + d * 9 * pa, y)], 9, B)
        ro = ((90, 110, 160), (150, 90, 70), (100, 130, 90))[k]
        tp.poly(P.suave([(x - 16, y - 84), (x + 16, y - 84), (x + 22, y - 12), (x - 22, y - 12)], 4), fill=ro, outline=B, w=4)
        tp.circle(x - 3, y - 102, 19, fill=(214, 166, 126), outline=B, w=4)
        tp.poly(P.suave([(x - 21, y - 104), (x - 17, y - 122), (x + 10, y - 124), (x + 18, y - 104), (x + 13, y - 82), (x + 5, y - 104), (x - 4, y - 112)]), fill=((230, 220, 200), (120, 60, 50), (70, 80, 110))[k], outline=B, w=3)
        tp.circle(x - 11, y - 102, 2.8, fill=B)
        tp.line([(x - 13, y - 90), (x - 48, y - 74)], 8, B)
        tp.line([(x - 13, y - 90), (x - 47, y - 74)], 4, (240, 200, 130))
        tp.line([(x - 2, y - 74), (x - 28, y - 72), (x - 34, y - 80)], 7, ro)
        if s < 1:
            tp.text(x - 38, y - 118 - 6 * abs(math.sin(t * 6 + k)), "?", "arialblack", 21, AC)
""",size=66,sfx="magia",tit="Los músicos que Jesús mandó afuera 🚪🎶",alts=("«La nena duerme»: el detalle de los flautistas","Las flautas que se callaron de golpe"),
 desc="En Mateo 9:23-25, Jesús entra a la casa de un jefe judío y encuentra a los flautistas y a la gente llorando a una nena. Les pide que salgan, dice que duerme, se ríen de él… y ella se levanta.",q="¿Conocías este detalle?",tags="#jesus #mateo9 #biblia #flauta #curiosidadesdeguitarra",tt={'a': 'salieran', 'b': 'levanto'})

v(468,"Cuándo NO hay que sacar la guitarra","azul","blues",
 "¡La Biblia avisa cuándo no conviene cantar! Proverbios veinticinco dice que cantarle a un corazón triste es como sacarle el abrigo a alguien en pleno frío. A veces, primero hay que escuchar y acompañar… ¡y después sacar la guitarra! ¿Qué canción te abrigó a vos?",
 ["LA BIBLIA DICE","CUÁNDO NO HAY","QUE CANTAR"],"Proverbios","avisa","¡NO SIEMPRE!",
 [(None,101),("abrigo",124),("acompañar",120)],[(None,"señala"),("avisa","susto"),("Proverbios","explica"),("abrigo","explica"),("acompañar","festeja"),("Que cancion","señala")],
 [("Proverbios","abrigo","PROVERBIOS 25:20","CORAZÓN TRISTE"),("abrigo","primero","COMO SACARLE","EL ABRIGO"),("primero","Que cancion","PRIMERO ESCUCHAR,","DESPUÉS CANTAR")],
 ("Que cancion","¿Qué canción","te abrigó?"),"izq","fundido","hojas","""
    c = P.tramo(t, TT, "x", 3, 6, True) / 6
    b_ = c >= 0.5
    P.tit(tp, w, "¡ASÍ NO!" if not b_ else "¡ASÍ SÍ!", (210, 50, 50) if not b_ else (30, 140, 80))
    B = (26, 34, 60)
    tp.rect(28, 80, 452, 362, fill=(176, 206, 236) if not b_ else (255, 226, 176))
    if not b_:
        for i in range(18):
            u = (t * 0.35 + i * 0.137) % 1
            tp.circle(34 + (i * 71) % 412 + 9 * math.sin(u * 7 + i), 86 + 250 * u, 3.4, fill=WHITE)
        tp.poly([(28, 330)] + [(28 + i * 21.2, 328 - 7 * math.sin(i * 0.8)) for i in range(21)] + [(452, 362), (28, 362)], fill=(246, 250, 255))
        x = 116
        k = 3 * abs(math.sin(t * 8))
        P.monigote(tp, x, 354 - k, 1.24, (250, 170, 40), pelo=(120, 70, 40), brazos=(24, 40), boca=0.5 + 0.5 * abs(math.sin(t * 7)))
        guitar(tp, x + 2, 354 - k - 72, 0.27, 64, "criolla")
        tp.circle(x + 2, 354 - k - 70 + 5 * math.sin(t * 15), 7, fill=(240, 194, 156), outline=B, w=2)
        P.notas(tp, t * 1.4, 60, 220, 200, 104, 4, (230, 70, 40), 0.85)
        x = 340 + 2 * math.sin(t * 40)
        P.monigote(tp, x, 354, 1.2, (150, 190, 230), pelo=(60, 40, 32), piel=(206, 214, 236), brazos=(10, 10), pant=(70, 90, 140))
        y = 354 - 116 * 1.2
        for d in (-1, 1):
            L = [(x + d * 24, y + 40), (x + d * 34, y + 66), (x - d * 8, y + 60)]
            tp.line(L, 13, B)
            tp.line(L, 8, (206, 214, 236))
        tp.rect(x - 13, y - 1, x + 13, y + 16, fill=(206, 214, 236))
        tp.line([(x - 9 + i * 4.5, y + 9 + (3 if i % 2 else -2)) for i in range(5)], 3, B)
        for d in (-9, 9):
            tp.line([(x + d - 5, y - 9 + (3 if d < 0 else 0)), (x + d + 5, y - 9 + (0 if d < 0 else 3))], 3, B)
        u = (t * 0.7) % 1
        tp.poly(P.suave([(x + 12, y + 2 + 24 * u), (x + 8, y + 10 + 24 * u), (x + 12, y + 14 + 24 * u), (x + 16, y + 10 + 24 * u)]), fill=(70, 150, 230))
        for d in (-1, 1):
            for r in (40, 50):
                tp.arc(x, y + 40, r + 4, (150 if d < 0 else -30), (210 if d < 0 else 30), 3, WHITE)
        q = P.giro(424, 262 + 4 * math.sin(t * 2), 1, 14)
        tp.poly([q(-19, -28), q(-9, -34), q(9, -34), q(19, -28), q(25, 24), q(-25, 24)], fill=(200, 60, 60), outline=B, w=4)
        tp.line([q(0, -30), q(0, 22)], 3, B)
    else:
        tp.rect(28, 326, 452, 362, fill=(190, 130, 90))
        tp.rect(330, 120, 436, 330, fill=(170, 90, 70), outline=B, w=4)
        tp.poly([(350, 330), (350, 238), (383, 214), (416, 238), (416, 330)], fill=(60, 34, 34), outline=B, w=4)
        for i in range(3):
            q = t * 8 + i * 2
            tp.poly(P.suave([(368 + i * 15, 326), (360 + i * 15, 304), (369 + i * 15 + 4 * math.sin(q), 270 + (i % 2) * 14), (380 + i * 15, 304)]), fill=(255, 150, 40), outline=(230, 80, 30), w=3)
        tp.rect(82, 286, 296, 322, fill=(90, 130, 190), outline=B, w=5, r=12)
        tp.rect(76, 218, 302, 292, fill=(110, 150, 210), outline=B, w=5, r=16)
        for d in (96, 282):
            tp.line([(d, 322), (d, 340)], 9, B)
        r = 1.5 * math.sin(t * 2)
        for k, (x, ro, pe) in enumerate(((158, (250, 170, 40), (120, 70, 40)), (218, (200, 60, 60), (60, 40, 32)))):
            y = 196 + r + (4 if k else 0)
            tp.rect(x - 27, y + 20, x + 27, 296, fill=ro, outline=B, w=4, r=14)
            for d in (-12, 12):
                tp.line([(x + d, 290), (x + d, 338)], 17, B)
                tp.line([(x + d, 290), (x + d, 336)], 11, (60, 70, 110))
            tp.circle(x, y, 25, fill=(240, 194, 156), outline=B, w=4)
            tp.poly(P.suave([(x - 26, y - 2), (x - 20, y - 24), (x + 4, y - 30), (x + 24, y - 16), (x + 26, y), (x + 6, y - 12)]), fill=pe, outline=B, w=2)
            for d in (-8, 8):
                tp.arc(x + d, y + 2, 4.5, 200, 340, 3, B)
            tp.arc(x, y + 8, 7, 15, 165, 3, B)
        L = [(182, 238 + r), (216, 226 + r), (246, 246 + r)]
        tp.line(L, 17, B)
        tp.line(L, 11, (250, 170, 40))
        tp.circle(248, 248 + r, 9, fill=(240, 194, 156), outline=B, w=3)
        P.corazon(tp, 188, 134 - 5 * abs(math.sin(t * 3)), 15 + 2 * math.sin(t * 6), (230, 60, 80))
        guitar(tp, 60, 306, 0.27, 8, "criolla")
        P.notas(tp, t * 0.5, 44, 110, 190, 110, 2, (200, 110, 50), 0.6)
""",size=66,sfx="boom",tit="La Biblia también dice cuándo NO cantar 🧥🎶",alts=("Proverbios 25:20 y el abrigo","Primero escuchar, después la guitarra"),
 desc="Proverbios 25:20 dice que cantarle canciones a un corazón afligido es como quitarle la ropa a alguien en un día de frío. A veces, antes de sacar la guitarra, hace falta escuchar y acompañar.",q="¿Qué canción te abrigó a vos en un mal día?",tags="#proverbios #biblia #musicacristiana #acompañar #curiosidadesdeguitarra".replace("#acompañar","#amistad"),tt={'x': 'A veces'})

v(469,"El platillo de la carta de Pablo","oro","rock",
 "¡Pablo comparó hablar sin amor con un platillo ruidoso! En Primera de Corintios trece, dice que puedo hablar todos los idiomas, pero si no tengo amor, soy un metal que resuena. ¡Podés tocar perfecto, y sonar vacío! ¿Quién toca con el corazón en tu banda?",
 ["SIN ESTO, SOS","UN PLATILLO","QUE HACE RUIDO"],"Primera","platillo","¡TSSSS!",
 [(None,129),("idiomas",95),("perfecto",87)],[(None,"señala"),("platillo","susto"),("Primera","explica"),("idiomas","explica"),("perfecto","festeja"),("Quien toca","señala")],
 [("Primera","tengo","1 CORINTIOS 13:1:","TODOS LOS IDIOMAS"),("tengo","perfecto","SIN AMOR: METAL","QUE RESUENA"),("perfecto","Quien toca","TOCAR PERFECTO","Y SONAR VACÍO")],
 ("Quien toca","¿Quién toca","con el corazón?"),"der","circulo","luces","""
    c = (t % 5) / 5
    am = TT["a"] - 0.1 < t < TT["b"] - 0.1 if TT else c >= 0.52
    P.tit(tp, w, "SIN AMOR: RUIDO" if not am else "CON AMOR: MÚSICA", AC if not am else (255, 120, 140), m=37)
    B = (22, 16, 12)
    tp.rect(34, 82, 446, 360, fill=(46, 34, 40) if not am else (70, 34, 50))
    f = (t * 1.7) % 1
    g = max(0, 1 - f * 1.3)
    s = 9 * math.sin(t * 40) * g if not am else 4 * math.sin(t * 4)
    if not am:
        for j in range(3):
            u = (f + j / 3) % 1
            r = 60 + 100 * u
            pts = [(240 + (r + (9 if k % 2 else -9)) * 1.18 * math.cos(k * math.pi / 18), 176 + (r + (9 if k % 2 else -9)) * 0.52 * math.sin(k * math.pi / 18)) for k in range(37)]
            pts = [(min(442, max(38, a)), min(300, max(86, b))) for a, b in pts]
            tp.line(pts, 4 * (1 - u) + 1, P.lerp3((255, 210, 110), (46, 34, 40), u))
    else:
        P.rayos(tp, 240, 176, 96, 118, 18, (150, 60, 80), t * 0.5, 9) if False else None
        for j in range(3):
            P.onda(tp, 44, 436, 128 + j * 34, 15 - 3 * j, t * (3 + j), ((255, 120, 140), (255, 206, 90), (255, 160, 110))[j], 5, 0.035 + 0.01 * j)
    tp.line([(240, 196), (240, 330)], 9, (150, 156, 172))
    for d in (-1, 1):
        tp.line([(240, 316), (240 + d * 54, 352)], 9, (150, 156, 172))
    z = P.giro(240, 182, 1, s)
    disco = [z(126 * math.cos(math.radians(a)), 27 * math.sin(math.radians(a))) for a in range(0, 360, 10)]
    tp.poly(disco, fill=(236, 180, 60), outline=B, w=5)
    for r in (100, 74, 50):
        q = [z(r * math.cos(math.radians(a)), r * 0.2 * math.sin(math.radians(a))) for a in range(0, 361, 12)]
        tp.line(q, 2, (196, 140, 36))
    tp.poly(P.suave([z(-28, -3), z(-20, -20), z(0, -26), z(20, -20), z(28, -3), z(0, 4)]), fill=(250, 206, 96), outline=B, w=4)
    tp.circle(*z(0, -28), 7, fill=(200, 206, 220), outline=B, w=3)
    if not am:
        hx, hy = 356 + 46 * min(1, f * 2.4) * (1 - 0) , 172 - 60 * min(1, f * 2.4)
        tp.line([(hx, hy), (min(442, hx + 58), hy - 40)], 10, B)
        tp.line([(hx, hy), (min(442, hx + 58), hy - 40)], 6, (226, 180, 120))
        if g > 0.3:
            P.rayos(tp, 352, 176, 14, 40, 9, WHITE, 0, 6)
        tp.text(110, 128, "TSSS", "arialblack", 31 + 6 * g, (255, 226, 150))
        for i, (n, x) in enumerate((("HOLA", 92), ("HELLO", 192), ("OLÁ", 288), ("CIAO", 384))):
            y = 330 + 3 * math.sin(t * 6 + i)
            tp.rect(x - 45, y - 16, x + 45, y + 16, fill=(250, 246, 236), outline=B, w=3, r=9)
            tp.text(x, y, n, "arialblack", 19, B)
    else:
        k = 1 + 0.09 * math.sin(t * 6)
        P.corazon(tp, 240, 118, 27 * k, (240, 60, 90))
        P.notas(tp, t, 70, 410, 300, 100, 6, (255, 220, 150), 0.8)
        tp.rect(98, 314, 382, 350, fill=(250, 246, 236), outline=B, w=4, r=10)
        tp.text(240, 332, "1 CORINTIOS 13", "arialblack", 25, B)
""",size=66,sfx="boom",tit="Sin esto, sos un platillo que hace ruido 🥁❤️",alts=("El platillo más famoso de la Biblia","Podés tocar perfecto y sonar vacío"),
 desc="En 1 Corintios 13:1, Pablo dice que si hablo las lenguas de los hombres y de los ángeles, pero no tengo amor, soy como un metal que resuena o un címbalo que retiñe. En Corinto fabricaban un bronce muy famoso.",q="¿Quién toca con el corazón en tu banda o en tu iglesia?",tags="#1corintios13 #biblia #amor #bateria #curiosidadesdeguitarra",tt={'a': 'Corintios', 'b': 'pero si'})

v(470,"Los árboles que aplauden en la Biblia","verde","bossa",
 "¡En la Biblia, los árboles aplauden! Isaías cincuenta y cinco habla de un pueblo que vuelve a casa después de años. Los montes cantan de alegría a su paso, y todos los árboles del campo baten palmas. ¡La naturaleza entera hace de banda! ¿Qué sonido tiene tu lugar favorito?",
 ["LA BIBLIA DICE","QUE LOS ÁRBOLES","APLAUDEN"],"Isaias","aplauden","¡CLAP, CLAP!",
 [(None,85),("montes",160),("palmas",121)],[(None,"señala"),("aplauden","festeja"),("Isaias","explica"),("montes","explica"),("palmas","festeja"),("Que sonido","señala")],
 [("Isaias","montes","ISAÍAS 55:12:","VOLVER A CASA"),("montes","arboles del","LOS MONTES","CANTAN"),("arboles del","Que sonido","Y LOS ÁRBOLES","BATEN PALMAS")],
 ("Que sonido","¿Qué sonido tiene","tu lugar?"),"izq","barrido","hojas","""
    P.tit(tp, w, "BANDA DEL BOSQUE", AC, m=38)
    B = (30, 50, 36)
    tp.rect(28, 80, 452, 362, fill=(170, 220, 246))
    tp.circle(80, 124, 25, fill=(255, 236, 150))
    P.rayos(tp, 80, 124, 31, 42, 12, (255, 236, 150), t * 0.6, 5)
    for k, (x, y, h, col) in enumerate(((150, 262, 128, (130, 160, 190)), (330, 262, 146, (110, 146, 180)))):
        s = 4 * math.sin(t * 2.4 + k)
        tp.poly([(x - 104, y), (x - 40, y - h * 0.62 + s), (x, y - h + s), (x + 38, y - h * 0.66 + s), (x + 104, y)], fill=col, outline=B, w=4)
        tp.poly([(x - 21, y - h * 0.82 + s), (x, y - h + s), (x + 21, y - h * 0.84 + s), (x + 8, y - h * 0.76 + s), (x, y - h * 0.84 + s), (x - 9, y - h * 0.74 + s)], fill=WHITE)
        for d in (-14, 14):
            tp.circle(x + d, y - h * 0.54 + s, 4.4, fill=B)
        o = 6 + 10 * abs(math.sin(t * 2.4 + k))
        tp.ellipse(x - 12, y - h * 0.44 + s, x + 12, y - h * 0.44 + s + o, fill=(120, 40, 60), outline=B, w=3)
    tp.poly([(28, 262), (130, 244), (250, 262), (360, 246), (452, 260), (452, 362), (28, 362)], fill=(150, 206, 110))
    tp.poly([(214, 362), (266, 362), (252, 262), (240, 262)], fill=(236, 206, 150))
    ap = abs(math.sin(t * 5))
    for k, (x, y, e) in enumerate(((84, 352, 1.0), (176, 338, 0.8), (312, 338, 0.8), (400, 352, 1.0))):
        q = 1 - ap if k % 2 else ap
        b = 4 * math.sin(t * 5 + k)
        tp.line([(x, y), (x + b * 0.4, y - 62 * e)], 25 * e, B)
        tp.line([(x, y), (x + b * 0.4, y - 62 * e)], 17 * e, (150, 98, 60))
        for a, c_, r in ((-26, -84, 26), (26, -84, 26), (0, -108, 30), (-14, -70, 22), (14, -70, 22)):
            tp.circle(x + (a + b * 0.5) * e, y + c_ * e, r * e + 3, fill=B)
        for a, c_, r in ((-26, -84, 26), (26, -84, 26), (0, -108, 30), (-14, -70, 22), (14, -70, 22)):
            tp.circle(x + (a + b * 0.5) * e, y + c_ * e, r * e, fill=((80, 170, 80), (110, 190, 80), (60, 150, 90), (130, 190, 70))[k])
        yc = y - 88 * e
        for d in (-9, 9):
            tp.arc(x + (d + b * 0.5) * e, yc - 2, 5 * e, 200, 340, 3, B)
        tp.arc(x + b * 0.5 * e, yc + 4, 8 * e, 10, 170, 4, B)
        for d in (-1, 1):
            hx = x + d * (4 + 25 * q) * e
            hy = y - 44 * e
            L = [(x + d * 11 * e, y - 58 * e), (x + d * 38 * e, y - 40 * e - 8 * q), (hx, hy)]
            tp.line(L, 12 * e, B)
            tp.line(L, 7 * e, (150, 98, 60))
            for f in (-1, 0, 1):
                tp.ellipse(hx - 5 * e + f * 3, hy - (12 + 3 * (f == 0)) * e, hx + 5 * e + f * 3, hy + 2, fill=(140, 210, 90), outline=B, w=2)
        if q < 0.18:
            P.rayos(tp, x, y - 50 * e, 13 * e, 24 * e, 7, (255, 250, 210), 0, 4)
    P.monigote(tp, 240, 352 - 3 * abs(math.sin(t * 5)), 0.6, (230, 90, 70), pelo=(60, 40, 32), brazos=(120, 120), boca=1)
    P.notas(tp, t, 214, 270, 220, 100, 3, (30, 110, 60), 0.75)
""",size=62,sfx="magia",tit="En la Biblia, los árboles aplauden 🌳👏",alts=("Isaías 55 y la banda de la naturaleza","Montes que cantan y árboles que baten palmas"),
 desc="Isaías 55:12 dice: «Con alegría saldrán y con paz serán vueltos; los montes y los collados levantarán canción delante de ustedes, y todos los árboles del campo darán palmadas de aplauso».",q="¿Qué sonido tiene tu lugar favorito?",tags="#isaias55 #biblia #naturaleza #alabanza #curiosidadesdeguitarra")

v(471,"La fiesta de despedida que no fue","rojo","folk",
 "¡En la Biblia, un suegro se enojó porque se perdió una fiesta! Jacob se fue con las hijas de Labán, sin avisarle. Él lo alcanzó, y le reclamó: te hubiera despedido con alegría, con cantos, con tamborín y arpa. ¿A vos con qué canción te despedirían?",
 ["SE FUE SIN AVISAR","Y EL SUEGRO SE","PERDIÓ LA FIESTA"],"Jacob","fiesta","¡SIN AVISAR!",
 [(None,94),("alcanzo",123),("alegria",124)],[(None,"señala"),("fiesta","susto"),("Jacob","explica"),("alcanzo","explica"),("alegria","festeja"),("A vos","señala")],
 [("Jacob","alcanzo","GÉNESIS 31: JACOB","SE VA EN SECRETO"),("alcanzo","cantos","LABÁN LO ALCANZA","Y LE RECLAMA"),("cantos","A vos","«CON CANTOS, CON","TAMBORÍN Y ARPA»")],
 ("A vos","¿Con qué canción","te despiden?"),"der","persiana","luces","""
    P.tit(tp, w, "¡ESPEREN, LA FIESTA!", AC, m=33)
    B = (56, 26, 22)
    tp.rect(44, 82, 450, 362, fill=(255, 206, 150))
    tp.circle(376, 150, 32, fill=(255, 240, 196))
    tp.poly([(44, 250), (130, 206), (220, 244), (320, 200), (450, 246), (450, 300), (44, 300)], fill=(236, 160, 100))
    tp.poly([(44, 286), (160, 268), (290, 290), (450, 266), (450, 362), (44, 362)], fill=(222, 170, 104))
    for k, (x, e) in enumerate(((406, 0.74), (322, 0.82), (232, 0.9))):
        p = math.sin(t * 4 + k)
        y = 318 + k * 6
        z = lambda a, b: (x + a * e, y + b * e - 1.6 * abs(p))
        for a, s in ((-28, 1), (-18, -1), (20, 1), (30, -1)):
            L = [z(a, -36), z(a + 5 * p * s, -16), z(a + 9 * p * s, 6)]
            tp.line(L, 9 * e, B)
            tp.line(L, 5 * e, (206, 146, 84))
        tp.line([z(30, -52), z(48, -48), z(56, -78), z(62, -86)], 16 * e, B)
        tp.line([z(30, -52), z(48, -48), z(56, -78), z(62, -86)], 10 * e, (206, 146, 84))
        tp.poly(P.suave([z(52, -92), z(64, -98), z(84, -88), z(82, -78), z(62, -78)]), fill=(206, 146, 84), outline=B, w=3)
        tp.circle(*z(67, -90), 2.4, fill=B)
        tp.poly(P.suave([z(-38, -44), z(-30, -64), z(-10, -66), z(4, -86), z(20, -64), z(36, -56), z(34, -34), z(-32, -32)]), fill=(206, 146, 84), outline=B, w=4)
        tp.poly([z(-20, -62), z(24, -60), z(26, -38), z(-22, -40)], fill=((190, 50, 60), (60, 110, 160), (110, 80, 150))[k], outline=B, w=3)
        tp.line([z(-38, -46), z(-46, -28 + 4 * p)], 3, B)
        tp.circle(*z(2, -106), 10 * e, fill=(226, 176, 134), outline=B, w=3)
        tp.poly([z(-12, -76), z(-10, -96), z(14, -96), z(18, -76)], fill=((240, 220, 180), (230, 120, 130), (120, 170, 130))[k], outline=B, w=3)
        tp.poly(P.suave([z(-10, -104), z(-6, -120), z(12, -120), z(15, -102), z(2, -112)]), fill=((120, 80, 50), (230, 120, 130), (120, 170, 130))[k], outline=B, w=2)
    x = 128 + 4 * math.sin(t * 3)
    p = math.sin(t * 9)
    y = 352 - 4 * abs(p)
    for d in (-1, 1):
        L = [(x, y - 34), (x + d * 12 * p, y - 16), (x + d * 17 * p, y)]
        tp.line(L, 12, B)
        tp.line(L, 7, (150, 96, 70))
    tp.poly(P.suave([(x - 18, y - 94), (x + 18, y - 94), (x + 25, y - 22), (x - 25, y - 22)], 4), fill=(190, 60, 60), outline=B, w=4)
    tp.poly([(x - 21, y - 62), (x + 22, y - 62), (x + 22, y - 54), (x - 22, y - 54)], fill=(250, 200, 90))
    tp.circle(x, y - 114, 22, fill=(226, 176, 134), outline=B, w=4)
    tp.poly(P.suave([(x - 21, y - 112), (x - 13, y - 90), (x + 3, y - 76), (x + 18, y - 92), (x + 22, y - 112), (x + 4, y - 102)]), fill=(226, 222, 214), outline=B, w=3)
    tp.poly(P.suave([(x - 24, y - 114), (x - 20, y - 136), (x + 14, y - 138), (x + 24, y - 116), (x, y - 126)]), fill=(250, 200, 90), outline=B, w=3)
    for d in (-6, 9):
        tp.circle(x + d, y - 116, 2.8, fill=B)
    tp.ellipse(x - 2, y - 104, x + 11, y - 94 + 4 * abs(p), fill=(140, 40, 40), outline=B, w=2)
    q = 10 * math.sin(t * 12)
    tp.line([(x + 14, y - 86), (x + 46, y - 100), (x + 58, y - 124 + q * 0.5)], 12, B)
    tp.line([(x + 14, y - 86), (x + 46, y - 100), (x + 58, y - 124 + q * 0.5)], 7, (190, 60, 60))
    z = P.giro(x + 62, y - 146 + q * 0.5, 1, q)
    tp.circle(*z(0, 0), 22, fill=(250, 238, 210), outline=B, w=5)
    for a in range(0, 360, 60):
        r = math.radians(a)
        tp.circle(*z(22 * math.cos(r), 22 * math.sin(r)), 5, fill=(255, 206, 80), outline=B, w=2)
    tp.line([(x - 14, y - 86), (x - 36, y - 74), (x - 38, y - 60)], 12, B)
    tp.line([(x - 14, y - 86), (x - 36, y - 74), (x - 38, y - 60)], 7, (190, 60, 60))
    ax, ay = max(62, x - 40), y - 40
    tp.line([(ax - 12, ay + 24), (ax - 14, ay - 24), (ax + 16, ay - 32)], 6, B)
    tp.line([(ax - 12, ay + 24), (ax + 16, ay - 32)], 6, (230, 170, 70))
    for i in range(3):
        tp.line([(ax - 12 + i * 7, ay + 20 - i * 14), (ax - 12 + i * 9, ay - 24 - i * 2)], 1.8, B)
    P.notas(tp, t, 150, 210, 190, 100, 3, AC, 0.7)
""",size=60,sfx="boom",tit="Se fue sin avisar y el suegro se perdió la fiesta 🐪🥁",alts=("Labán quería una despedida con música","La despedida más incómoda del Génesis"),
 desc="En Génesis 31:27, Labán alcanza a Jacob, que se había ido en secreto con sus hijas, y le reclama: «Yo te habría despedido con alegría y con cantares, con tamborín y arpa».",q="¿Con qué canción te gustaría que te despidan?",tags="#genesis #jacob #biblia #despedida #curiosidadesdeguitarra")
