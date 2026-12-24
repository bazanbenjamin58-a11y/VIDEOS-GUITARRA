def varillas(lineas, g, mat):
    """muchos cañitos en un solo objeto: lista de listas de puntos"""
    cu = bpy.data.curves.new("v", "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = "3D", g, 2
    for pts in lineas:
        sp = cu.splines.new("POLY")
        sp.points.add(len(pts) - 1)
        for p, q in zip(sp.points, pts):
            p.co = (*q, 1)
    o = bpy.data.objects.new("v", cu)
    C.collection.objects.link(o)
    cu.materials.append(mat)
    return o


def eiffel(x, y, h, mat, sem=1, brillos=90):
    """torre de hierro calada, con sus cuatro patas y arcos"""
    per = ((0, .193), (.06, .158), (.12, .127), (.178, .103), (.26, .077), (.36, .054), (.5, .035), (.66, .021), (.85, .0115), (.95, .007))
    pat = ((0, .08), (.178, .047), (.36, .03))

    def inter(t, u):
        for (a, b), (c, d) in zip(t, t[1:]):
            if u <= c:
                return b + (d - b) * (u - a) / (c - a)
        return t[-1][1]
    li, fi = [], []
    us = [0, .045, .09, .134, .178, .224, .27, .315, .36]
    P = lambda sx, sy, a, b, u: (x + sx * a * h, y + sy * b * h, u * h)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for u0, u1 in zip(us, us[1:]):
                o0, o1 = inter(per, u0), inter(per, u1)
                i0, i1 = o0 - inter(pat, u0), o1 - inter(pat, u1)
                for a0, b0, a1, b1 in ((o0, o0, o1, o1), (o0, i0, o1, i1), (i0, o0, i1, o1), (i0, i0, i1, i1)):
                    li.append([P(sx, sy, a0, b0, u0), P(sx, sy, a1, b1, u1)])
                for (a, b), (c, d) in (((o0, o0), (i1, o1)), ((i0, o0), (o1, o1)), ((o0, o0), (o1, i1)), ((o0, i0), (o1, o1)), ((o1, o1), (i1, o1)), ((o1, o1), (o1, i1))):
                    fi.append([P(sx, sy, a, b, u0 if (a, b) != (o1, o1) else u1), P(sx, sy, c, d, u1)])
    vs = [.36 + .59 * k / 17 for k in range(18)]
    for u0, u1 in zip(vs, vs[1:]):
        a, b = inter(per, u0), inter(per, u1)
        for sx, sy, tx, ty in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)):
            li.append([P(sx, sy, a, a, u0), P(sx, sy, b, b, u1)])
            fi += [[P(sx, sy, a, a, u0), P(tx, ty, b, b, u1)], [P(tx, ty, a, a, u0), P(sx, sy, b, b, u1)], [P(sx, sy, b, b, u1), P(tx, ty, b, b, u1)]]
    for s in (-1, 1):
        for r0 in (.108, .118):
            li.append([(x + r0 * h * math.cos(q), y + s * .187 * h * (1 - .35 * math.sin(q)), .012 * h + r0 * 1.12 * h * math.sin(q)) for q in [k * math.pi / 24 for k in range(25)]])
    varillas(li, .0032 * h, mat)
    varillas(fi, .0015 * h, mat)
    for u, e, a in ((.178, .016, 1.1), (.36, .012, 1.16), (.85, .01, 1.7), (.945, .012, 1.4)):
        w = inter(per, u) * a * h
        caja(x, y, u * h, 2 * w, 2 * w, e * h, mat, 0)
    cil(x, y, .975 * h, .003 * h, .06 * h, mat, n=8)
    rnd = random.Random(sem)
    es = liso("ffffff", .5, emite=26)
    for _ in range(brillos):
        u = rnd.random() ** 1.3 * .92
        w = inter(per, u) * h
        s = rnd.choice((-1, 1))
        d = rnd.uniform(.55, 1) if u < .36 else rnd.uniform(-1, 1)
        bola(x + s * w * d, y - w - .05, u * h, rnd.choice((.05, .07, .1)), es)
    bola(x, y - .3, .955 * h, .16, es)


def acordeon(loc, esc=1, rot=(0, 0, 0), color="b01828"):
    """acordeón a piano"""
    cu, ne, bl, cr = liso(color, .15, .1, barniz=1), liso("14100f", .4), liso("fff8ee", .2), liso("e0c070", .2, 1)
    o = [caja(-.2, 0, .24, .15, .2, .46, cu, .03), caja(.2, 0, .24, .15, .2, .46, cu, .03), caja(-.27, -.02, .24, .06, .2, .44, bl, .006)]
    for q in range(13):
        o.append(caja(-.302, -.02, .04 + q * .0335, .004, .2, .0016, ne, 0))
        if q % 7 not in (2, 6):
            o.append(caja(-.305, .02, .057 + q * .0335, .012, .12, .017, ne, .002))
    for q in range(11):
        o.append(caja(-.115 + q * .023, 0, .24, .012, .17 - .02 * (q % 2), .43 - .02 * (q % 2), ne if q % 2 else liso("e8dcc8", .5), .003))
    for q in range(6):
        for w in range(4):
            o.append(bola(.281, -.06 + w * .04, .08 + q * .06, .011, bl))
    for s in (-1, 1):
        o.append(caja(s * .2, -.103, .24, .09, .006, .3, cr, .003))
        for q in range(6):
            o.append(caja(s * .2, -.108, .13 + q * .045, .07, .004, .012, ne, 0))
    return grupo(o, loc, esc, rot)


