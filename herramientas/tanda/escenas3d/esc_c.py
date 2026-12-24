def azulejos(h, h2=None, junta="8a8a86", a=.2, b=.1, eje="y", rug=.12, trabado=.5, g=.004, radio=0, zc=0):
    """azulejos con junta hundida; con radio, cubre una bóveda (eje y, curva x-z centrada en zc)"""
    m, nt, bs = nuevo("azulejos")
    tc, sx, cb = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ"), nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(tc.outputs["Object"], sx.inputs[0])
    nt.links.new(sx.outputs[eje.upper()], cb.inputs["X"])
    if radio:
        mz, an, mr = nt.nodes.new("ShaderNodeMath"), nt.nodes.new("ShaderNodeMath"), nt.nodes.new("ShaderNodeMath")
        mz.operation, mz.inputs[1].default_value = "SUBTRACT", zc
        an.operation = "ARCTAN2"
        mr.operation, mr.inputs[1].default_value = "MULTIPLY", radio
        nt.links.new(sx.outputs["Z"], mz.inputs[0])
        nt.links.new(mz.outputs[0], an.inputs[0])
        nt.links.new(sx.outputs["X"], an.inputs[1])
        nt.links.new(an.outputs[0], mr.inputs[0])
        nt.links.new(mr.outputs[0], cb.inputs["Y"])
    else:
        nt.links.new(sx.outputs["Z"], cb.inputs["Y"])
    t = nt.nodes.new("ShaderNodeTexBrick")
    t.offset = trabado
    nt.links.new(cb.outputs[0], t.inputs["Vector"])
    for k, v in (("Scale", 1), ("Brick Width", a), ("Row Height", b), ("Mortar Size", g), ("Mortar Smooth", .2), ("Color1", rgb(h)), ("Color2", rgb(h2 or h)), ("Mortar", rgb(junta))):
        t.inputs[k].default_value = v
    nt.links.new(t.outputs["Color"], bs.inputs["Base Color"])
    bs.inputs["Roughness"].default_value, bs.inputs["Coat Weight"].default_value = rug, .5
    inv = nt.nodes.new("ShaderNodeMath")
    inv.operation, inv.inputs[0].default_value = "SUBTRACT", 1
    nt.links.new(t.outputs["Fac"], inv.inputs[1])
    relieve(nt, bs, inv.outputs[0], .5, .006)
    return m


