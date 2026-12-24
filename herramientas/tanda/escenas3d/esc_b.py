def silla(loc, ang=0, s=1, mad=None, asiento="b89060"):
    """silla thonet de madera curvada"""
    m = mad or madera("2a120a", "6a3418", "z", .3, .6)
    o = [cil(0, 0, .46, .2, .035, m, n=36, bisel=.012), cil(0, 0, .48, .165, .012, tela(asiento, None, 60), n=36)]
    for q in (.7, 2.44, 3.84, 5.58):
        o.append(caño([(.15 * math.cos(q), .15 * math.sin(q), .45), (.21 * math.cos(q), .21 * math.sin(q), 0)], .014, m))
    o.append(caño([(.19 * math.cos(q), .19 * math.sin(q), .2) for q in [k * math.pi / 12 for k in range(24)]], .008, m, True))
    for r, h, g in ((.18, .46, .014), (.11, .34, .009)):
        o.append(caño([(r * math.cos(q) * (1.06 if h > .4 else 1), .17 + .05 * math.sin(q), .47 + h * math.sin(q) ** .55) for q in [k * math.pi / 20 for k in range(21)]], g, m))
    return grupo(o, loc, s, (0, 0, ang))


def milonga():
    """salón de tango: damero, telón rojo, arañas, mesitas y orquesta típica"""
    cielo("ffb080", .1)
    rnd = random.Random(143)
    caja(0, 0, -.05, 9, 18, .1, damero("14100e", "e8d8b8", 2.1, .1, .9), 0)
    par, zoc, oro = revoque("5a0e18", "7a1a26", 2, .12), madera("2a100a", "6a2c16", "z", .35, .5), liso("e0a840", .25, 1)
    caja(0, 3.4, 2.8, 8, .2, 5.6, par, 0)
    for s in (-1, 1):
        caja(s * 2.75, -1, 2.8, .2, 10, 5.6, par, 0)
        for q in range(12):
            caja(s * 2.62, -5.4 + q * .74, .62, .06, .7, 1.24, zoc, .012)
            caja(s * 2.58, -5.4 + q * .74, .62, .04, .5, .94, zoc, .02)
        caja(s * 2.6, -1, 1.28, .12, 10, .07, oro, .015)
        caja(s * 2.6, -1, 4.7, .16, 10, .12, oro, .03)
        # espejos con arco dorado y apliques
        for y in (-1.7, .5):
            c = [(y + d, z) for d, z in ((-.42, 1.62), (-.42, 2.7), (-.3, 3.02), (0, 3.2), (.3, 3.02), (.42, 2.7), (.42, 1.62))]
            caño([(s * 2.6, a, z) for a, z in c], .04, oro, True)
            me = bpy.data.meshes.new("esp")
            me.from_pydata([(s * 2.625, a, z) for a, z in c], [], [tuple(range(7))])
            pone(objeto("esp", me, (0, 0, 0), (0, 0, 0)), liso("c8c0b8", .04, 1))
        for y in (-.6, 1.6, -2.8):
            caño([(s * 2.64, y, 2.1), (s * 2.42, y, 2.02), (s * 2.36, y, 2.2)], .014, oro)
            torno([(.045, 0), (.1, .16)], liso("ffd8a0", .4, emite=3.2), (s * 2.36, y, 2.18), n=28)
            punto((s * 2.3, y, 2.42), 13, "ffc080", .08)
    caja(0, -1, 5.55, 8, 10, .1, revoque("e8d0a8", "f8e8c8", 2, .05), 0)
    # escenario con telón
    ta = madera("4a2412", "9a5a30", "x", .35, .5)
    caja(0, 2.3, .22, 5.4, 2.3, .44, ta, .02)
    caja(0, 1.14, .22, 5.4, .06, .42, zoc, .01)
    for q in range(13):
        bola(-2.4 + q * .4, 1.08, .4, .032, liso("ffe0a0", .3, emite=14))
    te = tela("a80c1c", "d02030", 90)
    cortina(-2.6, 2.6, 3.2, .44, 5.0, tela("0a3448", "145468", 90), 22, .07)
    cortina(-2.65, -.2, 1.5, .46, 4.6, te, 11, .09, -2.55, .62)
    cortina(.2, 2.65, 1.5, .46, 4.6, te, 11, .09, 2.55, .62)
    for s in (-1, 1):
        caño([(s * 2.6, 1.4, 1.9), (s * 2.1, 1.34, 1.78), (s * 1.72, 1.4, 1.96)], .03, oro)
    n = 72
    v = []
    for j in range(9):
        for i in range(n * 3 + 1):
            u = i / (n * 3)
            z = 4.95 - j / 8 * (.55 + .22 * abs(math.sin(u * math.pi * 5)))
            v.append((-2.65 + 5.3 * u, 1.36 + .06 * math.sin(u * n * 2) * (.4 + j / 10), z))
    w = n * 3 + 1
    me = bpy.data.meshes.new("cen")
    me.from_pydata(v, [], [(j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i) for j in range(8) for i in range(w - 1)])
    pone(objeto("cen", me, (0, 0, 0), (0, 0, 0)), te, 0, True)
    caño([(-2.65 + 5.3 * i / 120, 1.3, 4.95 - (.57 + .22 * abs(math.sin(i / 120 * math.pi * 5)))) for i in range(121)], .025, oro)
    # cartel con bombitas
    caja(0, 1.12, 4.0, 2.3, .12, .66, liso("0e2a4a", .3, barniz=.8), .06)
    caja(0, 1.09, 4.0, 2.2, .1, .56, liso("7a0c1c", .3, barniz=.8), .05)
    letrero("MILONGA", 0, 1.02, 3.99, .42, liso("ffb830", .5, emite=1.0), .02, fuente="/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf" if os.path.exists("/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf") else None)
    bo = liso("ffd890", .3, emite=16)
    for q in range(40):
        u = q / 40 * 5.92
        x, z = (-1.15 + u, .33) if u < 2.3 else (1.15, .33 - (u - 2.3)) if u < 2.96 else (1.15 - (u - 2.96), -.33) if u < 5.26 else (-1.15, -.33 + (u - 5.26))
        bola(x, 1.05, 4.0 + z, .03, bo)
    # orquesta: piano, contrabajo, bandoneón y violín
    ne = liso("0c0a0c", .12, barniz=1)
    pi = [caja(0, 0, .62, 1.3, .5, 1.2, ne, .03), caja(0, -.02, 1.24, 1.38, .58, .06, ne, .02), caja(0, -.38, .68, 1.3, .32, .09, ne, .02), caja(0, -.41, .735, 1.16, .2, .02, liso("fffaf0", .2), .003)]
    for q in range(34):
        pi.append(caja(-.565 + q * .0345, -.41, .747, .0015, .2, .003, liso("5a5048", .6), 0))
        if q % 7 in (0, 1, 3, 4, 5) and q < 33:
            pi.append(caja(-.548 + q * .0345, -.37, .755, .019, .12, .02, ne, .003))
    pi += [caja(s * .58, -.45, .33, .07, .07, .62, ne, .01) for s in (-1, 1)] + [caja(0, -.3, .98, .7, .02, .3, liso("f8f0dc", .8), .004, (-.2, 0, 0))]
    grupo(pi, (-1.25, 2.4, .44), 1, (0, 0, .35))
    violin((1.72, 2.2, 1.28), 3.7, (math.radians(-8), 0, math.radians(-14)), "9a4a1c")
    cil(1.72, 2.16, .52, .012, .2, oro, n=12)
    for x, y in ((-.28, 1.75), (.62, 1.75)):
        silla((x, y, .44), 0 if x < 0 else -.3, 1.0)
    bandoneon((-.28, 1.66, .94), 1.05, (0, 0, .12), 1.5)
    violin((.62, 1.7, 1.18), 1.35, (math.radians(-14), .1, -.2))
    for x in (-.75, .2, 1.1):
        caño([(x, 1.42, .44), (x, 1.42, 1.32)], .011, liso("16161a", .4, .6))
        for q in (0, 2.1, 4.2):
            caño([(x, 1.42, .6), (x + .16 * math.cos(q), 1.42 + .16 * math.sin(q), .45)], .009, liso("16161a", .4, .6))
        caja(x, 1.4, 1.44, .42, .015, .28, liso("16161a", .4, .5), .004, (-.3, 0, 0))
        caja(x, 1.385, 1.45, .34, .008, .24, liso("fff8e8", .8), 0, (-.3, 0, 0))
    # arañas
    for x, y, z, e in ((-1.25, -.4, 4.35, 1.0), (1.25, -.4, 4.35, 1.0)):
        caño([(x, y, z + .5 * e), (x, y, 5.5)], .012, oro)
        torno([(.02, .5), (.05, .42), (.03, .3), (.08, .18), (.05, .04), (.1, -.06), (.03, -.16), (0, -.2)], oro, (x, y, z), esc=e, n=28)
        vi = liso("fff4e0", .02, vidrio=1)
        for q in range(8):
            a = q * math.pi / 4
            p = [(x + e * rr * math.cos(a), y + e * rr * math.sin(a), z + e * zz) for rr, zz in ((.05, .05), (.2, -.08), (.4, -.04), (.46, .08))]
            caño(p, .012 * e, oro)
            torno([(.02, 0), (.055, .02), (.05, .03)], oro, (p[-1][0], p[-1][1], p[-1][2]), esc=e, n=20)
            cil(p[-1][0], p[-1][1], p[-1][2] + .07 * e, .016 * e, .11 * e, liso("fff4dc", .5), n=14)
            bola(p[-1][0], p[-1][1], p[-1][2] + .16 * e, .022 * e, liso("ffd080", .3, emite=30), (1, 1, 1.7))
            for d in range(4):
                bola(p[2][0], p[2][1], p[2][2] - .05 - .045 * d, .016 - .002 * d, vi)
            caño([(x + .05 * math.cos(a), y + .05 * math.sin(a), z + .4), (x + .28 * math.cos(a), y + .28 * math.sin(a), z + .12), (p[-1][0], p[-1][1], p[-1][2])], .006, vi)
        punto((x, y, z + .05), 80, "ffc880", .3)
    # mesas con mantel, velador, copas y rosa
    ma, cop = tela("b81424", "d8283a", 110), liso("fff8f0", .02, vidrio=1)
    for x, y in ((-1.62, -.95), (1.62, -1.0)):
        v, f = [], []
        m = 80
        for j, (r, z) in enumerate(((0, .76), (.36, .76), (.385, .745), (.4, .6), (.43, .3), (.46, .14))):
            for i in range(m):
                a = 2 * math.pi * i / m
                q = r * (1 + (.085 * math.sin(a * 9) * max(0, j - 2) / 3))
                v.append((q * math.cos(a), q * math.sin(a), z))
        for j in range(5):
            for i in range(m):
                f.append((j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i))
        me = bpy.data.meshes.new("man")
        me.from_pydata(v, [], f)
        pone(objeto("man", me, (x, y, 0), (0, 0, 0)), ma, 0, True)
        torno([(.09, 0), (.08, .02), (.018, .05), (.018, .22)], oro, (x, y, .76), n=24)
        torno([(.13, .2), (.07, .34)], liso("ffb060", .5, emite=2.2), (x, y, .76), n=36)
        punto((x, y - .05, 1.0), 9, "ffb060", .06)
        for dx, dy in ((-.2, -.12), (.2, -.14)):
            torno([(.05, 0), (.045, .006), (.007, .012), (.007, .1), (.03, .13), (.042, .17), (.036, .23)], cop, (x + dx, y + dy, .762), n=24)
            torno([(0, .125), (.028, .13), (.04, .168), (.04, .19), (0, .19)], liso("7a0c20", .1, barniz=1), (x + dx, y + dy, .762), n=24)
    silla((-1.95, -1.55, 0), .4)
    silla((2.0, -.35, 0), -1.4)
    silla((1.86, -1.75, 0), 2.7)
    guitarra((-1.2, -1.75, .52), "acustica", "b86a2c", 1.42, (math.radians(-11), 0, math.radians(17)))
    # rosa en el piso y sombrero sobre la mesa derecha
    ro = liso("d81830", .55)
    for q in range(16):
        a, r = q * 2.4, .006 + .0028 * q
        bola(1.62 + r * math.cos(a), -1.25 + r * math.sin(a), .8 + .004 * (q % 3), .02, ro, (1, 1, .8))
    fe = tela("16141a", "24222a", 120)
    torno([(.2, .012), (.195, 0), (.115, .008), (.112, .1), (.09, .125), (.03, .11), (0, .1)], fe, (1.5, -.9, .765), n=40)
    torno([(.1165, .014), (.1165, .045)], liso("a01020", .6), (1.5, -.9, .765), n=40)
    area((0, .3, 4.3), (0, 2.6, .8), 150, 2.4, "fff0dc", .5, False)
    foco((-1.8, -4.8, 5.2), (0, 2, .8), 420, 34, "ffe0b0", .8, .2)
    foco((1.8, -4.8, 5.2), (0, 2, .8), 420, 34, "ffc8a0", .8, .2)
    area((0, -5.5, 4.4), (0, 0, 1.0), 180, 3.2, "ffe4c8", None, False)
    niebla(.012, "ffc890", ((0, .5, 2.7), (5.6, 8, 5.4)))
    camara(-5.6, 1.45, 1.8, 71)


