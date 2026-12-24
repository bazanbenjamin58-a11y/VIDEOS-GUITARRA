def mosaico(c1, c2, c3, lado=.2):
    """azulejo andaluz: estrella y rombo por color de vértice en una placa (devuelve función que arma paños)"""
    ms = [liso(c, .12, barniz=.8) for c in (c1, c2, c3)]
    n = 16
    v = [(-lado / 2 + lado * i / n, 0, -lado / 2 + lado * j / n) for j in range(n + 1) for i in range(n + 1)]
    f, idx = [], []
    for j in range(n):
        for i in range(n):
            u, w = abs((i + .5) / n * 2 - 1), abs((j + .5) / n * 2 - 1)
            f.append((j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i))
            r, a = math.hypot(u, w), math.atan2(w, u)
            est = .62 + .2 * math.cos(8 * a)
            idx.append(1 if r < est * .42 else 0 if r < est else 2 if u + w > 1.5 else 1 if u + w > 1.28 else 0 if max(u, w) > .93 else 1 if r < est + .13 else 2 if (u + w) < 1.12 and min(u, w) < .2 else 1)
    me = bpy.data.meshes.new("mos")
    me.from_pydata(v, [], f)
    for m in ms:
        me.materials.append(m)
    for p, k in zip(me.polygons, idx):
        p.material_index = k
    o = bpy.data.objects.new("mos", me)
    C.collection.objects.link(o)
    o.location = (0, -95, 0)
    s = o.modifiers.new("s", "SOLIDIFY")
    s.thickness = -.012
    return o


