def engranaje(x, y, z, r, mat, dientes=18, g=.14, rayos=5, giro=0, eje=None):
    """engranaje con rayos, mirando a cámara"""
    pz = []
    pts, n = [], dientes
    for k in range(n):
        for d, q in ((-.3, .9), (-.17, 1.0), (.17, 1.0), (.3, .9)):
            a = (k + d) * 2 * math.pi / n
            pts.append((r * q * math.cos(a), r * q * math.sin(a)))
    inn = [(r * .74 * math.cos(2 * math.pi * k / 48), r * .74 * math.sin(2 * math.pi * k / 48)) for k in range(48)]
    m = len(pts)
    ex = [(r * .9 * math.cos(math.atan2(b, a)), r * .9 * math.sin(math.atan2(b, a))) for a, b in pts]
    v, f = [], []
    for yy in (-g / 2, g / 2):
        v += [(a, yy, b) for a, b in pts] + [(r * .74 * math.cos(math.atan2(b, a)), yy, r * .74 * math.sin(math.atan2(b, a))) for a, b in pts]
    for i in range(m):
        j = (i + 1) % m
        f += [(i, j, m + j, m + i), (2 * m + i, 3 * m + i, 3 * m + j, 2 * m + j), (i, 2 * m + i, 2 * m + j, j), (m + i, m + j, 3 * m + j, 3 * m + i)]
    me = bpy.data.meshes.new("eng")
    me.from_pydata(v, [], f)
    o = pone(objeto("eng", me, (0, 0, 0), (0, 0, 0)), mat)
    o.modifiers.new("b", "BEVEL").width = .008
    pz.append(o)
    for k in range(rayos):
        a = k * math.pi * 2 / rayos
        pz.append(caja(r * .45 * math.cos(a), 0, r * .45 * math.sin(a), r * .66, g * .6, r * .13, mat, .012, (0, -a, 0)))
    pz += [cil(0, 0, 0, r * .2, g * 1.35, mat, (math.pi / 2, 0, 0), n=32), cil(0, -g * .5, 0, r * .1, g * 1.2, eje or mat, (math.pi / 2, 0, 0), n=24)]
    for k in range(6):
        a = k * math.pi / 3
        pz.append(cil(r * .15 * math.cos(a), -g * .7, r * .15 * math.sin(a), r * .022, .02, eje or mat, (math.pi / 2, 0, 0), n=6))
    return grupo(pz, (x, y, z), 1, (0, giro, 0))


