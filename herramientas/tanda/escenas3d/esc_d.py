def cajon(loc, a=.62, p=.44, h=.2, rot=(0, 0, 0), mad=None):
    """cajón de feria de tablitas"""
    m = mad or madera("9a7040", "d8b078", "x", .75, 0)
    o = []
    for z in (.05, .14):
        for s in (-1, 1):
            o.append(caja(0, s * p / 2, z * h / .2, a, .014, .078 * h / .2, m, .002))
            o.append(caja(s * a / 2, 0, z * h / .2, .014, p, .078 * h / .2, m, .002))
    for sx in (-1, 1):
        for sy in (-1, 1):
            o.append(caja(sx * (a / 2 - .02), sy * (p / 2 - .02), h / 2, .03, .03, h + .02, m, .002))
    o.append(caja(0, 0, .015, a - .02, p - .02, .015, m, 0))
    return grupo(o, loc, 1, rot)


def verduras():
    """diccionario de verduras y frutas, cada una en una sola malla para copiar"""
    ver, ver2 = liso("3f8a34", .5), liso("6ab04a", .55)

    def costillas(r, n, hondo, alto, mat, sem=0):
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=n * 6, v_segments=18, radius=1)
        for q in bm.verts:
            a = math.atan2(q.co.y, q.co.x)
            rr = math.hypot(q.co.x, q.co.y)
            d = 1 - hondo * (1 - abs(math.cos(a * n / 2)) ** .6) * rr
            k = 1 - .32 * math.exp(-rr * rr / .06)
            q.co = Vector((q.co.x * d, q.co.y * d, q.co.z * alto * k)) * r
        me = bpy.data.meshes.new("cos")
        bm.to_mesh(me)
        bm.free()
        return pone(objeto("cos", me, (0, 0, 0), (0, 0, 0)), mat, 0, True)

    def estrella(z, r):
        me = bpy.data.meshes.new("es")
        v = [(0, 0, z + .006)] + [((r if k % 2 == 0 else r * .3) * math.cos(k * math.pi / 5), (r if k % 2 == 0 else r * .3) * math.sin(k * math.pi / 5), z - (.012 if k % 2 == 0 else 0)) for k in range(10)]
        me.from_pydata(v, [], [(0, k + 1, (k + 1) % 10 + 1) for k in range(10)])
        return pone(objeto("es", me, (0, 0, 0), (0, 0, 0)), ver)
    d = {}
    d["tomate"] = une([costillas(.062, 6, .07, .84, liso("e02418", .16, barniz=.9)), estrella(.044, .04), cil(0, 0, .052, .005, .022, ver, n=8)])
    d["naranja"] = une([costillas(.064, 3, 0, .97, liso("f88a18", .4, barniz=.3)), cil(0, 0, .05, .008, .008, ver, n=8)])
    d["limon"] = une([torno([(0, -.075), (.012, -.07), (.03, -.055), (.047, -.02), (.047, .02), (.03, .055), (.012, .07), (0, .075)], liso("f8dc28", .35, barniz=.4), n=20)])
    d["manzana"] = une([costillas(.06, 5, .04, .92, liso("c81828", .14, barniz=1)), cil(0, 0, .05, .004, .035, liso("4a2a14", .8), n=8)])
    d["palta"] = une([torno([(0, -.06), (.035, -.052), (.05, -.02), (.044, .02), (.025, .06), (.01, .078), (0, .08)], liso("2c4a20", .45, barniz=.3), n=20)])
    d["morron"] = une([costillas(.062, 4, .16, 1.25, liso("f0b010", .14, barniz=1)), cil(0, 0, .058, .008, .05, ver, n=10)])
    d["morron2"] = une([costillas(.062, 4, .16, 1.25, liso("d81c1c", .14, barniz=1)), cil(0, 0, .058, .008, .05, ver, n=10)])
    d["berenjena"] = une([torno([(0, -.12), (.03, -.115), (.055, -.08), (.056, -.04), (.044, .03), (.03, .08), (.02, .1), (0, .105)], liso("3a1450", .1, barniz=1), n=24), torno([(.034, .066), (.026, .096), (.01, .108), (.008, .14), (0, .14)], ver, n=10)])
    hj = mata(26, .012, .2, ver2, 3, .006, .35)
    hj.location = (0, 0, .1)
    d["zanahoria"] = une([torno([(0, -.13), (.006, -.12), (.018, -.04), (.028, .06), (.03, .09), (.02, .105), (0, .108)], liso("f0701c", .45), n=16), hj])
    d["zapallo"] = une([costillas(.17, 10, .2, .74, liso("f07a1c", .4, barniz=.3)), tubo([(0, 0, .09), (.01, 0, .15), (.05, 0, .19)], [.026, .018, .02], liso("6a7a34", .8), 5, .3, 14)])
    lj = [liso(c, .5) for c in ("8ac84a", "6ab03a", "a8dc68")]
    d["lechuga"] = une([hojas(150, .13, .16, lj, 6)])
    d["remolacha"] = une([costillas(.05, 3, 0, .95, liso("7a1440", .5))])
    d["cebolla"] = une([torno([(0, -.05), (.03, -.045), (.055, -.01), (.05, .02), (.02, .045), (.008, .07), (0, .08)], liso("d8a050", .3, barniz=.5), n=20)])
    ba = liso("f8d028", .4, barniz=.2)
    d["banana"] = une([tubo([(.11 * math.cos(q) - .06, k * .03 - .06, .11 * math.sin(q) - .04) for q in [.1 + w * .24 for w in range(9)]], [.006, .016, .02, .021, .021, .021, .019, .013, .007], ba, n=10) for k in range(5)])
    for o in d.values():
        o.location = (0, -90, 0)
    return d


