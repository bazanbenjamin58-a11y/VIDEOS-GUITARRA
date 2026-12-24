def une(objs):
    """junta piezas en una sola malla en el origen, para copiarla muchas veces con copia()"""
    C.view_layer.update()
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        if o.type == "MESH" and o.data.users > 1:
            o.data = o.data.copy()
        o.select_set(True)
    C.view_layer.objects.active = objs[0]
    bpy.ops.object.convert(target="MESH")
    if len(objs) > 1:
        bpy.ops.object.join()
    o = C.object
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    o.location = (0, -90, 0)
    return o


def paja(x0, x1, y0, z0, y1, z1, n, mats, semilla=0, largo=.5):
    """agua de un techo de paja: miles de tallos acostados de la cumbrera (y1, z1) al alero (y0, z0)"""
    rnd = random.Random(semilla)
    d = Vector((0, y0 - y1, z0 - z1))
    L = d.length
    d.normalize()
    nor = Vector((0, -d.z, d.y)) if y0 < y1 else Vector((0, d.z, -d.y))
    if nor.z < 0:
        nor = -nor
    v, f = [], []
    for k in range(n):
        u = (k / n) * (L + .1)
        x, a, l = rnd.uniform(x0, x1), rnd.uniform(-.16, .16), largo * rnd.uniform(.7, 1.2)
        w = rnd.uniform(.006, .014)
        p = Vector((x, y1, z1)) + d * u + nor * (.03 + .035 * rnd.random())
        q = p + (d + Vector((a, 0, 0))) * l - nor * .045 * rnd.random() + (Vector((0, 0, -.12)) * max(0, (u + l - L) / l) if u + l > L else Vector((0, 0, 0)))
        i = len(v)
        v += [(p.x - w, p.y, p.z), (p.x + w, p.y, p.z), (q.x + w * .5, q.y, q.z), (q.x - w * .5, q.y, q.z)]
        f.append((i, i + 1, i + 2, i + 3))
    me = bpy.data.meshes.new("paja")
    me.from_pydata(v, [], f)
    for m in mats:
        me.materials.append(m)
    o = objeto("paja", me, (0, 0, 0), (0, 0, 0))
    for p in me.polygons:
        p.material_index = rnd.randrange(len(mats))
    return o


