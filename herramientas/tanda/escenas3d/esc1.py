def nieve_mat(h="eef4ff", rel=.15):
    nv, nt, b = nuevo("nieve")
    b.inputs["Base Color"].default_value, b.inputs["Roughness"].default_value = rgb(h), .55
    b.inputs["Subsurface Weight"].default_value = .25
    f = textura(nt, "ShaderNodeTexNoise", 30, Detail=6)
    relieve(nt, b, f.outputs["Fac"], rel, .02)
    return nv


def saco(mat, sem=0, a=.52, b=.3, h=.2):
    """bolsa de arena, para copiar"""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=22, radius=1)
    s = lambda v, e: math.copysign(abs(v) ** e, v)
    for q in bm.verts:
        p = q.co.copy()
        d = 1 + .07 * noise.fractal(p * 1.7 + Vector((sem * 5.3, 0, 0)), 1, 2, 3)
        q.co = Vector((s(p.x, .5) * a / 2, s(p.y, .6) * b / 2 * (1 - .18 * abs(p.x) ** 3), s(p.z, .7) * h / 2 * (1 - .25 * abs(p.x) ** 4))) * d
    me = bpy.data.meshes.new("saco")
    bm.to_mesh(me)
    bm.free()
    return pone(objeto("saco", me, (0, -90, 0), (0, 0, 0)), mat, 0, True)


def arbolito(x, y, z, h, nv, sem=0, velas=16, luz=14, estrella=True):
    """pinito de Navidad con velas prendidas"""
    rnd = random.Random(sem)
    pino(x, y, h, liso("1f5a38", .85), sem, nv, z)
    lla, cera = liso("ffb648", .4, emite=26), liso("fff4dc", .5)
    for k in range(velas):
        t = (k + .5) / velas * .86
        r, a = h * .235 * (1 - t) ** .85 + .04, k * 2.4 + rnd.uniform(-.3, .3)
        px, py, pz = x + r * math.cos(a), y + r * math.sin(a), z + h * (.2 + .8 * t)
        cil(px, py, pz, .011 * h ** .5, .07 * h ** .5, cera, n=10, bisel=0)
        bola(px, py, pz + .06 * h ** .5, .016 * h ** .5, lla, (1, 1, 1.9))
    if estrella:
        pts = [((.1 if q % 2 == 0 else .042) * math.sin(q * math.pi / 5), (.1 if q % 2 == 0 else .042) * math.cos(q * math.pi / 5)) for q in range(10)]
        recorte(pts, liso("ffd860", .3, .3, emite=4), (x, y - .02, z + h * 1.04), h ** .6, .03)
    if luz:
        punto((x, y - h * .34, z + h * .5), luz, "ffb45a", .12)


def farol(loc, s=1, fuerza=16, h="ffb050"):
    """farol de querosén"""
    x, y, z = loc
    hi, vi = liso("3a3430", .45, .8), liso("fff0d0", .05, vidrio=1)
    pz = [torno([(0, 0), (.09, 0), (.095, .02), (.085, .06), (.05, .08), (.05, .1)], hi, n=28),
          torno([(.05, .1), (.075, .15), (.075, .2), (.05, .27)], vi, n=28),
          torno([(.05, .27), (.07, .28), (.05, .33), (.03, .34), (.03, .37), (0, .37)], hi, n=28), bola(0, 0, .17, .022, liso(h, .4, emite=40), (1, 1, 1.9))]
    for d in (-1, 1):
        pz.append(caño([(d * .095, 0, .03), (d * .1, 0, .2), (d * .06, 0, .32)], .006, hi))
    pz.append(caño([(.1 * math.cos(math.pi * k / 12), 0, .33 + .13 * math.sin(math.pi * k / 12)) for k in range(13)], .005, hi))
    grupo(pz, loc, s)
    if fuerza:
        punto((x, y - .13 * s, z + .2 * s), fuerza, h, .08)


