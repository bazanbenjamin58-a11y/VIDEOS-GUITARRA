def templo():
    """templo de Salomón: las dos columnas de bronce, puertas de oro abiertas, arpas y trompetas (1 Reyes 7, 2 Crónicas 5)"""
    rnd = random.Random(153)
    cielo_degrade([(0, "fff0cc"), (.12, "ffe0b4"), (.34, "9cccf2"), (1, "2a72c8")], 1.0)
    for x, z, s, k in ((-17, 36, 5, 3), (13, 46, 5.4, 5), (22, 30, 4, 8)):
        nube3d(x, 96, z, s, k, "fff6ea")
    pi = [revoque(a, b, 3, .3) for a, b in (("d8c098", "f0dfbe"), ("ccb288", "e6d2ae"), ("e2ceaa", "f8ead0"), ("c4aa80", "dcc69e"))]
    jun = revoque("a08a68", "b8a27c", 5, .3)
    oro, br = liso("f0b43c", .2, 1), liso("c07a34", .24, 1)
    oro2, ced = liso("ffcc60", .3, .9), madera("5a2a12", "a05a2c", "z", .4, .4)
    luz = liso("ffbe5c", .5, emite=.9)
    mo = [caja(0, -90, 0, .82, .3, .4, m, .018) for m in pi]
    ml = [caja(0, -90, 0, .3, .82, .4, m, .018) for m in pi]

    def muro(eje, fijo, a0, a1, z0, z1, hueco=None):
        z, f = z0, 0
        while z < z1 - .02:
            x = a0 - (.42 if f % 2 else 0)
            while x < a1:
                c = x + .415
                if a0 - .25 < c < a1 + .25 and not (hueco and hueco(c, z + .2)):
                    d = rnd.uniform(-.008, .008)
                    copia(rnd.choice(mo if eje == "x" else ml), (c, fijo + d, z + .2) if eje == "x" else (fijo + d, c, z + .2))
                x += .83
            z += .41
            f += 1
    # patio de losas y escalinata
    for j in range(17):
        for i in range(-6, 7):
            y = -5.6 + j * .62
            if y < 2.4:
                caja(i * .9 + (.45 if j % 2 else 0), y, -.05 + rnd.uniform(-.004, .004), .885, .605, .1, rnd.choice(pi), .012)
    caja(0, 20, -.12, 60, 60, .1, revoque("c8a878", "e0c698", 1, .3), 0)
    N, ESC = 8, 2.3
    for k in range(N):
        a = 5.4 - .1 * k
        for q in range(5):
            caja(-a / 2 + (q + .5) * a / 5, ESC + .28 * k + .5, .08 + .16 * k, a / 5 - .008, 1.0, .16, pi[(q + k) % 4], .014)
    Z, Y0 = .16 * N, ESC + .28 * N
    caja(0, Y0 + 2.4, Z - .06, 5.2, 4.8, .12, pi[2], .02)
    # columnas Jaquín y Boaz
    gra = liso("b8501c", .3, .7)
    for s in (-1, 1):
        x, y = s * 1.72, Y0 + .55
        caja(x, y, Z + .09, .92, .92, .18, br, .03)
        torno([(.42, .18), (.44, .24), (.36, .3), (.39, .36), (.32, .42), (.315, 2.2), (.29, 3.65), (.32, 3.7), (.31, 3.76)], br, (x, y, Z), n=64)
        for k in range(20):
            a = k * math.pi / 10
            cil(x + .312 * math.cos(a), y + .312 * math.sin(a), Z + 2.02, .022, 3.1, oro, n=10, bisel=0)
        torno([(.3, 3.76), (.46, 3.9), (.53, 4.08), (.5, 4.26), (.38, 4.36), (.4, 4.42), (.5, 4.6), (.62, 4.78), (.6, 4.8), (.4, 4.7)], br, (x, y, Z), n=64)
        for k in range(12):
            a = k * math.pi / 6
            o = bola(x + .53 * math.cos(a), y + .53 * math.sin(a), Z + 4.68, .13, oro, (.5, 1, 1.3))
            o.rotation_euler = (0, .5, a)
        for z_, r, n in ((3.86, .47, 22), (4.32, .47, 22)):
            for k in range(n):
                a = k * 2 * math.pi / n
                bola(x + r * math.cos(a), y + r * math.sin(a), Z + z_, .045, gra)
                bola(x + r * math.cos(a), y + r * math.sin(a), Z + z_ + .045, .014, oro)
        for q in range(16):
            a = q * math.pi / 8
            for d in (-1, 1):
                caño([(x + (.505 + .02 * math.sin(math.pi * u)) * math.cos(a + d * u * .8), y + (.505 + .02 * math.sin(math.pi * u)) * math.sin(a + d * u * .8), Z + 3.93 + .32 * u) for u in [w / 6 for w in range(7)]], .009, oro)
    # frente: muro, puerta y paneles de oro
    F, HP = Y0 + 2.3, 3.5
    muro("x", F, -2.75, 2.75, Z, Z + 6.4, lambda x, z: abs(x) < 1.12 and z < Z + HP + .35)
    caja(0, F + .3, Z + 5.2, 5.4, .3, 2.5, jun, 0)
    for s in (-1, 1):
        caja(s * 2.0, F + .3, Z + 3.2, 1.6, .3, 6.4, jun, 0)
        muro("y", s * 2.7, F, F + 9, Z, Z + 6.4)
    ma = oro2
    for s in (-1, 1):
        caja(s * .98, F - .18, Z + HP / 2 + .1, .3, .2, HP + .2, ma, .025)
        caja(s * .98, F - .3, Z + HP / 2 + .1, .1, .06, HP + .1, oro, .012)
        caja(s * 1.3, F - .1, Z + HP / 2 + .3, .4, .3, HP + .6, pi[2], .03)
        for q in range(4):
            caja(s * 1.3, F - .27, Z + .55 + q * .95, .26, .05, .8, oro, .015)
            bola(s * 1.3, F - .3, Z + .55 + q * .95, .07, gra, (1, .6, 1))
    caja(0, F - .18, Z + HP + .32, 2.5, .24, .34, ma, .025)
    caja(0, F - .2, Z + HP + .56, 2.8, .34, .1, oro, .02)
    for k in range(11):
        bola(-1.1 + k * .22, F - .32, Z + HP + .32, .05, gra)
    # interior dorado
    caja(0, F + 6.5, Z + 2, 3.2, .1, 4.6, luz, 0)
    for s in (-1, 1):
        caja(s * 1.45, F + 3.3, Z + 2, .1, 6.4, 4.6, oro, 0)
        for k in range(5):
            cil(s * 1.2, F + .9 + k * 1.1, Z + 1.7, .1, 3.5, oro, n=24)
            m_y = F + 1.4 + k * 1.1
            cil(s * .85, m_y, Z + .5, .02, 1.0, oro, n=12)
            for w in range(-3, 4):
                bola(s * .85 + w * .06, m_y, Z + 1.12 + .03 * abs(w), .018, liso("ffb648", .4, emite=30), (1, 1, 1.8))
    caja(0, F + 3.3, Z + 4.3, 3.2, 6.6, .1, ced, 0)
    caja(0, F + 3.3, Z + .02, 3.0, 6.6, .05, oro, 0)
    punto((0, F + 1.2, Z + 2.0), 60, "ffc870", .3)
    punto((0, F + 3.8, Z + 2.4), 70, "ffc870", .3)
    # hojas de la puerta con palmeras y flores
    PAL = [(0, 0), (.05, .02), (.04, .5), (.2, .42), (.34, .3), (.3, .5), (.17, .62), (.33, .62), (.42, .72), (.24, .78), (.1, .72), (.2, .9), (.16, 1.04), (.05, .84), (0, 1.08)]
    PAL = PAL + [(-x, z) for x, z in reversed(PAL[1:-1])]
    for s in (-1, 1):
        pz = [caja(-s * .42, 0, HP / 2, .84, .1, HP, oro2, .02)]
        for q in range(3):
            z_ = .15 + q * 1.1
            pz.append(caja(-s * .42, -.055, z_ + .5, .66, .03, 1.02, oro, .02))
            pz.append(recorte(PAL, oro2, (-s * .42, -.1, z_ + .05), .78, .03))
        for q in range(4):
            pz.append(bola(-s * .42, -.07, .1 + q * 1.1, .045, gra))
        grupo(pz, (s * .84, F - .25, Z + .02), 1, (0, 0, -s * 1.95))
    # cornisa, ventanas y pisos laterales
    for z_, a, h in ((6.4, 5.8, .22), (6.62, 6.1, .16)):
        caja(0, F + .3, Z + z_, a, 1.4, h, pi[2], .03)
    caja(0, F - .42, Z + 6.5, 5.9, .06, .12, oro, .015)
    for k in range(9):
        caja(-2.6 + k * .65, F - .05, Z + 6.95, .34, .5, .5, pi[k % 4], .03)
        bola(-2.6 + k * .65, F - .05, Z + 7.25, .07, oro)
    for k in range(5):
        x = -1.9 + k * .95
        caja(x, F - .16, Z + 5.2, .36, .1, .95, oro2, .015)
        caja(x, F - .2, Z + 5.2, .22, .06, .8, luz, .01)
    for s in (-1, 1):
        for p in range(3):
            y = F + 1.2 + p * .5
            muro("x", y, s * 4.3 - 1.5, s * 4.3 + 1.5, p * 1.75, p * 1.75 + 1.75)
            caja(s * 4.3, y + .4, 1.75 * p + 1.8, 3.2, 1.2, .12, ced, .02)
            for d in (-.8, 0, .8):
                caja(s * 4.3 + d, y - .17, 1.75 * p + .95, .32, .06, .62, luz, .01)
    # nube que sale de la puerta
    nb = liso("ffe8c4", 1, emite=.42)
    for k in range(60):
        x, y = rnd.uniform(-1.0, 1.0), rnd.uniform(.5, 2.6)
        piso = 1.75 + 1.1 * abs(x) ** 1.5 + .25 * math.sin(k)
        bola(x, F + y, Z + rnd.uniform(piso, 3.6), rnd.uniform(.24, .46), nb, (1.15, 1, .85))
    for k in range(9):
        bola(-.62 + k * .155, F - .12 + .1 * math.sin(k * 2), Z + HP - .28 - .1 * (k % 3), rnd.uniform(.15, .24), nb, (1.2, 1, .8))
    # cipreses y palmeras
    ver = ("2a6a34", "3e8a42", "66a84a")
    cp = [liso(c, .8) for c in ("2a5a30", "386e38", "214826")]
    ho = hojas(900, .5, .09, cp, 1)
    for s in (-1, 1):
        for k, (x, y, h) in enumerate(((4.0, 4.4, 5.2), (6.4, 8, 6.4))):
            cil(s * x, y, .4, .09, .9, madera("3a2414", "6a4a2e", "z", .9, 0), n=12)
            for q in range(15):
                u = q / 14
                copia(ho, (s * x, y, .6 + h * u), (.95 * math.sin(math.pi * min(1, u * .8 + .16)) + .1,) * 2 + (.9,), (0, 0, q))
        palmera(s * 3.35, 1.5, 4.3, -.3 * s, 80 + s, 0, ver)
        torno([(.32, 0), (.38, .1), (.46, .5), (.5, .56), (.42, .56), (.36, .48), (0, .48)], br, (s * 3.35, 1.5, 0), n=40)
    # candelabros, arpas, liras, trompetas, címbalos y guitarra
    lla = liso("ffb040", .3, emite=36)
    for s in (-1, 1):
        x, y = s * 1.42, 1.15
        torno([(.24, 0), (.24, .04), (.12, .08), (.05, .14), (.035, .5), (.06, .55), (.03, .6), (.03, 1.45)], oro, (x, y, 0), n=30)
        for k in (1, 2, 3):
            caño([(x + .13 * k * math.cos(math.pi * q / 16), y, 1.42 - .13 * k * math.sin(math.pi * q / 16)) for q in range(17)], .017, oro)
        for k in range(-3, 4):
            torno([(.01, 0), (.04, .03), (.045, .06), (.02, .06)], oro, (x + .13 * k, y, 1.42), n=18)
            bola(x + .13 * k, y, 1.51, .02, lla, (1, 1, 1.9))
        punto((x, y - .2, 1.65), 12, "ffb868", .1)
    arpa((-1.45, -.7, 0), 1.2, (math.radians(-5), 0, .32))
    lira((-1.02, -1.0, .06), .78, (math.radians(-15), 0, .22))
    pla = liso("e8e8f0", .14, 1)
    trompeta((1.48, -.72, .02), 1.05, (math.radians(-9), math.radians(9), 0), pla)
    trompeta((1.76, -.7, .02), 1.05, (math.radians(-9), math.radians(-7), 0), pla)
    trompeta((1.62, -.6, .02), 1.12, (math.radians(-9), 0, 0), pla)
    guitarra((1.2, -1.75, .53), "acustica", "a0602a", 1.42, (math.radians(-11), 0, math.radians(-17)))
    for x, y, z_, r in ((-1.44, -1.52, .012, (0, 0, 0)), (-1.2, -1.34, .06, (.16, -.5, 0))):
        torno([(.152, 0), (.15, .004), (.06, .014), (.045, .04), (0, .05)], liso("e8b040", .3, 1), (x, y, z_), r, n=44)
    sol((48, 0, -34), 3.9, "ffecc8", .02)
    area((0, -5.6, 4.6), (0, .8, 1.4), 250, 3.6, "fff0dc", None, False)
    niebla(.0035, "ffe8c0", ((0, 5, 4), (20, 22, 9)))
    camara(-5.6, 1.45, 1.95, 71)