def patio_andaluz():
    """patio cordobés: arcos sobre columnas, fuente, azulejos, naranjos y macetas azules con geranios"""
    rnd = random.Random(156)
    cielo_degrade([(0, "fff0d4"), (.12, "d4ecfc"), (.4, "58a8ee"), (1, "1a5cc0")], 1.0)
    cal = [revoque(a, b, 1.5, .2) for a, b in (("ece0cc", "fdf6ea"), ("e6d8c0", "f8eedc"))]
    ba = [revoque(a, b, 5, .35) for a, b in (("a8522e", "d07c52"), ("98482a", "c06a42"), ("b8623a", "dc8c60"))]
    hie, mad = liso("1a1a1e", .45, .7), madera("3a1c0c", "80482a", "z", .55, .2)
    pie = [revoque(a, b, 5, .3) for a, b in (("d8c8a8", "f0e4cc"), ("ccb894", "e6d6b8"))]
    AN, FO, ZA = 2.42, 4.5, 2.05
    ARC = [(-1.72, .6), (0, .84), (1.72, .6)]

    def hueco(x, z):
        if z < ZA:
            return abs(x) < AN - .14
        return any(math.hypot(x - c, (z - ZA) * .92) < r for c, r in ARC)
    paño_calado(-AN - .1, AN + .1, 0, 3.5, FO, cal[0], hueco, 200, .36)
    for c, r in ARC:
        n = 15 if r > .7 else 11
        for q in range(n):
            a = math.pi * (q + .5) / n
            caja(c + (r + .1) * math.cos(a), FO - .02, ZA + (r + .1) / .92 * math.sin(a), .22, .1, (r + .2) * math.pi / n * .95, ba[q % 3] if q % 2 else pie[0], .014, (0, -a, 0))
    mar = revoque("cfc6b8", "f4eee4", 2.5, .1, .35)
    for x in (-1.0, 1.0):
        torno([(.19, 0), (.19, .09), (.15, .12), (.16, .17), (.12, .22), (.108, .4), (.1, 1.62), (.125, 1.65), (.11, 1.68), (.13, 1.74), (.2, 1.86)], mar, (x, FO + .16, 0), n=40)
        caja(x, FO + .16, 1.95, .44, .42, .2, mar, .02)
        for q in range(8):
            a = q * math.pi / 4
            o = bola(x + .15 * math.cos(a), FO + .16 + .15 * math.sin(a), 1.8, .05, mar, (.6, 1, 1.5))
            o.rotation_euler = (0, .5, a)
    # azulejos de zócalo
    mz = mosaico("1c4a9c", "f4f0e4", "e8a828")
    cen = [liso(c, .12, barniz=.8) for c in ("1c4a9c", "f0c040")]

    def zocalo(eje, fijo, a0, a1, s=1, h=5):
        n = int((a1 - a0) / .202)
        for i in range(n):
            for j in range(h):
                p = a0 + .101 + i * .202
                copia(mz, (p, fijo, .19 + j * .202) if eje == "x" else (fijo, p, .19 + j * .202), 1, (0, 0, 0 if eje == "x" else s * math.pi / 2))
        for z, k, g in ((.05, 0, .09), (.12 + h * .202, 0, .06), (.18 + h * .202, 1, .035)):
            c = (a0 + a1) / 2
            caja(*((c, fijo, z, a1 - a0, .05, g) if eje == "x" else (fijo, c, z, .05, a1 - a0, g)), cen[k], .008)
    for s in (-1, 1):
        caja(s * (AN + .2), 1.6, 3.2, .4, 6.6, 6.4, cal[1], 0)
        zocalo("y", s * (AN - .01), -1.6, FO, -s)
    # galería de atrás con puerta, farol y vigas
    G = FO + 2.4
    caja(0, G + .1, 1.8, 5.4, .2, 3.8, cal[0], 0)
    zocalo("x", G - .02, -2.4, -.72)
    zocalo("x", G - .02, .72, 2.4)
    caja(0, G - .03, 1.05, 1.16, .1, 2.1, mad, .015)
    cil(0, G - .03, 2.1, .58, .1, mad, (math.pi / 2, 0, 0), n=40)
    for x in (-.3, .3):
        for z in (.45, 1.05, 1.65):
            caja(x, G - .1, z, .42, .05, .46, madera("2a1408", "6a3a20", "z", .5, .3), .02)
            for d in (-.16, .16):
                for e in (-.18, .18):
                    bola(x + d, G - .13, z + e, .018, liso("c89a4a", .3, 1))
    for q in range(13):
        a = math.pi * q / 12
        caja(.68 * math.cos(a), G - .06, 2.1 + .68 * math.sin(a), .16, .12, .17, ba[q % 3], .015, (0, -a, 0))
    for k in range(9):
        caja(-2.3 + k * .575, FO + 1.3, 3.22, .12, 2.6, .16, mad, .015)
    caja(0, FO + 1.3, 3.4, 5.2, 2.6, .1, cal[1], 0)
    farol((0, FO + 1.0, 2.62), 1.25, 34, "ffbe6a")
    caño([(0, FO + 1.0, 3.18), (0, FO + 1.0, 3.3)], .01, hie)
    # planta alta: cornisa, ventanas con rejas, postigos y tejas
    caja(0, FO - .05, 3.5, 2 * AN + .2, .5, .13, pie[0], .03)
    caja(0, FO + .13, 5.0, 2 * AN + .2, .3, 2.9, cal[1], 0)
    ver = liso("2a6a52", .4, barniz=.3)
    vis = liso("20304a", .08, barniz=1)
    for c in (-1.62, 0, 1.62):
        caja(c, FO - .04, 4.62, .74, .08, 1.5, vis, .01)
        caja(c, FO - .07, 4.62, .05, .06, 1.5, pie[0], .004)
        for z in (4.3, 4.85):
            caja(c, FO - .07, z, .74, .06, .04, pie[0], .004)
        caja(c, FO - .06, 5.44, .98, .16, .12, ba[0], .02)
        for s in (-1, 1):
            p = [caja(0, 0, 0, .38, .04, 1.5, ver, .008)] + [caja(0, -.025, -.62 + .1 * q, .3, .02, .06, ver, .004, (.5, 0, 0)) for q in range(13)]
            grupo(p, (c + s * .58, FO - .1, 4.62), 1, (0, 0, s * .35))
        # balcón
        caja(c, FO - .3, 3.84, 1.16, .5, .06, pie[1], .015)
        for z in (3.9, 4.42):
            caño([(c - .55, FO - .06, z), (c - .55, FO - .52, z), (c + .55, FO - .52, z), (c + .55, FO - .06, z)], .014, hie)
        for q in range(15):
            x = c - .55 + q * 1.1 / 14
            cil(x, FO - .52, 4.16, .008, .52, hie, n=8, bisel=0)
            if q % 2:
                aro(x, FO - .52, 4.16, .038, .006, hie, (math.pi / 2, 0, 0))
    te = [revoque(a, b, 6, .5) for a, b in (("a04828", "d07848"), ("8a3c22", "b85e38"), ("b8643c", "e09060"))]
    for f_ in range(2):
        for k in range(24):
            for q in range(3):
                o = cil(-AN - .1 + k * .212, FO - .3 + q * .3 + f_ * .02, 6.42 + q * .13, .1, .36, te[(k * 5 + q * 3 + f_) % 3], (math.pi / 2 - .4, 0, 0), .01, .085, 18)
        break
    caja(0, FO + .1, 6.34, 2 * AN + .3, .8, .1, mad, .01)
    for s in (-1, 1):
        for k in range(17):
            cil(s * (AN - .1), -1.0 + k * .34, 6.42, .1, .4, te[(k * 7) % 3], (0, math.pi / 2 - s * .4, 0), .01, .085, 18)
    # piso: barro con olambrillas y canto rodado
    for j in range(24):
        for i in range(-7, 8):
            x, y = i * .43 + (.215 if j % 2 else 0), -5.5 + j * .43
            if math.hypot(x, y - 2.0) < 1.12:
                continue
            caja(x, y, -.05 + rnd.uniform(-.003, .003), .418, .418, .1, rnd.choice(ba), .012)
            if (i + j) % 3 == 0:
                caja(x + .215, y + .215, .002, .12, .12, .012, cen[0] if j % 2 else liso("f4f0e4", .2, barniz=.7), .003, (0, 0, math.pi / 4))
    caja(0, 0, -.13, 8, 16, .1, revoque("7a5a40", "9a7858", 6, .4), 0)
    # fuente octogonal
    FX, FY = 0, 2.0
    pi2 = revoque("d8ccb8", "f6eee0", 4, .2, .5)
    for q in range(8):
        a = (q + .5) * math.pi / 4
        n_ = Vector((math.cos(a), math.sin(a), 0))
        L = .72
        c = Vector((FX, FY, 0)) + n_ * .88
        caja(c.x, c.y, .22, .16, L, .44, pi2, .02, (0, 0, a))
        caja(c.x + n_.x * .02, c.y + n_.y * .02, .47, .24, L + .1, .07, pi2, .02, (0, 0, a))
        t = Vector((-n_.y, n_.x, 0))
        for k in range(-1, 2):
            p = c + n_ * .09 + t * k * .206
            copia(mz, (p.x, p.y, .21), 1.0, (0, 0, a + math.pi / 2))
    ag = liso("3aa0b8", .03, barniz=1)
    cil(FX, FY, .36, .84, .02, ag, n=48, bisel=0)
    torno([(.14, .3), (.1, .4), (.07, .55), (.09, .75), (.12, .82), (.4, .92), (.48, 1.0), (.47, 1.02), (.38, .97), (.1, .93), (.06, .95), (.06, 1.18), (.1, 1.24), (.2, 1.3), (.21, 1.33), (.05, 1.31), (0, 1.36)], pi2, (FX, FY, 0), n=48)
    cil(FX, FY, .985, .4, .01, ag, n=40, bisel=0)
    ch = liso("dff6ff", .05, barniz=1, emite=.12)
    for q in range(12):
        a = q * math.pi / 6
        caño([(FX + (.08 + .3 * u) * math.cos(a), FY + (.08 + .3 * u) * math.sin(a), 1.36 + 1.0 * u - 1.4 * u * u) for u in [k / 12 for k in range(13)]], .006, ch)
        caño([(FX + (.46 + .22 * u) * math.cos(a + .2), FY + (.46 + .22 * u) * math.sin(a + .2), 1.01 + .1 * u - .74 * u * u) for u in [k / 12 for k in range(13)]], .007, ch)
    for _ in range(110):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(.1, .7)
        bola(FX + r * math.cos(a), FY + r * math.sin(a), rnd.uniform(.4, 1.4), rnd.uniform(.005, .012), ch)
    # macetas azules con geranios
    az = [liso(c, .18, barniz=.9) for c in ("1c4a9c", "2a62bc", "1c4a9c")]
    vh = [liso(c, .55, barniz=.1) for c in ("2f7a34", "4a9a44", "3a8a3a")]
    flo = [[liso(c, .6, emite=.06) for c in p] for p in (("e8283c", "f04a50"), ("f0489a", "f878b8"), ("ffffff", "fff0f4"), ("f0642c", "f88a4a"))]
    ram = [hojas(110, .15, .085, vh, k) for k in range(3)]
    flr = [hojas(46, .16, .052, p, k + 9) for k, p in enumerate(flo)]
    pot = grupo([torno([(.055, 0), (.085, .15), (.1, .155), (.1, .18), (.08, .18), (.075, .16), (0, .16)], az[0], n=26)], (0, -95, 0))
    for o in ram + flr:
        o.location = (0, -95, 0)

    def geranio(x, y, z, k, e=1.0):
        g = grupo([torno([(.055, 0), (.085, .15), (.1, .155), (.1, .18), (.08, .18), (.075, .16), (0, .16)], az[k % 3], n=24)], (x, y, z), e)
        copia(ram[k % 3], (x, y, z + .25 * e), (e, e, .8 * e), (0, 0, k))
        copia(flr[k % 4], (x, y, z + .3 * e), (1.05 * e, 1.05 * e, .85 * e), (0, 0, k * 2))
    k = 0
    for s in (-1, 1):
        for fz, z in enumerate((1.62, 2.3, 2.98, 3.66, 4.34)):
            for y in (.35, 1.05, 1.75, 2.45, 3.15, 3.85):
                y += .35 * (fz % 2) + rnd.uniform(-.06, .06)
                if y > FO - .3 or (1.4 < y < 2.8 and 1.9 < z < 3.2 and s > 0):
                    continue
                geranio(s * (AN - .11), y, z + rnd.uniform(-.05, .05), k, rnd.uniform(.95, 1.2))
                aro(s * (AN - .11), y, z + .13, .1, .006, hie)
                k += 1
    for x in (-2.32, -.98, .98, 2.32):
        for z in (2.55, 3.05) if abs(x) < 2 else (2.75,):
            geranio(x, FO - .13, z, k, .95)
            k += 1
    for c in (-1.62, 0, 1.62):
        for d in (-.42, -.14, .14, .42):
            geranio(c + d, FO - .6, 3.98, k, 1.0)
            k += 1
    # reja con flores en la pared derecha
    caja(AN - .02, 2.1, 2.5, .06, .74, 1.1, vis, .01)
    for q in range(6):
        cil(AN - .16, 1.78 + q * .13, 2.5, .009, 1.2, hie, n=8, bisel=0)
    for z in (1.95, 2.5, 3.05):
        caja(AN - .16, 2.1, z, .025, .8, .025, hie, 0)
    # santa rita que cae
    bo = [liso(c, .6, emite=.05) for c in ("e8309a", "f058b4", "c81e80", "f484c8")]
    bu = [hojas(150, .3, .1, bo + vh[:1], q + 40) for q in range(3)]
    for k in range(64):
        u = rnd.random()
        x, z = AN - .1 - 1.5 * u + rnd.uniform(-.1, .1), 5.9 - 1.1 * u ** 1.6 + rnd.uniform(-.25, .25)
        copia(bu[k % 3], (x, FO - .4 - 1.4 * (1 - u) * rnd.random(), z), rnd.uniform(.5, .95), (k, k * 2, k * 3))
    for k in range(26):
        u = rnd.random()
        copia(bu[k % 3], (AN - .3 + rnd.uniform(-.1, .1), 2.2 + 2.2 * rnd.random(), 5.9 - 1.5 * u * u), rnd.uniform(.45, .8), (k, k * 2, k * 3))
    # naranjos en macetones
    na, nv = liso("f08a1c", .5, barniz=.3), [liso(c, .4, barniz=.4) for c in ("1f5a28", "2f7a34", "49983f")]
    ho = [hojas(420, .42, .12, nv, q + 60) for q in range(3)]
    for x, y, h in ((-1.62, 1.35, 2.5), (1.66, 3.3, 2.7)):
        torno([(.24, 0), (.3, .06), (.36, .42), (.4, .46), (.4, .54), (.34, .54), (.3, .46), (0, .46)], ba[2], (x, y, 0), n=40)
        tubo([(x, y, .4), (x + .04, y, 1.0), (x - .02, y, 1.6), (x, y, h - .4)], [.06, .05, .045, .03], madera("4a3424", "8a6a4c", "z", .9, 0), n=14)
        for q in range(9):
            a = q * 2.4
            r = .3 * (q % 3) / 2 + .1
            copia(ho[q % 3], (x + r * math.cos(a), y + r * math.sin(a), h - .3 + .16 * (q % 4)), 1, (q, q * 2, q * 3))
        for q in range(26):
            a, b = rnd.uniform(0, 6.28), rnd.uniform(-.7, 1)
            bola(x + .6 * math.cos(a) * math.sqrt(1 - b * b * .9), y - abs(.6 * math.sin(a)) * math.sqrt(1 - b * b * .9), h - .02 + .46 * b, .062, na)
    # silla de enea con sombrero, castañuelas, abanico y guitarra
    silla((-1.36, -.86, 0), .45, 1.12, liso("2a6a9c", .4, barniz=.4), "d8b868")
    ng = tela("161418", "242028", 120)
    torno([(.24, 0), (.245, .008), (.12, .018), (.115, .13), (.105, .14), (0, .142)], ng, (-1.36, -.86, .56), (.0, .06, 0), 40)
    torno([(.118, .022), (.119, .06), (.116, .06)], tela("8a1c2c", None, 90), (-1.36, -.86, .56), (.0, .06, 0), 40)
    guitarra((1.2, -1.75, .53), "acustica", "a0602a", 1.42, (math.radians(-11), 0, math.radians(-17)))
    geranio(1.72, -.9, 0, 0, 2.1)
    geranio(-1.86, -.3, 0, 1, 2.0)
    geranio(-1.5, .28, 0, 3, 1.7)
    pt = flo[1] + flo[0]
    for q in range(46):
        s = rnd.choice((-1, 1))
        o = bola(s * rnd.uniform(.5, 2.0), rnd.uniform(-2.6, 1.6), .012, .024, pt[q % 4], (1, .7, .15))
        o.rotation_euler = (0, 0, q)
    sol((44, 0, -26), 4.0, "fff0d6", .02)
    area((0, -5.6, 4.6), (0, .8, 1.4), 270, 3.6, "fff2e4", None, False)
    camara(-5.6, 1.45, 1.95, 71)