def bandoneon(loc, esc=1, rot=(0, 0, 0), abre=1.0):
    """bandoneón: dos cajas con botones y el fuelle en el medio"""
    ne, bl, na = liso("180c0a", .2, barniz=1), liso("fff8ec", .2), liso("e0b050", .25, 1)
    n = 12
    paso = .0235 * abre
    m = n * paso / 2
    o = []
    for s in (-1, 1):
        o.append(caja(s * (m + .055), 0, .13, .11, .27, .27, ne, .02))
        o.append(caja(s * (m + .055), -.137, .13, .07, .006, .19, na, .002))
        o += [bola(s * (m + .114), -.1 + .05 * (q % 5), .06 + .05 * (q // 5), .012, bl) for q in range(20)]
        o.append(caño([(s * (m + .118), -.09, .235), (s * (m + .15), -.05, .24), (s * (m + .15), .05, .24), (s * (m + .118), .09, .235)], .011, liso("3a2014", .6)))
    fu, bo = liso("a81c24", .55), liso("f0e4d0", .5)
    for q in range(n):
        o.append(caja(-m + (q + .5) * paso, 0, .13, paso * .5, .25 - .022 * (q % 2), .25 - .022 * (q % 2), fu if q % 2 else bo, .003))
    return grupo(o, loc, esc, rot)


def cortina(x0, x1, y, z0, z1, mat, ondas=14, hondo=.08, junta=None, k=.55):
    """telón con pliegues; con junta=x se recoge hacia ese lado, como atado"""
    n, m = ondas * 10, 28
    v = []
    for j in range(m + 1):
        u = j / m
        z = z1 + (z0 - z1) * u
        g = 0 if junta is None else (k * math.sin(math.pi * u / 1.24) if u < .62 else k * (1 - .3 * (u - .62) / .38))
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            v.append((x + ((junta or 0) - x) * g, y + hondo * math.sin(i / 10 * 2 * math.pi + .35 * math.sin(u * 5)) * (.55 + .45 * u), z))
    f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)]
    me = bpy.data.meshes.new("cor")
    me.from_pydata(v, [], f)
    return pone(objeto("cor", me, (0, 0, 0), (0, 0, 0)), mat, 0, True)


def pampa():
    """rancho de adobe y paja en la pampa, con ombú, aljibe, molino y fogón"""
    cielo_degrade([(0, "ffd08a"), (.12, "ffa870"), (.34, "a8b4e0"), (1, "3a78d0")], 1.0)
    rnd = random.Random(138)
    pas = por_altura([(0, "6a7a2c"), (.5, "93a040"), (1, "c0b050")], -.35, .5, .9, .55)
    terreno(lambda x, y: .16 * ruido(x * .16, y * .16, 3, 4) * min(1, abs(x) / 1.6 + max(0, y - 1) * .1), -34, 34, -6, 90, 190, pas)
    tie = revoque("8a6440", "b48c5c", 5, .6)
    terreno(lambda x, y: .035 + .03 * ruido(x * 1.6, y * 1.6, 5, 4) - .22 * smooth((abs(x - .25 * math.sin(y * .5)) - .75 - max(0, 1.2 - y) * .55) * 1.1), -3.4, 3.4, -6, 9, 130, tie)
    ve = [liso(c, .75) for c in ("7a9034", "a0a844", "5c7828", "c8b45a")]
    ma = [mata(46, .16, .42, ve[k], k, .007, .5) for k in range(4)]
    for k in range(1500):
        y = -4.6 + 26 * rnd.random() ** 1.7
        an = 1.5 + (y + 5.6) * .56
        x = rnd.uniform(-an, an)
        if abs(x - .25 * math.sin(y * .5)) < .95 + max(0, 1.2 - y) * .5 and y < 9 or (-3.4 < x < .5 and 3.2 < y < 7):
            continue
        copia(ma[k % 4], (x, y, -.03), rnd.uniform(.5, 1.15), (0, 0, rnd.uniform(0, 6)))
    # rancho
    ado, mad = revoque("d8b88c", "f2e2c4", 2.6, .5), madera("3a2212", "7a5230", "z", .8, 0)
    hx, hy = -1.55, 5.0
    caja(hx, hy, 1.05, 3.5, 2.5, 2.1, ado, .05)
    te = [liso(c, .9) for c in ("c89a50", "a87c38", "e0b868", "8a6430")]
    b = bpy.data.meshes.new("te")
    X, Y, Z0, Z1 = 2.0, 1.72, 1.98, 3.35
    b.from_pydata([(-X, -Y, Z0), (X, -Y, Z0), (X, Y, Z0), (-X, Y, Z0), (-X, 0, Z1), (X, 0, Z1)], [], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (0, 3, 2, 1)])
    pone(objeto("te", b, (hx, hy, 0), (0, 0, 0)), te[1])
    o = paja(-X - .06, X + .06, -Y, Z0, .05, Z1, 9000, te, 1)
    o.location = (hx, hy, .02)
    for q in range(34):
        xx = hx - X + .06 + q * (2 * X - .12) / 33
        caño([(xx, hy - .16, Z1 + .02), (xx + rnd.uniform(-.03, .03), hy, Z1 + .1), (xx, hy + .16, Z1 + .02)], .035, te[q % 3])
    ado2 = b.copy()
    me = bpy.data.meshes.new("mo")
    me.from_pydata([(X - .24, -1.25, 2.0), (X - .24, 1.25, 2.0), (X - .24, 0, 3.1)], [], [(0, 1, 2)])
    pone(objeto("mo", me, (hx + .0, hy, 0), (0, 0, 0)), ado)
    for s in (-1.62, -.1, 1.62):
        cil(hx + s, hy - 1.66, 1.0, .055, 2.0, mad, n=14)
    caño([(hx - 1.95, hy - 1.68, 2.0), (hx + 1.95, hy - 1.68, 2.0)], .05, mad)
    caja(hx + .62, hy - 1.27, .95, .82, .06, 1.8, mad, .01)
    for q in range(5):
        caja(hx + .3 + q * .16, hy - 1.31, .95, .145, .03, 1.72, madera("4a2c16", "8a5c34", "z", .7, 0), .006)
    az = liso("2a6a9a", .55)
    caja(hx - .75, hy - 1.27, 1.2, .74, .06, .78, az, .015)
    caja(hx - .75, hy - 1.3, 1.2, .58, .04, .62, liso("ffd890", .4, emite=1.1), 0)
    for d in (0,):
        caja(hx - .75, hy - 1.33, 1.2, .04, .03, .62, az, 0)
        caja(hx - .75, hy - 1.33, 1.2, .58, .03, .04, az, 0)
    # horno de barro
    ba = revoque("a8784c", "c89a68", 4, .7)
    torno([(.62 * math.cos(q), .5 + .6 * math.sin(q)) for q in [k * math.pi / 32 for k in range(17)]], ba, (1.05, 5.3, 0))
    cil(1.05, 5.3, .25, .68, .5, ba, n=40, bisel=.04)
    bola(1.05, 4.74, .72, .17, liso("1a0e08", 1), (1, .4, 1.1))
    # ombú
    cor = revoque("5a4a3a", "8a7660", 6, 1)
    tr = [(2.75, 3.4, -.1), (2.7, 3.4, .5), (2.62, 3.4, 1.3), (2.66, 3.42, 2.1), (2.6, 3.4, 2.7)]
    tubo(tr, [1.0, .56, .42, .4, .3], cor, 7, .3, 60)
    for k in range(7):
        q = k * .9 + .3
        tubo([(2.72 + .3 * math.cos(q), 3.4 + .3 * math.sin(q), .42), (2.72 + .75 * math.cos(q), 3.4 + .75 * math.sin(q), .12), (2.72 + 1.15 * math.cos(q), 3.4 + 1.15 * math.sin(q), -.08)], [.2, .15, .05], cor, n=20)
    ho = [liso(c, .6, barniz=.15) for c in ("3a6a24", "568a30", "2a5420", "7aa03c")]
    ra = [hojas(420, .62, .17, ho, k) for k in range(3)]
    for k in range(9):
        q, r = k * 2.4, .5 + .2 * (k % 3)
        px, py, pz = 2.62 + 1.5 * r * math.cos(q), 3.4 + 1.3 * r * math.sin(q), 3.3 + .35 * (k % 4)
        tubo([(2.62, 3.4, 2.4), (2.62 + (px - 2.62) * .5, 3.4 + (py - 3.4) * .5, 2.9 + .1 * (k % 3)), (px, py, pz)], [.18, .1, .04], cor, n=12)
    for k in range(62):
        q, r, u = rnd.uniform(0, 6.28), rnd.uniform(.2, 1) ** .6, rnd.uniform(-.5, 1)
        copia(ra[k % 3], (2.62 + 1.95 * r * math.cos(q), 3.4 + 1.6 * r * math.sin(q), 3.95 + .85 * u * (1.15 - .6 * r)), rnd.uniform(.8, 1.25), (rnd.uniform(0, 3), rnd.uniform(0, 3), q))
    # molino de campo
    ch, mx, my = liso("c8ccd0", .35, .8), .95, 21
    for sx in (-1, 1):
        for sy in (-1, 1):
            caño([(mx + sx * .8, my + sy * .8, 0), (mx + sx * .12, my + sy * .12, 6.4)], .045, ch)
    for q in range(6):
        u, u1 = q / 6, (q + 1) / 6
        a0, a1 = .8 - .68 * u, .8 - .68 * u1
        caño([(mx - a1, my - a1, 6.4 * u1), (mx + a1, my - a1, 6.4 * u1)], .028, ch)
        caño([(mx - a0, my - a0, 6.4 * u), (mx + a1, my - a1, 6.4 * u1)], .02, ch)
        caño([(mx + a0, my - a0, 6.4 * u), (mx - a1, my - a1, 6.4 * u1)], .02, ch)
    rj = liso("d84030", .5)
    for q in range(16):
        a = q * math.pi / 8 + .1
        caja(mx + .78 * math.cos(a), my - .35, 6.6 + .78 * math.sin(a), .92, .02, .2, ch if q % 4 else rj, 0, (.35, -a, 0))
    for r in (.45, 1.1):
        aro(mx, my - .35, 6.6, r, .02, ch, (math.pi / 2, 0, 0))
    bola(mx, my - .4, 6.6, .13, rj)
    caja(mx + .9, my + .3, 6.75, 1.1, .03, .55, rj, 0, (0, 0, .5))
    # alambrado y vacas
    po = madera("5a4a38", "94806a", "z", .9, 0)
    for k in range(22):
        x = -11 + k * 1.05
        cil(x, 9.6 + .03 * x, .55, .045, 1.15, po, (rnd.uniform(-.05, .05), rnd.uniform(-.05, .05), 0), n=10)
    for z in (.45, .7, .95):
        caño([(-12, 9.2, z), (12, 9.9, z)], .007, liso("8a8a90", .4, .8))
    for x, y, a, s, b_ in ((2.6, 14, .4, 1.0, "f6f0e6"), (-.6, 17, 2.6, 1.0, "8a4a28"), (4.4, 18, 3.3, 1.0, "f6f0e6"), (.4, 24, .2, 1.0, "6a3018")):
        vaca((x, y, 0), a, s, int(x * 10), b_, "241a16" if b_ == "f6f0e6" else b_)
    # fogón con pava, mate y tronco
    fx, fy = 1.2, -.1
    fuego(fx, fy, .03, .62, 40)
    hi = liso("16181c", .5, .6)
    for s in (-1, 1):
        caño([(fx + s * .42, fy, 0), (fx + s * .02, fy, 1.12)], .016, hi)
    caño([(fx, fy, 1.12), (fx, fy, .86)], .007, hi)
    pv = liso("2c3038", .35, .7)
    torno([(.02, .02), (.13, .0), (.15, .06), (.14, .13), (.08, .19), (.05, .2), (.045, .22), (0, .225)], pv, (fx, fy, .56), n=32)
    caño([(fx + 0.14, fy, .64), (fx + 0.22, fy, .7), (fx + 0.25, fy, .78)], .018, pv)
    caño([(fx + -0.11, fy, .74), (fx + -0.08, fy, .88), (fx + 0.08, fy, .88), (fx + 0.11, fy, .74)], .009, pv)
    tro = madera("4a321e", "8a6640", "x", .9, 0)
    cil(-1.2, -.85, .2, .2, 1.35, tro, (0, math.pi / 2, .12), .015, n=28)
    cil(-1.87, -.93, .2, .17, .01, madera("a87848", "e0b478", "z", .8, 0), (0, math.pi / 2, .12), 0, n=28)
    guitarra((-1.28, -1.25, .52), "acustica", "a0602a", 1.42, (math.radians(-13), 0, math.radians(17)))
    torno([(.03, 0), (.06, .03), (.075, .08), (.062, .13), (.05, .15), (.045, .13)], liso("7a3a18", .4, barniz=.5), (-.78, -.86, .4), n=24)
    caño([(-.78, -.86, .5), (-.75, -.88, .62), (-.72, -.9, .68)], .006, liso("d8d8dc", .2, 1))
    cil(-.78, -.86, .535, .044, .012, liso("6a8a3a", .95), n=20)
    # bombo legüero
    cb = madera("5a3218", "a06a3a", "z", .7, .1)
    bx, by = 1.24, -1.75
    cil(bx, by, .3, .25, .5, cb, n=44)
    cu, so = tela("e8dcc4", "c8b48c", 40), liso("f0e0c0", .8)
    for z in (.05, .55):
        cil(bx, by, z, .262, .05, cu, n=44, bisel=.012)
        aro(bx, by, z + (.03 if z > .3 else -.01), .262, .016, cb)
    cil(bx, by, .581, .25, .012, revoque("e8d8b8", "fff4dc", 6, .3), n=44)
    pts = []
    for q in range(21):
        a = q * 2 * math.pi / 20
        pts.append((bx + .272 * math.cos(a), by + .272 * math.sin(a), .52 if q % 2 else .09))
    caño(pts, .007, so)
    for s in (-1, 1):
        caño([(bx + s * .1, by - .05, .6), (bx + s * .02, by - .3, .66)], .012, cb)
    nube3d(-13, 80, 30, 4.4, 3, "ffe4cc")
    nube3d(12, 82, 38, 4.0, 5, "ffe4cc")
    nube3d(1, 84, 24, 2.6, 8, "ffdcc0")
    sol((66, 0, -52), 3.9, "ffc888", .03)
    area((0, -5.5, 4.4), (0, 0, 1.0), 260, 3.4, "ffe6cc", None, False)
    camara(-5.6, 1.5, 1.8, 71)