def alambrado(pts, nv, sem=0, hilos=3, alto=.95):
    """postes con alambre de púas a lo largo de los puntos (x, y, z)"""
    rnd = random.Random(sem)
    po, al = madera("2e2018", "6a4e38", "z", .9, 0), liso("4a4a52", .5, .7)
    tops = []
    for k, (x, y, z) in enumerate(pts):
        ix, iy = rnd.uniform(-.1, .1), rnd.uniform(-.1, .1)
        cil(x, y, z + alto / 2, .045, alto + .1, po, (iy, ix, 0), n=12)
        bola(x + ix * alto / 2, y - iy * alto / 2, z + alto + .07, .06, nv, (1, 1, .5))
        tops.append((x, y, z, ix, iy))
    for a, b in zip(tops, tops[1:]):
        L = math.dist(a[:2], b[:2])
        n = max(8, int(L / .09))
        for hh in range(hilos):
            u0 = alto * (.3 + .62 * hh / max(1, hilos - 1))
            p = []
            for q in range(n + 1):
                u = q / n
                p.append((a[0] + (b[0] - a[0]) * u + .025 * math.sin(q * 1.9 + hh), a[1] + (b[1] - a[1]) * u + .025 * math.cos(q * 1.9), a[2] + (b[2] - a[2]) * u + u0 - .1 * math.sin(math.pi * u) + .025 * math.cos(q * 1.9)))
            caño(p, .0055, al)
            for q in range(1, n, 3):
                x, y, z = p[q]
                caño([(x - .035, y, z - .035), (x + .035, y, z + .035)], .004, al)
                caño([(x + .035, y, z - .03), (x - .035, y, z + .03)], .004, al)


def arbol_seco(x, y, z, h, mat, sem=0, prof=4):
    """árbol sin hojas"""
    rnd = random.Random(sem)

    def rama(p, d, L, r, n):
        q = p + d * L
        m = p + d * L * .5 + Vector((rnd.uniform(-.06, .06), rnd.uniform(-.06, .06), 0)) * L
        tubo([tuple(p), tuple(m), tuple(q)], [r, r * .85, r * .68], mat, n=8)
        if n:
            for _ in range(2 if n > 1 else 3):
                e = (d + Vector((rnd.uniform(-.75, .75), rnd.uniform(-.6, .6), rnd.uniform(.05, .5)))).normalized()
                rama(q, e, L * rnd.uniform(.6, .82), r * .62, n - 1)
    rama(Vector((x, y, z)), Vector((rnd.uniform(-.08, .08), 0, 1)).normalized(), h * .36, h * .035, prof)


def huella(x, y, z, mat, ang=0):
    """pisada de bota: suela y taco"""
    c, s = math.cos(ang), math.sin(ang)
    for d, r, e in ((.045, .062, (.72, 1.25, .1)), (-.075, .045, (.8, .85, .12))):
        bola(x - s * d, y + c * d, z, r, mat, e).rotation_euler = (0, 0, ang)


def copos(n, sem=0, y1=9, h="ffffff", emite=.9):
    rnd = random.Random(sem)
    c = liso(h, .8, emite=emite)
    for _ in range(n):
        y = rnd.uniform(-3.6, y1)
        w = (5.5 + y) * .42
        bola(rnd.uniform(-w, w), y, rnd.uniform(.1, 6.5), rnd.uniform(.007, .018), c)