def paris():
    """calle de París de noche, con café, faroles y la torre iluminada"""
    cielo_degrade([(0, "6a5a90"), (.18, "30407e"), (1, "0a1338")], .85)
    rnd = random.Random(142)
    estrellas(90, 4, 110, 30, 95)
    # adoquines húmedos
    ad = [caja(0, -90, 0, .185, .145, .06, m, .02) for m in (liso("3a3c48", .22, barniz=.5), liso("484a56", .3, barniz=.4), liso("2e303c", .18, barniz=.6))]
    for j in range(-32, 78):
        for i in range(-15, 16):
            copia(ad[rnd.randrange(3)], (i * .2 + (j % 2) * .1, j * .16, -.03 + rnd.uniform(-.008, .008)), 1, (rnd.uniform(-.03, .03), rnd.uniform(-.03, .03), rnd.uniform(-.05, .05)))
    caja(0, 20, -.07, 14, 60, .04, liso("20222c", .25), 0)
    ve = revoque("7a7468", "989284", 4, .2, .5)
    for s in (-1, 1):
        caja(s * 3.35, 14, .05, .75, 40, .14, ve, .03)
    # fachadas haussmann
    lu = [liso(c, .4, emite=e) for c, e in (("ffcf80", 1.7), ("ffe2a8", 1.4), ("ffba60", 1.5))]
    osc, bco, hi = liso("26304a", .1, barniz=.8), liso("f4ecd8", .5), liso("14161c", .4, .6)
    ven = []
    for g in lu + [osc, osc]:
        pz = [caja(0, .02, 0, .84, .1, 1.72, bco, 0), caja(0, -.03, 0, .66, .06, 1.56, g, 0), caja(0, -.07, 0, .035, .03, 1.56, bco, 0), caja(0, -.07, .3, .66, .03, .035, bco, 0), caja(0, -.09, .95, 1.0, .18, .1, bco, 0)]
        pz += [caja(s * .56, -.02, 0, .24, .05, 1.6, liso("8a9ab0", .6), 0) for s in (-1, 1)]
        pz += [varillas([[(-.5, -.2, z), (.5, -.2, z)] for z in (-.86, -.38)] + [[(-.5 + q * .077, -.2, -.86), (-.5 + q * .077 + .03 * (-1) ** q, -.2, -.62), (-.5 + q * .077, -.2, -.38)] for q in range(14)], .009, hi)]
        ven.append(une(pz))
    pi = [revoque("cbb994", "e2d3b0", 1.4, .2), revoque("d4c4a0", "ece0c2", 1.4, .2), revoque("bcae90", "d6c8a8", 1.4, .2)]
    piz = liso("4a566e", .35, .3)
    for s in (-1, 1):
        y = -4.6
        for k in range(9):
            a, h = (4.6, 3.7, 4.2)[k % 3], (9.2, 8.6, 9.8, 9.0)[(k + (s > 0)) % 4]
            xf = s * 3.72
            caja(xf + s * 2, y + a / 2, h / 2, 4, a - .02, h, pi[(k + (s > 0)) % 3], 0)
            for z in (3.05, 5.6, h - .1):
                caja(xf + s * 1.9, y + a / 2, z, 4.1, a, .16, bco, .02)
            me = bpy.data.meshes.new("man")
            X0, X1 = xf, xf + s * .95
            me.from_pydata([(X0, y, h), (X0, y + a, h), (X1, y + a, h + 2.1), (X1, y, h + 2.1), (xf + s * 3, y + a, h + 2.5), (xf + s * 3, y, h + 2.5)], [], [(0, 1, 2, 3), (3, 2, 4, 5), (0, 3, 5), (1, 4, 2)])
            pone(objeto("man", me, (0, 0, 0), (0, 0, 0)), piz)
            for c in (.2, .85):
                caja(xf + s * 2.0, y + a * c, h + 3, .5, .8, 1.4, pi[2], .02)
                for q in range(3):
                    cil(xf + s * 2.0, y + a * c - .25 + q * .25, h + 3.85, .08, .35, liso("b0583a", .7), n=12)
            n = int(a / 1.25)
            for i in range(n):
                yy = y + (i + .5) * a / n
                for z in (4.25, 6.75, 9.0):
                    if z + 1 < h + .3:
                        copia(ven[rnd.choice((0, 1, 2, 0, 3, 4))], (xf, yy, z), 1, (0, 0, -s * math.pi / 2))
                pz = xf + s * .42
                caja(pz, yy, h + .85, .5, .74, 1.15, bco, .02)
                caja(pz - s * .26, yy, h + .85, .02, .52, .86, lu[rnd.randrange(3)] if rnd.random() < .6 else osc, 0)
            # planta baja
            col = ("1c4a3a", "7a1c26", "1c3a6a", "3a2418")[(k + (s > 0) * 2) % 4]
            fr = liso(col, .35, barniz=.6)
            caja(xf - s * .05, y + a / 2, 1.5, .12, a * .9, 2.8, fr, .02)
            for i in range(3):
                caja(xf - s * .12, y + a * (.22 + .28 * i), 1.45, .06, a * .23, 1.9, lu[(k + i) % 3], .01)
                caja(xf - s * .15, y + a * (.22 + .28 * i), 1.45, .04, .035, 1.9, fr, 0)
                caja(xf - s * .15, y + a * (.22 + .28 * i), 1.1, .04, a * .23, .035, fr, 0)
            for i in range(9):
                caja(xf - s * .62, y + a * (.1 + .1 * i), 2.62, 1.15, a * .099, .035, liso(col if i % 2 else "f4ead4", .8), 0, (0, s * .36, 0))
                caja(xf - s * 1.15, y + a * (.1 + .1 * i), 2.34, .02, a * .099, .18, liso(col if i % 2 else "f4ead4", .8), 0)
            y += a
    # torre
    eiffel(.35, 74, 43, liso("ffa838", .4, emite=2.3))
    ar = [hojas(260, 1.5, .5, [liso(c, .8) for c in ("1c3a2c", "284a34", "142c24")], k) for k in range(2)]
    for q in range(26):
        copia(ar[q % 2], (-14 + q * 1.1, 52 + (q % 3) * 2, 1.6 + (q % 4) * .4), rnd.uniform(.8, 1.3), (0, 0, q))
    luna(-11, 100, 47, 3.0, 1.6)
    # faroles
    for s in (-1, 1):
        for k in range(6):
            x, y = s * 2.78, .9 + k * 4.4
            torno([(.17, 0), (.16, .1), (.1, .2), (.12, .32), (.06, .5), (.045, 1.4), (.06, 1.45), (.04, 1.5), (.035, 2.7), (.07, 2.76), (.03, 2.8)], hi, (x, y, .1), n=24)
            caño([(x - .24, y, 2.72), (x + .24, y, 2.72)], .014, hi)
            torno([(.09, 0), (.15, .36)], liso("ffe4b0", .4, emite=5), (x, y, 2.92), n=6)
            torno([(.18, .36), (.1, .48), (.03, .52), (.03, .6), (0, .6)], hi, (x, y, 2.92), n=6)
            punto((x - s * .25, y - .1, 3.05), 70 if k < 3 else 30, "ffc880", .12)
    # columna de afiches
    vd = liso("164a38", .35, .3, barniz=.5)
    x, y = 1.98, 1.75
    torno([(.42, 0), (.42, .22), (.37, .26), (.36, .3), (.36, 2.1), (.42, 2.14), (.46, 2.2), (.46, 2.32), (.36, 2.42), (.3, 2.62), (.16, 2.84), (.05, 2.94), (.04, 3.1), (0, 3.14)], vd, (x, y, .02), n=48)
    for a, c, t in ((-.35, "f0b030", "CONCERT"), (.95, "d84a3a", "MUSIQUE"), (-1.65, "3a78b0", "GUITARE")):
        v = [(x + .368 * math.sin(a + (q / 10 - .5) * 1.1), y - .368 * math.cos(a + (q / 10 - .5) * 1.1), z) for z in (.55, 1.95) for q in range(11)]
        me = bpy.data.meshes.new("af")
        me.from_pydata(v, [], [(q, q + 1, q + 12, q + 11) for q in range(10)])
        pone(objeto("af", me, (0, 0, 0), (0, 0, 0)), liso(c, .6), 0, True)
        letrero(t, x + .39 * math.sin(a), y - .39 * math.cos(a), 1.74, .115, liso("fff6e4", .6), .002, (math.pi / 2, 0, a))
        guitarra((x + .39 * math.sin(a), y - .39 * math.cos(a), 1.02), "acustica", "c0702c", .72, (0, .25, a))
    # café: mesas, sillas y vela
    ma, ro = liso("e8e4dc", .15, barniz=.8), madera("5a2c14", "a85c2c", "z", .4, .5)

    def mesa(x, y, extra=0):
        cil(x, y, .74, .32, .03, ma, n=44)
        aro(x, y, .74, .32, .014, liso("c8a050", .25, 1))
        cil(x, y, .38, .028, .7, hi, n=16)
        for q in range(3):
            a = q * 2.09 + .4
            caño([(x, y, .12), (x + .14 * math.cos(a), y + .14 * math.sin(a), .07), (x + .25 * math.cos(a), y + .25 * math.sin(a), .01)], .016, hi)
        torno([(.035, 0), (.045, .05), (.04, .09)], liso("d83a3a", .1, emite=.6, barniz=1), (x + .1, y + .1, .755), n=24)
        llama(x + .1, y + .1, .78, .09, .014, 2)
        punto((x + .1, y + .05, .95), 6, "ffb060", .04)
        torno([(.03, 0), (.045, .03), (.05, .07)], liso("fffaf0", .2, barniz=.8), (x - .12, y - .1, .77), n=28)
        cil(x - .12, y - .1, .832, .043, .004, liso("3a1c0c", .2), n=24)
        cil(x - .12, y - .1, .762, .085, .008, liso("fffaf0", .2, barniz=.8), n=32)
        cr = liso("d8903c", .45, barniz=.4)
        tubo([(x + .1 + .075 * math.cos(q), y - .15 + .05 * math.sin(q), .785) for q in [.2 + w * .33 for w in range(9)]], [.006, .018, .026, .032, .034, .032, .026, .018, .006], cr, 0, n=14)
    mesa(1.5, -1.0)
    silla((1.9, -.45, 0), -.6, 1, ro, "c03038")
    silla((1.05, -.42, 0), .5, 1, ro, "c03038")
    mesa(-1.75, .9)
    silla((-1.9, 1.5, 0), .1, 1, ro, "c03038")
    silla((-2.25, .6, 0), 1.3, 1, ro, "c03038")
    mesa(-1.85, 3.2)
    silla((-1.95, 3.8, 0), 0, 1, ro, "c03038")
    silla((-1.35, -.95, 0), .35, 1, ro, "c03038")
    acordeon((-1.35, -1.0, .49), 1.12, (0, 0, .3))
    guitarra((1.16, -1.8, .52), "acustica", "b0622a", 1.42, (math.radians(-10), 0, math.radians(-16)))
    ro_ = liso("c8142c", .5)
    for q in range(3):
        for w in range(9):
            a, r_ = w * 2.4, .01 + .004 * w
            bola(-1.05 + q * .1 + r_ * math.cos(a), -1.95 + .05 * q + r_ * math.sin(a), .045 + .003 * w, .022, ro_)
        caño([(-1.05 + q * .1, -1.95 + .05 * q, .03), (-1.3 + q * .05, -1.75 + .03 * q, .02)], .006, liso("2a6a34", .7))
    area((0, -5.6, 4.4), (0, 0, 1.0), 200, 3.4, "ffdcc0", None, False)
    niebla(.006, "ffd8a8", ((0, 8, 4), (7.4, 27, 9)))
    camara(-5.6, 1.45, 1.95, 71)