def mercado():
    """mercado de frutas y verduras con techo de hierro y vidrio"""
    cielo("cfe6ff", 1.0)
    rnd = random.Random(137)
    pi = [caja(0, -90, 0, .43, .43, .05, revoque(a, b, 4, .15, .3), .006) for a, b in (("a89a88", "c4b8a6"), ("8a5a44", "a8745a"))]
    for j in range(-13, 44):
        for i in range(-8, 9):
            copia(pi[(i + j) % 2], (i * .44, j * .44, -.025))
    caja(0, 8, -.07, 12, 32, .04, liso("4a4038", .9), 0)
    V = verduras()
    ma, ma2 = madera("8a6034", "d0a468", "x", .75, 0), madera("5a3a1e", "9a6a3c", "z", .7, 0)
    hi, oro = liso("14503e", .4, .4), liso("d8a040", .3, .9)
    nom = list(V)
    neg, tiz = liso("1c2420", .7), liso("fffdf0", .8, emite=.35)
    notas = ("DO", "RE", "MI", "FA", "SOL", "LA", "SI")
    # puestos: cajones inclinados hacia el pasillo
    surt = ("tomate", "limon", "berenjena", "morron", "naranja", "zanahoria", "manzana", "palta", "morron2", "lechuga", "remolacha", "cebolla")
    n_ = 0
    for s in (-1, 1):
        for p in range(6):
            yc = -.15 + p * 2.15
            col = ("d8342c", "f0a020", "2a8a5a", "2878b8", "d85a8a", "e8702a")[(p * 2 + (s > 0) * 3) % 6]
            # estructura y toldo
            for yy in (yc - .98, yc + .98):
                caja(s * 1.22, yy, 1.36, .05, .05, 2.72, ma2, .005)
                caja(s * 2.7, yy, 1.5, .05, .05, 3.0, ma2, .005)
            f1, f2 = tela(col, None, 60), tela("fff6e4", None, 60)
            for q in range(8):
                yy = yc - .98 + (q + .5) * .245
                caja(s * 1.88, yy, 2.86, 1.62, .243, .02, f1 if q % 2 else f2, 0, (0, s * -.2, 0))
                me = bpy.data.meshes.new("vo")
                v = [(s * 1.09, yy - .1215 + .243 * w / 8, 2.7) for w in range(9)] + [(s * 1.085, yy - .1215 + .243 * w / 8, 2.56 - .07 * math.sin(math.pi * w / 8)) for w in range(9)]
                me.from_pydata(v, [], [(w, w + 1, 10 + w, 9 + w) for w in range(8)])
                pone(objeto("vo", me, (0, 0, 0), (0, 0, 0)), f1 if q % 2 else f2)
            # tres filas escalonadas de cajones
            for fila in range(3):
                x0, z0 = s * (1.3 + fila * .46), .34 + fila * .34
                caja(x0 + s * .02, yc, z0 - .06, .5, 2.0, .04, ma, .004, (0, s * -.42, 0))
                for q in range(3):
                    yy = yc - .65 + q * .65
                    if p < 5:
                        cajon((x0, yy, z0 - .02), .6, .42, .16, (0, s * -.42, 0) if False else (.0, s * -.42, 0), ma) if False else None
                    g_ = [caja(0, sy * .3, .08, .44, .014, .15, ma, .002) for sy in (-1, 1)] + [caja(sx * .22, 0, .08, .014, .6, .15, ma, .002) for sx in (-1, 1)]
                    grupo(g_, (x0, yy, z0), 1, (0, s * -.42, 0))
                    w = surt[n_ % 12]
                    n_ += 5
                    o = V[w]
                    det = p < 3
                    if w == "lechuga":
                        pos = [(dx, dy, .1) for dx in (-.11, .11) for dy in (-.18, 0, .18)]
                    elif w == "zanahoria":
                        pos = [(-.02 + .0 * k, -.25 + k * .045, .09 + .03 * (k % 2)) for k in range(12)] + [(.02, -.22 + k * .05, .14) for k in range(9)]
                    else:
                        paso = .108
                        pos = [(-.16 + i * paso + (j % 2) * .03, -.24 + j * paso, .1 + rnd.uniform(-.008, .008)) for i in range(4) for j in range(5)]
                        if det:
                            pos += [(-.11 + i * paso, -.19 + j * paso, .175 + rnd.uniform(-.01, .01)) for i in range(3) for j in range(4)]
                    ca, sa = math.cos(-s * .42), math.sin(-s * .42)
                    for dx, dy, dz in pos:
                        X, Z = dx * ca + dz * sa, -dx * sa + dz * ca
                        if w == "zanahoria":
                            r_ = (0, math.pi / 2 * -s + s * -.42, rnd.uniform(-.1, .1))
                        elif w in ("berenjena", "limon", "palta"):
                            r_ = (math.pi / 2 + rnd.uniform(-.2, .2), rnd.uniform(-.3, .3), rnd.uniform(-.5, .5))
                        else:
                            r_ = (rnd.uniform(-.5, .5), rnd.uniform(-.5, .5), rnd.uniform(0, 6))
                        copia(o, (x0 + X, yy + dy, z0 + Z), rnd.uniform(.88, 1.08), r_)
                    if fila == 1 and p < 4:
                        pz = [caja(0, 0, 0, .2, .012, .13, neg, .003), letrero(notas[(n_ + q) % 7], 0, -.009, 0, .1, tiz, .001)]
                        grupo(pz, (x0 - s * .24, yy, z0 + .24), 1, (-.15, 0, s * -.85))
            caja(s * 1.12, yc, .2, .03, 2.0, .4, ma, .004)
            caja(s * 1.1, yc, .32, .02, 2.0, .05, liso(col, .6), .002)
            # ristras de ajo y bananas colgando
            if p < 4:
                for q in range(2):
                    yy = yc - .5 + q * 1.0
                    if (p + q) % 2:
                        for w in range(9):
                            bola(s * 1.3 + .025 * math.cos(w * 2.4), yy + .025 * math.sin(w * 2.4), 2.42 - w * .055, .035, liso("f8f0e4", .5) if w else ver_(), (1, 1, .85))
                    else:
                        copia(V["banana"], (s * 1.32, yy, 2.32), 1.5, (0, .5 * s, s * 1.2))
                        caño([(s * 1.32, yy, 2.4), (s * 1.32, yy, 2.68)], .004, liso("c8b890", .9))
                lampara(s * 1.62, yc, 2.2, 2.8, 16, "14503e")
    # estructura de hierro y vidrio
    for k in range(8):
        y = -1.6 + k * 2.6
        pts = [(3.3 * math.cos(math.pi * q / 24), y, 3.6 + 2.2 * math.sin(math.pi * q / 24)) for q in range(25)]
        caño(pts, .055, hi)
        caño([(3.0 * math.cos(math.pi * q / 24), y, 3.5 + 1.95 * math.sin(math.pi * q / 24)) for q in range(25)], .028, hi)
        for q in range(1, 24, 2):
            aro(3.15 * math.cos(math.pi * q / 24), y, 3.55 + 2.08 * math.sin(math.pi * q / 24), .085, .012, hi, (math.pi / 2, 0, 0))
        for s in (-1, 1):
            cil(s * 3.2, y, 1.8, .07, 3.6, hi, n=20)
    for q in range(1, 24, 2):
        a = math.pi * q / 24
        caño([(3.3 * math.cos(a), -1.6, 3.6 + 2.2 * math.sin(a)), (3.3 * math.cos(a), 16.6, 3.6 + 2.2 * math.sin(a))], .022, hi)
    # fondo: arco con cartel y reloj
    caja(0, 17.5, 3, 8, .3, 6, revoque("e8c890", "f8e0b0", 2, .1), 0)
    for q in range(-3, 4):
        caja(q * 1.0, 17.3, 1.5, .7, .1, 2.6, liso("bfe0f4", .1, emite=1.3), 0)
        caja(q * 1.0, 17.22, 1.5, .05, .08, 2.6, hi, 0)
    caja(0, 11.5, 4.05, 3.4, .12, .74, liso("0e3a5a", .35, barniz=.6), .05)
    caja(0, 11.46, 4.05, 3.24, .1, .6, liso("a81c24", .35, barniz=.6), .04)
    letrero("MERCADO", 0, 11.38, 4.05, .52, liso("ffd070", .3, emite=.9), .02)
    for d in (-1.4, 1.4):
        caño([(d, 11.5, 4.4), (d, 11.5, 5.5)], .015, hi)
    # banderines
    bf = [liso(c, .7) for c in ("f04a3a", "f8c030", "38a8d8", "58b860", "f078a8")]
    for y in (.6, 3.4, 6.4):
        p = [(-2.9 + 5.8 * q / 30, y, 3.75 - .5 * math.sin(math.pi * q / 30)) for q in range(31)]
        caño(p, .006, liso("f0e8d8", .8))
        for q in range(1, 30, 2):
            x, _, z = p[q]
            recorte([(-.11, 0), (.11, 0), (0, -.24)], bf[(q // 2) % 5], (x, y, z), 1, .006)
    # adelante: zapallos, sandía cortada, canasta y guitarra
    guitarra((-1.12, -1.85, .52), "acustica", "b8662a", 1.42, (math.radians(-10), 0, math.radians(17)))
    for x, y, e, a in ((1.12, -1.75, 1.15, 0), (1.42, -1.55, 1.0, 1), (1.24, -2.02, .72, 2)):
        copia(V["zapallo"], (x, y, .125 * e), e, (0, 0, a))
    for q in range(5):
        copia(V["zanahoria"], (.92 + .03 * q, -2.12 + .05 * q, .035), 1.25, (0, math.pi / 2, .5 + .1 * q))
    copia(V["lechuga"], (-1.42, -1.35, .16), 1.2)
    # balanza colgante
    caño([(1.32, -1.0, 2.9), (1.32, -1.0, 2.35)], .008, hi)
    cil(1.32, -1.0, 2.2, .15, .06, oro, (math.pi / 2, 0, 0), .01, n=40)
    cil(1.32, -1.04, 2.2, .13, .01, liso("fffaf0", .4), (math.pi / 2, 0, 0), 0, n=40)
    caja(1.35, -1.05, 2.23, .012, .006, .11, liso("d82018", .4), 0, (0, .6, 0))
    for q in (0, 2.09, 4.19):
        caño([(1.32, -1.0, 2.04), (1.32 + .2 * math.cos(q), -1.0 + .2 * math.sin(q), 1.66)], .004, oro)
    torno([(0, 1.6), (.12, 1.61), (.21, 1.67), (.2, 1.672), (.11, 1.62), (0, 1.612)], liso("d8d8dc", .2, 1), (1.32, -1.0, 0), n=40)
    for q in range(5):
        copia(V["limon" if q % 2 else "tomate"], (1.32 + .08 * math.cos(q * 1.26), -1.0 + .08 * math.sin(q * 1.26), 1.69), .9, (q, q, 0))
    sol((24, 14, 0), 3.4, "fff2d8", .03)
    area((0, 4, 5.3), (0, 4, 0), 330, 5, "f4faff", 14, False)
    area((0, -5.5, 4.2), (0, 0, 1.0), 210, 3.2, "fff0dc", None, False)
    camara(-5.6, 1.5, 1.78, 71)


def ver_():
    return liso("7a9a4a", .7)


def ring():
    """ring de boxeo con público, reflectores y duelo de guitarras en la pantalla"""
    cielo("0a0e20", .3)
    rnd = random.Random(140)
    lona = revoque("d4dae6", "eef2fa", 2, .06, .7)
    caja(0, -1.6, -.05, 5.6, 9.6, .1, lona, 0)
    az, ro, bl = liso("1c4ab8", .5), liso("d02028", .45), liso("f4f6fa", .5)
    caja(0, 3.0, -.3, 6.0, .5, .56, az, .02)
    for s in (-1, 1):
        caja(s * 2.62, -1.6, .004, .36, 9.6, .02, az, 0)
    caja(0, 2.64, .004, 5.6, .32, .02, az, 0)
    # logo en la lona
    aro(0, -1.0, .0, 1.25, .012, ro)
    caja(0, -1.0, .002, .001, .001, .001, ro, 0)
    for k in range(5):
        a = k * 2 * math.pi / 5 + math.pi / 2
        recorte([(0, .16), (.045, .05), (.16, .045), (.07, -.03), (.1, -.14), (0, -.075), (-.1, -.14), (-.07, -.03), (-.16, .045), (-.045, .05)], ro if k % 2 else az, (1.02 * math.cos(a), -1.0 + .98 * math.sin(a), .008), .95, .006, (-math.pi / 2, 0, 0))
    # postes, sogas y protecciones
    me_ = liso("c0c4cc", .25, 1)
    for s, m in ((-1, ro), (1, az)):
        x, y = s * 2.35, 2.45
        cil(x, y, .75, .06, 1.6, me_, n=28)
        bola(x, y, 1.58, .08, liso("e0b040", .2, 1))
        caja(x - s * .1, y - .1, .74, .2, .2, 1.28, m, .06, (0, 0, math.pi / 4))
        for q in range(4):
            caja(x - s * .175, y - .175, .26 + q * .33, .21, .06, .2, bl, .025, (0, 0, s * -math.pi / 4))
    cols = (ro, bl, az, bl)
    for q in range(4):
        z = .34 + q * .33
        caño([(-2.3 + 4.6 * u / 20, 2.42, z - .012 * math.sin(math.pi * u / 20)) for u in range(21)], .024, cols[q])
        for s in (-1, 1):
            caño([(s * 2.32, 2.4, z), (s * 2.36, -6.4, z)], .024, cols[q])
    for x in (-.9, .9):
        caja(x, 2.42, .84, .035, .02, 1.05, bl, .004)
    # banquitos, baldes y guantes
    for s, m in ((-1, ro), (1, az)):
        cil(s * 1.72, 1.7, .44, .19, .05, m, n=36, bisel=.015)
        for q in range(3):
            a = q * 2.09 + .5
            caño([(s * 1.72 + .06 * math.cos(a), 1.7 + .06 * math.sin(a), .42), (s * 1.72 + .2 * math.cos(a), 1.7 + .2 * math.sin(a), 0)], .015, me_)
        cu = liso("c8202a" if s < 0 else "1c50c8", .28, barniz=.7)
        for d in (0, 1):
            gx, gy, gz = s * (2.12 - .02 * d), 2.12 - .16 * d, 1.42 - .1 * d
            pz = [bola(0, 0, 0, .115, cu, (.92, .82, 1.15)), bola(-s * .085, -.05, .03, .052, cu, (.8, .9, 1.4)), cil(0, 0, .15, .068, .12, cu, n=28, bisel=.01), cil(0, 0, .17, .071, .045, bl, n=28)]
            grupo(pz, (gx, gy, gz), 1.15, (0, .3 * s * (1 - 2 * d), .4 * s))
        caño([(s * 2.1, 2.12, 1.6), (s * 2.2, 2.3, 1.72), (s * 2.09, 1.98, 1.52)], .006, bl)
    # público en gradas
    piel = ("e8b48c", "c08a60", "8a5a3a", "f0c8a4")
    ropa = ("c83a3a", "3a62b8", "e0a030", "3a8a5a", "8a4aa0", "d8d8e0", "2a2a34", "e06a9a")
    gen = []
    for k in range(9):
        pz, cl = [], liso(ropa[k % 8], .8)
        pz.append(torno([(.0, .62), (.09, .6), (.19, .52), (.21, .3), (.17, 0)], cl, n=14))
        pz.append(bola(0, 0, .78, .115, liso(piel[k % 4], .6), (1, 1, 1.12)))
        pz.append(bola(0, .025, .83, .118, liso(("1a100a", "4a2a14", "8a5a28", "0c0a0c")[k % 4], .9), (1.03, 1, .85)))
        if k % 3 == 0:
            for s in (-1, 1):
                pz.append(tubo([(s * .19, 0, .5), (s * .3, -.02, .68), (s * .26, -.04, .95)], [.05, .045, .04], cl, n=8))
                pz.append(bola(s * .26, -.04, 1.0, .05, liso(piel[k % 4], .6)))
        elif k % 3 == 1:
            pz.append(tubo([(.19, 0, .5), (.31, -.05, .66), (.24, -.08, .98)], [.05, .045, .04], cl, n=8))
            pz.append(bola(.24, -.08, 1.03, .05, liso(piel[k % 4], .6)))
        gen.append(une(pz))
    cel = liso("dfeaff", .4, emite=9)
    for f in range(15):
        y, z = 5.2 + f * .95, -.55 + f * .46
        an = 3.4 + (y + 5.6) * .43
        caja(0, y + .3, z - .25, 26, .9, .5, liso("1a1c2a", .9), 0)
        x = -an - rnd.uniform(0, .5)
        while x < an:
            k = rnd.randrange(9)
            copia(gen[k], (x + rnd.uniform(-.06, .06), y, z + rnd.uniform(-.05, .08)), rnd.uniform(.95, 1.12), (0, 0, rnd.uniform(-.25, .25)))
            if rnd.random() < .05:
                caja(x + .24, y - .16, z + 1.1, .07, .012, .12, cel, 0)
            x += rnd.uniform(.5, .62)
    # pantalla gigante con duelo
    caja(0, 9.0, 6.55, 6.6, .4, 3.4, liso("14161e", .4, .5), .06)
    caja(-1.6, 8.76, 6.55, 3.16, .06, 3.1, liso("a8101c", .4, emite=.9), 0)
    caja(1.6, 8.76, 6.55, 3.16, .06, 3.1, liso("1030a0", .4, emite=1.1), 0)
    for s, c in ((-1, "ffd040"), (1, "f4f8ff")):
        guitarra((s * 1.7, 8.55, 6.25), "electrica", c, 2.9, (0, s * -.5, 0))
        for q in range(9):
            a = q * .7
            caja(s * 1.7 + 1.25 * math.cos(a), 8.72, 6.55 + 1.25 * math.sin(a), .5, .02, .03, liso("fff0c0", .4, emite=1.6), 0, (0, -a, 0))
    letrero("VS", 0, 8.5, 6.6, 1.25, liso("ffe050", .3, emite=4), .05)
    for z in (4.9, 8.2):
        caja(0, 8.75, z, 6.4, .1, .05, liso("ffd070", .3, emite=8), 0)
    # parrilla de luces
    tr = liso("8a8e98", .35, .9)
    for y in (-1.6, 2.4):
        for dz in (0, .28):
            caño([(-3.4, y, 5.35 + dz), (3.4, y, 5.35 + dz)], .03, tr)
        for q in range(18):
            x = -3.4 + q * .4
            caño([(x, y, 5.35 if q % 2 else 5.63), (x + .4, y, 5.63 if q % 2 else 5.35)], .016, tr)
    for s in (-1, 1):
        for dz in (0, .28):
            caño([(s * 3.0, -2, 5.35 + dz), (s * 3.0, 2.8, 5.35 + dz)], .03, tr)
    for q in range(6):
        x = -2.5 + q
        for y in (2.3,):
            pz = [cil(0, 0, 0, .15, .26, liso("16181e", .4, .5), n=32, r2=.11), cil(0, 0, -.135, .135, .012, liso("fff4dc", .3, emite=26), n=32)]
            grupo(pz, (x, y, 5.12), 1, (.32, 0, 0))
        foco((x, 2.2, 5.0), (x * .55, -.9, 0), 330, 24, ("fff0d8", "d8e8ff")[q % 2], .5, .06)
    for s, c in ((-1, "ff3040"), (1, "3070ff")):
        foco((s * 4.2, 4.5, 6.4), (s * .6, -1.2, .4), 900, 26, c, .6, .1)
    # guitarras del duelo, campana y micrófono
    guitarra((-1.2, -1.7, .52), "electrica", "e8202c", 1.45, (math.radians(-10), 0, math.radians(17)))
    guitarra((1.2, -1.7, .52), "electrica", "1c5ae0", 1.45, (math.radians(-10), 0, math.radians(-17)))
    ampli(-1.68, -.95, 0, .62, .6, "1c1c22", "8a2a2a", .2)
    ampli(1.68, -.95, 0, .62, .6, "1c1c22", "2a4a9a", -.2)
    caño([(0, 1.0, 5.3), (0, 1.0, 3.35)], .008, liso("101010", .5))
    pz = [torno([(.0, -.19), (.03, -.18), (.045, -.12), (.05, .1), (.03, .13), (0, .13)], me_, n=28), torno([(.052, -.14), (.055, -.02)], liso("2a2c34", .5, .5), n=28), bola(0, 0, -.19, .055, liso("50545e", .5, .8), (1, 1, 1.2))]
    grupo(pz, (0, 1.0, 3.2), 1.25)
    # haces de colores que cruzan el techo
    for q in range(8):
        x = -4.2 + q * 1.2
        foco((x, 6.5, 7.6), (x * -.5, 1.5, 11 if q % 2 else 9.5), 900, 13, ("ff3050", "ffd060", "4080ff", "ffffff")[q % 4], .5, .05)
        cil(x, 6.5, 7.5, .16, .22, liso("16181e", .4, .5), n=24)
    for x in (-6.4, -3.2, 0, 3.2, 6.4):
        for dz in (0, .4):
            caño([(x, 3, 11.2 + dz), (x, 26, 11.2 + dz)], .05, tr)
        for q in range(13):
            y = 3.4 + q * 1.7
            caño([(x, y, 11.2), (x, y + .85, 11.6), (x, y + 1.7, 11.2)], .025, tr)
            caja(x, y, 11.1, .5, .3, .12, liso("16181e", .4, .5), .02)
            caja(x, y, 11.03, .44, .24, .02, liso(("fff0d8", "ff6a80", "80a8ff")[(q + int(x)) % 3], .3, emite=14), 0)
    for q in range(5):
        caño([(-8, 4 + q * 4.6, 11.4), (8, 4 + q * 4.6, 11.4)], .05, tr)
    niebla(.03, "dfe6ff", ((0, 3, 5), (11, 12, 10.4)))
    area((0, 4.2, 6.2), (0, 12, 3), 420, 5, "8a9ae0", None, False)
    area((0, -5.5, 4.4), (0, 0, 1.0), 170, 3.2, "f4ecff", None, False)
    camara(-5.6, 1.45, 1.9, 71)


def hielo(h="cdeafa", rug=.12, v=.55, emite=0):
    """hielo: translúcido, con burbujas y grietas"""
    m, nt, b = nuevo("hielo")
    t = textura(nt, "ShaderNodeTexNoise", 3.2, Detail=9, Roughness=.7, Distortion=1.2)
    r = rampa(nt, t.outputs["Fac"], [(.3, h), (.55, "ffffff"), (.75, h)])
    nt.links.new(r.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value, b.inputs["Transmission Weight"].default_value, b.inputs["IOR"].default_value = rug, v, 1.31
    b.inputs["Coat Weight"].default_value = .6
    if emite:
        nt.links.new(r.outputs["Color"], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = emite
    relieve(nt, b, t.outputs["Fac"], .35, .02)
    return m


def pinta(g, mat):
    """cambia todos los materiales de un grupo"""
    for o in g.children_recursive:
        if o.type in ("MESH", "CURVE", "FONT"):
            o.data.materials.clear()
            o.data.materials.append(mat)
    return g


def iglu():
    """sala de conciertos de hielo: cúpula de bloques, instrumentos de hielo y aurora en la entrada"""
    cielo("0a1430", .35)
    rnd = random.Random(135)
    # cúpula de bloques, con la luz azul filtrándose por las juntas
    cy = -.6
    R = 4.1
    mats = [hielo("5aa8dc", .14, .2), hielo("3f90cc", .14, .2), hielo("82c4ec", .14, .2)]
    filas = 11
    for f in range(filas):
        e0, e1 = f * math.pi / 2 / filas, (f + 1) * math.pi / 2 / filas - (.05 if f == filas - 1 else 0)
        n = max(6, int(2 * math.pi * R * math.cos((e0 + e1) / 2) / .85))
        da = math.pi / n * .972
        ge = .009
        piezas = []
        for m in mats:
            v = []
            for e in (e0 + ge, e1 - ge):
                for rr in (R - .15, R + .15):
                    for s_ in (-1, 1):
                        v.append((rr * math.cos(e) * math.sin(s_ * da), rr * math.cos(e) * math.cos(s_ * da), rr * 1.28 * math.sin(e) + .1))
            me = bpy.data.meshes.new("blo")
            me.from_pydata(v, [], [(0, 1, 5, 4), (3, 2, 6, 7), (2, 0, 4, 6), (1, 3, 7, 5), (4, 5, 7, 6), (2, 3, 1, 0)])
            piezas.append(pone(objeto("blo", me, (0, -90, 0), (0, 0, 0)), m, .045))
        for k in range(n):
            a = 2 * math.pi * (k + (f % 2) * .5) / n
            em = (e0 + e1) / 2
            x, y, z = R * math.cos(em) * math.sin(a), cy + R * math.cos(em) * math.cos(a), R * 1.28 * math.sin(em) + .1
            if y > 1.2 and abs(x) < 1.5 and z < 2.7 or y < cy - 1.7:
                continue
            copia(piezas[rnd.randrange(3)], (0, cy, 0), 1, (0, 0, -a))
    v, fz = [], []
    m_ = 48
    for j in range(17):
        e = j / 16 * math.pi / 2
        for i in range(m_):
            a = 2 * math.pi * i / m_
            v.append(((R + .22) * math.cos(e) * math.sin(a), cy + (R + .22) * math.cos(e) * math.cos(a), (R + .22) * 1.28 * math.sin(e) + .1))
    for j in range(16):
        for i in range(m_):
            q = [j * m_ + i, j * m_ + (i + 1) % m_, (j + 1) * m_ + (i + 1) % m_, (j + 1) * m_ + i]
            c = [sum(v[w][d] for w in q) / 4 for d in range(3)]
            if c[1] > 1.2 and abs(c[0]) < 1.6 and c[2] < 2.8 or c[1] < cy - 1.4:
                continue
            fz.append(q)
    me = bpy.data.meshes.new("cu")
    me.from_pydata(v, [], fz)
    pone(objeto("cu", me, (0, 0, 0), (0, 0, 0)), liso("1060ff", .8, emite=1.1))
    # arco de entrada tallado
    ar = hielo("a8dcf8", .1, .4, .12)
    pts = [(1.42 * math.cos(math.pi * q / 24), 3.15, 1.5 + 1.42 * math.sin(math.pi * q / 24)) for q in range(25)]
    caño([(1.42, 3.15, 0)] + pts + [(-1.42, 3.15, 0)], .17, ar)
    hue = [(1.4, -.2, 1), (1.4, 1.5, 1)] + [(1.4 * math.cos(math.pi * q / 16), 1.5 + 1.4 * math.sin(math.pi * q / 16)) for q in range(1, 16)] + [(-1.4, 1.5, 1), (-1.4, -.2, 1)]
    mur = silueta([(-2.0, -.4, 1), (2.0, -.4, 1), (2.0, 2.5, 1), (1.5, 3.3, 1), (-1.5, 3.3, 1), (-2.0, 2.5, 1)], .3, mats[0], .02, [hue])
    mur.location = (0, 3.22, 0)
    for q in range(0, 25, 2):
        x, y, z = pts[q]
        torno([(.05, 0), (.03, -.12), (0, -.3 - .16 * rnd.random())], ar, (x * .93, 3.05, z - .1 if q not in (0, 24) else z), n=10)
    # piso de nieve
    ni = por_altura([(0, "7aa8d8"), (.5, "b8d8f4"), (1, "e8f4ff")], -.1, .16, .3, 2.0, .7)
    terreno(lambda x, y: .03 * ruido(x * 1.4, y * 1.4, 1, 5) + .2 * smooth((math.hypot(x, y - cy) - 3.0) / 1.0) * (0 if (abs(x) < 1.2 and y > 1) else 1), -4.4, 4.4, -6, 4, 150, ni)
    terreno(lambda x, y: .12 * ruido(x * .3, y * .3, 4, 5) - .04 + .8 * smooth((y - 16) / 20) * abs(ruido(x * .1, y * .1, 7, 3)), -30, 30, 3.4, 60, 120, ni)
    # afuera: pinos, montaña, estrellas y aurora
    pv = liso("1c4a44", .8)
    nv = liso("e4f2ff", .7)
    for x, y, h in ((-3.2, 12, 3.4), (-1.9, 15, 3.0), (2.4, 13, 3.8), (3.6, 17, 3.4), (-4.6, 18, 4.2), (1.0, 22, 3.0), (5.2, 21, 4.0)):
        pino(x, y, h, pv, int(x * 10), nv, .0)
    estrellas(150, 5, 95, 6, 60, 34)
    for q, (x0, c1, c2, z0) in enumerate(((-9, "30ffa0", "20a0ff", 4), (4, "60ffc0", "b050ff", 8), (-2, "40f0b0", "6060ff", 13))):
        m, nt, b = nuevo("aur")
        tc, sx = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Generated"], sx.inputs[0])
        r = rampa(nt, sx.outputs["Z"], [(0, "000000"), (.12, c1), (.45, c2), (1, "000000")])
        nt.links.new(r.outputs["Color"], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = 1.5
        b.inputs["Base Color"].default_value = rgb("000000")
        b.inputs["Alpha"].default_value = 1
        v = []
        for i in range(81):
            u = i / 80
            x = x0 - 22 + 44 * u
            y = 86 + 4 * math.sin(u * 9 + q)
            zz = z0 + 3 * math.sin(u * 7 + q * 2) + 5 * u
            v += [(x, y, zz), (x + 1.2, y, zz + 7 + 3 * math.sin(u * 23 + q))]
        me = bpy.data.meshes.new("au")
        me.from_pydata(v, [], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(80)])
        # se funde con el cielo por transparencia
        mx, tr = nt.nodes.new("ShaderNodeMixShader"), nt.nodes.new("ShaderNodeBsdfTransparent")
        ra = rampa(nt, sx.outputs["Z"], [(0, "000000"), (.2, "b0b0b0"), (.5, "606060"), (1, "000000")])
        nt.links.new(ra.outputs["Color"], mx.inputs[0])
        nt.links.new(tr.outputs[0], mx.inputs[1])
        nt.links.new(b.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
        pone(objeto("au", me, (0, 0, 0), (0, 0, 0)), m, 0, True)
    # instrumentos de hielo sobre pedestales
    cla, ped = hielo("a8e4ff", .05, .5, .2), hielo("5cb0e8", .12, .35, .06)
    for x, y, h in ((-1.45, .2, .62), (1.5, .3, .62)):
        cil(x, y, h / 2, .4, h, ped, n=8, bisel=.03, r2=.33)
        punto((x, y - .5, .2), 9, "40c0ff", .1)
    pinta(violin((-1.45, .15, 1.28), 1.9, (math.radians(-6), 0, .22)), cla)
    pinta(arpa((1.5, .3, .62), 1.05, (0, 0, -.35)), cla)
    pinta(guitarra((-1.2, -1.75, .52), "acustica", "c98a4a", 1.42, (math.radians(-10), 0, math.radians(17))), hielo("9cdcff", .05, .45, .2))
    # marimba de barras de hielo y tambor
    pz = [caja(0, 0, .5, 1.0, .06, .06, ped, .015), caja(0, .26, .5, 1.0, .06, .06, ped, .015)]
    for q in range(8):
        pz.append(caja(-.43 + q * .123, .13, .56, .098, .52 - q * .035, .05, cla, .018))
    for sx in (-1, 1):
        pz.append(caja(sx * .46, .13, .25, .07, .3, .5, ped, .02))
    grupo(pz, (1.2, -1.85, 0), .95, (0, 0, -.32))
    for d in (-.1, .16):
        caño([(1.1 + d, -2.0, .6), (1.22 + d, -1.72, .66)], .01, madera("5a3418", "a06a3a", "y", .6, 0))
        bola(1.22 + d, -1.72, .66, .032, liso("ff5a7a", .6))
    # faroles y velas en la nieve
    for x, y in ((-1.0, 2.4), (1.0, 2.4), (-2.1, -1.2), (2.15, -.9), (-.95, .9), (.95, 1.0)):
        for q in range(8):
            a = q * math.pi / 4
            caja(x + .1 * math.cos(a), y + .1 * math.sin(a), .1, .075, .03, .2, ped, .01, (0, 0, a + math.pi / 2))
        llama(x, y, .06, .17, .03, int(x * 7))
        punto((x, y, .28), 11, "ffa850", .05)
    # araña de hielo colgando
    caño([(0, -.2, 4.25), (0, -.2, 5.3)], .012, ped)
    for rr, z, n in ((.62, 4.1, 14), (.42, 3.92, 11), (.2, 3.76, 7)):
        aro(0, -.2, z + .1, rr, .02, ped)
        for k in range(n):
            a = 2 * math.pi * k / n
            torno([(.028, .1), (.022, 0), (0, -.24)], cla, (rr * math.cos(a), -.2 + rr * math.sin(a), z), n=8)
    punto((0, -.2, 4.0), 26, "a0e0ff", .2)
    foco((-2.4, -2.6, .3), (-1.6, 1.8, 3.2), 330, 74, "ff30b0", .8, .2)
    foco((2.4, -2.6, .3), (1.6, 1.8, 3.2), 330, 74, "7a40ff", .8, .2)
    sol((50, 0, 200), .35, "90c0ff", .02)
    area((0, -5.3, 4.2), (0, -1, .4), 46, 3, "e8f0ff", None, False)
    camara(-5.6, 1.45, 1.85, 71)


def cubierta():
    """cubierta de un transatlántico en una noche estrellada, con los atriles de la orquesta"""
    cielo_degrade([(0, "2a3a6a"), (.2, "14204a"), (1, "040818")], .9)
    rnd = random.Random(136)
    est = liso("ffffff", 1, emite=6)
    for _ in range(420):
        bola(rnd.uniform(-66, 66), 96, rnd.uniform(1, 80), rnd.choice((.05, .06, .08, .15)), est)
    agua(-90, 90, -8, 100, -6.5, "0a1c38", .3, .5, .06)
    # hielo a lo lejos
    ih = revoque("b8d4ec", "eaf6ff", .4, .6, .5)
    roca(11, 74, -5.6, 7.5, ih, 3, (1.3, .8, 1.15), 5)
    roca(20, 82, -6, 5, ih, 6, (1.2, .8, .9), 5)
    piso_tablas(madera("8a6238", "d0a066", "y", .32, .35), -2.7, 2.75, -6.5, 34, .13)
    bl, cre, neg = liso("f4f2ea", .3, barniz=.5), liso("e8d8b0", .4), liso("14161c", .4)
    lat = liso("e0b048", .2, 1)
    # superestructura a la izquierda
    caja(-2.95, 14, 1.35, .3, 41, 2.7, bl, 0)
    caja(-2.5, 14, 2.78, 1.35, 41, .1, bl, .02)
    caja(-2.5, 14, 2.7, 1.3, 41, .05, madera("6a4424", "b08050", "y", .5, .2), 0)
    lu = liso("ffd890", .4, emite=2.3)
    for k in range(15):
        y = -3.4 + k * 1.5
        if k % 4 == 2:
            caja(-2.78, y, 1.12, .06, .86, 2.1, madera("4a2412", "8a5030", "z", .4, .5), .02)
            caja(-2.74, y, 1.62, .05, .46, .56, lu, .02)
            bola(-2.72, y + .34, 1.05, .03, lat)
        else:
            for a, b, m in ((.8, 1.02, lat), (.7, .92, lu)):
                caja(-2.79 + .02 * (m is lu), y, 1.62, .06, a, b, m, .06)
            caja(-2.75, y, 1.62, .04, .03, .92, lat, 0)
            caja(-2.75, y, 1.72, .04, .7, .03, lat, 0)
        if k % 2 == 0:
            cil(-2.2, y + .75, 2.62, .11, .05, lat, n=28)
            bola(-2.2, y + .75, 2.56, .085, liso("ffe4b0", .3, emite=9), (1, 1, .7))
            if k < 11:
                punto((-2.15, y + .75, 2.4), 34, "ffcf90", .09)
    # columnas y barandas a la derecha
    for k in range(12):
        y = -4.2 + k * 1.6
        cil(2.55, y, .55, .032, 1.1, bl, n=16)
        bola(2.55, y, 1.12, .045, bl)
    for z in (.28, .54, .8):
        caño([(2.55, -6, z), (2.55, 34, z)], .016, bl)
    caño([(2.55, -6, 1.08), (2.55, 34, 1.08)], .042, madera("5a3018", "a86a38", "y", .3, .7))
    for k in range(6):
        y = 1.2 + k * 5
        caño([(-1.9, y, 0), (-1.9, y, 2.72)], .04, bl)
    # botes salvavidas en sus pescantes
    for k in range(4):
        y = 4.6 + k * 6.2
        me = bpy.data.meshes.new("bot")
        v, f = [], []
        for j in range(17):
            u = -1 + j / 8
            a, h = .62 * (1 - abs(u) ** 2.6), .1 * u * u
            for i in range(13):
                q = math.pi * i / 12
                v.append((2.75 + a * math.cos(q), y + 2.2 * u, 2.95 + h * 1.6 - (.62 + 0 * h) * (1 - abs(u) ** 5) * math.sin(q) ** .8))
        for j in range(16):
            for i in range(12):
                f.append((j * 13 + i, j * 13 + i + 1, (j + 1) * 13 + i + 1, (j + 1) * 13 + i))
        me.from_pydata(v, [], f)
        o = pone(objeto("bot", me, (0, 0, 0), (0, 0, 0)), bl, 0, True)
        md = o.modifiers.new("s", "SOLIDIFY")
        md.thickness = .04
        caja(2.75, y, 2.98, 1.0, 3.5, .06, tela("8a8070", "a89c88", 60), .02)
        for j in (0, 1):
            pt = [(2.75 + (.66 * (1 - abs(u) ** 2.6)) * -1, y + 2.2 * u, 2.93 + .16 * u * u) for u in [-1 + w / 10 for w in range(21)]]
        caño(pt, .03, madera("5a3018", "a86a38", "y", .4, .5))
        for s in (-1, 1):
            yy = y + s * 1.6
            caño([(2.35, yy, 0), (2.35, yy, 2.9), (2.42, yy, 3.5), (2.62, yy, 3.86), (2.8, yy, 3.8)], .05, bl)
            for d in (-.04, .04):
                caño([(2.78 + d, yy, 3.8), (2.78 + d, yy, 3.05)], .012, liso("d8c8a0", .8))
            cil(2.78, yy, 3.7, .06, .08, madera("5a3018", "a86a38", "y", .4, .5), (0, math.pi / 2, 0), n=20)
    # chimeneas
    for k in range(3):
        y = 12 + k * 11
        x = -6.2
        torno([(1.7, 2.5), (1.62, 9.6)], liso("d89a40", .5), (x, y, 0), (-.08, 0, 0), n=48)
        torno([(1.64, 9.6), (1.6, 12.2), (1.45, 12.2), (1.45, 11.6)], neg, (x, y, 0), (-.08, 0, 0), n=48)
        caño([(x + 1.6, y, 11.8), (2.4, y - 5, 3.6)], .014, neg)
    # salvavidas y reposeras
    ani, roj = liso("f8f4ea", .5), liso("d02a28", .5)
    aro(-2.7, .85, 1.7, .27, .075, ani, (0, math.pi / 2, 0)) if False else None
    for y in (6.0,):
        aro(2.5, y, .62, .27, .07, ani, (0, math.pi / 2, 0))
    te, re = madera("6a3c1e", "b8783e", "x", .5, .3), tela("b8c4d8", "d4dcea", 60)
    for y in (2.8, 4.9, 7.0):
        p = [caja(0, 0, .34, .54, .86, .04, re, .01), caja(0, .62, .6, .54, .04, .66, re, .01, (-.6, 0, 0)), caja(0, -.72, .2, .52, .56, .04, re, .01, (.35, 0, 0))]
        for s in (-1, 1):
            p += [caño([(s * .3, -.95, .08), (s * .3, -.4, .33), (s * .3, .42, .36), (s * .3, .84, .94)], .022, te), caño([(s * .3, -.3, .34), (s * .3, .3, 0)], .02, te), caño([(s * .3, .4, .34), (s * .3, -.1, 0)], .02, te), caja(s * .32, .02, .54, .06, .7, .03, te, .01)]
        grupo(p, (-1.95, y, 0), .92, (0, 0, -math.pi / 2 - .15))
    # orquesta: sillas, violines, chelo y atriles con partituras
    for x, y, a in ((-1.0, .55, .5), (-.05, 1.35, 0), (1.05, .75, -.55), (1.85, -.35, -1.0)):
        silla((x, y + .2, 0), a, 1)
    violin((-1.0, .42, .74), 1.25, (math.radians(-16), .25, .5))
    violin((-.05, 1.22, .74), 1.25, (math.radians(-16), -.2, 0), "a85a20")
    violin((1.02, .36, .8), 2.6, (math.radians(-12), 0, -.3), "7a3a14")
    violin((1.8, -.46, .74), 1.25, (math.radians(-16), .2, -.9))
    for x, y, a in ((-1.25, -.3, .35), (.0, .5, 0), (1.45, -.6, -.45)):
        caño([(x, y, .05), (x, y, 1.05)], .012, lat)
        for q in (0, 2.1, 4.2):
            caño([(x, y, .3), (x + .2 * math.cos(q), y + .2 * math.sin(q), 0)], .01, lat)
        p = [caja(0, 0, 0, .46, .015, .32, lat, .004), caja(-.1, -.012, .01, .19, .008, .26, liso("fff8e4", .8), 0), caja(.1, -.012, .01, .19, .008, .26, liso("fff8e4", .8), 0)]
        for d in (-.1, .1):
            for q in range(5):
                p.append(caja(d, -.018, -.08 + q * .045, .15, .002, .006, neg, 0))
        grupo(p, (x, y - .02, 1.17), 1, (-.35, 0, a))
        punto((x, y - .25, 1.45), 5, "ffd8a0", .05)
    guitarra((-1.22, -1.72, .52), "acustica", "b0662a", 1.42, (math.radians(-10), 0, math.radians(17)))
    # estuche de violín, farol
    es = liso("1a120e", .4, barniz=.5)
    pz = [silueta([(x * 1.35, z * 1.15) for x, z in ((0, -.22), (.12, -.2), (.13, -.05), (.09, .08), (.06, .3), (0, .33), (-.06, .3), (-.09, .08), (-.13, -.05), (-.12, -.2))], .1, es, .02)]
    grupo(pz, (1.2, -1.7, .08), 1.35, (math.pi / 2 * 0 - math.pi / 2, 0, .7))
    x, y = 1.42, -1.15
    cil(x, y, .05, .12, .1, lat, n=32)
    cil(x, y, .22, .085, .22, liso("fff0d0", .05, vidrio=1), n=32)
    llama(x, y, .12, .16, .03, 3)
    torno([(.11, .34), (.05, .42), (.03, .47), (0, .47)], lat, (x, y, 0), n=32)
    caño([(x - .1, y, .33), (x - .1, y, .5), (x, y, .6), (x + .1, y, .5), (x + .1, y, .33)], .008, lat)
    punto((x, y - .1, .3), 20, "ffb860", .06)
    area((0, -5.5, 4.4), (0, 0, 1.0), 170, 3.2, "ffe8cc", None, False)
    area((3.4, -2, 5), (0, 1, .5), 90, 3, "88a8ff", None, False)
    camara(-5.6, 1.5, 1.95, 71)