def vinedo():
    """viñedo mendocino al sol de la tarde, con los Andes nevados y barricas"""
    cielo_degrade([(0, "fff0d0"), (.18, "c8e0f4"), (.5, "6ab0f0"), (1, "2a70d0")], 1.0)
    rnd = random.Random(139)
    tie = por_altura([(0, "7a5636"), (.5, "a07a4e"), (1, "c09a68")], -.2, .25, .8, .9)
    terreno(lambda x, y: .035 * ruido(x * 1.2, y * 1.2, 2, 4), -30, 30, -6, 60, 170, tie)
    pa = [mata(40, .15, .2, liso(c, .8), k, .006, .7) for k, c in enumerate(("7a9a3a", "a8a850", "5a8430"))]
    for k in range(700):
        y = -4.4 + 20 * rnd.random() ** 1.5
        x = rnd.choice((-1, 1)) * rnd.uniform(.55, 1.0) + rnd.choice((0, 0, -2.6, 2.6))
        copia(pa[k % 3], (x, y, -.01), rnd.uniform(.5, 1.1), (0, 0, rnd.uniform(0, 6)))
    # montañas
    nv = por_altura([(0, "5a6a4a"), (.22, "7a6a62"), (.42, "8a7c86"), (.6, "e8ecf6"), (1, "ffffff")], 0, 27, .3, .13)

    def andes(x, y):
        u = smooth((y - 62) / 30)
        q = max(0, 1 - 1.6 * abs(ruido(x * .032, y * .045, 4, 7))) ** 1.35
        p = .4 + .6 * max(math.exp(-((x + 27) / 13) ** 2), .95 * math.exp(-((x - 9) / 12) ** 2), .8 * math.exp(-((x - 42) / 15) ** 2), .7 * math.exp(-((x + 60) / 16) ** 2))
        return 33 * u * q * p - .4
    terreno(andes, -95, 95, 60, 128, 230, nv)
    lo = por_altura([(0, "4a6a30"), (.6, "7a8a44"), (1, "a09a58")], 0, 5, .4, .3)
    terreno(lambda x, y: 4.6 * smooth((y - 38) / 20) * max(0, .55 + .6 * ruido(x * .05, y * .05, 9, 3)) - .1, -70, 70, 37, 74, 120, lo)
    # plantas de vid
    ho = [liso(c, .55, barniz=.12) for c in ("5a8a2c", "7aa838", "3f6e24", "a8b440", "c89a3a")]
    ra = [hojas(330, .42, .15, ho[:4] if k else ho, k + 3) for k in range(4)]
    cep = revoque("3a2a1e", "6a5240", 9, 1)
    troncos = []
    for k in range(3):
        r2 = random.Random(k)
        p = [(.07 * math.sin(q * 1.9 + k), .06 * math.cos(q * 2.3 + k), q * .2) for q in range(6)]
        troncos.append(une([tubo(p, [.075, .055, .05, .046, .044, .05], cep, 5, .25, 22),
                            tubo([p[-1], (r2.uniform(-.1, .1), .3, 1.12), (0, .62, 1.08)], [.045, .032, .018], cep, n=12),
                            tubo([p[-1], (r2.uniform(-.1, .1), -.3, 1.12), (0, -.62, 1.08)], [.045, .032, .018], cep, n=12)]))

    def racimo(sem, mat):
        r2 = random.Random(sem)
        bm = bmesh.new()
        for k in range(46):
            u = k / 46
            rr, a = .085 * (1 - u) ** .7 * math.sqrt(r2.uniform(.35, 1)) + .008, r2.uniform(0, 6.28)
            geo = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.021 * r2.uniform(.88, 1.12))
            bmesh.ops.translate(bm, verts=geo["verts"], vec=(rr * math.cos(a), rr * math.sin(a), -.27 * u))
        me = bpy.data.meshes.new("ra")
        bm.to_mesh(me)
        bm.free()
        return pone(objeto("ra", me, (0, -90, 0), (0, 0, 0)), mat, 0, True)
    uv = [racimo(k, liso(c, .28, barniz=.35)) for k, c in enumerate(("4a1a5a", "6a2470", "34124a", "5a1a4a"))]
    po = madera("6a5640", "b0967a", "z", .9, 0)
    ala = liso("9a9aa0", .35, .8)
    for fila, x in enumerate((-1.5, 1.5, -3.7, 3.7, -5.9, 5.9, -8.2, 8.2)):
        y0 = -.95 if fila < 2 else 1.0
        y1 = 34
        for z in (1.08, 1.5):
            caño([(x, y0, z), (x, y1, z)], .006, ala)
        y, k = y0 + .3, 0
        while y < y1:
            lejos = y > 12
            if k % 4 == 0:
                cil(x, y - .55, .95, .045, 1.95, po, (rnd.uniform(-.03, .03), rnd.uniform(-.03, .03), 0), n=10)
            copia(troncos[k % 3], (x, y, -.02), 1, (0, 0, rnd.choice((0, 3.14))))
            for q in range(3 if lejos else 5):
                copia(ra[(k + q) % 4], (x + rnd.uniform(-.13, .13), y + rnd.uniform(-.6, .6), rnd.uniform(1.12, 1.68)), (rnd.uniform(.75, 1.0) * .8, rnd.uniform(.9, 1.25), rnd.uniform(.7, 1.0)), (0, 0, rnd.uniform(-.4, .4)))
            if y < 10 and fila < 4:
                for q in range(6):
                    copia(uv[rnd.randrange(4)], (x - math.copysign(rnd.uniform(.16, .34), x), y + rnd.uniform(-.6, .6), rnd.uniform(.95, 1.18)), rnd.uniform(.85, 1.2), (rnd.uniform(-.15, .15), rnd.uniform(-.15, .15), rnd.uniform(0, 6)))
            y, k = y + 1.25, k + 1
    # bodega y cipreses
    pi, tj = revoque("e8d8b8", "fff0d4", 1.6, .4), madera("8a3a20", "c8623a", "x", .8, 0, 2)
    caja(1.7, 43, 2.3, 9, 5, 4.2, pi, .06)
    for s in (-1, 1):
        caja(1.7, 43 + s * 1.55, 5.2, 9.6, 3.6, .22, tj, .03, (s * -.5, 0, 0))
    caja(-3.6, 43.5, 4.4, 2.6, 3, 8.4, pi, .06)
    torno([(2.1, 0), (0, 1.5)], tj, (-3.6, 43.5, 8.6), (0, 0, math.pi / 4), n=4)
    osc = liso("4a2a1a", .7)
    for x in (-.8, 1.1, 3.0, 4.9):
        caja(x, 40.45, 2.4, .8, .1, 1.7, osc, .02)
        cil(x, 40.45, 3.25, .4, .1, osc, (math.pi / 2, 0, 0), 0, n=24)
    caja(-3.6, 41.95, 6.4, .7, .1, 1.3, osc, .02)
    cip = [liso(c, .8) for c in ("2a4a24", "3a5e2c", "1e3a1c")]
    cp = hojas(900, .5, .13, cip, 4)
    for x, y, h in ((-6.4, 41, 7), (-7.6, 42, 6), (7.4, 40.5, 7.4), (8.8, 41.5, 6.2), (-5.4, 40.6, 5.2)):
        for q in range(8):
            u = q / 8
            copia(cp, (x, y, .5 + h * u), (1.5 * (1 - u) ** .7 + .2, 1.5 * (1 - u) ** .7 + .2, 1.5))
    # barricas, canasto con uvas, copa y guitarra
    barril(-1.12, -1.75, 1.02)
    ma2 = madera("4a2a16", "a06a3c", "z", .7, .1)
    mim = madera("8a5a2c", "d0a060", "x", .8, 0, 3)
    cx, cy = 1.02, -1.85
    for q in range(9):
        aro(cx, cy, .03 + q * .035, .21 + q * .007, .02, mim)
    cil(cx, cy, .17, .2, .3, liso("3a2414", 1), n=30, r2=.25)
    caño([(cx + .27 * math.cos(q), cy, .32 + .42 * math.sin(q)) for q in [k * math.pi / 16 for k in range(17)]], .018, mim)
    for q in range(26):
        a, r = q * 2.4, .2 * math.sqrt(q / 26)
        copia(uv[q % 4], (cx + r * math.cos(a), cy + r * math.sin(a), .5 + .07 * (1 - r * 4) + .03 * (q % 3)), 1.05, (rnd.uniform(-1.2, 1.2), rnd.uniform(-1.2, 1.2), a))
    for q in range(3):
        copia(uv[q], (cx - .3 + .08 * q, cy - .28 - .05 * q, .11), 1.05, (1.5, .2 * q, q))
    vi = liso("f4fbff", .02, vidrio=1)
    cop = [(.075, 0), (.07, .008), (.012, .016), (.01, .16), (.03, .185), (.07, .24), (.075, .31), (.062, .37)]
    torno(cop, vi, (-1.2, -1.95, .735), n=32)
    torno([(0, .19), (.03, .192), (.066, .24), (.07, .28), (0, .28)], liso("7a0f24", .1, barniz=1), (-1.2, -1.95, .735), n=32)
    bot = liso("1a3020", .08, barniz=1)
    torno([(0, 0), (.055, 0), (.058, .02), (.058, .26), (.045, .31), (.02, .35), (.018, .44), (.022, .445), (.022, .46), (0, .46)], bot, (-.98, -1.7, .735), n=32)
    torno([(.0592, .06), (.0592, .2)], liso("f4ead4", .7), (-.98, -1.7, .735), n=32)
    guitarra((1.4, -1.0, .52), "acustica", "a85e24", 1.42, (math.radians(-10), 0, math.radians(-16)))
    nube3d(-16, 118, 46, 5, 2)
    nube3d(14, 118, 54, 5.4, 5)
    sol((52, 0, 48), 4.3, "ffe2b0", .015)
    area((0, -5.5, 4.6), (0, 0, 1.0), 220, 3.4, "fff0dc", None, False)
    camara(-5.6, 1.62, 1.85, 71)