def cuarto90():
    """cuarto de los años 90: compu beige, pared con formas locas, skate, puf y equipo de música"""
    piso_tablas(madera("7a4e2c", "c8925a", "y", .4, .3))
    rnd = random.Random(141)
    par = revoque("f4ecd8", "fff8ea", 2, .05)
    caja(0, .1, 2.8, 6, .2, 5.6, par, 0)
    tur = liso("28a0a0", .6)
    caja(0, -.01, .62, 6, .03, 1.24, tur, 0)
    caja(0, -.02, 1.27, 6, .05, .09, liso("f06aa0", .5), .01)
    for s in (-1, 1):
        caja(s * 2.45, -3, 2.8, .1, 6.4, 5.6, liso("8a78d0", .7), 0)
    caja(0, -3, 5.05, 6, 7, .1, liso("fffaf0", .8), 0)
    # formas de los 90 pintadas en la pared
    cols = [liso(c, .6) for c in ("f04a8a", "ffc020", "30a8e0", "7a50d0", "20c0a0", "ff7a30")]
    neg = liso("1c1a26", .5)
    k = 0
    for x, z in ((-2.0, 4.5), (-1.3, 4.72), (-.55, 4.4), (.25, 4.7), (1.05, 4.45), (1.9, 4.7), (-2.1, 3.7), (2.1, 3.75), (-1.95, 2.9), (2.0, 2.8), (.0, 3.95), (-2.1, 2.0), (.62, 2.02), (2.05, 1.95)):
        t, m, a = k % 5, cols[k % 6], rnd.uniform(0, 3)
        if t == 0:
            recorte([(-.13, -.1), (.13, -.1), (0, .14)], m, (x, -.012, z), 1.15, .012, (0, a, 0))
        elif t == 1:
            caño([(x - .24 + q * .024, -.02, z + .055 * math.sin(q * .95)) for q in range(21)], .017, m)
        elif t == 2:
            aro(x, -.012, z, .1, .018, m, (math.pi / 2, 0, 0))
        elif t == 3:
            for q in range(3):
                caja(x + q * .07 - .07, -.012, z, .03, .012, .24, m, 0, (0, .5, 0))
        else:
            for q in range(9):
                cil(x + (q % 3 - 1) * .07, -.012, z + (q // 3 - 1) * .07, .015, .012, neg, (math.pi / 2, 0, 0), 0, n=16)
        k += 1
    # ventana con persiana y sol
    caja(-1.22, -.0, 3.15, 1.2, .06, 1.35, liso("bfe6ff", .3, emite=2.1), 0)
    bl = liso("ffffff", .5)
    for q in range(15):
        caja(-1.22, -.07, 2.52 + q * .09, 1.16, .07, .008, bl, 0, (.55, 0, 0))
    for d in (-.63, .63):
        caja(-1.22 + d, -.05, 3.15, .08, .12, 1.5, bl, .012)
    for d in (-.72, .72):
        caja(-1.22, -.05, 3.15 + d, 1.42, .12, .09, bl, .012)
    caño([(-.72, -.1, 3.8), (-.72, -.12, 2.75)], .006, bl)
    # pósteres
    def poster(x, z, fondo, dib):
        caja(x, -.02, z, .8, .012, 1.1, liso(fondo, .45), .002)
        dib(x, z)
        for dx in (-.36, .36):
            caja(x + dx, -.03, z + .51, .09, .008, .05, liso("f8f0c0", .5), 0, (0, .5 * dx, 0))

    def d1(x, z):
        for q in range(12):
            a = q * math.pi / 6
            recorte([(0, 0), (.5 * math.cos(a - .1), .5 * math.sin(a - .1)), (.5 * math.cos(a + .1), .5 * math.sin(a + .1))], cols[1], (x, -.03, z), .74, .004)
        guitarra((x, -.05, z - .1), "electrica", "f0384a", .72, (0, .3, 0))
        letrero("ROCK", x, -.04, z - .43, .2, neg, .003)

    def d2(x, z):
        cil(x, -.03, z + .1, .27, .008, cols[1], (math.pi / 2, 0, 0), 0, n=40)
        for q in range(5):
            caja(x, -.036, z + .02 - q * .055, .6, .008, .02 + q * .004, liso("3a1a6a", .5), 0)
        recorte([(-.4, -.55), (.4, -.55), (.4, -.28), (.24, -.12), (.12, -.24), (-.06, -.02), (-.2, -.2), (-.28, -.12), (-.4, -.26)], liso("20104a", .5), (x, -.045, z), 1, .006)
        letrero("1995", x, -.055, z - .42, .2, liso("40f0e0", .3, emite=.8), .003)
    poster(.55, 3.2, "f8f4e8", d1)
    poster(1.5, 3.3, "f06a9a", d2)
    # escritorio con la compu beige
    mad = madera("b8885a", "e8c090", "x", .4, .2)
    caja(-.05, -.5, .8, 2.2, .8, .05, mad, .015)
    for x in (-1.08, .98):
        caja(x, -.5, .4, .05, .74, .78, mad, .01)
    caja(.65, -.5, .55, .62, .7, .46, mad, .01)
    for z in (.45, .66):
        caja(.65, -.86, z, .56, .02, .18, liso("f4e4c8", .5), .01)
        bola(.65, -.885, z, .02, cols[0])
    be, be2, tec = liso("d8ccb0", .45), liso("c4b698", .5), liso("eee6d0", .5)
    mo = [caja(0, 0, .36, .66, .16, .56, be, .035), caja(0, .2, .36, .52, .34, .44, be, .08), caja(0, -.07, .39, .54, .05, .43, neg, .03),
          caja(0, -.088, .39, .5, .03, .385, liso("0a8a8a", .12, emite=.9, barniz=1), .03), cil(0, .08, .05, .17, .06, be2, n=36), caja(0, .06, .1, .2, .2, .06, be2, .02),
          bola(.26, -.085, .13, .012, liso("40ff50", .3, emite=9))]
    gr, azul, bla = liso("c8c8c8", .4, emite=.75), liso("1420a0", .4, emite=1.1), liso("ffffff", .4, emite=1.0)
    for x, z, a, h in ((-.06, .43, .3, .2), (.09, .34, .27, .17)):
        y = -.106 - .004 * (x > 0)
        mo += [caja(x, y, z, a, .004, h, gr, 0), caja(x, y - .003, z + h / 2 - .016, a - .012, .004, .022, azul, 0), caja(x, y - .003, z - .014, a - .02, .004, h - .05, bla, 0)]
    for q in range(6):
        mo.append(caja(.0 + q * .035, -.117, .3 + .07 * abs(math.sin(q * 1.9)), .022, .004, .012 + .06 * abs(math.sin(q * 1.7 + .5)), cols[q], 0))
    mo += [caja(0, -.106, .208, .48, .004, .022, gr, 0), caja(-.2, -.11, .208, .07, .004, .016, liso("40a050", .4, emite=.8), 0)]
    for q in range(4):
        mo.append(caja(-.2, -.106, .54 - q * .062, .028, .004, .028, cols[(q * 2 + 1) % 6], .003))
    grupo(mo, (-.32, -.4, .825), 1.08, (0, 0, .06))
    to = [caja(0, 0, .3, .22, .52, .6, be, .02), caja(0, -.262, .5, .17, .012, .05, neg, .004), caja(0, -.264, .43, .18, .012, .045, be2, .004), caja(0, -.264, .37, .1, .012, .028, neg, .002), cil(0, -.262, .16, .025, .02, tec, (math.pi / 2, 0, 0), n=20),
          bola(.05, -.264, .22, .008, liso("ff9020", .3, emite=9))]
    grupo(to, (.42, -.46, .825), 1, (0, 0, -.05))
    te_ = [caja(0, 0, .012, .56, .2, .03, be, .01)]
    for j in range(5):
        for i in range(15):
            te_.append(caja(-.25 + i * .0357, .07 - j * .034, .036, .03, .028, .018, tec if (i + j) % 7 else be2, .004))
    grupo(te_, (-.35, -.76, .825), 1, (0, 0, .03))
    bola(.1, -.76, .845, .05, be, (.75, 1.1, .5))
    caño([(.1, -.72, .845), (.12, -.6, .84), (.2, -.4, .84)], .006, be2)
    for x in (-.82, .12):
        p = [caja(0, 0, .15, .14, .14, .3, be, .015), cil(0, -.072, .1, .05, .01, neg, (math.pi / 2, 0, 0), n=28), cil(0, -.072, .21, .028, .01, neg, (math.pi / 2, 0, 0), n=24)]
        grupo(p, (x, -.42, .825), 1, (0, 0, .1))
    # cds, lámpara de lava, vaso con lápices
    for q in range(13):
        caja(.8, -.5, .845 + q * .013, .14, .13, .011, cols[q % 6], .001, (0, 0, rnd.uniform(-.12, .12)))
    cil(.8, -.5, 1.02, .06, .002, liso("e0e4f0", .08, 1), n=40)
    cro = liso("d8d8dc", .15, 1)
    torno([(.07, 0), (.04, .1), (.055, .13)], cro, (-1.02, -.32, .825))
    torno([(.055, 0), (.072, .08), (.036, .32)], liso("70c8ff", .3, emite=1.5), (-1.02, -.32, .955))
    torno([(.038, 0), (.025, .07), (0, .07)], cro, (-1.02, -.32, 1.275))
    for z, rr in ((.05, .035), (.14, .028), (.22, .018)):
        bola(-1.02, -.385, .955 + z, rr, liso("ff40b0", .3, emite=3), (1, .5, 1.25))
    # equipo de música en una repisa y zapatillas
    caja(1.62, -.3, 1.12, .95, .5, .05, mad, .012)
    for x in (1.2, 2.04):
        caja(x, -.3, .55, .05, .46, 1.1, mad, .01)
    caja(1.62, -.3, .5, .8, .46, .04, mad, .01)
    for q in range(22):
        caja(1.27 + q * .034, -.34, .5 + .02 + .1, .028, .24, .2 + .02 * (q % 3), cols[(q * 5 + 1) % 6], .003)
    bb = [caja(0, 0, .17, .82, .22, .3, neg, .05), caja(0, -.112, .24, .3, .012, .07, liso("50e0c0", .3, emite=1.2), .004), caja(0, -.112, .13, .22, .012, .1, liso("3a3a48", .3), .01),
          caño([(-.36, 0, .32), (-.34, 0, .42), (.34, 0, .42), (.36, 0, .32)], .016, neg), caño([(.3, .06, .32), (.42, .06, .72)], .005, cro)]
    for s in (-1, 1):
        bb += [cil(s * .28, -.112, .16, .1, .016, liso("30303a", .5), (math.pi / 2, 0, 0), n=36), aro(s * .28, -.118, .16, .1, .01, cols[4], (math.pi / 2, 0, 0)), cil(s * .28, -.122, .16, .04, .014, cols[4], (math.pi / 2, 0, 0), .004, n=24)]
    bb += [cil(-.03 + q * .03, -.115, .06, .009, .012, cols[1], (math.pi / 2, 0, 0), .002, n=14) for q in range(3)]
    grupo(bb, (1.62, -.32, 1.145), 1, (0, 0, -.1))
    # skate, puf, alfombra, consola y guitarra
    sk = []
    me = bpy.data.meshes.new("sk")
    v = []
    for j in range(25):
        u = -1 + j / 12
        a = .1 * (1 - max(0, abs(u) - .82) ** 2 * 26) if abs(u) > .82 else .1
        v += [(-a, .1 * max(0, abs(u) - .66) * 2.2, u * .4), (a, .1 * max(0, abs(u) - .66) * 2.2, u * .4)]
    me.from_pydata(v, [], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(24)])
    o = pone(objeto("sk", me, (0, 0, 0), (0, 0, 0)), cols[0], 0, True)
    md = o.modifiers.new("s", "SOLIDIFY")
    md.thickness = .014
    sk.append(o)
    for z in (-.25, .25):
        sk.append(caja(0, -.03, z, .13, .03, .04, cro, .004))
        for s in (-1, 1):
            sk.append(cil(s * .085, -.045, z, .028, .035, cols[1], (0, math.pi / 2, 0), .006, n=24))
    sk += [recorte([(-.05, -.12), (.03, -.02), (-.01, 0), (.05, .13), (-.04, .02), (.0, 0)], cols[1], (0, -.018, 0), 1.1, .004)]
    grupo(sk, (-.2, -.08, 3.1), 1.3, (0, .3, 0))
    pf = tela("d83a8a", "f060a8", 60)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1)
    for q in bm.verts:
        c = q.co
        d = 1 + .05 * noise.fractal(c * 1.7, 1, 2, 4) - .03 * abs(math.sin(4 * math.atan2(c.y, c.x))) ** 6
        zz = c.z * .62 + (.34 * math.exp(-((c.x) ** 2 + (c.y - .5) ** 2) / .35) if c.z > 0 else 0) - (.3 * math.exp(-((c.x) ** 2 + (c.y + .2) ** 2) / .2) if c.z > 0 else 0)
        q.co = Vector((c.x * d, c.y * d, max(-.42, zz * d)))
    me = bpy.data.meshes.new("puf")
    bm.to_mesh(me)
    bm.free()
    o = pone(objeto("puf", me, (-1.72, -1.05, .24), (0, 0, .5)), pf, 0, True)
    o.scale = (.55, .55, .55)
    alf = tela("3a2a7a", "4a3a94", 90)
    cil(0, -2.5, .012, 1.32, .02, alf, n=90, bisel=.006)
    aro(0, -2.5, .02, 1.3, .022, cols[4])
    for q in range(17):
        a, r_ = q * 2.4, .3 + .055 * q
        x, y, m = r_ * math.cos(a), -2.5 + r_ * .92 * math.sin(a), tela(("f04a8a", "ffc020", "30a8e0", "20c0a0", "ff7a30")[q % 5], None, 90)
        if q % 3 == 0:
            cil(x, y, .024, .1, .01, m, n=36, bisel=.003)
        elif q % 3 == 1:
            caño([(x - .16 + w * .02, y + .05 * math.sin(w * 1.1), .026) for w in range(17)], .018, m)
        else:
            o = recorte([(-.12, -.09), (.12, -.09), (0, .13)], m, (x, y, .02), 1, .01, (math.pi / 2, 0, a))
    co = [caja(0, 0, .05, .34, .24, .09, liso("9a98a8", .45), .02), caja(0, -.02, .1, .2, .05, .02, neg, .004), caja(0, -.02, .15, .15, .03, .12, liso("5a5868", .5), .008)]
    for q in range(2):
        co += [caja(-.42 + q * .84, -.3, .025, .2, .1, .035, liso(("9a98a8", "f04a5a")[q], .45), .016), caño([(-.42 + q * .84, -.25, .025), (-.3 + q * .6, -.12, .02), (-.08 + q * .16, -.12, .03)], .006, neg)]
    grupo(co, (1.02, -1.75, .03), 1, (0, 0, -.3))
    guitarra((-1.2, -1.72, .52), "electrica", "30d0b0", 1.42, (math.radians(-10), 0, math.radians(18)))
    ampli(1.62, -.98, 0, .56, .56, "20202a", "6a6a80", -.12)
    lp = liso("ffe8c0", .4, emite=3)
    # móvil de estrellas y luces
    bombitas((-2.4, -.2, 4.95), (2.4, -.2, 4.95), .55, 15, "ffc870", 9)
    area((-1.2, .6, 3.2), (.6, -2.5, .2), 60, 1.2, "fff0d0")
    foco((-3.6, 1.2, 4.6), (.9, -2.4, 0), 0, 40, "ffe0b0")
    area((0, -5.4, 4.3), (0, 0, 1.3), 300, 3.4, "fff0e0", None, False)
    area((2.2, -3, 4.6), (0, -.5, .6), 70, 1.6, "ffb8d8", None, False)
    punto((-.3, -.9, 1.35), 6, "80f0f0", .2)
    cielo("d8e0ff", .35)
    camara(-5.6, 1.45, 1.78, 71)