def corso():
    """corso de carnaval de noche: arcos de luces, papelitos, bombos y fuegos artificiales"""
    cielo_degrade([(0, "5a2a80"), (.25, "2a1a5c"), (1, "0a0c28")], .85)
    rnd = random.Random(144)
    m, nt, b = nuevo("calle")
    b.inputs["Base Color"].default_value = rgb("2a2836")
    t = textura(nt, "ShaderNodeTexNoise", 1.2, Detail=5, Roughness=.6)
    r_ = rampa(nt, t.outputs["Fac"], [(0, "282828"), (.5, "505050"), (1, "b0b0b0")])
    nt.links.new(r_.outputs["Color"], b.inputs["Roughness"])
    b.inputs["Coat Weight"].default_value = .3
    caja(0, 20, -.05, 14, 60, .1, m, 0)
    cc = ("ff3a5a", "ffc820", "30c8f0", "50e070", "ff70d0", "ff8a20", "a060ff")
    pap = [liso(c, .6, emite=.12) for c in cc]
    lu = [liso(c, .3, emite=8) for c in cc]
    # papel picado en el piso y en el aire
    v, f, mi = [], [], []
    for k in range(5200):
        if k < 4300:
            y = -4.6 + 20 * rnd.random() ** 1.6
            x, z = rnd.uniform(-1, 1) * (2.2 + (y + 5.6) * .25), rnd.uniform(.004, .02)
            q = Euler((rnd.uniform(-.35, .35), rnd.uniform(-.35, .35), rnd.uniform(0, 6)))
        else:
            y = rnd.uniform(-2.6, 9)
            x, z = rnd.uniform(-1, 1) * (1.2 + (y + 5.6) * .4), rnd.uniform(.5, 6.5)
            q = Euler((rnd.uniform(0, 6), rnd.uniform(0, 6), rnd.uniform(0, 6)))
        s, i = rnd.uniform(.014, .026), len(v)
        for p in ((-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)):
            w = q.to_matrix() @ Vector(p) * s
            v.append((x + w.x, y + w.y, z + w.z))
        f.append((i, i + 1, i + 2, i + 3))
        mi.append(rnd.randrange(7))
    me = bpy.data.meshes.new("pap")
    me.from_pydata(v, [], f)
    for q in pap:
        me.materials.append(q)
    objeto("pap", me, (0, 0, 0), (0, 0, 0))
    for p, k in zip(me.polygons, mi):
        p.material_index = k
    # casas bajas con balcón
    ca = [revoque(a, b_, 2, .2) for a, b_ in (("d86a5a", "f08a74"), ("e8b84a", "f8d074"), ("5aa0c0", "7cc0dc"), ("9a7ac0", "b898dc"), ("6ab088", "8cd0a8"))]
    bl, hi, win = liso("f8f0e0", .5), liso("16161c", .4, .6), liso("ffd080", .4, emite=1.6)
    for s in (-1, 1):
        y = -4.4
        for k in range(8):
            a, h = (3.4, 4.2, 3.0)[k % 3], (4.3, 5.0, 3.9, 4.7)[(k + (s > 0)) % 4]
            xf = s * 3.7
            caja(xf + s * 1.5, y + a / 2, h / 2, 3, a - .02, h, ca[(k * 2 + (s > 0)) % 5], 0)
            caja(xf + s * 1.4, y + a / 2, h, 3.1, a, .22, bl, .03)
            caja(xf + s * 1.45, y + a / 2, h + .32, 2.95, a - .1, .42, ca[(k * 2 + (s > 0)) % 5], .02)
            for c in (.27, .73):
                for z, hh in ((1.25, 2.1), (3.2, 1.5)):
                    if z + hh / 2 < h - .2:
                        caja(xf - s * .02, y + a * c, z, .08, .98, hh + .16, bl, .01)
                        caja(xf - s * .05, y + a * c, z, .06, .82, hh, win if rnd.random() < .8 else liso("3a2a4a", .3), .01)
                        caja(xf - s * .09, y + a * c, z, .03, .04, hh, bl, 0)
                        if z > 2:
                            varillas([[(xf - s * .36, y + a * c - .55 + .11 * q, z - .75), (xf - s * .36, y + a * c - .55 + .11 * q, z - .2)] for q in range(11)] + [[(xf, y + a * c - .55, z - .2), (xf - s * .36, y + a * c - .55, z - .2), (xf - s * .36, y + a * c + .55, z - .2), (xf, y + a * c + .55, z - .2)]], .012, hi)
            y += a
    # arcos de luces que cruzan la calle
    for k, y in enumerate((2.6, 7.2, 12, 17, 22.5)):
        c1, c2 = lu[(k * 2) % 7], lu[(k * 2 + 1) % 7]
        for R_, m_ in ((2.75, c1), (2.55, c2)):
            caño([(R_ * math.cos(math.pi * q / 30), y, 3.0 + R_ * .8 * math.sin(math.pi * q / 30)) for q in range(31)], .03, m_)
        for s in (-1, 1):
            for d, m_ in ((2.75, c1), (2.55, c2)):
                caño([(s * d, y, 0), (s * d, y, 3.0)], .03, m_)
            for q in range(6):
                aro(s * 2.65, y - .02, .4 + q * .5, .07, .014, lu[(q + k) % 7], (math.pi / 2, 0, 0))
        for q in range(13):
            a = math.pi * (q + .5) / 13
            x, z = 2.18 * math.cos(a), 3.0 + 1.76 * math.sin(a)
            if q % 2:
                p = []
                for w in range(10):
                    rr = .17 if w % 2 == 0 else .07
                    p.append((x + rr * math.sin(w * math.pi / 5), y - .02, z + rr * math.cos(w * math.pi / 5)))
                caño(p, .014, lu[(q + k) % 7], True)
            else:
                caño([(x + .018 * w * math.cos(w * .75 + a), y - .02, z + .018 * w * math.sin(w * .75 + a)) for w in range(12)], .012, lu[(q + k + 3) % 7])
        punto((0, y - .6, 4.2), 60, cc[(k * 2) % 7], .4)
    caja(0, 2.5, 5.62, 3.1, .1, .74, liso("1a1036", .4), .04)
    letrero("CARNAVAL", 0, 2.42, 5.6, .56, liso("ffe060", .3, emite=6), .02)
    for q in range(34):
        u = q / 34 * 7.68
        x, z = (-1.55 + u, .37) if u < 3.1 else (1.55, .37 - (u - 3.1)) if u < 3.84 else (1.55 - (u - 3.84), -.37) if u < 6.94 else (-1.55, -.37 + (u - 6.94))
        bola(x, 2.43, 5.62 + z, .035, lu[q % 7])
    for k, (y, z) in enumerate(((-.6, 5.2), (.8, 5.7), (5, 6.0), (9.5, 6.2))):
        for q in range(3):
            c = cc[(k + q * 2) % 7]
            bombitas((-3.6, y + q * .3, z), (3.6, y + q * .3, z + .1 * q), .8 + .25 * q, 15, c, 9)
    # público a los costados
    piel, ropa = ("e8b48c", "c08a60", "8a5a3a", "f0c8a4"), cc
    gen = []
    for k in range(9):
        cl = liso(ropa[k % 7], .7)
        pz = [torno([(0, .62), (.09, .6), (.19, .52), (.21, .3), (.15, 0), (.13, -.6)], cl, n=14), bola(0, 0, .78, .115, liso(piel[k % 4], .6), (1, 1, 1.12)), bola(0, .025, .83, .118, liso(("1a100a", "4a2a14", "8a5a28")[k % 3], .9), (1.03, 1, .85))]
        if k % 3 == 0:
            pz.append(torno([(.2, .87), (.12, .88), (.11, 1.16), (0, 1.17)], liso(ropa[(k + 3) % 7], .35, .4), n=20))
        elif k % 3 == 1:
            pz.append(torno([(.11, .88), (0, 1.22)], liso(ropa[(k + 2) % 7], .5), n=16))
        for s in (-1, 1):
            if (k + (s > 0)) % 2:
                pz.append(tubo([(s * .19, 0, .5), (s * .3, -.02, .68), (s * .26, -.04, .95)], [.05, .045, .04], cl, n=8))
                pz.append(bola(s * .26, -.04, 1.0, .05, liso(piel[k % 4], .6)))
        gen.append(une(pz))
    for s in (-1, 1):
        for fila in range(2):
            y = .9 + fila * .2
            while y < 24:
                copia(gen[rnd.randrange(9)], (s * (2.95 + fila * .42), y, .62 + .12 * fila + rnd.uniform(-.05, .06)), rnd.uniform(.95, 1.08), (0, 0, s * -1.2 + rnd.uniform(-.3, .3)))
                y += rnd.uniform(.42, .56)
        va = liso("e8e8f0", .3, .8)
        varillas([[(s * 2.62, -1, z), (s * 2.62, 24, z)] for z in (.25, .95)] + [[(s * 2.62, -1 + q * .3, .25), (s * 2.62, -1 + q * .3, .95)] for q in range(84)], .016, va)
    # fuegos artificiales
    for x, y, z, r, c in ((-11, 60, 31, 6.5, 1), (9, 62, 37, 7.5, 4), (1.5, 66, 46, 6, 2)):
        for q in range(60):
            a, e = q * 2.39996, math.asin(1 - 2 * (q + .5) / 60)
            d = Vector((math.cos(e) * math.cos(a), math.cos(e) * math.sin(a) * .3, math.sin(e)))
            pts = [(x + d.x * r * u, y + d.y * r * u, z + d.z * r * u - .9 * u * u) for u in (.35, .6, .82, 1)]
            caño(pts, .045, lu[c])
            bola(*pts[-1], .13, liso("fffbe0", .3, emite=14))
    # bombo con platillo, tambores, galera y guitarra
    cr, or_ = liso("e0e0e8", .15, 1), liso("e8b840", .2, 1)
    bx, by, bz = 1.24, -1.7, .4
    pz = [cil(0, 0, 0, .39, .34, liso("d82040", .3, .2, barniz=.8), (math.pi / 2, 0, 0), .01, n=56)]
    for s in (-1, 1):
        pz += [aro(0, s * .17, 0, .39, .022, or_, (math.pi / 2, 0, 0)), cil(0, s * .172, 0, .372, .01, liso("fff6e6", .5), (math.pi / 2, 0, 0), 0, n=56)]
    for q in range(12):
        a = q * math.pi / 6
        pz.append(caño([(.4 * math.cos(a), -.17, .4 * math.sin(a)), (.4 * math.cos(a + .26), .17, .4 * math.sin(a + .26)), (.4 * math.cos(a + .52), -.17, .4 * math.sin(a + .52))], .007, liso("f8f0dc", .7)))
    pz.append(recorte([((.2 if w % 2 == 0 else .085) * math.sin(w * math.pi / 5), (.2 if w % 2 == 0 else .085) * math.cos(w * math.pi / 5)) for w in range(10)], liso("30b0f0", .4), (0, -.182, 0), 1.15, .003))
    pz += [cil(0, 0, .46, .02, .14, cr, n=14), torno([(.24, -.012), (.12, .004), (.05, .03), (0, .036)], or_, (0, 0, .52), n=48)]
    grupo(pz, (bx, by, bz + .02), 1.02, (0, 0, -.35))
    for q in range(9):
        a = q * .7
        caño([(bx - .3 + .02 * q, by - .32 - .012 * w, .03 + .0 * w) if w == 0 else (bx - .3 + .02 * q + .06 * math.sin(w * .8 + q), by - .32 - .05 * w, .02) for w in range(6)], .01, pap[q % 7]) if q < 5 else None
    gl = liso("7a20c0", .3, .5, barniz=.7)
    torno([(.24, .012), (.235, 0), (.15, .006), (.145, .01), (.165, .32), (.155, .335), (0, .335)], gl, (.78, -2.15, 0), (0, 0, 0), n=48)
    torno([(.151, .02), (.156, .085)], liso("ffd030", .25, .6), (.78, -2.15, 0), n=48)
    for q in range(16):
        a = q * 2.4
        bola(.78 + .165 * math.cos(a), -2.15 + .165 * math.sin(a), .12 + .012 * q, .012, or_)
    for x, y, r, h, c in ((-1.7, -.75, .2, .86, "2a78d0"), (-1.28, -.5, .16, .8, "e8a020"), (-1.98, -.3, .25, .9, "d83a3a")):
        torno([(r * .72, 0), (r * 1.12, h * .55), (r, h)], liso(c, .35, barniz=.6), (x, y, 0), n=40)
        for u in (.12, .5, .86):
            aro(x, y, h * u, r * (.72 + .74 * u if u < .55 else 1.1 - .16 * (u - .55)), .012, or_)
        cil(x, y, h, r * .98, .02, revoque("e8d8b8", "fff4dc", 6, .3), n=40)
    guitarra((-1.12, -1.8, .52), "acustica", "c06a28", 1.42, (math.radians(-10), 0, math.radians(17)))
    # serpentinas colgando
    for q in range(15):
        x, y, z = rnd.uniform(-2.6, 2.6), rnd.uniform(-.6, 5), rnd.uniform(4.6, 5.8)
        n = 40
        caño([(x + .07 * math.cos(w * .8) * (1 + w / 60), y + .07 * math.sin(w * .8), z - w * .035) for w in range(n)], .009, pap[q % 7])
    area((0, -5.6, 4.4), (0, 0, 1.0), 250, 3.4, "ffe0d0", None, False)
    camara(-5.6, 1.45, 1.95, 71)