def fabrica():
    """fábrica de chapa de los años 60 al atardecer: ventanales, prensas, engranajes y caños (Birmingham)"""
    rnd = random.Random(158)
    cielo_degrade([(0, "ffd48a"), (.16, "ff9e5a"), (.4, "d8688a"), (1, "4a4a9a")], 1.2)
    bola(-.9, 60, 9.5, 3.0, liso("fff0c0", .8, emite=9))
    AN, FO = 2.75, 5.4
    lad = (("7a3a28", "9a5038"), ("6a3022", "8a4430"), ("8a4632", "a85e44"), ("5c2a20", "7a3c2c"))
    ac, ac2 = liso("5a626a", .35, .9), liso("3a4048", .45, .8)
    ama, neg = liso("f0b020", .45, barniz=.3), liso("16181c", .5)
    # muros de ladrillo
    ladrillos(-AN - .3, AN + .3, FO, 0, 1.35, lad)
    ladrillos(-AN - .3, AN + .3, FO, 5.0, 7.2, lad, semilla=4)
    for x, w in ((-2.7, .5), (-.9, .32), (.9, .32), (2.7, .5)):
        ladrillos(x - w / 2, x + w / 2, FO - .06, 1.35, 5.0, lad, semilla=int(x * 10 + 50))
    caja(0, FO - .1, 1.36, 6, .3, .12, revoque("a09080", "c0b0a0", 6, .4), .02)
    caja(0, FO - .1, 5.02, 6, .3, .2, revoque("a09080", "c0b0a0", 6, .4), .02)
    vi = [liso(c, .12, vidrio=.92) for c in ("ffe8c8", "f8d8b0", "ffe0b8")]
    for c in (-1.78, 0, 1.78):
        A = 1.42 if c else 1.44
        for q in range(6):
            caja(c - A / 2 + q * A / 5, FO + .04, 3.17, .035, .06, 3.6, ac2, .004)
        for q in range(10):
            caja(c, FO + .04, 1.42 + q * .39, A, .06, .035, ac2, .004)
        for i in range(5):
            for j in range(9):
                if rnd.random() < .07:
                    continue
                o = caja(c - A / 2 + (i + .5) * A / 5, FO + .05, 1.615 + j * .39, A / 5 - .03, .01, .36, vi[(i * 3 + j) % 3], 0)
    # chimeneas y techos del barrio
    si = [liso(c, .9) for c in ("7a4a6a", "8a5470", "6a4264")]
    for k in range(18):
        x = -16 + k * 1.95
        h = rnd.uniform(2.4, 4.4)
        caja(x, 24 + (k % 3) * 2, h / 2, 1.9, 3, h, si[k % 3], 0)
        recorte([(-1.05, 0), (1.05, 0), (-1.05, .8)], si[(k + 1) % 3], (x, 22.4 + (k % 3) * 2, h), 1, 3)
    for x, h in ((-6.5, 11), (-2.4, 9.4), (4.6, 12), (8.6, 10)):
        cil(x, 27, h / 2, .55, h, si[0], r2=.38, n=24)
        for q in range(9):
            bola(x + .5 * q + .1 * q * q * .3, 27, h + .5 + .42 * q, .5 + .13 * q, liso("f0a080", 1, emite=.25), (1.1, 1, .8))
    # paredes laterales con columnas de hierro
    for s in (-1, 1):
        caja(s * (AN + .2), 0, 3.6, .3, 12, 7.2, revoque(*lad[0], 3, .5), 0)
        for y in (-.4, 1.9, 4.2):
            for d in (-.09, .09):
                caja(s * (AN - .1), y + d, 3.2, .3, .03, 6.4, ac2, .004)
            caja(s * (AN - .1), y, 3.2, .04, .18, 6.4, ac2, .004)
            for q in range(14):
                for d in (-.09, .09):
                    bola(s * (AN - .1) - s * .1, y + d * 1.25, .3 + q * .45, .018, ac)
    # techo: cabriadas, chapa y puente grúa
    for y in (-2.2, -.4, 1.4, 3.2, 5.0):
        caja(0, y, 5.5, 5.6, .1, .14, ac2, .01)
        for s in (-1, 1):
            a = caja(s * 1.38, y, 6.15, 3.05, .1, .12, ac2, .01, (0, s * .45, 0))
        caja(0, y, 6.1, .1, .1, 1.2, ac2, .01)
        for q in range(-3, 4):
            if q:
                h = 1.28 - abs(q) * .36
                caja(q * .72, y, 5.5 + h / 2, .06, .08, max(.1, h), ac2, .005)
                caja(q * .72 - math.copysign(.36, q), y, 5.55 + h * .55, .05, .07, math.hypot(.72, h + .2), ac2, .005, (0, math.copysign(math.atan2(.72, h + .3), -q), 0))
    chp = liso("5c5a60", .6, .5)
    for s in (-1, 1):
        for q in range(24):
            caja(s * 1.42, -5 + q * .46, 6.3, 3.2, .42, .04, chp, .01, (0, s * .45, 0))
    # caños con válvulas
    co = liso("b06a3c", .28, .95)
    for k, (z, m, r) in enumerate(((4.55, co, .07), (4.33, ac, .05), (4.16, liso("2a6a5a", .4, .3), .04))):
        for s in (-1, 1):
            cil(s * (AN - .42 + k * .05), 0, z, r, 11.6, m, (math.pi / 2, 0, 0), n=20)
            for y in (-1.5, .6, 2.9, 4.9):
                cil(s * (AN - .42 + k * .05), y, z, r * 1.45, .07, m, (math.pi / 2, 0, 0), n=20)
        cil(0, FO - .3 - .05 * k, z + .72, r, 5.2, m, (0, math.pi / 2, 0), n=20)
    for x, y, z in ((-2.18, 2.3, 4.0), (2.16, 1.2, 4.0)):
        cil(x, y, z + .2, .04, .7, co, n=16)
        aro(x, y - .12, z, .13, .02, liso("c8281c", .35, barniz=.5), (math.pi / 2, 0, 0))
        for q in range(3):
            caja(x, y - .12, z, .24, .02, .022, liso("c8281c", .35, barniz=.5), .003, (0, q * math.pi / 3, 0))
    # engranajes grandes
    br, hr = liso("c08a3c", .3, 1), liso("4a5058", .35, .95)
    engranaje(-1.95, 4.35, 1.95, .82, hr, 22, .18, 6, .1, br)
    engranaje(-.98, 4.5, 2.62, .42, br, 12, .16, 4, .16, hr)
    engranaje(-2.5, 4.3, 3.1, .5, br, 14, .16, 5, .3, hr)
    # prensa a la derecha
    ver = liso("2c6a5c", .4, .15, barniz=.4)
    P = (1.78, 3.0)
    pz = [caja(0, 0, .45, 1.35, 1.1, .9, ver, .05), caja(0, .32, 1.7, 1.2, .45, 1.8, ver, .06), caja(0, -.02, 2.75, 1.3, 1.0, .7, ver, .07), caja(0, -.1, .96, 1.0, .8, .12, ac, .02),
          caja(0, -.1, 1.82, .62, .5, .5, ac, .02), cil(0, -.1, 2.22, .16, .5, hr, n=28), caja(0, -.1, 1.52, .72, .6, .12, hr, .015), caja(0, -.3, 1.05, .85, .55, .015, liso("c8d0d8", .18, 1), .002)]
    pz += [cil(d, -.36, 1.4, .035, .8, ac, n=16) for d in (-.42, .42)]
    pz += [bola(d, -.52, 2.75 + e, .03, ac) for d in (-.52, .52) for e in (-.25, .25)]
    pz += [caja(0, -.525, 2.75, .7, .02, .24, liso("e8e0cc", .5), .008), letrero("PRENSA 7", 0, -.55, 2.75, .13, neg, .004)]
    grupo(pz, (P[0], P[1], 0), 1, (0, 0, .22))
    engranaje(P[0] + .5, P[1] - .55, 3.75, .55, hr, 26, .12, 5, .2, br)
    # cinta con planchas de chapa
    rod = liso("8a929a", .3, .95)
    caja(-1.55, 1.7, .56, .95, 4.4, .06, neg, .01)
    for s in (-1, 1):
        caja(-1.55 + s * .5, 1.7, .55, .06, 4.4, .16, ama, .012)
        for y in (-.2, 1.2, 2.6, 3.7):
            caja(-1.55 + s * .5, y, .25, .07, .09, .5, ac2, .01)
    for q in range(20):
        cil(-1.55, -.42 + q * .225, .56, .045, .96, rod, (0, math.pi / 2, 0), n=16)
    chapa = liso("b8c4d0", .16, 1)
    for k, y in enumerate((-.05, .9, 1.85, 2.8)):
        caja(-1.55, y, .625, .72, .56, .014, chapa, .003, (0, 0, rnd.uniform(-.08, .08)))
        for d in (-.22, 0, .22):
            cil(-1.55 + d, y, .634, .05, .012, neg, n=20, bisel=0)
    for q in range(9):
        caja(1.82, .55, .06 + q * .026, .95, .7, .02, chapa, .003, (0, 0, rnd.uniform(-.09, .09)))
    # piso de cemento con líneas amarillas
    caja(0, 0, -.05, 14, 24, .1, revoque("6a625c", "938a80", 1.1, .3, .38), 0)
    for s in (-1, 1):
        caja(s * .95, 0, .003, .09, 22, .006, revoque("c89a20", "f0c040", 7, .3, .6), 0)
    for k in range(9):
        caja(rnd.uniform(-2, 2), -4.4 + k * 1.1, .001, rnd.uniform(.2, .6), .006, .004, neg, 0, (0, 0, rnd.uniform(0, 3)))
    # lámparas de campana
    for x, y, z in ((-1.1, -.2, 3.7), (1.1, 1.5, 3.8), (-1.0, 3.2, 3.9)):
        lampara(x, y, z, 5.5, 55, "2c5a50", "ffca8a")
    # tambores, caja de herramientas, reloj y cartel
    az = [liso(c, .4, .3, barniz=.3) for c in ("2a5a9a", "b8322a", "2a5a9a")]
    for k, (x, y, z) in enumerate(((2.25, 1.55, 0), (1.72, 1.85, 0), (2.02, 1.68, .82))):
        torno([(0, 0), (.27, 0), (.28, .02), (.27, .04), (.27, .26), (.285, .28), (.27, .3), (.27, .52), (.285, .54), (.27, .56), (.27, .77), (.28, .8), (.25, .8), (.25, .78), (0, .78)], az[k], (x, y, z), n=40)
    rj = [caja(0, 0, .12, .52, .26, .24, liso("c03024", .35, .2, barniz=.5), .02), caja(0, 0, .255, .53, .27, .03, liso("8a2018", .4, .3), .008), caño([(-.12, 0, .27), (-.12, 0, .36), (.12, 0, .36), (.12, 0, .27)], .012, ac)]
    grupo(rj, (-1.58, -1.18, 0), 1, (0, 0, .3))
    for k, (x, y, g) in enumerate(((-1.05, -1.4, .6), (-.92, -1.12, 1.2))):
        grupo([cil(0, 0, .02, .014, .3, ac, (0, math.pi / 2, 0), n=12), aro(.17, 0, .02, .032, .012, ac), aro(-.17, 0, .02, .026, .01, ac)], (x, y, 0), 1, (0, 0, g))
    cil(0, FO - .16, 5.75, .38, .06, liso("f4ecd8", .5), (math.pi / 2, 0, 0), n=48)
    aro(0, FO - .2, 5.75, .38, .035, ac2, (math.pi / 2, 0, 0))
    for q in range(12):
        a = q * math.pi / 6
        caja(.31 * math.sin(a), FO - .2, 5.75 + .31 * math.cos(a), .02, .01, .06, neg, 0, (0, a, 0))
    caja(.09, FO - .21, 5.8, .2, .012, .03, neg, 0, (0, -.5, 0))
    caja(-.02, FO - .21, 5.62, .022, .012, .28, neg, 0, (0, .15, 0))
    # vapor
    va = liso("fff0e0", 1, emite=.1)
    for k in range(14):
        bola(2.16 - .02 * k + .05 * math.sin(k), 1.1 - .03 * k, 3.7 - .06 * k + .02 * k * k * .2, .05 + .014 * k, va)
    ampli(-1.62, -.36, 0, .78, .74, "1c1c20", "5a5048", .22)
    guitarra((1.22, -1.68, .53), "electrica", "8a1c24", 1.42, (math.radians(-11), 0, math.radians(-15)))
    cajon((1.75, -.95, 0), .5, .45, .42, (0, 0, .2))
    area((0, FO + .6, 3.2), (0, -1, .6), 620, 3.4, "ffa860", 3.4, False)
    sol((-66, 0, -12), 4.6, "ffb46a", .015)
    area((0, -5.6, 4.2), (0, .6, 1.2), 220, 3.4, "ffe6d4", None, False)
    niebla(.012, "ffd0a0", ((0, 1, 3), (5.4, 9, 6)))
    camara(-5.6, 1.45, 1.95, 71)