def subte():
    """estación de subte con bóveda de azulejos, formación llegando y rincón de músico callejero"""
    cielo("a0b0c8", .06)
    rnd = random.Random(134)
    R, zc = 3.35, 1.55
    boveda = azulejos("f4f0e4", "eae6d8", "a8a498", .3, .15, "y", .12, .5, .005, R, zc)
    n = 60
    v = [(R * math.cos(math.pi * i / n), y, zc + (R - .1) * math.sin(math.pi * i / n)) for y in (-6.5, 44) for i in range(n + 1)]
    me = bpy.data.meshes.new("bo")
    me.from_pydata(v, [], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)])
    pone(objeto("bo", me, (0, 0, 0), (0, 0, 0)), boveda, 0, True)
    bco, ver = azulejos("f8f4e8", "eeeadc", "a8a498", .3, .15, "y"), azulejos("0e5a4a", "147060", "0a3a30", .3, .15, "y")
    for s in (-1, 1):
        caja(s * (R + .05), 19, .7, .1, 51, 1.8, bco, 0)
        caja(s * (R + .02), 19, 1.62, .1, 51, .15, ver, 0)
        caja(s * (R + .02), 19, -.35, .12, 51, .9, ver, 0)
    # nervaduras de la bóveda
    ner = liso("0e5a4a", .25, barniz=.8)
    for k in range(9):
        y = -2.2 + k * 4.4
        caño([(R * .985 * math.cos(math.pi * i / 40), y, zc + (R - .14) * math.sin(math.pi * i / 40)) for i in range(41)], .07, ner)
    # andén
    pi = [caja(0, -90, 0, .59, .59, .06, revoque(a, b, 4, .15, .3), .006) for a, b in (("9a948a", "b4aea2"), ("8a847a", "a49e92"))]
    for j in range(-10, 40):
        for i in range(7):
            copia(pi[(i + j) % 2], (-3.1 + i * .6, j * .6, -.03))
    caja(-1.1, 19, -.55, 4.24, 51, 1.0, liso("4a4640", .9), 0)
    am = liso("f0b818", .5)
    caja(.78, 19, .004, .42, 51, .02, am, 0)
    pu = [cil(0, -90, 0, .028, .02, liso("d8a010", .5), n=14)]
    for j in range(150):
        for i in range(4):
            copia(pu[0], (.64 + i * .095, -4.5 + j * .13, .02))
    caja(1.02, 19, -.02, .1, 51, .07, liso("e8e4d8", .6), 0)
    # vías
    caja(2.3, 19, -1.0, 2.5, 51, .1, revoque("2a2622", "4a443c", 12, 1), 0)
    ri, du = liso("b0a8a0", .25, 1), madera("2a1c12", "4a3422", "x", .9, 0)
    for j in range(60):
        caja(2.3, -5 + j * .62, -.92, 2.1, .24, .1, du, .01)
    for x in (1.62, 2.98):
        caja(x, 19, -.8, .08, 51, .14, ri, .01)
    # formación
    ro, cre, ne, vi = liso("d8322c", .2, barniz=1), liso("f6eed8", .25, barniz=.9), liso("14141a", .4), liso("ffe6b0", .3, emite=1.7)
    xt, y0 = 2.28, 4.4
    m_ = 40

    def seccion(e, a, h, z):
        out = []
        for q in range(m_):
            t = 2 * math.pi * q / m_
            c, d = math.cos(t), math.sin(t)
            out.append((a * math.copysign(abs(c) ** (2 / e), c), z + h * math.copysign(abs(d) ** (2 / e), d)))
        return out

    def carro(ya, yb, frente):
        secs = [(ya + (.0 if not frente else .0), .86, 1.24), (ya + .1, .98, 1.38), (ya + .35, 1.04, 1.44), (yb - .1, 1.04, 1.44), (yb, 1.0, 1.4)]
        v, f = [], []
        for y, a, h in secs:
            v += [(xt + x, y, z) for x, z in seccion(6, a, h, .92)]
        for j in range(len(secs) - 1):
            for q in range(m_):
                f.append((j * m_ + q, (j + 1) * m_ + q, (j + 1) * m_ + (q + 1) % m_, j * m_ + (q + 1) % m_))
        f += [tuple(range(m_)), tuple(range(len(secs) * m_ - 1, (len(secs) - 1) * m_ - 1, -1))]
        me = bpy.data.meshes.new("ca")
        me.from_pydata(v, [], f)
        pone(objeto("ca", me, (0, 0, 0), (0, 0, 0)), cre, 0, True)
        caja(xt, (ya + yb) / 2 + .1, .2, 2.12, yb - ya - .3, .62, ro, .06)
        caja(xt, (ya + yb) / 2 + .1, 2.02, 2.1, yb - ya - .3, .12, ro, .03)
        x = xt - 1.045
        L = yb - ya
        for q in range(4):
            yy = ya + 1.0 + q * (L - 1.6) / 3.3
            for d in (0, .5):
                caja(x, yy + d, .92, .05, .46, 1.9, ro, .02)
                caja(x - .012, yy + d, 1.28, .04, .32, .86, vi, .02)
            if q < 3:
                for d in (1.15, 1.95):
                    caja(x, yy + d + .1, 1.32, .04, .72, .84, ne, .04)
                    caja(x - .012, yy + d + .1, 1.32, .04, .64, .76, vi, .03)
    carro(y0, y0 + 11, True)
    carro(y0 + 11.4, y0 + 22.4, False)
    carro(y0 + 22.8, y0 + 34, False)
    yf = y0 - .02
    caja(xt, yf, .28, 1.66, .06, .56, ro, .05)
    caja(xt, yf - .02, 1.5, 1.6, .06, .82, ne, .07)
    caja(xt, yf - .05, 1.5, 1.5, .04, .74, liso("2a3a50", .06, emite=.35, barniz=1), .06)
    caja(xt, yf - .07, 1.5, .06, .04, .78, cre, .01)
    caja(xt, yf - .02, 2.12, 1.3, .06, .26, ne, .04)
    letrero("DO RE MI", xt, yf - .06, 2.12, .19, liso("ffb020", .3, emite=6), .003)
    for s in (-1, 1):
        cil(xt + s * .62, yf - .05, .34, .13, .06, ne, (math.pi / 2, 0, 0), .01, n=36)
        cil(xt + s * .62, yf - .08, .34, .1, .04, liso("fff4d8", .2, emite=22), (math.pi / 2, 0, 0), .01, n=36)
        cil(xt + s * .36, yf - .05, .34, .06, .05, liso("ff3020", .3, emite=4), (math.pi / 2, 0, 0), .01, n=28)
        foco((xt + s * .62, yf - .2, .34), (xt + s * .4 - .5, -4, -.4), 260, 44, "fff0d0", .7, .08)
        caño([(xt + s * .16, yf - .06, .9), (xt + s * .12, yf - .1, 1.12)], .012, ri)
    caja(xt, yf - .06, -.12, 1.5, .12, .16, liso("3a3a40", .4, .7), .03)
    caja(xt, yf - .03, .78, .5, .03, .16, liso("f8f4e8", .4), .01)
    letrero("LÍNEA 6", xt, yf - .05, .78, .115, ne, .002)
    # pared izquierda: nombre de la estación en mosaico, carteles y bancos
    ora, az = liso("e8b040", .3, .6), azulejos("1c4a90", "2458a8", "102a50", .06, .06, "y", .15, 0, .004)
    for y in (2.2, 9.5, 17):
        caja(-R + .1, y, 1.62, .1, 2.9, .74, ner, .02)
        caja(-R + .14, y, 1.62, .1, 2.74, .6, az, 0)
        letrero("GUITARRA", -R + .2, y, 1.6, .42, liso("fff6e0", .3, emite=.25), .006, (math.pi / 2, 0, math.pi / 2))
    for y, c1, c2 in ((-.2, "f06a3a", "fff0d0"), (5.6, "38a0c8", "ffe060"), (13, "d83a6a", "fff0d0")):
        caja(-R + .12, y, 1.55, .08, .96, 1.3, liso("2a2a30", .3, .6), .02)
        caja(-R + .16, y, 1.55, .04, .86, 1.2, liso(c1, .3, emite=.55), 0)
        o = cil(-R + .185, y, 1.62, .28, .01, liso(c2, .4, emite=.6), (0, math.pi / 2, 0), 0, n=40)
        guitarra((-R + .22, y, 1.4), "electrica", "2a2030", .75, (0, .35, math.pi / 2))
    mad = madera("6a3a1c", "b8743c", "y", .4, .5)
    for y in (2.4, 9.6):
        for q in range(4):
            caja(-R + .32 + q * .11, y, .46, .09, 1.7, .035, mad, .01)
            caja(-R + .2 + .012 * q, y, .62 + q * .11, .03, 1.7, .09, mad, .01)
        for d in (-.7, .7):
            caño([(-R + .74, y + d, 0), (-R + .72, y + d, .43), (-R + .22, y + d, .43), (-R + .18, y + d, 1.0)], .022, liso("16181c", .4, .7))
    # carteles colgantes, reloj y lámparas globo
    hi = liso("16181c", .4, .7)
    for y in (1.0, 8, 15):
        for x in (-2.0, -.4):
            caño([(x, y, 3.45), (x, y, 4.6)], .014, hi)
        caja(-1.2, y, 3.2, 2.0, .12, .5, liso("0e3a6a", .3, barniz=.6), .03)
        letrero("ANDÉN 2", -1.38, y - .065, 3.2, .25, liso("ffffff", .4, emite=1.4), .003)
        cil(-.44, y - .07, 3.2, .15, .02, am, (math.pi / 2, 0, 0), .004, n=36)
        letrero("♪", -.44, y - .085, 3.2, .24, ne, .002, fuente="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    lu = liso("fff0d0", .4, emite=5)
    for k in range(9):
        y = -3.2 + k * 3.3
        for x in (-1.75, .55):
            caño([(x, y, 3.95), (x, y, 5)], .014, ora)
            cil(x, y, 3.92, .07, .06, ora, n=24)
            bola(x, y, 3.74, .17, lu)
            if k < 7:
                punto((x, y, 3.5), 62, "ffe4b8", .17)
    # rincón del músico callejero
    ampli(-1.62, -.62, 0, .62, .62, "1c1c22", "a88a5a", .2)
    guitarra((-1.22, -1.62, .52), "electrica", "ffb030", 1.42, (math.radians(-10), 0, math.radians(17)))
    fu, fe = liso("2a1c16", .5, barniz=.2), tela("7a1420", "a02030", 90)
    p = [(x * 1.5, z * 1.42) for x, z in ((0, -.3), (.2, -.27), (.25, -.13), (.17, .02), (.19, .16), (.12, .3), (.07, .34), (.07, .8), (.09, 1.0), (-.09, 1.0), (-.07, .8), (-.07, .34), (-.12, .3), (-.19, .16), (-.17, .02), (-.25, -.13), (-.2, -.27))]
    pz = [recorte(p, fu, (0, 0, 0), 1, .13), recorte([(x * .9, z * .95 + .01) for x, z in p], fe, (0, -.004, 0), 1, .03)]
    cp_ = suaviza(p, 4)
    bor = caño([(x, -.035, z) for x, z in cp_], .034, liso("1a100c", .45, barniz=.3), True)
    tapa = [recorte(p, fu, (0, 0, 0), 1, .05), recorte([(x * .9, z * .95 + .01) for x, z in p], fe, (0, -.004, 0), 1, .03)]
    grupo(tapa, (.98, -1.2, .16), .82, (-.42, 0, -.95))
    g = grupo(pz + [bor], (.55, -1.55, .15), .82, (-math.pi / 2, 0, -.95))
    mo = [liso("e8c050", .25, 1), liso("d0d4dc", .25, 1), liso("c07840", .3, 1)]
    for q in range(34):
        a, r_ = q * 2.4, .03 * math.sqrt(q) * 1.15
        cil(.62 + r_ * math.cos(a) * 1.15, -1.42 + r_ * math.sin(a), .165 + .004 * (q % 3), .026, .006, mo[q % 3], (rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), 0), .001, n=22)
    area((-.4, -5.5, 4.0), (-.2, 0, 1.0), 170, 3, "fff0e0", None, False)
    niebla(.006, "e8e4d8", ((0, 12, 2), (6.4, 38, 6)))
    camara(-5.6, 1.42, 1.72, 71)
