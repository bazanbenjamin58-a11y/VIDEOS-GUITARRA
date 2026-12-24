def leon(oro, crema):
    """león que camina, en relieve, para copiar (mira a la derecha)"""
    o = [bola(0, 0, .56, .3, oro, (1.55, .22, .66)), bola(-.36, 0, .56, .23, oro, (1, .28, 1.05)), bola(.32, 0, .6, .25, oro, (1, .3, 1.1)),
         bola(.5, -.02, .78, .25, crema, (.95, .32, 1.05)), bola(.68, -.05, .82, .15, oro, (1.2, .5, .95)), bola(.82, -.06, .76, .08, oro, (1.2, .6, .8)), bola(.6, -.08, .98, .045, oro)]
    for k in range(9):
        a = 1.0 + k * .52
        o.append(bola(.5 + .22 * math.cos(a), -.04, .78 + .24 * math.sin(a), .075, crema, (1, .5, 1)))
    for pts in (((.42, .45), (.56, .24), (.62, .05)), ((.28, .45), (.27, .22), (.35, .05)), ((-.38, .5), (-.52, .27), (-.44, .05)), ((-.24, .45), (-.14, .24), (-.06, .05))):
        o.append(tubo([(x, 0, z) for x, z in pts], [.1, .062, .05], oro, n=16))
        o.append(bola(pts[-1][0] + .045, 0, .035, .06, oro, (1.5, .8, .6)))
    o.append(caño([(-.58, 0, .62), (-.74, 0, .58), (-.84, 0, .42), (-.86, 0, .26), (-.78, 0, .16)], .026, oro))
    o.append(bola(-.77, 0, .14, .055, crema, (1.2, .7, 1)))
    o.append(bola(.72, -.125, .86, .018, liso("1a1010", .4)))
    return une(o)


def roseta(cen, pet, r=.1):
    o = [bola(0, 0, 0, r * .3, cen, (1, .5, 1))]
    for k in range(10):
        a = k * math.pi / 5
        p = bola(r * .64 * math.cos(a), 0, r * .64 * math.sin(a), r * .34, pet, (1.0, .3, .52))
        p.rotation_euler = (0, -a, 0)
        o.append(p)
    return une(o)


def trompeta(loc, esc=1, rot=(0, 0, 0), mat=None):
    """trompeta larga de metal, derecha"""
    m = mat or liso("e4bc58", .18, 1)
    return grupo([torno([(.012, 0), (.02, .01), (.012, .03), (.0115, .5), (.0135, .85), (.024, 1.05), (.055, 1.17), (.11, 1.24), (.112, 1.245), (.05, 1.165), (.02, 1.04)], m, n=32), aro(0, 0, .42, .015, .005, m), aro(0, 0, .8, .016, .005, m)], loc, esc, rot)


