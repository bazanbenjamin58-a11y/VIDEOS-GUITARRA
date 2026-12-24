def cadena(pts, g, mat, paso=.075):
    """cadena de eslabones que sigue los puntos"""
    P_ = [Vector(p) for p in pts]
    tot, acu = 0, [0]
    for a, b in zip(P_, P_[1:]):
        tot += (b - a).length
        acu.append(tot)
    n = max(2, int(tot / paso))
    base = bpy.data.objects.get("esl_" + mat.name)
    if not base:
        base = caño([(.052 * math.cos(q * math.pi / 8) * 1.0, .026 * math.sin(q * math.pi / 8), 0) for q in range(16)], .0095, mat, True)
        base.location, base.name = (0, -90, 0), "esl_" + mat.name
    for k in range(n):
        d = (k + .5) / n * tot
        i = max(0, min(len(P_) - 2, next((q for q in range(len(acu) - 1) if acu[q + 1] >= d), len(P_) - 2)))
        a, b = P_[i], P_[i + 1]
        p = a + (b - a) * ((d - acu[i]) / max(1e-6, acu[i + 1] - acu[i]))
        e = (b - a).to_track_quat("X", "Z").to_euler()
        c = copia(base, tuple(p), g)
        c.rotation_mode = "QUATERNION"
        c.rotation_quaternion = (b - a).to_track_quat("X", "Z") @ Euler((math.pi / 2 * (k % 2), 0, 0)).to_quaternion()


def grillete(x, y, z, mat, ang=0, abierto=False):
    n = 26 if abierto else 32
    caño([(x + .075 * math.cos(ang + .4 + q * 2 * math.pi / 32), y + (.02 if abierto else 0), z + .075 * math.sin(ang + .4 + q * 2 * math.pi / 32)) for q in range(n)], .017, mat, not abierto)
    bola(x + .09 * math.cos(ang), y, z + .09 * math.sin(ang), .026, mat)