def lagos():
    """Lagos, Nigeria, al amanecer: puente atirantado, rascacielos, botes de colores, palmeras y tambores"""
    rnd = random.Random(160)
    cielo_degrade([(0, "ffe0a0"), (.08, "ffb878"), (.22, "f4808a"), (.45, "7a70c8"), (1, "24408e")], 1.15)
    bola(-3.4, 150, 13.5, 6.4, liso("ffe9a8", .8, emite=9))
    for x, z, s, k in ((-26, 40, 5, 3), (24, 34, 4.4, 5), (6, 56, 4.8, 8), (-9, 66, 4, 11)):
        nube3d(x, 130, z, s, k, "ffc0a8")
    agua(-90, 90, 1.6, 170, -.62, "3a5a94", .3, .8, .05)
    # edificios
    ed = [liso(c, .35, .15) for c in ("5a5a9a", "6a62a4", "4e5290", "7a6aa8", "8a72a8")]
    lu = [liso(c, .5, emite=e) for c, e in (("ffd080", 3.4), ("ffe8b8", 2.6), ("8ae0ff", 2.2))]
    base = [caja(0, -90, 0, .34, .05, .3, m, 0) for m in lu]
    x = -46
    while x < 50:
        a, h, y = rnd.uniform(3.2, 6.4), rnd.uniform(6, 15), rnd.uniform(88, 112)
        if 6 < x < 30:
            h *= 1.5
        m = rnd.choice(ed)
        caja(x + a / 2, y, h / 2 - .7, a, 5, h, m, .05)
        if rnd.random() < .5:
            caja(x + a / 2, y, h + .3, a * .6, 3, 2, m, .05)
            cil(x + a / 2, y, h + 2.4, .1, 3.4, ed[2], n=8, bisel=0)
            bola(x + a / 2, y, h + 4.2, .22, liso("ff4030", .5, emite=12))
        for i in range(int(a / .8)):
            for j in range(int(h / 1.0)):
                if rnd.random() < .42:
                    copia(base[0 if rnd.random() < .7 else rnd.randrange(3)], (x + .5 + i * .8, y - 2.55, .3 + j * 1.0), (1.15, 1, 1.5))
        x += a + rnd.uniform(.2, 1.8)
    # puente atirantado
    bl, cab_ = liso("f4ecf4", .4, barniz=.2), liso("fff4ea", .4, emite=.35)
    PY, PZ = 46, 3.4
    caja(0, PY, PZ, 120, 2.6, .5, bl, .05)
    caja(0, PY - 1.35, PZ + .42, 120, .08, .34, bl, .01)
    for k in range(60):
        bola(-59 + k * 2, PY - 1.4, PZ + .9, .13, lu[0])
    for k in range(13):
        caja(-54 + k * 9, PY, 1.0, .9, 2.0, 5, bl, .05)
    T = (4.4, 17.5)
    for s in (-1, 1):
        tubo([(T[0] + s * 2.1, PY, -.8), (T[0] + s * 1.9, PY, PZ + 1), (T[0] + s * .28, PY, T[1] - 3), (T[0] + s * .2, PY, T[1])], [.55, .5, .36, .26], bl, n=16)
    caja(T[0], PY, PZ + 1.6, 3.6, .5, .5, bl, .05)
    bola(T[0], PY, T[1] + .5, .3, liso("ff4030", .5, emite=16))
    for s in (-1, 1):
        for k in range(15):
            caño([(T[0] + s * .2, PY - .3, T[1] - .3 - .5 * k), (T[0] + s * (27 - 1.65 * k), PY - .9, PZ + .3)], .045, cab_)
    # autos con luces
    for k in range(16):
        x = -40 + k * 5.3 + rnd.uniform(-1, 1)
        caja(x, PY - .7, PZ + .5, .9, .4, .32, liso(rnd.choice(("e83c3c", "f0c040", "3c8ae0", "f0f0f0")), .3, barniz=.6), .06)
    # reflejo del sol en el agua
    br = liso("ffd89a", .4, emite=2.2)
    for k in range(230):
        y = 6 + 120 * rnd.random() ** 1.5
        x = -.022 * y + rnd.gauss(0, .25 + y * .022)
        cil(x, y, -.555, 1, .004, br, n=12, bisel=0).scale = (rnd.uniform(.05, .13) * (1 + y * .045), .03 + y * .0016, 1)
    # muelle de madera
    m1 = madera("4a2c1a", "9a6a40", "x", .7, .1)
    m2 = madera("4a2c1a", "9a6a40", "z", .75, .1)
    y, k = -6.2, 0
    while y < 2.9:
        caja(rnd.uniform(-.012, .012), y, -.03 + rnd.uniform(-.006, .006), 5.6, .235, .06, m1, .01)
        y += .247
    for s in (-1, 1):
        for yy in (-1.2, .8, 2.8):
            cil(s * 2.05, yy, .1, .1, 2.0, m2, n=20)
            cil(s * 2.05, yy, 1.12, .115, .06, liso("e8e0d0", .6), n=20)
        for z in (.55, .98):
            p = []
            for a, b in ((-3.4, -1.2), (-1.2, .8), (.8, 2.8)):
                p += [(s * 2.05, a + (b - a) * q / 12, z - .1 * math.sin(math.pi * q / 12)) for q in range(13)]
            caño(p, .022, tela("d8c090", "a88a5c", 90))
    # canoas pintadas
    def canoa(x, y, L, c1, c2, c3, g):
        m_, n_, o_ = (liso(c, .4, barniz=.4) for c in (c1, c2, c3))
        nu, nv = 40, 12
        v, f = [], []
        for i in range(nu + 1):
            u = i / nu * 2 - 1
            w = .42 * (1 - abs(u) ** 2.6) + .02
            fo, bo = -.22 + .3 * abs(u) ** 3, .22 + .55 * abs(u) ** 3.4
            for j in range(nv + 1):
                a = math.pi * j / nv
                v.append((u * L / 2, -w * math.cos(a), bo - (bo - fo) * math.sin(a)))
        for i in range(nu):
            for j in range(nv):
                f.append((i * (nv + 1) + j, i * (nv + 1) + j + 1, (i + 1) * (nv + 1) + j + 1, (i + 1) * (nv + 1) + j))
        me = bpy.data.meshes.new("can")
        me.from_pydata(v, [], f)
        for q in (m_, n_, o_):
            me.materials.append(q)
        for q, p in enumerate(me.polygons):
            j, i = q % nv, q // nv
            j = min(j, nv - 1 - j)
            p.material_index = 1 if j == 1 else 2 if j == 0 and (i // 2) % 2 else 0
        o = objeto("can", me, (0, 0, 0), (0, 0, 0))
        o.modifiers.new("s", "SOLIDIFY").thickness = .04
        for p in o.data.polygons:
            p.use_smooth = True
        pz = [o] + [caja(d * L, 0, .13, .16, .74, .03, m2, .006) for d in (-.22, 0, .22)]
        pz.append(cil(.1, .1, .3, .025, L * .7, m2, (0, math.pi / 2 - .08, .1), n=12))
        grupo(pz, (x, y, -.46), 1, (0, 0, g))
    canoa(-3.6, 5.4, 4.6, "e8b02a", "e8443c", "f4f0e4", .3)
    canoa(3.1, 7.4, 4.8, "2a8ab8", "f4f0e4", "f0b030", -.35)
    canoa(-1.0, 12.5, 4.6, "d8402c", "f0c040", "2a5a9a", .15)
    canoa(6.4, 15, 4.8, "3a9a5a", "f4f0e4", "e8443c", -.2)
    canoa(-8.4, 17, 4.8, "8a3a9a", "f0c040", "f4f0e4", .25)
    # palmeras y barriles
    palmera(-2.75, 2.2, 5.0, .75, 3, -.4)
    palmera(3.0, 3.0, 5.6, -.8, 6, -.4)
    palmera(-5.4, 6.8, 5.4, .8, 9, -.6)
    # farolitos de papel
    bombitas((-2.4, 1.6, 4.0), (2.5, 1.6, 4.15), .55, 13, "ffc070", 26, 5)
    # tambores: parlante (talking drum), djembé, shekere y guitarra
    cu = tela("ecdcb8", "d4b888", 30)
    mo, cr = madera("4a2010", "a05a30", "z", .4, .4), tela("f0e4c8", "d0b888", 80)
    pz = [torno([(.15, -.24), (.16, -.22), (.13, -.16), (.075, -.05), (.07, 0), (.075, .05), (.13, .16), (.16, .22), (.15, .24)], mo, n=44)]
    for s in (-1, 1):
        pz += [cil(0, 0, s * .238, .152, .012, cu, n=44), aro(0, 0, s * .22, .17, .014, cr)]
    for q in range(30):
        a = q * math.pi / 15
        b = a + .22
        pz.append(caño([(.172 * math.cos(a), .172 * math.sin(a), -.22), (.115 * math.cos((a + b) / 2), .115 * math.sin((a + b) / 2), 0), (.172 * math.cos(b), .172 * math.sin(b), .22)], .0065, cr))
    pz.append(aro(0, 0, 0, .122, .012, liso("c8322a", .6)))
    grupo(pz, (-1.42, -1.12, .28), 1.35, (math.radians(78), 0, math.radians(35)))
    for x, y, e, c in ((-1.8, -.4, 1.0, "2a7a4a"), (-1.28, -.18, .8, "c84a2a")):
        pz = [torno([(.14, 0), (.15, .02), (.1, .2), (.085, .3), (.12, .42), (.19, .56), (.2, .66), (.19, .68)], mo, n=44), cil(0, 0, .675, .195, .012, cu, n=44), aro(0, 0, .6, .205, .012, liso(c, .5)), aro(0, 0, .44, .14, .012, liso(c, .5))]
        for q in range(16):
            a = q * math.pi / 8
            for d in (-1, 1):
                pz.append(caño([(.205 * math.cos(a), .205 * math.sin(a), .6), (.142 * math.cos(a + d * .2), .142 * math.sin(a + d * .2), .44)], .005, cr))
        for q in range(12):
            a = q * math.pi / 6
            pz.append(recorte([(-.03, 0), (0, -.06), (.03, 0)], liso(("f0b030", "e8e0d0", c)[q % 3], .5), (.106 * math.cos(a), .106 * math.sin(a) - .01, .2), 1, .004, (0, 0, a + math.pi / 2)))
        grupo(pz, (x, y, 0), e)
    te = [tela(a, None, 50) for a in ("e8a82a", "2a6a4a", "c83a2a", "2a4a9a")]
    for q in range(9):
        caja(1.72, -.86 + (q % 3) * .012, .04 + q * .055, .56, .42, .05, te[(q * 3) % 4], .02, (0, 0, .04 * (q % 3 - 1)))
    guitarra((1.2, -1.7, .54), "acustica", "a0602a", 1.42, (math.radians(-12), 0, math.radians(-17)))
    farol((-.92, -1.35, 0), 1.0, 20, "ffb458")
    # gaviotas
    ga = liso("fff4ea", .7)
    for k, (x, y, z, s) in enumerate(((-3, 22, 11, .8), (-1.4, 26, 13, .7), (2.0, 24, 14.5, .7), (5, 30, 12, .8), (.6, 20, 9.4, .55))):
        caño([(x + s * u, y, z + s * (.34 * abs(u) ** .8 - .3 * u * u)) for u in [w / 8 - 1 for w in range(17)]], .035 * s, ga)
    sol((-78, 0, 6), 3.2, "ffb070", .03)
    area((0, -5.6, 4.6), (0, .8, 1.4), 330, 3.6, "ffdcd0", None, False)
    camara(-5.6, 1.45, 1.95, 71)


def juke_joint():
    """salón de blues de madera en Arkansas, 1949: escenario, micrófono, ampli, bombitas y estufa de tambor"""
    rnd = random.Random(161)
    cielo("1a2448", .35)
    AN, FO, AL = 2.65, 4.6, 4.2
    mt = madera("3a2012", "8a5630", "z", .75, .05)
    mh = madera("3a2012", "7a4a2a", "x", .75, .05)
    osc = madera("22120a", "4e2c18", "y", .7, .05)
    pared_tablas(mt, -AN - .2, AN + .2, FO, 0, 6.4, .21)
    for s in (-1, 1):
        for k in range(50):
            caja(s * (AN + .03), -5.8 + k * .212, 2.4, .05, .204, 4.8, mt, .008)
        for y in (-1.3, 1.2, 3.7):
            caja(s * (AN - .1), y, 2.1, .18, .2, AL + .2, osc, .02)
            caja(s * (AN - .5), y, AL - .32, 1.05, .12, .14, osc, .015, (0, s * .78, 0))
    for y in (-3.8, -1.3, 1.2, 3.7):
        caja(0, y, AL, 5.6, .22, .26, osc, .025)
        for s in (-1, 1):
            caja(s * 1.35, y, AL + .98, 3.3, .16, .2, osc, .02, (0, s * .62, 0))
        caja(0, y, AL + .95, .18, .18, 1.9, osc, .02)
    for s in (-1, 1):
        for k in range(22):
            caja(s * 1.45, -5.6 + k * .49, AL + 1.08, 3.7, .47, .04, mh, .006, (0, s * .62, 0))
    piso_tablas(madera("4a2814", "9a6236", "y", .42, .25), -3, 3, -6, 4.8, .2)
    tb = madera("5a3018", "a86c3c", "y", .5, .2)
    # escenario
    caja(0, 3.3, .17, 4.5, 2.7, .34, mh, .02)
    for k in range(23):
        caja(-2.2 + k * .2, 3.3, .355, .194, 2.72, .03, tb, .004)
    for k in range(22):
        caja(-2.15 + k * .205, 1.94, .17, .195, .03, .32, mt, .005)
    # telón
    ro = tela("7a1420", "8e1c2a", 90)
    n = 150
    v = [(-1.55 + 3.1 * i / n, 4.42 + .07 * math.sin(i * .62) + .02 * math.sin(i * 1.7), .4 + 2.75 * j / 6) for j in range(7) for i in range(n + 1)]
    me = bpy.data.meshes.new("te")
    me.from_pydata(v, [], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(6) for i in range(n)])
    pone(objeto("te", me, (0, 0, 0), (0, 0, 0)), ro, 0, True)
    cil(0, 4.4, 3.18, .035, 3.4, liso("c89a4a", .3, 1), (0, math.pi / 2, 0), n=16)
    # letrero BLUES con bombitas
    caja(0, 4.28, 3.62, 1.95, .1, .62, liso("1c3a5a", .5, barniz=.2), .03)
    letrero("BLUES", 0, 4.2, 3.61, .5, liso("ffe0a0", .4, emite=3.2), .02)
    lz = liso("ffcf80", .3, emite=22)
    for q in range(36):
        u = q / 36 * 4
        x, z = (-.92 + 1.84 * u, .27) if u < 1 else (.92, .27 - .54 * (u - 1)) if u < 2 else (.92 - 1.84 * (u - 2), -.27) if u < 3 else (-.92, -.27 + .54 * (u - 3))
        bola(x, 4.2, 3.62 + z, .02, lz)
    punto((0, 3.8, 3.5), 26, "ffcf80", .2)
    # micrófono, ampli, batería y contrabajo
    cr = liso("d8d8dc", .15, 1)
    cil(-.1, 2.45, .385, .17, .03, liso("1c1c20", .5, .4), n=36)
    cil(-.1, 2.45, 1.12, .014, 1.46, cr, n=14)
    mi = [torno([(.02, -.09), (.055, -.07), (.065, 0), (.06, .06), (.03, .09), (0, .095)], cr, n=32)] + [caja(d, -.055, .0, .008, .03, .13, liso("2a2a30", .5), .002) for d in (-.036, -.018, 0, .018, .036)]
    grupo(mi, (-.1, 2.42, 1.93), 1.25, (-.25, 0, .12))
    ampli(-1.28, 3.3, .37, .95, .8, "8a5a34", "d8c49a", .2)
    guitarra((-1.62, 2.75, .9), "electrica", "c87a28", 1.25, (math.radians(-13), 0, .32))
    bl, ro2 = liso("f4ecd8", .35, barniz=.4), liso("a01c28", .2, .2, barniz=.8)
    B = (1.02, 3.5, .37)
    for x, y, z, r, g, ax in ((0, 0, .36, .36, .4, 1), (-.33, -.1, .78, .17, .2, 0), (.2, -.06, .82, .18, .22, 0), (.62, -.3, .48, .22, .36, 0), (-.62, -.34, .56, .19, .13, 0)):
        rt = (math.pi / 2, 0, 0) if ax else (.25, 0, 0)
        pz = [cil(0, 0, 0, r, g, ro2, n=44), cil(0, 0, g / 2, r * .97, .012, bl, n=44), cil(0, 0, -g / 2, r * .97, .012, bl, n=44)] + [aro(0, 0, s * (g / 2), r, .014, cr) for s in (-1, 1)]
        grupo(pz, (B[0] + x, B[1] + y, B[2] + z), 1, rt)
    lat = liso("e8b84a", .22, 1)
    for x, y, z, r, inc in ((-.8, .1, 1.18, .26, .2), (.72, .12, 1.25, .28, -.22)):
        cil(B[0] + x, B[1] + y, B[2] + z / 2, .01, z, cr, n=10)
        torno([(0, .035), (.05, .03), (.06, .012), (r, 0), (r, .003), (.06, .016), (0, .04)], lat, (B[0] + x, B[1] + y, B[2] + z), (.2, inc, 0), 44)
    letrero("LOS REYES", B[0], B[1] - .22, B[2] + .36, .1, liso("2a1a12", .5), .003)
    # afiches
    for s, y, z, c1, c2, t in ((-1, 2.4, 2.35, "d8402c", "f8e8c0", "BLUES"), (-1, .35, 2.2, "1c4a7a", "f8d870", "HOY"), (1, 2.3, 2.3, "e8a82a", "2a1a12", "BAILE"), (1, .3, 2.25, "2a6a4a", "f8e8c0", "SÁBADO")):
        pz = [caja(0, 0, 0, .74, .012, 1.02, revoque("e8d8b0", "f8ecd0", 8, .1), .002), caja(0, -.01, -.02, .66, .008, .84, liso(c1, .6), 0), letrero(t, 0, -.02, .3, .2 if len(t) < 6 else .15, liso(c2, .6), .003)]
        gu = silueta([(px * .75, pz_ * .75 - .13) for px, pz_ in espejo(AC)], .004, liso(c2, .6), .001)
        gu.location.y = -.02
        pz += [gu, cil(0, -.028, -.07, .04, .004, liso(c1, .6), (math.pi / 2, 0, 0), n=24), caja(0, -.02, .16, .035, .006, .2, liso(c2, .6), 0)]
        grupo(pz, (s * (AN - .01), y, z), 1, (0, rnd.uniform(-.03, .03), -s * math.pi / 2))
    # estufa hecha con un tambor, con fuego
    E_ = (-1.72, .62)
    hi = liso("3a3230", .55, .75)
    torno([(0, 0), (.3, 0), (.31, .02), (.3, .05), (.3, .3), (.315, .32), (.3, .34), (.3, .6), (.315, .62), (.3, .64), (.3, .86), (.31, .88), (.27, .88), (.27, .5), (0, .5)], hi, (*E_, 0), n=44)
    for k in range(9):
        a = k * 2.4
        llama(E_[0] + .14 * math.cos(a), E_[1] + .14 * math.sin(a), .72, .42 + .1 * (k % 3), .075, k + 4)
    for q in range(10):
        a = -math.pi / 2 + (q - 4.5) * .22
        cil(E_[0] + .302 * math.cos(a), E_[1] + .302 * math.sin(a), .2 if q % 2 else .44, .028, .012, liso("ff7a20", .5, emite=14), (math.pi / 2, 0, a + math.pi / 2), n=16)
    punto((E_[0], E_[1] - .1, 1.2), 90, "ff8a3a", .14)
    punto((E_[0] + .1, E_[1] - .5, .35), 14, "ff7a2a", .1)
    # mesas con botellas y sillas
    for x, y in ((1.75, .55),):
        cil(x, y, .74, .42, .04, mh, n=44)
        cil(x, y, .38, .04, .72, osc, n=16)
        cil(x, y, .02, .24, .04, osc, n=32)
        for dx, dy, c in ((-.12, .08, "4a2a10"), (.1, .14, "1c4a2a")):
            torno([(0, 0), (.036, 0), (.038, .02), (.038, .15), (.016, .2), (.014, .27), (.017, .275), (0, .275)], liso(c, .06, vidrio=.7), (x + dx, y + dy, .76), n=26)
        for dx, dy in ((-.02, -.14), (.18, -.04)):
            torno([(0, 0), (.03, 0), (.036, .1), (.032, .1), (.027, .012), (0, .012)], liso("f4e8d8", .04, vidrio=.9), (x + dx, y + dy, .76), n=24)
        bola(x - .22, y - .1, .81, .035, liso("ffb648", .4, emite=20))
        punto((x - .22, y - .25, .95), 9, "ffb060", .06)
    silla((1.32, .95, 0), 2.6, 1.05)
    silla((-1.05, 1.3, 0), -.5, 1.05)
    # ventana con noche y luna
    # bombitas
    bombitas((-2.6, 1.1, 3.75), (2.6, 1.1, 3.85), .55, 15, "ffc070", 30, 7)
    bombitas((-2.6, -1.2, 3.8), (2.6, -1.2, 3.7), .5, 13, "ffc070", 30, 7)
    bombitas((-2.5, 3.4, 3.3), (2.5, 3.4, 3.95), .4, 13, "ffc070", 30, 5)
    # adelante: guitarra, estuche, barril
    barril(1.86, -.62, 1.15)
    farol((1.86, -.62, .83), .95, 20, "ffb458")
    guitarra((1.2, -1.75, .53), "acustica", "a0602a", 1.42, (math.radians(-11), 0, math.radians(-17)))
    cajon((-1.75, -.72, 0), .62, .5, .5, (0, 0, .2))
    pz = [caja(0, 0, 0, .34, .34, .006, liso("1a1a1e", .4), .001), cil(0, 0, .006, .15, .006, liso("0c0c10", .25, barniz=.6), n=48), cil(0, 0, .012, .05, .004, liso("d8402c", .5), n=32)]
    for k, (x, y, z, r) in enumerate(((-1.74, -.92, .69, (math.radians(76), 0, .2)), (-1.3, -1.25, .17, (math.radians(70), 0, -.15)))):
        caja(x, y, z, .36, .012, .36, liso(("c84a2a", "2a5a8a")[k], .6), .002, (math.radians(-14), 0, r[2]))
        o = [cil(0, 0, 0, .165, .008, liso("0c0c10", .22, barniz=.7), (math.pi / 2, 0, 0), n=56), cil(0, -.006, 0, .055, .006, liso(("f0c040", "d8402c")[k], .5), (math.pi / 2, 0, 0), n=36)] + [aro(0, -.006, 0, r_, .0012, liso("2a2a30", .3), (math.pi / 2, 0, 0)) for r_ in (.08, .1, .12, .14)]
        grupo(o, (x + .1, y - .03, z + .06), 1, (math.radians(-14), 0, r[2]))
    foco((-1.4, -1.0, 4.3), (-.1, 3.0, .8), 700, 36, "ffb070", .6, .12)
    foco((1.5, -1.0, 4.3), (.8, 3.4, .8), 620, 38, "ff9a80", .6, .12)
    area((0, -5.3, 3.7), (0, .8, 1.1), 170, 3.0, "ffe0c4", None, False)
    niebla(.012, "ffd8b0", ((0, 0, 2.4), (5.2, 9, 4.8)))
    camara(-5.6, 1.45, 1.85, 71)
