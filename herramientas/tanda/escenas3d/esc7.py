def olivos():
    """monte de los Olivos de noche: olivos viejos, luna llena y las luces de Jerusalén"""
    rnd = random.Random(159)
    cielo_degrade([(0, "9aa4dc"), (.12, "6a7cc4"), (.4, "2c4492"), (1, "0e1c54")], .95)
    estrellas(340, 159)
    luna(1.7, 80, 34, 4.4, 2.6, "bcbcae", "fffdec")
    pas = por_altura([(0, "2e4a30"), (.5, "4e6e3e"), (1, "7c9050")], -.5, .5, .9, .55)
    cam = lambda y: .35 * math.sin(y * .32 + .4) * smooth((y + 1) / 4)
    alt = lambda x, y: (.16 * ruido(x * .35, y * .35, 3, 4) + .28 * smooth((abs(x - cam(y)) - .9) / 1.6)) * min(1, .25 + abs(x - cam(y)) / 1.4) - .26 * max(0, y - 9) ** 1.12
    terreno(alt, -26, 26, -6.5, 40, 300, pas)
    tie = revoque("8a7050", "b89a70", 4, .6)
    terreno(lambda x, y: alt(x, y) + .035 - .3 * smooth((abs(x - cam(y)) - .62 - .1 * math.sin(y * 2)) / .3), -3, 3, -6.4, 16, 200, tie)
    # olivos retorcidos
    co = revoque("4a4034", "8c7e68", 7, 1.2)
    vs = [liso(c, .55, barniz=.1) for c in ("5e7a52", "7e9a6c", "4a6644", "a4b890")]
    ho = [hojas(620, .5, .1, vs, k) for k in range(4)]

    def olivo(x, y, h, sem, r=1.0):
        q = random.Random(sem)
        z = alt(x, y)
        g = q.choice((-1, 1))
        for t in range(2):
            d = (t * 2 - 1) * .16 * r
            tubo([(x + d, y, z - .2), (x + d * 1.5, y, z + .3), (x - d * .6 + .08 * g, y, z + h * .2), (x + d * 1.6 + .1 * g, y, z + h * .34), (x + d * 3.4, y, z + h * .5)], [.42 * r, .27 * r, .23 * r, .2 * r, .13 * r], co, 5, .34, 40)
        for k in range(6):
            a = k * 1.05 + sem
            tubo([(x + .22 * r * math.cos(a), y + .22 * r * math.sin(a), z + .22), (x + .5 * r * math.cos(a), y + .5 * r * math.sin(a), z + .05), (x + .85 * r * math.cos(a), y + .85 * r * math.sin(a), z - .12)], [.13 * r, .1 * r, .04], co, n=14)
        for k in range(7):
            a, R = k * 2.4 + sem, r * q.uniform(.5, 1.1)
            tubo([(x + .3 * r * math.cos(a), y + .2 * math.sin(a), z + h * .44), (x + R * .7 * math.cos(a), y + R * .6 * math.sin(a), z + h * .62), (x + R * 1.2 * math.cos(a), y + R * math.sin(a), z + h * .78)], [.1 * r, .06 * r, .02], co, n=10)
        for k in range(int(46 * r)):
            a, R, u = q.uniform(0, 6.28), 1.55 * r * math.sqrt(q.random()), q.uniform(-.5, 1)
            copia(ho[k % 4], (x + R * math.cos(a), y + R * .85 * math.sin(a), z + h * (.72 + .26 * u * (1.15 - .55 * R / r / 1.55))), q.uniform(.75, 1.2) * r ** .5, (q.uniform(0, 3), q.uniform(0, 3), a))
    for k, (x, y, h, r) in enumerate(((-2.75, 1.5, 4.7, 1.15), (3.05, 2.3, 5.1, 1.2), (-4.4, 6.4, 4.8, 1.2), (4.9, 7.6, 5.0, 1.2), (-2.6, 10.5, 4.4, 1.0), (7.6, 12.5, 5.0, 1.2), (-7.8, 12, 5.2, 1.2), (3.2, 14.5, 4.2, 1.0))):
        olivo(x, y, h, k + 2, r)
    # Jerusalén enfrente
    co2 = [revoque(a, b, 2, .2) for a, b in (("6e6a92", "8e8ab4"), ("625e86", "807ca8"), ("7c789e", "a29ec2"))]
    lu = liso("ffc460", .5, emite=5)
    terreno(lambda x, y: -13 + 12.5 * smooth((y - 44) / 26) + .6 * ruido(x * .08, y * .08, 3, 3), -70, 70, 40, 110, 120, revoque("3e4668", "5a6488", .5, .4))
    ciudad_antigua(-34, 34, 62, 7, -3.2, co2, lu, 159, 1.2, lambda x, y: (y - 62) * .28)
    for k in range(24):
        x = -34 + k * 2.95
        caja(x, 59, -3.0, 3.0, .8, 4.2, co2[k % 3], .02)
        for d in (-.9, 0, .9):
            caja(x + d, 58.8, -.75, .5, .5, .5, co2[(k + 1) % 3], .01)
        if k % 4 == 1:
            caja(x, 58.6, -1.4, 2.0, 1.8, 7, co2[2], .03)
            caja(x, 57.66, .6, .4, .1, .8, lu, .01)
    oro = liso("e8b850", .3, .8)
    caja(-6.5, 76, 4.6, 8, 6, 8, co2[2], .05)
    caja(-6.5, 72.8, 8.7, 8.5, .4, .5, oro, .03)
    caja(-6.5, 72.7, 4.4, 1.7, .3, 5.2, liso("ffd890", .5, emite=3), .02)
    for q in range(4):
        cil(-9.4 + q * 1.95, 72.4, 4.4, .3, 7.4, oro, n=20)
    # pasto, flores, piedras y pared de piedra
    ma = [mata(40, .15, .32, liso(c, .8), k, .006, .55) for k, c in enumerate(("5a7c40", "76944e", "486a38", "98a45c"))]
    for k in range(1500):
        y = -5 + 20 * rnd.random() ** 1.5
        an = 1.4 + (y + 5.6) * .5
        x = rnd.uniform(-an, an)
        if abs(x - cam(y)) < .72:
            continue
        copia(ma[k % 4], (x, y, alt(x, y) - .03), rnd.uniform(.45, 1.1), (0, 0, k))
    fl = [liso(c, .6, emite=.08) for c in ("e8443c", "f4f0ff", "f0c84a")]
    for k in range(110):
        x, y = rnd.choice((-1, 1)) * rnd.uniform(.85, 3.2), rnd.uniform(-3.8, 4)
        z = alt(x, y) + rnd.uniform(.12, .26)
        for q in range(5):
            bola(x + .02 * math.cos(q * 1.257), y - .004, z + .02 * math.sin(q * 1.257), .015, fl[k % 3], (1, .5, 1))
        bola(x, y - .014, z, .01, liso("2a1a10", .6))
    pi = [revoque(a, c, 5, .6) for a, c in (("6a6a70", "9a9a9c"), ("7a746c", "a8a298"), ("5c6068", "868a92"))]
    for s, x0 in ((-1, 1.75), (1, 2.05)):
        for f_ in range(3):
            for k in range(15):
                x, y = s * (x0 + k * .34 + .17 * (f_ % 2)), 3.7 + .1 * math.sin(k)
                roca(x, y, alt(x, y) + .12 + f_ * .2, rnd.uniform(.15, .2), pi[(k + f_) % 3], k + f_ * 7, (1.2, .8, .72), 3)
    for k, (x, y, r) in enumerate(((-1.45, -.5, .3), (1.65, -1.0, .36), (-1.0, .1, .16), (1.0, 1.8, .2), (-1.1, 3.2, .22))):
        roca(x, y, alt(x, y) + r * .35, r, pi[k % 3], k + 60, (1.15, 1, .75), 4)
    # farol, lira, guitarra y manta
    ba = revoque("8a4a28", "b0683c", 8, .3)
    farol((-1.02, -1.0, alt(-1.02, -1.0) + .02), 1.25, 26, "ffb458")
    lira((-1.5, -.92, alt(-1.5, -.92) + .07), .95, (math.radians(-12), 0, .3))
    guitarra((1.22, -1.62, .56 + alt(1.22, -1.62)), "acustica", "a0602a", 1.42, (math.radians(-13), 0, math.radians(-17)))
    for x, y, z, l in ((-2.0, 1.1, 2.15, 14), (2.1, 1.7, 2.35, 16), (-3.4, 5.6, 2.2, 14)):
        farol((x, y, z), 1.0, l, "ffb458")
        caño([(x, y, z + .46), (x + .05, y, z + 1.1)], .006, liso("3a3028", .9))
    # luciérnagas
    lz = liso("fff08a", .4, emite=22)
    for _ in range(60):
        y = rnd.uniform(-2.5, 10)
        w = 1.2 + (y + 5.6) * .34
        bola(rnd.uniform(-w, w), y, max(0, alt(0, y)) + rnd.uniform(.3, 2.6), rnd.uniform(.008, .015), lz)
    sol((36, 0, -14), 1.5, "b8c8ff", .03)
    area((0, -5.5, 4.6), (0, .5, 1.1), 210, 3.4, "d4d4f4", None, False)
    niebla(.0035, "b4c4ff", ((0, 26, 3), (60, 64, 14)))
    camara(-5.6, 1.45, 1.85, 71)


