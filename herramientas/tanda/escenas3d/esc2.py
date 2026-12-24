def lira(loc, esc=1, rot=(0, 0, 0)):
    """kinnor: lira de madera con brazos curvos, travesaño y cuerdas"""
    ma, ma2, cu, oro = madera("5a3016", "b4763c", "z", .35, .5), madera("46240f", "8e5a2e", "x", .35, .5), liso("fff4d8", .35), liso("e0b048", .25, .9)
    o = [silueta([(-.23, .0), (-.28, .17), (-.2, .35), (0, .385), (.2, .35), (.28, .17), (.23, .0), (0, -.045)], .1, ma, .022)]
    for s in (-1, 1):
        o.append(tubo([(s * .19, 0, .28), (s * .29, 0, .46), (s * .335, 0, .68), (s * .27, 0, .98 + .05 * s)], [.05, .038, .031, .027], ma2, n=20))
        o.append(bola(s * .27, 0, .99 + .05 * s, .032, oro))
    o.append(cil(0, 0, .9, .022, .74, ma2, (0, math.pi / 2 - .04, 0), .006, n=20))
    o += [caja(0, -.066, .09, .3, .03, .03, ma2, .006), aro(0, -.064, .21, .062, .006, oro, (math.pi / 2, 0, 0)), cil(0, -.062, .21, .056, .008, liso("20120a", .6), (math.pi / 2, 0, 0))]
    for k in range(10):
        q = (k - 4.5) / 4.5
        o.append(caño([(q * .12, -.083, .09), (q * .225, -.024, .9 + .008 * q)], .0026, cu))
        o.append(cil(q * .225, 0, .9 + .0085 * q, .029, .012, oro if k % 3 == 0 else cu, (0, math.pi / 2, 0), 0, n=14))
    return grupo(o, loc, esc, rot)


def hebra(largo, mats, sem=0, paso=.034):
    """rama de sauce que cuelga, con hojas finitas; para copiar"""
    rnd = random.Random(sem)
    v, f, mi = [], [], []

    def eje(u):
        return Vector((.3 * smooth(u * 2.2) + .05 * math.sin(u * 5 + sem), .04 * math.sin(u * 4 + sem * 2), -largo * (u - .12 * math.exp(-u * 9) + .12)))
    m = 26
    for q in range(m):
        a, b = eje(q / m), eje((q + 1) / m)
        g = .009 * (1 - .75 * q / m)
        i = len(v)
        v += [tuple(a + Vector((-g, 0, 0))), tuple(a + Vector((g, 0, 0))), tuple(b + Vector((g, 0, 0))), tuple(b + Vector((-g, 0, 0)))]
        f.append((i, i + 1, i + 2, i + 3))
        mi.append(len(mats) - 1)
    n = int(largo / paso)
    for k in range(n):
        u = (k + rnd.random()) / n
        p, a = eje(u), rnd.uniform(0, 6.28)
        L, w = rnd.uniform(.1, .17), rnd.uniform(.012, .018)
        d = Vector((math.cos(a) * .55, math.sin(a) * .55, -1)).normalized()
        s = Vector((-math.sin(a), math.cos(a), 0)) * w
        i = len(v)
        v += [tuple(p), tuple(p + d * L * .4 + s), tuple(p + d * L), tuple(p + d * L * .4 - s)]
        f.append((i, i + 1, i + 2, i + 3))
        mi.append(rnd.randrange(len(mats) - 1))
    me = bpy.data.meshes.new("heb")
    me.from_pydata(v, [], f)
    for q in mats:
        me.materials.append(q)
    for q, k in zip(me.polygons, mi):
        q.material_index = k
    return objeto("heb", me, (0, -90, 0), (0, 0, 0))


