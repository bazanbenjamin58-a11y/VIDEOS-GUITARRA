def cantaro(x, y, z, mat, s=1, asa=True):
    pz = [torno([(.07, 0), (.12, .04), (.19, .18), (.2, .3), (.14, .44), (.07, .5), (.075, .58), (.1, .6)], mat, n=36)]
    if asa:
        pz.append(caño([(.08, 0, .55), (.17, 0, .54), (.2, 0, .44), (.16, 0, .36)], .016, mat))
    return grupo(pz, (x, y, z), s)


def candil(x, y, z, mat, s=1, luz=7, ang=0):
    """lamparita de aceite de barro"""
    pz = [torno([(.045, 0), (.085, .02), (.09, .045), (.06, .065), (.025, .06), (.02, .045)], mat, n=26), tubo([(.06, 0, .04), (.11, 0, .05), (.135, 0, .062)], [.036, .028, .02], mat, n=14), aro(-.1, 0, .045, .028, .008, mat, (math.pi / 2, 0, 0)),
          bola(.135, 0, .092, .016, liso("ffb648", .4, emite=34), (1, 1, 2.1))]
    grupo(pz, (x, y, z), s, (0, 0, ang))
    if luz:
        punto((x + .13 * s * math.cos(ang), y + .13 * s * math.sin(ang) - .05, z + .16 * s), luz, "ffb058", .06)


def arco_pts(cx, w, z0, z1, n=20):
    """medio punto: contorno (x, z) desde abajo a la izquierda"""
    return [(cx - w, z0)] + [(cx - w * math.cos(math.pi * q / n), z1 + w * math.sin(math.pi * q / n)) for q in range(n + 1)] + [(cx + w, z0)]


def paño_calado(x0, x1, z0, z1, y, mat, dentro, n=120, grosor=.3):
    """pared en x-z con huecos: dentro(x, z) dice dónde está calada"""
    m = max(8, int(n * (z1 - z0) / (x1 - x0)))
    X, Z = [x0 + (x1 - x0) * i / n for i in range(n + 1)], [z0 + (z1 - z0) * j / m for j in range(m + 1)]
    v = [(x, 0, z) for z in Z for x in X]
    f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n) if not dentro((X[i] + X[i + 1]) / 2, (Z[j] + Z[j + 1]) / 2)]
    me = bpy.data.meshes.new("cal")
    me.from_pydata(v, [], f)
    o = pone(objeto("cal", me, (0, y, 0), (0, 0, 0)), mat)
    o.modifiers.new("s", "SOLIDIFY").thickness = -grosor
    return o


def ciudad_antigua(x0, x1, y0, filas, z0, colores, luz, sem=0, dens=1.0, base=None):
    """casitas de adobe con techo plano, algunas con cúpula y ventanas prendidas"""
    rnd = random.Random(sem)
    for f in range(filas):
        x = x0 + rnd.uniform(-1, 0)
        while x < x1:
            a, h = rnd.uniform(1.6, 2.9), rnd.uniform(1.5, 3.0)
            y, z = y0 + f * 2.7 + rnd.uniform(-.5, .5), z0 + (base(x, y0 + f * 2.7) if base else f * 1.15)
            m = rnd.choice(colores)
            caja(x + a / 2, y, z + h / 2 - 1.5, a, 2.2, h + 3, m, .03)
            caja(x + a / 2, y, z + h + .04, a + .1, 2.3, .1, rnd.choice(colores), .02)
            if rnd.random() < .22:
                bola(x + a / 2, y, z + h + .04, a * .36, rnd.choice(colores), (1, 1, .95))
            elif rnd.random() < .35:
                caja(x + a * .62, y + .3, z + h + .45, a * .5, 1.2, .9, rnd.choice(colores), .02)
            for q in range(rnd.randint(1, 3)):
                if rnd.random() < .75 * dens:
                    caja(x + a * (.2 + .3 * q), y - 1.1, z + h * rnd.uniform(.45, .75), .22, .06, .38, luz, .005)
            x += a + rnd.uniform(-.1, .35)