def saxo(loc, esc=1, rot=(0, 0, 0)):
    """saxo alto dorado de ~1 de alto"""
    oro, ne, na = liso("e8a828", .16, 1), liso("14100e", .3, barniz=.6), liso("fff8ea", .2)
    pt = [(.2, 0, .98), (.12, 0, 1.0), (.05, 0, .985), (.0, 0, .92), (0, 0, .8), (0, 0, .6), (0, 0, .4), (0, 0, .22), (.02, 0, .12), (.08, 0, .055), (.16, 0, .05), (.225, 0, .1), (.25, 0, .2), (.262, 0, .32), (.28, 0, .42), (.31, 0, .5)]
    ra = [.013, .017, .021, .025, .03, .037, .045, .054, .06, .064, .067, .07, .076, .086, .108, .15]
    o = [tubo(pt, ra, oro, n=36, cerrar=False)]
    o.append(tubo([(.33, 0, .985), (.27, 0, .985), (.19, 0, .98)], [.008, .016, .017], ne, n=16))
    a = (Vector(pt[-1]) - Vector(pt[-2])).normalized()
    ar = aro(pt[-1][0], 0, pt[-1][2], .15, .009, oro)
    ar.rotation_euler = a.to_track_quat("Z", "Y").to_euler()
    o.append(ar)
    for k in range(9):
        z = .76 - k * .062
        r = .032 + k * .0022
        o.append(cil(0, -r - .012 - .01 * (k / 9), z, .02 + .0014 * k, .012, oro, (math.pi / 2, 0, 0), .003, n=24))
        o.append(cil(0, -r - .02 - .01 * (k / 9), z, .012, .008, na, (math.pi / 2, 0, 0), .002, n=20))
    for s in (-1, 1):
        o.append(caño([(s * .035, -.02, .82), (s * .05, -.03, .55), (s * .062, -.03, .25)], .005, oro))
    for z in (.3, .4):
        o.append(cil(.272 + (z - .3) * .2, -.1, z - .02, .034, .014, oro, (math.pi / 2, 0, 0), .003, n=28))
    o.append(caño([(.05, 0, .3), (.19, 0, .3)], .008, oro))
    return grupo(o, loc, esc, rot)