def sauce(x, y, h=5.4, sem=0, radio=2.1, n=210, z=0, verdes=("5e943c", "7eb048", "a0c85a", "c4dc6c")):
    """sauce llorón"""
    rnd = random.Random(sem)
    co = revoque("40301f", "7a6044", 6, 1)
    ld = -math.copysign(1, x)
    tr = [(x, y, z - .15), (x + .06 * ld, y, z + .45), (x - .05 * ld, y, z + 1.2), (x + .14 * ld, y, z + 2.1), (x + .3 * ld, y, z + h * .6)]
    tubo(tr, [.62, .34, .28, .25, .19], co, 7, .22, 48)
    for k in range(6):
        a = k * 1.05 + .3
        tubo([(x + .2 * math.cos(a), y + .2 * math.sin(a), z + .32), (x + .55 * math.cos(a), y + .55 * math.sin(a), z + .1), (x + .95 * math.cos(a), y + .95 * math.sin(a), z - .1)], [.15, .11, .04], co, n=16)
    cab = Vector(tr[-1])
    for k in range(15):
        a, r = k * 2.4, radio * rnd.uniform(.4, .95)
        c, s = math.cos(a), math.sin(a)
        p = cab + Vector((r * c, r * .85 * s, h * .36 * (1.12 - .55 * r / radio)))
        tubo([tuple(cab), tuple(cab + Vector((r * .42 * c, r * .36 * s, h * .27))), tuple(p)], [.12, .07, .022], co, n=10)
    ma = [liso(q, .55, barniz=.1) for q in verdes] + [liso("6a5a34", .8)]
    he = [hebra(L, ma, k + sem * 7) for k, L in enumerate((1.5, 1.9, 2.3, 2.7))]
    for k in range(n):
        a, r = rnd.uniform(0, 6.28), radio * 1.08 * math.sqrt(rnd.random())
        zz = cab.z + h * .36 * (1.16 - .62 * (r / radio) ** 2) + rnd.uniform(-.1, .1)
        copia(he[k % 4], (cab.x + r * math.cos(a), cab.y + r * .85 * math.sin(a), zz), (1, 1, rnd.uniform(.75, 1.25)), (rnd.uniform(-.07, .07), rnd.uniform(-.07, .07), a + rnd.uniform(-.5, .5)))


def junco(n, sem, alto=1.3):
    """mata de juncos con sus espigas marrones, para copiar"""
    rnd = random.Random(sem)
    ve, ma = liso("6a8a3c", .7), liso("5a3418", .9)
    o = []
    for k in range(n):
        x, y, h = rnd.uniform(-.24, .24), rnd.uniform(-.18, .18), alto * rnd.uniform(.65, 1.05)
        dx = rnd.uniform(-.16, .16)
        o.append(caño([(x, y, 0), (x + dx * .3, y, h * .5), (x + dx, y, h)], .008, ve))
        if k % 2 == 0:
            o.append(cil(x + dx * 1.0, y, h - .02, .022, .17, ma, (0, dx * .7, 0), .01, n=12))
    return une(o)