def trincheras():
    """Nochebuena de 1914: trinchera nevada con arbolitos con velas sobre las bolsas"""
    rnd = random.Random(148)
    cielo_degrade([(0, "8a94cc"), (.16, "5464ac"), (.45, "28387e"), (1, "101a4c")], .85)
    estrellas(330, 148)
    luna(-3.4, 60, 27, 2.5, 2.2, "b8b8b0", "fffdf0")
    nv = nieve_mat()
    ma = [madera(a, b, "y", .85, 0) for a, b in (("3a2618", "80583a"), ("46301e", "8e6644"), ("2e1e14", "6e4a30"))]
    mz = madera("3a2618", "7a5438", "z", .85, 0)
    mx = [madera(a, b, "x", .85, 0) for a, b in (("4a3222", "9a7250"), ("56402c", "a88260"))]
    X, FO = 1.86, 8.2
    # paredes de tablas y postes
    for s in (-1, 1):
        for f in range(7):
            y = -6 + rnd.uniform(-1, 0)
            while y < FO:
                L = rnd.uniform(1.6, 2.4)
                caja(s * (X + .02 * rnd.random() + .018 * f), y + L / 2, .17 + f * .29, .05, L - .015, .275, rnd.choice(ma), .01, (rnd.uniform(-.006, .006), 0, 0))
                y += L
        for k in range(9):
            y = -4.6 + k * 1.55
            caja(s * (X - .06), y, 1.08, .11, .13, 2.2, mz, .015, (0, s * .05, 0))
    # bolsas de arena
    sa = [saco(tela(a, b, 90), k) for k, (a, b) in enumerate((("8a7a58", "b09c74"), ("7c6c4e", "a08c66"), ("968664", "bcaa82"), ("74664a", "968260")))]
    for s in (-1, 1):
        for f in range(3):
            y = -5.4 + .26 * (f % 2)
            while y < FO + 1:
                copia(rnd.choice(sa), (s * (X + .16 + .03 * f) + rnd.uniform(-.02, .02), y, 2.2 + f * .165), rnd.uniform(.96, 1.06), (0, 0, math.pi / 2 + rnd.uniform(-.08, .08)))
                y += .53
    # nieve arriba, cayendo sobre las bolsas
    for s in (-1, 1):
        def alto(x, y, s=s):
            q = abs(x) - X
            return 2.6 + .13 * ruido(x * .7, y * .7, 3, 4) + .05 * smooth(q / 2) - .3 * smooth((.13 + .06 * math.sin(y * 3.1 + s) - q) / .13) + .9 * smooth((q - 6) / 10)
        terreno(alto, *((X - .02, 26) if s > 0 else (-26, -X + .02)), -6, 44, 190, nv)
    # piso: nieve pisada y pasarela de tablas
    terreno(lambda x, y: .035 + .05 * ruido(x * 2.2, y * 2.2, 7, 4) - .055 * smooth((.62 - abs(x)) / .2) + .12 * smooth((abs(x) - 1.2) / .6), -X - .1, X + .1, -6.5, FO + .4, 130, nv)
    for s in (-1, 1):
        caja(s * .36, 1, .035, .09, 14, .05, ma[1], .01)
    y = -6.2
    while y < FO - .4:
        caja(rnd.uniform(-.02, .02), y, .075, 1.04, .135, .035, rnd.choice(mx), .008, (0, 0, rnd.uniform(-.025, .025)))
        y += .172
    # fondo: pared de bolsas y el árbol grande
    for f in range(13):
        for k in range(9):
            copia(rnd.choice(sa), (-2.1 + k * .53 + .26 * (f % 2), FO + .3 + rnd.uniform(-.02, .02), .1 + f * .168), rnd.uniform(.97, 1.05), (0, 0, rnd.uniform(-.06, .06)))
    terreno(lambda x, y: 2.32 + .1 * ruido(x, y, 9, 4) - .22 * smooth((FO + .28 - y) / .16), -2.6, 2.6, FO + .1, FO + 3, 60, nv)
    caja(0, FO - .75, .35, 1.0, .8, .7, mx[0], .02)
    arbolito(0, FO - .75, .68, 2.35, nv, 5, 40, 70)
    # arbolitos sobre las bolsas
    for k, (y, h) in enumerate(((-.2, .8), (1.7, .88), (3.7, .84), (6.0, .95), (8.6, .9), (11.6, 1.0), (15.5, 1.05), (20.5, 1.1))):
        for s in (-1, 1):
            arbolito(s * (X + .3), y + (.75 if s > 0 else 0), 2.58, h, nv, k * 2 + (s > 0), 14 if k < 5 else 9, (9, 11, 12, 14, 12, 0, 0, 0)[k])
    # alambrado y árboles pelados
    for s in (-1, 1):
        alambrado([(s * (3.5 + .25 * (k % 2)), .5 + k * 2.3, 2.66) for k in range(9)], nv, 20 + s)
    se = liso("1c1a30", .95)
    for k, (x, y, h) in enumerate(((-7.5, 17, 7.5), (8.4, 19, 8.5), (-13, 28, 9), (4.6, 34, 8), (14, 30, 10), (-4.2, 38, 9))):
        arbol_seco(x, y, 2.6, h, se, k + 3)
    # faroles en los postes
    hi = liso("2c2826", .5, .7)
    for s, y in ((-1, .05), (1, 1.6), (-1, 3.15), (1, 4.7)):
        x = s * (X - .13)
        caño([(x, y, 1.98), (x - s * .2, y, 1.98), (x - s * .2, y, 1.9)], .009, hi)
        farol((x - s * .2, y, 1.45), 1.0, 13)
    # brasero de lata
    bx, by = -1.12, .75
    torno([(.2, .1), (.23, .12), (.26, .52), (.27, .53), (.25, .53), (.22, .16), (0, .16)], liso("4a3a32", .6, .7), (bx, by, 0), n=36)
    br = liso("ff6a20", .8, emite=9)
    for k in range(18):
        a = k * 1.05
        bola(bx + .262 * math.cos(a) * (.93 + .05 * (k // 6)), by + .262 * math.sin(a) * (.93 + .05 * (k // 6)), .2 + .1 * (k // 6), .024, br)
    for k in range(20):
        roca(bx + rnd.uniform(-.17, .17), by + rnd.uniform(-.17, .17), .49, .05, br if k % 3 else liso("241612", .9), k, detalle=2)
    for k in range(7):
        llama(bx + rnd.uniform(-.13, .13), by + rnd.uniform(-.1, .1), .5, rnd.uniform(.26, .5), .06, k + 40)
    for a in (0, 2.09, 4.19):
        cil(bx + .2 * math.cos(a), by + .2 * math.sin(a), .06, .014, .14, hi, n=10)
    punto((bx, by - .2, .85), 30, "ff8a3c", .15)
    # cajones con la guitarra, el acordeón y regalos
    cj = madera("5a3e26", "a87c52", "x", .8, 0)
    cajon((1.32, -.72, .04), .78, .56, .5, (0, 0, .12), cj)
    cajon((-1.28, -1.05, .04), .66, .5, .4, (0, 0, -.15), cj)
    guitarra((1.17, -1.42, .5), "acustica", "a0602a", 1.4, (math.radians(-12), 0, math.radians(-16)))
    acordeon((-1.24, -1.08, .3), .98, (0, 0, .28))
    ro, ve, cr = tela("b02430", None, 60), tela("2a6a48", None, 60), tela("f0e4cc", None, 60)
    for x, y, z, a, h, m1, m2, g in ((1.42, -.62, .4, .3, .19, ro, cr, .3), (1.38, -.64, .59, .2, .13, ve, ro, -.2), (.86, -.5, .06, .22, .18, cr, ro, .5)):
        caja(x, y, z + h / 2, a, a * .8, h, m1, .008, (0, 0, g))
        caja(x, y, z + h / 2, a * 1.02, .03, h * 1.03, m2, .002, (0, 0, g))
        caja(x, y, z + h / 2, .03, a * .82, h * 1.03, m2, .002, (0, 0, g))
        for d in (-1, 1):
            aro(x + d * .028 * math.cos(g), y + d * .028 * math.sin(g), z + h + .02, .026, .008, m2, (math.pi / 2, .6 * d, g))
    copos(300, 148)
    sol((48, 0, 38), .95, "a8bcff", .05)
    area((0, -5.5, 4.6), (0, .3, .9), 165, 3.4, "d8d4ec", None, False)
    niebla(.006, "c8d0ff", ((0, 8, 3.4), (18, 30, 7.4)))
    camara(-5.6, 1.45, 1.92, 71)


def tregua():
    """tierra de nadie nevada al amanecer, la mañana de Navidad: huellas, pelota y arbolitos con velas"""
    rnd = random.Random(149)
    cielo_degrade([(0, "ffe0a0"), (.07, "ffb878"), (.2, "f0929c"), (.44, "9a88cc"), (1, "34509e")], .9)
    nv = nieve_mat("f2f4ff", .2)

    def alt(x, y):
        h = .16 * ruido(x * .35, y * .35, 4, 4) * min(1, .15 + abs(x) / 2) + .02 * math.sin(y * 5 + 2.4 * ruido(x * .8, y * .4, 3, 3) * 4) * min(1, .4 + abs(x) / 2) + .55 * smooth((y - 14) / 26) * (.6 + .5 * math.sin(x * .16))
        for px, py, r in ((3.7, 6.6, 1.25), (-4.4, 9.5, 1.6)):
            q = math.hypot(x - px, (y - py)) / r
            h += -.42 * max(0, 1 - q * q) ** .8 + .13 * math.exp(-((q - 1.12) / .2) ** 2)
        return h
    terreno(alt, -34, 34, -6.5, 60, 300, nv)
    terreno(lambda x, y: 6 * max(0, .25 + .7 * ruido(x * .03, y * .03, 5, 4)) - .4, -90, 90, 66, 120, 110, liso("8a8cc0", 1))
    hie = liso("b8d4e8", .04, barniz=1)
    cil(3.7, 6.6, -.24, .95, .02, hie, n=50)
    cil(-4.4, 9.5, -.22, 1.2, .02, hie, n=50)
    bola(2.6, 112, 5.6, 4.4, liso("ffe6a0", .8, emite=14))
    # caserío e iglesia a lo lejos
    pi, te = revoque("8a7c86", "a898a0", 3, .3), nv
    lu = liso("ffc468", .5, emite=3)
    for k, (x, y, a, h) in enumerate(((-9.5, 46, 3.2, 1.9), (-5.6, 48, 2.6, 1.7), (-14, 50, 3.4, 2.1), (10.6, 50, 3.0, 1.9), (15.5, 48, 3.4, 2.2), (6.8, 54, 2.6, 1.7))):
        z = alt(x, y)
        caja(x, y, z + h / 2, a, 2.2, h, pi, .02)
        for s in (-1, 1):
            caja(x, y + s * .62, z + h + .5, a * 1.08, 1.62, .1, te, .04, (s * -.72, 0, 0))
        me = bpy.data.meshes.new("hz")
        me.from_pydata([(-a / 2, -1.1, h), (-a / 2, 1.1, h), (-a / 2, 0, h + .98), (a / 2, -1.1, h), (a / 2, 1.1, h), (a / 2, 0, h + .98)], [], [(0, 1, 2), (3, 5, 4)])
        pone(objeto("hz", me, (x, y, z), (0, 0, 0)), pi)
        for d in (-.28, .28):
            caja(x + d * a, y - 1.12, z + h * .55, .34, .05, .44, lu, .01)
    ix, iy = -1.6, 50
    z = alt(ix, iy)
    caja(ix, iy, z + 1.7, 2.6, 3.4, 3.4, pi, .03)
    caja(ix, iy - 2.0, z + 2.9, 1.5, 1.5, 5.8, pi, .03)
    torno([(1.12, 0), (.98, .15), (.02, 3.6)], liso("5a6088", .7), (ix, iy - 2.0, z + 5.8), n=4)
    for s in (-.0,):
        caja(ix, iy - 2.78, z + 4.4, .42, .06, .9, lu, .02)
    caño([(ix, iy - 2, z + 9.3), (ix, iy - 2, z + 10.1)], .04, liso("4a4a5a", .5))
    caño([(ix - .25, iy - 2, z + 9.8), (ix + .25, iy - 2, z + 9.8)], .04, liso("4a4a5a", .5))
    se = liso("4a3e5a", .95)
    for k, (x, y, h) in enumerate(((-5.4, 13, 6.0), (6.6, 15, 6.8), (-11, 24, 8), (12, 27, 9), (4.4, 34, 7), (-7.4, 36, 7.4), (18, 38, 9), (-19, 38, 9))):
        arbol_seco(x, y, alt(x, y) - .1, h, se, k + 13)
    # alambrado abierto en el medio
    for s in (-1, 1):
        alambrado([(s * (2.15 + k * 1.35), 2.6 + k * .55, alt(s * (2.15 + k * 1.35), 2.6 + k * .55)) for k in range(6)], nv, 50 + s)
        alambrado([(s * (2.9 + k * 2.0), 10.5 + k * .4, alt(s * (2.9 + k * 2.0), 10.5 + k * .4)) for k in range(6)], nv, 60 + s, 2)
    # arbolitos con velas de los dos lados
    for k, (x, y, h) in enumerate(((1.62, 2.3, 1.15), (2.1, 5.2, 1.3), (2.7, 9.0, 1.5), (3.5, 14, 1.75), (4.6, 20, 2.0), (6.2, 28, 2.3))):
        for s in (-1, 1):
            yy = y + (.55 if s < 0 else 0)
            arbolito(s * x, yy, alt(s * x, yy) - .03, h, nv, 30 + k * 2 + (s > 0), 18 if k < 3 else 10, (9, 9, 7, 0, 0, 0)[k])
    # huellas que se encuentran en el medio
    hu = liso("9aa8d8", .8)
    for s in (-1, 1):
        for k in range(15):
            u = k / 14
            x, y = s * (2.1 - 1.72 * u ** .8), 3.6 - 3.3 * u
            d = (-1) ** k * .1
            huella(x + d * .55, y + d * .8, alt(x, y) + .006, hu, s * .55)
    # pelota de cuero
    cu, co = revoque("6a3a1c", "8e5430", 14, .25, .6), liso("2c160a", .8)
    px, py, r = .3, .95, .16
    pz = [bola(0, 0, 0, r, cu)]
    for q in range(6):
        pz.append(aro(0, 0, 0, r * 1.002, .0035, co, (math.pi / 2, 0, q * math.pi / 6)))
    for q in (-.35, .35):
        pz.append(aro(0, 0, r * q, r * math.sqrt(1 - q * q) * 1.002, .0035, co))
    for q in range(6):
        pz.append(caja((q - 2.5) * .016, -r * .995, .0, .004, .012, .03, liso("e8dcc0", .7), .001))
    grupo(pz, (px, py, alt(px, py) + r * .94), 1, (.5, .4, .3))
    # cajones, guitarra, farol y acordeón
    cj = madera("5a3e26", "a87c52", "x", .8, 0)
    cajon((1.36, -.75, alt(1.36, -.75) - .02), .78, .56, .5, (0, 0, .12), cj)
    cajon((-1.3, -.95, alt(-1.3, -.95) - .02), .7, .52, .42, (0, 0, -.12), cj)
    guitarra((1.2, -1.45, .46 + alt(1.2, -1.4)), "acustica", "a0602a", 1.4, (math.radians(-12), 0, math.radians(-16)))
    acordeon((-1.26, -.98, .26 + alt(-1.26, -.98)), .98, (0, 0, .26))
    farol((.72, -.62, alt(.72, -.62) - .01), 1.15, 9)
    # pastitos secos que asoman y ondas del viento
    ps = [mata(16, .1, .3, liso(c, .9), k, .006, .4) for k, c in enumerate(("8a7a5a", "a8946a"))]
    for k in range(70):
        x, y = rnd.choice((-1, 1)) * rnd.uniform(.9, 4.5), rnd.uniform(-3.4, 11)
        copia(ps[k % 2], (x, y, alt(x, y) - .03), rnd.uniform(.5, 1.0), (0, 0, k))
    for s, x0 in ((-1, -.45), (1, .5)):
        for k in range(9):
            x, y = x0 + s * .02 * k, -4.0 + k * .43
            d = (-1) ** k * .1
            huella(x + d, y, alt(x + d, y) + .006, hu, -s * .06)
    copos(110, 149, 9, "ffffff", .5)
    sol((-82.5, 0, 2), 5.5, "ffbe80", .02)
    area((0, -5.5, 4.6), (0, .3, .9), 150, 3.4, "f4dce8", None, False)
    niebla(.004, "ffd8c0", ((0, 26, 3), (70, 60, 8)))
    camara(-5.6, 1.45, 1.8, 71)