def plaza_belga():
    """plaza europea con casas de frentes escalonados, torre, fuente y un saxo gigante de escultura"""
    cielo_degrade([(0, "fff0d8"), (.2, "c0dcf4"), (.5, "68aef0"), (1, "2a70d4")], 1.0)
    rnd = random.Random(145)
    ad = [caja(0, -90, 0, .185, .145, .06, revoque(a, b, 8, .2, .6), .02) for a, b in (("8a8478", "a8a294"), ("9a9488", "b8b2a4"), ("7a746a", "989286"))]
    for j in range(-32, 74):
        for i in range(-17, 18):
            copia(ad[rnd.randrange(3)], (i * .2 + (j % 2) * .1, j * .16, -.03 + rnd.uniform(-.008, .008)), 1, (rnd.uniform(-.03, .03), rnd.uniform(-.03, .03), rnd.uniform(-.05, .05)))
    caja(0, 14, -.06, 34, 40, .04, revoque("8a8478", "aaa496", 6, .3), 0)
    bl, vid = liso("fbf6ea", .5), liso("5a7a98", .08, barniz=1)
    teja, oro = madera("7a3420", "b85a38", "z", .8, 0, 2), liso("e0b040", .25, 1)

    def casa(x, y, a, h, col, tipo, ang=0, sem=0):
        r2 = random.Random(sem)
        m = revoque(col, "%02x%02x%02x" % tuple(min(255, int(int(col[i:i + 2], 16) * 1.12)) for i in (0, 2, 4)), 3, .15, .8)
        H = a * .62
        if tipo == 0:
            n = 5
            p = [(-a / 2, 0), (-a / 2, h)]
            for k in range(n):
                xx, zz = -a / 2 + (k + 1) * a / 2 / (n + .6), h + (k + 1) * H / n
                p += [(-a / 2 + k * a / 2 / (n + .6), zz), (xx, zz)]
            p += [(-q, z) for q, z in reversed(p)]
        elif tipo == 1:
            p = [(-a / 2, 0), (-a / 2, h), (-a * .46, h + .1 * H), (-a * .34, h + .2 * H), (-a * .28, h + .42 * H), (-a * .3, h + .56 * H), (-a * .2, h + .62 * H), (-a * .17, h + .86 * H), (-a * .1, h + .98 * H), (0, h + 1.05 * H)]
            p += [(-q, z) for q, z in reversed(p[:-1])]
        else:
            p = [(-a / 2, 0), (-a / 2, h), (0, h + H * 1.05), (a / 2, h), (a / 2, 0)]
        pz = [recorte(p, m, (0, 0, 0), 1, .3)]
        # borde claro del frontón
        bo = [q for q in p if q[1] >= h - .01]
        pz.append(caño([(q, -.02, z) for q, z in bo], .06, bl))
        me = bpy.data.meshes.new("tj")
        me.from_pydata([(-a / 2, .25, h), (a / 2, .25, h), (0, .25, h + H * .92), (-a / 2, 4, h), (a / 2, 4, h), (0, 4, h + H * .92)], [], [(0, 2, 5, 3), (1, 4, 5, 2)])
        pz.append(pone(objeto("tj", me, (0, 0, 0), (0, 0, 0)), teja))
        pz.append(caja(0, 2.1, h / 2, a, 3.8, h, m, 0))
        n = 3 if a > 2.3 else 2
        z = 3.0
        while z < h - .6:
            for i in range(n):
                xx = (i - (n - 1) / 2) * a / (n + .25)
                pz += [caja(xx, -.03, z, .56, .08, 1.06, bl, .01), caja(xx, -.06, z, .44, .05, .94, vid, 0), caja(xx, -.09, z, .03, .03, .94, bl, 0), caja(xx, -.09, z + .12, .44, .03, .03, bl, 0)]
                if r2.random() < .55:
                    pz.append(caja(xx, -.2, z - .6, .56, .16, .13, teja, .01))
                    for w in range(6):
                        pz.append(bola(xx - .23 + w * .092, -.22 + r2.uniform(-.04, .04), z - .5 + r2.uniform(-.02, .04), .055, fl[r2.randrange(4)]))
            z += 1.5
        pz += [caja(0, -.04, h + H * .32, .5, .08, .72, bl, .01), caja(0, -.07, h + H * .32, .38, .05, .6, vid, 0)]
        c2 = ("2a5a48", "8a2430", "2a4a7a", "4a3020")[sem % 4]
        fr = liso(c2, .4, barniz=.4)
        pz += [caja(0, -.05, 1.1, a * .9, .12, 2.2, fr, .02), caja(-a * .2, -.12, 1.15, a * .42, .05, 1.5, liso("ffe0a8", .3, emite=.5), 0), caja(a * .26, -.12, 1.0, a * .24, .05, 1.9, liso(c2, .3, barniz=.7), .02), caja(-a * .2, -.15, 1.15, .035, .03, 1.5, bl, 0)]
        for w in range(8):
            pz.append(caja(-a * .4 + w * a * .114, -.5, 2.28, a * .113, .95, .03, liso(c2 if w % 2 else "f8f0dc", .8), 0, (.36, 0, 0)))
        return grupo(pz, (x, y, 0), 1, (0, 0, ang))
    fl = [liso(c, .6) for c in ("f04a6a", "ffd040", "f8f8f8", "e858b0")]
    cols = ("d8a058", "c86a4a", "e8c878", "a8b8a0", "d88a6a", "f0dcb0", "b85040", "c8a878")
    x = -8.3
    for k in range(7):
        a = (2.5, 2.2, 2.7, 2.3, 2.6)[k % 5]
        if k == 3:
            x += .15
        casa(x + a / 2, 13.5, a - .03, (6.0, 6.9, 5.6, 7.2, 6.4)[k % 5], cols[k % 8], k % 3, 0, k)
        x += a
    for s in (-1, 1):
        for k in range(3):
            casa(s * 5.0, 1.6 + k * 2.7 + (1.3 if s > 0 else 1.3), 2.64, (5.8, 6.8, 6.0)[(k + (s > 0)) % 3], cols[(k * 3 + 2 + (s > 0)) % 8], (k + (s > 0)) % 3, s * -math.pi / 2, 9 + k + 4 * (s > 0))
    # torre del ayuntamiento
    pi, ga = revoque("c8b48c", "e4d4b0", 2, .3), liso("5a6a72", .4, .4)
    tx, ty = 1.0, 24
    caja(tx, ty, 6.5, 3.0, 3.0, 13, pi, .04)
    for z in (6.5, 9.5, 12.9):
        caja(tx, ty, z, 3.3, 3.3, .24, bl, .03)
    for z in (4.6, 8, 11.2):
        for d in (-.75, 0, .75):
            caja(tx + d, ty - 1.52, z, .42, .08, 1.7, liso("3a4450", .3), .02)
            cil(tx + d, ty - 1.52, z + .85, .21, .08, liso("3a4450", .3), (math.pi / 2, 0, 0), 0, n=20)
    cil(tx, ty - 1.62, 11.35, .92, .1, bl, (math.pi / 2, 0, 0), .02, n=48)
    cil(tx, ty - 1.68, 11.35, .78, .06, liso("24344a", .4), (math.pi / 2, 0, 0), 0, n=48)
    for q in range(12):
        a = q * math.pi / 6
        caja(tx + .64 * math.sin(a), ty - 1.73, 11.35 + .64 * math.cos(a), .05, .03, .15, oro, 0, (0, a, 0))
    caja(tx + .13, ty - 1.75, 11.52, .06, .03, .44, oro, 0, (0, .65, 0))
    caja(tx - .2, ty - 1.75, 11.45, .05, .03, .58, oro, 0, (0, -1.1, 0))
    for sx in (-1, 1):
        for sy in (-1, 1):
            torno([(.34, 13), (.34, 14.6), (.44, 14.7), (0, 16.6)], pi, (tx + sx * 1.35, ty + sy * 1.35, 0), n=8)
    torno([(1.25, 13), (1.25, 15.6), (1.45, 15.8), (.9, 17.4), (.35, 21), (.05, 24), (0, 24)], ga, (tx, ty, 0), n=8)
    bola(tx, ty, 24, .2, oro)
    # fuente
    pd = revoque("a89c88", "c8bca6", 5, .3)
    torno([(1.35, 0), (1.35, .42), (1.42, .46), (1.42, .56), (1.22, .56), (1.2, .1)], pd, (-.7, 6.2, 0), n=48)
    cil(-.7, 6.2, .42, 1.22, .05, liso("3a90b8", .05, barniz=1), n=48, bisel=0)
    torno([(.3, 0), (.2, .3), (.16, .9), (.3, 1.1), (.72, 1.2), (.74, 1.28), (.2, 1.24), (.12, 1.6), (.2, 1.75), (.4, 1.82), (.41, 1.88), (.08, 1.86), (.06, 2.1), (0, 2.14)], pd, (-.7, 6.2, .1), n=40)
    ag = liso("e8f6ff", .1, emite=.25)
    varillas([[(-.7 + rr * u * math.cos(a), 6.2 + rr * u * math.sin(a), z0 + .3 * math.sin(math.pi * min(1, u * 1.0)) - (z0 - z1) * u * u) for u in [w / 9 for w in range(10)]] for rr, z0, z1, n in ((.6, 2.25, 1.35, 12), (1.05, 1.36, .5, 18)) for a in [q * 2 * math.pi / n for q in range(n)]], .012, ag)
    # escultura de saxo sobre pedestal
    cil(1.72, .6, .3, .52, .6, pd, n=8, bisel=.03)
    cil(1.72, .6, .63, .44, .08, pd, n=8, bisel=.02)
    saxo((1.6, .6, .68), 2.25, (0, .08, -.25))
    letrero("MÚSICA", 1.72, .062, .32, .105, oro, .012)
    # sombrillas, mesas y canteros
    for x, y, c in ((-2.45, 1.9, "d8403a"), (-2.9, 4.4, "f0b030"), (2.95, 3.7, "3a8ac0")):
        f1, f2 = tela(c, None, 60), tela("fff6e6", None, 60)
        for q in range(8):
            a0, a1 = q * math.pi / 4, (q + 1) * math.pi / 4
            me = bpy.data.meshes.new("so")
            me.from_pydata([(0, 0, 2.75), (1.05 * math.cos(a0), 1.05 * math.sin(a0), 2.3), (1.05 * math.cos(a1), 1.05 * math.sin(a1), 2.3), (1.05 * math.cos(a1), 1.05 * math.sin(a1), 2.14), (1.05 * math.cos(a0), 1.05 * math.sin(a0), 2.14)], [], [(0, 1, 2), (1, 4, 3, 2)])
            pone(objeto("so", me, (x, y, 0), (0, 0, 0)), f1 if q % 2 else f2)
        cil(x, y, 1.4, .025, 2.8, bl, n=14)
        cil(x, y, .73, .42, .03, bl, n=40)
        silla((x + .62, y - .2, 0), -1.4)
        silla((x - .55, y + .3, 0), 1.5)
    ve = [liso(c, .7) for c in ("3a7a34", "56a040", "2c6030")]
    ma = hojas(200, .22, .09, ve, 5)
    for q, (x, y, s) in enumerate(((-1.72, -.3, 1.15), (-2.1, .5, 1.0), (2.35, -.35, 1.05), (.85, 5.2, 1.0), (-2.3, 5.2, 1.0))):
        torno([(.2, 0), (.26, .3), (.3, .3), (.3, .38), (.24, .38)], teja, (x, y, 0), esc=s, n=36)
        copia(ma, (x, y, .56 * s), 1.3 * s, (0, 0, q))
        for w in range(26):
            a, r_ = w * 2.4, .28 * math.sqrt(w / 26)
            bola(x + r_ * math.cos(a) * s, y + r_ * math.sin(a) * s, (.78 - r_ * .5 + rnd.uniform(-.04, .04)) * s, .045, fl[(q + w % 2) % 4])
    guitarra((-1.14, -1.8, .52), "acustica", "b8682a", 1.42, (math.radians(-10), 0, math.radians(17)))
    # palomas
    pg, pb = liso("8a94a8", .6), liso("e8ecf4", .6)
    for x, y, a, m_ in ((.95, -1.7, .6, pg), (1.32, -1.35, 2.4, pb), (.62, .4, -.8, pg), (-.5, 1.6, 1.9, pg), (.3, 2.4, .4, pb)):
        pz = [bola(0, 0, .1, .08, m_, (1.45, .8, .85)), bola(.1, 0, .19, .042, m_), recorte([(-.06, 0), (-.24, .02), (-.24, -.03), (-.06, -.05)], m_, (0, -.02, .11), 1, .04), caño([(.138, 0, .19), (.165, 0, .183)], .007, liso("f0a030", .5)), bola(.12, -.035, .2, .007, liso("101010", .3))]
        pz += [caño([(.01, d, .05), (.015, d, 0)], .006, liso("e06a50", .5)) for d in (-.03, .03)]
        grupo(pz, (x, y, 0), 1.2, (0, 0, a))
    nube3d(-13, 80, 33, 4.2, 3)
    nube3d(12, 82, 42, 4.6, 6)
    sol((48, 0, -40), 4.2, "fff0d0", .012)
    area((0, -5.6, 4.6), (0, 0, 1.0), 230, 3.4, "fff2e0", None, False)
    camara(-5.6, 1.5, 1.95, 71)