def jerusalen():
    """una calle de Jerusalén de fiesta: escalones, arcos, guirnaldas, telas y panderos (2 Samuel 6)"""
    rnd = random.Random(164)
    cielo_degrade([(0, "fff0d0"), (.14, "ffe4bc"), (.36, "9cd0f4"), (1, "2a74cc")], 1.0)
    nube3d(-9, 80, 40, 3.6, 3, "fff8ee")
    nube3d(10, 86, 50, 4.2, 6, "fff8ee")
    pi = [revoque(a, b, 3, .35) for a, b in (("d0b080", "ecd4a8"), ("c4a274", "e0c498"), ("dcc094", "f4e2bc"), ("b8966a", "d4b488"))]
    jun = revoque("98805a", "b49a70", 5, .4)
    ad = [revoque(a, b, 1.6, .22) for a, b in (("e4c698", "f6e4c0"), ("d8a878", "ecc498"), ("e8d4b0", "faf0d8"))]
    mad, mad2 = madera("3a2412", "8a5a32", "z", .65, .1), madera("3a2412", "8a5a32", "x", .65, .1)
    # calle con escalones que suben
    NE = 13
    zc = lambda y: .15 * max(0, min(NE, math.floor((y - 1.0) / .95) + 1))
    for j in range(11):
        for i in range(-4, 5):
            caja(i * .6 + (.3 if j % 2 else 0), -5.5 + j * .6, -.05 + rnd.uniform(-.008, .008), .585, .585, .1, rnd.choice(pi), .02)
    for k in range(NE):
        y = 1.0 + k * .95
        for i in range(-3, 4):
            caja(i * .74 + (.37 if k % 2 else 0), y + .5, .15 * (k + 1) - .16, .73, 1.02, .32, rnd.choice(pi), .02)
    caja(0, 5, -.3, 12, 30, .3, jun, 0)
    # casas a los dos lados
    ve = [liso(c, .5) for c in ("2a6a8a", "2f7a5a", "8a3a2a", "3a5a9a")]
    lu = liso("ffd08a", .5, emite=1.4)
    for s in (-1, 1):
        y = -1.0
        for k, (L, h, ent) in enumerate(((2.6, 4.6, 0), (2.7, 5.6, .16), (2.8, 4.9, -.04), (3.0, 6.2, .14), (3.4, 6.6, 0))):
            if s > 0:
                h += (.5, -.7, .8, -.3, .4)[k]
            x = s * (2.35 + ent + .35)
            z0 = zc(y + L / 2)
            caja(x + s * .9, y + L / 2, h / 2 + z0 - .5, 2.5, L, h + 1, ad[(k + (s > 0)) % 3], .04)
            cara = x + s * .9 - s * 1.25
            caja(x + s * .9, y + L / 2, z0 + h + .06, 2.7, L + .12, .16, pi[k % 4], .03)
            for q in range(6):
                caja(cara + s * .1, y + .22 + q * (L - .4) / 5, z0 + h + .26, .22, .3, .26, ad[(k + 1) % 3], .03)
            for q in range(4):
                cil(cara - s * .14, y + .35 + q * (L - .7) / 3, z0 + h - .32, .05, .42, mad, (0, math.pi / 2, 0), n=12)
            # piedras a la vista
            for q in range(9):
                caja(cara - s * .004, y + rnd.uniform(.2, L - .2), z0 + rnd.uniform(.15, h - .5), .03, rnd.uniform(.28, .5), .2, rnd.choice(pi), .02)
            # puerta en arco
            py = y + L * (.33 if k % 2 else .66)
            pz = [caja(0, 0, .9, .84, .1, 1.8, ve[(k + (s > 0) * 2) % 4], .012), cil(0, 0, 1.8, .42, .1, ve[(k + (s > 0) * 2) % 4], (math.pi / 2, 0, 0), n=40)]
            for q in range(4):
                pz.append(caja(-.3 + .2 * q, -.055, .95, .012, .01, 1.8, liso("1c120c", .8), 0))
            for q in range(11):
                a = math.pi * q / 10
                pz.append(caja(.53 * math.cos(a), -.03, 1.8 + .53 * math.sin(a), .2, .2, .175, pi[q % 4], .02, (0, -a, 0)))
            for d in (-1, 1):
                for q in range(6):
                    pz.append(caja(d * .53, -.03, .15 + q * .3, .2, .2, .29, pi[(q + 1) % 4], .02))
            pz.append(bola(.26, -.08, .95, .035, liso("e0b050", .25, 1)))
            grupo(pz, (cara, py, z0), 1, (0, 0, -s * math.pi / 2))
            # ventanas con postigos, maceta y toldo
            for wy, wz in ((y + L * .5, z0 + 3.05), (y + L * (.8 if k % 2 else .2), z0 + 3.05)):
                if wz + .6 > z0 + h - .3:
                    continue
                pz = [caja(0, 0, 0, .62, .08, .84, lu, .01), caja(0, -.04, 0, .05, .05, .84, mad, .004), caja(0, -.04, 0, .62, .05, .05, mad, .004), caja(0, -.04, -.5, .86, .26, .1, pi[k % 4], .02), caja(0, -.03, .5, .86, .16, .14, pi[(k + 1) % 4], .02)]
                for d in (-1, 1):
                    pz.append(caja(d * .52, -.1, 0, .36, .04, .84, ve[(k + 1 + (s > 0)) % 4], .008, (0, 0, d * .5)))
                grupo(pz, (cara, wy, wz), 1, (0, 0, -s * math.pi / 2))
                fo = hojas(130, .2, .07, [liso("3a8a3c", .6), liso("5aa848", .6), liso(("e83a5a", "f0a030", "e060c0")[k % 3], .6)], k + 5)
                for d in (-.24, 0, .24):
                    copia(fo, (cara - s * .16, wy + d, wz - .36), (.85, .85, .7), (0, 0, d * 9))
            y += L
    # arcos que cruzan la calle
    for y, w, zt in ((6.3, 2.2, 3.4), (12.2, 2.2, 4.4)):
        z0 = zc(y)
        for q in range(17):
            a = math.pi * q / 16
            caja(w * math.cos(a), y, z0 + zt - w * .55 + w * .8 * math.sin(a), .46, .9, w * math.pi / 16 * 1.0, pi[q % 4], .03, (0, -a, 0))
        for k in range(9):
            caja(-2.2 + k * .55, y, z0 + zt + w * .25 + .36, .54, .8, .5, pi[(k * 3) % 4], .03)
            caja(-2.2 + k * .55, y, z0 + zt + w * .25 + .74, .3, .5, .3, pi[k % 4], .03)
    # guirnaldas de telas de colores
    tc = [tela(c, None, 70) for c in ("d83a3a", "f0b030", "2a8ac0", "4aa860", "c04a9a", "f07a30")]
    for k, (y, z, cae) in enumerate(((.2, 4.35, .55), (2.6, 4.9, .6), (5.0, 5.2, .55), (8.4, 6.0, .6), (10.6, 6.4, .5))):
        p = [(-2.3 + 4.6 * q / 30, y, z - cae * math.sin(math.pi * q / 30)) for q in range(31)]
        caño(p, .01, liso("e8dcc0", .8))
        for q in range(1, 30, 2):
            x, yy, zz = p[q]
            recorte([(-.12, 0), (.12, 0), (.1, -.16), (0, -.3), (-.1, -.16)], tc[(q // 2 + k) % 6], (x, yy, zz), 1.0, .012, (rnd.uniform(-.25, .1), 0, rnd.uniform(-.2, .2)))
    # telas grandes colgadas
    for s, y, c, L in ((-1, .75, 0, 2.1), (1, 2.9, 2, 2.3), (-1, 5.0, 1, 2.0), (1, 7.4, 4, 2.2)):
        z = zc(y) + 4.0
        n = 18
        v = [(s * 2.28 - s * .05 * math.sin(i * .9 + j * .15) * j / 20, y + (i / n - .5) * .95, z - L * j / 20) for j in range(21) for i in range(n + 1)]
        me = bpy.data.meshes.new("tl")
        me.from_pydata(v, [], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(20) for i in range(n)])
        o = pone(objeto("tl", me, (0, 0, 0), (0, 0, 0)), tc[c], 0, True)
        o.modifiers.new("s", "SOLIDIFY").thickness = .015
        cil(s * 2.26, y, z + .02, .02, 1.1, mad, (math.pi / 2, 0, 0), n=12)
    # al fondo, la carpa del arca sobre la colina
    col = lambda x, y: 1.6 + 3.4 * smooth((y - 14) / 9) * math.exp(-(x / 16) ** 2) + .12 * ruido(x * .2, y * .2, 3, 3)
    terreno(col, -30, 30, 13.4, 46, 120, por_altura([(0, "a8a050"), (1, "c8b070")], 1, 6, .5, .6))
    cx, cy = 0, 25
    cz = min(col(d, cy - 1.4) for d in (-2, -1, 0, 1, 2)) - .06
    te = tela("8a1c34", None, 60)
    caja(cx, cy, cz + 1.3, 4.0, 2.6, 2.6, te, .04)
    me = bpy.data.meshes.new("tp")
    me.from_pydata([(-2.3, -1.6, 0), (2.3, -1.6, 0), (2.3, 1.6, 0), (-2.3, 1.6, 0), (-1.5, 0, 1.5), (1.5, 0, 1.5)], [], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)])
    pone(objeto("tp", me, (cx, cy, cz + 2.6), (0, 0, 0)), tela("e8b84a", None, 60))
    caja(cx, cy - 1.34, cz + 1.0, 1.1, .1, 2.0, liso("ffd890", .5, emite=2.4), .01)
    for d in (-1.9, -.7, .7, 1.9):
        cil(cx + d, cy - 1.5, cz + 1.35, .08, 2.7, liso("e8b850", .3, .8), n=16)
    # canasto, cántaros, panderos, címbalos, lira y guitarra
    bar = [revoque(a, b, 8, .3) for a, b in (("9a4a28", "c06a3c"), ("7a3820", "a05030"), ("c08048", "d89a60"))]
    cantaro(-1.9, -.1, 0, bar[0], 1.2)
    cantaro(-1.72, .42, 0, bar[2], .85)
    cantaro(1.88, -.2, 0, bar[1], 1.1)
    lira((-1.52, -.72, .06), 1.0, (math.radians(-12), 0, .3))
    mz, cu, me_ = madera("6a3a1c", "b87840", "x", .5, .3), tela("f0e4cc", "dccaa4", 40), liso("e8c060", .2, 1)
    for x, y, z, r_, g in ((-1.08, -1.0, .27, .25, (72, 0, .1)), (1.62, -.95, .24, .22, (70, 0, -.35))):
        pz = [torno([(r_ * .93, -.05), (r_, -.05), (r_, .05), (r_ * .93, .05)], mz, n=56), cil(0, 0, .05, r_ * .97, .008, cu, n=56), aro(0, 0, .054, r_ * .55, .006, tc[0]), aro(0, 0, .054, r_ * .3, .006, tc[2])]
        for q in range(10):
            a = q * math.pi / 5
            for d in (-.012, .012):
                pz.append(cil(r_ * math.cos(a), r_ * math.sin(a), d, .034, .004, me_, n=20, bisel=0))
        grupo(pz, (x, y, z), 1, (math.radians(g[0]), g[1], g[2]))
    guitarra((1.2, -1.66, .53), "acustica", "a0602a", 1.42, (math.radians(-12), 0, math.radians(-17)))
    trompeta((1.78, -.62, .02), 1.05, (math.radians(-9), math.radians(-7), 0))
    # palomas y pétalos
    pt = [liso(c, .6) for c in ("f05a6a", "ffd060", "ffffff", "f090c0")]
    for k in range(170):
        y = rnd.uniform(-4, 9)
        w = min(2.0, .5 + (y + 5.6) * .3)
        o = bola(rnd.uniform(-w, w), y, zc(y) + .012 if k % 3 else rnd.uniform(.4, 5), .034, pt[k % 4], (1, .7, .12))
        o.rotation_euler = (rnd.uniform(-1, 1) * (0 if k % 3 else 1), rnd.uniform(-1, 1) * (0 if k % 3 else 1), k)
    sol((46, 0, -32), 4.2, "ffeccc", .02)
    area((0, -5.6, 4.6), (0, .8, 1.4), 270, 3.6, "fff0de", None, False)
    niebla(.0035, "ffe8c8", ((0, 9, 4), (12, 26, 9)))
    camara(-5.6, 1.45, 1.95, 71)