def aposento():
    """el aposento alto la noche de la última cena: mesa baja, pan, copas y candiles, con Jerusalén por los arcos"""
    rnd = random.Random(162)
    cielo_degrade([(0, "8a78b8"), (.14, "5a5aa8"), (.45, "28347c"), (1, "101a4a")], .9)
    estrellas(300, 162)
    luna(4.6, 70, 12.4, 2.3, 2.4, "c8c4b0", "fffbe6")
    pi = [revoque(a, b, 3, .3) for a, b in (("c0986a", "dcb888"), ("b08a5e", "ccA87a".lower()), ("ccA678".lower(), "e6c79a"))]
    pared, mad, mad2 = revoque("c89c6c", "e4bf90", 1.4, .22), madera("3a2010", "7e4e28", "x", .6, .15), madera("3a2010", "7e4e28", "y", .6, .15)
    AN, FO, AL = 2.75, 4.2, 4.3
    AR = [(-1.72, .62, 1.0, 2.45), (0, .72, .0, 2.65), (1.72, .62, 1.0, 2.45)]

    def dentro(x, z):
        for cx, w, z0, z1 in AR:
            if abs(x - cx) < w and z > z0 and (z < z1 or math.hypot(x - cx, z - z1) < w):
                return True
        return False
    paño_calado(-AN - .2, AN + .2, 0, AL + .4, FO, pared, dentro, 170, .34)
    for cx, w, z0, z1 in AR:
        n = 13
        for q in range(n):
            a = math.pi * (q + .5) / n
            caja(cx + (w + .1) * math.cos(a), FO - .03, z1 + (w + .1) * math.sin(a), .22, .16, (w + .2) * math.pi / n * .97, pi[q % 3], .02, (0, -a, 0))
        for s in (-1, 1):
            for q in range(int((z1 - z0) / .3)):
                caja(cx + s * (w + .1), FO - .03, z0 + .15 + q * (z1 - z0) / int((z1 - z0) / .3), .22, .16, .285, pi[(q + 1) % 3], .02)
        if z0 > .5:
            caja(cx, FO - .1, z0 - .06, w * 2 + .5, .5, .12, pi[2], .025)
    for s in (-1, 1):
        caja(s * (AN + .15), -1, AL / 2, .3, 11, AL + .4, pared, 0)
        for y in (-1.5, 1.4, 4.0):
            caja(s * (AN - .1), y, AL / 2, .3, .42, AL, pi[1], .03)
            for q in range(5):
                caja(s * (AN - .16 - .11 * q), y, AL - .85 + .16 * q, .26, .4, .17, pi[q % 3], .025)
    for k in range(6):
        caja(0, -4 + k * 1.55, AL - .02, 6, .22, .24, mad, .025)
    for k in range(17):
        caja(-2.72 + k * .34, -1, AL + .16, .33, 11, .06, mad2, .01)
    # piso de baldosas y alfombra
    for j in range(19):
        for i in range(-5, 6):
            caja(i * .56, -5.4 + j * .56, -.05 + rnd.uniform(-.004, .004), .548, .548, .1, pi[(i * 7 + j * 3 + (i * j) % 2) % 3], .01)
    caja(0, 4, -.12, 14, 24, .1, revoque("8a6a48", "a8845c", 4, .3), 0)
    caja(0, 1.45, .012, 4.3, 3.7, .022, tela("7a2030", "8e2c3a", 130), .004)
    for d, c in ((.14, "e0b050"), (.3, "2c4a70")):
        for s in (-1, 1):
            caja(s * (2.15 - d), 1.45, .026, .07, 3.7 - 2 * d, .008, tela(c, None, 130), .002)
            caja(0, 1.45 + s * (1.85 - d), .026, 4.3 - 2 * d, .07, .008, tela(c, None, 130), .002)
    # mesa baja
    MX, MY, MZ = 0, 1.75, .52
    caja(MX, MY, MZ, 3.3, 1.05, .09, mad, .02)
    for sx in (-1.45, 0, 1.45):
        for sy in (-.4, .4):
            caja(MX + sx, MY + sy, MZ / 2 - .02, .12, .12, MZ - .06, mad, .015)
    man = tela("f0e6d2", "e2d4ba", 150)
    n1, n2 = 60, 30
    v = []
    for j in range(n2 + 1):
        for i in range(n1 + 1):
            u, w = i / n1 * 2 - 1, j / n2 * 2 - 1
            x, y = u * 1.42, w * .78
            sob = max(0, abs(y) - .53)
            z = MZ + .049 - sob * 1.0 + .006 * math.sin(x * 11) * smooth(sob * 8)
            v.append((MX + x, MY + math.copysign(min(abs(y), .53 + sob * .1), y), z))
    me = bpy.data.meshes.new("man")
    me.from_pydata(v, [], [(j * (n1 + 1) + i, j * (n1 + 1) + i + 1, (j + 1) * (n1 + 1) + i + 1, (j + 1) * (n1 + 1) + i) for j in range(n2) for i in range(n1)])
    pone(objeto("man", me, (0, 0, 0), (0, 0, 0)), man, 0, True)
    bar = [revoque(a, b, 8, .3) for a, b in (("8a4a28", "b0683c"), ("a86838", "cc9058"), ("6e3a24", "925034"))]
    pan, pan2 = revoque("a86a2c", "e0ac60", 9, .5), revoque("e8c890", "f8e4b8", 9, .5)
    T = MZ + .05
    for k, (x, y, s) in enumerate(((-.32, -.12, 1.0), (.62, .16, .8), (-1.05, .2, .85), (1.12, -.16, .85))):
        bola(MX + x, MY + y, T + .035, .15 * s, pan, (1, 1, .38))
        torno([(.05, 0), (.17, .015), (.2, .035), (.19, .035), (.05, .012)], bar[k % 3], (MX + x, MY + y, T), n=36, esc=s * 1.05)
    for k, (x, y) in enumerate(((0, -.3), (-.72, -.26), (.4, -.3), (-1.3, -.22), (.86, .28), (-.6, .3), (.2, .3))):
        torno([(.045, 0), (.05, .008), (.016, .025), (.014, .07), (.05, .1), (.062, .15), (.055, .18), (.05, .178), (.045, .11), (0, .1)], bar[(k + 1) % 3] if k else liso("e0b048", .22, 1), (MX + x, MY + y, T), n=30, esc=1.0 if k else 1.25)
    cantaro(MX + 1.38, MY + .2, T, bar[0], .55)
    cantaro(MX - .28, MY + .22, T, bar[2], .5)
    uva = [liso(c, .25, barniz=.4) for c in ("4a1e5a", "5e2870")]
    for k in range(34):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(0, .11)
        bola(MX - .95 + r * 1.3 * math.cos(a), MY - .2 + r * math.sin(a), T + .02 + .05 * rnd.random() * (1 - r / .14), .02, uva[k % 2])
    for x, y, g in ((-1.42, .12, .4), (.18, .02, -.6), (1.32, -.3, 2.4), (-.55, -.02, 1.2)):
        candil(MX + x, MY + y, T, bar[1], 1.1, 9, g)
    # almohadones
    for k, (x, y, c) in enumerate(((-1.35, .72, "9a2c3a"), (-.45, .62, "24506a"), (.5, .62, "c8842a"), (1.4, .74, "6a2a5a"), (-1.2, 2.72, "c8842a"), (0, 2.8, "9a2c3a"), (1.2, 2.72, "24506a"))):
        o = bola(x, y, .14, .36, tela(c, None, 90), (1, .8, .36))
        o.rotation_euler = (0, 0, rnd.uniform(-.2, .2))
    # lámparas colgantes, nichos y cortinas
    for x, y, z in ((-1.25, 1.2, 2.55), (1.25, 1.2, 2.55), (0, 2.6, 2.95)):
        br = liso("c08a3c", .3, 1)
        torno([(0, 0), (.1, .02), (.17, .1), (.18, .14), (.16, .14), (.08, .05)], br, (x, y, z), n=36)
        for q in range(3):
            a = q * 2.094
            caño([(x + .17 * math.cos(a), y + .17 * math.sin(a), z + .13), (x, y, z + .75)], .006, br)
            bola(x + .1 * math.cos(a), y + .1 * math.sin(a), z + .17, .02, liso("ffb648", .4, emite=30), (1, 1, 2))
        caño([(x, y, z + .75), (x, y, AL - .1)], .008, br)
        punto((x, y, z + .32), 34, "ffc48a", .1)
    for cx, w, z0, z1 in AR:
        for s in (-1, 1):
            if z0 > .5:
                continue
            for k in range(5):
                cil(cx + s * (w + .02 + k * .07), FO - .22 + .04 * math.sin(k * 2), 1.62, .05, 3.2, tela("8a2434", None, 60), n=18)
    cil(0, FO - .22, 3.25, .025, 2.5, mad, (0, math.pi / 2, 0), n=16)
    # Jerusalén de noche
    co = [revoque(a, b, 2, .2) for a, b in (("7a6a78", "988698"), ("6a5c70", "887890"), ("8a7884", "a898a4"))]
    ciudad_antigua(-22, 22, 13, 9, -3.7, co, liso("ffc060", .5, emite=3.4), 162, 1.0, lambda x, y: (y - 13) * .17)
    oro = liso("e8b850", .3, .8)
    caja(-3.4, 44, 3.0, 6.4, 5, 7, co[2], .05)
    caja(-3.4, 41.4, 6.5, 6.8, .3, .4, oro, .03)
    caja(-3.4, 41.4, 3.6, 1.3, .2, 4, liso("ffd890", .5, emite=2), .02)
    for q in range(4):
        cil(-5.6 + q * 1.46, 41.2, 3.4, .24, 6.0, oro, n=20)
    # instrumentos, cántaros y guitarra
    lira((-1.42, -.85, .06), .95, (math.radians(-14), 0, .3))
    cantaro(-1.86, -.35, 0, bar[0], 1.15)
    cantaro(-1.05, -.42, 0, bar[1], .75)
    guitarra((1.22, -1.62, .53), "acustica", "a0602a", 1.42, (math.radians(-12), 0, math.radians(-17)))
    cantaro(1.78, -.55, 0, bar[2], 1.2)
    sol((50, 0, 150), .7, "a0b0ff", .03)
    area((0, -5.3, 3.6), (0, .8, 1.0), 230, 3.0, "ffecdc", None, False)
    niebla(.007, "ffe4c8", ((0, -.6, 2.1), (5.4, 9.4, 4.2)))
    camara(-5.6, 1.5, 1.7, 71)