def metronomo(loc, esc=1, rot=(0, 0, 0), ang=.35, mad=None):
    """metrónomo de pirámide, ~0.24 de alto"""
    m = mad or madera("5a2410", "a85428", "z", .3, .7, 4)
    oro, cr = liso("e0b050", .22, 1), liso("e4e4ea", .15, 1)
    a, b, h = .065, .032, .23
    me = bpy.data.meshes.new("met")
    v = [(-a, -a, 0), (a, -a, 0), (a, a, 0), (-a, a, 0), (-b, -b, h), (b, -b, h), (b, b, h), (-b, b, h), (0, 0, h + .022)]
    me.from_pydata(v, [], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 8), (5, 6, 8), (6, 7, 8), (7, 4, 8), (3, 2, 1, 0)])
    o = [pone(objeto("met", me, (0, 0, 0), (0, 0, 0)), m, .003), caja(0, 0, .006, .15, .15, .016, m, .004)]
    k = math.atan((a - b) / h)
    o.append(caja(0, -.0525 + .0005, .125, .056, .004, .17, liso("f8ecd0", .5), .001, (-k, 0, 0)))
    for q in range(8):
        o.append(caja(-.012 if q % 2 else .012, -.057 + .0021 * q - .0035, .062 + q * .018, .014, .002, .0022, liso("2a1a10", .6), 0, (-k, 0, 0)))
    p = [caja(0, 0, .095, .005, .003, .19, cr, .001), caja(0, -.002, .135, .026, .008, .02, oro, .003)]
    o.append(grupo(p, (0, -.071, .035), 1, (-k * .8, ang, 0)))
    for s in (-1, 1):
        for t in (-1, 1):
            o.append(cil(s * .06, t * .06, -.004, .01, .012, oro, n=14))
    return grupo(o, loc, esc, rot)