def babilonia():
    """a orillas de los ríos de Babilonia: sauces con arpas colgadas y el zigurat al atardecer (Salmo 137)"""
    rnd = random.Random(150)
    cielo_degrade([(0, "ffe2a0"), (.1, "ffbc70"), (.27, "f58e74"), (.52, "a86ca4"), (1, "343680")], 1.25)
    bola(-6.2, 112, 11.0, 4.6, liso("ffe8a0", .8, emite=9))
    pas = por_altura([(0, "5a6a2a"), (.5, "8a9a40"), (1, "b8b45a")], -.5, .4, .9, .6)
    alt = lambda x, y: .12 * ruido(x * .4, y * .4, 3, 4) * smooth((abs(x) - .5) / 1.2) + .3 * smooth((abs(x) - 2.2) / 3) - 1.1 * smooth((y - 3.7 - .5 * math.sin(x * .8)) / 1.6)
    terreno(alt, -16, 16, -6.5, 8, 240, pas)
    agua(-90, 90, 4, 60, -.3, "2c5a74", .16, 1.5, .05)
    # orilla de enfrente, muralla azul y zigurat
    ar = revoque("a87c50", "d0a470", .6, .4)
    terreno(lambda x, y: -.6 + 1.5 * smooth((y - 34 - 1.5 * math.sin(x * .2)) / 5) + .3 * ruido(x * .2, y * .2, 3, 3), -70, 70, 32, 100, 160, ar)
    lad, lad2 = revoque("b8804c", "d8a468", 1.2, .3), revoque("c89058", "e4b47c", 1.2, .3)
    az, oro, lu = liso("2456a8", .3, barniz=.4), liso("f0b840", .3, .8), liso("ffc860", .5, emite=4)
    for k in range(15):
        x = -36 + k * 5.2
        if abs(x - 4) < 3:
            continue
        caja(x, 46, 2.2, 5.3, .8, 3.6, lad, .02)
        caja(x, 45.55, 3.6, 5.3, .1, .35, az, .01)
        caja(x + 2.6, 45.6, 2.8, 1.5, 1.5, 5.2, lad2, .03)
        caja(x + 2.6, 44.8, 4.7, 1.55, .1, .5, az, .01)
        for d in (-.5, 0, .5):
            caja(x + 2.6 + d, 45.1, 5.6, .3, .5, .5, lad2, .02)
        caja(x + 2.6, 44.78, 3.2, .3, .1, .7, lu, .01)
    zx, zy = 5.2, 72
    z = .8
    for k, (a, h) in enumerate(((21, 5.4), (17, 3.6), (13.4, 3.2), (10.2, 2.9), (7.2, 2.7), (4.6, 3.4))):
        m = az if k == 5 else (lad if k % 2 else lad2)
        caja(zx, zy, z + h / 2, a, a, h, m, .06)
        caja(zx, zy, z + h, a + .35, a + .35, .28, oro if k > 3 else lad2, .04)
        n = int(a / 1.5)
        for q in range(n):
            x = zx - a / 2 + (q + .5) * a / n
            caja(x, zy - a / 2 - .05, z + h * .5, .5, .25, h * .82, lad2 if k % 2 else lad, .02)
            if k < 5 and q % 2 == 0:
                caja(x + a / n / 2, zy - a / 2 - .04, z + h * .45, .34, .14, h * .34, lu, .01)
        z += h
    caja(zx, zy - 2.4, z - 1.9, 1.2, .2, 2.2, lu, .02)
    for q in range(30):
        caja(zx, zy - 10.6 - 7 + q * .4, .9 + q * .31, 2.6, .5, .32, lad2, .02)
    for s in (-1, 1):
        for q in range(26):
            caja(zx + s * (1.2 + (25 - q) * .34), zy - 10.8, .9 + q * .21, .4, .7, .3, lad2, .02)
    ver = ("1e4a28", "2f6a34", "4a8a40")
    for k, (x, y, h) in enumerate(((-13, 38, 7), (-9.5, 41, 8), (-5.8, 39, 6.6), (12.5, 40, 7.6), (16, 38.5, 7), (-19, 42, 9), (20.5, 43, 9))):
        palmera(x, y, h, .8 * (-1) ** k, 60 + k, .6, ver)
    # barquita de papiro
    bq = [(-1.5 + 3 * u, 14.5, -.22 + .95 * abs(2 * u - 1) ** 3.2) for u in [q / 20 for q in range(21)]]
    tubo([(x - 3.4, y, z_) for x, y, z_ in bq], [.05 + .24 * math.sin(math.pi * q / 20) for q in range(21)], madera("8a6a34", "d0ac64", "x", .9, 0), 9, .1, 30)
    farol((-3.4, 14.4, .1), 1.6, 8)
    # sauces y arpas colgadas
    sauce(-2.75, 1.5, 5.6, 1, 2.05, 330, .15)
    sauce(3.0, 2.3, 6.0, 2, 2.15, 330, .15)
    so = liso("e4d0a0", .9)
    for f_, x, y, z_, e, r in ((arpa, -1.62, .1, 1.02, .82, (0, .05, .25)), (lira, -.98, 1.9, 1.72, .84, (0, -.06, .2)), (lira, 1.55, -.1, 1.28, .92, (0, .07, -.25)), (arpa, 1.42, 2.5, 1.5, .86, (0, -.05, -.3))):
        f_((x, y, z_), e, r)
        al = 1.4 if f_ is arpa else .94
        for d in (-.2, .2):
            caño([(x + d * e, y, z_ + al * e * (.97 if d < 0 else .9)), (x + d * .15, y, z_ + al * e + .9), (x + d * .1, y, z_ + al * e + 2.0)], .008, so)
    # orilla: juncos, pasto y piedras
    ju = [junco(11, k) for k in range(3)]
    for k in range(34):
        s = rnd.choice((-1, 1))
        x, y = s * rnd.uniform(1.3, 6), rnd.uniform(3.4, 5.0)
        copia(ju[k % 3], (x, y, alt(x, y) - .05), rnd.uniform(.75, 1.2), (0, 0, k))
    vs = [mata(46, .15, .36, liso(c, .75), k, .006, .5) for k, c in enumerate(("7ea03a", "9cb84a", "6a9436", "bcc05c"))]
    for k in range(900):
        y = rnd.uniform(-4.6, 4.2)
        an = 1.2 + (y + 5.6) * .45
        x = rnd.uniform(-an, an)
        if abs(x) < .75 - .06 * y and y < 3 and rnd.random() < .93:
            continue
        copia(vs[k % 4], (x, y, alt(x, y) - .03), rnd.uniform(.45, 1.05), (0, 0, k))
    ce = [mata(60, .2, .13, liso(c, .8), k + 9, .005, .7) for k, c in enumerate(("7ea03a", "94b046", "b0b856"))]
    for k in range(1100):
        y = rnd.uniform(-5, 3.6)
        x = rnd.uniform(-1, 1) * (1.0 + (y + 5.6) * .3)
        copia(ce[k % 3], (x, y, alt(x, y) - .02), rnd.uniform(.6, 1.2), (0, 0, k))
    fl = [liso(c, .6) for c in ("f8e8f0", "f0b0c8", "fff0a8")]
    for k in range(120):
        x, y = rnd.choice((-1, 1)) * rnd.uniform(.8, 3.4), rnd.uniform(-3.6, 3.4)
        z_ = alt(x, y) + rnd.uniform(.12, .26)
        for q in range(5):
            bola(x + .016 * math.cos(q * 1.257), y - .004, z_ + .016 * math.sin(q * 1.257), .013, fl[k % 3], (1, .5, 1))
        bola(x, y - .012, z_, .009, liso("f0b030", .6))
    pi = [revoque(a, c, 5, .6) for a, c in (("8a7058", "b09478"), ("7a6450", "a08870"))]
    for k, (x, y, r) in enumerate(((-1.55, -.75, .24), (-1.15, -.5, .13), (1.75, -.95, .3), (1.35, 3.6, .3), (-1.3, 3.5, .34), (.5, 3.9, .2))):
        roca(x, y, alt(x, y) + r * .35, r, pi[k % 2], k, (1.15, 1, .75), 4)
    guitarra((1.3, -1.5, .55), "acustica", "a0602a", 1.4, (math.radians(-13), 0, math.radians(-17)))
    # atado de viaje, manta y lámpara
    caja(-1.3, -1.3, .1, .62, .42, .16, tela("8a3a2a", "a85038", 90), .06, (0, 0, .2))
    caja(-1.3, -1.3, .2, .3, .44, .05, tela("e0b060", None, 90), .02, (0, 0, .2))
    bola(-1.62, -1.05, .2, .2, tela("c8a878", "e0c498", 60), (1, .9, .95))
    farol((-.95, -1.55, .03), 1.0, 9)
    sol((-80, 0, 20), 4.2, "ffb468", .03)
    area((0, -5.6, 4.6), (0, .4, 1.2), 520, 3.6, "ffdcc4", None, False)
    niebla(.0028, "ffc89a", ((0, 34, 6), (110, 74, 16)))
    camara(-5.6, 1.45, 1.85, 71)