def calabozo(abierto=False):
    """cárcel de Filipos a medianoche: rejas, cadenas y antorcha (abierto=True: después del terremoto, puerta abierta y cadenas rotas)"""
    rnd = random.Random(151)
    cielo("5a70b0" if not abierto else "ffd8a0", .25)
    ms = [revoque(a, c, 6, .6) for a, c in (("6e6658", "948a78"), ("7c7464", "a69c88"), ("5e574b", "82796a"), ("88806e", "b2a892"))]
    jun = revoque("2e2a24", "423c34", 6, .5)
    base = [caja(0, -90, 0, .56, .34, .315, m, .028) for m in ms]
    base2 = [caja(0, -90, 0, .34, .56, .315, m, .028) for m in ms]
    AN, FO, AR = 2.5, 4.6, 2.6

    def muro(eje, fijo, a0, a1, z0, z1, hueco=None):
        z, f = z0, 0
        while z < z1 - .01:
            x = a0 - (.285 if f % 2 else 0)
            while x < a1:
                c = x + .285
                if a0 - .1 < c < a1 + .1 and not (hueco and hueco(c, z + .16)):
                    d = rnd.uniform(-.022, .022)
                    copia(rnd.choice(base if eje == "x" else base2), (c, fijo + d, z + .16) if eje == "x" else (fijo + d, c, z + .16), 1, (rnd.uniform(-.012, .012), rnd.uniform(-.012, .012), rnd.uniform(-.012, .012)))
                x += .57
            z += .325
            f += 1
    PW, PH = .82, 1.9
    hueco = lambda x, z: (abs(x) < PW + .16 and (z < PH or math.hypot(x, z - PH) < PW + .16)) or (abs(x + 1.72) < .33 and 2.5 < z < 3.35)
    muro("x", FO, -AN, AN, 0, 5.4, hueco)
    for s in (-1, 1):
        muro("y", s * (AN + .15), -6.4, FO, 0, AR + .1)
        caja(s * (AN + .32), -.5, 2.6, .1, 13, 5.4, jun, 0)
    # paño de atrás con los huecos calados
    n = 110
    A_, H_ = AN + .4, 5.6
    v = [(-A_ + 2 * A_ * i / n, 0, H_ * j / n) for j in range(n + 1) for i in range(n + 1)]
    f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)
         if not hueco(-A_ + 2 * A_ * (i + .5) / n, H_ * (j + .5) / n)]
    me = bpy.data.meshes.new("fo")
    me.from_pydata(v, [], f)
    pone(objeto("fo", me, (0, FO + .1, 0), (0, 0, 0)), jun)
    # bóveda de piedra
    N = 15
    dov = [caja(0, -90, 0, .54, .56, .3, m, .028) for m in ms]
    for k in range(N):
        a = math.pi * (k + .5) / N
        y = -6.2 + (.285 if k % 2 else 0)
        while y < FO + .1:
            copia(rnd.choice(dov), ((AN + .12) * math.cos(a), y, AR + (AN + .12) * math.sin(a) * .98), 1, (0, math.pi / 2 - a, 0))
            y += .57
    for y in (-1.3, 1.9):
        for k in range(17):
            a = math.pi * (k + .5) / 17
            caja((AN - .14) * math.cos(a), y, AR + (AN - .14) * math.sin(a), .47, .42, .22, ms[k % 4], .03, (0, math.pi / 2 - a, 0))
        for s in (-1, 1):
            for q in range(8):
                caja(s * (AN - .16), y, .165 + q * .325, .24, .44 - .03 * (q % 2), .315, ms[(q + 1) % 4], .03)
    # piso de lajas
    for j in range(17):
        for i in range(-4, 5):
            c = caja(i * .66 + (.33 if j % 2 else 0), -5.6 + j * .62, -.05 + rnd.uniform(-.012, .012), .64, .6, .1, rnd.choice(ms), .022)
            if abierto and rnd.random() < .16 and abs(i) > 1:
                c.rotation_euler = (rnd.uniform(-.09, .09), rnd.uniform(-.09, .09), rnd.uniform(-.06, .06))
    caja(0, 0, -.13, 6, 16, .1, jun, 0)
    hi = liso("38322e", .42, .85)
    for z_ in (2.44, 3.41):
        caja(-1.72, FO - .16, z_, .94, .36, .15, ms[3], .025)
    for d in (-.4, .4):
        caja(-1.72 + d, FO - .16, 2.925, .15, .34, .85, ms[1], .025)
    # marco de la puerta y reja
    for q in range(11):
        a = math.pi * q / 10
        caja((PW + .17) * math.cos(a), FO - .14, PH + (PW + .17) * math.sin(a), .3, .34, .3, ms[(q * 3) % 4], .03, (0, -a, 0))
    for s in (-1, 1):
        for q in range(6):
            caja(s * (PW + .17), FO - .14, .165 + q * .32, .3 + .05 * (q % 2), .34, .31, ms[(q + 2) % 4], .03)
    pz = []
    for k in range(9):
        x = -PW + .06 + k * (2 * PW - .12) / 8
        h = PH + math.sqrt(max(0, PW ** 2 - x * x)) - .03
        pz.append(cil(x + PW, 0, h / 2, .02, h, hi, n=14))
    for z in (.3, 1.0, 1.7):
        pz.append(caja(PW, 0, z, 2 * PW - .06, .045, .075, hi, .008))
        pz += [bola(k * (2 * PW - .12) / 8 + .06, -.03, z, .026, hi) for k in range(9)]
    pz.append(caño([(PW - PW * math.cos(math.pi * q / 24), 0, PH + PW * math.sin(math.pi * q / 24)) for q in range(25)], .024, hi))
    pz += [caja(2 * PW - .16, -.03, 1.15, .24, .09, .3, hi, .02), aro(2 * PW - .16, -.1, 1.05, .055, .012, hi, (math.pi / 2, 0, 0))]
    grupo(pz, (-PW, FO + .02, 0), 1, (0, 0, -2.05 if abierto else 0))
    # pasillo de atrás
    for s in (-1, 1):
        caja(s * 1.35, FO + 3.2, 1.6, .2, 6, 3.6, ms[1], 0)
    caja(0, FO + 3.2, -.05, 3, 6, .1, ms[2], 0)
    caja(0, FO + 3.2, 3.2, 3, 6, .1, ms[0], 0)
    for q in range(7):
        caja(0, FO + 2.6 + q * .42, .1 + q * .2, 2.4, .44, .2, ms[q % 4], .02)
    # ventanita con barrotes, luna y rayo
    for d in (-.18, 0, .18):
        cil(-1.72 + d, FO - .02, 2.92, .02, .9, hi, n=12)
    for z in (2.72, 3.12):
        cil(-1.72, FO - .02, z, .016, .7, hi, (0, math.pi / 2, 0), n=12)
    if abierto:
        caja(0, FO + 6.2, 2.2, 3.2, .1, 4.4, liso("ffc870", .5, emite=2.2), 0)
        foco((0, FO + 5.6, 3.2), (0, -2.4, 0), 6500, 44, "ffd08a", .5, .3)
        punto((0, FO + 1.8, 2.0), 90, "ffc878", .4)
        caja(-1.72, FO + 1.2, 2.95, 1.2, .1, 1.4, liso("ffcf90", .5, emite=2.5), 0)
        foco((-3.4, FO + 5, 6.0), (-.5, -.6, 0), 1500, 16, "ffd8a0", .4, .15)
    else:
        bola(-2.15, FO + 9, 4.95, .5, liso("fff8e0", .8, emite=5))
        caja(-1.72, FO + 12, 4, 10, .1, 8, liso("2a3a80", .8, emite=.5), 0)
        foco((-3.9, FO + 6, 6.4), (.2, .4, 0), 3000, 13, "9ab8ff", .4, .12)
        antorcha(.0, FO + 2.2, 1.9, .9, 26)
    for s, y in ((1, 2.7), (-1, .3)) if not abierto else ((1, 2.7),):
        antorcha(s * (AN - .16), y, 2.25, 1.15, 62)
        caja(s * (AN - .02), y, 2.05, .3, .07, .07, hi, .01)
    # cadenas
    if not abierto:
        for x, y in ((-1.85, 4.33), (1.75, 4.33)):
            for d in (-.24, .24):
                aro(x + d, y, 2.15, .05, .014, hi, (math.pi / 2, 0, 0))
                cadena([(x + d, y - .04, 2.1), (x + d * 1.05, y - .1, 1.75), (x + d * 1.2, y - .12, 1.42)], 1, hi)
                grillete(x + d * 1.2, y - .13, 1.3, hi, 1.57)
    for s, y0 in ((-1, 1.0), (1, .35)):
        x = s * (AN - .08)
        for d in (0, .45):
            aro(x, y0 + d, 1.75, .055, .015, hi, (0, math.pi / 2, 0))
            if abierto:
                cadena([(x - s * .02, y0 + d, 1.7), (x - s * .05, y0 + d + .02, 1.35), (x - s * .06, y0 + d, 1.12)], 1, hi)
            else:
                cadena([(x - s * .02, y0 + d, 1.7), (x - s * .08, y0 + d, 1.25), (x - s * .14, y0 + d - .03, .95)], 1, hi)
                grillete(x - s * .15, y0 + d - .03, .84, hi, 1.57)
    if abierto:
        # cadenas y grilletes en el piso, piedras caídas y grieta
        for k, (x, y, g) in enumerate(((-.95, .55, .4), (.9, 1.2, 2.2), (-.6, 2.4, 1.2), (.55, -.25, 3.0))):
            cadena([(x + .1 * q * math.cos(g + .35 * q), y + .1 * q * math.sin(g + .35 * q), .03) for q in range(8)], 1, hi)
            t = aro(x, y, .04, .078, .017, hi, (.2, .15, g))
        for k in range(26):
            s = rnd.choice((-1, 1))
            x, y = s * rnd.uniform(1.25, 2.3), rnd.uniform(-1.0, 4.2)
            r = rnd.uniform(.05, .2)
            roca(x, y, r * .5, r, ms[k % 4], k, (1, 1, .8), 3)
        gri = liso("0a0806", 1)
        for x0, sg in ((1.25, 1), (-1.05, -1)):
            p, z = [], 5.0
            x = x0
            while z > 2.6:
                p.append((x, z))
                x += sg * rnd.uniform(-.06, .16)
                z -= rnd.uniform(.12, .22)
            for a, b in zip(p, p[1:]):
                w = .03 + .02 * rnd.random()
                recorte([(a[0] - w, a[1]), (a[0] + w, a[1]), (b[0] + w, b[1]), (b[0] - w, b[1])], gri, (0, FO - .2, 0), 1, .02)
    # paja, banco, jarro, lira y guitarra
    pj = [liso(c, .9) for c in ("c8a050", "a8803a", "e0bc6c")]
    pa_ = [mata(40, .24, .2, m, k, .006, 1.6) for k, m in enumerate(pj)]
    for k in range(60):
        s = rnd.choice((-1, 1))
        copia(pa_[k % 3], (s * rnd.uniform(1.1, 2.2), rnd.uniform(-1.4, 1.6), .01), rnd.uniform(.7, 1.2), (0, 0, k))
    mb = madera("3a2414", "7a5230", "x", .85, 0)
    caja(-1.62, -.6, .42, 1.0, .42, .08, mb, .015)
    for d in (-.4, .4):
        caja(-1.62 + d, -.6, .2, .08, .36, .4, mb, .012)
    lira((-1.5, -.62, .5), .8, (math.radians(-8), 0, .28))
    torno([(.07, 0), (.12, .04), (.19, .18), (.2, .3), (.14, .44), (.07, .5), (.075, .58), (.1, .6)], revoque("8a4a2c", "b06a44", 8, .3), (-1.2, -1.15, 0), esc=.62)
    guitarra((1.22, -1.62, .53), "acustica", "a0602a", 1.42, (math.radians(-12), 0, math.radians(-17)))
    if abierto:
        area((0, -5.4, 3.6), (0, .6, 1.0), 300, 3.0, "ffe6d0", None, False)
        niebla(.017, "ffe2b8", ((0, .6, 2.6), (4.9, 7.8, 5.1)))
    else:
        area((0, -5.4, 3.6), (0, .6, 1.0), 210, 3.0, "e0d0d8", None, False)
        niebla(.022, "c8d4ff", ((0, .6, 2.6), (4.9, 7.8, 5.1)))
    camara(-5.6, 1.45, 1.75, 71)


def calabozo_abierto():
    """la cárcel después del terremoto (Hechos 16)"""
    calabozo(True)