def engranaje(x, y, z, r, n, mat, giro=0, g=.05):
    p = []
    for k in range(n):
        for u, rr in ((-.28, r), (-.17, r * 1.13), (.17, r * 1.13), (.28, r)):
            a = giro + 2 * math.pi * (k + u) / n
            p.append((rr * math.cos(a), rr * math.sin(a), 1))
    hu = [[((r * .8 if q in (0, 1, 2, 3, 4) else r * .3) * math.cos(giro + w * math.pi / 2.5 + a), (r * .8 if q in (0, 1, 2, 3, 4) else r * .3) * math.sin(giro + w * math.pi / 2.5 + a)) for q, a in ((0, .14), (1, .39), (2, .63), (3, .87), (4, 1.11), (5, .95), (6, .63), (7, .3))] for w in range(5)]
    o = silueta(p, g, mat, .006, hu)
    o.location = (x, y, z)
    c = cil(x, y - g / 2 - .01, z, r * .13, .05, liso("8a5a28", .3, 1), (math.pi / 2, 0, 0), .006, n=28)
    return o


def relojeria():
    """taller de relojero lleno de relojes, engranajes gigantes y metrónomos"""
    cielo("ffd8a0", .42)
    rnd = random.Random(146)
    piso_tablas(madera("3a1e10", "8a5430", "y", .35, .4))
    pa = revoque("1c4a44", "28605a", 2, .1)
    caja(0, .7, 2.8, 6.4, .2, 5.7, pa, 0)
    zoc = madera("2a140a", "6e3e20", "z", .4, .4)
    for q in range(12):
        caja(-2.42 + q * .44, .58, .6, .42, .05, 1.2, zoc, .012)
        caja(-2.42 + q * .44, .54, .6, .28, .03, .9, zoc, .012)
    caja(0, .54, 1.22, 5.6, .12, .07, zoc, .015)
    for s in (-1, 1):
        caja(s * 2.5, -2.6, 2.8, .1, 6.8, 5.7, pa, 0)
    caja(0, -2.6, 5.35, 6, 7, .1, madera("3a1e10", "7a4a2a", "x", .6, .1), 0)
    for q in range(4):
        caja(0, -.2 - q * 1.5, 5.2, 5.2, .2, .22, madera("2a140a", "5e341a", "x", .5, .2), .02)
    lat, bro, cob = liso("f0b840", .32, .7), liso("d08c3c", .36, .6), liso("e07a40", .36, .6)
    # engranajes gigantes en la pared de arriba
    for x, z, r, n, m, g in ((-1.35, 4.25, .74, 22, bro, 0), (-.18, 4.62, .42, 13, lat, .1), (.62, 4.08, .52, 16, cob, .05), (1.62, 4.42, .58, 18, lat, .12), (-2.18, 3.35, .4, 12, cob, 0), (2.18, 3.52, .36, 11, bro, .1), (-.62, 3.68, .3, 10, lat, .2)):
        engranaje(x, .5 - .03 * (m is lat), z, r, n, m, g, .06)

    # relojes de pared
    def reloj(x, z, r, marco, cara, hh, mm):
        y = .56
        cil(x, y, z, r, .09, marco, (math.pi / 2, 0, 0), .015, n=56)
        cil(x, y - .045, z, r * .86, .01, cara, (math.pi / 2, 0, 0), 0, n=56)
        aro(x, y - .05, z, r * .87, r * .035, lat, (math.pi / 2, 0, 0))
        ne = liso("1a120c", .4)
        for q in range(12):
            a = q * math.pi / 6
            caja(x + r * .7 * math.sin(a), y - .055, z + r * .7 * math.cos(a), r * (.07 if q % 3 == 0 else .03), .006, r * (.18 if q % 3 == 0 else .1), ne, 0, (0, a, 0))
        for a, l, w in ((hh * math.pi / 6, .42, .06), (mm * math.pi / 30, .62, .04)):
            caja(x + r * l / 2 * math.sin(a), y - .062, z + r * l / 2 * math.cos(a), r * w, .006, r * l, ne, 0, (0, a, 0))
        cil(x, y - .066, z, r * .06, .012, lat, (math.pi / 2, 0, 0), 0, n=20)
    cre, bla, az = liso("f8ecd0", .5), liso("fffdf6", .4), liso("c8e0e8", .4)
    for x, z, r, m, c, hh, mm in ((-1.95, 2.62, .3, zoc, cre, 10.1, 8), (-1.28, 3.02, .24, lat, bla, 3.4, 26), (-.72, 2.72, .2, liso("a82a2a", .3, barniz=.7), cre, 7.8, 48), (.02, 3.12, .32, zoc, cre, 1.9, 53), (.72, 2.76, .19, cob, az, 5.2, 14), (1.22, 3.18, .25, liso("2a5a8a", .3, barniz=.7), bla, 11.6, 36), (1.9, 2.72, .31, lat, cre, 8.7, 41)):
        reloj(x, z, r, m, c, hh, mm)
    # reloj cucú
    cu, ho = madera("4a2412", "8e5228", "z", .6, .1), liso("3a6a30", .6)
    pz = [recorte([(-.2, 0), (.2, 0), (.2, .34), (0, .56), (-.2, .34)], cu, (0, -.1, 0), 1, .16)]
    for s in (-1, 1):
        pz.append(caja(s * .14, -.1, .46, .4, .26, .035, cu, .008, (0, s * .83, 0)))
        for q in range(5):
            h_ = bola(s * (.25 - .01 * q), -.12, .04 + q * .08, .05, ho, (.5, .4, 1.1))
            h_.rotation_euler = (0, s * .6, 0)
            pz.append(h_)
        pz += [caño([(s * .08, -.02, 0), (s * .08, -.02, -.42 - .12 * (s > 0))], .003, lat), torno([(0, -.09), (.022, -.08), (.028, 0), (.016, .07), (0, .08)], cu, (s * .08, -.02, -.48 - .12 * (s > 0)), n=16)]
    pz += [cil(0, -.12, .17, .12, .02, cre, (math.pi / 2, 0, 0), .003, n=36), caja(.02, -.135, .2, .012, .004, .07, zoc, 0, (0, .4, 0)), caja(-.03, -.135, .16, .01, .004, .08, zoc, 0, (0, -1.1, 0)), cil(0, -.11, .38, .05, .02, liso("1a0e08", .8), (math.pi / 2, 0, 0), 0, n=24), bola(0, -.15, .38, .032, liso("f0c030", .5)), caño([(0, -.18, .38), (0, -.21, .375)], .008, liso("e8602a", .5))]
    pz += [caño([(0, -.03, 0), (.05, -.03, -.3)], .004, lat), cil(.052, -.03, -.33, .05, .008, lat, (math.pi / 2, 0, 0), .002, n=30)]
    grupo(pz, (.0, .56, 2.05), 1.12)
    # reloj de pie
    x, y = -1.92, -.1
    caja(x, y, .2, .62, .4, .4, cu, .02)
    caja(x, y, 1.15, .5, .32, 1.55, cu, .02)
    caja(x, y - .165, 1.15, .34, .02, 1.3, liso("2a1a12", .3), .005)
    caja(x, y, 2.18, .64, .4, .56, cu, .02)
    recorte([(-.36, 0), (.36, 0), (.3, .1), (.12, .13), (0, .24), (-.12, .13), (-.3, .1)], cu, (x, y - .2, 2.46), 1, .4)
    cil(x, y - .205, 2.18, .22, .02, cre, (math.pi / 2, 0, 0), .004, n=48)
    aro(x, y - .215, 2.18, .22, .016, lat, (math.pi / 2, 0, 0))
    for q in range(12):
        a = q * math.pi / 6
        caja(x + .175 * math.sin(a), y - .22, 2.18 + .175 * math.cos(a), .012, .006, .04, liso("1a120c", .4), 0, (0, a, 0))
    caja(x + .03, y - .226, 2.21, .014, .005, .12, liso("1a120c", .4), 0, (0, .5, 0))
    caja(x - .05, y - .226, 2.19, .01, .005, .15, liso("1a120c", .4), 0, (0, -1.3, 0))
    caño([(x, y - .19, 1.78), (x + .06, y - .19, .84)], .006, lat)
    cil(x + .062, y - .2, .8, .085, .02, lat, (math.pi / 2, 0, 0), .005, n=40)
    # estante con metrónomos
    mm_ = [madera(a, b, "z", .3, .7, 4) for a, b in (("5a2410", "a85428"), ("2a1810", "6a4028"), ("7a4a1c", "d09a50"))] + [liso(c, .2, barniz=1) for c in ("b02030", "1c5a8a", "20202a", "e0a020")]
    est = madera("3a1c0e", "7a4826", "x", .4, .3)
    sx, sy = 1.5, .3
    for z in (.36, .84, 1.32, 1.8, 2.28):
        caja(sx, sy, z, 1.62, .36, .045, est, .008)
    for d in (-.8, .8):
        caja(sx + d, sy, 1.18, .05, .36, 2.36, est, .008)
    k = 0
    for z in (.385, .865, 1.345, 1.825):
        for q in range(5):
            metronomo((sx - .62 + q * .31, sy - .03, z), 1.38, (0, 0, rnd.uniform(-.12, .12)), rnd.uniform(-.55, .55), mm_[k * 3 % 7])
            k += 1
    # banco de trabajo con lámpara, lupa y relojes desarmados
    mad = madera("5a3018", "a8703c", "x", .5, .2)
    caja(-.38, .18, .86, 1.9, .62, .07, mad, .015)
    for d in (-1.24, .48):
        for e in (-.05, .4):
            caja(d, e, .42, .08, .08, .84, mad, .01)
    caja(-.38, .1, .68, 1.7, .4, .22, mad, .01)
    for q in range(3):
        caja(-.95 + q * .57, -.11, .68, .5, .02, .17, liso("7a4a28", .5), .008)
        bola(-.95 + q * .57, -.13, .68, .02, lat)
    la = liso("1c5a44", .25, .2, barniz=.8)
    cil(-1.05, .22, .91, .09, .03, la, n=36)
    caño([(-1.05, .22, .92), (-1.12, .24, 1.25), (-.82, .1, 1.5)], .014, lat)
    torno([(.14, -.1), (.06, .02), (.03, .06), (0, .06)], la, (-.8, .08, 1.5), (0, -.45, 0), n=36)
    bola(-.79, .07, 1.44, .045, liso("ffe0a0", .3, emite=20))
    punto((-.76, .0, 1.34), 26, "ffcf88", .06)
    for q, (dx, dy, r) in enumerate(((-.3, .05, .07), (-.12, .16, .05), (.02, .02, .06), (.2, .12, .045), (-.45, .2, .04))):
        o = engranaje(0, 0, 0, r, 10 + q, (lat, bro, cob)[q % 3], q, .012)
        o.rotation_euler, o.location = (0, 0, q), (-.38 + dx, .08 + dy, .905)
    metronomo((.36, .12, .895), 1.7, (0, 0, -.15), -.4, mm_[3])
    cil(-.05, .28, .93, .1, .07, lat, n=40, bisel=.01)
    for q in range(6):
        caño([(-.02 + q * .012, -.05 + .02 * q, .9), (.12 + q * .015, .02 + .02 * q, .9)], .005, (lat, liso("c8c8d0", .2, 1))[q % 2])
    # metrónomo grande adelante, guitarra y alfombra
    al = tela("7a1c26", "9a2c34", 90)
    cil(0, -2.5, .008, 1.3, .016, al, n=90, bisel=.004)
    aro(0, -2.5, .014, 1.24, .02, lat)
    aro(0, -2.5, .014, 1.08, .01, lat)
    metronomo((1.24, -1.65, .03), 4.1, (0, 0, -.28), .42, mm_[0])
    metronomo((.86, -1.98, .02), 1.8, (0, 0, .2), -.35, mm_[4])
    guitarra((-1.2, -1.75, .52), "acustica", "b8682a", 1.42, (math.radians(-10), 0, math.radians(17)))
    lampara(-1.2, -1.0, 3.35, 5.2, 55, "a8542a")
    lampara(1.2, -1.0, 3.35, 5.2, 55, "a8542a")
    area((-2.3, -2.4, 4.2), (.6, .4, 1.4), 90, 1.2, "ffd090", None, False)
    area((0, -5.6, 4.2), (0, 0, 1.4), 300, 3.2, "ffe8cc", None, False)
    area((0, -1.6, 5.0), (0, .7, 3.4), 85, 2.6, "ffdca8", .6, False)
    camara(-5.6, 1.45, 1.8, 71)