def taxi(loc, ang=0, s=1, color="f8b810", luces=True):
    """taxi amarillo; con ang=0 mira hacia la cámara (-y)"""
    am, ne, vi, cr = liso(color, .22, barniz=1), liso("121216", .45), liso("1a2430", .06, barniz=1), liso("d8d8dc", .18, 1)
    # carrocería: secciones suavizadas a lo largo
    per = [(-2.3, .34, .62, .8), (-2.24, .3, .74, .86), (-1.9, .28, .84, .9), (-1.1, .27, .92, .92), (-.4, .27, .95, .93), (.9, .27, .96, .93), (1.6, .27, .95, .92), (2.15, .3, .9, .88), (2.3, .36, .76, .82)]
    n = 28

    def loft(sec, mat, exp=4):
        v, f = [], []
        for y, z0, z1, a in sec:
            for k in range(n):
                q = 2 * math.pi * k / n
                c, d = math.cos(q), math.sin(q)
                v.append((a * math.copysign(abs(c) ** (2 / exp), c), y, (z0 + z1) / 2 + (z1 - z0) / 2 * math.copysign(abs(d) ** (2 / exp), d)))
        for j in range(len(sec) - 1):
            for k in range(n):
                f.append((j * n + k, (j + 1) * n + k, (j + 1) * n + (k + 1) % n, j * n + (k + 1) % n))
        f += [tuple(range(n)), tuple(range(len(sec) * n - 1, (len(sec) - 1) * n - 1, -1))]
        me = bpy.data.meshes.new("lo")
        me.from_pydata(v, [], f)
        o = pone(objeto("lo", me, (0, 0, 0), (0, 0, 0)), mat, 0, True)
        md = o.modifiers.new("s", "SUBSURF")
        md.levels = md.render_levels = 1
        return o
    o = [loft(per, am, 5)]
    o.append(loft([(-.95, .86, .94, .78), (-.6, .86, 1.16, .74), (-.25, .86, 1.36, .69), (.2, .86, 1.42, .68), (.9, .86, 1.41, .68), (1.3, .86, 1.3, .7), (1.75, .86, .97, .76)], vi, 5))
    o.append(loft([(-.22, 1.36, 1.41, .66), (.0, 1.37, 1.46, .67), (.9, 1.37, 1.455, .67), (1.18, 1.34, 1.4, .66)], am, 5))
    for sx in (-1, 1):
        for y0, z0, y1, z1 in ((-.9, .94, -.22, 1.39), (1.7, .96, 1.15, 1.37)):
            o.append(caño([(sx * .775, y0, z0), (sx * .665, y1, z1)], .035, am))
        o.append(caja(sx * .72, .42, 1.15, .06, .07, .5, am, .01, (0, -sx * .24, 0)))
        o.append(caja(sx * .935, .35, .72, .02, 2.9, .1, ne, .004))
        for q in range(16):
            for w in range(2):
                if (q + w) % 2:
                    o.append(caja(sx * .945, -1.05 + q * .185, .695 + w * .05, .012, .18, .048, liso("f8f4e8", .4), 0))
        for y in (-1.42, 1.42):
            o.append(cil(sx * .84, y, .33, .33, .2, ne, (0, math.pi / 2, 0), .03, n=40))
            o.append(cil(sx * .945, y, .33, .19, .02, cr, (0, math.pi / 2, 0), .01, n=30))
            o.append(cil(sx * .955, y, .33, .07, .03, am, (0, math.pi / 2, 0), .01, n=20))
        o.append(bola(sx * .98, -.72, .98, .09, am, (.9, .6, .7)))
        # faros y luces traseras
        o.append(caja(sx * .62, -2.27, .64, .36, .1, .17, liso("fff4d0", .2, emite=9 if luces else .6), .04))
        o.append(caja(sx * .82, -2.2, .64, .08, .12, .15, liso("ff9020", .3, emite=2), .02))
        o.append(caja(sx * .7, 2.27, .68, .3, .08, .16, liso("ff2010", .3, emite=5 if luces else .5), .03))
    o.append(caja(0, -2.31, .6, .74, .06, .17, ne, .02))
    for q in range(5):
        o.append(caja(0, -2.345, .54 + q * .03, .72, .02, .008, cr, 0))
    for y in (-2.36, 2.36):
        o.append(caja(0, y, .4, 1.72, .1, .13, cr, .04))
        o.append(caja(0, y * 1.022, .42, .36, .02, .13, liso("f8b810", .5), .006))
    o += [caja(0, .35, 1.56, .62, .2, .19, liso("fff0c8", .3, emite=2.6), .035), caja(0, .35, 1.47, .5, .16, .04, ne, .01)]
    o.append(letrero("TAXI", 0, .245, 1.56, .17, ne, .004))
    return grupo(o, loc, s, (0, 0, ang))