def monasterio():
    """claustro románico: arcos al jardín, rayos de sol, atril con un libro de canto gregoriano"""
    rnd = random.Random(157)
    cielo_degrade([(0, "fff0d4"), (.15, "e4ecf4"), (.45, "8cc0ee"), (1, "3a7ccc")], 1.0)
    pi = [revoque(a, b, 4, .4) for a, b in (("b8a27e", "dcc8a2"), ("ac9672", "d0ba94"), ("c6b08a", "e8d6b2"), ("a08a68", "c4ae88"))]
    jun, cal = revoque("8a7658", "a69070", 6, .5), revoque("d8c8a8", "f0e4ca", 1.4, .2)
    AN, ES, L, R0 = 2.0, 2.75, 2.7, -7.0
    NB = 7
    YB = [R0 + L * (k + .5) for k in range(NB)]
    FO = R0 + L * NB

    # pared con arcos hacia el jardín (izquierda)
    def hueco(y, z):
        k = int((y - R0) // L)
        if not 0 <= k < NB:
            return False
        d = y - YB[k]
        for c in (-.54, .54):
            if abs(d - c) < .43 and .82 < z and (z < 2.12 or math.hypot(d - c, z - 2.12) < .43):
                return True
        return math.hypot(d, z - 3.0) < .24
    o = paño_calado(R0, FO, 0, 5.0, 0, pi[0], hueco, 700, .34)
    o.location, o.rotation_euler = (-AN, 0, 0), (0, 0, math.pi / 2)
    caja(-AN, (R0 + FO) / 2, .78, .56, FO - R0, .12, pi[2], .025)
    # sillares a la vista en el zócalo
    for k in range(int((FO - R0) / .62)):
        for q in range(2):
            caja(-AN + .19, R0 + .31 + k * .62 + .31 * (q % 2), .19 + q * .36, .06, .605, .345, rnd.choice(pi), .018)
    mar = revoque("c8bca4", "ece2cc", 3, .15, .5)
    for yb in YB:
        for d in (0, -1.08, 1.08):
            y = yb + d
            for dx in (-.1, .1):
                torno([(.1, 0), (.1, .05), (.075, .08), (.08, .11), (.058, .15), (.055, 1.0), (.07, 1.02), (.06, 1.05), (.075, 1.12), (.12, 1.24)], mar, (-AN + dx, y, .84), n=24)
            caja(-AN, y, 2.13, .5, .3, .1, mar, .015)
            for q in range(6):
                bola(-AN + .16 - (q % 2) * .32, y - .08 + .08 * (q // 2), 1.99, .035, mar)
        for c in (-.54, .54):
            for q in range(9):
                a = math.pi * (q + .5) / 9
                caja(-AN + .17, yb + c + .5 * math.cos(a), 2.12 + .5 * math.sin(a), .06, .16, .19, pi[q % 4], .012, (a, 0, 0))
        for q in range(10):
            a = q * math.pi / 5
            caja(-AN + .17, yb + .3 * math.cos(a), 3.0 + .3 * math.sin(a), .06, .13, .17, pi[q % 4], .012, (a, 0, 0))
    # pared de la derecha
    for f_ in range(14):
        for k in range(int((FO - R0) / .72) + 1):
            y, z = R0 + k * .72 + (.36 if f_ % 2 else 0), .17 + f_ * .34
            caja(AN + .2 + rnd.uniform(-.006, .006), y, z, .4, .705, .327, rnd.choice(pi), .018)
    caja(AN + .3, (R0 + FO) / 2, 2.6, .3, FO - R0, 5.2, jun, 0)
    # bóveda de arista con nervios
    nx, ny = 40, NB * 40
    v, f = [], []
    for j in range(ny + 1):
        y = R0 + (FO - R0) * j / ny
        d = (y - R0) % L - L / 2
        hy = math.sqrt(max(0, 1 - (d / (L / 2)) ** 2))
        for i in range(nx + 1):
            x = -AN + 2 * AN * i / nx
            v.append((x, y, ES + 1.62 * max(math.sqrt(max(0, 1 - (x / AN) ** 2)), hy)))
    for j in range(ny):
        for i in range(nx):
            f.append((j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i))
    me = bpy.data.meshes.new("bov")
    me.from_pydata(v, [], f)
    pone(objeto("bov", me, (0, 0, 0), (0, 0, 0)), cal, 0, False)
    for k in range(NB + 1):
        y = R0 + k * L
        for q in range(19):
            a = math.pi * (q + .5) / 19
            caja((AN - .1) * math.cos(a), y, ES + 1.55 * math.sin(a), .22, .3, .34, pi[(q + k) % 4], .02, (0, -math.atan2(1.62 * math.sin(a), AN * math.cos(a)), 0))
        for s in (-1, 1):
            caja(s * (AN - .1), y, ES - .06, .34, .42, .14, mar, .02)
            torno([(.02, -.5), (.06, -.42), (.1, -.25), (.17, -.08), (.18, 0)], mar, (s * (AN - .14), y, ES - .1), n=24)
        if k < NB:
            for s in (-1, 1):
                pts = []
                for q in range(33):
                    x = -AN + 2 * AN * q / 32
                    y2 = y + (L * q / 32 if s > 0 else L * (1 - q / 32))
                    pts.append((x * .985, y2, ES + 1.62 * math.sqrt(max(0, 1 - (x / AN) ** 2)) - .03))
                tubo(pts, [.05] * 33, pi[2], n=10)
            bola(0, y + L / 2, ES + 1.6, .12, mar, (1, 1, .5))
    # fondo: puerta con arquivoltas y rosetón
    for f_ in range(16):
        for k in range(-3, 4):
            x, z = k * .66 + (.33 if f_ % 2 else 0), .17 + f_ * .34
            if (abs(x) < .92 and z < 2.2) or math.hypot(x, z - 2.1) < .92 or math.hypot(x, z - 3.85) < .82:
                continue
            caja(x, FO, z, .645, .3, .327, rnd.choice(pi), .018)
    caja(0, FO + .14, 2.4, 4.2, .1, 5, jun, 0)
    mad = madera("3a1e0e", "7a4a28", "z", .6, .15)
    for q in range(6):
        caja(-.5 + q * .2, FO + .02, 1.3, .195, .08, 2.6, mad, .01)
    for r in (.72, .86, 1.0):
        for q in range(17):
            a = math.pi * q / 16
            caja(r * math.cos(a), FO - .12 - .06 * (r - .72) / .14, 2.0 + r * math.sin(a), .14, .24, r * math.pi / 16 * .96, pi[(q + int(r * 10)) % 4], .015, (0, -a, 0))
        for s in (-1, 1):
            cil(s * r, FO - .18, 1.0, .06, 2.0, mar, n=20)
    hi = liso("2a2624", .5, .8)
    for z in (.6, 1.7):
        for s in (-1, 1):
            caño([(s * .56, FO - .04, z), (s * .2, FO - .04, z), (s * .1, FO - .04, z + .1)], .018, hi)
    vit = [liso(c, .3, emite=2.6) for c in ("e8443c", "3a7ae0", "f0b83c", "3ab070", "a050d0")]
    cil(0, FO - .1, 3.85, .5, .05, liso("f8e4b0", .3, emite=2.0), (math.pi / 2, 0, 0), n=48)
    for q in range(8):
        a = q * math.pi / 4
        cil(.3 * math.cos(a), FO - .15, 3.85 + .3 * math.sin(a), .1, .03, vit[q % 5], (math.pi / 2, 0, 0), n=28)
        caja(.27 * math.cos(a + math.pi / 8), FO - .19, 3.85 + .27 * math.sin(a + math.pi / 8), .5, .05, .03, mar, .006, (0, -(a + math.pi / 8), 0))
    cil(0, FO - .18, 3.85, .11, .04, vit[2], (math.pi / 2, 0, 0), n=28)
    aro(0, FO - .18, 3.85, .13, .02, mar, (math.pi / 2, 0, 0))
    aro(0, FO - .21, 3.85, .54, .06, mar, (math.pi / 2, 0, 0))
    for q in range(22):
        a = q * math.pi / 11
        caja(.68 * math.cos(a), FO - .14, 3.85 + .68 * math.sin(a), .2, .2, .185, pi[q % 4], .015, (0, -a, 0))
    # piso de lajas
    for j in range(int((FO + 5.8) / .5)):
        for i in range(-4, 5):
            caja(i * .5 + (.25 if j % 2 else 0), -5.6 + j * .5, -.05 + rnd.uniform(-.006, .006), .488, .488, .1, rnd.choice(pi), .016)
    caja(0, 2, -.13, 5, 22, .1, jun, 0)
    # jardín
    pas = por_altura([(0, "4a7a34"), (.5, "6a9a44"), (1, "8ab456")], -.4, .4, 1.4, .5)
    terreno(lambda x, y: .06 * ruido(x, y, 3, 3) - .05, -16, -2.2, -7, 18, 90, pas)
    ci = [liso(c, .8) for c in ("2a5a30", "386e38", "214826")]
    hc = hojas(900, .5, .09, ci, 1)
    for x, y, h in ((-5.2, 1.0, 5.4), (-5.6, 4.8, 6.2), (-5.0, 8.4, 5.6), (-8, 11, 6.5)):
        for q in range(15):
            u = q / 14
            copia(hc, (x, y, .4 + h * u), (.85 * math.sin(math.pi * min(1, u * .8 + .16)) + .1,) * 2 + (.9,), (0, 0, q))
    vh = [liso(c, .6) for c in ("3a7a34", "56984a", "4a8a3c")]
    for k, c in enumerate(("f04a6a", "ffffff", "f8c040")):
        b = hojas(170, .34, .08, vh + [liso(c, .6)], k + 5)
        for q in range(12):
            copia(b, (-2.75 - rnd.uniform(0, .5), R0 + 3 + q * 1.35 + k * .45, .35), rnd.uniform(.8, 1.25), (q, 0, q))
    caja(-13.4, 3, 2.4, .4, 26, 4.8, pi[1], 0)
    # banco de piedra, velas y vitrales de luz en el piso
    for y in (2.2, 5.0):
        caja(AN - .28, y, .44, .5, 1.7, .1, pi[2], .025)
        for d in (-.6, .6):
            caja(AN - .28, y + d, .2, .42, .22, .4, pi[1], .02)
    # atril con antifonario
    m2 = madera("341a0c", "7e4a26", "z", .5, .3)
    ax, ay = -1.28, -.66
    pz = [caja(0, 0, .05, .5, .42, .1, m2, .02), torno([(.13, .1), (.1, .16), (.05, .24), (.045, .4), (.075, .46), (.045, .54), (.045, .84), (.08, .9), (.05, .96)], m2, n=28)]
    hoja_, tap = revoque("ecdcb4", "f8eccc", 6, .15), liso("6a2418", .5, barniz=.3)
    neg, roj = liso("1a120c", .8), liso("c0281c", .7)
    li = []
    li.append(caja(0, .03, 0, .92, .05, .6, m2, .012))
    li.append(caja(0, -.06, -.3, .92, .14, .04, m2, .01))
    li.append(caja(0, -.005, .02, .86, .03, .54, tap, .01))
    for s in (-1, 1):
        n = 14
        vv = [(s * .41 * i / n, -.035 - .045 * math.sin(math.pi * (i / n) ** .6), z) for z in (-.235, .275) for i in range(n + 1)]
        me = bpy.data.meshes.new("pg")
        me.from_pydata(vv, [], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)])
        pg = pone(objeto("pg", me, (0, 0, 0), (0, 0, 0)), hoja_, 0, True)
        li.append(pg)
        yy = lambda x: -.039 - .045 * math.sin(math.pi * (abs(x) / .41) ** .6)
        for q in range(4):
            z0 = .2 - q * .118
            for l in range(4):
                for w in range(6):
                    x = s * (.05 + .0275 + w * .055)
                    li.append(caja(x, yy(x), z0 - l * .016, .056, .003, .0028, roj, 0, (0, 0, -s * .16 if w > 1 else s * .1)))
            for w in range(8):
                x = s * (.055 + w * .042)
                li.append(caja(x, yy(x) - .004, z0 - .024 + .012 * math.sin(w * 1.7 + q * 2 + s), .017, .004, .015, neg, 0, (0, .2, 0)))
                if w % 3 == 1:
                    li.append(caja(x + .012, yy(x) - .004, z0 - .036 + .012 * math.sin(w + q), .003, .003, .03, neg, 0))
            for w in range(7):
                x = s * (.06 + w * .048)
                li.append(caja(x, yy(x) - .003, z0 - .072, .03, .003, .009, neg, 0))
        x = s * .062
        li.append(caja(x, yy(x) - .006, .2, .04, .004, .05, liso("2a54b0" if s < 0 else "c8283c", .5), .002))
    li.append(tubo([(.02, -.05, -.24), (.03, -.13, -.32), (.02, -.12, -.52)], [.012, .013, .011], tela("b8242c", None, 90), n=8))
    lib = grupo(li, (0, 0, 1.18), 1, (math.radians(-24), 0, 0))
    grupo(pz, (ax, ay, 0), 1.0, (0, 0, .28))
    lib.location, lib.rotation_euler, lib.scale = (ax, ay - .02, 1.2), (math.radians(-24), 0, .28), (1.0,) * 3
    # candelabros
    ce, br = revoque("f0e0b8", "fff4d8", 9, .1, .5), liso("b8863a", .3, 1)
    for x, y, h in ((-1.78, -.2, 1.35), (1.72, -.5, 1.25)):
        torno([(.15, 0), (.15, .03), (.07, .07), (.03, .14), (.024, h * .5), (.045, h * .53), (.024, h * .57), (.024, h - .06), (.08, h), (.085, h + .015), (0, h + .01)], br, (x, y, 0), n=28)
        cil(x, y, h + .16, .035, .3, ce, n=20)
        llama(x, y, h + .3, .12, .022, 3)
        punto((x, y - .12, h + .42), 14, "ffb060", .06)
    # libros apilados, reloj de arena y guitarra
    for k, (a, b, c, g) in enumerate(((.42, .3, "5a2a1a", .1), (.38, .28, "2a4a3a", -.12), (.34, .25, "7a5a20", .2))):
        o = [caja(0, 0, 0, a, b, .075, liso(c, .5, barniz=.25), .012), caja(.01, -.012, 0, a - .02, b, .058, hoja_, .004)]
        grupo(o, (-.84, -1.12, .045 + k * .08), 1, (0, 0, g))
    vi = liso("e8f4ff", .02, vidrio=1)
    pz = [torno([(.02, 0), (.06, .03), (.065, .07), (.008, .125), (.065, .18), (.06, .22), (.02, .25)], vi, n=28), torno([(0, .012), (.045, .015), (.02, .06), (0, .07)], liso("e8b868", .8), n=24)]
    pz += [cil(0, 0, z, .085, .016, m2, n=28) for z in (-.008, .258)]
    pz += [cil(.072 * math.cos(q * 2.09), .072 * math.sin(q * 2.09), .125, .007, .26, m2, n=8) for q in range(3)]
    grupo(pz, (-.84, -1.12, .3), .9)
    guitarra((1.2, -1.72, .53), "acustica", "a0602a", 1.42, (math.radians(-11), 0, math.radians(-17)))
    sol((50, 0, -112), 11, "ffdca4", .012)
    area((0, -5.6, 3.9), (0, .8, 1.4), 165, 3.2, "f0ecf4", None, False)
    area((-1.6, 3, 1.9), (2, 3, 1.4), 70, 3, "d8e8ff", None, False)
    niebla(.011, "ffeccc", ((0, 3, 2.3), (3.96, 17, 4.6)))
    camara(-5.6, 1.45, 1.85, 71, x=.42, mx=-.35)