def mar_abierto():
    """el Mar Rojo abierto al amanecer: dos paredes de agua y el camino seco (Éxodo 14 y 15)"""
    rnd = random.Random(163)
    cielo_degrade([(0, "ffe6a0"), (.1, "ffc27a"), (.26, "f59a86"), (.5, "8a8ad0"), (1, "2a4a9e")], 1.1)
    bola(.6, 118, 9.5, 5.6, liso("fff0b8", .8, emite=10))
    # camino de arena
    ar = revoque("b08a58", "dcb87e", 1.2, .5)
    PA = lambda y: 1.72 + max(0, y) * .035
    terreno(lambda x, y: .07 * ruido(x * .7, y * .7, 3, 4) + .012 * math.sin(y * 7 + 2 * math.sin(x * 1.4)) + .5 * smooth((abs(x) - PA(y) * .82) / .9), -7, 7, -6.5, 70, 330, ar)
    # paredes de agua: malla con curva de ola y espuma arriba
    m, nt, b = nuevo("mar")
    b.inputs["Roughness"].default_value, b.inputs["Coat Weight"].default_value = .06, .7
    sx, tc = nt.nodes.new("ShaderNodeSeparateXYZ"), nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(tc.outputs["Object"], sx.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = 0, 6.2
    t1 = textura(nt, "ShaderNodeTexNoise", .9, (1, .35, 1.6), Detail=9, Roughness=.62, Distortion=1.4)
    ad = nt.nodes.new("ShaderNodeMath")
    ad.operation, ad.inputs[1].default_value = "MULTIPLY_ADD", 2.2
    nt.links.new(t1.outputs["Fac"], ad.inputs[0])
    nt.links.new(sx.outputs["Z"], ad.inputs[2])
    nt.links.new(ad.outputs[0], mr.inputs["Value"])
    r = rampa(nt, mr.outputs["Result"], [(.1, "04506e"), (.4, "0a7c98"), (.68, "22a8b8"), (.86, "7edcd8"), (1, "f0fffa")])
    nt.links.new(r.outputs["Color"], b.inputs["Base Color"])
    nt.links.new(r.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = .16
    b.inputs["Subsurface Weight"].default_value = .2
    t2 = textura(nt, "ShaderNodeTexNoise", 2.2, (1, .5, 2.4), Detail=8, Roughness=.6)
    relieve(nt, b, t2.outputs["Fac"], .55, .09)
    AL = 5.1

    def pared(s, y, u):
        """punto de la pared: u 0 abajo .. 1 cresta .. 1.35 lomo"""
        h = AL * (1 + .1 * math.sin(y * .5 + s) + .06 * math.sin(y * 1.3 + 2 * s))
        n_ = .22 * ruido(y * .5, u * 3.2, 4 + s, 4)
        if u <= 1:
            x = PA(y) + .95 * (1 - u) ** 2 * .5 + .75 * math.sin(math.pi * u * .62) - .62 * smooth((u - .72) / .28) + n_
            z = h * u
        else:
            q = (u - 1) / .35
            x = PA(y) + .75 * math.sin(math.pi * .62) - .62 + n_ + 5.5 * q
            z = h * (1 - .02 * q) + .16 * math.sin(q * 9 + y)
        return Vector((s * x, y, z))
    for s in (-1, 1):
        nu, ny = 58, 230
        v = [tuple(pared(s, -6.2 + 76 * (j / ny) ** 1.35, 1.35 * i / nu)) for j in range(ny + 1) for i in range(nu + 1)]
        f = [(j * (nu + 1) + i, j * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i) for j in range(ny) for i in range(nu)]
        me = bpy.data.meshes.new("mar")
        me.from_pydata(v, [], f)
        pone(objeto("mar", me, (0, 0, 0), (0, 0, 0)), m, 0, True)
    esp = liso("ffffff", .7, emite=.14)
    for k in range(3300):
        s = rnd.choice((-1, 1))
        y = -4 + 58 * rnd.random() ** 1.9
        a = rnd.random()
        if a < .62:
            p = pared(s, y, rnd.uniform(.93, 1.02)) + Vector((-s * abs(rnd.gauss(0, .12)), 0, rnd.gauss(.02, .1)))
            r_ = rnd.uniform(.02, .085)
        elif a < .8:
            p = pared(s, y, rnd.uniform(.88, 1)) + Vector((-s * abs(rnd.gauss(.1, .3)), 0, rnd.gauss(.1, .32)))
            r_ = rnd.uniform(.008, .026)
        else:
            p = pared(s, y, rnd.uniform(0, .05)) + Vector((-s * abs(rnd.gauss(0, .1)), 0, .02))
            r_ = rnd.uniform(.02, .07)
        bola(p.x, p.y, p.z, r_ * (1 + max(0, y) * .02), esp)
    # peces adentro del agua
    cols = (("ff9a3c", "ffffff"), ("ffd84a", "2a5aa0"), ("ff6a5a", "ffe0c0"), ("8ae0ff", "2a6ac0"))
    for k in range(26):
        s = rnd.choice((-1, 1))
        y, u = rnd.uniform(.2, 13), rnd.uniform(.16, .66)
        p = pared(s, y, u)
        c1, c2 = cols[k % 4]
        m1, m2 = liso(c1, .3, barniz=.5, emite=.25), liso(c2, .4, emite=.2)
        pz = [bola(0, 0, 0, .15, m1, (1.45, .35, .85)), bola(-.03, -.03, 0, .13, m2, (.2, .4, .98)), bola(.13, -.045, .03, .018, liso("0a0a12", .2)),
              recorte([(-.18, 0), (-.34, .12), (-.3, 0), (-.34, -.12)], m1, (0, -.01, 0), 1, .02), recorte([(-.08, .1), (.04, .11), (-.1, .2)], m1, (0, -.01, 0), 1, .015)]
        an = math.atan2((pared(s, y + .1, u) - pared(s, y - .1, u)).y, (pared(s, y + .1, u) - pared(s, y - .1, u)).x)
        grupo(pz, (p.x - s * .05, p.y, p.z), rnd.uniform(.8, 1.35), (0, rnd.uniform(-.2, .2), an + (math.pi if rnd.random() < .5 else 0)))
    # fondo marino que quedó al aire: corales, estrellas, caracoles, piedras y charquitos
    cor = [liso(c, .7) for c in ("ff6a5a", "ff9a6a", "e05a8a", "f8b84a", "b05ac8")]
    for k in range(20):
        s = rnd.choice((-1, 1))
        y = rnd.uniform(-1.4, 16)
        x = s * (PA(y) - rnd.uniform(.05, .45))
        if abs(x - 1.2) < .5 and y < -.9 or abs(x + 1.3) < .55 and y < -.2:
            continue
        mt = cor[k % 5]
        for q in range(7):
            a = q * .9
            L = rnd.uniform(.16, .42)
            tubo([(x, y, 0), (x + .5 * L * math.cos(a) * .6, y + .5 * L * math.sin(a) * .6, L * .55), (x + L * .6 * math.cos(a + .3), y + L * .6 * math.sin(a + .3), L)], [.034, .026, .018], mt, n=10)
            bola(x + L * .6 * math.cos(a + .3), y + L * .6 * math.sin(a + .3), L, .026, mt)
    es5 = [((.13 if q % 2 == 0 else .055) * math.cos(q * math.pi / 5), (.13 if q % 2 == 0 else .055) * math.sin(q * math.pi / 5)) for q in range(10)]
    for k, (x, y, g) in enumerate(((-.98, -1.75, .3), (.72, -.55, 1.1), (-.8, 1.7, 2.0), (.95, 2.6, .6), (-.35, 4.2, 1.5))):
        o = recorte(es5, cor[(k * 2) % 5], (x, y, .055), 1.0, .035, (-math.pi / 2, 0, g))
        o.modifiers.new("b", "BEVEL").width = .014
    pd = [revoque(a, c, 6, .6) for a, c in (("5a5a5c", "80807c"), ("6e6256", "94887a"), ("4a5056", "6c747a"))]
    for k in range(60):
        s = rnd.choice((-1, 1))
        y = rnd.uniform(-1.2, 30)
        x = s * (PA(y) - abs(rnd.gauss(.1, .28)))
        r_ = rnd.uniform(.05, .22)
        if (abs(x) > .8 or y > 6) and not (y < -.7 and abs(x) > 1.0):
            roca(x, y, .06, r_, pd[k % 3], k, (1.1, 1, .7), 3)
    # huellas del pueblo
    hu = liso("a88454", .95)
    for k in range(70):
        x, y = rnd.gauss(0, .5), rnd.uniform(-3.6, 9)
        huella(x, y, .07 * ruido(x * .7, y * .7, 3, 4) + .012, hu, rnd.gauss(0, .18))
    # panderos, arpa y guitarra
    mz, cu, me_ = madera("6a3a1c", "b87840", "x", .5, .3), tela("f0e4cc", "dccaa4", 40), liso("e8c060", .2, 1)
    ci = [tela(c, None, 80) for c in ("d03a3a", "2a7ac0", "f0b030")]
    for x, y, z, r_, g in ((-1.36, -1.2, .33, .3, (math.radians(-72), 0, .25)), (-.93, -1.05, .2, .19, (math.radians(-68), 0, -.2))):
        pz = [aro(0, 0, 0, r_, .001, mz), torno([(r_ * .93, -.05), (r_, -.05), (r_, .05), (r_ * .93, .05)], mz, n=56), cil(0, 0, .05, r_ * .97, .008, cu, n=56)]
        for q in range(10):
            a = q * math.pi / 5
            for d in (-.012, .012):
                pz.append(cil(r_ * math.cos(a), r_ * math.sin(a), d, .036, .004, me_, n=20, bisel=0))
        for q in range(3):
            pz.append(tubo([(-r_ * .7 - .02 * q, -r_ * .7 + .05 * q, 0), (-r_ * .95 - .05 * q, -r_ * .95, -.02), (-r_ * 1.05 - .02 * q, -r_ * 1.35, .02)], [.014, .018, .008], ci[q], n=8))
        grupo(pz, (x, y, z), 1, (-g[0], g[1], g[2]))
    lira((-1.62, -.42, .1), .95, (math.radians(-12), 0, .35))
    guitarra((1.2, -1.68, .54), "acustica", "a0602a", 1.42, (math.radians(-12), 0, math.radians(-17)))
    roca(1.42, -1.1, .12, .34, pd[1], 91, (1.1, 1, .8), 4)
    sol((-78, 0, 0), 5.0, "ffc07a", .03)
    area((0, -5.6, 4.6), (0, .8, 1.4), 330, 3.6, "ffe2cc", None, False)
    area((0, 8, 9), (0, 9, 0), 260, 8, "ffd0a0", None, False)
    niebla(.006, "ffd2a0", ((0, 24, 5), (30, 62, 11)))
    camara(-5.6, 1.45, 1.95, 71)