def istar(horno=False):
    """puerta de Istar, en Babilonia: ladrillo azul esmaltado con leones dorados (horno=True: de noche, el arco es un horno encendido)"""
    rnd = random.Random(154)
    if horno:
        cielo_degrade([(0, "ff8a48"), (.1, "a83e3c"), (.32, "4a2450"), (.6, "1e1844"), (1, "0c0c2a")], .9)
        estrellas(240, 155)
    else:
        cielo_degrade([(0, "ffe8bc"), (.13, "ffd2a0"), (.36, "86bcec"), (1, "2260b8")], 1.0)
        nube3d(-16, 90, 34, 5, 3, "fff4e8")
        nube3d(15, 92, 44, 4.4, 5, "fff4e8")
    fr = azulejos("1c49a4", "2a68cc", "10316e", .25, .095, "x", .2, .5, .005)
    la = azulejos("1c49a4", "2a68cc", "10316e", .25, .095, "y", .2, .5, .005)
    ce, oro, crema, am = liso("38a8d8", .22, barniz=.5), liso("eab040", .26, .85), liso("fff0d0", .35, barniz=.4), liso("f0c050", .35, .2, barniz=.4)
    ro = roseta(am, crema, .085)

    def guarda(x0, x1, y, z, alto=.2):
        """banda con rosetas entre dos filetes dorados"""
        cx, w = (x0 + x1) / 2, x1 - x0
        caja(cx, y - .015, z, w, .05, alto, ce, .008)
        for d in (-1, 1):
            caja(cx, y - .025, z + d * (alto / 2 + .022), w + .02, .06, .04, oro, .008)
        n = max(1, int(w / .24))
        for k in range(n):
            copia(ro, (x0 + (k + .5) * w / n, y - .05, z), alto / .2)

    def almena(x, y, z, s=1):
        for k, (a, h) in enumerate(((.5, .16), (.34, .16), (.17, .17))):
            caja(x, y, z + s * (.08 + k * .16), a * s, .32 * s, h * s, fr, .008)
            caja(x, y - .005, z + s * (.16 + k * .16), (a + .02) * s, .335 * s, .025 * s, oro, .004)

    def torre(x, y, a, p, h):
        caja(x, y, h / 2, a, p, h, fr, .012)
        for s in (-1, 1):
            caja(x + s * (a / 2 + .004), y, h / 2, .02, p - .02, h, la, 0)
        guarda(x - a / 2, x + a / 2, y - p / 2, .3)
        guarda(x - a / 2, x + a / 2, y - p / 2, h - .5)
        caja(x, y, h + .05, a + .12, p + .12, .12, oro, .015)
        n = max(2, round(a / .58))
        for k in range(n):
            almena(x - a / 2 + (k + .5) * a / n, y - p / 2 + .16, h + .1, a / n / .58)
    # frente chico: dos torres y el arco
    AR, ZI = 1.0, 2.55
    for s in (-1, 1):
        torre(s * 2.02, 2.9, 1.5, 1.7, 6.1)
        torre(s * 4.4, 3.5, 3.4, 1.2, 5.0)
    # paño del arco
    n, pt = 28, []
    for q in range(n + 1):
        a = math.pi * q / n
        pt.append((-AR * math.cos(a), ZI + AR * math.sin(a)))
    v = [(-1.3, 0, 0), (-1.3, 0, 5.3)] + [(x, 0, 5.3) for x, z in pt] + [(1.3, 0, 5.3), (1.3, 0, 0)]
    cont = [(-1.32, 0), (-1.32, 5.3), (1.32, 5.3), (1.32, 0), (AR, 0)] + [(x, z) for x, z in reversed(pt)] + [(-AR, 0)]
    recorte(cont, fr, (0, 3.0, 0), 1, .9)
    for q in range(n):
        a, b = pt[q], pt[q + 1]
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        for d, g, m in ((.06, .05, oro), (.17, .13, crema if q % 2 else ce), (.275, .05, oro)):
            m_ = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - ZI)
            L = math.hypot(*m_)
            k_ = (L + d) / L
            caja(m_[0] * k_, 2.97, ZI + m_[1] * k_, math.dist(a, b) * k_ * 1.04, .1, g * 1.05, m, .004, (0, -ang, 0))
    for s in (-1, 1):
        for d, g, m in ((.06, .05, oro), (.17, .13, ce), (.275, .05, oro)):
            caja(s * (AR + d), 2.97, ZI / 2, g, .1, ZI, m, .004)
    guarda(-1.28, 1.28, 2.99, 4.55)
    caja(0, 3.3, 5.33, 2.7, .9, .1, oro, .015)
    for k in range(5):
        almena(-1.06 + k * .53, 3.05, 5.38, .9)
    # leones y dragones en filas
    le = leon(am, crema)
    for s in (-1, 1):
        for q, z in enumerate((1.0, 2.25, 3.5)):
            copia(le, (s * 2.02, 2.02, z), (s * -.66, .66, .66))
            guarda(s * 2.02 - .75, s * 2.02 + .75, 2.05, z + .98, .1)
        for k in range(2):
            for z in (.9, 2.4):
                copia(le, (s * (3.7 + k * 1.5), 2.87, z), (s * -.72, .72, .72))
    # puerta grande de atrás
    if not horno:
        for s in (-1, 1):
            torre(s * 3.0, 11.2, 2.5, 2.2, 10.4)
            for z in (4.6, 6.4, 8.2):
                copia(le, (s * 3.0, 10.05, z), (s * -1.0, 1.0, 1.0))
        cg = [(-1.8, 0), (-1.8, 9.2), (1.8, 9.2), (1.8, 0), (1.25, 0), (1.25, 4.6)] + [(1.25 * math.cos(math.pi * q / 20), 4.6 + 1.25 * math.sin(math.pi * q / 20)) for q in range(1, 20)] + [(-1.25, 4.6), (-1.25, 0)]
        recorte(cg, fr, (0, 11.2, 0), 1, 1.2)
        guarda(-1.75, 1.75, 11.2, 7.6, .4)
        caja(0, 11.7, 9.25, 3.8, 1.3, .14, oro, .02)
        for k in range(6):
            almena(-1.6 + k * .64, 11.4, 9.3, 1.05)
        # estatua de oro al fondo de la calle
        y = 21
        caja(0, y, .5, 2.2, 2.2, 1.0, crema, .04)
        caja(0, y, 1.1, 1.7, 1.7, .25, oro, .04)
        es = liso("ffc040", .2, 1)
        pz = [torno([(.42, 0), (.4, .1), (.3, .9), (.33, 1.5), (.4, 1.9), (.2, 2.1), (.12, 2.2)], es, n=40, esc=(1, .75, 1)), bola(0, 0, 2.42, .22, es, (.9, .9, 1.1)), torno([(.24, 0), (.27, .05), (.22, .4), (.1, .52), (0, .54)], es, (0, 0, 2.5), n=30), bola(0, -.12, 2.24, .16, es, (.8, .7, 1.5))]
        for s in (-1, 1):
            pz += [tubo([(s * .36, 0, 1.85), (s * .46, -.05, 1.4), (s * .2, -.32, 1.25)], [.11, .09, .07], es, n=16)]
        pz.append(cil(.14, -.36, 1.3, .03, 1.5, es, n=12))
        grupo(pz, (0, y, 1.2), 1.15)
        punto((0, y - 2.4, 3.4), 160, "ffd890", .3)
        for k in range(9):
            for s in (-1, 1):
                caja(s * 2.1, 14.5 + k * 1.7, 1.7, .4, 1.68, 3.4, la, .01)
    else:
        # horno: brasas y llamas adentro del arco
        caja(0, 5.2, 1.9, 2.4, .1, 4, liso("6a1404", .9, emite=.35), 0)
        for s in (-1, 1):
            caja(s * 1.05, 4.4, 1.9, .1, 1.7, 4, liso("5a1c0c", .95), 0)
        br, br2, ne = liso("ff5a14", .9, emite=2.6), liso("ff9a30", .9, emite=4), liso("1c0e0a", .95)
        for k in range(130):
            roca(rnd.uniform(-.95, .95), rnd.uniform(3.1, 4.7), .06 + .32 * rnd.random(), rnd.uniform(.08, .16), (br, ne, br2, br)[k % 4], k, detalle=2)
        for k in range(7):
            cil(rnd.uniform(-.25, .25), 3.25 + .16 * k, .4 + .03 * (k % 3), .075, rnd.uniform(1.0, 1.4), madera("1a0c06", "5a2c14", "z", .9, 0), (0, math.pi / 2 + rnd.uniform(-.1, .1), rnd.uniform(-.35, .35)), n=14)
        for k in range(34):
            x = rnd.uniform(-.88, .88)
            llama(x, rnd.uniform(3.15, 4.6), rnd.uniform(.1, .5), (2.9 - 1.5 * abs(x)) * rnd.uniform(.55, 1.05), rnd.uniform(.14, .26), k + 70)
        for k in range(22):
            x = rnd.uniform(-.7, .7)
            llama(x, rnd.uniform(3.05, 3.4), rnd.uniform(.25, .45), (1.7 - 1.2 * abs(x)) * rnd.uniform(.5, 1.0), rnd.uniform(.1, .17), k + 170)
        ch = liso("ff9426", .5, emite=9)
        for k in range(150):
            y = rnd.uniform(-1.6, 3.0)
            bola(rnd.gauss(0, .9) * (1 + (3 - y) * .16), y, abs(rnd.gauss(1.6, 1.7)), rnd.uniform(.005, .014), ch)
        punto((0, 2.5, 1.5), 300, "ff7a2c", .5)
        punto((0, 1.4, 3.6), 130, "ff8a3c", .4)
        # hojas de hierro abiertas
        hi = liso("3a3230", .55, .75)
        for s in (-1, 1):
            pz = [caja(-s * .48, 0, 1.45, .95, .08, 2.9, hi, .015)]
            for z in (.4, 1.45, 2.5):
                pz.append(caja(-s * .48, -.05, z, .93, .04, .12, liso("5a4a42", .5, .8), .008))
                pz += [bola(-s * (.1 + q * .25), -.08, z, .03, hi) for q in range(4)]
            grupo(pz, (s * 1.02, 2.88, 0), 1, (0, 0, -s * 2.0))
    # calle procesional
    lo = [revoque(a, b, 5, .35) for a, b in (("c8b490", "e8d8b8"), ("bca680", "dcc8a4"), ("d4c2a0", "f0e2c6"))]
    rj = [revoque(a, b, 6, .35) for a, b in (("a05a48", "c47c64"), ("8e4e40", "b46e58"))]
    for j in range(38):
        for i in range(-4, 5):
            y = -5.6 + j * .74
            lat = abs(i) > 1
            if y > 3 and abs(i) > (1 if y < 12 else 2):
                continue
            caja(i * .82 + (0 if lat else 0), y, -.05 + rnd.uniform(-.006, .006), .805, .725, .1, rnd.choice(rj if lat else lo), .014)
    caja(0, 5, -.14, 40, 60, .1, revoque("b89868", "d4b484", 1, .4), 0)
    # palmeras en macetas, antorchas, arpas, lira, tambor, trompetas y guitarra
    ver = ("2a6a34", "3e8a42", "66a84a")
    for s in (-1, 1):
        palmera(s * 3.05, 1.2, 3.3, -.3 * s, 71 + s, .5, ver)
        torno([(.3, 0), (.36, .1), (.42, .5), (.46, .56), (.4, .56), (.36, .48), (0, .48)], ce, (s * 3.05, 1.2, 0), n=40)
        aro(s * 3.05, 1.2, .54, .43, .03, oro)
        cil(s * 1.32, 1.35, .66, .03, 1.3, oro, n=16)
        torno([(.02, 0), (.05, .02), (.17, .12), (.2, .2), (.17, .2), (.05, .1), (0, .08)], oro, (s * 1.32, 1.35, 1.3), n=30)
        for k in range(6):
            llama(s * 1.32 + .05 * math.cos(k), 1.35 + .05 * math.sin(k), 1.42, .42 - .03 * k, .06, k + 9)
        punto((s * 1.32, 1.1, 1.75), 26 if horno else 16, "ff9c48", .1)
    arpa((-1.42, -.75, 0), 1.18, (math.radians(-5), 0, .32))
    lira((-1.02, -.95, .06), .72, (math.radians(-15), 0, .2))
    cu, ma, so = tela("e8dcc4", "c8b48c", 40), madera("5a2c14", "a05a30", "z", .5, .3), liso("f0e0c0", .8)
    bx, by = 1.52, -.45
    torno([(.26, 0), (.3, .1), (.33, .4), (.3, .62), (.27, .7)], ma, (bx, by, 0), n=44)
    cil(bx, by, .71, .29, .03, cu, n=44)
    caño([(bx + (.3 if q % 2 else .305) * math.cos(q * math.pi / 12), by + (.3 if q % 2 else .305) * math.sin(q * math.pi / 12), .66 if q % 2 else .12) for q in range(25)], .007, so)
    trompeta((1.5, -.98, .02), .98, (math.radians(-10), math.radians(9), 0))
    trompeta((1.72, -.95, .02), .98, (math.radians(-10), math.radians(-6), 0))
    guitarra((1.2, -1.75, .53), "acustica", "a0602a", 1.42, (math.radians(-11), 0, math.radians(-17)))
    if horno:
        sol((50, 0, 30), .5, "8a90e0", .05)
        area((0, -5.6, 4.6), (0, .6, 1.4), 150, 3.6, "ffc8a8", None, False)
        niebla(.006, "ff9a60", ((0, 1.5, 3), (12, 9, 7)))
    else:
        sol((50, 0, -38), 4.0, "ffeacc", .02)
        area((0, -5.6, 4.6), (0, .6, 1.4), 260, 3.6, "ffeedd", None, False)
        niebla(.003, "ffe8c8", ((0, 12, 5), (30, 36, 11)))
    camara(-5.6, 1.45, 1.9, 71)


def horno():
    """Babilonia de noche, con el horno de fuego encendido (Daniel 3)"""
    istar(True)