def avenida():
    """avenida de Nueva York al atardecer, con taxis amarillos, vapor y rascacielos"""
    cielo_degrade([(0, "ffb060"), (.1, "ff8a70"), (.3, "a070b8"), (.6, "4a5cb0"), (1, "1c2c70")], .95)
    rnd = random.Random(147)
    m, nt, b = nuevo("asfalto")
    b.inputs["Base Color"].default_value = rgb("2c2c34")
    t = textura(nt, "ShaderNodeTexNoise", .9, Detail=5, Roughness=.6)
    r_ = rampa(nt, t.outputs["Fac"], [(0, "202020"), (.45, "303030"), (.6, "a0a0a0"), (1, "c0c0c0")])
    nt.links.new(r_.outputs["Color"], b.inputs["Roughness"])
    b.inputs["Coat Weight"].default_value = .35
    t2 = textura(nt, "ShaderNodeTexNoise", 70, Detail=3)
    relieve(nt, b, t2.outputs["Fac"], .2, .005)
    caja(0, 30, -.05, 14, 80, .1, m, 0)
    bl, am = liso("e8e4dc", .6), liso("f0b820", .55)
    for q in range(9):
        caja(-2.0 + q * .5, -2.35, .003, .26, 1.5, .008, bl, 0)
    for q in range(14):
        caja(-.05, 1.0 + q * 3.2, .003, .1, 1.8, .008, bl, 0)
    # veredas
    ve = revoque("8a8680", "a8a49c", 3, .3)
    for s in (-1, 1):
        for q in range(16):
            for w in range(2):
                caja(s * (2.75 + w * 1.1), -3 + q * 1.3 + .65, .07, 1.09, 1.29, .16, ve, .012)
        caja(s * 3.2, 48, .07, 2.4, 61, .15, ve, 0)
    # edificios de verdad
    lu = [liso(c, .4, emite=e) for c, e in (("ffc878", 1.5), ("ffe0a8", 1.2), ("ffb060", 1.3), ("c8dcff", .9))]
    loc_ = [liso(c, .4, emite=.62) for c in ("ffc070", "ffd8a0", "ffb050")]
    pro = [liso(c, .5, emite=.12) for c in ("d83a2c", "2a78c0", "38a060", "f0b030", "8a4ab0", "f07a30", "f4ead8")]
    osc = liso("2c3448", .12, barniz=.6)
    ven = []
    for k, g in enumerate(lu + [osc, osc]):
        mk = liso("e8dcc8", .6)
        ven.append(une([caja(0, .0, 0, .74, .1, 1.02, mk, 0), caja(0, -.03, 0, .6, .09, .88, g, 0), caja(0, -.07, 0, .6, .03, .04, mk, 0), caja(0, -.09, -.55, .84, .16, .08, mk, 0), caja(0, -.05, .55, .84, .1, .1, mk, 0)]))
    fa = [(ladr, co) for ladr, co in ((revoque("8a3c2a", "a8503a", 9, .6), "f0e0c8"), (revoque("c8a888", "dcc0a0", 5, .4), "e8d4b8"), (revoque("6a4a3c", "805c4c", 8, .6), "d8c4a8"), (revoque("9a8a80", "b0a298", 5, .4), "f0e8dc"))]
    for s in (-1, 1):
        y = -4.4
        for k in range(9):
            a, h = (3.6, 4.4, 3.9)[k % 3], (12, 17, 9.5, 21, 14, 26, 18, 30, 23)[k if s > 0 else (k * 4 + 2) % 9]
            mt, co = fa[(k + (s > 0) * 2) % 4]
            xf = s * 3.95
            caja(xf + s * 2, y + a / 2, h / 2, 4, a - .03, h, mt, 0)
            cor = liso(co, .6)
            for z, d, e in ((h, .34, .34), (h - .5, .18, .12), (3.35, .24, .2)):
                caja(xf + s * (2 - d), y + a / 2, z, 4, a, e, cor, .02)
            if k < 6:
                for i in range(int(a / .16)):
                    caja(xf - s * .2, y + .08 + i * .16, h - .27, .18, .07, .2, cor, 0)
            ni = int(a / 1.12)
            z = 4.5
            while z < h - 1.1:
                for i in range(ni):
                    copia(ven[rnd.choice((0, 0, 1, 2, 3, 4, 4, 5))], (xf, y + (i + .5) * a / ni, z), 1, (0, 0, -s * math.pi / 2))
                z += 1.62
            # locales con toldo
            caja(xf - s * .03, y + a / 2, 1.65, .1, a * .84, 2.5, loc_[(k + (s > 0)) % 3], 0)
            if k < 7:
                for z_ in (.95, 1.5, 2.05):
                    caja(xf - s * .1, y + a / 2, z_, .1, a * .8, .03, liso("3a2a1c", .6), 0)
                    for i in range(11):
                        caja(xf - s * .1, y + a * (.13 + .074 * i), z_ + .16, .08, a * rnd.uniform(.03, .055), rnd.uniform(.2, .34), pro[rnd.randrange(7)], .01)
            for i in range(5):
                caja(xf - s * .08, y + a * (.08 + .21 * i), 1.65, .06, .07, 2.5, liso("1c2a24", .4), 0)
            caja(xf - s * .08, y + a / 2, .5, .06, a * .84, .2, liso("1c2a24", .4), 0)
            c1 = ("c02830", "1c6a4a", "28489a", "e0702a")[(k * 3 + (s > 0)) % 4]
            for i in range(10):
                caja(xf - s * .5, y + a * (.1 + .089 * i), 2.75, 1.0, a * .088, .04, liso(c1 if i % 2 else "f8f0e0", .7), 0, (0, s * .42, 0))
                caja(xf - s * .95, y + a * (.1 + .089 * i), 2.47, .02, a * .088, .16, liso(c1 if i % 2 else "f8f0e0", .7), 0)
            y += a
        # escalera de incendio
        hi = liso("1c1c22", .5, .5)
        for q in range(5):
            z = 3.9 + q * 1.62
            caja(s * 3.55, 1.7, z, .7, 2.2, .04, hi, 0)
            for zz in (.25, .5, .75):
                caño([(s * 3.95, .6, z + zz), (s * 3.2, .6, z + zz), (s * 3.2, 2.8, z + zz), (s * 3.95, 2.8, z + zz)], .012, hi)
            for i in range(12):
                caja(s * 3.2, .6 + i * .2, z + .38, .015, .015, .76, hi, 0)
            caño([(s * 3.45, .8, z), (s * 3.45, 2.5, z + 1.62)], .02, hi)
            caño([(s * 3.7, .8, z), (s * 3.7, 2.5, z + 1.62)], .02, hi)
    # rascacielos del fondo
    def torre(x, y, h, a, pisos, sem, punta=0, col="3a3a5c"):
        q2 = random.Random(sem)
        mt = liso(col, .5)
        z, w = 0, a
        for p in range(pisos):
            hh = h * (.46, .24, .16, .09, .05)[p] if pisos > 1 else h
            caja(x, y, z + hh / 2, w, w, hh, mt, .02)
            for i in range(int(w / .62)):
                for j in range(int(hh / .95)):
                    if q2.random() < .52:
                        caja(x - w / 2 + .3 + i * .62, y - w / 2 - .02, z + .5 + j * .95, .3, .04, .5, lu[q2.randrange(3)], 0)
            z, w = z + hh, w * .72
        if punta:
            cil(x, y, z + punta / 2, .5, punta, mt, r2=.04, n=16)
            bola(x, y, z + punta, .22, liso("ff3020", .3, emite=20))
    torre(1.9, 62, 34, 6.5, 5, 1, 9, "4a4262")
    torre(-4.6, 70, 40, 6, 4, 2, 6, "3c4468")
    torre(7.6, 74, 46, 7, 3, 3, 0, "443c60")
    torre(-10.4, 66, 33, 6.4, 2, 4, 0, "4a3c5c")
    torre(12.6, 66, 30, 6, 3, 5, 3, "3a4064")
    bola(-1.2, 120, 11.5, 4.6, liso("fff0b8", .8, emite=6))
    # taxis, semáforos, hidrante, buzón, vapor
    taxi((1.18, 1.9, 0), -.04)
    taxi((-1.3, 4.6, 0), math.pi + .02)
    taxi((1.35, 9.4, 0), .02)
    taxi((-1.25, 13.5, 0), math.pi)
    taxi((1.3, 18, 0), 0)
    hi, ver = liso("1e2420", .45, .5), liso("20402c", .45, .4)
    for s, y in ((-1, -.55), (1, .5)):
        cil(s * 2.35, y, 2.5, .055, 5.0, ver, n=20)
        torno([(.15, 0), (.13, .25), (.07, .34)], ver, (s * 2.35, y, .14), n=24)
        caño([(s * 2.35, y, 4.6), (s * 1.9, y, 4.78), (s * .98, y, 4.8)], .04, ver)
        for x, on in ((s * 1.05, 0 if s < 0 else 2),):
            caja(x, y, 4.32, .26, .2, .74, am, .03)
            for q, c in enumerate(("ff2a1a", "ffb020", "30f070")):
                cil(x, y - .11, 4.55 - q * .23, .085, .03, liso(c if q == on else ("3a0c08", "3a2808", "08301a")[q], .3, emite=16 if q == on else 0), (math.pi / 2, 0, 0), n=28)
                caño([(x + .1 * math.cos(w), y - .17, 4.55 - q * .23 + .1 * math.sin(w)) for w in [k * math.pi / 8 for k in range(9)]], .012, hi)
        caja(s * 1.62, y - .02, 4.5, .84, .03, .24, liso("1c6a3c", .5), .01)
        for d in (-.3, .3):
            caño([(s * 1.62 + d, y, 4.6), (s * 1.62 + d, y, 4.8)], .01, hi)
        letrero("BROADWAY" if s < 0 else "MUSIC ST", s * 1.62, y - .04, 4.5, .135, liso("ffffff", .5, emite=.5), .002)
    ro = liso("d02a20", .35, barniz=.6)
    torno([(.15, 0), (.15, .05), (.105, .07), (.1, .46), (.125, .48), (.125, .52), (.09, .56), (.075, .64), (.03, .69), (0, .7)], ro, (-2.36, .75, .14), n=32)
    for d, h in ((-1, .36), (1, .36)):
        cil(-2.36 + d * .13, .75, h + .14, .05, .1, ro, (0, math.pi / 2, 0), .008, n=20)
    cil(-2.36, .62, .5, .062, .1, ro, (math.pi / 2, 0, 0), .008, n=20)
    az = liso("1c48a0", .35, barniz=.5)
    caja(2.42, 1.15, .86, .52, .5, .9, az, .03)
    cil(2.42, 1.15, 1.31, .25, .52, az, (0, math.pi / 2, 0), .02, n=36)
    for sx in (-1, 1):
        for sy in (-1, 1):
            caja(2.42 + sx * .2, 1.15 + sy * .18, .27, .06, .06, .3, az, .01)
    letrero("MAIL", 2.42, .894, .96, .17, liso("f8f8f8", .5), .003)
    # carteles de neón perpendiculares a la calle
    for w_, c, sx, y, z in (("JAZZ", "40d0ff", -1, 5.6, 5.4), ("HOTEL", "ff4a6a", 1, 6.4, 6.0), ("PIZZA", "ffb030", -1, 11.5, 6.6), ("DISCOS", "a070ff", 1, 13.0, 7.2)):
        al = .62 * len(w_) + .3
        caja(sx * 3.42, y, z, .86, .16, al, liso("12121c", .3, .3), .05)
        e = liso(c, .3, emite=5)
        for d in (-.4, .4):
            caja(sx * 3.42 + d, y - .09, z, .03, .03, al - .06, e, 0)
        for d in (-1, 1):
            caja(sx * 3.42, y - .09, z + d * (al / 2 - .03), .8, .03, .03, e, 0)
        for q, ch in enumerate(w_):
            letrero(ch, sx * 3.42, y - .1, z + al / 2 - .46 - q * .62, .58, liso("fff4e8", .3, emite=5), .01)
        punto((sx * 3.1, y - .6, z), 50, c, .3)
    vm = bpy.data.materials.new("vapor")
    vm.use_nodes = True
    nt = vm.node_tree
    nt.nodes.remove(nt.nodes["Principled BSDF"])
    vol = nt.nodes.new("ShaderNodeVolumeScatter")
    vol.inputs["Color"].default_value, vol.inputs["Anisotropy"].default_value = rgb("fff0e0"), .3
    tn = textura(nt, "ShaderNodeTexNoise", 2.3, (1, 1, .55), Detail=6, Roughness=.6, Distortion=.6)
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value, mr.inputs["To Max"].default_value = .5, .75, 1.9
    nt.links.new(tn.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], vol.inputs["Density"])
    nt.links.new(vol.outputs[0], nt.nodes["Material Output"].inputs["Volume"])
    torno([(.12, 0), (.3, .5), (.42, 1.3), (.3, 2.1), (0, 2.5)], vm, (-.72, 1.3, .02), n=24)
    cil(-.72, 1.3, .006, .34, .012, liso("3a3a40", .5, .7), n=40)
    # guitarras, ampli y estuche abierto con monedas
    ampli(1.32, -1.35, 0, .62, .62, "2a2420", "b09a70", -.25)
    guitarra((-1.18, -1.75, .52), "electrica", "e83a30", 1.42, (math.radians(-10), 0, math.radians(17)))
    guitarra((1.02, -1.95, .52), "acustica", "c87a34", 1.32, (math.radians(-12), 0, math.radians(-12)))
    sol((82, 0, 178), 3.0, "ffa860", .02)
    area((0, -5.6, 4.6), (0, 0, 1.0), 300, 3.4, "ffdcc0", None, False)
    area((-2.4, 6, 6), (1, 2, .5), 260, 3, "ffc890", None, False)
    camara(-5.7, 1.5, 1.95, 71)
