"""Fondos en 3D de alta calidad, gratis: escenas modeladas y renderizadas con Blender (Cycles).

Preparar una vez:  uv venv --python 3.13 /tmp/bl && uv pip install --python /tmp/bl/bin/python "bpy==5.2.6" pillow
Uso:  /tmp/bl/bin/python herramientas/fondos3d.py 80 81          (final 1080x1920 en fondos/)
      CHICO=0.33 MUESTRAS=32 SALIDA=/tmp/pru /tmp/bl/bin/python herramientas/fondos3d.py 80   (prueba)
El piso empieza a 2/3 de la altura y el centro de abajo queda libre: ahí va el personaje.
"""
import glob, math, os, random, sys
import warnings
warnings.filterwarnings('ignore')
import bpy
import bmesh
from mathutils import Euler, Vector, noise

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SALIDA = os.environ.get("SALIDA", REPO + "/fondos")
CHICO = float(os.environ.get("CHICO", 1))
MUESTRAS = int(os.environ.get("MUESTRAS", 128))
C = bpy.context


def smooth(k):
    k = max(0, min(1, k))
    return k * k * (3 - 2 * k)


# ---------- materiales ----------
def rgb(h):
    """hex sRGB -> lineal"""
    v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v) + (1,)


def nuevo(nombre):
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    nt = m.node_tree
    return m, nt, nt.nodes["Principled BSDF"]


def liso(h, rug=.5, metal=0, emite=0, barniz=0, tela=0, vidrio=0):
    m, nt, b = nuevo("liso")
    b.inputs["Base Color"].default_value = rgb(h)
    b.inputs["Roughness"].default_value = rug
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = barniz
    b.inputs["Sheen Weight"].default_value = tela
    b.inputs["Transmission Weight"].default_value = vidrio
    if emite:
        b.inputs["Emission Color"].default_value = rgb(h)
        b.inputs["Emission Strength"].default_value = emite
    return m


def textura(nt, tipo, escala, vec=(1, 1, 1), coord="Object", **kw):
    tc, mp = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = vec
    nt.links.new(tc.outputs[coord], mp.inputs["Vector"])
    t = nt.nodes.new(tipo)
    nt.links.new(mp.outputs["Vector"], t.inputs["Vector"])
    t.inputs["Scale"].default_value = escala
    for k, v in kw.items():
        t.inputs[k].default_value = v
    return t


def rampa(nt, fac, paradas):
    r = nt.nodes.new("ShaderNodeValToRGB")
    e = r.color_ramp.elements
    while len(e) < len(paradas):
        e.new(.5)
    for q, (p, c) in zip(e, paradas):
        q.position, q.color = p, rgb(c)
    nt.links.new(fac, r.inputs["Fac"])
    return r


def relieve(nt, b, fac, fuerza, dist=.02):
    n = nt.nodes.new("ShaderNodeBump")
    n.inputs["Strength"].default_value = fuerza
    n.inputs["Distance"].default_value = dist
    nt.links.new(fac, n.inputs["Height"])
    nt.links.new(n.outputs["Normal"], b.inputs["Normal"])


def madera(oscuro, claro, eje="x", rug=.45, barniz=.15, escala=1.0):
    """veta estirada a lo largo del eje"""
    m, nt, b = nuevo("madera")
    v = [9, 9, 9]
    v["xyz".index(eje)] = .7
    t = textura(nt, "ShaderNodeTexNoise", 2.2 * escala, tuple(v), Detail=9, Roughness=.62, Distortion=1.1)
    r = rampa(nt, t.outputs["Fac"], [(.3, oscuro), (.52, claro), (.72, oscuro)])
    # cada tabla, un tono distinto
    info = nt.nodes.new("ShaderNodeObjectInfo")
    hs = nt.nodes.new("ShaderNodeHueSaturation")
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = .72, 1.2
    nt.links.new(info.outputs["Random"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], hs.inputs["Value"])
    nt.links.new(r.outputs["Color"], hs.inputs["Color"])
    nt.links.new(hs.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rug
    b.inputs["Coat Weight"].default_value = barniz
    relieve(nt, b, t.outputs["Fac"], .25, .01)
    return m


def revoque(h, h2, escala=3, fuerza=.25, rug=.9):
    m, nt, b = nuevo("revoque")
    t = textura(nt, "ShaderNodeTexNoise", escala, Detail=10, Roughness=.65)
    r = rampa(nt, t.outputs["Fac"], [(.35, h), (.7, h2)])
    nt.links.new(r.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rug
    f = textura(nt, "ShaderNodeTexNoise", escala * 12, Detail=6)
    relieve(nt, b, f.outputs["Fac"], fuerza, .02)
    return m


def tela(h, h2=None, escala=160):
    m, nt, b = nuevo("tela")
    t = textura(nt, "ShaderNodeTexNoise", escala, Detail=3)
    r = rampa(nt, t.outputs["Fac"], [(.35, h), (.7, h2 or h)])
    nt.links.new(r.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = .95
    b.inputs["Sheen Weight"].default_value = .5
    relieve(nt, b, t.outputs["Fac"], .4, .004)
    return m


# ---------- piezas ----------
def pone(o, mat, bisel=0, suave=False, seg=3):
    if mat:
        o.data.materials.append(mat)
    if bisel:
        md = o.modifiers.new("b", "BEVEL")
        md.width, md.segments, md.limit_method = bisel, seg, "ANGLE"
    if suave or bisel:
        for p in o.data.polygons:
            p.use_smooth = True
        if bisel:
            w = o.modifiers.new("w", "WEIGHTED_NORMAL")
            w.keep_sharp = True
    return o


def objeto(nombre, me, loc, rot):
    o = bpy.data.objects.new(nombre, me)
    C.collection.objects.link(o)
    o.location, o.rotation_euler = loc, rot
    return o


def caja(x, y, z, a, b, c, mat, bisel=.01, rot=(0, 0, 0)):
    """centro x, y, z; ancho a (x), fondo b (y), alto c (z). Sin bpy.ops: con miles de piezas es muchísimo más rápido"""
    me = bpy.data.meshes.new("caja")
    q = [(i * a / 2, j * b / 2, k * c / 2) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    me.from_pydata(q, [], [(0, 1, 3, 2), (2, 3, 7, 6), (6, 7, 5, 4), (4, 5, 1, 0), (2, 6, 4, 0), (7, 3, 1, 5)])
    return pone(objeto("caja", me, (x, y, z), rot), mat, min(bisel, .45 * min(a, b, c)))


def cil(x, y, z, r, h, mat, rot=(0, 0, 0), bisel=.005, r2=None, n=64):
    me, r2 = bpy.data.meshes.new("cil"), r if r2 is None else r2
    q = [(R * math.sin(2 * math.pi * k / n), R * math.cos(2 * math.pi * k / n), d) for R, d in ((r, -h / 2), (r2, h / 2)) for k in range(n)]
    me.from_pydata(q, [], [(k, n + k, n + (k + 1) % n, (k + 1) % n) for k in range(n)] + [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))])
    return pone(objeto("cil", me, (x, y, z), rot), mat, bisel, True)


def bola(x, y, z, r, mat, esc=(1, 1, 1)):
    """esfera liviana: comparte la malla entre todas las del mismo material"""
    k = "bola_" + mat.name
    me = bpy.data.meshes.get(k)
    if not me:
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=20, radius=1)
        me = bpy.data.meshes.new(k)
        bm.to_mesh(me)
        bm.free()
        me.materials.append(mat)
        for q in me.polygons:
            q.use_smooth = True
    o = bpy.data.objects.new("bola", me)
    C.collection.objects.link(o)
    o.location, o.scale = (x, y, z), tuple(r * e for e in esc)
    C.view_layer.objects.active = o
    return o


def aro(x, y, z, r, g, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=g, location=(x, y, z), rotation=rot, major_segments=72, minor_segments=16)
    return pone(C.object, mat, 0, True)


def caño(pts, g, mat, cerrado=False):
    cu = bpy.data.curves.new("c", "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = "3D", g, 4
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts):
        p.co = (*q, 1)
    sp.use_cyclic_u = cerrado
    o = bpy.data.objects.new("c", cu)
    C.collection.objects.link(o)
    cu.materials.append(mat)
    return o


def silueta(pts, grosor, mat, bisel=.012, huecos=()):
    """forma plana (x, z) con espesor, mirando a cámara (-y); suavizada"""
    cu = bpy.data.curves.new("s", "CURVE")
    cu.dimensions, cu.fill_mode, cu.extrude, cu.bevel_depth, cu.bevel_resolution, cu.resolution_u = "2D", "BOTH", grosor / 2, bisel, 3, 16
    for lista, suave in [(pts, True)] + [(h, True) for h in huecos]:
        sp = cu.splines.new("BEZIER")
        sp.bezier_points.add(len(lista) - 1)
        for p, q in zip(sp.bezier_points, lista):
            p.co = (q[0], q[1], 0)
            p.handle_left_type = p.handle_right_type = "AUTO" if len(q) < 3 else "VECTOR"
        sp.use_cyclic_u = True
    o = bpy.data.objects.new("s", cu)
    C.collection.objects.link(o)
    cu.materials.append(mat)
    o.rotation_euler = (math.pi / 2, 0, 0)
    return o


def grupo(objs, loc, esc=1, rot=(0, 0, 0)):
    e = bpy.data.objects.new("g", None)
    C.collection.objects.link(e)
    for o in objs:
        o.parent = e
    e.location, e.scale, e.rotation_euler = loc, (esc,) * 3, rot
    return e


AC = [(0, -.25), (.13, -.235), (.2, -.13), (.185, -.03), (.122, .07), (.125, .13), (.142, .18), (.11, .245), (0, .262)]
EL = [(0, -.21), (.12, -.215), (.165, -.12), (.13, -.01), (.118, .05), (.15, .13), (.135, .2), (.085, .185), (.05, .105), (0, .1),
      (-.05, .105), (-.08, .19), (-.13, .25), (-.165, .2), (-.14, .08), (-.115, .01), (-.15, -.1), (-.13, -.205)]
VI = [(0, -.18), (.075, -.175), (.105, -.11), (.085, -.055), (.056, -.035), (.055, .01), (.078, .035), (.088, .09), (.06, .15), (0, .16)]


def espejo(p):
    return p + [(-x, z) for x, z in reversed(p[1:-1])]


def guitarra(loc, tipo="acustica", color="c98a4a", esc=1, rot=(0, 0, 0)):
    oscuro, metal = liso("2a1a12", .35, barniz=.3), liso("d8d8dc", .22, 1)
    o = []
    if tipo == "electrica":
        cuerpo = liso(color, .18, barniz=1)
        o.append(silueta(EL, .035, cuerpo, .008))
        pg = silueta([(.02, .1), (.1, .06), (.085, -.02), (.105, -.1), (.03, -.13), (-.045, -.06), (-.05, .06)], .004, liso("f4f0e4", .3), .001)
        pg.location.y = -.028
        o.append(pg)
        for z in (.06, -.005, -.07):
            o.append(caja(0, -.036, z, .075, .012, .02, liso("1c1c20", .3), .006))
        o.append(caja(0, -.034, -.125, .085, .014, .03, metal, .004))
        for k in range(3):
            o.append(cil(.075 + k * .012, -.038, -.09 - k * .035, .012, .014, liso("f4f0e4", .3), (math.pi / 2, 0, 0), .003))
        zc, mast, frente = .1, "d8a865", -.03
    else:
        tapa = madera("8a4e22" if color == "c98a4a" else color, color, "z", .3, .6, 3)
        lado = liso("4a2413", .25, barniz=.8)
        o.append(silueta(espejo(AC), .085, lado, .006))
        t = silueta([(x * .965, z * .97) for x, z in espejo(AC)], .004, tapa, .002)
        t.location.y = -.05
        o.append(t)
        o.append(cil(0, -.054, .075, .048, .003, liso("0c0705", .9), (math.pi / 2, 0, 0), 0))
        o.append(aro(0, -.054, .075, .054, .0035, liso("2a1208", .3), (math.pi / 2, 0, 0)))
        o.append(caja(0, -.058, -.1, .13, .012, .02, oscuro, .004))
        zc, mast, frente = .25, "6b3d20", -.045
    o.append(caja(0, frente + .006, zc + .2, .05, .022, .42, liso(mast, .35, barniz=.4), .006))
    o.append(caja(0, frente - .006, zc + .17, .047, .006, .5, oscuro, .002))
    for k in range(13):
        o.append(caja(0, frente - .0095, zc + .4 - .42 * (1 - 2 ** (-k / 12)) * 1.6, .047, .002, .003, metal, 0))
    cab = silueta([(-.026, 0, 1), (.026, 0, 1), (.036, .05), (.034, .15), (0, .165), (-.034, .15), (-.036, .05)], .014, liso(mast if tipo == "electrica" else "2a1a12", .3, barniz=.6), .003)
    cab.location = (0, frente + .008, zc + .41)
    o.append(cab)
    for k in range(3):
        for s in (-1, 1):
            o.append(cil(s * .046, frente + .004, zc + .45 + k * .042, .007, .024, metal, (0, math.pi / 2, 0), .002, n=20))
    for k in range(6):
        o.append(cil(-.017 + k * .0068, frente - .016, (zc + .41 - .12) / 2, .0007 + .00015 * (5 - k), zc + .41 + .12, metal, n=8, bisel=0))
    return grupo(o, loc, esc, rot)


def violin(loc, esc=1, rot=(0, 0, 0), color="8a3a14"):
    b = madera("4a1a08", color, "z", .4, .25, 4)
    osc = liso("140a07", .3, barniz=.4)
    o = [silueta(espejo(VI), .035, b, .01)]
    for s in (-1, 1):
        o.append(caño([(s * .038, -.03, .035), (s * .03, -.03, .015), (s * .04, -.03, -.015), (s * .034, -.03, -.035)], .0022, osc))
    o += [caja(0, -.034, .1, .024, .014, .24, osc, .004), caja(0, -.03, -.115, .03, .012, .09, osc, .005),
          caja(0, -.036, -.03, .045, .02, .012, liso("d6a868", .4), .003), caja(0, -.012, .24, .016, .02, .16, b, .005),
          cil(0, -.012, .33, .017, .024, b, (0, math.pi / 2, 0), .004)]
    for k in range(4):
        o.append(caja(0, -.012, .27 + k * .013, .06, .006, .006, osc, .002))
        o.append(cil(-.007 + k * .0047, -.045, .1, .0007, .4, liso("e8e0d0", .3, 1), n=8, bisel=0))
    return grupo(o, loc, esc, rot)


def ampli(x, y, z, a, h, color="1c1c20", rej="8a7a5c", ang=0):
    base = [caja(0, 0, 0, a, .3, h, tela(color, "2c2c32", 220), .025),
            caja(0, -.152, -.08 * h, a * .88, .02, h * .72, tela(rej, "5c5040", 260), .008),
            caja(0, -.155, h * .38, a * .88, .02, h * .13, liso("d8c49a", .35, .6), .006),
            caja(0, 0, h / 2 + .015, a * .3, .04, .02, liso("3a2418", .5), .008)]
    for k in range(6):
        base.append(cil(-a * .34 + k * a * .12, -.172, h * .38, .016, .024, liso("16161a", .3), (math.pi / 2, 0, 0), .003, n=24))
    base.append(bola(a * .37, -.168, h * .38, .012, liso("ff3020", .3, emite=12)))
    return grupo(base, (x, y, z + h / 2), 1, (0, 0, ang))


def maceta(x, y, z, s=1, color="c0603a", semilla=0):
    rnd = random.Random(semilla)
    o = [cil(0, 0, .13, .1, .26, liso(color, .6), r2=.15, bisel=.012), cil(0, 0, .25, .135, .02, revoque("2a1a12", "4a3020", 30), bisel=0)]
    v = [liso(c, .45, barniz=.2) for c in ("2f6b3a", "3d8a48", "255a32")]
    for k in range(18):
        a, inc, l = rnd.uniform(0, 6.28), rnd.uniform(.25, 1.1), rnd.uniform(.35, .7)
        px, pz = l * math.sin(inc), l * math.cos(inc)
        o.append(caño([(0, 0, .25), (px * .5 * math.cos(a), px * .5 * math.sin(a), .25 + pz * .7), (px * math.cos(a), px * math.sin(a), .25 + pz)], .004, v[2]))
        h = bola(px * math.cos(a), px * math.sin(a), .25 + pz, .11, v[k % 3], (1, .45, .06))
        h.rotation_euler = (rnd.uniform(-.4, .4), inc * .9, a)
        o.append(h)
    return grupo(o, (x, y, z), s)


# ---------- ambientes, luz y cámara ----------
def limpiar():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    w = bpy.data.worlds.new("w")
    C.scene.world = w
    w.use_nodes = True


def cielo(h, fuerza):
    b = C.scene.world.node_tree.nodes["Background"]
    b.inputs[0].default_value, b.inputs[1].default_value = rgb(h), fuerza


def cielo_degrade(paradas, fuerza=1):
    """paradas (altura -1..1 -> 0..1, color)"""
    nt = C.scene.world.node_tree
    b = nt.nodes["Background"]
    tc, sx = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ")
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = -.1, .7
    nt.links.new(tc.outputs["Generated"], sx.inputs[0])
    nt.links.new(sx.outputs["Z"], mr.inputs["Value"])
    r = rampa(nt, mr.outputs["Result"], paradas)
    nt.links.new(r.outputs["Color"], b.inputs[0])
    b.inputs[1].default_value = fuerza


def niebla(densidad, h="ffffff", caja_=((0, 2, 2.5), (9, 14, 9))):
    m = bpy.data.materials.new("niebla")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.remove(nt.nodes["Principled BSDF"])
    v = nt.nodes.new("ShaderNodeVolumeScatter")
    v.inputs["Color"].default_value, v.inputs["Density"].default_value, v.inputs["Anisotropy"].default_value = rgb(h), densidad, .45
    nt.links.new(v.outputs[0], nt.nodes["Material Output"].inputs["Volume"])
    (x, y, z), (a, b, c) = caja_
    caja(x, y, z, a, b, c, m, 0)


def sol(rot, fuerza, h="fff0d8", ang=.02):
    bpy.ops.object.light_add(type="SUN", rotation=[math.radians(r) for r in rot])
    l = C.object.data
    l.energy, l.color, l.angle = fuerza, rgb(h)[:3], ang


def area(loc, hacia, fuerza, tam=1, h="ffffff", tam2=None, brillo=True):
    bpy.ops.object.light_add(type="AREA", location=loc)
    o = C.object
    o.rotation_euler = (Vector(hacia) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    o.data.energy, o.data.size, o.data.color = fuerza, tam, rgb(h)[:3]
    if tam2:
        o.data.shape, o.data.size_y = "RECTANGLE", tam2
    o.visible_camera, o.visible_glossy = False, brillo


def foco(loc, hacia, fuerza, abre=40, h="ffffff", blando=.6, r=.05):
    bpy.ops.object.light_add(type="SPOT", location=loc)
    o = C.object
    o.rotation_euler = (Vector(hacia) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    o.data.energy, o.data.spot_size, o.data.color, o.data.spot_blend, o.data.shadow_soft_size = fuerza, math.radians(abre), rgb(h)[:3], blando, r


def punto(loc, fuerza, h="ffd0a0", r=.05):
    bpy.ops.object.light_add(type="POINT", location=loc)
    C.object.data.energy, C.object.data.color, C.object.data.shadow_soft_size = fuerza, rgb(h)[:3], r


def lampara(x, y, z, techo, fuerza=40, color="2c5a50", h="ffc890"):
    """colgante con pantalla"""
    caño([(x, y, z + .2), (x, y, techo)], .008, liso("141414", .5))
    cil(x, y, z + .1, .24, .2, liso(color, .3, barniz=.6), r2=.05, bisel=.004)
    bola(x, y, z + .02, .06, liso(h, .3, emite=25))
    punto((x, y, z - .08), fuerza, h, .08)


def bombitas(p0, p1, cae, n, h="ffc070", fuerza=30, luz=0):
    pts = [tuple(a + (b - a) * k / 40 for a, b in zip(p0, p1)) for k in range(41)]
    pts = [(x, y, z - cae * math.sin(math.pi * k / 40)) for k, (x, y, z) in enumerate(pts)]
    caño(pts, .006, liso("181818", .6))
    m = liso(h, .3, emite=fuerza)
    for k in range(n):
        x, y, z = pts[int((k + .5) * 40 / n)]
        cil(x, y, z - .03, .012, .05, liso("181818", .5), n=16)
        bola(x, y, z - .08, .032, m)
        if luz:
            punto((x, y - .1, z - .1), luz, h)


def piso_tablas(mat, x0=-3, x1=3, y0=-6, y1=0, ancho=.19):
    caja((x0 + x1) / 2, (y0 + y1) / 2, -.08, x1 - x0 + 2, y1 - y0 + 2, .06, liso("0a0604", 1), 0)
    x, k = x0, 0
    rnd = random.Random(3)
    while x < x1:
        y = y0 - rnd.uniform(0, 1.5)
        while y < y1:
            l = rnd.uniform(1.4, 2.4)
            caja(x + ancho / 2, min(y + l / 2, y1 - .001 + l / 2), -.02, ancho - .004, l - .004, .04, mat, .003)
            y += l
        x += ancho


def pared_tablas(mat, x0, x1, y, z0, z1, ancho=.2, vertical=True):
    n = int(((x1 - x0) if vertical else (z1 - z0)) / ancho)
    for k in range(n + 1):
        if vertical:
            caja(x0 + (k + .5) * ancho, y + .03, (z0 + z1) / 2, ancho - .006, .05, z1 - z0, mat, .006)
        else:
            caja((x0 + x1) / 2, y + .03, z0 + (k + .5) * ancho, x1 - x0, .05, ancho - .006, mat, .006)


def ladrillos(x0, x1, y, z0, z1, colores, junta="b0a090", a=.24, h=.075, semilla=1, lado=None):
    """pared de ladrillos de verdad (cada uno con su bisel y su tono)"""
    rnd = random.Random(semilla)
    ms = [revoque(c, c2, 14, .5) for c, c2 in colores]
    caja((x0 + x1) / 2, y + .07, (z0 + z1) / 2, x1 - x0, .1, z1 - z0, revoque(junta, junta, 20, .6), 0)
    f, z = 0, z0
    base = {}
    while z < z1:
        x = x0 - (a / 2 if f % 2 else 0)
        while x < x1:
            k = rnd.randrange(len(ms))
            if k not in base:
                base[k] = caja(0, -50, 0, a - .012, .07, h - .012, ms[k], .006)
            o = base[k].copy()
            o.location = (x + a / 2, y + .02 + rnd.uniform(-.006, .006), z + h / 2)
            C.collection.objects.link(o)
            x += a
        z, f = z + h, f + 1


def camara(y=-5.5, z=1.32, mira=1.32, fov=70, foco_en=5.2, apertura=0, x=0, mx=0):
    bpy.ops.object.camera_add(location=(x, y, z))
    o = C.object
    o.rotation_euler = (Vector((mx, 0, mira)) - Vector((x, y, z))).to_track_quat("-Z", "Y").to_euler()
    o.data.sensor_fit, o.data.angle = "VERTICAL", math.radians(fov)
    if apertura:
        o.data.dof.use_dof, o.data.dof.focus_distance, o.data.dof.aperture_fstop = True, foco_en, apertura
    C.scene.camera = o


def render(nombre, exposicion=0, contraste="AgX - Medium High Contrast"):
    s = C.scene
    s.render.engine = "CYCLES"
    s.cycles.samples, s.cycles.use_denoising, s.cycles.use_adaptive_sampling = MUESTRAS, True, True
    s.cycles.denoising_prefilter, s.cycles.adaptive_threshold = "ACCURATE", .025
    s.cycles.max_bounces, s.cycles.sample_clamp_indirect, s.cycles.volume_bounces = 8, 6, 1
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = 1080, 1920, int(100 * CHICO)
    s.view_settings.view_transform = "AgX"
    try:
        s.view_settings.look = contraste
    except TypeError:
        pass
    s.view_settings.exposure = exposicion
    s.render.image_settings.file_format, s.render.image_settings.quality = "JPEG", 95
    s.render.filepath = f"{SALIDA}/{nombre}.jpg"
    bpy.ops.render.render(write_still=True)
    from PIL import Image, ImageStat
    if ImageStat.Stat(Image.open(s.render.filepath).convert("L")).mean[0] < 12:
        raise SystemExit("Error: salió negro " + nombre)


# ---------- escenas ----------
def taller():
    """taller de violines con ventanal y sol de tarde"""
    piso_tablas(madera("5a3218", "a8703c", "y", .35, .3))
    m = revoque("8f8878", "b8ae98")
    for a, b, c, d in ((-3, -.85, 0, 5.6), (.85, 3, 0, 5.6), (-.85, .85, 0, 1.15), (-.85, .85, 3.75, 5.6)):
        caja((a + b) / 2, .1, (c + d) / 2, b - a, .2, d - c, m, 0)
    for s in (-1, 1):
        caja(s * 2.35, -3, 2.8, .1, 6.4, 5.6, m, 0)
    viga = madera("2e1a0e", "5a3820", "x", .6, 0)
    vigy = madera("2e1a0e", "5a3820", "y", .6, 0)
    caja(0, -3, 5.0, 5, 7, .1, m, 0)
    for x in (-1.6, -.5, .6, 1.7):
        caja(x, -3, 4.85, .2, 7, .24, vigy, .015)
    marco = madera("3a2212", "6b4022", "z", .5, .2)
    for x in (-.85, 0, .85):
        caja(x, -.02, 2.45, .09, .16, 2.7, marco, .012)
    for z in (1.12, 2.0, 2.9, 3.78):
        caja(0, -.02, z, 1.8, .16, .09, marco, .012)
    caja(0, -.12, 1.08, 2.0, .34, .05, viga, .012)
    # afuera: colinas y casitas
    caja(0, 14, 2, 40, .1, 30, liso("ffd496", 1, emite=2.2), 0)
    for x, z, a, t in ((-2.6, 1.5, 1.5, "c87a50"), (-.6, 1.9, 1.3, "e0a070"), (1.6, 1.4, 1.7, "b86a48"), (.7, 2.6, .6, "d89060")):
        caja(x, 9, z, a, 1, z * 2, liso(t, .9, emite=.75), .02)
        for q in range(int(z * 2 / .55)):
            for w in (-.25, .25):
                caja(x + w * a, 8.48, z * 2 - .4 - q * .55, a * .16, .05, .26, liso("8a4a34", .9, emite=.5), .01)
        cil(x, 9, z * 2 + .35, a * .78, .7, liso("a8482c", .9, emite=.6), (0, 0, math.pi / 4), r2=.05, n=4)
    # banco de trabajo
    t = madera("6b4022", "b57c44", "x", .5, .1)
    caja(0, -.55, .9, 3.9, .75, .09, t, .015)
    for x in (-1.8, 1.8):
        for y in (-.82, -.28):
            caja(x, y, .43, .12, .12, .86, t, .012)
    caja(0, -.55, .3, 3.6, .6, .05, t, .01)
    for k, (x, c) in enumerate(((-1.75, "8a2a18"), (-1.58, "d09030"), (-1.43, "5a2a14"), (1.5, "c06a28"), (1.68, "3a1a10"), (1.82, "e0b060"))):
        cil(x, -.4, 1.05, .055, .2, liso(c, .08, vidrio=.5, barniz=1))
        cil(x, -.4, 1.175, .03, .05, liso("b08a5a", .8))
    violin((-1.05, -.6, 1.13), 1.15, (math.radians(-72), 0, math.radians(28)), "b86a30")
    for x, a in ((.75, .3), (.95, .1), (1.15, -.2)):
        caja(x, -.7, .965, .03, .24, .03, madera("8a5a30", "d0a060"), .008, (0, 0, a))
        caja(x + .16 * math.sin(-a), -.7 + .16 * math.cos(a), .965, .024, .12, .012, liso("c8ccd0", .2, 1), .002, (0, 0, a))
    for x, z in ((-1.95, .42), (-1.5, .4), (1.5, .42), (1.95, .4)):
        caja(x, -.55, z, .32, .42, .2, madera("7a4a28", "c08a50"), .02)
    # violines colgados
    for s in (-1, 1):
        caño([(s * .98, -.25, 3.55), (s * 2.3, -.25, 3.55)], .018, liso("2a1a12", .4, .6))
        for k, c in enumerate(("a04a18", "7a2a10", "b8622a")):
            x = s * (1.15 + k * .4)
            caño([(x, -.25, 3.55), (x, -.25, 3.2)], .004, liso("d8c8a8", .8))
            violin((x, -.25, 2.76), 1.32, (0, 0, .25 * (k - 1) * s), c)
        for k, c in enumerate(("8a3a14", "c07838", "6a2410")):
            x = s * (1.2 + k * .38)
            violin((x, -.12, 1.85), 1.1, (0, .06 * s, 0), c)
    guitarra((-2.0, -1.5, .42), "acustica", "d09a5a", 1.55, (math.radians(-12), 0, math.radians(38)))
    violin((1.95, -1.35, .55), 0.01)
    cil(1.85, -1.5, .55, .24, .06, t, bisel=.015)
    for k in range(3):
        q = k * 2.09
        cil(1.85 + .15 * math.cos(q), -1.5 + .15 * math.sin(q), .27, .022, .55, t, (.14 * math.sin(q), -.14 * math.cos(q), 0))
    rnd = random.Random(5)
    vir = madera("b88048", "ecc488")
    for _ in range(40):
        aro(rnd.choice([-1, 1]) * rnd.uniform(.9, 2.1), rnd.uniform(-2.2, -.6), .02, rnd.uniform(.015, .035), .004, vir, (rnd.uniform(0, 3), rnd.uniform(0, 3), 0))
    sol((52, 0, 200), 0)
    bpy.ops.object.light_add(type="SUN", rotation=(math.radians(-58), 0, math.radians(-12)))
    C.object.data.energy, C.object.data.color, C.object.data.angle = 15, rgb("ffdcb0")[:3], .015
    area((0, -1.3, 3.4), (0, -4, .4), 40, 1.7, "ffe0b8", 1.6)
    area((0, -5, 4.5), (0, 0, 1.8), 190, 3, "fff0dc")
    niebla(.014, "ffe6c4", ((0, -2.4, 2.4), (4.6, 5, 4.9)))
    cielo("ffd8b0", .25)
    camara()


def iglesia():
    """capilla de madera con vitrales"""
    piso_tablas(madera("5a3218", "a8703c", "y", .3, .5))
    blanca = madera("cdbb9a", "f0e4cc", "x", .7, 0)
    pared_tablas(blanca, -2.6, 2.6, .1, 0, 6, .17, False)
    blancay = madera("cdbb9a", "f0e4cc", "y", .7, 0)
    for s in (-1, 1):
        for k in range(34):
            caja(s * 2.4, -3, .09 + k * .17, .05, 6.4, .164, blancay, .006)
    osc = madera("2e1a0e", "643c20", "z", .45, .3)
    oscx = madera("2e1a0e", "643c20", "x", .45, .3)
    oscy = madera("2e1a0e", "643c20", "y", .45, .3)
    # techo a dos aguas con cabreadas
    for s in (-1, 1):
        caja(s * 1.45, -3, 5.0, 3.2, 7, .08, oscy, 0, (0, s * math.radians(38), 0))
        for y in (-.3, -2.2):
            caja(s * 1.4, y, 4.86, 3.1, .16, .16, oscx, .015, (0, s * math.radians(38), 0))
    for y in (-.3, -2.2):
        caja(0, y, 4.25, 4.8, .16, .16, oscx, .015)
    cols = ["d01810", "f08a00", "1050c0", "108a38", "7a18a8", "f0c010", "0090a8"]
    vid = [liso(c, .2, emite=1.1) for c in cols]
    rnd = random.Random(8)
    plomo = liso("241812", .5, .3)
    for x, a, z0, z1 in ((0, .52, 1.75, 3.55), (-1.6, .36, 1.6, 2.9), (1.6, .36, 1.6, 2.9)):
        n = 6 if x == 0 else 4
        lado = 2 * a / n
        z = z0
        while z < z1 + a:
            for i in range(n):
                cx, cz = x - a + (i + .5) * lado, z + lado / 2
                if cz > z1 and (cx - x) ** 2 + (cz - z1) ** 2 > (a * .98) ** 2:
                    continue
                cruz = x == 0 and ((i in (2, 3) and z0 + .25 < cz < z1 + .25) or (2.75 < cz < 3.1 and 0 < i < 5))
                caja(cx, .06, cz, lado - .012, .02, lado - .012, liso("fff0c8", .2, emite=3) if cruz else rnd.choice(vid), .002)
            z += lado
        caja(x, .075, (z0 + z1) / 2, 2 * a, .02, z1 - z0, plomo, 0)
        cil(x, .077, z1, a, .02, plomo, (math.pi / 2, 0, 0), 0)
        arco = [(x - a - .04, .02, z0 - .04), (x - a - .04, .02, z1)] + [(x - (a + .04) * math.cos(q * math.pi / 24), .02, z1 + (a + .04) * math.sin(q * math.pi / 24)) for q in range(25)] + [(x + a + .04, .02, z0 - .04)]
        caño(arco, .055, osc)
        caja(x, -.02, z0 - .07, 2 * a + .3, .2, .07, oscx, .015)
    # bancos a los costados del pasillo
    for y in (-.75, -1.7, -2.65):
        for s in (-1, 1):
            cx = s * 1.72
            caja(cx, y, .46, 1.3, .38, .05, oscx, .012)
            caja(cx, y + .2, .74, 1.3, .045, .56, oscx, .012, (math.radians(-7), 0, 0))
            caja(cx - s * .63, y + .02, .5, .06, .5, 1.0, osc, .02)
    caja(0, -1.8, .006, 1.05, 4.6, .012, tela("7a1420", "9a2430", 200), .004)
    # atril y cruz, velas
    caja(0, -.35, .08, 2.3, .7, .16, oscx, .015)
    for x in (-.85, .85):
        cil(x, -.35, .55, .03, .8, liso("d0a040", .25, 1))
        cil(x, -.35, 1.0, .06, .1, liso("d0a040", .25, 1), r2=.075)
        cil(x, -.35, 1.14, .035, .2, liso("fff4dc", .5))
        bola(x, -.35, 1.28, .02, liso("ffb040", .3, emite=60), (1, 1, 1.9))
        punto((x, -.45, 1.35), 9, "ffb060")
    guitarra((.42, -.4, .72), "acustica", "d09a5a", 1.35, (math.radians(-10), 0, math.radians(-10)))
    for x in (-1.25, 1.25):
        lampara(x, -1.6, 3.2, 4.3, 26, "3a2a20", "ffd09a")
    for x, h in ((0, "ffd890"), (-1.6, "ff9a70"), (1.6, "80b0ff")):
        foco((x, .0, 3.6), (x * .5, -4.2, 0), 420, 42, h, .7, .15)
    area((0, -5.4, 4), (0, 0, 1.8), 110, 3, "ffe4c0")
    niebla(.012, "fff0d8", ((0, -2.4, 2.6), (4.7, 5, 5.2)))
    cielo("ffe8c8", .3)
    camara()


def vinilos():
    """disquería: pared turquesa llena de discos y bandejas"""
    m, nt, b = nuevo("piso")
    t = textura(nt, "ShaderNodeTexChecker", 1.9)
    t.inputs["Color1"].default_value, t.inputs["Color2"].default_value = rgb("f0dcb8"), rgb("c8583c")
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value, b.inputs["Coat Weight"].default_value = .22, .5
    caja(0, -3, -.05, 6, 7, .1, m, 0)
    pared = revoque("0f6a70", "17868a", 2, .12)
    caja(0, .1, 2.8, 6, .2, 5.6, pared, 0)
    for s in (-1, 1):
        caja(s * 2.4, -3, 2.8, .1, 6.4, 5.6, pared, 0)
    caja(0, -3, 5.1, 6, 7, .1, revoque("efe0c4", "f6ecd8"), 0)
    cols = ["f0b428", "e0483c", "f4ead4", "ee7a30", "48b8a8", "e85a92", "5a78d8"]
    negro, nt, b = nuevo("vinilo")
    b.inputs["Base Color"].default_value = rgb("0c0c10")
    b.inputs["Roughness"].default_value = .28
    b.inputs["Coat Weight"].default_value = .6
    w = textura(nt, "ShaderNodeTexWave", 24)
    w.wave_type, w.rings_direction = "RINGS", "Z"
    relieve(nt, b, w.outputs["Fac"], .5, .003)
    et = [liso(c, .4) for c in cols]
    rnd = random.Random(4)
    for f in range(6):
        for c in range(-3, 4):
            x, z = c * .72 + (f % 2) * .36, 1.75 + f * .6
            if abs(x) > 2.25:
                continue
            r = .285
            cil(x, -.03, z, r, .012, negro, (math.pi / 2, 0, 0), .004, n=96)
            cil(x, -.04, z, .1, .008, et[(f * 2 + c) % 7], (math.pi / 2, 0, 0), .002)
            cil(x, -.046, z, .012, .006, liso("0c0c10", .5), (math.pi / 2, 0, 0), 0)
    # bateas con discos
    mm = madera("8a5228", "d49a58", "x", .4, .3)
    for s in (-1, 1):
        for y in (-.55, -1.75):
            cx = s * 1.62
            caja(cx, y, .5, 1.36, .86, .1, mm, .012)
            for yy in (-.42, .42):
                caja(cx, y + yy, .72, 1.36, .05, .36, mm, .012)
            for xx in (-.66, 0, .66):
                caja(cx + xx, y, .72, .05, .86, .36, mm, .012)
            for xx in (-.6, .6):
                for yy in (-.36, .36):
                    cil(cx + xx, y + yy, .23, .028, .46, mm, r2=.04)
            for xx in (-.33, .33):
                for k in range(17):
                    caja(cx + xx, y - .37 + k * .046, .81 + rnd.uniform(-.01, .02), .56, .012, .52, liso(rnd.choice(cols + ["22303c", "7a2a3a", "2a5a48"]), .45), .003, (math.radians(-10 + rnd.uniform(-3, 3)), 0, 0))
    # bandeja en el centro del fondo
    caja(0, -.3, .42, 1.1, .5, .84, mm, .02)
    caja(0, -.3, .9, .62, .44, .1, liso("2a2a30", .3, barniz=.6), .02)
    cil(-.05, -.3, .96, .185, .014, negro, n=96)
    cil(-.05, -.3, .97, .06, .01, et[1])
    caño([(.23, -.15, .99), (.22, -.32, .99), (.1, -.42, .98)], .008, liso("d8d8dc", .2, 1))
    aro(0, -2.55, .008, .95, .05, tela("f0b428"), (0, 0, 0)).scale = (1, 1, .12)
    cil(0, -2.55, .008, .94, .014, tela("f4ead4", "e0d0b0"))
    cil(0, -2.55, .013, .62, .014, tela("e0683c", "c8502c"))
    cil(0, -2.55, .018, .32, .014, tela("17868a", "0f6a70"))
    maceta(-2.02, -2.75, 0, 1.35, "f0b428", 2)
    maceta(2.05, -2.7, 0, 1.2, "e0483c", 5)
    bombitas((-2.35, -.6, 4.75), (2.35, -.6, 4.75), .3, 11, "ffc878", 22, 5)
    for x in (-1.3, 0, 1.3):
        lampara(x, -1.2, 4.05, 5.1, 60, ("f0b428", "e0483c", "f0b428")[int(x + 1.5)], "ffd8a8")
    area((0, -5.2, 4.2), (0, 0, 2), 170, 3, "fff0dc")
    cielo("fff0e0", .3)
    camara()


def terreno(alt, x0, x1, y0, y1, n, mat):
    """malla con altura alt(x, y)"""
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    ys = [y0 + (y1 - y0) * i / n for i in range(n + 1)]
    v = [(x, y, alt(x, y)) for y in ys for x in xs]
    f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]
    me = bpy.data.meshes.new("t")
    me.from_pydata(v, [], f)
    o = bpy.data.objects.new("t", me)
    C.collection.objects.link(o)
    return pone(o, mat, 0, True)


def ruido(x, y, z=0, oct_=5):
    return noise.fractal(Vector((x, y, z)), 1.0, 2.0, oct_)


def por_altura(paradas, z0, z1, mancha=.25, escala=1.2, rug=.95):
    """color según la altura, con manchas"""
    m, nt, b = nuevo("altura")
    g, sx, mr = nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeSeparateXYZ"), nt.nodes.new("ShaderNodeMapRange")
    nt.links.new(g.outputs["Position"], sx.inputs[0])
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = z0, z1
    nt.links.new(sx.outputs["Z"], mr.inputs["Value"])
    t = textura(nt, "ShaderNodeTexNoise", escala, Detail=10, Roughness=.7)
    a, k = nt.nodes.new("ShaderNodeMath"), nt.nodes.new("ShaderNodeMath")
    k.operation, k.inputs[1].default_value = "MULTIPLY_ADD", mancha
    k.inputs[2].default_value = -mancha / 2
    nt.links.new(t.outputs["Fac"], k.inputs[0])
    nt.links.new(mr.outputs["Result"], a.inputs[0])
    nt.links.new(k.outputs[0], a.inputs[1])
    r = rampa(nt, a.outputs[0], paradas)
    nt.links.new(r.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rug
    relieve(nt, b, t.outputs["Fac"], .5, .08)
    return m


def copia(o, loc, esc=1, rot=(0, 0, 0)):
    c = o.copy()
    c.location, c.rotation_euler = loc, rot
    c.scale = esc if isinstance(esc, tuple) else (esc,) * 3
    C.collection.objects.link(c)
    return c


def mata(n, r, alto, mat, semilla=0, ancho=.012, abre=.5):
    """mata de pasto: hojas finitas"""
    rnd = random.Random(semilla)
    v, f = [], []
    for _ in range(n):
        a, d, h = rnd.uniform(0, 6.28), rnd.uniform(0, r), alto * rnd.uniform(.5, 1)
        x, y, q, i = d * math.cos(a), d * math.sin(a), rnd.uniform(0, 6.28), len(v)
        ox, oy = abre * h * math.cos(a), abre * h * math.sin(a)
        w = (ancho * math.cos(q), ancho * math.sin(q))
        v += [(x - w[0], y - w[1], 0), (x + w[0], y + w[1], 0), (x + ox * .4 + w[0] * .7, y + oy * .4 + w[1] * .7, h * .6),
              (x + ox * .4 - w[0] * .7, y + oy * .4 - w[1] * .7, h * .6), (x + ox, y + oy, h)]
        f += [(i, i + 1, i + 2, i + 3), (i + 3, i + 2, i + 4)]
    me = bpy.data.meshes.new("m")
    me.from_pydata(v, [], f)
    o = bpy.data.objects.new("m", me)
    C.collection.objects.link(o)
    o.location = (0, -90, 0)
    return pone(o, mat)


def hojas(n, r, tam, mats, semilla=0, plano=False):
    """racimo de hojas sueltas (o alfombra, si plano)"""
    rnd = random.Random(semilla)
    v, f = [], []
    for _ in range(n):
        if plano:
            c = Vector((rnd.uniform(-r, r), rnd.uniform(-r, r), rnd.uniform(.004, .03)))
            q = Euler((rnd.uniform(-.5, .5), rnd.uniform(-.5, .5), rnd.uniform(0, 6.28)))
        else:
            c = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))).normalized() * r * rnd.uniform(.45, 1) ** .6
            q = Euler((rnd.uniform(0, 6.28), rnd.uniform(0, 6.28), rnd.uniform(0, 6.28)))
        s, i = tam * rnd.uniform(.6, 1.2), len(v)
        v += [tuple(c + (q.to_matrix() @ Vector(p)) * s) for p in ((-.5, 0, 0), (-.12, -.3, .05), (.3, -.2, .05), (.55, 0, 0), (.3, .2, .05), (-.12, .3, .05))]
        f.append(tuple(range(i, i + 6)))
    me = bpy.data.meshes.new("h")
    me.from_pydata(v, [], f)
    o = bpy.data.objects.new("h", me)
    C.collection.objects.link(o)
    o.location = (0, -90, 0)
    for m in mats:
        me.materials.append(m)
    for p in me.polygons:
        p.material_index = rnd.randrange(len(mats))
    return o


def nube3d(x, y, z, s, semilla=0, h="ffffff"):
    rnd = random.Random(semilla)
    m = liso(h, 1, emite=.25)
    for k in range(14):
        a = rnd.uniform(-1, 1)
        r = s * (.52 - .3 * abs(a)) * rnd.uniform(.8, 1.15)
        bola(x + a * s * 1.3, y + rnd.uniform(-.2, .2) * s, z + r * .55, r, m, (1, 1, .85))


def altiplano():
    cielo_degrade([(0, "f6d8a8"), (.25, "8cc4ec"), (1, "1a5ab8")], .9)

    def monte(x, y):
        h = 0
        for px, py, a, w in ((-9, 38, 13.5, 9), (6, 44, 17, 11), (19, 38, 12, 9), (-22, 46, 14, 11)):
            d = math.hypot(x - px, (y - py) * .9)
            h = max(h, a * max(0, 1 - d / (w * 1.55)) ** 1.15)
        return h + 1.5 * ruido(x * .16, y * .16, 3, 7) * min(1, h / 3 + .15) - .3
    terreno(monte, -45, 45, 22, 62, 260, por_altura([(0, "9a5a48"), (.3, "8a4e50"), (.52, "74485a"), (.6, "f4f6ff"), (1, "ffffff")], 0, 15, .28, .5))
    franjas = [(0, "c89048"), (.18, "d8a860"), (.34, "b84a34"), (.5, "e08a50"), (.62, "d8c088"), (.74, "7a9a78"), (.86, "a83c34"), (1, "e8b070")]
    terreno(lambda x, y: max(0, (2.9 + 1.5 * math.sin(x * .32 + 1) + 1.2 * math.sin(x * .13)) * smooth((y - 9) / 9)) + .35 * ruido(x * .3, y * .3, 1), -30, 30, 7, 24, 220, por_altura(franjas, 0, 5, .1, .35))
    terreno(lambda x, y: .12 * ruido(x * .4, y * .4, 7) + .02 * ruido(x * 3, y * 3), -16, 16, -7, 14, 200, revoque("b88a48", "d8b068", 1.5, .6))
    pajas = [mata(150, .16, .5, liso(c, .9), k, .006, .55) for k, c in enumerate(("e0b850", "c89838", "ecd078"))]
    rnd = random.Random(79)
    for _ in range(230):
        x, y = rnd.uniform(-9, 9), rnd.uniform(-3.4, 11)
        if abs(x) < 1.15 + .1 * (y + 3) and y < 1.5:
            continue
        copia(rnd.choice(pajas), (x, y, .1 * ruido(x * .4, y * .4, 7) - .03), rnd.uniform(.6, 1.25), (0, 0, rnd.uniform(0, 6)))
    piedra = revoque("8a7a70", "b8a898", 4, .8)
    for _ in range(46):
        x, y = rnd.uniform(-6, 6), rnd.uniform(-3, 8)
        if abs(x) < 1.2 and y < 1:
            continue
        r = rnd.uniform(.05, .22)
        bola(x, y, r * .3, r, piedra, (1.2, 1, .7)).rotation_euler = (rnd.uniform(0, 1), 0, rnd.uniform(0, 6))
    verde, nt, b = nuevo("cactus")
    b.inputs["Base Color"].default_value, b.inputs["Roughness"].default_value = rgb("3f7a4a"), .6
    esp = liso("f0e4c0", .8)

    def columna(x, y, z, r, h):
        for k in range(12):
            q = k * math.pi / 6
            caño([(x + r * .78 * math.cos(q), y + r * .78 * math.sin(q), z), (x + r * .78 * math.cos(q), y + r * .78 * math.sin(q), z + h - r * .3), (x, y, z + h + r * .5)], r * .3, verde)
            for j in range(int(h / .11)):
                bola(x + r * 1.09 * math.cos(q), y + r * 1.09 * math.sin(q), z + .06 + j * .11, .008, esp)
        bola(x, y, z + h, r * .95, verde)
        cil(x, y, z + h / 2, r * .85, h, verde)

    def cactus(x, y, s):
        columna(x, y, 0, .17 * s, 2.5 * s)
        for lado, z, h in ((-1, .9, 1.0), (1, 1.2, .8)):
            caño([(x, y, z * s), (x + lado * .34 * s, y, z * s), (x + lado * .42 * s, y, (z + .1) * s)], .11 * s, verde)
            columna(x + lado * .44 * s, y, (z + .02) * s, .115 * s, h * s)
        for k in range(5):
            bola(x + .1 * s * math.cos(k * 1.3), y + .1 * s * math.sin(k * 1.3), 2.68 * s, .05 * s, liso("f4f0f8" if k % 2 else "e85a90", .6))
    cactus(-1.75, .6, 1.0)
    cactus(2.05, 1.6, 1.25)
    cactus(-3.2, 5, 1.1)
    cactus(3.4, 7, .9)
    for k, (x, z, s) in enumerate(((-13, 21, 3.2), (14, 25, 3.8), (2, 29, 2.6))):
        nube3d(x, 60, z, s, k)
    sol((48, 0, -50), 4.6, "ffe6c0", .01)
    camara(-5.5, 1.35, 1.62)


def globos():
    cielo_degrade([(0, "ffe0b8"), (.2, "c4e4fa"), (.6, "5aa8ee"), (1, "2a70d0")], 1.0)
    caja(0, 20, -.5, 90, 70, .1, liso("5cac44", .9), 0)
    pasto = por_altura([(0, "4a9a3a"), (.5, "6cb848"), (1, "9ad468")], -.3, 2.6, .5, .9)
    for y0, y1, base, amp, f in ((24, 46, 3.4, 1.9, 2), (11, 25, 1.3, 1.1, 9)):
        terreno(lambda x, y: base * smooth((y - y0) / 6) + amp * ruido(x * .1 + f, y * .1, f, 3), -36, 36, y0, y1, 160, pasto)
    terreno(lambda x, y: .22 * ruido(x * .25, y * .25, 4, 3), -14, 14, -7, 13, 160, pasto)
    rnd = random.Random(84)
    p = [mata(220, .22, .2, liso(c, .8), k, .007, .4) for k, c in enumerate(("4c9c38", "66b446", "86cc58"))]
    for _ in range(1500):
        x, y = rnd.uniform(-7, 7), rnd.uniform(-4.2, 9)
        copia(rnd.choice(p), (x, y, .22 * ruido(x * .25, y * .25, 4, 3) - .02), rnd.uniform(.5, 1.0) * (.55 if abs(x) < 1 and y < 0 else 1), (0, 0, rnd.uniform(0, 6)))
    petalo = [liso(c, .6) for c in ("ffffff", "ffd84a", "ff7a9a", "a86ae8", "ff8a3a")]
    centro = liso("f0b020", .6)
    flores = []
    for k, m in enumerate(petalo):
        o = [bola(.03 * math.cos(q * 1.047), .03 * math.sin(q * 1.047), 0, .024, m, (1, 1, .4)) for q in range(6)] + [bola(0, 0, .006, .017, centro)]
        bpy.ops.object.select_all(action="DESELECT")
        for q in o:
            q.data = q.data.copy()
            q.select_set(True)
        C.view_layer.objects.active = o[0]
        bpy.ops.object.transform_apply()
        bpy.ops.object.join()
        C.object.location = (0, -90, 0)
        flores.append(C.object)
    for _ in range(300):
        x, y = rnd.uniform(-5, 5), rnd.uniform(-2.6, 6)
        if abs(x) < .95 and y < 0:
            continue
        copia(rnd.choice(flores), (x, y, .2 + .22 * ruido(x * .25, y * .25, 4, 3)), rnd.uniform(.8, 1.5), (rnd.uniform(-.7, .1), rnd.uniform(-.4, .4), 0))
    tronco = madera("4a2e1c", "7a5030", "z", .8, 0)
    copa = [hojas(700, .9, .2, [liso(c, .7) for c in ("3a8a34", "56a644", "2c7030")], k) for k in range(3)]
    for x, y, s in ((-4.3, 8, 1.25), (4.7, 9.5, 1.35), (-7, 13, 1.5), (8, 14, 1.4), (-2.2, 19, 1.1), (3.4, 21, 1.2)):
        z = 0 if y < 11 else 1.2
        cil(x, y, z + .7 * s, .14 * s, 1.6 * s, tronco, r2=.08 * s)
        for k in range(6):
            q = k * 1.05
            copia(copa[k % 3], (x + .6 * s * math.cos(q), y + .5 * s * math.sin(q), z + (1.9 + .45 * (k % 3)) * s), s * .85, (q, k, 0))

    def globo(x, y, z, r, c1, c2, c3):
        ms = [liso(c, .45, tela=.3, emite=.12) for c in (c1, c2, c3)]
        n, m = 96, 40
        v, f, mi = [], [], []
        for j in range(m + 1):
            a = math.pi * j / m
            zz = r * math.cos(a)
            rr = r * math.sin(a)
            if a > 1.75:
                k = (a - 1.75) / (math.pi - 1.75)
                zz = r * math.cos(1.75) - r * 1.12 * k
                rr = r * math.sin(1.75) * (1 - k) + r * .16 * k - r * .1 * math.sin(math.pi * k) * -1
            for i in range(n):
                q = 2 * math.pi * i / n
                inf = 1 + .035 * abs(math.sin(q * 12 / 1))
                v.append((rr * inf * math.cos(q), rr * inf * math.sin(q), zz))
        for j in range(m):
            for i in range(n):
                f.append((j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n))
                mi.append(2 if 17 <= j <= 20 else (i // 4) % 2)
        me = bpy.data.meshes.new("g")
        me.from_pydata(v, [], f)
        o = bpy.data.objects.new("g", me)
        C.collection.objects.link(o)
        for q in ms:
            me.materials.append(q)
        for q, k in zip(me.polygons, mi):
            q.material_index, q.use_smooth = k, True
        pz = [o, caja(0, 0, -r * 1.85, r * .34, r * .34, r * .26, madera("6a4020", "b07a40", "x", .8, 0, 4), r * .03)]
        for sx in (-1, 1):
            for sy in (-1, 1):
                pz.append(caño([(sx * r * .15, sy * r * .15, -r * 1.73), (sx * r * .14, sy * r * .14, -r * 1.28)], r * .008, liso("4a3020", .8)))
        pz.append(bola(0, 0, -r * 1.4, r * .05, liso("ffb040", .5, emite=30), (1, 1, 1.8)))
        grupo(pz, (x, y, z), 1, (.03, .05, .2))
    globo(3.3, 11, 9.3, 1.75, "e03a34", "ffd048", "fff4e0")
    globo(-4.6, 16, 13.4, 1.9, "7a48c8", "ff90b8", "ffe070")
    globo(-1.8, 25, 11.2, 1.7, "18a090", "f8f0d8", "f07838")
    globo(9.5, 32, 16, 1.9, "f08028", "fff0d0", "3a78d0")
    globo(1.5, 40, 22, 1.9, "3a78d0", "ffffff", "e84a4a")
    for k, (x, z, s) in enumerate(((-15, 21, 3.4), (12, 27, 3.6), (-4, 33, 3), (17, 14, 2.6))):
        nube3d(x, 60, z, s, k + 20)
    sol((50, 0, -38), 4.4, "ffeccc", .015)
    camara(-5.5, 1.35, 1.75)


def bosque():
    cielo_degrade([(0, "ffd080"), (.4, "ffc070"), (1, "f0a868")], 1.1)
    terreno(lambda x, y: .18 * ruido(x * .3, y * .3, 2, 4) * min(1, abs(x) / 1.4 + .1) + .05 * abs(x), -14, 14, -7, 30, 200, revoque("5a3420", "8a5430", 2, .8))
    rnd = random.Random(85)
    oto = [[liso(c, .6) for c in cs] for cs in (("e8901c", "f0b030", "d86a18"), ("c83018", "e05a20", "a82418"), ("f0c040", "e8a028", "f4d868"))]
    for m in sum(oto, []):
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Subsurface Weight"].default_value = 0
        b.inputs["Emission Color"].default_value = b.inputs["Base Color"].default_value
        b.inputs["Emission Strength"].default_value = .12
    alf = [hojas(1500, 1.0, .085, oto[k], k, True) for k in range(3)]
    for x in range(-6, 7):
        for y in range(-4, 13):
            for k in range(2 if abs(x) > 0 else 1):
                copia(alf[(x + y + k) % 3], (x + rnd.uniform(-.3, .3), y + rnd.uniform(-.3, .3), .05 * abs(x) + .1 * ruido(x * .3, y * .3, 2, 4) * min(1, abs(x) / 1.4) + .01), 1, (0, 0, rnd.uniform(0, 6)))
    cor, nt, b = nuevo("corteza")
    t = textura(nt, "ShaderNodeTexNoise", 3, (7, 7, .9), Detail=10, Roughness=.7)
    q = rampa(nt, t.outputs["Fac"], [(.35, "24140c"), (.6, "6a4630"), (.75, "8a6a4c")])
    nt.links.new(q.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = .95
    relieve(nt, b, t.outputs["Fac"], 1, .09)
    copas = [hojas(900, 1.0, .17, oto[k % 3], 30 + k) for k in range(6)]
    arb = [(-1.95, -1.0, .24), (2.05, -.6, .27), (-2.6, 2.2, .26), (2.7, 2.8, .25), (-1.7, 5.5, .22), (2.0, 6.2, .24), (-4.6, 6, .3), (4.8, 5.4, .3), (-3.2, 10, .26), (3.4, 11, .28), (-1.3, 13, .22), (1.4, 15, .22), (-6, 12, .3), (6, 13, .3), (-2.6, 18, .26), (2.8, 19, .26)] + [(rnd.uniform(-13, 13), rnd.uniform(20, 28), .26) for _ in range(16)]
    for k, (x, y, r) in enumerate(arb):
        pts, xx = [], x
        for j in range(9):
            pts.append((xx + .1 * math.sin(j + k), y, -.1 + j * .95))
        o = caño(pts, r, cor)
        for i, p in enumerate(o.data.splines[0].points):
            p.radius = 1.35 if i == 0 else 1 - .08 * i
        for j in range(5):
            q = rnd.uniform(0, 6.28)
            z = rnd.uniform(3.6, 6)
            ex, ez = 1.5 * math.cos(q), rnd.uniform(.6, 1.4)
            caño([(x, y, z), (x + ex * .5, y + .6 * math.sin(q), z + ez * .6), (x + ex, y + 1.2 * math.sin(q), z + ez)], r * .24, cor)
        for j in range(15):
            q, d = rnd.uniform(0, 6.28), rnd.uniform(.2, 1.9)
            copia(rnd.choice(copas), (x + d * math.cos(q), y + d * math.sin(q), rnd.uniform(4.3, 7.4)), rnd.uniform(.6, 1.05), (q, d, j))
    vol = hojas(70, 2.3, .09, oto[0] + oto[1], 77)
    copia(vol, (0, 0, 2.6))
    seta = liso("c82a20", .3, barniz=.5)
    for x, y in ((-1.45, -1.6), (-1.3, -1.45), (1.55, -1.5)):
        cil(x, y, .12, .02, .14, liso("f0e8d8", .8))
        bola(x, y, .19, .06, seta, (1, 1, .7))
        for k in range(5):
            bola(x + .04 * math.cos(k * 1.26), y - .02 + .035 * math.sin(k * 1.26), .22, .008, liso("ffffff", .8))
    sol((62, 0, 165), 7, "ffcf88", .012)
    area((0, -5.4, 5), (0, 0, 1), 160, 4, "ffe0b8")
    niebla(.013, "ffdca8", ((0, 6, 4), (16, 24, 9)))
    camara(-5.5, 1.35, 1.7)


def estacion():
    """módulo de la Estación Espacial con ventana a la Tierra"""
    cielo("000004", 0)
    blanco, gris, osc = liso("dfe4ea", .45), liso("9aa4b2", .4, .3), liso("3a4454", .5, .3)
    acol = tela("e8ecf0", "ccd2da", 200)
    azul, nar = liso("2468d8", .4), liso("e87a28", .5)
    metal = liso("c8ced8", .25, 1)
    rnd = random.Random(78)
    leds = [liso(c, .3, emite=14) for c in ("40ff80", "ff5a3a", "ffc040", "40a8ff")]
    pant = [liso(c, .2, emite=1.6) for c in ("2a80e0", "20b0a0", "3a5ac0")]
    ESQ = math.radians(45)

    def placa(cx, cy, ang, px, pz, tipo):
        """placa en la pared; ang = giro alrededor de y"""
        o = [caja(0, 0, 0, 1.0, .98, .07, rnd.choice([blanco, blanco, acol, gris]), .03)]
        if tipo == 0:
            o += [caja(0, 0, .05, .7, .7, .06, acol, .03), caja(0, 0, .085, .74, .05, .015, azul, .004), caja(.2, 0, .086, .05, .74, .015, osc, .004)]
        elif tipo == 1:
            o += [caja(-.12, 0, .05, .55, .6, .03, osc, .012), caja(-.12, 0, .068, .48, .5, .01, rnd.choice(pant), .003)]
            for k in range(8):
                o.append(caja(-.32 + rnd.uniform(0, .3), -.2 + k * .055, .075, rnd.uniform(.05, .2), .014, .004, liso("d8f4ff", .3, emite=2.5), 0))
            for k in range(6):
                o.append(cil(.32, -.3 + k * .11, .05, .022, .03, rnd.choice([metal, nar, azul]), n=20))
        elif tipo == 2:
            for k in range(4):
                o.append(caja(0, -.33 + k * .22, .05, .82, .17, .05, blanco, .015))
                o.append(caja(.3, -.33 + k * .22, .085, .1, .03, .025, osc, .006))
                o.append(bola(-.34, -.33 + k * .22, .08, .013, rnd.choice(leds)))
        else:
            for k in range(5):
                o.append(caño([(-.4, -.4 + k * .1, .06), (-.1, -.4 + k * .1 + .06, .09), (.1, -.3 + k * .1, .09), (.42, -.35 + k * .12, .06)], .016, rnd.choice([azul, nar, osc, metal])))
        for a in (-.44, .44):
            for b in (-.43, .43):
                o.append(cil(a, b, .04, .018, .014, metal, n=16))
        grupo(o, (cx, cy, 0), 1, (0, ang, 0)).location = (px, cy, pz)
    for j in range(6):
        y = -.55 - j
        for z in (1.0, 2.02, 3.04):
            for s in (-1, 1):
                placa(0, y, s * -math.pi / 2, s * 2.05, z, rnd.randrange(4))
        for s in (-1, 1):
            placa(0, y, s * -math.radians(135), s * 1.62, 3.95, rnd.choice([0, 2]))
        placa(0, y, math.pi, -.55, 4.35, 2)
        placa(0, y, math.pi, .55, 4.35, 0)
        for k in range(-2, 3):
            caja(k * .84, y, -.02, .82, .98, .05, gris if (k + j) % 2 else blanco, .02)
        for s in (-1, 1):
            caja(s * 1.08, y, 4.28, .1, .96, .03, liso("eaf4ff", .3, emite=9), .01)
            caño([(s * 1.92, y - .4, .3), (s * 1.8, y - .35, .3), (s * 1.8, y + .35, .3), (s * 1.92, y + .4, .3)], .022, azul)
    # pared del fondo con la ventana
    R = 1.28
    zc = 2.35
    for k in range(24):
        q, m = math.radians(k * 15 + 7.5), math.radians(7.1)
        cu = [(r_ * math.cos(q + d), r_ * math.sin(q + d), 1) for r_, d in ((R + .2, -m), (R + .95, -m), (R + .95, m), (R + .2, m))]
        o = silueta(cu, .05, blanco if k % 2 else acol, .012)
        o.location = (0, .04, zc)
    for x in range(-3, 4):
        for z in range(-1, 6):
            if math.hypot(x * .9, z * .95 + .1 - zc) > R + .55:
                caja(x * .9, .07, z * .95 + .1, .88, .1, .93, gris, .02)
    circ = lambda rr: [(rr * math.cos(q * math.pi / 8), zc + rr * math.sin(q * math.pi / 8)) for q in range(16)]
    fondo_ = silueta([(-3.2, -1, 1), (3.2, -1, 1), (3.2, 6, 1), (-3.2, 6, 1)], .04, gris, .001, [circ(R + .06)])
    fondo_.location.y = .16
    for s in (-1, 1):
        caja(s * 2.2, -3, 2.4, .05, 7, 6, osc, 0)
        caja(s * 1.72, -3, 4.08, .8, 7, .05, osc, 0, (0, s * math.radians(45), 0))
    caja(0, -3, 4.48, 4, 7, .05, osc, 0)
    aro(0, -.02, zc, R + .08, .1, metal, (math.pi / 2, 0, 0))
    aro(0, .06, zc, R - .03, .05, osc, (math.pi / 2, 0, 0))
    for k in range(20):
        q = k * math.pi / 10
        cil((R + .1) * math.cos(q), -.13, zc + (R + .1) * math.sin(q), .03, .03, osc, (math.pi / 2, 0, 0), n=6)
    # Tierra
    m, nt, b = nuevo("tierra")
    t = textura(nt, "ShaderNodeTexNoise", 2.6, coord="Generated", Detail=12, Roughness=.6)
    cont = rampa(nt, t.outputs["Fac"], [(.44, "0a3a90"), (.5, "1a6ac0"), (.52, "3a8a40"), (.6, "8a8a48"), (.72, "c8a868")])
    n2 = textura(nt, "ShaderNodeTexNoise", 5, (1, 1, 2.2), coord="Generated", Detail=14, Roughness=.68, Distortion=.6)
    nub = rampa(nt, n2.outputs["Fac"], [(.5, "000000"), (.64, "ffffff")])
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    nt.links.new(nub.outputs["Color"], mix.inputs["Factor"])
    nt.links.new(cont.outputs["Color"], mix.inputs["A"])
    mix.inputs["B"].default_value = (1, 1, 1, 1)
    nt.links.new(mix.outputs["Result"], b.inputs["Base Color"])
    nt.links.new(mix.outputs["Result"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = .55
    b.inputs["Roughness"].default_value = .7
    bpy.ops.mesh.primitive_uv_sphere_add(radius=30, location=(5, 52, -21), segments=160, ring_count=100)
    pone(C.object, m, 0, True)
    atm, nt, b = nuevo("atm")
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = .22
    em, tr, mx = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeBsdfTransparent"), nt.nodes.new("ShaderNodeMixShader")
    em.inputs[0].default_value, em.inputs[1].default_value = rgb("4aa0ff"), 1.6
    for a, z in ((lw.outputs["Fresnel"], mx.inputs[0]), (tr.outputs[0], mx.inputs[1]), (em.outputs[0], mx.inputs[2]), (mx.outputs[0], nt.nodes["Material Output"].inputs[0])):
        nt.links.new(a, z)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=30.7, location=(5, 52, -21), segments=128, ring_count=64)
    pone(C.object, atm, 0, True)
    est = liso("ffffff", 1, emite=6)
    for _ in range(700):
        bola(rnd.uniform(-34, 34), 90, rnd.uniform(-10, 50), rnd.choice([.03, .04, .05, .08]), est)
    area((0, -3, 4.2), (0, -3, 0), 60, 1.6, "eaf2ff", 5)
    area((0, -5.3, 3), (0, 0, 2), 70, 2.4, "ffffff")
    area((0, .5, 2.2), (0, -4, .6), 46, 2, "6ab0ff")
    camara(-5.5, 1.5, 1.72)


def micro():
    """micro de gira de noche: pasillo, butacas y la ruta adelante"""
    cielo("0a0e24", .5)
    rnd = random.Random(82)
    tap, tap2 = tela("8a1c34", "b03048", 180), tela("701428", "8a2038", 180)
    gris, osc, cla = liso("3a3c48", .5), liso("16171f", .5), liso("d8d2c8", .6)
    cro = liso("d0d0d8", .2, 1)
    caja(0, -3, -.05, 5, 8, .1, tela("22242e", "343644", 60), 0)
    caja(0, -3, .004, .74, 8, .01, tela("3a2840", "4c3454", 120), .002)
    for s in (-1, 1):
        caja(s * .39, -3, .02, .03, 8, .03, liso("ffa040", .3, emite=5), .005)
        for j in range(5):
            y = -.75 - j * 1.02
            for k in (0, 1):
                cx = s * (.78 + k * .56)
                caja(cx, y, .5, .52, .56, .2, tap, .07)
                caja(cx, y - .3, .96, .5, .17, .92, tap, .075, (math.radians(9), 0, 0))
                caja(cx, y - .24, .98, .3, .16, .72, tap2, .06, (math.radians(9), 0, 0))
                caja(cx, y - .4, 1.42, .36, .15, .24, cla, .06, (math.radians(9), 0, 0))
                caja(cx, y - .38, .95, .42, .02, .5, gris, .01, (math.radians(9), 0, 0))
            for k in (-.5, .5, 1.5):
                caja(s * (.78 + k * .56), y - .02, .72, .055, .46, .06, osc, .02)
            caja(s * 1.06, y, .2, .9, .3, .36, gris, .02)
        # laterales con ventanillas
        caja(s * 1.8, -3, .55, .08, 8, 1.1, gris, .02)
        caja(s * 1.8, -3, 2.62, .08, 8, .3, gris, .02)
        for j in range(5):
            y = -.15 - j * 1.35
            caja(s * 1.79, y, 1.8, .12, .1, 1.5, gris, .02)
            caja(s * 1.72, y - .16, 1.82, .05, .2, 1.3, tela("c87830", "e0984c", 90), .03)
        caja(s * 1.45, -3, 2.45, .66, 8, .1, cla, .05, (0, s * .12, 0))
        caja(s * 1.45, -3, 2.62, .6, 8, .2, cla, .06)
        caja(s * 1.13, -3, 2.38, .025, 8, .025, liso("ff9a50", .3, emite=16), .004)
        for j in range(6):
            cil(s * 1.35, -.6 - j, 2.385, .05, .03, liso("ffe0b0", .3, emite=22), n=32)
            foco((s * 1.35, -.6 - j, 2.33), (s * 1.1, -.65 - j, .5), 22, 60, "ffc890", .8)
    caja(0, -3, 2.95, 4, 8, .08, liso("d8d2c8", .7), 0)
    caja(0, -3, 2.9, .12, 8, .03, liso("7a5af0", .3, emite=2.4), .01)
    # frente: parabrisas, tablero, volante
    caja(0, -.02, .5, 3.6, .3, 1.0, osc, .06)
    caja(0, -.02, 2.72, 3.6, .2, .5, gris, .05)
    for x in (-1.72, 0, 1.72):
        caja(x, .02, 1.75, .07, .08, 1.7, osc, .02)
    aro(-.95, -.3, 1.12, .24, .022, liso("16161c", .35), (math.radians(62), 0, 0))
    for k in range(5):
        cil(-1.3 + k * .16, -.18, .92, .05, .02, liso(("40ff90", "40a0ff", "ffb040", "ff5040", "40ff90")[k], .3, emite=5), (math.pi / 2, 0, 0), n=32)
    caja(.75, -.2, .86, .5, .03, .28, liso("205a90", .2, emite=1.6), .02)
    caja(0, .1, 2.42, .9, .06, .2, liso("ff7a20", .3, emite=2.6), .02)
    # afuera
    caja(0, 50, -.8, 120, 99, .1, liso("07080e", .7), 0)
    for k in range(16):
        caja(0, 5 + k * 5, -.7, .22, 2.4, .02, liso("ffe8a0", .5, emite=2.2), 0)
    for s in (-1, 1):
        caja(s * 4, 50, -.72, .14, 99, .02, liso("ffffff", .5, emite=.9), 0)
        for k in range(12):
            cil(s * 5, 6 + k * 7, 1.6, .06, 5, osc, n=12)
            bola(s * 4.3, 6 + k * 7, 4.1, .2, liso("ffb860", .3, emite=30))
    for _ in range(260):
        x = rnd.uniform(-70, 70)
        bola(x, 95, rnd.uniform(.4, 2 + 5 * abs(math.sin(x * .09))), rnd.uniform(.12, .32), liso(rnd.choice(["ffc060", "ff9040", "fff0c0", "60a0ff"]), .3, emite=9) if _ < 40 else C.object.data.materials[0])
    for _ in range(260):
        bola(rnd.uniform(-80, 80), 110, rnd.uniform(14, 90), rnd.choice([.1, .14, .22]), C.object.data.materials[0])
    bola(13, 105, 32, 3.4, liso("fff4d8", .8, emite=3.2))
    area((0, -5.4, 2.6), (0, -1, 1), 32, 1.6, "ffd8b0")
    area((0, .4, 2), (0, -3, .8), 16, 2, "5a80ff")
    camara(-5.6, 1.62, 1.5, 68)


def neon():
    """escenario de ladrillo con cartel de neón, amplis y luces"""
    piso_tablas(madera("2e1a10", "6b4026", "y", .22, .7))
    ladrillos(-2.6, 2.6, 0, 0, 5.4, [("8a3020", "a8442c"), ("702418", "8a3424"), ("a04a30", "bc6040"), ("5a2018", "702c20")], "6a5a50")
    for s in (-1, 1):
        caja(s * 2.45, -3, 2.7, .1, 6.4, 5.4, tela("1c0c14", "2c141e", 60), 0)
        for k in range(12):
            cil(s * 2.32, -.35 - k * .3, 2.7, .13, 5.4, tela("5a0c1c", "7a1428", 90))
    caja(0, -3, 5.1, 5, 7, .1, liso("0c0a0c", .9), 0)
    def tubo(pts, c, g=.022, f=26):
        caño(pts, g, liso(c, .3, emite=f))
        caño([(x, y + .05, z) for x, y, z in pts], .008, liso("101014", .5))
    ac = [(x * 3.6, -.1, 3.1 + z * 3.6) for x, z in suaviza(espejo(AC))]
    tubo(ac + ac[:1], "ff2a6a", f=14)
    q = [(.16 * math.cos(a * math.pi / 20), -.1, 3.36 + .16 * math.sin(a * math.pi / 20)) for a in range(41)]
    tubo(q, "20d0ff", .016, 14)
    tubo([(-.07, -.1, 4.04), (-.07, -.1, 4.86), (.07, -.1, 4.86), (.07, -.1, 4.04)], "ffb020", .016, 12)
    tubo([(-.2, -.1, 2.72), (.2, -.1, 2.72)], "20d0ff", .016, 14)
    for s in (-1, 1):
        for k, (dx, z, c) in enumerate(((1.35, 3.6, "20d0ff"), (1.75, 2.9, "ffb020"))):
            x = s * dx
            tubo([(x + .1 * math.cos(a * .314), -.1, z + .075 * math.sin(a * .314)) for a in range(21)], c, .014, 14)
            tubo([(x + .1, -.1, z), (x + .1, -.1, z + .42), (x + .26, -.1, z + .3)], c, .014, 14)
    punto((0, -.6, 3.2), 46, "ff3a78", .3)
    punto((-1.6, -.6, 3.2), 16, "30c8ff", .2)
    punto((1.6, -.6, 3.2), 16, "ffb040", .2)
    caja(0, -.62, .1, 4.8, 1.3, .2, madera("20120a", "4a2c1a", "x", .35, .4), .02)
    ampli(-1.6, -.45, .2, .92, .8)
    ampli(-1.62, -.45, 1.0, .82, .62, "3a1a14", "c0a878")
    ampli(1.62, -.45, .2, .98, .98, "20303a", "b8a888")
    guitarra((-.86, -.62, .52), "electrica", "e08a1c", 1.5, (math.radians(-9), 0, math.radians(8)))
    guitarra((.84, -.62, .55), "electrica", "2a7ab8", 1.5, (math.radians(-9), 0, math.radians(-8)))
    cro = liso("c8c8d0", .2, 1)
    cil(2.02, -1.6, .02, .17, .035, liso("16161a", .4))
    cil(2.02, -1.6, .75, .013, 1.5, cro)
    caño([(2.02, -1.6, 1.48), (1.72, -1.72, 1.66)], .01, cro)
    cil(1.68, -1.74, 1.68, .02, .17, liso("1a1a20", .4), (0, math.radians(-62), 0), r2=.03)
    bola(1.6, -1.77, 1.73, .048, liso("9a9aa4", .35, 1))
    cil(-1.95, -1.65, .62, .21, .07, tela("1c1c24", "2a2a34"), bisel=.02)
    for k in range(4):
        a = k * 1.571 + .78
        caño([(-1.95 + .12 * math.cos(a), -1.65 + .12 * math.sin(a), .6), (-1.95 + .24 * math.cos(a), -1.65 + .24 * math.sin(a), 0)], .013, cro)
    aro(-1.95, -1.65, .24, .19, .009, cro)
    neg = liso("0c0c0e", .5)
    caño([(-1.3, -.7, .4), (-1.2, -1.2, .02), (-.9, -1.7, .015), (-1.3, -2.1, .015), (-1.7, -2.0, .015)], .011, neg)
    for x in (-1.5, -.5, .5, 1.5):
        cil(x, -1.9, 4.75, .12, .3, liso("141418", .4), (math.radians(28), 0, 0), r2=.09)
        foco((x, -1.95, 4.6), (x * .55, -1.4, 0), 330, 34, ("ff5a90", "ffd0a0", "ffd0a0", "50b8ff")[int(x + 1.5)], .5)
    bombitas((-2.3, -.9, 4.7), (2.3, -.9, 4.7), .35, 12, "ffb860", 16, 2)
    area((0, -5.4, 3.6), (0, 0, 1.6), 200, 3, "ffd8c0")
    niebla(.014, "ffffff", ((0, -2.4, 2.5), (4.6, 5, 5)))
    cielo("402030", .2)
    camara()


def suaviza(p, n=6):
    """Catmull-Rom cerrada"""
    o, m = [], len(p)
    for i in range(m):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % m], p[(i + 2) % m]
        for k in range(n):
            t = k / n
            o.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    return o


def grabacion():
    """estudio de grabación con consola y luces de color"""
    piso_tablas(madera("3a2214", "7a4c2c", "y", .25, .5))
    lis = madera("4a2a18", "94603a", "z", .4, .3)
    for x, z, a, h in ((-2.15, 2.7, 1.7, 5.4), (2.15, 2.7, 1.7, 5.4), (0, .8, 2.7, 1.6), (0, 4.4, 2.7, 2.1)):
        caja(x, .12, z, a, .1, h, liso("0c0a10", .9), 0)
    for k in range(46):
        x = -2.5 + k * .111
        if abs(x) < 1.28:
            caja(x, .03, 4.35, .07, .1, 2.0, lis, .008)
            caja(x, .03, .8, .07, .1, 1.6, lis, .008)
        else:
            caja(x, .03, 2.7, .07, .1, 5.4, lis, .008)
    esp = tela("2c2a3a", "3e3a52", 60)
    for s in (-1, 1):
        caja(s * 2.4, -3, 2.7, .1, 6.4, 5.4, liso("1a1824", .9), 0)
        for j in range(7):
            for i in range(9):
                cil(s * 2.28, -.35 - j * .56, .3 + i * .56, .37, .16, esp if (i + j) % 2 else tela("5a2a5a", "743a74", 60), (0, -s * math.pi / 2, 0), r2=.05, n=4, bisel=.004).rotation_euler = (math.pi / 4, 0, 0) if False else (0, -s * math.pi / 2, 0)
    # cabina de vidrio
    caja(0, 2.4, 2.4, 5, .1, 5, madera("6a3c20", "b07444", "z", .5, .2), 0)
    caja(0, 1.3, 1.55, 3.4, 2.4, .05, madera("5a3820", "8a5a38"), 0)
    marc = madera("2a180e", "5a3820", "x", .4, .4)
    for z in (1.62, 3.32):
        caja(0, -.02, z, 2.72, .2, .1, marc, .015)
    for x in (-1.31, 1.31):
        caja(x, -.02, 2.47, .1, .2, 1.8, marc, .015)
    cro = liso("d0d0d8", .2, 1)
    cil(.1, 1.0, 2.2, .012, 1.3, cro)
    cil(.1, .95, 2.86, .06, .2, liso("b8bcc8", .25, 1))
    bola(.1, .95, 2.98, .062, liso("d8d8e0", .35, 1))
    cil(.1, .8, 2.92, .11, .008, liso("101014", .6), (math.pi / 2, 0, 0))
    aro(.1, .8, 2.92, .11, .006, cro, (math.pi / 2, 0, 0))
    guitarra((-.72, 1.3, 2.15), "acustica", "d8a058", 1.5, (0, .06, 0))
    guitarra((.85, 1.5, 2.15), "acustica", "a85a28", 1.5, (0, -.06, 0))
    lampara(0, 1.2, 3.35, 4.4, 60, "3a2a20", "ffc890")
    area((0, 1, 4.1), (0, 1.4, 2), 70, 2, "ffd0a0")
    caja(0, -.04, 3.62, .62, .1, .2, liso("ff2020", .3, emite=6), .03)
    # consola
    mad = madera("5a3018", "a06a3c", "x", .35, .5)
    caja(0, -.75, .74, 3.3, .95, .1, mad, .02)
    for x in (-1.5, 0, 1.5):
        caja(x, -.72, .36, .1, .8, .72, mad, .015)
    INC = math.radians(12)
    cons = [caja(0, 0, 0, 2.5, .8, .09, liso("2a2c34", .4, .3), .02), caja(-1.28, 0, .02, .06, .86, .18, mad, .015), caja(1.28, 0, .02, .06, .86, .18, mad, .015)]
    rnd = random.Random(87)
    col = [liso(c, .35, emite=.3) for c in ("f04040", "f0c030", "40a0f0", "50d070", "f0f0f0")]
    let = [liso(c, .3, emite=9) for c in ("40ff70", "ffd040", "ff4030")]
    for i in range(24):
        x = -1.17 + i * .1017
        cons.append(caja(x, -.2, .047, .01, .3, .004, liso("08080a", .6) if i == 0 else cons[-1].active_material if False else osc_(), 0))
        cons.append(caja(x, -.2 + rnd.uniform(-.12, .12), .06, .042, .06, .03, liso("e8e8ec", .4), .006))
        for j in range(4):
            cons.append(cil(x, .02 + j * .075, .06, .02, .03, col[(j + i // 8) % 5], n=20))
        for j in range(rnd.randint(2, 6)):
            cons.append(caja(x, .34 + j * .0, .05 + j * .018, .04, .01, .012, let[min(2, j // 2)], 0))
    grupo(cons, (0, -.85, .88), 1, (INC, 0, 0))
    for s in (-1, 1):
        caja(s * 1.42, -.5, 1.12, .34, .3, .56, liso("1a1a20", .4, barniz=.3), .02)
        cil(s * 1.42, -.655, 1.03, .125, .02, liso("f0b020", .45), (math.pi / 2, 0, 0))
        cil(s * 1.42, -.665, 1.03, .05, .03, liso("30303a", .4), (math.pi / 2, 0, 0), r2=.02)
        aro(s * 1.42, -.655, 1.03, .13, .012, liso("30303a", .4), (math.pi / 2, 0, 0))
        cil(s * 1.42, -.655, 1.28, .045, .02, liso("c8c8d0", .3, 1), (math.pi / 2, 0, 0))
        caja(s * 2.2, -2.4, .03, .03, 4.6, .03, liso("c040ff" if s < 0 else "30c8ff", .3, emite=22), .005)
        caja(s * 2.2, -2.4, 4.9, .03, 4.6, .03, liso("c040ff" if s < 0 else "30c8ff", .3, emite=22), .005)
        caja(s * 1.36, -.06, 2.7, .02, .02, 5.2, liso("c040ff" if s < 0 else "30c8ff", .3, emite=14), .004)
        caja(s * .42, -.48, 1.24, .74, .03, .43, liso("101014", .3), .012)
        caja(s * .42, -.5, 1.24, .7, .01, .39, liso("14283c", .2, emite=.6), .003)
        for f in range(5):
            x = s * .42 - .33
            while x < s * .42 + .26:
                w = rnd.uniform(.04, .16)
                caja(x + w / 2, -.507, 1.1 + f * .072, w, .004, .05, col[(f + int(x * 9)) % 5], .002)
                x += w + .02
    guitarra((-1.98, -1.8, .5), "electrica", "d83a30", 1.6, (math.radians(-12), 0, math.radians(35)))
    ampli(1.95, -1.75, 0, .7, .66, "2a2030", "a89070", math.radians(-28))
    maceta(2.0, -2.9, 0, .95, "e8e0d0", 9)
    aro(0, -2.7, .006, 1.05, .03, tela("8a5ac8")).scale = (1, 1, .1)
    cil(0, -2.7, .006, 1.05, .012, tela("2a2844", "383460", 120))
    area((0, -5.3, 4.4), (0, 0, 1.4), 260, 3, "ffe0d0")
    area((-2.1, -3, 4.8), (0, -1.5, 0), 50, 1.5, "c060ff")
    area((2.1, -3, 4.8), (0, -1.5, 0), 50, 1.5, "40c0ff")
    cielo("302840", .3)
    camara()


def osc_():
    m = bpy.data.materials.get("ranura")
    if not m:
        m = liso("08080a", .6)
        m.name = "ranura"
    return m


def pared_guitarras():
    """local con una pared de guitarras de colores"""
    piso_tablas(madera("6a4022", "c08a50", "y", .28, .5))
    lis = madera("243844", "34505e", "x", .55, .1)
    for k in range(27):
        caja(0, .03, .1 + k * .2, 5.2, .05, .188, lis, .006)
    for s in (-1, 1):
        caja(s * 2.4, -3, 2.7, .1, 6.4, 5.4, revoque("d8c8ac", "eadcc4"), 0)
    caja(0, -3, 5.2, 5, 7, .1, revoque("e8dcc8", "f4ecdc"), 0)
    cols = ["e03a30", "f0b428", "2a8ac8", "f0ead8", "38a878", "e87a28", "7a4ac0", "e85a90"]
    k = 0
    for f, z in enumerate((3.55, 1.85)):
        for c in range(5):
            x = -1.96 + c * .98
            t = "acustica" if (c + f) % 2 else "electrica"
            col = cols[k % 8] if t == "electrica" else ("c98a4a", "a8562a", "dcb070")[k % 3]
            guitarra((x, -.14, z), t, col, 1.72, (0, .03 * (-1) ** c, 0))
            caja(x, -.05, z + 1.13, .12, .1, .07, liso("2a1a12", .5), .015)
            foco((x, -1.0, 4.95 if f == 0 else 5.0), (x, -.1, z + .2), 70, 24, "ffe4c0", .7)
            k += 1
    m = madera("5a3418", "9a6236", "x", .4, .4)
    for s in (-1, 1):
        caja(s * 1.5, -.42, .22, 1.5, .5, .44, m, .02)
    ampli(-1.75, -.42, .44, .62, .5, "5a2030", "d0b888")
    ampli(-1.05, -.42, .44, .5, .4, "e8dcc0", "6a5a48")
    ampli(1.55, -.42, .44, .78, .56, "1c2c38", "a89878")
    maceta(2.05, -1.35, 0, 1.25, "e0a83a", 12)
    # sillón
    cu = madera("3a1a10", "6a3018", "x", .4, .3)
    sil = liso("a8482a", .45, barniz=.25)
    s_ = [caja(0, 0, .36, .72, .66, .2, sil, .07), caja(0, .3, .7, .74, .2, .7, sil, .08, (math.radians(-10), 0, 0)),
          caja(-.38, 0, .5, .15, .68, .42, sil, .06), caja(.38, 0, .5, .15, .68, .42, sil, .06)]
    for x in (-.3, .3):
        for y in (-.26, .26):
            s_.append(cil(x, y, .13, .02, .26, cu, r2=.032))
    grupo(s_, (-1.8, -1.75, 0), 1.0, (0, 0, math.radians(48)))
    alf = [("b83a2c", 2.3, 1.7), ("f0dcb0", 2.1, 1.5), ("24505e", 1.96, 1.36), ("e8a83a", 1.3, .8), ("b83a2c", 1.14, .64)]
    for i, (c, a, b) in enumerate(alf):
        caja(0, -2.55, .004 + i * .003, a, b, .006, tela(c, c, 140), .002)
    for x in (-1.0, 1.0):
        lampara(x, -1.8, 3.9, 5.2, 70, "e0a83a", "ffdcb0")
    area((0, -5.3, 4.4), (0, 0, 1.8), 170, 3, "fff0dc")
    cielo("fff0e0", .35)
    camara()


def azotea():
    """terraza de noche con la ciudad iluminada"""
    cielo_degrade([(0, "f07a50"), (.14, "a8487a"), (.4, "3a2a6a"), (1, "0c1030")], .55)
    piso_tablas(madera("5a3a28", "a06c48", "y", .35, .4), -4, 4, -6, .1)
    rnd = random.Random(89)
    luz = [liso(c, .5, emite=e) for c, e in (("ffb040", 2.2), ("ffc868", 2.4), ("ff8a30", 1.9), ("7ac0ff", 1.8))]
    par = [liso(c, .8, emite=.32) for c in ("262a58", "3a2f68", "4c3670", "2a3a6c")]
    moldes = []
    for m in luz:
        moldes.append(caja(0, -80, 0, .26, .03, .34, m, 0))
    for capa, (y, lo, hi, n) in enumerate(((34, 10, 25, 15), (22, 5, 14, 12), (14, 2, 6.5, 10))):
        x = -y * .62
        while x < y * .62:
            w, h = rnd.uniform(1.6, 3.2), rnd.uniform(lo, hi)
            caja(x + w / 2, y, h / 2 - 8, w, 2, h + 8 + 4, rnd.choice(par), .04)
            top = h - 8 + 6
            for i in range(int(w / .48)):
                for j in range(int((top + 6) / .62)):
                    if rnd.random() < .42:
                        copia(rnd.choice(moldes), (x + .3 + i * .48, y - 1.02, top - .5 - j * .62))
            if rnd.random() < .5:
                cil(x + w / 2, y, top + .9, .03, 1.8, par[0], n=8)
                bola(x + w / 2, y, top + 1.8, .08, liso("ff2a20", .3, emite=30))
            if rnd.random() < .4:
                cil(x + w * .3, y - .2, top + .5, .42, .7, liso("4a3040", .8))
                cil(x + w * .3, y - .2, top + 1.0, .46, .35, liso("3a2434", .8), r2=.03)
            x += w + rnd.uniform(.05, .5)
    est = liso("ffffff", 1, emite=5)
    for _ in range(260):
        bola(rnd.uniform(-50, 50), 90, rnd.uniform(24, 90), rnd.choice([.06, .08, .13]), est)
    bola(-15, 88, 47, 4, revoque("f8ecd0", "e8d4b0", .4))
    C.object.data.materials[0] = liso("fff2d8", .9, emite=2.4)
    # baranda de vidrio, macetones, guirnaldas
    met = liso("26222e", .35, .8)
    caja(0, .1, 1.02, 5, .06, .05, met, .01)
    for k in range(6):
        caja(-2.4 + k * .96, .1, .5, .05, .05, 1.0, met, .01)
    caja(0, .1, .52, 5, .012, .8, liso("d8f0ff", .03, vidrio=1), 0)
    for s in (-1, 1):
        caja(s * 1.72, -.35, .24, 1.1, .42, .48, madera("4a2c1a", "8a5a38", "x", .5, .2), .015)
        for k in range(4):
            maceta(s * (1.32 + k * .27), -.35, .26, .62 + .1 * (k % 2), "3a2a20", 40 + k + 7 * s)
        cil(s * 2.2, -.2, 2.2, .035, 4.4, met)
        caja(s * 1.92, -2.0, .2, .62, 1.0, .4, madera("5a3820", "9a6a44", "y", .5, .2), .015)
        caja(s * 1.92, -2.0, .46, .6, .96, .14, tela("e8dcc8", "d0c0a8", 160), .05)
        caja(s * 2.05, -1.72, .66, .16, .38, .38, tela("e0683c" if s < 0 else "2a8a90", None, 160), .07, (0, s * .3, 0))
    cil(1.5, -1.5, .22, .2, .03, madera("5a3820", "9a6a44"))
    guitarra((-1.72, -1.95, .92), "acustica", "d09a5a", 1.35, (math.radians(-22), 0, math.radians(30)))
    bombitas((-2.2, -.2, 4.35), (2.2, -.2, 4.35), .55, 11, "ffc070", 26, 5)
    bombitas((-2.6, -2.2, 4.7), (2.2, -.2, 4.35), .5, 12, "ffc070", 26, 5)
    bombitas((-2.2, -.2, 4.35), (2.6, -2.2, 4.7), .5, 12, "ffc070", 26, 5)
    for x, y in ((-1.2, -1.15), (1.22, -1.2), (-1.3, -2.7), (1.35, -2.75)):
        cil(x, y, .11, .075, .22, liso("fff0d8", .1, vidrio=.8))
        bola(x, y, .1, .03, liso("ffa040", .3, emite=40), (1, 1, 1.8))
        punto((x, y, .2), 5, "ffa850", .05)
    area((0, -5.4, 4), (0, 0, 1), 190, 3, "ffc8a8")
    area((0, 3, 4), (0, -3, .5), 60, 4, "9a70ff")
    camara(-5.5, 1.4, 1.7)


def sala_piano():
    """living cálido con piano vertical"""
    piso_tablas(madera("6a4022", "bb8850", "y", .3, .4))
    caja(0, .1, 2.8, 6, .2, 5.6, revoque("3f6a5c", "4c7a6a", 2, .12), 0)
    blanco = liso("f2ead8", .5)
    for s in (-1, 1):
        caja(s * 2.4, -3, 2.8, .1, 6.4, 5.6, revoque("3f6a5c", "4c7a6a", 2, .12), 0)
    caja(0, -3, 5.1, 6, 7, .1, liso("efe4d0", .9), 0)
    caja(0, -.02, .13, 5, .06, .26, blanco, .012)
    for z in (.32, 1.18):
        caja(0, -.02, z, 5, .05, .05, blanco, .01)
    for k in range(7):
        x = -2.1 + k * .7
        for a, b, c, d in ((x, .42, .56, .03), (x, 1.08, .56, .03)):
            caja(a, -.01, b, c, .03, d, blanco, .006)
        for q in (-.28, .28):
            caja(x + q, -.01, .75, .03, .03, .69, blanco, .006)
    # piano
    m = madera("3a1a0c", "7a3e1e", "x", .25, .7)
    v = madera("3a1a0c", "7a3e1e", "z", .25, .7)
    caja(0, -.32, .68, 1.75, .42, 1.28, m, .02)
    caja(0, -.32, 1.35, 1.86, .5, .06, m, .02)
    caja(0, -.62, .7, 1.75, .34, .09, m, .015)
    for x in (-.84, .84):
        caja(x, -.6, .82, .08, .4, .2, v, .025)
        caja(x, -.72, .34, .09, .09, .66, v, .02)
        caja(x, -.55, .05, .1, .55, .1, v, .02)
    caja(0, -.62, .775, 1.6, .3, .05, liso("faf6ea", .2, barniz=.5), .004)
    neg, raya = liso("0c0c10", .2, barniz=.6), liso("8a8474", .7)
    for k in range(37):
        x = -.79 + k * .0432
        caja(x, -.63, .8015, .0022, .29, .002, raya, 0)
        if k % 7 in (1, 2, 4, 5, 6) and k:
            caja(x, -.56, .815, .024, .17, .03, neg, .004)
    caja(0, -.545, 1.08, .8, .03, .3, m, .01, (math.radians(-10), 0, 0))
    for s in (-1, 1):
        caja(s * .15, -.575, 1.1, .28, .006, .33, liso("faf4e2", .8), .001, (math.radians(-10), 0, 0))
        for f in range(5):
            for g in range(3):
                caja(s * .15, -.583 + f * .009, .99 + f * .055 + g * .008, .23, .003, .0015, neg, 0)
    for k in range(3):
        cil(-.08 + k * .08, -.6, .06, .018, .09, liso("d8a840", .2, 1), (math.radians(80), 0, 0))
    caja(0, -1.12, .47, .72, .32, .1, liso("8a2a24", .5, barniz=.2), .045)
    for x in (-.3, .3):
        for y in (-1.23, -1.01):
            caja(x, y, .21, .045, .045, .42, v, .01)
    cil(-.68, -.32, 1.44, .07, .13, liso("d8a840", .25, 1), r2=.05)
    cil(-.68, -.32, 1.66, .02, .3, liso("d8a840", .25, 1))
    cil(-.68, -.32, 1.86, .17, .22, liso("fff0cc", .7, emite=2.2), r2=.1)
    punto((-.68, -.5, 1.8), 16, "ffc080", .1)
    cil(.62, -.32, 1.48, .06, .2, liso("e8dcc4", .3, barniz=.5), r2=.045)
    fl = [liso(c, .6) for c in ("f4b030", "e8583a", "f8e4c0")]
    for k in range(13):
        q = k * 2.4
        x, y, z = .62 + .035 * math.sqrt(k) * math.cos(q) * 1.4, -.32 + .03 * math.sqrt(k) * math.sin(q), 1.76 + .05 * math.cos(k)
        caño([(.62, -.32, 1.5), (x, y, z)], .004, liso("3a7a40", .6))
        for g in range(6):
            bola(x + .026 * math.cos(g * 1.05), y - .012, z + .026 * math.sin(g * 1.05), .02, fl[k % 3], (1, .5, 1))
        bola(x, y - .024, z, .014, liso("6a3a14", .8))
    # cuadros con siluetas de guitarra y notas
    for x, z, a, h, c in ((-.82, 2.75, .62, .82, "e8a83a"), (0, 2.95, .78, 1.02, "f4e8d0"), (.82, 2.75, .62, .82, "d8583c")):
        caja(x, -.03, z, a, .05, h, madera("2a1a10", "5a3820", "z", .4, .3) if x == 0 else m, .012)
        caja(x, -.057, z, a - .08, .01, h - .08, liso("faf4e6", .7), .002)
        caja(x, -.063, z, a - .2, .006, h - .22, liso(c, .7), .002)
        if x == 0:
            o = silueta(espejo(AC), .004, liso("2f5548", .7), .001)
            o.location, o.scale = (x, -.069, z - .12), (.95,) * 3
            caja(x, -.069, z + .25, .035, .006, .3, liso("2f5548", .7), .002)
            cil(x, -.074, z - .05, .045, .004, liso(c, .7), (math.pi / 2, 0, 0), 0)
        else:
            for dx in (-.07, .07):
                bola(x + dx, -.07, z - .13, .05, liso("faf4e6", .7), (1.25, .12, 1))
                caja(x + dx + .052, -.07, z + .02, .016, .006, .3, liso("faf4e6", .7), .002)
            caja(x + .052, -.07, z + .16, .156, .006, .045, liso("faf4e6", .7), .002)
    # sillón, planta, guitarra, alfombra
    ve = liso("c8602c", .6, tela=.6)
    s_ = [caja(0, 0, .36, .9, .78, .22, ve, .09), caja(0, .34, .78, .92, .22, .84, ve, .1, (math.radians(-10), 0, 0)),
          caja(-.47, 0, .52, .18, .8, .46, ve, .08), caja(.47, 0, .52, .18, .8, .46, ve, .08),
          caja(.02, .16, .68, .46, .16, .42, tela("f0dcb0", "e0c890", 120), .08, (math.radians(-18), .15, 0))]
    for x in (-.36, .36):
        for y in (-.3, .3):
            s_.append(cil(x, y, .13, .022, .26, v, r2=.034))
    grupo(s_, (-1.78, -1.55, 0), 1, (0, 0, math.radians(42)))
    maceta(1.95, -.5, 0, 1.75, "e8dcc4", 21)
    guitarra((1.72, -1.35, .5), "acustica", "d8a058", 1.6, (math.radians(-10), 0, math.radians(-28)))
    alf = [("f0e4cc", 1.2), ("c8602c", 1.1), ("f0e4cc", .86), ("3f6a5c", .78), ("e8a83a", .36)]
    for i, (c, r) in enumerate(alf):
        o = cil(0, -2.6, .005 + i * .003, r, .008, tela(c, c, 150), n=128)
        o.scale = (1.05, .82, 1)
    lampara(0, -1.7, 3.95, 5.1, 80, "e8a83a", "ffd8a8")
    for s in (-1, 1):
        foco((s * 1.6, -1.2, 4.9), (s * .9, 0, 2.6), 120, 50, "ffdcb0", .9)
    area((-1.9, -4.2, 3.4), (.6, 0, 1), 150, 1.8, "ffe0b0")
    area((0, -5.3, 4.2), (0, 0, 1.5), 90, 3, "fff0e0")
    cielo("fff0e0", .3)
    camara()


def teatro():
    """escenario de teatro con telón, luces y butacas"""
    piso_tablas(madera("4a2a16", "8a5630", "y", .16, .8))
    rojo = tela("8a0c1c", "b01c2c", 60)

    def telon(x0, x1, y, z0, z1, n, am):
        v, f, m = [], [], n * 10
        for j in range(25):
            z = z0 + (z1 - z0) * j / 24
            for i in range(m + 1):
                t = i / m
                v.append((x0 + (x1 - x0) * t, y + am * math.sin(t * n * 2 * math.pi) + .3 * am * math.sin(t * n * 4.7 * math.pi + j * .08), z))
        for j in range(24):
            for i in range(m):
                f.append((j * (m + 1) + i, j * (m + 1) + i + 1, (j + 1) * (m + 1) + i + 1, (j + 1) * (m + 1) + i))
        me = bpy.data.meshes.new("te")
        me.from_pydata(v, [], f)
        o = bpy.data.objects.new("te", me)
        C.collection.objects.link(o)
        return pone(o, rojo, 0, True)
    telon(-2.6, 2.6, 0, .02, 5.4, 22, .075)
    for s in (-1, 1):
        telon(s * 1.5, s * 2.7, -.75, .02, 5.4, 6, .11)
        telon(s * 1.95, s * 2.8, -1.5, .02, 5.4, 4, .12)
    oro = liso("e0a838", .25, 1)
    # bambalina con flecos en ondas
    for k in range(5):
        cx = -2.08 + k * 1.04
        for j in range(26):
            t = -1 + j / 12.5
            h = .62 * (1 - t * t) + .28
            cil(cx + t * .52, -1.05 + .03 * math.sin(j * 1.9), 5.0 - h / 2, .03, h, rojo, n=16, bisel=0)
            cil(cx + t * .52, -1.05 + .03 * math.sin(j * 1.9), 5.0 - h - .05, .016, .12, oro, n=10, bisel=0)
        bola(cx + .52, -1.1, 4.74, .06, oro)
    caja(0, -1.05, 5.05, 5.4, .16, .14, oro, .03)
    cro, neg = liso("c8c8d0", .2, 1), liso("131318", .45)
    # banqueta, micrófono y guitarras
    asiento = liso("7a1a20", .4, barniz=.3)
    cil(0, -.95, .72, .2, .09, asiento, bisel=.03)
    for k in range(4):
        a = k * 1.571 + .78
        caño([(.12 * math.cos(a), -.95 + .12 * math.sin(a), .7), (.24 * math.cos(a), -.95 + .24 * math.sin(a), 0)], .015, cro)
    aro(0, -.95, .26, .19, .01, cro)
    cil(.42, -1.0, .02, .16, .035, neg)
    cil(.42, -1.0, .72, .012, 1.42, cro)
    cil(.40, -1.05, 1.5, .02, .18, neg, (math.radians(25), 0, 0), r2=.032)
    bola(.40, -1.1, 1.61, .05, liso("a0a0aa", .35, 1))
    guitarra((-1.25, -.95, .46), "acustica", "d8a058", 1.55, (math.radians(-10), 0, math.radians(14)))
    guitarra((1.28, -.95, .5), "electrica", "e8b030", 1.55, (math.radians(-10), 0, math.radians(-14)))
    ampli(-1.95, -1.55, 0, .72, .7, "1c1c22", "a08c68", math.radians(24))
    ampli(1.95, -1.55, 0, .72, .7, "1c1c22", "a08c68", math.radians(-24))
    # candilejas al frente del escenario, a los costados
    for k in range(4):
        for s in (-1, 1):
            x = s * (1.05 + k * .3)
            cil(x, -2.25, .05, .07, .1, oro, r2=.05)
            bola(x, -2.25, .13, .05, liso("ffd890", .3, emite=22))
    for x, h in ((-1.7, "ffc070"), (-.85, "fff0d0"), (0, "fff0d0"), (.85, "fff0d0"), (1.7, "ffc070")):
        cil(x, -2.2, 4.7, .12, .3, neg, (math.radians(24), 0, 0), r2=.09)
        foco((x, -2.25, 4.55), (x * .5, -1.0, 0), 520, 30, h, .45)
    for s in (-1, 1):
        foco((s * 2.0, -4.6, 4.6), (-s * .5, 0, 2.4), 500, 40, "ff9a70" if s < 0 else "a080ff", .8, .1)
    area((0, -5.4, 4), (0, 0, 1.6), 130, 3, "ffe4d0")
    niebla(.016, "ffffff", ((0, -2.4, 2.6), (5, 5, 5.2)))
    cielo("402028", .25)
    camara()


# ---------- escenas 92 en adelante: piezas compartidas ----------
def agua(x0, x1, y0, y1, z, h="1c5a80", ola=.35, esc=1.2, rug=.07):
    m, nt, b = nuevo("agua")
    b.inputs["Base Color"].default_value, b.inputs["Roughness"].default_value = rgb(h), rug
    b.inputs["Coat Weight"].default_value = .5
    t = textura(nt, "ShaderNodeTexNoise", esc, (1, 2.6, 1), Detail=8, Roughness=.6)
    relieve(nt, b, t.outputs["Fac"], ola, .25)
    return caja((x0 + x1) / 2, (y0 + y1) / 2, z - .05, x1 - x0, y1 - y0, .1, m, 0)


def palmera(x, y, h=4.5, inc=.8, semilla=0, z=0, verdes=("2f7a34", "4a9a3c", "6ab448")):
    """tronco curvo con anillos y hojas de verdad"""
    rnd = random.Random(semilla)
    cor = madera("4a3020", "9a7048", "x", .9, 0, 3)
    pts = [(x + inc * (k / 12) ** 1.7, y, z + h * k / 12) for k in range(13)]
    for k in range(int(h / .13)):
        t = k / (h / .13)
        i = min(11, int(t * 12))
        f = t * 12 - i
        a, b = pts[i], pts[i + 1]
        cil(a[0] + (b[0] - a[0]) * f, y, a[2] + (b[2] - a[2]) * f, .13 - .05 * t, .135, cor, (0, inc * .25 * t, 0), 0, .15 - .05 * t, 20)
    cx, cz = pts[-1][0], pts[-1][2]
    ms = [liso(c, .5, barniz=.2) for c in verdes]
    for k in range(17):
        a = k * 2.4 + rnd.uniform(-.2, .2)
        l, sube = h * rnd.uniform(.38, .5), rnd.uniform(.1, .75)
        v, f = [], []
        n = 26
        for j in range(n + 1):
            u = j / n
            r, zz = l * u, l * (sube * u - (.55 + .5 * sube) * u * u * 1.25)
            px, py = r * math.cos(a), r * math.sin(a)
            v.append((px, py, zz))
            if j:
                f.append((len(v) - 1, len(v) - 1, len(v) - 1)) if False else None
            if 0 < j < n:
                an = l * .26 * math.sin(math.pi * min(1, u * .9 + .12))
                for s in (-1, 1):
                    i = len(v)
                    dx, dy = -math.sin(a) * s, math.cos(a) * s
                    w = l * .017
                    ex, ey = px + dx * an + math.cos(a) * an * .55, py + dy * an + math.sin(a) * an * .55
                    v += [(px - math.cos(a) * w, py - math.sin(a) * w, zz), (px + math.cos(a) * w, py + math.sin(a) * w, zz), (ex, ey, zz - an * .5)]
                    f.append((i, i + 1, i + 2))
        me = bpy.data.meshes.new("pa")
        me.from_pydata(v, [], [q for q in f if q])
        o = bpy.data.objects.new("pa", me)
        C.collection.objects.link(o)
        o.location = (cx, y, cz)
        pone(o, ms[k % 3])
        caño([(cx + l * u / 8 * math.cos(a), y + l * u / 8 * math.sin(a), cz + l * (sube * u / 8 - (.55 + .5 * sube) * (u / 8) ** 2 * 1.25)) for u in range(9)], .012, ms[1])
    for k in range(4):
        bola(cx + .16 * math.cos(k * 1.6), y + .16 * math.sin(k * 1.6), cz - .12, .1, liso("5a3a1c", .6))


def fuego(x, y, z=0, s=1, fuerza=60):
    """fogata: piedras, leños cruzados y llamas"""
    rnd = random.Random(7)
    pie = revoque("4a443e", "7a7066", 6, .8)
    for k in range(11):
        a = k * .571
        bola(x + .42 * s * math.cos(a), y + .42 * s * math.sin(a), z + .05 * s, .1 * s * rnd.uniform(.8, 1.2), pie, (1, 1, .8))
    lena = madera("2a160c", "6a4226", "z", .9, 0)
    for k in range(5):
        a = k * 1.257
        cil(x + .13 * s * math.cos(a), y + .13 * s * math.sin(a), z + .16 * s, .045 * s, .55 * s, lena, (.75 * math.sin(a), -.75 * math.cos(a), 0), .01)
    for k in range(12):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(.02, .17) * s
        h = rnd.uniform(.45, .8) * s * (1.2 - r / s * 3.4)
        llama(x + r * math.cos(a), y + r * math.sin(a), z + .1 * s, h, .1 * s, k)
    for k in range(16):
        bola(x + rnd.uniform(-.4, .4) * s, y + rnd.uniform(-.3, .3) * s, z + rnd.uniform(.6, 2.2) * s, .008 * s, liso("ffb040", .4, emite=40))
    punto((x, y, z + .5 * s), fuerza, "ff9040", .18)


def llama(x, y, z, h, r, semilla=0):
    """lengua de fuego: amarilla abajo, naranja y roja en la punta"""
    m = bpy.data.materials.get("llama")
    if not m:
        m, nt, b = nuevo("llama")
        tc, sx = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Generated"], sx.inputs[0])
        c = rampa(nt, sx.outputs["Z"], [(0, "ffa820"), (.35, "ff7a10"), (.7, "ff3a04"), (1, "b81402")])
        nt.links.new(c.outputs["Color"], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = 1.5
        b.inputs["Base Color"].default_value = rgb("000000")
        b.inputs["Roughness"].default_value = 1
    rnd = random.Random(semilla)
    f1, f2, n, t = rnd.uniform(0, 6), rnd.uniform(0, 6), 14, 18
    v, f = [], []
    for j in range(t + 1):
        u = j / t
        q = r * (1.0 * math.sin(math.pi * min(1, u ** .62)) + .22 * (1 - u)) * (1 - u * .25)
        ox, oy = .5 * r * u * math.sin(u * 5 + f1) * 2, .5 * r * u * math.sin(u * 4 + f2)
        for i in range(n):
            a = 2 * math.pi * i / n
            v.append((ox + q * math.cos(a), oy + q * math.sin(a), h * u))
    for j in range(t):
        for i in range(n):
            f.append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))
    me = bpy.data.meshes.new("ll")
    me.from_pydata(v, [], f)
    o = bpy.data.objects.new("ll", me)
    C.collection.objects.link(o)
    o.location = (x, y, z)
    o.visible_shadow = False
    return pone(o, m, 0, True)


def arpa(loc, esc=1, rot=(0, 0, 0)):
    """arpa dorada: columna, clavijero curvo y caja"""
    oro, cu = liso("d8a040", .25, .9), liso("fff4d8", .35)
    o = [caño([(-.32, 0, .06), (-.35, 0, .5), (-.34, 0, 1.0), (-.3, 0, 1.42)], .03, oro), bola(-.3, 0, 1.46, .05, oro)]
    cue = [(-.3 + .62 * u, 0, 1.42 - .34 * math.sin(math.pi * min(1, u * 1.25)) * (1 - u * .4) - .12 * u) for u in [k / 24 for k in range(25)]]
    o.append(caño(cue, .032, oro))
    caja_ = [(-.32 + .64 * u, 0, .06 + 1.2 * u) for u in (0, 1)]
    o.append(caño(caja_, .05, madera("7a4a1c", "d8963c", "z", .3, .5)))
    o.append(caja(-.3, 0, .04, .3, .2, .08, oro, .02))
    for k in range(15):
        u = .08 + .84 * k / 15
        q = cue[int(u * 24)]
        x = q[0]
        o.append(caño([(x, 0, q[2]), (x, 0, .06 + 1.2 * (x + .32) / .64)], .0028, cu))
    return grupo(o, loc, esc, rot)


def pino(x, y, h, mat, semilla=0, nieve=None, z=0):
    """pino: pisos de ramas en punta"""
    rnd = random.Random(semilla)
    cil(x, y, z + h * .12, h * .03, h * .24, madera("2a180e", "5a3a22", "z", .9, 0), n=12)
    for k in range(9):
        t = k / 9
        r, zz = h * .26 * (1 - t) ** .85 + .05, z + h * (.16 + .82 * t)
        v, f = [(0, 0, h * .17)], []
        n = 22
        for i in range(n):
            a = 2 * math.pi * (i + rnd.uniform(-.2, .2)) / n
            q = r * (rnd.uniform(.9, 1.1) if i % 2 else .62)
            v.append((q * math.cos(a), q * math.sin(a), -h * .02 * (1 if i % 2 else -.6)))
            f.append((0, i + 1, (i + 1) % n + 1))
        for m, dz, es in ((mat, 0, 1), (nieve, h * .012, .86)):
            if not m:
                continue
            me = bpy.data.meshes.new("pi")
            me.from_pydata(v, [], f)
            o = bpy.data.objects.new("pi", me)
            C.collection.objects.link(o)
            o.location, o.rotation_euler, o.scale = (x, y, zz + dz), (0, 0, k * .7), (es, es, 1)
            pone(o, m)


def estrellas(n, semilla=0, y=95, z0=8, z1=95, x=62):
    rnd = random.Random(semilla)
    m = liso("ffffff", 1, emite=5)
    for _ in range(n):
        bola(rnd.uniform(-x, x), y, rnd.uniform(z0, z1), rnd.choice([.05, .06, .08, .13]), m)


def estante(x, y, z, a, h, prof, filas, semilla=0, ang=0, mad=None):
    """biblioteca llena de libros"""
    rnd = random.Random(semilla)
    mad = mad or madera("3a1e10", "7a4626", "x", .4, .3)
    o = [caja(s * a / 2, 0, h / 2, .05, prof, h, mad, .006) for s in (-1, 1)] + [caja(0, prof / 2, h / 2, a, .02, h, mad, 0)]
    cols = [liso(c, .55) for c in ("8a2a24", "24506a", "2f6a48", "c8963a", "5a2a5a", "e0d2b0", "3a3a48", "b85a30")]
    oro = liso("e0b850", .3, .8)
    paso = h / filas
    for f in range(filas + 1):
        o.append(caja(0, 0, f * paso, a, prof, .035, mad, .005))
        if f == filas:
            break
        px = -a / 2 + .04
        while px < a / 2 - .07:
            w, hh = rnd.uniform(.03, .062), paso * rnd.uniform(.62, .86)
            if rnd.random() < .07:
                px += .12
                continue
            o.append(caja(px + w / 2, -.02, f * paso + .018 + hh / 2, w - .003, prof * .72, hh, rnd.choice(cols), .004))
            if rnd.random() < .5:
                o.append(caja(px + w / 2, -.02 - prof * .362, f * paso + .018 + hh * .78, w - .008, .004, .016, oro, 0))
            px += w
    return grupo(o, (x, y, z), 1, (0, 0, ang))


# ---------- escenas ----------
def playa():
    """playa al atardecer con palmeras"""
    cielo_degrade([(0, "ffb060"), (.12, "ff8a5a"), (.32, "d8608a"), (.65, "6a4a9a"), (1, "2a2a6a")], 1.0)
    arena = revoque("d8a868", "f0cc90", 3, .5)
    terreno(lambda x, y: .10 * ruido(x * .5, y * .5, 2, 4) + .015 * ruido(x * 5, y * 5, 1, 3) - .16 * max(0, y - 1.5), -12, 12, -7, 9, 220, arena)
    agua(-90, 90, 3.4, 140, -.22, "2a6a90", .55, .9)
    esp = liso("fff4e8", .7)
    for k in range(3):
        y = 3.2 + k * 1.3
        caño([(-9 + i * .3, y + .22 * math.sin(i * .5 + k * 2) + .1 * math.sin(i * 1.3), -.2) for i in range(61)], .035 - .008 * k, esp)
    bola(1.6, 90, 7.5, 6.2, liso("ffc070", .8, emite=2.4))
    for x, z, s in ((-16, 21, 4.2), (17, 26, 4.8), (3, 33, 3.6), (-22, 36, 3.4)):
        nube3d(x, 88, z, s, int(x + 40), "ff9a80")
    for x, y, h, a in ((-26, 86, 7, 16), (30, 92, 9, 20)):
        bola(x, y, -1, h, liso("4a3a6a", 1), (a / h, .4, 1))
    palmera(-1.9, .5, 4.4, .75, 1)
    palmera(2.15, .9, 5.0, -.7, 2)
    palmera(-3.1, 3.0, 4.6, .5, 3)
    # tronco, guitarra, tabla de surf, farolitos, caracoles
    cil(-1.3, -1.55, .16, .17, 1.1, madera("5a3a22", "a07850", "z", .9, 0), (0, math.pi / 2, .25), .03)
    guitarra((1.36, -.9, .5), "acustica", "e0a050", 1.5, (math.radians(-14), 0, math.radians(-16)))
    cil(1.45, -.62, .22, .2, .5, madera("5a3a22", "a07850", "z", .9, 0), bisel=.03)
    t = silueta([(0, -.95), (.2, -.6), (.24, .1), (.13, .75), (0, 1.0), (-.13, .75), (-.24, .1), (-.2, -.6)], .05, liso("f8f0e0", .15, barniz=1), .02)
    t.location, t.rotation_euler = (-1.5, -.45, .92), (math.radians(80), math.radians(-9), math.radians(10))
    for z, c in ((-.2, "ff5a4a"), (0, "28b0b0"), (.2, "ffb830")):
        o = caja(-1.468 - .16 * z, -.52 + .0 * z, .95 + z, .4 - abs(z) * .15, .012, .11, liso(c, .2, barniz=1), .004, (math.radians(-10), math.radians(-9), math.radians(10)))
    rnd = random.Random(92)
    for _ in range(26):
        x, y = rnd.choice([-1, 1]) * rnd.uniform(.9, 2.4), rnd.uniform(-3, 1.4)
        bola(x, y, .03, rnd.uniform(.02, .04), liso(rnd.choice(["fff0e0", "ffb8a0", "f0d0b0"]), .4), (1, .8, .6))
    for x, y in ((-1.0, -2.5), (1.15, -2.3)):
        cil(x, y, .13, .09, .24, liso("fff0d8", .08, vidrio=.9))
        bola(x, y, .12, .045, liso("ffa040", .3, emite=40), (1, 1, 1.7))
        punto((x, y, .28), 9, "ffa850", .06)
    bombitas((-1.2, .1, 3.4), (1.6, .6, 3.7), .75, 11, "ffcf80", 22, 3)
    sol((78, 0, 178), 3.2, "ffb070", .03)
    area((0, -5.4, 4.5), (0, 0, .6), 210, 3.5, "ffd0a8")
    camara(-5.5, 1.35, 1.75)


def fogon():
    """campamento de noche con fogata, carpa y Vía Láctea"""
    cielo_degrade([(0, "3a5a8a"), (.2, "24386e"), (.6, "101a44"), (1, "080c26")], .75)
    estrellas(520, 93)
    rnd = random.Random(931)
    va = liso("c8d4ff", 1, emite=2.4)
    for _ in range(420):
        t = rnd.uniform(-1, 1)
        bola(-8 + 34 * t + rnd.gauss(0, 3.6), 96, 48 + 40 * t + rnd.gauss(0, 3.4), rnd.choice([.05, .06, .09]), va)
    monte = por_altura([(0, "1a2440"), (.6, "34466e"), (.75, "a8b8dc"), (1, "e0e8ff")], 0, 17, .25, .4)
    terreno(lambda x, y: max(0, 15 * (1 - abs(x + 6) / 24) ** 1.2 if abs(x + 6) < 24 else 0) * max(0, 1 - abs(y - 52) / 16) + max(0, 11 * (1 - abs(x - 20) / 18) if abs(x - 20) < 18 else 0) * max(0, 1 - abs(y - 50) / 14) + 1.6 * ruido(x * .18, y * .18, 2, 6), -46, 46, 34, 70, 170, monte)
    terreno(lambda x, y: .1 * ruido(x * .5, y * .5, 5) + .02 * abs(x), -20, 20, -7, 34, 200, revoque("1e2a18", "3a4a26", 3, .8))
    p = [mata(180, .2, .26, liso(c, .8), k, .007, .4) for k, c in enumerate(("3a5a28", "4c6e30", "2c4a24"))]
    for _ in range(700):
        x, y = rnd.uniform(-6, 6), rnd.uniform(-3.8, 9)
        if math.hypot(x, y + .3) < 1.25:
            continue
        copia(rnd.choice(p), (x, y, .1 * ruido(x * .5, y * .5, 5) + .02 * abs(x)), rnd.uniform(.5, 1), (0, 0, rnd.uniform(0, 6)))
    vp = [liso(c, .9) for c in ("16301e", "1e3c26", "122818")]
    for k, (x, y, h) in enumerate(((-2.7, 1.6, 5.2), (2.9, 2.4, 6), (-4.2, 5, 7), (4.6, 6, 7.4), (-2.2, 9, 6.4), (2.2, 10, 6), (-7, 10, 9), (7.5, 11, 9), (-4.6, 16, 9), (4.4, 17, 9), (.4, 20, 7), (-9, 20, 10), (10, 21, 11))):
        pino(x, y, h, vp[k % 3], k)
    # carpa iluminada
    lona, lona2 = liso("e07020", .7, emite=.28), liso("ffa040", .7, emite=.5)
    me = bpy.data.meshes.new("ca")
    me.from_pydata([(-1, -.9, 0), (1, -.9, 0), (0, -.9, 1.35), (-1, 1.1, 0), (1, 1.1, 0), (0, 1.1, 1.35)], [], [(0, 2, 5, 3), (1, 4, 5, 2), (3, 5, 4)])
    o = bpy.data.objects.new("ca", me)
    C.collection.objects.link(o)
    o.location, o.rotation_euler = (1.55, 1.1, .02), (0, 0, -.35)
    pone(o, lona)
    me = bpy.data.meshes.new("cb")
    me.from_pydata([(-1, 0, 0), (-.28, 0, 0), (0, 0, 1.35), (.28, 0, 0), (1, 0, 0), (0, .5, 0), (0, .5, 1.1)], [], [(0, 1, 2), (3, 4, 2)])
    o = bpy.data.objects.new("cb", me)
    C.collection.objects.link(o)
    o.location, o.rotation_euler = (1.55 - .33, .24, .02), (0, 0, -.35)
    pone(o, lona2)
    punto((1.6, 1.0, .6), 14, "ffc070", .15)
    fuego(0, -.35, .02, 1.05, 130)
    tr = madera("3a2416", "7a5434", "z", .9, 0)
    for x, a in ((-1.5, .5), (1.62, -.55)):
        cil(x, -1.05, .17, .17, 1.25, tr, (0, math.pi / 2, a), .03)
    guitarra((-1.45, -.62, .58), "acustica", "d89a50", 1.45, (math.radians(-16), 0, math.radians(20)))
    cil(1.5, -1.0, .43, .075, .15, liso("d04038", .35, barniz=.6))
    cil(-2.05, -1.7, .14, .1, .26, liso("fff0d8", .1, vidrio=.8))
    bola(-2.05, -1.7, .14, .05, liso("ffb050", .3, emite=40), (1, 1, 1.6))
    punto((-2.05, -1.7, .36), 14, "ffb060", .06)
    bombitas((-2.6, 1.3, 2.9), (2.7, 1.6, 3.2), .55, 13, "ffcf80", 24, 3)
    area((0, -5.4, 4), (0, 0, .8), 170, 3, "ffc090")
    area((-6, 0, 9), (0, 1, 0), 900, 6, "7a9aff")
    area((1, 12, 12), (0, 2, 0), 1500, 10, "6a90ff")
    camara(-5.5, 1.35, 1.85)


def desierto():
    """campamento bíblico: carpas, dunas y cántaros al atardecer"""
    cielo_degrade([(0, "ffd8a0"), (.18, "ffb070"), (.45, "e88a80"), (1, "5a5aa8")], 1.0)
    dun = revoque("c88a48", "e8b474", 1.2, .5)
    terreno(lambda x, y: 5.2 * max(0, math.sin(x * .09 + 1.2) * .6 + .5) * smooth((y - 20) / 22) + 1.2 * ruido(x * .07, y * .07, 3, 3) * smooth((y - 10) / 10), -60, 60, 10, 75, 200, dun)
    terreno(lambda x, y: .16 * ruido(x * .25, y * .25, 5, 3) + (.016 * math.sin(y * 9 + 2.5 * math.sin(x * .9))) * smooth(abs(x) - .6 if y < 0 else 1) - (.16 * ruido(x * .25, y * .25, 5, 3) * (1 - smooth((math.hypot(x, max(0, y + .6)) - 2.2) / 2))), -16, 16, -7, 16, 240, dun)
    for k, (x, y, s) in enumerate(((-11, 47, 1), (0, 55, 1.25), (13, 50, .9))):
        bola(x, y, 1.5, 3.6 * s, liso("9a5a5a", 1), (2.6, 1, 1.4))
    bola(-9, 92, 17, 3.6, liso("ffd890", .8, emite=2.2))

    def carpa(x, y, a, p, h, c1, c2, ang, sem=0):
        rnd = random.Random(sem)
        v, f, mi = [], [], []
        n, m = 40, 14
        for j in range(m + 1):
            for i in range(n + 1):
                u, w = i / n * 2 - 1, j / m
                cae = 1 - abs(u) ** 1.7
                z = h * (.42 + .58 * cae) * (1 - .1 * math.sin(math.pi * w)) + .025 * math.sin(u * 19 + w * 3)
                v.append((a * u, p * (w - .5), z))
        for j in range(m):
            for i in range(n):
                f.append((j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i))
                mi.append((i // 5) % 2)
        me = bpy.data.meshes.new("te")
        me.from_pydata(v, [], f)
        for c in (c1, c2):
            me.materials.append(tela(c, None, 90))
        for q, k in zip(me.polygons, mi):
            q.material_index, q.use_smooth = k, True
        o = bpy.data.objects.new("te", me)
        C.collection.objects.link(o)
        sd = o.modifiers.new("s", "SOLIDIFY")
        sd.thickness = .02
        pz = [o]
        pal = madera("4a2e1a", "8a6038", "z", .8, 0)
        for sx in (-1, -.36, .36, 1):
            hh = h * (.42 + .58 * (1 - abs(sx) ** 1.7))
            pz.append(cil(a * sx * .97, -p * .47, hh / 2, .03, hh, pal, n=14))
        for sx in (-1, 1):
            pz.append(caño([(a * sx, -p * .5, h * .42), (a * sx * 1.35, -p * .75, 0)], .008, liso("d8c090", .9)))
            pz.append(caja(a * sx * .98, 0, h * .21, .02, p, h * .42, tela(c1, None, 90), 0))
        pz.append(caja(0, p * .5, h * .4, a * 1.9, .02, h * .8, tela("7a3a28", None, 90), 0))
        for k in range(3):
            pz.append(caja((k - 1) * a * .5, p * .05, .06 + .02 * k, a * .42, p * .4, .12, tela(("b83a2c", "24505e", "d89a30")[k], None, 120), .04))
        grupo(pz, (x, y, 0), 1, (0, 0, ang))
        punto((x, y, h * .5), 40, "ffb060", .1)
    carpa(-1.75, 1.0, 1.35, 1.8, 2.3, "8a3a28", "d8b078", .2, 1)
    carpa(2.05, 1.9, 1.3, 1.8, 2.2, "34505a", "e0c08a", -.22, 2)
    carpa(-4.6, 7, 1.5, 2, 2.4, "b86a30", "e8c890", .1, 3)
    carpa(4.9, 8.5, 1.5, 2, 2.4, "7a2a30", "e0b878", -.15, 4)
    carpa(.4, 12.5, 1.5, 2, 2.4, "8a5a30", "f0d8a0", 0, 5)
    palmera(3.0, 4.6, 4.8, -.5, 11, 0, ("3a6a30", "5a8a38", "7a9a40"))
    palmera(-3.2, 4.4, 5.2, .5, 12, 0, ("3a6a30", "5a8a38", "7a9a40"))
    barro = [revoque(c, d, 8, .3) for c, d in (("9a4a28", "b8623a"), ("7a3820", "a05030"), ("c08048", "d89a60"))]
    for k, (x, y, s) in enumerate(((-1.75, -.85, 1.15), (-1.42, -1.12, .8), (-2.05, -1.3, .9), (1.9, -.4, 1.1), (1.62, -1.35, .6))):
        m = barro[k % 3]
        cil(x, y, .16 * s, .1 * s, .32 * s, m, r2=.2 * s, bisel=0)
        bola(x, y, .33 * s, .2 * s, m, (1, 1, .8))
        cil(x, y, .5 * s, .085 * s, .14 * s, m)
        aro(x, y, .57 * s, .09 * s, .018 * s, m)
    arpa((1.28, -1.0, 0), .95, (math.radians(-6), 0, math.radians(-14)))
    caja(0, -2.2, .02, 1.5, 1.9, .015, tela("9a2c24", "b84030", 120), .004)
    for y in (-3.05, -1.35):
        caja(0, y, .03, 1.42, .1, .012, tela("e8b850", None, 120), .003)
    fuego(.0, .3, .0, .85, 60)
    sol((66, 0, 150), 3.4, "ffc080", .02)
    area((0, -5.4, 4.5), (0, 0, .8), 230, 3.5, "ffdcb8")
    camara(-5.5, 1.35, 1.75)


def palacio():
    """salón antiguo con columnas de piedra, cortinas y lámparas"""
    m, nt, b = nuevo("marmol")
    t = textura(nt, "ShaderNodeTexNoise", 1.6, Detail=12, Roughness=.7, Distortion=1.8)
    r = rampa(nt, t.outputs["Fac"], [(.36, "b89a70"), (.5, "e8d4ae"), (.58, "d0b488"), (.75, "f0e2c4")])
    nt.links.new(r.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value, b.inputs["Coat Weight"].default_value = .16, .6
    jun = liso("7a6040", .8)
    caja(0, -1, -.08, 8, 16, .1, jun, 0)
    for i in range(-5, 5):
        for j in range(-9, 7):
            caja(i * .8 + .4, j * .8 + .4, -.03, .788, .788, .06, m, .004)
    pie = revoque("c8a878", "e0c89c", 4, .3)
    caja(0, 5.2, 3, 9, .3, 7, pie, 0)
    for s in (-1, 1):
        caja(s * 3.6, 0, 3, .3, 14, 7, pie, 0)
    oro = liso("e0a838", .22, 1)
    for y in (-.6, 1.6, 3.8):
        for s in (-1, 1):
            x = s * 1.95
            caja(x, y, .1, .78, .78, .2, pie, .03)
            aro(x, y, .24, .31, .055, pie)
            for k in range(16):
                a = k * math.pi / 8
                cil(x + .235 * math.cos(a), y + .235 * math.sin(a), 2.3, .055, 4.1, pie, n=16, bisel=0)
            cil(x, y, 2.3, .25, 4.1, pie)
            aro(x, y, 4.32, .3, .05, oro)
            cil(x, y, 4.5, .28, .3, pie, r2=.46)
            caja(x, y, 4.74, .98, .98, .18, pie, .03)
        caja(0, y, 5.0, 7, .5, .36, madera("4a2a14", "8a5a30", "x", .5, .2), .02)
    vioA, vioB = tela("6a1638", "8a2450", 60), tela("24386e", "30508e", 60)
    for s in (-1, 1):
        for k in range(9):
            cil(s * (1.02 + k * .075), 4.75 + .05 * math.sin(k * 2), 2.5, .06, 4.6, vioA if s < 0 else vioB, n=20)
    # escalinata, trono y vano iluminado
    for k in range(3):
        caja(0, 4.4 - k * .0 + k * .15, .08 + k * .16, 2.6 - k * .4, 1.4 - k * .3, .16, m, .012)
    caja(0, 5.02, 2.1, 1.5, .06, 3.2, liso("ffc878", .6, emite=.75), 0)
    punto((0, 3.9, 2.6), 60, "ffd8a0", .3)
    mad = madera("5a2e12", "a8642c", "z", .35, .4)
    caja(0, 4.55, .85, .8, .6, .16, mad, .03)
    caja(0, 4.82, 1.55, .84, .1, 1.6, mad, .04)
    caja(0, 4.76, 1.5, .62, .05, 1.2, tela("8a1c2c", None, 120), .03)
    bola(0, 4.8, 2.42, .11, oro)
    for s in (-1, 1):
        caja(s * .4, 4.5, 1.12, .1, .6, .09, mad, .02)
        bola(s * .4, 4.2, 1.18, .06, oro)
    # alfombra y candelabros
    caja(0, .6, .008, 1.3, 8.4, .016, tela("8a1c2c", "a02c3a", 140), .004)
    for s in (-1, 1):
        caja(s * .58, .6, .014, .06, 8.4, .014, tela("e8b850", None, 140), .003)
    for x, y in ((-1.3, -1.5), (1.3, -1.5), (-1.2, 1.4), (1.2, 1.4)):
        cil(x, y, .04, .17, .06, oro, r2=.1)
        cil(x, y, .72, .02, 1.35, oro)
        bola(x, y, .75, .05, oro)
        for k in range(-3, 4):
            if k:
                caño([(x + abs(k) * .085 * math.copysign(1, k) * math.sin(q * math.pi / 16), y, 1.38 - abs(k) * .085 * math.cos(q * math.pi / 16)) for q in range(9)], .012, oro)
            hx = x + k * .085
            cil(hx, y, 1.42, .022, .06, oro, r2=.03)
            bola(hx, y, 1.49, .016, liso("ffb040", .3, emite=55), (1, 1, 2))
        punto((x, y - .05, 1.62), 16, "ffb060", .08)
    violin((0, 0, -9), .01)
    arpa((-.95, 2.7, .0), 1.15, (0, 0, .3))
    arpa((1.12, -.5, 0), 1.1, (0, 0, -.35))
    caja(0, 0, 5.35, 7.2, 14, .1, madera("4a2a14", "8a5a30", "y", .5, .2), 0)
    for x, y, s in ((-1.2, -.5, 1.0), (-1.42, -.85, .7)):
        bar = revoque("8a4428", "a85a38", 8, .3)
        cil(x, y, .16 * s, .1 * s, .32 * s, bar, r2=.2 * s, bisel=0)
        bola(x, y, .33 * s, .2 * s, bar, (1, 1, .8))
        cil(x, y, .5 * s, .08 * s, .14 * s, bar)
        aro(x, y, .57 * s, .09 * s, .018 * s, oro)
    foco((-2.8, -3.4, 6.2), (.6, 1.8, 0), 900, 30, "ffe0b0", .5, .1)
    foco((-2.8, .4, 6.2), (.8, 4, .6), 900, 30, "ffe0b0", .5, .1)
    area((0, -5.4, 4.2), (0, 0, 1.4), 200, 3, "ffe8cc")
    niebla(.012, "ffe8c8", ((0, -.4, 2.6), (6.8, 10, 5.2)))
    cielo("ffe0b8", .3)
    camara(-5.5, 1.35, 1.7)


def cochera():
    """sala de ensayo en la cochera: batería, amplis y herramientas"""
    piso = revoque("6a6862", "8a8880", 1.6, .15, .5)
    caja(0, -3, -.05, 6, 7, .1, piso, 0)
    ladrillos(-2.6, 2.6, 0, 0, 1.5, [("a85a40", "c0704c"), ("8a4430", "a85a40")], "b8a894")
    tab = madera("7a5230", "c89a62", "x", .6, .1)
    pared_tablas(tab, -2.6, 2.6, .02, 1.5, 5.4, .2, False)
    for s in (-1, 1):
        caja(s * 2.45, -3, 2.7, .1, 6.4, 5.4, madera("6a4628", "b88850", "y", .6, .1), 0)
    viga = madera("3a2414", "7a5030", "x", .6, .1)
    for y in (-.6, -1.9, -3.2):
        caja(0, y, 4.95, 5, .14, .2, viga, .012)
    caja(0, -3, 5.12, 5, 7, .06, madera("5a3a20", "a07444", "y", .6, 0), 0)
    # tablero de herramientas
    caja(-1.35, -.05, 3.0, 1.35, .04, 1.1, revoque("c8a060", "d8b478", 30, .1), .01)
    met = liso("c8ccd4", .25, 1)
    for k, c in enumerate(("e04030", "f0b030", "3080c0", "38a060", "e07028")):
        x = -1.85 + k * .25
        caja(x, -.09, 2.78, .045, .04, .24, liso(c, .4, barniz=.4), .015)
        caja(x, -.09, 3.05, .022, .02, .32, met, .004)
    aro(-1.7, -.09, 3.38, .07, .014, met, (math.pi / 2, 0, 0))
    aro(-1.4, -.09, 3.36, .1, .018, liso("e07028", .5), (math.pi / 2, 0, 0))
    caja(-1.0, -.09, 3.36, .3, .03, .07, liso("d0a050", .5), .006)
    # estante con latas y casetes
    caja(1.45, -.18, 2.75, 1.4, .32, .05, tab, .008)
    caja(1.45, -.18, 3.5, 1.4, .32, .05, tab, .008)
    rnd = random.Random(96)
    for z in (2.775, 3.525):
        x = .85
        while x < 2.05:
            c = rnd.choice(["e04838", "f0b838", "2a80b0", "e8e0cc", "48a070", "8a4ab0"])
            if rnd.random() < .5:
                r = rnd.uniform(.06, .1)
                cil(x + r, -.18, z + .11, r, .22, liso(c, .35, .2))
                x += 2 * r + .02
            else:
                a, h = rnd.uniform(.12, .24), rnd.uniform(.14, .3)
                caja(x + a / 2, -.18, z + h / 2, a, .22, h, liso(c, .5), .01)
                x += a + .02
    # cartel de luz
    aro(0, -.06, 3.75, .43, .022, liso("ff4a3a", .3, emite=12), (math.pi / 2, 0, 0))
    g = [(x * 1.35, -.07, 3.62 + z * 1.35) for x, z in suaviza(espejo(AC))]
    caño(g + g[:1], .013, liso("ffc040", .3, emite=14))
    caño([(-.03, -.07, 3.97), (-.03, -.07, 4.1), (.03, -.07, 4.1), (.03, -.07, 3.97)], .01, liso("40c8ff", .3, emite=14))
    # batería sobre alfombra
    for i, (c, a, b_) in enumerate((("7a1c24", 2.5, 1.7), ("e0c088", 2.3, 1.5), ("2a4a5a", 2.14, 1.34))):
        caja(0, -.95, .006 + i * .003, a, b_, .008, tela(c, None, 140), .003)
    casco, cro, par = liso("c8202c", .15, .3, barniz=1), liso("d8d8e0", .15, 1), liso("f4f0e8", .5)
    cil(0, -.85, .4, .38, .42, casco, (math.pi / 2, 0, 0), .01)
    cil(0, -1.065, .4, .36, .012, par, (math.pi / 2, 0, 0))
    aro(0, -1.06, .4, .375, .02, cro, (math.pi / 2, 0, 0))
    for x, y, z, r, h, inc in ((-.27, -.72, .98, .19, .24, .3), (.27, -.72, .98, .21, .26, .3), (.78, -.78, .5, .26, .42, 0), (-.72, -.9, .62, .23, .16, 0)):
        cil(x, y, z, r, h, casco, (inc, 0, 0))
        cil(x, y - math.sin(inc) * (h / 2 + .004), z + math.cos(inc) * (h / 2 + .004), r * .97, .008, par, (inc, 0, 0))
        aro(x, y - math.sin(inc) * (h / 2), z + math.cos(inc) * (h / 2), r, .012, cro, (inc, 0, 0))
        if inc == 0:
            for k in range(3):
                q = k * 2.09
                caño([(x + r * .9 * math.cos(q), y + r * .9 * math.sin(q), z), (x + r * 1.1 * math.cos(q), y + r * 1.1 * math.sin(q), 0)], .011, cro)
    bro = liso("e8b840", .2, 1)
    for x, y, z, r, a in ((-.95, -.6, 1.52, .27, .22), (1.0, -.6, 1.62, .3, -.22), (-1.08, -.95, 1.02, .2, 0)):
        cil(x, y, z / 2, .012, z, cro)
        cil(x, y, z, r, .012, bro, (.2, a, 0), r2=.03, n=80)
        cil(x, y, z + .02, .02, .05, liso("202024", .5))
    ampli(-1.68, -.4, 0, .84, .86, "1c1c20", "9a8868", math.radians(20))
    ampli(1.7, -.4, 0, .84, .72, "e0d0a8", "7a4030", math.radians(-20))
    ampli(1.7, -.4, .74, .7, .5, "24343c", "b8a888", math.radians(-20))
    guitarra((-1.36, -1.25, .52), "electrica", "38a0c0", 1.4, (math.radians(-10), 0, math.radians(24)))
    guitarra((1.36, -1.25, .52), "electrica", "f0c030", 1.4, (math.radians(-10), 0, math.radians(-24)))
    neg = liso("101014", .5)
    bombitas((-2.35, -.7, 4.75), (2.35, -.7, 4.75), .35, 12, "ffc878", 24, 4)
    bombitas((-2.35, -2.0, 4.8), (2.35, -2.0, 4.8), .3, 12, "ffc878", 24, 4)
    for x in (-1.2, 1.2):
        foco((x, -2.2, 4.8), (x * .4, -.7, .4), 420, 46, "ffe0b8", .6)
    punto((0, -.5, 3.7), 14, "ff6a50", .3)
    area((0, -5.3, 4.2), (0, 0, 1.6), 170, 3, "ffecd8")
    cielo("ffe8d0", .3)
    camara()


def anden():
    """estación de tren al anochecer"""
    cielo_degrade([(0, "ff9a60"), (.15, "d0608a"), (.45, "4a3a80"), (1, "141a44")], .7)
    estrellas(120, 97, 95, 30, 95)
    for k in range(9):
        for i in range(-3, 4):
            caja(i * .8, -5.6 + k * .8, -.03, .79, .79, .06, revoque("8a7c6c", "a89a88", 3, .2, .6), .006)
    caja(0, 1.42, -.03, 5.8, .16, .062, liso("f0c030", .6), .004)
    caja(0, 1.6, -.5, 5.8, .2, 1.0, revoque("6a5e52", "8a7c6c", 3, .3), 0)
    gr = revoque("4a443e", "6e665c", 14, 1)
    caja(0, 14, -1.05, 60, 26, .1, gr, 0)
    # tren
    verde, crema, vent = liso("8a1e28", .25, barniz=.9), liso("f0dcb0", .3, barniz=.6), liso("ffc470", .3, emite=1.15)
    neg, cro = liso("16161a", .5), liso("c8c8d0", .2, 1)
    for c in range(-1, 2):
        cx = c * 7.4 + 1.6
        caja(cx, 3.2, .75, 7.2, 2.4, 1.3, verde, .08)
        caja(cx, 3.2, 1.95, 7.2, 2.4, 1.25, crema, .08)
        caja(cx, 3.2, 1.36, 7.22, 2.44, .07, liso("e0a838", .25, 1), .01)
        caja(cx, 3.2, 2.72, 7.1, 2.1, .34, liso("4a4a54", .4, .3), .14)
        for k in range(6):
            x = cx - 2.9 + k * 1.16
            caja(x, 1.985, 1.98, .82, .05, .82, neg, .05)
            caja(x, 1.965, 1.98, .7, .04, .7, vent, .04)
            caja(x, 1.945, 1.98, .7, .02, .03, neg, 0)
            caja(x - .3, 1.93, 2.0, .1, .03, .66, tela("b83a2c", None, 100), .01)
        for k in (-2.6, -1.8, 1.8, 2.6):
            cil(cx + k, 2.1, -.15, .4, .12, neg, (math.pi / 2, 0, 0))
            cil(cx + k, 2.03, -.15, .16, .05, cro, (math.pi / 2, 0, 0))
    # techo de hierro y columnas
    hier = liso("1e4a42", .4, .4)
    for s in (-1, 1):
        for y in (-.2, -3.0):
            x = s * 2.02
            cil(x, y, 2.3, .065, 4.6, hier)
            cil(x, y, .2, .13, .4, hier, r2=.08)
            aro(x, y, 3.6, .09, .02, liso("e0a838", .25, 1))
            for d in (-1, 1):
                caño([(x, y, 3.6), (x + d * .3, y, 4.05), (x + d * .85, y, 4.42)], .028, hier)
                aro(x + d * .26, y, 4.24, .12, .014, hier, (math.pi / 2, 0, 0))
    for y in (-.2, -3.0):
        caja(0, y, 4.56, 6, .14, .18, hier, .01)
    for k in range(34):
        caja(-2.9 + k * .175, -1.8, 4.74, .165, 5.2, .05, madera("6a4226", "a87848", "y", .6, .1), .004)
    # reloj
    caño([(0, -.6, 4.5), (0, -.6, 3.98)], .03, hier)
    cil(0, -.6, 3.62, .38, .16, hier, (math.pi / 2, 0, 0), .02)
    cil(0, -.69, 3.62, .33, .01, liso("fff6dc", .4, emite=1.6), (math.pi / 2, 0, 0))
    for k in range(12):
        a = k * math.pi / 6
        caja(.28 * math.sin(a), -.702, 3.62 + .28 * math.cos(a), .016, .006, .05, neg, 0, (0, a, 0))
    caja(.05, -.708, 3.7, .024, .006, .2, neg, 0, (0, .55, 0))
    caja(-.09, -.708, 3.6, .018, .006, .25, neg, 0, (0, -1.35, 0))
    # bancos, valijas, guitarra y faroles
    mad = madera("6a3c1c", "b0743c", "x", .4, .4)
    for s in (-1, 1):
        cx = s * 1.45
        for k in range(4):
            caja(cx, .25 - k * .1, .46, 1.15, .085, .035, mad, .008)
            caja(cx, .34 + k * .02, .58 + k * .115, 1.15, .03, .095, mad, .008)
        for d in (-.5, .5):
            caño([(cx + d, -.1, 0), (cx + d, -.08, .44), (cx + d, .3, .44), (cx + d, .4, 1.0)], .02, hier)
            caño([(cx + d, .3, .44), (cx + d, .4, 0)], .02, hier)
    for x, y, a, p, h, c, z in ((1.4, -.75, .62, .24, .42, "8a5a30", 0), (1.38, -.75, .5, .22, .3, "2a5a6a", .43), (1.55, -1.15, .3, .22, .4, "a83a2c", 0)):
        caja(x, y, z + h / 2, a, p, h, liso(c, .45, barniz=.2), .04)
        for d in (-.3, .3):
            caja(x + d * a, y - p / 2 - .004, z + h / 2, .035, .012, h * .96, liso("3a2416", .6), .003)
        caño([(x - .07, y, z + h), (x - .07, y, z + h + .05), (x + .07, y, z + h + .05), (x + .07, y, z + h)], .011, liso("3a2416", .5))
    guitarra((-1.42, -.72, .52), "acustica", "d89a50", 1.5, (math.radians(-12), 0, math.radians(18)))
    for s in (-1, 1):
        for y in (-.2, -3.0):
            caño([(s * 2.02, y, 3.2), (s * 1.62, y, 3.36), (s * 1.6, y, 3.2)], .016, hier)
            bola(s * 1.6, y, 3.05, .13, liso("ffd090", .4, emite=3.5))
            punto((s * 1.6, y - .2, 2.95), 46, "ffc880", .13)
    maceta(-2.12, -1.5, 0, 1.1, "a85a34", 3)
    area((0, -5.4, 4), (0, 0, 1.2), 170, 3, "ffd8b8")
    area((0, 1.0, 4.4), (0, -2, 0), 60, 3, "ffc890")
    niebla(.01, "ffd8c0", ((0, 0, 2.4), (7, 11, 5.4)))
    camara(-5.5, 1.38, 1.7)


def calle():
    """calle colonial de colores con adoquines y banderines"""
    cielo_degrade([(0, "ffe0b0"), (.25, "8accf0"), (1, "2a78d0")], 1.0)
    rnd = random.Random(98)
    ado = [caja(0, -90, 0, .23, .155, .08, revoque(a, b, 9, .5, .6), .025) for a, b in (("7a7068", "9a9084"), ("6a625e", "8a8078"), ("8a7a6a", "aa9a86"))]
    caja(0, 3, -.07, 12, 24, .06, liso("4a4038", 1), 0)
    for j in range(-26, 62):
        for i in range(-13, 14):
            copia(rnd.choice(ado), (i * .245 + (j % 2) * .12, j * .17, -.035 + rnd.uniform(-.008, .008)), 1, (rnd.uniform(-.03, .03), rnd.uniform(-.03, .03), rnd.uniform(-.05, .05)))
    teja = revoque("a8482c", "c86a44", 6, .4)
    blanco = liso("f8f0e0", .6)
    fl = [liso(c, .6) for c in ("f04a6a", "ff8a3a", "f8d040", "e858b0", "ffffff")]
    ver = [liso(c, .7) for c in ("3a7a34", "56a040", "2c6030")]
    mata_ = hojas(160, .17, .07, ver, 5)
    lote = [("f0a83a", "f8c060", "2a6a7a"), ("d8583c", "ec7450", "2f5a4a"), ("3a98a8", "50b4c0", "8a3a24"), ("e8d8b0", "f8ecd0", "2a4a8a"), ("7a5ab0", "9474c8", "e0a030"), ("e87a8a", "f49aa4", "2f6a5a")]
    n = 0
    for s in (-1, 1):
        y = -3.4
        for k in range(5):
            c1, c2, cp = lote[(k * 2 + (0 if s < 0 else 1)) % 6]
            a, h = 3.0 + .3 * (k % 2), 4.3 + .7 * ((k + (s > 0)) % 3)
            x = s * 3.55
            m = revoque(c1, c2, 2.4, .25)
            caja(x, y + a / 2, h / 2, 3.2, a - .02, h, m, .02)
            caja(x - s * 0, y + a / 2, .25, 3.26, a, .5, revoque("8a7a6a", "a89a88", 5, .4), .01)
            for q in range(int(a / .16)):
                cil(x - s * 1.55, y + .08 + q * .16, h + .06, .085, .62, teja, (0, s * 1.2, 0), n=14, bisel=0)
            caja(x - s * 1.62, y + a / 2, h - .1, .12, a, .12, blanco, .02)
            pared = x - s * 1.6
            mp = madera("3a2010" if k % 2 else "2a4a4a", cp, "z", .5, .3)
            # puerta y ventanas con reja y balcón
            for dy, z, al, tip in ((a * .28, 1.15, 2.2, "p"), (a * .74, 1.5, 1.2, "v"), (a * .28, 3.2, 1.3, "b"), (a * .74, 3.2, 1.3, "b")):
                yy = y + dy
                if z + al / 2 > h - .2:
                    continue
                caja(pared, yy, z, .1, 1.02 if tip != "p" else 1.06, al + .2, blanco, .02)
                caja(pared - s * .04, yy, z, .08, .84, al, mp, .015)
                if tip != "p":
                    for d in (-.21, .21):
                        caja(pared - s * .085, yy + d, z, .02, .34, al - .16, liso("ffd488", .2, emite=.7), .004)
                        caja(pared - s * .1, yy + d, z, .02, .03, al - .16, mp, 0)
                else:
                    for zz in (.6, 1.6):
                        for d in (-.2, .2):
                            caja(pared - s * .085, yy + d, zz + .1, .03, .28, .7, mp, .02)
                    bola(pared - s * .12, yy + .3, 1.1, .035, liso("e0b040", .2, 1))
                if tip == "b":
                    hi = liso("1c1c22", .4, .5)
                    caja(pared - s * .24, yy, z - al / 2 - .1, .42, 1.2, .07, blanco, .015)
                    for d in range(9):
                        cil(pared - s * .42, yy - .54 + d * .135, z - al / 2 + .16, .011, .46, hi, n=10, bisel=0)
                    caja(pared - s * .42, yy, z - al / 2 + .4, .035, 1.16, .035, hi, .006)
                    for d in (-.36, 0, .36):
                        copia(mata_, (pared - s * .46, yy + d, z - al / 2 + .06), 1.05, (0, 0, d * 9))
                        for q in range(8):
                            bola(pared - s * (.5 + rnd.uniform(0, .12)), yy + d + rnd.uniform(-.16, .16), z - al / 2 + rnd.uniform(-.06, .2), .032, fl[(k + q % 2) % 5])
                if tip == "v":
                    for d in (-.25, .25):
                        cil(pared - s * .2, yy + d, .16, .1, .32, liso("c0603a", .7), r2=.15, n=24)
                        copia(mata_, (pared - s * .2, yy + d, .44), 1.2, (0, 0, d * 5))
                        for q in range(7):
                            bola(pared - s * (.2 + rnd.uniform(0, .16)), yy + d + rnd.uniform(-.15, .15), .44 + rnd.uniform(-.05, .19), .034, fl[(k + 2 + q % 2) % 5])
            if k % 2 == 0:
                hi = liso("1c1c22", .4, .5)
                caño([(pared, y + a * .5, 2.75), (pared - s * .35, y + a * .5, 2.9), (pared - s * .4, y + a * .5, 2.75)], .016, hi)
                caja(pared - s * .4, y + a * .5, 2.58, .15, .15, .24, liso("ffd890", .3, emite=3), .02)
                caja(pared - s * .4, y + a * .5, 2.73, .2, .2, .04, hi, .01)
            y += a
    # cúpula de iglesia al fondo
    ig = revoque("f4e8cc", "fff8e8", 3, .15)
    caja(0, 17, 2.6, 4, 2, 5.2, ig, .04)
    for s in (-1, 1):
        caja(s * 1.6, 16.4, 4.3, 1.1, 1.1, 8.6, ig, .04)
        caja(s * 1.6, 16.4, 8.7, 1.35, 1.35, .22, blanco, .04)
        cil(s * 1.6, 16.4, 9.4, .62, 1.3, teja, r2=.04, n=24)
        caja(s * 1.6, 15.83, 7.6, .5, .1, 1.0, liso("4a3a3a", .8), .02)
        bola(s * 1.6, 15.8, 7.5, .2, liso("d8a030", .3, 1))
    bola(0, 17, 5.4, 1.35, liso("3a98a8", .35, barniz=.4))
    caja(0, 15.95, 1.5, 1.2, .1, 2.8, madera("3a2010", "7a4a28", "z"), .03)
    cil(0, 15.95, 3.9, .5, .1, liso("d8583c", .4, emite=.4), (math.pi / 2, 0, 0))
    # banderines
    ban = [liso(c, .7) for c in ("f04a4a", "f8c030", "30a8b8", "f07ab0", "50b060", "f88a30")]
    for y, z in ((-.6, 4.5), (1.8, 4.9), (4.6, 5.3), (8, 5.8)):
        p = [(-1.95 + 3.9 * k / 26, y, z - .4 * math.sin(math.pi * k / 26)) for k in range(27)]
        caño(p, .006, blanco)
        for k in range(1, 26, 2):
            me = bpy.data.meshes.new("b")
            t = rnd.uniform(-.05, .05)
            me.from_pydata([(-.12, 0, 0), (.12, 0, 0), (0, t, -.32)], [], [(0, 1, 2)])
            o = bpy.data.objects.new("b", me)
            C.collection.objects.link(o)
            o.location = p[k]
            pone(o, ban[(k // 2 + int(y)) % 6])
    guitarra((-1.36, -1.0, .52), "acustica", "d89a50", 1.45, (math.radians(-10), 0, math.radians(28)))
    cil(1.42, -1.1, .3, .17, .6, madera("5a3418", "a8703c", "z", .6, .1), r2=.19)
    for z in (.1, .3, .5):
        aro(1.42, -1.1, z, .19, .012, liso("4a4a52", .4, 1))
    nube3d(-9, 60, 25, 3.4, 4)
    nube3d(10, 60, 32, 3.8, 6)
    sol((42, 0, -24), 4.6, "ffeccc", .012)
    area((0, -5.4, 4.5), (0, 0, 1.2), 130, 3, "fff0dc")
    camara(-5.5, 1.4, 1.8)


def cuarto():
    """cuarto con tiras de led, escritorio y guitarras"""
    piso_tablas(madera("3a2a30", "7a5a58", "y", .35, .3))
    par = revoque("3a3462", "4a4278", 2, .08)
    caja(0, .1, 2.8, 6, .2, 5.6, par, 0)
    for s in (-1, 1):
        caja(s * 2.4, -3, 2.8, .1, 6.4, 5.6, par, 0)
    caja(0, -3, 5.0, 6, 7, .1, revoque("3c3668", "4a4278", 2, .05), 0)
    led1, led2 = liso("ff40b0", .3, emite=9), liso("30b0ff", .3, emite=9)
    caja(0, -.02, 4.9, 4.7, .03, .04, led1, .005)
    for s, m in ((-1, led1), (1, led2)):
        caja(s * 2.33, -2.5, 4.9, .03, 5, .04, m, .005)
        caja(s * 2.33, -.02, 2.5, .03, .03, 4.9, m, .005)
    # ventana con ciudad
    caja(-1.15, -.0, 3.2, 1.5, .05, 1.7, liso("0a0e2a", .2), 0)
    rnd = random.Random(99)
    ve = [liso(c, .5, emite=e) for c, e in (("ffc060", 2.6), ("60b0ff", 2.2), ("ff80c0", 2.0))]
    for k in range(9):
        a, h = .15, rnd.uniform(.4, 1.1)
        x = -1.82 + k * .165
        caja(x, -.03, 2.36 + h / 2, a, .02, h, liso("1c2250", .8), 0)
        for i in range(2):
            for j in range(int(h / .11)):
                if rnd.random() < .55:
                    caja(x - .035 + i * .07, -.043, 2.42 + j * .11, .035, .006, .05, rnd.choice(ve), 0)
    bola(-.75, -.04, 3.78, .12, liso("fff0d0", .8, emite=2.4), (1, .1, 1))
    bl = liso("e8e4f4", .5)
    for x in (-1.9, -1.15, -.4):
        caja(x, -.06, 3.2, .06, .08, 1.76, bl, .01)
    for z in (2.34, 3.2, 4.06):
        caja(-1.15, -.06, z, 1.56, .08, .06, bl, .01)
    # cartel y guitarras en la pared
    g = [(x * 1.5 + .52, -.07, 3.3 + z * 1.5) for x, z in suaviza(espejo(VI))]
    pun = [(.2, 3.75), (.6, 3.3), (.42, 3.28), (.78, 2.7), (.34, 3.18), (.52, 3.2)]
    caño([(x + .02, -.07, z) for x, z in pun], .02, liso("ffd040", .3, emite=11), True)
    punto((.5, -.4, 3.25), 7, "ffc040", .2)
    guitarra((1.22, -.12, 3.05), "electrica", "f04a6a", 1.45, (0, .05, 0))
    guitarra((1.82, -.12, 3.15), "electrica", "38c0d0", 1.45, (0, -.05, 0))
    # escritorio con monitores y teclado
    mad = madera("6a4a3a", "b08868", "x", .4, .2)
    caja(-.35, -.45, .8, 2.5, .72, .06, mad, .012)
    for x in (-1.5, .8):
        caja(x, -.45, .39, .06, .66, .78, liso("20202c", .5), .01)
    neg = liso("12121a", .35)
    for x, r, c in ((-.85, .16, "2a50c0"), (.12, -.16, "8a30b0")):
        caja(x, -.34, 1.3, .9, .04, .56, neg, .015, (0, 0, r))
        caja(x + .02 * r, -.365, 1.3, .85, .012, .51, liso(c, .2, emite=.7), .004, (0, 0, r))
        cil(x, -.32, .94, .03, .24, neg)
        cil(x, -.32, .84, .14, .02, neg)
        for q in range(11):
            h = .06 + .3 * abs(math.sin(q * 1.4 + x * 5))
            caja(x - .36 * math.cos(r) + q * .072 * math.cos(r), -.378 + (q - 5) * .072 * math.sin(r), 1.12 + h / 2, .04, .006, h, liso(("40f0ff", "ff60c0")[x > 0], .3, emite=2.4), .002, (0, 0, r))
    tec = [caja(0, 0, 0, .8, .2, .04, neg, .01)]
    for i in range(15):
        tec.append(caja(-.36 + i * .0515, 0, .028, .044, .14, .02, liso(("ff50b0", "f8f4ff", "50c0ff")[i % 3], .4, emite=.35), .005))
    grupo(tec, (-.4, -.68, .855))
    caja(.55, -.6, .88, .2, .14, .1, liso("2a2a36", .4), .02)
    cil(-1.42, -.55, .9, .05, .13, liso("ff6a4a", .4))
    cil(.72, -.35, 1.0, .11, .3, liso("a060ff", .2, emite=1.6), r2=.05)
    # silla
    si = liso("f04a7a", .5, tela=.3)
    s_ = [caja(0, 0, .5, .54, .52, .1, si, .045), caja(0, .26, .95, .5, .1, .78, si, .045, (math.radians(-8), 0, 0)), cil(0, 0, .3, .03, .36, neg)]
    for k in range(5):
        a = k * 1.257
        s_.append(caño([(0, 0, .12), (.28 * math.cos(a), .28 * math.sin(a), .06)], .022, neg))
        s_.append(bola(.28 * math.cos(a), .28 * math.sin(a), .035, .035, neg))
    grupo(s_, (.95, -1.15, 0), 1, (0, 0, math.radians(200)))
    # ampli, guitarra parada, planta, alfombra, pósteres
    ampli(1.62, -.35, 0, .8, .74, "1c1c26", "7a6a9a")
    guitarra((-1.42, -1.05, .5), "electrica", "ffb030", 1.42, (math.radians(-10), 0, math.radians(26)))
    maceta(1.62, -.35, .75, .62, "f8f0ff", 4)
    for i, (c, r) in enumerate((("ff6ab0", 1.12), ("3a3470", 1.02), ("40c0e0", .62), ("3a3470", .54))):
        cil(0, -2.35, .006 + i * .003, r, .01, tela(c, None, 130), n=96)
    for x, z, c, d in ((1.5, 1.95, "f0b030", "e0483c"), (.62, 2.05, "40b0c0", "f4ead4")):
        caja(x, -.03, z, .5, .02, .66, liso(c, .6), .004)
        cil(x, -.045, z + .06, .16, .006, liso(d, .6), (math.pi / 2, 0, 0), 0)
        caja(x, -.045, z - .22, .34, .006, .05, liso(d, .6), 0)
    area((-2.1, -3.2, 4.6), (.4, -.8, .4), 130, 1.6, "ff50b8")
    area((2.1, -3.2, 4.6), (-.4, -.8, .4), 130, 1.6, "40a8ff")
    area((0, -5.3, 4.2), (0, 0, 1.6), 170, 3, "e8dcff")
    punto((-.35, -.7, 1.7), 10, "90a0ff", .3)
    cielo("5040a0", .3)
    camara()


def puerto():
    """puerto con casas de chapa de colores y botes"""
    cielo_degrade([(0, "ffd8a8"), (.2, "f8b08a"), (.5, "8a9ad8"), (1, "3a5ab0")], 1.0)
    agua(-60, 60, 1.0, 90, -.42, "1f6a86", .4, 1.5)
    # muelle
    mt = madera("5a4030", "a88460", "y", .7, 0)
    for k in range(-15, 16):
        caja(k * .2, -2.7, -.02, .188, 7.2, .05, mt, .008)
    pil = madera("3a281c", "7a5a40", "z", .9, 0)
    cu = liso("e0c890", .9)
    for s in (-1, 1):
        for y in (.75, -.9, -2.6):
            x = s * (1.62 if y > 0 else 1.5 + .0 * y)
            if y < -1:
                continue
            cil(x, y, .2, .11, 1.3, pil, bisel=.02)
            for z in (.55, .6, .65):
                aro(x, y, z, .118, .022, cu)
    caño([(-1.62 + 3.24 * k / 24, .75, .62 - .28 * math.sin(math.pi * k / 24)) for k in range(25)], .024, cu)
    # casas de colores del otro lado
    rnd = random.Random(100)
    cols = ["e84a3a", "f8c030", "2a8ac0", "38a868", "f07ab0", "f08030", "7a5ac0", "f4e4c0"]
    bl = liso("fff8e8", .6)
    x, k = -15, 0
    caja(0, 20, -.35, 60, 6, .6, revoque("7a6a5a", "9a8a78", 3, .4), .05)
    while x < 15:
        a, h = rnd.uniform(1.9, 2.7), rnd.uniform(2.6, 5.2)
        c = cols[k % 8]
        m = liso(c, .5, barniz=.1)
        for q in range(int(a / .13)):
            cil(x + .065 + q * .13, 18.6, h / 2, .07, h, m, n=10, bisel=0)
        caja(x + a / 2, 19.6, h / 2, a, 2, h, m, 0)
        caja(x + a / 2, 18.5, h + .06, a + .1, .4, .14, bl, .02)
        for j in range(int(h / 1.35)):
            for i in (.27, .73):
                caja(x + a * i, 18.5, .9 + j * 1.3, .56, .1, .78, bl, .01)
                caja(x + a * i, 18.44, .9 + j * 1.3, .42, .06, .64, liso("ffd890", .3, emite=.9) if rnd.random() < .6 else liso("2a4a6a", .15), .005)
                caja(x + a * i, 18.38, .5 + j * 1.3, .6, .16, .05, liso(cols[(k + 3) % 8], .5), .01)
        x += a + .05
        k += 1
    for x, z, r in ((-9, 4, 9), (9, 5, 11), (0, 2, 8)):
        bola(x, 62, z - 6, r, liso("5a6aa0", 1), (2, .4, 1))

    def bote(x, y, s, c1, c2, ang, mastil=True):
        n, m = 24, 8
        v, f = [], []
        for j in range(m + 1):
            t = j / m
            for i in range(n + 1):
                u = i / n * 2 - 1
                an = (1 - abs(u) ** 2.4) * .42
                v.append((u * 1.3 * (1 + .1 * t), an * (math.sin(t * math.pi / 2) ** .7), -.35 + t * (.55 + .28 * abs(u) ** 2.5)))
        for j in range(m):
            for i in range(n):
                f.append((j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i))
        pz = []
        for sg in (-1, 1):
            me = bpy.data.meshes.new("bo")
            me.from_pydata([(a, b * sg, c) for a, b, c in v], [], f)
            o = bpy.data.objects.new("bo", me)
            C.collection.objects.link(o)
            pz.append(pone(o, liso(c1, .3, barniz=.6), 0, True))
            pz.append(caño([(p[0], p[1] * sg, p[2]) for p in v[-n - 1:]], .028, liso(c2, .4, barniz=.4)))
        ma = madera("7a5030", "c89a68", "x", .5, .1)
        pz.append(caja(0, 0, .02, 1.9, .55, .04, ma, .01))
        for q in (-.5, .1, .6):
            pz.append(caja(q, 0, .16, .16, .72, .035, ma, .008))
        if mastil:
            pz.append(cil(.1, 0, 1.15, .028, 2.2, ma, n=20))
            me = bpy.data.meshes.new("ve")
            vv, ff = [], []
            for j in range(13):
                for i in range(13):
                    a, b = i / 12, j / 12
                    vv.append((.16 + a * (1 - b) * 1.05, -.16 * math.sin(math.pi * a) * math.sin(math.pi * min(1, b + .15)), .42 + b * 1.7))
            for j in range(12):
                for i in range(12):
                    ff.append((j * 13 + i, j * 13 + i + 1, (j + 1) * 13 + i + 1, (j + 1) * 13 + i))
            me.from_pydata(vv, [], ff)
            o = bpy.data.objects.new("ve", me)
            C.collection.objects.link(o)
            pz.append(pone(o, tela("f8ecd0", "f0dcb0", 60), 0, True))
        grupo(pz, (x, y, -.3), s, (math.radians(2), math.radians(1.5), ang))
    bote(-1.75, 3.0, 1.25, "e0483c", "f8f0e0", .25)
    bote(1.9, 4.4, 1.3, "2a80b8", "f8c838", -.3)
    bote(-.4, 8.5, 1.3, "f0b030", "2a5a8a", .1)
    bote(4.6, 9.5, 1.4, "38a070", "f8f0e0", -.2)
    bote(-5, 10.5, 1.4, "f4ead4", "e0483c", .3)
    # gaviotas, sogas, cajones, farol y guitarra
    gav = liso("ffffff", .7, emite=.15)
    for x, y, z in ((-1.2, 9, 6.2), (.6, 12, 7.4), (2.0, 10, 5.6), (-3, 14, 8.6)):
        caño([(x - .5, y, z + .16), (x - .24, y, z + .24), (x, y, z), (x + .24, y, z + .24), (x + .5, y, z + .16)], .03, gav)
    caj = madera("7a5434", "c89a68", "x", .7, 0)
    for x, y, z, s in ((1.42, -.75, .22, .44), (1.55, -.7, .62, .34)):
        for q in range(4):
            caja(x, y, z - s / 2 + (q + .5) * s / 4, s, s, s / 4 - .015, caj, .008)
    guitarra((-1.02, -.95, .52), "acustica", "e0a058", 1.5, (math.radians(-10), 0, math.radians(14)))
    for k in range(5):
        aro(1.3, -1.6, .02 + k * .035, .2 - .008 * k, .02, cu)
    cil(-1.62, .75, .92, .06, .14, liso("ffd080", .3, emite=6))
    cil(-1.62, .75, 1.03, .09, .08, liso("2a2a30", .4, .5), r2=.02)
    punto((-1.62, .6, .95), 12, "ffc070", .06)
    for x, z, s in ((-13, 20, 3.2), (12, 25, 3.8), (-2, 31, 3)):
        nube3d(x, 70, z, s, int(x + 30), "ffd0b8")
    sol((58, 0, 42), 4.0, "ffd8a8", .02)
    area((0, -5.4, 4.5), (0, 0, 1), 190, 3, "ffe4cc")
    camara(-5.5, 1.4, 1.75)


def nieve():
    """cabaña en la nieve, de noche, con las ventanas prendidas"""
    cielo_degrade([(0, "7a9ad8"), (.2, "4a6ab8"), (.55, "24387a"), (1, "101a4a")], .8)
    estrellas(260, 101)
    monte = por_altura([(0, "5a74b0"), (.4, "8aa4d8"), (.7, "d0e0ff"), (1, "ffffff")], 0, 18, .2, .4)

    def alt(x, y):
        h = 0
        for px, py, a, w in ((-10, 48, 16, 11), (8, 52, 19, 13), (24, 48, 13, 11)):
            h = max(h, a * max(0, 1 - math.hypot(x - px, (y - py) * .9) / (w * 1.5)) ** 1.1)
        return h + 1.6 * ruido(x * .17, y * .17, 4, 7) * min(1, h / 3 + .1) - .3
    terreno(alt, -48, 48, 30, 72, 220, monte)
    nv, nt, b = nuevo("nieve")
    b.inputs["Base Color"].default_value, b.inputs["Roughness"].default_value = rgb("eef4ff"), .55
    b.inputs["Subsurface Weight"].default_value = .25
    f = textura(nt, "ShaderNodeTexNoise", 30, Detail=6)
    relieve(nt, b, f.outputs["Fac"], .15, .02)
    suelo = lambda x, y: .22 * ruido(x * .3, y * .3, 8, 3) * min(1, abs(x) / 1.5 + .2) + .05 * abs(x)
    terreno(suelo, -20, 20, -7, 34, 220, nv)
    ver = liso("1e4434", .85)
    for k, (x, y, h) in enumerate(((-2.7, 1.4, 4.6), (3.0, 2.0, 5.4), (-4.4, 5, 6.5), (5.2, 6, 7), (-6.6, 9, 8), (7.4, 11, 8.6), (-3.2, 13, 7), (3.6, 15, 7.4), (-10, 15, 9), (11, 17, 9), (0, 20, 7))):
        pino(x, y, h, ver, k + 4, nv, suelo(x, y))
    # cabaña
    tr = madera("4a2a18", "9a6238", "x", .7, .05)
    try_ = madera("4a2a18", "9a6238", "y", .7, .05)
    cx, cy = .25, 3.9
    for k in range(9):
        z = .16 + k * .26
        for dy in (-1.3, 1.3):
            cil(cx, cy + dy, z, .135, 4.0, tr, (0, math.pi / 2, 0), .02, n=24)
        for dx in (-1.85, 1.85):
            cil(cx + dx, cy, z, .135, 3.0, try_, (math.pi / 2, 0, 0), .02, n=24)
    luz = liso("ffc060", .3, emite=2.6)
    mar = madera("5a3018", "b07040", "z", .5, .2)
    for x in (-1.15, 1.15):
        caja(cx + x, cy - 1.42, 1.45, .92, .08, .92, mar, .02)
        caja(cx + x, cy - 1.47, 1.45, .74, .04, .74, luz, .005)
        caja(cx + x, cy - 1.5, 1.45, .05, .04, .74, mar, .005)
        caja(cx + x, cy - 1.5, 1.45, .74, .04, .05, mar, .005)
        caja(cx + x, cy - 1.52, .95, 1.06, .2, .1, nv, .04)
        punto((cx + x, cy - 1.9, 1.4), 34, "ffb050", .2)
    caja(cx, cy - 1.42, 1.02, .9, .1, 1.9, liso("a8342a", .4, barniz=.3), .02)
    caja(cx, cy - 1.48, 1.45, .4, .04, .4, luz, .01)
    aro(cx, cy - 1.52, 1.45, .3, .06, hojas_mat("2f7a3a"), (math.pi / 2, 0, 0))
    bola(cx + .33, cy - 1.5, 1.0, .035, liso("e0b040", .2, 1))
    for s in (-1, 1):
        caja(cx + s * 1.15, cy, 3.02, 2.75, 3.3, .1, tr, .01, (0, s * math.radians(35), 0))
        caja(cx + s * 1.15, cy, 3.16, 2.8, 3.4, .2, nv, .08, (0, s * math.radians(35), 0))
    for k in range(6):
        w = 3.5 - k * .6
        cil(cx, cy - 1.3, 2.5 + k * .24, .125, w, tr, (0, math.pi / 2, 0), .02, n=24)
    cil(cx, cy - 1.44, 2.95, .26, .04, luz, (math.pi / 2, 0, 0))
    aro(cx, cy - 1.45, 2.95, .28, .035, mar, (math.pi / 2, 0, 0))
    caja(cx + 1.2, cy + .5, 3.7, .5, .5, 1.5, revoque("6a5a54", "8a7a70", 5, .8), .03)
    caja(cx + 1.2, cy + .5, 4.5, .6, .6, .14, nv, .05)
    for k in range(9):
        bola(cx + 1.2 + .12 * k + .1 * math.sin(k), cy + .5, 4.8 + k * .3, .14 + .045 * k, liso("d0d8f0", 1, emite=.05))
    bombitas((cx - 2.0, cy - 1.75, 2.2), (cx, cy - 1.75, 3.7), .12, 9, "ffcf80", 26)
    bombitas((cx, cy - 1.75, 3.7), (cx + 2.0, cy - 1.75, 2.2), .12, 9, "ffcf80", 26)
    # muñeco de nieve
    mx, my = 1.42, .35
    for z, r in ((.33, .38), (.85, .28), (1.24, .2)):
        bola(mx, my, z, r, nv)
    car = liso("16161c", .5)
    for a in (-.07, .07):
        bola(mx + a, my - .185, 1.29, .024, car)
    cil(mx, my - .26, 1.22, .035, .2, liso("ff7a20", .6), (math.pi / 2, 0, 0), r2=.004)
    for z in (.78, .9, 1.0):
        bola(mx, my - .27, z, .022, car)
    aro(mx, my, 1.06, .19, .05, tela("d03a34", None, 90))
    caja(mx + .13, my - .22, .9, .1, .05, .32, tela("d03a34", None, 90), .02)
    cil(mx, my, 1.42, .27, .03, car)
    cil(mx, my, 1.56, .17, .28, car)
    for s in (-1, 1):
        caño([(mx + s * .24, my, .92), (mx + s * .5, my - .05, 1.08), (mx + s * .62, my - .05, 1.22)], .016, liso("4a2e1c", .9))
    guitarra((-1.3, -.2, .56), "acustica", "d89a50", 1.5, (math.radians(-14), 0, math.radians(16)))
    cil(-1.42, .12, .3, .2, .5, madera("4a2a18", "9a6238", "z", .8, 0), bisel=.03)
    bola(-1.42, .12, .55, .21, nv, (1, 1, .3))
    # copos
    rnd = random.Random(101)
    cop = liso("ffffff", .8, emite=.9)
    for _ in range(330):
        y = rnd.uniform(-3.4, 9)
        w = (5.5 + y) * .42
        bola(rnd.uniform(-w, w), y, rnd.uniform(.1, 6.5), rnd.uniform(.008, .02), cop)
    sol((52, 0, -40), 1.1, "a8c0ff", .05)
    area((0, -5.4, 4.5), (0, 0, 1), 130, 3.5, "c8d8ff")
    camara(-5.5, 1.4, 1.8)


def hojas_mat(h):
    return tela(h, "56a85a", 60)


def cafe():
    """café de esquina: ladrillo, pizarrón, barra y lámparas"""
    m, nt, b = nuevo("damero")
    t = textura(nt, "ShaderNodeTexChecker", 2.4, (1, 1, .01))
    t.inputs["Color1"].default_value, t.inputs["Color2"].default_value = rgb("f0e6d4"), rgb("2f4a48")
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value, b.inputs["Coat Weight"].default_value = .2, .5
    caja(0, -3, -.08, 6, 7, .16, m, 0)
    ladrillos(-2.6, 2.6, 0, 0, 5.4, [("b8644a", "cc7c5c"), ("a05038", "bc6a4c"), ("c87a5a", "d8906c")], "d8c8b4")
    for s in (-1, 1):
        caja(s * 2.45, -3, 2.7, .1, 6.4, 5.4, revoque("e8d8bc", "f4e8d0", 3, .1), 0)
    caja(0, -3, 5.12, 5, 7, .06, revoque("e8dcc8", "f4ecdc"), 0)
    mad, madz = madera("4a2a16", "94603a", "x", .4, .4), madera("4a2a16", "94603a", "z", .4, .4)
    # barra
    caja(0, -.62, .52, 3.3, .5, 1.04, madera("2a4a46", "3a625c", "z", .5, .3), .015)
    for k in range(7):
        caja(-1.44 + k * .48, -.88, .54, .4, .03, .78, madera("35584f", "467068", "z", .5, .3), .015)
    caja(0, -.66, 1.08, 3.5, .7, .08, mad, .02)
    # máquina de café
    cro, neg, rojo = liso("d8d8e0", .16, 1), liso("18181e", .4), liso("c02c28", .2, barniz=1)
    caja(-.85, -.55, 1.42, .86, .42, .34, rojo, .05)
    caja(-.85, -.55, 1.16, .86, .42, .1, cro, .02)
    caja(-.85, -.55, 1.64, .8, .4, .05, cro, .015)
    for x in (-1.05, -.65):
        cil(x, -.8, 1.32, .045, .07, cro)
        caño([(x, -.8, 1.3), (x, -1.0, 1.28)], .018, neg)
        cil(x, -.8, 1.24, .05, .08, liso("faf6ec", .3, barniz=.5), r2=.062)
    for k in range(4):
        cil(-1.1 + k * .17, -.55, 1.71, .055, .08, liso("faf6ec", .3, barniz=.5), r2=.065)
    cil(-.85, -.775, 1.47, .06, .02, liso("f8f4e4", .3), (math.pi / 2, 0, 0))
    # vitrina con medialunas
    caja(.75, -.6, 1.32, .95, .4, .4, liso("e8f4f8", .03, vidrio=1), .01)
    caja(.75, -.6, 1.14, .97, .42, .04, mad, .008)
    caja(.75, -.6, 1.53, .97, .42, .03, cro, .008)
    mas = liso("d88a34", .45, barniz=.4)
    for k in range(5):
        x = .4 + k * .175
        aro(x, -.62, 1.2, .05, .026, mas, (0, 0, k))
        cil(x, -.55, 1.42, .06, .05, liso(("f8d0d8", "7a4424", "f8e8c0")[k % 3], .5))
        bola(x, -.55, 1.46, .025, liso("d83a3a", .3))
    caja(.75, -.6, 1.36, .9, .36, .01, cro, 0)
    # pizarrón con taza y notas
    caja(0, -.03, 3.35, 2.1, .06, 1.35, madz, .02)
    caja(0, -.07, 3.35, 1.96, .02, 1.21, revoque("22302c", "2e3e3a", 4, .1), .004)
    tz = liso("f4f0e4", .9)
    caño([(-.72, -.085, 3.55), (-.68, -.085, 3.2), (-.58, -.085, 3.1), (-.34, -.085, 3.1), (-.24, -.085, 3.2), (-.2, -.085, 3.55)], .014, tz, True)
    aro(-.17, -.085, 3.36, .1, .013, tz, (math.pi / 2, 0, 0))
    for k in range(3):
        caño([(-.6 + k * .14 + .03 * math.sin(q), -.085, 3.62 + q * .035) for q in range(8)], .01, liso("f0b860", .9))
    for x, z in ((.2, 3.2), (.62, 3.35)):
        cil(x, -.085, z, .07, .008, tz, (math.pi / 2, 0, 0), 0)
        caja(x + .06, -.085, z + .22, .02, .008, .44, tz, 0)
    caja(.47, -.085, 3.68, .44, .008, .05, tz, 0, (0, -.35, 0))
    # estantes con tazas y frascos
    for s in (-1, 1):
        for z in (2.35, 3.05):
            caja(s * 1.72, -.17, z, 1.0, .3, .05, mad, .01)
            for k in range(5):
                x = s * 1.72 - .38 + k * .19
                if (k + int(z)) % 2:
                    cil(x, -.17, z + .13, .065, .2, liso(("7a4424", "d8a850", "4a2a18")[k % 3], .5))
                    cil(x, -.17, z + .25, .06, .04, cro)
                else:
                    cil(x, -.17, z + .085, .05, .11, liso(("e0483c", "f0b838", "38989c")[k % 3], .3, barniz=.5), r2=.06)
    guitarra((-1.72, -.16, 4.15), "acustica", "d89a50", 1.05, (0, .06, 0))
    guitarra((1.72, -.16, 4.15), "electrica", "e0483c", 1.05, (0, -.06, 0))
    # mesas y sillas
    for s in (-1, 1):
        x = s * 1.35
        cil(x, -1.75, .74, .33, .045, mad, n=80)
        cil(x, -1.75, .38, .035, .7, neg)
        cil(x, -1.75, .02, .2, .035, neg)
        cil(x - .08, -1.85, .805, .045, .075, liso("faf6ec", .3, barniz=.5), r2=.055)
        cil(x - .08, -1.85, .768, .085, .01, liso("faf6ec", .3, barniz=.5))
        cil(x - .08, -1.85, .838, .046, .006, liso("4a2412", .2))
        cil(x + .12, -1.65, .82, .035, .12, liso("e8f4f0", .05, vidrio=.9))
        for k in range(3):
            caño([(x + .12, -1.65, .84), (x + .12 + .05 * math.cos(k * 2), -1.65 + .05 * math.sin(k * 2), 1.0)], .004, liso("3a7a3a", .6))
            bola(x + .12 + .05 * math.cos(k * 2), -1.65 + .05 * math.sin(k * 2), 1.02, .028, liso(("f0b030", "f05a6a", "f8f0e0")[k], .5))
    for s in (-1, 0, 1):
        lampara(s * 1.25, -.95, 3.75 + .25 * (s == 0), 5.1, 62, ("2f5a54", "c02c28", "2f5a54")[s + 1], "ffd8a0")
    for s in (-1, 1):
        maceta(s * 2.05, -.75, 0, 1.1, "e8dcc8", 30 + s)
    area((0, -5.3, 4.2), (0, 0, 1.6), 190, 3, "ffecd4")
    cielo("ffecd8", .35)
    camara()


def estadio():
    """recital en un estadio, visto desde el escenario"""
    cielo_degrade([(0, "3a2a6a"), (.3, "1a1a4a"), (1, "080a1e")], .7)
    estrellas(120, 103, 120, 40, 120, 70)
    neg, met, cro = liso("0c0c10", .4), liso("3a3a44", .35, .9), liso("c8c8d0", .2, 1)
    caja(0, -2.4, -.06, 9, 6.4, .12, liso("15151c", .22, barniz=.5), .02)
    for k in range(9):
        caja(-4 + k, -2.4, .003, .012, 6.4, .006, liso("2a2a34", .4), 0)
    # tribunas en herradura con puntos de luz
    rnd = random.Random(103)
    pie = liso("20203a", .9)
    gente = [liso(c, .9) for c in ("4a3a80", "5a3a86", "3a4a88", "6a3a80")]
    cel = [liso(c, .5, emite=e) for c, e in (("e8f0ff", 9), ("ffd8a0", 8), ("80c0ff", 8), ("ff90d0", 7))]
    for f in range(20):
        r, z = 30 + f * 1.15, .6 + f * .82 + (1.6 if f > 9 else 0)
        for k in range(-31, 32):
            a = k * .031
            x, y = r * math.sin(a) * 1.05, r * math.cos(a) + 2
            if abs(k) % 2 == 0:
                caja(x, y, z - .6, 2.2, 1.0, .9, pie, 0, (0, 0, -a))
            for q in range(2):
                bola(x + rnd.uniform(-.7, .7), y - .3, z + rnd.uniform(-.05, .2), .3, rnd.choice(gente))
            if rnd.random() < .42:
                bola(x + rnd.uniform(-.7, .7), y - .7, z + rnd.uniform(.1, .5), rnd.uniform(.05, .11), rnd.choice(cel))
    # público del campo, cabezas y brazos
    pers = [liso(c, .7) for c in ("2c2050", "46306e", "24305e", "583072")]
    for _ in range(620):
        y = 2.2 + 25 * rnd.random() ** 1.5
        x = rnd.uniform(-1, 1) * (5 + y * .75)
        z = -.55 + rnd.uniform(-.1, .14)
        m = rnd.choice(pers)
        bola(x, y, z, .14, m, (1, 1, 1.2))
        bola(x, y + .02, z - .42, .27, m, (1, .6, 1.1))
        if rnd.random() < .55:
            for s in ((-1, 1) if rnd.random() < .4 else (rnd.choice([-1, 1]),)):
                h = rnd.uniform(.38, .6)
                caño([(x + s * .2, y, z - .22), (x + s * .27, y - .04, z + .12), (x + s * rnd.uniform(.1, .32), y - .06, z + h)], .042, m)
                if rnd.random() < .3:
                    bola(x + s * .22, y - .1, z + h + .05, .045, cel[rnd.randrange(4)])
    # torres de luces y estructura
    for s in (-1, 1):
        for d in (-.16, .16):
            for e in (-.16, .16):
                cil(s * 2.0 + d, .1 + e, 2.6, .024, 5.3, cro, n=14)
        for k in range(15):
            caño([(s * 2.0 - .16, -.06, .1 + k * .35), (s * 2.0 + .16, -.06, .28 + k * .35), (s * 2.0 - .16, -.06, .45 + k * .35)], .012, cro)
        for k in range(3):
            ampli(s * 1.62, .15, k * .0 + .0 if k == 0 else 99, .01, .01) if False else None
    for d in (-.14, .14):
        for e in (-.14, .14):
            cil(0, .1 + d, 4.72 + e, .024, 5, cro, (0, math.pi / 2, 0), n=14)
    for k in range(14):
        caño([(-2.1 + k * .3, -.04, 4.58), (-1.95 + k * .3, -.04, 4.86), (-1.8 + k * .3, -.04, 4.58)], .012, cro)
    luces = ["ff3a8a", "ffb040", "40b0ff", "ffffff", "40b0ff", "ffb040", "ff3a8a"]
    for k, c in enumerate(luces):
        x = -1.65 + k * .55
        cil(x, -.02, 4.36, .1, .26, neg, (math.radians(-24), 0, 0), r2=.075)
        cil(x, -.09, 4.22, .085, .015, liso(c, .3, emite=16), (math.radians(-24), 0, 0))
        foco((x, .1, 4.3), (x * 2.6, 13, -1), 60000, 12, c, .3, .04)
        foco((x, -.1, 4.3), (x * .7, -2.4, 0), 700, 26, c, .5, .04)
    for x, y, z, c in ((-16, 34, 21, "ffffff"), (16, 34, 21, "ffffff")):
        caja(x, y, z, 4, .3, 2, neg, .05)
        for i in range(6):
            for j in range(3):
                bola(x - 1.6 + i * .64, y - .2, z - .6 + j * .6, .22, liso("fff4e0", .3, emite=22))
        foco((x, y, z), (0, 8, 0), 90000, 34, "ffe4d0", .8, .3)
    # equipo en el escenario
    cil(0, -.95, .02, .17, .035, neg)
    cil(0, -.95, .75, .013, 1.5, cro)
    cil(0, -1.0, 1.55, .02, .18, neg, (math.radians(24), 0, 0), r2=.032)
    bola(0, -1.05, 1.66, .052, liso("a0a0aa", .35, 1))
    for x, r in ((-1.0, .3), (1.0, -.3)):
        caja(x, -.75, .2, .72, .46, .36, neg, .04, (math.radians(-24), 0, r))
        caja(x - .05 * r, -.98, .24, .62, .02, .26, liso("30303c", .6, .4), .01, (math.radians(-34), 0, r))
    ampli(-1.55, -.3, 0, .74, .78, "18181e", "5a5468", math.radians(16))
    ampli(1.55, -.3, 0, .74, .78, "18181e", "5a5468", math.radians(-16))
    guitarra((-1.38, -1.05, .52), "electrica", "ff4a3a", 1.42, (math.radians(-10), 0, math.radians(22)))
    guitarra((1.38, -1.05, .52), "electrica", "f8f0e0", 1.42, (math.radians(-10), 0, math.radians(-22)))
    # papelitos
    pap = [liso(c, .5, emite=.5) for c in ("ff4a7a", "ffd040", "40c8ff", "80f090", "ffffff")]
    for _ in range(170):
        y = rnd.uniform(-2.6, 8)
        w = (5.5 + y) * .4
        o = caja(rnd.uniform(-w, w), y, rnd.uniform(.4, 5.4), .045, .003, .07, rnd.choice(pap), 0, (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 3)))
    area((0, -5.4, 3.8), (0, 0, .8), 130, 3, "ffd8e8")
    # luz de color sobre las tribunas y el campo
    area((0, 9, 12), (0, 34, 6), 16000, 14, "7a50ff")
    area((-12, 6, 10), (-24, 26, 6), 9000, 9, "ff4aa0")
    area((12, 6, 10), (24, 26, 6), 9000, 9, "3a90ff")
    area((0, 3, 5), (0, 9, -1), 420, 5, "c080ff")
    niebla(.014, "ffffff", ((0, 7, 4), (30, 26, 10)))
    camara(-5.5, 1.5, 1.75)


def cine():
    """sala de cine clásica con butacas y pantalla encendida"""
    rojo, rojo2 = tela("8a0e1e", "b01c30", 60), tela("6a0a18", "8a1424", 60)
    caja(0, -3, -.05, 7, 9, .1, tela("3a0c18", "541424", 40), 0)
    oro = liso("e0a838", .22, 1)
    # pantalla
    m, nt, b = nuevo("pantalla")
    tc, sx = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sx.inputs[0])
    r = rampa(nt, sx.outputs["Z"], [(0, "ff9a50"), (.5, "ffd8a0"), (1, "50b0e0")])
    nt.links.new(r.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = .8
    b.inputs["Base Color"].default_value = rgb("000000")
    caja(0, .1, 3.0, 3.3, .04, 1.9, m, 0)
    sil = liso("1a1230", .9)
    caja(0, .06, 2.2, 3.3, .02, .32, sil, 0)
    for x, h, a in ((-1.25, .55, .5), (-.8, .34, .4), (.9, .42, .5), (1.32, .62, .5)):
        cil(x, .065, 2.34 + h / 2, a / 2, h, sil, r2=.01, n=3)
    bola(.42, .07, 3.35, .24, liso("fff4d0", .8, emite=1.8), (1, .05, 1))
    o = silueta(espejo(AC), .01, sil, .001)
    o.location, o.scale, o.rotation_euler = (-.12, .055, 2.62), (1.15,) * 3, (math.pi / 2, .35, 0)
    caja(.03, .055, 3.02, .055, .012, .5, sil, 0, (0, .35, 0))
    caja(0, .02, 1.98, 3.6, .1, .12, oro, .02)
    caja(0, .02, 4.02, 3.6, .1, .12, oro, .02)
    for s in (-1, 1):
        caja(s * 1.72, .02, 3.0, .12, .1, 2.1, oro, .02)
        for k in range(8):
            cil(s * (1.86 + k * .1), -.06 + .05 * math.sin(k * 2.2), 2.7, .075, 5.4, rojo, n=20)
        caja(s * 2.55, -3, 2.7, .1, 7, 5.4, revoque("4a1a2a", "5a2234", 3, .1), 0)
        for y in (-.9, -2.5, -4.1):
            caja(s * 2.45, y, 2.4, .12, .1, 4.8, oro, .02)
            caja(s * 2.4, y + .75, 2.75, .1, .16, .34, oro, .03)
            cil(s * 2.32, y + .75, 2.98, .09, .22, liso("ffd8a0", .4, emite=3), r2=.13)
            punto((s * 2.15, y + .75, 3.2), 20, "ffc080", .1)
    caja(0, -3, 5.25, 6, 7, .1, liso("2a0e1a", .8), 0)
    for k in range(5):
        cx = -2.1 + k * 1.05
        for j in range(24):
            u = -1 + j / 11.5
            h = .5 * (1 - u * u) + .24
            cil(cx + u * .525, -.22, 5.0 - h / 2, .032, h, rojo2, n=14, bisel=0)
            cil(cx + u * .525, -.22, 5.0 - h - .04, .014, .1, oro, n=8, bisel=0)
    caja(0, -.2, .75, 5.2, .3, 1.5, madera("3a1c10", "7a4426", "z", .4, .3), .02)
    caja(0, -.34, 1.5, 5.2, .1, .06, oro, .015)
    # butacas de espaldas, en dos bloques con pasillo
    hie = liso("1a1a20", .4, .5)

    def butaca(x, y, z):
        pz = [caja(0, 0, .74, .5, .13, .66, rojo, .075, (math.radians(-8), 0, 0)), caja(0, .24, .47, .46, .44, .12, rojo2, .05),
              caja(0, -.07, .74, .5, .03, .6, madera("3a1c10", "7a4426", "z", .3, .5), .03, (math.radians(-8), 0, 0))]
        for s in (-1, 1):
            pz.append(caja(s * .28, .16, .4, .055, .44, .76, hie, .02))
            pz.append(caja(s * .28, .16, .8, .075, .42, .05, madera("3a1c10", "9a5a30", "y", .3, .5), .02))
        grupo(pz, (x, y, z))
    for f in range(4):
        y, z = -.95 - f * .72, 0
        for s in (-1, 1):
            for k in range(3):
                butaca(s * (.98 + k * .58), y, z)
    for f in range(5):
        for s in (-1, 1):
            caja(s * .62, -.8 - f * .7, .03, .04, .2, .04, liso("ffb050", .3, emite=6), .01)
    # pochoclo sobre el apoyabrazos y guitarra
    cu = [caja(0, 0, .16, .2, .2, .32, liso("f8f0e4", .6), .012)]
    for k in (-1, 0, 1):
        cu.append(caja(k * .066, -.102, .16, .033, .004, .31, liso("d8283a", .5), 0))
        cu.append(caja(k * .066, .102, .16, .033, .004, .31, liso("d8283a", .5), 0))
    rnd = random.Random(104)
    poc = liso("fff0b8", .8)
    for _ in range(70):
        cu.append(bola(rnd.uniform(-.09, .09), rnd.uniform(-.09, .09), .33 + rnd.uniform(0, .09), rnd.uniform(.016, .03), poc))
    grupo(cu, (-1.02, -1.7, .84), 1.15, (0, 0, .3))
    guitarra((1.12, -2.0, .82), "acustica", "d89a50", 1.2, (math.radians(-6), 0, math.radians(-12)))
    # haz del proyector
    foco((0, -5.6, 4.7), (0, 0, 3.0), 900, 26, "ffe8c8", .3, .03)
    area((0, -.3, 3.0), (0, -4, .6), 90, 3, "ffd0a0", 1.8)
    area((0, -5.4, 4.4), (0, -1.4, .8), 150, 3, "ffd8c8")
    niebla(.012, "ffffff", ((0, -2.4, 2.7), (5, 6, 5)))
    cielo("402030", .3)
    camara(-5.5, 1.62, 1.72)


def faro():
    """faro sobre el acantilado, al anochecer"""
    cielo_degrade([(0, "ff9a70"), (.12, "e0688a"), (.35, "6a4a9a"), (.7, "26306e"), (1, "101844")], .8)
    estrellas(240, 105, 120, 26, 120, 70)
    agua(-140, 140, 4, 240, -3.6, "24508a", .6, .5)
    roc = por_altura([(0, "3a3444"), (.4, "5a5060"), (.72, "7a6a70"), (.86, "4a7a48"), (1, "6a9a54")], -4, .5, .3, 1.1)

    def alt(x, y):
        borde = 3.4 + 1.1 * math.sin(x * .7) + 1.0 * ruido(x * .5, 3, 2, 3) + 5.5 * smooth((x + .3) / 3.2)
        k = smooth((borde - y) / 1.3)
        return -4.2 + 4.2 * k + .5 * ruido(x * .7, y * .7, 5, 6) * (1 - k) * (1 if k < .98 else 0) + .1 * ruido(x * .4, y * .4, 4, 3) * k + .1 * max(0, x - 1) * k
    terreno(alt, -14, 14, -7, 16, 260, roc)
    for x, y, s in ((-6, 22, 2), (-9, 30, 3), (3, 34, 2.4), (12, 40, 4)):
        o = bola(x, y, -3.6, s, roc, (1, .8, .75))
    rnd = random.Random(105)
    p = [mata(200, .22, .24, liso(c, .8), k, .007, .5) for k, c in enumerate(("4a8a40", "6aa850", "3a7038"))]
    for _ in range(1100):
        x, y = rnd.uniform(-5.5, 6), rnd.uniform(-3.8, 8)
        z = alt(x, y)
        if z > -.15:
            copia(rnd.choice(p), (x, y, z - .02), rnd.uniform(.4, .95) * (.6 if abs(x) < .9 and y < 0 else 1), (0, 0, rnd.uniform(0, 6)))
    fl = [liso(c, .6) for c in ("ffffff", "ffd84a", "ff8ab0", "b080f0")]
    for _ in range(170):
        x, y = rnd.uniform(-4, 5), rnd.uniform(-2.8, 6)
        z = alt(x, y)
        if z > -.12 and not (abs(x) < .9 and y < 0):
            bola(x, y, z + rnd.uniform(.14, .24), rnd.uniform(.022, .036), rnd.choice(fl), (1, 1, .7))
    # faro
    fx, fy = 1.75, 4.6
    z0 = alt(fx, fy)
    bl, ro, neg = liso("f8f4ea", .45), liso("d02c2c", .4), liso("22222a", .4, .5)
    H, n = 5.6, 7
    for k in range(n):
        r1, r2 = .95 - .45 * k / n, .95 - .45 * (k + 1) / n
        cil(fx, fy, z0 + H * (k + .5) / n, r1, H / n, ro if k % 2 else bl, bisel=0, r2=r2, n=96)
    for z in (1.5, 3.1, 4.3):
        r = .95 - .45 * z / H
        caja(fx - .15, fy - r + .02, z0 + z, .2, .1, .36, liso("ffc868", .3, emite=4), .02)
    caja(fx - .25, fy - .93, z0 + .55, .46, .12, 1.0, madera("3a2010", "7a4a28", "z"), .03)
    top = z0 + H
    cil(fx, fy, top + .06, .74, .12, neg, n=96)
    for k in range(18):
        a = k * math.pi / 9
        cil(fx + .7 * math.cos(a), fy + .7 * math.sin(a), top + .3, .012, .4, neg, n=8, bisel=0)
    aro(fx, fy, top + .5, .7, .018, neg)
    cil(fx, fy, top + .5, .36, .8, liso("fff0c8", .05, vidrio=.9), n=64)
    bola(fx, fy, top + .5, .22, liso("ffe8a8", .3, emite=40))
    for k in range(8):
        a = k * math.pi / 4
        cil(fx + .37 * math.cos(a), fy + .37 * math.sin(a), top + .5, .018, .8, neg, n=8, bisel=0)
    cil(fx, fy, top + 1.08, .5, .4, ro, r2=.05, n=64)
    bola(fx, fy, top + 1.32, .07, neg)
    punto((fx, fy - .6, top + .5), 260, "ffe0a0", .2)
    # haces de luz (conos suaves)
    hz = bpy.data.materials.new("haz")
    hz.use_nodes = True
    nt = hz.node_tree
    nt.nodes.remove(nt.nodes["Principled BSDF"])
    v = nt.nodes.new("ShaderNodeEmission")
    v.inputs["Color"].default_value, v.inputs["Strength"].default_value = rgb("ffe8b0"), .055
    nt.links.new(v.outputs[0], nt.nodes["Material Output"].inputs["Volume"])
    for ang, l in ((math.pi - .12, 16), (.16, 14)):
        dx, dz = math.cos(ang), math.sin(ang)
        o = cil(fx + dx * l / 2, fy + .0, top + .5 + abs(dz) * l / 2, .16, l, hz, (0, math.atan2(dx, abs(dz)), 0), 0, 1.5)
    # casita, cerco y guitarra
    cb = revoque("f4e8d0", "fff8e8", 3, .1)
    hx, hy = 3.7, 5.6
    hz0 = alt(hx, hy)
    caja(hx, hy, hz0 + .7, 1.8, 1.4, 1.5, cb, .02)
    for s in (-1, 1):
        caja(hx, hy + s * .42, hz0 + 1.72, 2.1, 1.12, .09, revoque("9a3a2c", "b8543c", 6, .3), .01, (-s * .62, 0, 0))
    for x in (-.45, .45):
        caja(hx + x, hy - .72, hz0 + .85, .36, .05, .46, liso("ffc868", .3, emite=3), .01)
    mad = madera("d8d0c0", "f8f4ea", "z", .7, 0)
    for k in range(10):
        x = -2.4 + k * .3
        if x > -.75 and x < .9:
            continue
        z = alt(x, .9)
        caja(x, .9, z + .32, .1, .03, .72, mad, .012)
    for z in (.2, .5):
        caja(-1.72, .92, alt(-1.7, .9) + z, 1.7, .03, .07, madera("d8d0c0", "f8f4ea", "x", .7, 0), .008)
    guitarra((-1.32, -.55, .56), "acustica", "d89a50", 1.5, (math.radians(-14), 0, math.radians(18)))
    bola(-1.4, -.18, .16, .34, revoque("5a5060", "8a7a80", 5, .8), (1.2, .9, .9))
    bola(1.5, -.9, .1, .26, revoque("5a5060", "8a7a80", 5, .8), (1.3, .9, .8))
    for x, z, s in ((-22, 24, 4.4), (16, 34, 5), (-8, 42, 4)):
        nube3d(x, 110, z, s, int(x + 50), "e07a98")
    sol((74, 0, 150), 1.7, "ffa080", .04)
    area((0, -5.4, 4.5), (0, 0, .8), 210, 3.5, "ffd8c8")
    camara(-5.5, 1.45, 1.85)


def ruta():
    """ruta patagónica al atardecer con montañas y rastrojero"""
    cielo_degrade([(0, "ffd090"), (.2, "ff9a68"), (.5, "a878b8"), (1, "3a4a9a")], 1.0)

    def monte(x, y):
        h = 0
        for px, py, a, w in ((-26, 74, 15, 13), (-9, 80, 22, 13), (7, 76, 17, 11), (24, 80, 21, 15), (42, 76, 14, 13), (-44, 78, 17, 14)):
            h = max(h, a * max(0, 1 - math.hypot(x - px, (y - py) * .8) / (w * 1.4)) ** 1.15)
        return h + 2.0 * ruido(x * .13, y * .13, 9, 7) * min(1, h / 4 + .1) - .3
    terreno(monte, -75, 75, 54, 100, 260, por_altura([(0, "6a4a58"), (.35, "7a5464"), (.55, "8a6a78"), (.66, "f8e8f0"), (1, "ffffff")], 0, 21, .25, .3))
    tierra = revoque("a87840", "d0a060", 1.4, .6)
    terreno(lambda x, y: (.16 * ruido(x * .2, y * .2, 3, 4) + .02 * ruido(x * 3, y * 3)) * smooth((abs(x) - 1.7) / 1.4) + .03 * max(0, abs(x) - 1.9), -34, 34, -7, 58, 260, tierra)
    asf = revoque("34343c", "4a4a54", 26, .35, .7)
    caja(0, 24, .005, 3.3, 66, .03, asf, 0)
    am, bl = liso("f0b828", .6), liso("f0ece0", .7)
    for k in range(26):
        caja(0, -5.6 + k * 2.4, .024, .1, 1.2, .006, am, 0)
    for s in (-1, 1):
        caja(s * 1.5, 24, .024, .08, 66, .006, bl, 0)
    paja = [mata(150, .18, .42, liso(c, .9), k, .006, .5) for k, c in enumerate(("d8a848", "c08a38", "e8c470", "8a8a48"))]
    rnd = random.Random(106)
    for _ in range(900):
        y = -3.4 + 34 * rnd.random() ** 1.7
        x = rnd.choice([-1, 1]) * (1.85 + rnd.random() ** 1.4 * (3 + y * .5))
        copia(rnd.choice(paja), (x, y, .02 * max(0, abs(x) - 1.9)), rnd.uniform(.5, 1.3), (0, 0, rnd.uniform(0, 6)))
    pie = revoque("7a685c", "a08c7c", 4, .8)
    for _ in range(50):
        y = rnd.uniform(-3, 20)
        r = rnd.uniform(.06, .24)
        bola(rnd.choice([-1, 1]) * rnd.uniform(1.9, 5 + y * .3), y, r * .3, r, pie, (1.2, 1, .7))
    # postes de luz
    pos = madera("3a281c", "7a5a40", "z", .9, 0)
    ch = liso("16161a", .6)
    ys = [2.5 + k * 6 for k in range(8)]
    for y in ys:
        cil(2.6, y, 2.4, .075, 4.8, pos, n=20)
        caja(2.6, y, 4.4, 1.2, .09, .1, pos, .01)
        for d in (-.5, 0, .5):
            cil(2.6 + d, y, 4.52, .03, .12, liso("80c0b0", .2, barniz=1), n=14)
    for a, b_ in zip([-5] + ys, ys):
        for d in (-.5, 0, .5):
            caño([(2.6 + d, a + (b_ - a) * k / 14, 4.58 - .3 * math.sin(math.pi * k / 14)) for k in range(15)], .009, ch)
    # cartel
    for x in (-2.35, -1.75):
        cil(x, 1.2, 1.0, .035, 2.0, liso("b8bcc4", .3, 1), n=20)
    caja(-2.05, 1.14, 2.0, 1.05, .04, .78, liso("1a6a4a", .4, barniz=.3), .05)
    caja(-2.05, 1.115, 2.0, .98, .01, .71, bl, .04)
    caja(-2.05, 1.108, 2.0, .94, .01, .67, liso("1a6a4a", .4, barniz=.3), .035)
    for x in (-2.2, -1.95):
        bola(x, 1.1, 1.86, .06, bl, (1.25, .1, 1))
        caja(x + .062, 1.1, 2.06, .02, .008, .4, bl, 0)
    caja(-2.01, 1.1, 2.25, .27, .008, .055, bl, 0)
    # camioneta antigua estacionada, de atrás
    ro, cro, vid = liso("2a90a0", .18, barniz=1), liso("d8d8e0", .15, 1), liso("20303c", .05, barniz=1)
    c = [caja(0, 0, .72, 1.5, 2.3, .46, ro, .1), caja(0, 1.6, .74, 1.36, 1.5, .5, ro, .16), caja(0, .85, 1.28, 1.34, 1.0, .78, ro, .2),
         caja(0, .34, 1.36, 1.04, .03, .42, vid, .06), caja(0, -1.2, .74, 1.3, .04, .34, liso("f4ead4", .3, barniz=.7), .03),
         caja(0, -1.25, .42, 1.62, .1, .13, cro, .04), caja(0, -.2, .97, 1.36, 1.8, .06, madera("5a3a20", "a87848", "y", .7, 0), 0)]
    for s in (-1, 1):
        c.append(cil(s * .66, -1.2, .78, .075, .06, liso("ff3020", .3, emite=6), (math.pi / 2, 0, 0)))
        c.append(caja(s * .74, -.12, 1.0, .06, 2.1, .2, ro, .025))
        for y in (-.7, 1.7):
            c.append(cil(s * .72, y, .34, .34, .24, liso("141418", .8), (0, math.pi / 2, 0), .04))
            c.append(cil(s * .85, y, .34, .17, .03, cro, (0, math.pi / 2, 0)))
            c.append(aro(s * .74, y, .42, .39, .055, ro, (0, math.pi / 2, 0)))
    c.append(caja(0, -1.225, .74, .5, .01, .12, bl, .01))
    c.append(guitarra((.2, -.95, 1.2), "acustica", "d89a50", 1.1, (math.radians(-24), .5, 0)))
    for k, (x, col) in enumerate(((-.42, "8a4a24"), (-.05, "a83a2c"))):
        c.append(caja(x, -.5, 1.16, .34, .5, .34, liso(col, .5, barniz=.2), .04))
    grupo(c, (1.28, 3.6, .02), 1.0, (0, 0, -.06))
    for x, z, s in ((-24, 30, 5), (15, 37, 6), (-5, 46, 5), (32, 27, 4.4)):
        nube3d(x, 104, z, s, int(x + 60), "ffb890")
    bola(-3.5, 118, 12, 5, liso("ffe0a0", .8, emite=3))
    sol((70, 0, 205), 2.8, "ffb880", .02)
    sol((55, 0, -40), 1.1, "ffd8c0", .05)
    area((0, -5.4, 4.5), (0, 0, .6), 150, 3.5, "ffdcc0")
    camara(-5.5, 1.45, 1.75)


def biblioteca():
    """biblioteca antigua con escalera, globo y sillón"""
    piso_tablas(madera("3a1e10", "7a4828", "y", .25, .6))
    mad, madz = madera("3a1c0e", "7a4424", "x", .35, .4), madera("3a1c0e", "7a4424", "z", .35, .4)
    caja(0, .3, 2.8, 6, .2, 5.6, madz, 0)
    caja(0, -3, 5.3, 6, 7, .1, madera("2a140a", "5a3018", "y", .5, .1), 0)
    for x in (-1.6, 0, 1.6):
        caja(x, -3, 5.18, .14, 7, .16, madera("3a1c0e", "7a4424", "y", .4, .2), .02)
    # ventanal en arco con luz de tarde
    caja(0, .16, 2.7, 1.1, .04, 3.4, liso("ffd890", .3, emite=1.5), 0)
    cil(0, .16, 4.4, .55, .04, liso("ffd890", .3, emite=1.5), (math.pi / 2, 0, 0), 0)
    for x in (-.55, -.18, .18, .55):
        caja(x, .1, 2.7, .05, .08, 3.4, madz, .01)
    for z in (1.0, 1.7, 2.4, 3.1, 3.8, 4.4):
        caja(0, .1, z, 1.12, .08, .05, mad, .01)
    caño([(-.6, .08, 1.0)] + [(-.6 * math.cos(q * math.pi / 20), .08, 4.4 + .6 * math.sin(q * math.pi / 20)) for q in range(21)] + [(.6, .08, 1.0)], .055, madz)
    for s in (-1, 1):
        estante(s * 1.42, .02, .5, 1.5, 4.5, .34, 9, 107 + s, 0, mad)
        caja(s * 1.42, -.02, .25, 1.56, .44, .5, mad, .015)
        for k in (-.38, .38):
            caja(s * 1.42 + k, -.25, .25, .66, .03, .36, madz, .02)
            bola(s * 1.42 + k * .4, -.28, .3, .022, liso("e0b040", .2, 1))
        caja(s * 1.42, -.02, 5.06, 1.62, .46, .12, mad, .03)
        for k in range(3):
            estante(s * 2.42, -1.1 - k * 1.5, 0, 1.45, 5.0, .34, 10, 200 + k + 10 * s, -s * math.pi / 2, mad)
    # escalera
    for d in (-.2, .2):
        caño([(-1.05 + d, -.95, 0), (-1.05 + d, -.28, 3.8)], .028, madz)
    for k in range(11):
        t = (k + .7) / 11.5
        cil(-1.05, -.95 + .67 * t, 3.8 * t, .02, .4, mad, (0, math.pi / 2, 0), n=16)
    caño([(-2.1, -.3, 3.72), (-.72, -.3, 3.72)], .018, liso("e0b040", .2, 1))
    # escritorio con lámpara verde, libros, globo
    caja(.1, -.62, .78, 1.6, .66, .06, mad, .015)
    for s in (-1, 1):
        caja(.1 + s * .58, -.62, .38, .4, .58, .74, madz, .015)
        for z in (.22, .5):
            caja(.1 + s * .58, -.925, z, .33, .02, .22, mad, .01)
            bola(.1 + s * .58, -.945, z, .02, liso("e0b040", .2, 1))
    ber = liso("e0b040", .2, 1)
    cil(-.42, -.6, .82, .09, .03, ber)
    cil(-.42, -.6, .98, .014, .3, ber)
    cil(-.42, -.6, 1.17, .085, .32, liso("1a7a4a", .15, barniz=1, emite=.35), (0, math.pi / 2, 0), .04)
    punto((-.42, -.7, 1.06), 11, "ffe0a0", .08)
    for k, (c, a) in enumerate((("8a2a24", .34), ("24506a", .3), ("c8963a", .27))):
        caja(.62, -.6, .835 + k * .05, a, .24, .046, liso(c, .5), .006, (0, 0, .2 * k))
    for s in (-1, 1):
        caja(.1 + s * .12, -.7, .825, .24, .3, .02, liso("f8f0dc", .8), .004, (0, s * -.08, 0))
    gl = por_altura([(0, "2a6a9a"), (.42, "3a80b0"), (.5, "c8a860"), (.62, "5a9a58"), (1, "d8c080")], .2, 1.1, 1.6, 2.4)
    bola(1.42, -1.05, .82, .3, gl)
    aro(1.42, -1.05, .82, .34, .014, ber, (math.pi / 2, .4, 0))
    aro(1.42, -1.05, .82, .35, .02, mad)
    for k in range(3):
        a = k * 2.09 + .5
        caño([(1.42 + .35 * math.cos(a), -1.05 + .35 * math.sin(a), .82), (1.42 + .22 * math.cos(a), -1.05 + .22 * math.sin(a), 0)], .02, madz)
    # sillón de cuero, guitarra, alfombra
    cu = liso("6a2a18", .35, barniz=.3)
    s_ = [caja(0, 0, .36, .8, .74, .22, cu, .08), caja(0, .32, .84, .82, .2, .96, cu, .1, (math.radians(-9), 0, 0)),
          caja(-.42, 0, .52, .17, .76, .46, cu, .08), caja(.42, 0, .52, .17, .76, .46, cu, .08)]
    for i in range(4):
        for j in range(4):
            s_.append(bola(-.24 + i * .16, .19 + j * .03, .62 + j * .17, .014, ber))
    for x in (-.32, .32):
        for y in (-.28, .28):
            s_.append(cil(x, y, .12, .022, .24, madz, r2=.034))
    grupo(s_, (-1.28, -1.45, 0), .95, (0, 0, math.radians(38)))
    guitarra((.98, -1.5, .5), "acustica", "d8a058", 1.4, (math.radians(-12), 0, math.radians(-16)))
    cil(1.08, -1.3, .2, .16, .4, liso("6a2a18", .4, barniz=.3), bisel=.04)
    for i, (c, a, b_) in enumerate((("6a1a24", 2.5, 1.9), ("d8a850", 2.32, 1.74), ("24404a", 2.18, 1.6), ("d8a850", 1.1, .7), ("6a1a24", .96, .58))):
        caja(0, -2.5, .005 + i * .003, a, b_, .008, tela(c, None, 150), .003)
    # araña de luces
    aro(0, -1.6, 4.1, .5, .022, ber)
    caño([(0, -1.6, 5.2), (0, -1.6, 4.4)], .012, ber)
    for k in range(8):
        a = k * math.pi / 4
        x, y = .5 * math.cos(a), -1.6 + .5 * math.sin(a)
        caño([(0, -1.6, 4.42), (x, y, 4.1)], .008, ber)
        cil(x, y, 4.18, .018, .13, liso("fff4dc", .5))
        bola(x, y, 4.28, .03, liso("ffc060", .3, emite=22), (1, 1, 1.7))
    punto((0, -1.6, 4.0), 90, "ffc880", .4)
    foco((0, .05, 4.4), (.3, -4.4, 0), 700, 40, "ffd890", .6, .2)
    area((0, -5.3, 4.2), (0, 0, 1.6), 190, 3, "ffe4c4")
    niebla(.01, "ffe4b8", ((0, -2.4, 2.6), (4.6, 5, 5.2)))
    cielo("ffe0c0", .3)
    camara()


def torno(perfil, mat, loc=(0, 0, 0), rot=(0, 0, 0), n=48, esc=1):
    """cuerpo de revolución: perfil [(radio, z)] de abajo hacia arriba"""
    v = [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z) for r, z in perfil for k in range(n)]
    f = [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(len(perfil) - 1) for k in range(n)]
    me = bpy.data.meshes.new("to")
    me.from_pydata(v, [], f)
    o = objeto("to", me, loc, rot)
    o.scale = esc if isinstance(esc, tuple) else (esc,) * 3
    return pone(o, mat, 0, True)


def letrero(txt, x, y, z, tam, mat, grosor=.02, rot=(math.pi / 2, 0, 0), fuente=None):
    """texto en relieve, centrado, mirando a cámara"""
    cu = bpy.data.curves.new("l", "FONT")
    cu.body, cu.size, cu.extrude, cu.bevel_depth, cu.align_x, cu.align_y = txt, tam, grosor, tam * .012, "CENTER", "CENTER"
    if fuente:
        cu.font = bpy.data.fonts.load(fuente)
    o = bpy.data.objects.new("l", cu)
    C.collection.objects.link(o)
    cu.materials.append(mat)
    o.location, o.rotation_euler = (x, y, z), rot
    return o


def damero(c1, c2, escala, rug=.2, barniz=.5):
    m, nt, b = nuevo("damero")
    t = textura(nt, "ShaderNodeTexChecker", escala)
    t.inputs["Color1"].default_value, t.inputs["Color2"].default_value = rgb(c1), rgb(c2)
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value, b.inputs["Coat Weight"].default_value = rug, barniz
    return m


def antorcha(x, y, z, s=1, fuerza=30):
    hi = liso("2a2420", .5, .6)
    cil(x, y, z - .28 * s, .028 * s, .6 * s, madera("3a2214", "7a4e2c", "z", .8, 0), n=16)
    cil(x, y, z + .02, .05 * s, .12 * s, hi, r2=.085 * s, n=20)
    for k in range(5):
        llama(x + .03 * math.cos(k * 1.3) * s, y + .03 * math.sin(k * 1.3) * s, z + .05 * s, (.34 - .03 * k) * s, .055 * s, k + 3)
    punto((x, y - .12, z + .3 * s), fuerza, "ff9a48", .1)


def organo():
    """nave de piedra con órgano de tubos, rosetón y velas"""
    caja(0, -2, -.06, 8, 12, .1, damero("d2c6ac", "54463c", 1.55, .16, .6), 0)
    pie, pie2 = revoque("a2926f", "c8b892", 2.2, .35), revoque("857558", "ab9b7b", 3, .35)
    caja(0, 1.0, 3.6, 8, .2, 8, pie, 0)

    def ojiva(y, a, z0, alto, g, mat):
        q = [(a * u, (max(0, 1 - ((abs(u) * a + .45 * a) / (1.45 * a)) ** 2)) ** .5) for u in [k / 24 - 1 for k in range(49)]]
        top = max(b for _, b in q)
        caño([(x, y, z0 + alto * b / top) for x, b in q], g, mat)
    for y in (.45, -1.6, -3.7):
        for s in (-1, 1):
            x = s * 2.35
            for dx, dy, r in ((0, 0, .2), (-s * .18, 0, .085), (0, -.18, .085), (-s * .13, -.13, .07), (-s * .13, .13, .07)):
                cil(x + dx, y + dy, 1.95, r, 3.9, pie, n=32, bisel=0)
            caja(x, y, .15, .62, .62, .3, pie2, .03)
            torno([(.2, 0), (.24, .05), (.24, .1), (.33, .24), (.35, .3)], pie2, (x, y, 3.68))
        ojiva(y, 2.25, 3.95, 1.75, .1, pie2)
        ojiva(y, 2.05, 3.95, 1.5, .05, pie)
    for s in (-1, 1):
        caja(s * 2.95, -2, 3, .2, 8, 7, pie, 0)
        for y in (-.6, -2.7):
            for z0, col in ((1.7, "c83a20"), (2.3, "2a5ac8"), (2.9, "e0a020")):
                caja(s * 2.83, y, z0, .04, .62, .54, liso(col, .3, emite=1.5), .01)
            foco((s * 2.7, y, 3.2), (0, y - 1.2, 0), 130, 50, "ffcf90", .8, .2)
    est, oro = liso("dcd8cc", .16, 1), liso("e0a838", .22, 1)
    mad, madx = madera("34190c", "7a4422", "z", .32, .5), madera("34190c", "7a4422", "x", .32, .5)
    osc = liso("120a06", .9)
    caja(0, .6, .95, 4.0, .7, 1.9, mad, .02)
    for k in range(7):
        caja(-1.71 + k * .57, .23, 1.2, .44, .05, .96, madx, .03)
        caja(-1.71 + k * .57, .2, 1.2, .3, .03, .78, mad, .03)
    for z in (1.9, .62):
        caja(0, .5, z, 4.12, .84, .09, madx, .02)
        caja(0, .06, z + .05, 4.12, .02, .025, oro, .004)

    def tubo(x, y, z, r, h):
        cil(x, y, z + .13, r * .3, .26, est, r2=r, n=28, bisel=0)
        cil(x, y, z + .26 + h / 2, r, h, est, n=28, bisel=0)
        caja(x, y - r * .86, z + .33, r * 1.15, r * .36, .055 + r * .4, osc, .006)
        aro(x, y, z + .28, r * 1.01, .004, oro)
    for cx, n, r, h, paso, dh, a in ((0, 4, .066, 2.5, .15, .25, 1.18), (-1.5, 3, .058, 2.0, .135, .22, .92), (1.5, 3, .058, 2.0, .135, .22, .92)):
        for k in range(-n + 1, n):
            tubo(cx + k * paso, .42 - .26 * math.cos(k * .5), 1.96, r, h - dh * abs(k))
        for s in (-1, 1):
            caja(cx + s * a / 2, .5, 1.96 + h * .5, .07, .5, h * .98, mad, .015)
            caja(cx + s * a / 2, .24, 1.96 + h * .5, .03, .02, h * .96, oro, .004)
        pts = [(cx + a * .56 * u, .3, 1.96 + h * (.98 + .34 * (1 - abs(u)) ** .8)) for u in [q / 10 - 1 for q in range(21)]]
        caño(pts, .055, mad)
        caño([(x, y - .05, z + .02) for x, y, z in pts], .016, oro)
        bola(cx, .3, 1.96 + h * 1.36 + .06, .07, oro)
    for s in (-1, 1):
        for k in range(4):
            tubo(s * (.67 + k * .1), .34, 1.96, .034, .85 + .16 * k)
        caja(s * .82, .5, 3.6 - .42, .5, .4, .06, mad, .01)
    # consola: teclados, atril y banqueta
    caja(0, -.1, .55, 1.25, .5, 1.1, mad, .02)
    for f in range(2):
        z, y = 1.03 + f * .09, -.36 + f * .12
        caja(0, y, z - .02, 1.1, .16, .03, liso("f6f0e0", .25, barniz=.5), .004)
        for k in range(34):
            caja(-.53 + k * .0325, y - .001, z - .003, .002, .16, .006, osc, 0)
            if k % 7 not in (2, 6):
                caja(-.514 + k * .0325, y + .03, z + .004, .016, .09, .02, osc, .003)
    caja(0, -.02, 1.36, .8, .02, .34, madx, .01, (-.2, 0, 0))
    caja(0, -.06, 1.38, .5, .01, .3, liso("f4ead0", .8), .002, (-.2, 0, 0))
    # rosetón
    cols = [liso(c, .2, emite=1.7) for c in ("e02a1c", "2458d0", "f0a818", "1c9a58", "9a30b8", "20a0c8")]
    zr = 5.35
    for r0, nn, r in ((.86, 16, .15), (.52, 10, .13)):
        for k in range(nn):
            q = 2 * math.pi * k / nn
            cil(r0 * math.cos(q), .88, zr + r0 * math.sin(q), r, .03, cols[(k + (r0 > .6)) % 6], (math.pi / 2, 0, 0), 0, n=24)
        aro(0, .86, zr, r0 + r + .03, .035, pie2, (math.pi / 2, 0, 0))
    cil(0, .88, zr, .3, .03, liso("ffe8a8", .2, emite=3), (math.pi / 2, 0, 0), 0)
    aro(0, .86, zr, .32, .035, pie2, (math.pi / 2, 0, 0))
    for s in (-1, 1):
        torno([(.2, 0), (.2, .03), (.06, .08), (.03, .16), (.03, 1.1), (.07, 1.16), (.05, 1.2)], oro, (s * 1.45, -1.15, 0))
        for k in range(5):
            x, z = s * 1.45 + (k - 2) * .13, 1.42 - .05 * abs(k - 2)
            caño([(s * 1.45, -1.15, 1.15), (x, -1.15, z - .16), (x, -1.15, z - .1)], .011, oro)
            cil(x, -1.15, z, .02, .2, liso("fff4dc", .5), n=16)
            llama(x, -1.15, z + .1, .09, .016, k)
        punto((s * 1.45, -1.3, 1.7), 26, "ffb060", .1)
    guitarra((1.5, -1.95, .54), "acustica", "d09a5a", 1.4, (math.radians(-10), 0, math.radians(-26)))
    for x in (-.5, .5):
        foco((x, .7, 5.6), (x * 1.4, -4.4, 0), 620, 34, "ffe0a8", .7, .15)
    area((0, -5.8, 5), (0, .4, 2.6), 330, 3, "ffe6c4")
    niebla(.014, "ffeccc", ((0, -2.2, 3.2), (5.6, 6.2, 6.4)))
    cielo("ffe0b8", .32)
    camara(-6.3, 1.5, 2.0, 72)


def helicoptero(loc, esc=1, ang=0, color="d8402c"):
    pin, bl = liso(color, .2, barniz=1), liso("f4f0e6", .25, barniz=.8)
    vi, gr = liso("0e2230", .04, .3, barniz=1), liso("2a2c30", .35, .7)
    o = [bola(0, .1, 1.35, .8, pin, (.86, 1.35, .9)), bola(0, -.42, 1.42, .72, vi, (.9, 1.0, .88)),
         cil(0, 2.5, 1.62, .24, 2.9, pin, (-math.pi / 2, 0, 0), .01, .09), cil(0, 2.2, 1.625, .23, .28, bl, (-math.pi / 2, 0, 0), 0, .212)]
    for x in (-.3, 0, .3):
        o.append(caño([(x * 1.02, -.42 - .72 * math.sqrt(max(0, 1 - (x / .65) ** 2)) * math.cos(q), 1.42 + .64 * math.sqrt(max(0, 1 - (x / .65) ** 2)) * math.sin(q)) for q in [k * math.pi / 20 - .4 for k in range(17)]], .013, gr))
    o += [caja(0, .15, 2.1, .5, .9, .3, pin, .1), cil(0, .15, 2.36, .055, .34, gr), cil(0, .15, 2.54, .13, .1, gr),
          caja(0, 3.85, 2.05, .05, .42, .95, pin, .02, (.3, 0, 0)), caja(0, 3.55, 1.72, .9, .24, .035, bl, .012)]
    for k, q in enumerate((.35, .35 + math.pi / 2)):
        o.append(caja(0, .15, 2.58 + k * .012, 4.9, .19, .022, gr, .006, (0, 0, q)))
        for s in (-1, 1):
            o.append(caja(s * 2.3 * math.cos(q), .15 + s * 2.3 * math.sin(q), 2.58 + k * .012, .3, .195, .026, liso("f0c020", .4), .006, (0, 0, q)))
    for q in (.4, .4 + math.pi / 2):
        o.append(caja(.1, 3.95, 2.1, .02, .06, .95, gr, .004, (q, 0, 0)))
    for s in (-1, 1):
        o.append(caño([(s * .72, -1.25, .3), (s * .72, -1.12, .1), (s * .72, -1.0, .05), (s * .72, 1.2, .05)], .042, gr))
        for y in (-.6, .75):
            o.append(caño([(s * .34, y, .78), (s * .66, y, .4), (s * .72, y, .06)], .032, gr))
        o.append(caja(s * .665, .35, 1.32, .03, .62, .78, bl, .012, (0, 0, 0)))
        o.append(caja(s * .685, .35, 1.5, .02, .46, .34, vi, .02))
        o.append(bola(s * .3, -1.02, .92, .075, liso("fff0c8", .2, emite=14)))
    return grupo(o, loc, esc, (0, 0, ang))


def hangar():
    """hangar abierto al atardecer, con helicóptero y banco de luthier"""
    cielo_degrade([(0, "ffd090"), (.16, "ff9a68"), (.42, "a878b8"), (1, "2c3c88")], 1.0)
    caja(0, -1, -.05, 14, 13, .1, liso("767c84", .3, barniz=.25), 0)
    caja(0, 40, -.06, 160, 70, .1, revoque("3c3c44", "505058", .6, .2), 0)
    for k in range(9):
        caja(0, 7 + k * 3.4, .0, .22, 1.7, .012, liso("f0ece0", .7), 0)
    terreno(lambda x, y: 6 * max(0, .4 + .7 * ruido(x * .03, y * .03, 9, 4)), -110, 110, 62, 110, 90, liso("4a3a6a", 1))
    bola(-6, 108, 9, 5, liso("ffe0a0", .8, emite=3.5))
    am = liso("f0b820", .5)
    for s in (-1, 1):
        caja(s * 1.55, -.8, .002, .09, 9, .006, am, 0)
    chapa, vig = liso("8e98a2", .34, .85), liso("38485a", .4, .6)
    R, zc = 3.05, 2.35
    n, v, f = 220, [], []
    for y in (-6, 4.6):
        for k in range(n + 1):
            q = math.pi * k / n
            r = R + .03 * math.sin(k * 1.2)
            v.append((r * math.cos(q), y, zc + r * .98 * math.sin(q)))
    f = [(k, k + 1, n + 2 + k, n + 1 + k) for k in range(n)]
    me = bpy.data.meshes.new("te")
    me.from_pydata(v, [], f)
    pone(objeto("te", me, (0, 0, 0), (0, 0, 0)), chapa, 0, True)
    for s in (-1, 1):
        for k in range(120):
            cil(s * R, -6 + k * .089, zc / 2, .034, zc, chapa, n=8, bisel=0)
    for y in (-3.2, -.9, 1.4, 3.7):
        a = [(q, R - .06) for q in [math.pi * k / 30 for k in range(31)]]
        for r in (R - .07, R - .4):
            caño([(r * math.cos(q), y, zc + r * .98 * math.sin(q)) for q, _ in a], .034, vig)
        for k in range(30):
            q0, q1 = math.pi * k / 30, math.pi * (k + 1) / 30
            r0, r1 = (R - .07, R - .4) if k % 2 else (R - .4, R - .07)
            caño([(r0 * math.cos(q0), y, zc + r0 * .98 * math.sin(q0)), (r1 * math.cos(q1), y, zc + r1 * .98 * math.sin(q1))], .016, vig)
        for s in (-1, 1):
            caja(s * (R - .22), y, zc / 2, .14, .14, zc, vig, .01)
    for x, y in ((-1.15, -.9), (1.15, -.9), (0, 1.4)):
        lampara(x, y, 4.0, 5.0, 55, "28323c", "ffe0b0")
    helicoptero((.15, 2.1, 0), 1.0, .5)
    # banco con guitarra de caja redonda
    t = madera("6b4022", "b57c44", "x", .5, .1)
    caja(-1.72, -1.15, .86, 1.2, .62, .07, t, .012)
    for x in (-2.2, -1.2):
        caja(x, -1.15, .42, .08, .5, .84, vig, .01)
    guitarra((-1.42, -1.1, 1.24), "acustica", "d8a45c", 1.2, (math.radians(-12), 0, math.radians(16)))
    torno([(0, 0), (.12, .02), (.2, .08), (.245, .17), (.25, .22)], liso("16181c", .28, barniz=.6), (-1.8, -1.3, .9), (0, 0, 0))
    roj = liso("b8241c", .3, barniz=.6)
    caja(1.66, -1.0, .52, .8, .5, .86, roj, .03)
    for k in range(5):
        caja(1.66, -1.26, .2 + k * .165, .72, .02, .14, liso("d0342a", .3, barniz=.6), .01)
        caja(1.66, -1.285, .235 + k * .165, .4, .025, .018, liso("e0e0e4", .2, 1), .005)
    for s in (-1, 1):
        cil(1.66 + s * .3, -1.1, .05, .05, .04, liso("141414", .8), (0, math.pi / 2, 0), n=20)
    guitarra((1.6, -1.05, 1.28), "acustica", "7a3a1c", 1.15, (math.radians(-8), 0, math.radians(-14)))
    area((0, 6.5, 3), (0, 0, 1.6), 380, 4, "ffb878", 3, False)
    area((0, -5.8, 4.4), (0, 1, 1.4), 330, 3.5, "ffeedd", None, False)
    niebla(.008, "ffd0a8", ((0, -.6, 2.6), (6, 10, 5.4)))
    camara(-5.7, 1.45, 1.75, 71)


def vaca(loc, ang=0, s=1, sem=0, base="f6f0e6", manchas="241a16"):
    rnd = random.Random(sem)
    bl, ne, ro, cu = liso(base, .7), liso(manchas, .7), liso("e89a92", .55), liso("d8c8a0", .4)
    oj = liso("0a0606", .15, barniz=1)
    o = [bola(0, 0, .98, .47, bl, (1.62, .92, 1.0)), bola(-.45, 0, 1.03, .42, bl, (1.05, .95, 1.0)), bola(.5, 0, 1.02, .4, bl, (1.1, .9, 1.05)),
         bola(.82, 0, 1.2, .27, bl, (1.2, .74, 1.1)), bola(1.08, 0, 1.38, .21, bl, (1.25, .86, .95)), bola(1.3, 0, 1.28, .145, ro, (.86, 1.1, .85)),
         bola(-.32, 0, .56, .17, ro, (1.1, 1, .8))]
    for sy in (-1, 1):
        o += [bola(1.4, sy * .06, 1.31, .024, ne, (.6, 1, 1)), bola(1.15, sy * .155, 1.47, .035, oj), bola(.98, sy * .27, 1.47, .1, bl, (.45, 1.35, .7)),
              bola(.985, sy * .27, 1.465, .075, ro, (.45, 1.3, .6)), caño([(1.0, sy * .1, 1.55), (1.0, sy * .2, 1.62), (1.03, sy * .22, 1.74)], .024, cu)]
        for x in (-.52, .52):
            o += [cil(x, sy * .24, .38, .078, .76, bl, n=20, bisel=0, r2=.1), cil(x, sy * .24, .05, .088, .1, ne, n=20)]
    for x, y, z, r in ((.12, -.36, 1.12, .27), (-.62, -.3, 1.22, .24), (.55, -.34, .92, .17), (-.2, .36, 1.2, .3), (.5, .32, 1.15, .22), (-.05, -.05, 1.4, .24), (-.75, .1, 1.1, .26)):
        o.append(bola(x + rnd.uniform(-.06, .06), y, z + rnd.uniform(-.05, .05), r, ne, (1.15, .42 if abs(y) > .2 else 1, .9 if abs(y) > .2 else .3)))
    o.append(bola(1.02, .1, 1.47, .13, ne, (1, .72, .85)))
    o.append(caño([(-.82, 0, 1.25), (-.98, .02, 1.05), (-.97, .03, .7), (-.96, .02, .55)], .018, bl))
    o.append(bola(-.96, .02, .5, .055, ne, (.8, .8, 1.7)))
    return grupo(o, loc, s, (0, 0, ang))


def granja():
    """granja al amanecer: galpón rojo, vacas y fardos"""
    cielo_degrade([(0, "ffe6ac"), (.14, "ffc48a"), (.38, "a4c8f0"), (1, "3f7ed6")], 1.05)
    pasto = por_altura([(0, "3e6c24"), (.45, "628f34"), (1, "93ba4c")], -.6, 3.4, .5, .6)
    terreno(lambda x, y: 3.4 * max(0, .25 + .8 * ruido(x * .045, y * .045, 4, 3)) * smooth((y - 14) / 22) - .02, -60, 60, 9, 80, 160, pasto)
    terreno(lambda x, y: .1 * ruido(x * .5, y * .5, 2, 3) * smooth(abs(x) - .7), -14, 14, -6, 15, 120, pasto)
    tie = revoque("a8825a", "c8a274", 3, .5)
    terreno(lambda x, y: .035 + .03 * ruido(x, y, 7, 3) - .2 * smooth((abs(x - .25 * math.sin(y * .5)) - .55) * 3), -1.2, 1.2, -6, 13, 90, tie)
    bola(-7, 78, 9.5, 4.2, liso("fff0c0", .8, emite=4))
    # galpón
    rojo, bco, te = madera("8a1c14", "bc3426", "z", .7, 0), liso("f6f0e4", .6), liso("5c6068", .4, .5)
    bx, by, ba = 2.55, 9.5, 2.15
    for k in range(22):
        x = -ba + (k + .5) * 2 * ba / 22
        u = abs(x) / ba
        h = 4.3 - (u / .72) * .95 if u < .72 else 3.35 - (u - .72) / .28 * 1.0
        caja(bx + x, by, h / 2, 2 * ba / 22 - .01, .1, h, rojo, .006)
    caja(bx - ba, by + 2, 1.15, .1, 4, 2.3, rojo, 0)
    per = [(-2.36, 2.2), (-1.62, 3.42), (0, 4.42), (1.62, 3.42), (2.36, 2.2)]
    for (x0, z0), (x1, z1) in zip(per, per[1:]):
        l, q = math.hypot(x1 - x0, z1 - z0), math.atan2(z1 - z0, x1 - x0)
        caja(bx + (x0 + x1) / 2, by + 1.9, (z0 + z1) / 2 + .06, l + .06, 4.3, .09, te, .01, (0, -q, 0))
        caja(bx + (x0 + x1) / 2, by - .1, (z0 + z1) / 2, l, .1, .15, bco, .01, (0, -q, 0))
    for x, z, a, h in ((0, 1.05, 1.5, 2.1), (0, 3.25, .7, .72)):
        caja(bx + x, by - .08, z, a, .08, h, rojo, .01)
        for s in (-1, 1):
            caja(bx + x + s * a / 2, by - .13, z, .1, .08, h + .1, bco, .01)
            caja(bx + x, by - .13, z + s * h / 2, a + .1, .08, .1, bco, .01)
        q = math.atan2(h, a)
        for s in (-1, 1):
            caja(bx + x, by - .13, z, math.hypot(a, h), .06, .09, bco, .01, (0, s * q, 0))
    met = liso("c4ccd2", .3, .9)
    cil(-.1, 13, 2.6, .95, 5.2, met, n=40)
    for z in range(10):
        aro(-.1, 13, .3 + z * .52, .955, .025, met)
    torno([(1.0, 0), (.9, .3), (.6, .62), (.15, .82), (0, .86)], liso("a8b2ba", .3, .9), (-.1, 13, 5.2))
    # alambrado de madera
    pal = madera("6a5a48", "b09a7c", "x", .85, 0)
    for s in (-1, 1):
        for y0, y1 in ((-.4, 6.2),):
            for k in range(5):
                y = y0 + (y1 - y0) * k / 4
                x = s * (1.35 + .13 * (y - y0))
                caja(x, y, .5, .1, .1, 1.05, pal, .015)
            for z in (.42, .82):
                xa, xb = s * 1.35, s * (1.35 + .13 * (y1 - y0))
                l = math.hypot(xb - xa, y1 - y0)
                caja((xa + xb) / 2, (y0 + y1) / 2, z, l, .04, .11, pal, .012, (0, 0, math.atan2(y1 - y0, xb - xa)))
    vaca((-2.0, 1.9, 0), -1.0, 1.02, 1)
    vaca((2.35, 2.9, 0), math.pi + .75, 1.0, 2, "f6f0e6", "7a4322")
    vaca((-3.4, 6.2, 0), .3, 1.0, 3)
    vaca((.9, 7.4, 0), math.pi - .2, .95, 4)
    # fardos
    paja = madera("a87a28", "ecc668", "x", .95, 0, 6)
    pj = liso("d8ac48", .9)
    for x, y, z, q in ((-1.72, -.95, .42, .25), (1.78, -1.05, .42, -.3)):
        cil(x, y, z, .43, .72, paja, (math.pi / 2, 0, q), .03)
        for r in (.12, .22, .32, .4):
            aro(x + math.sin(q) * .36, y - math.cos(q) * .36, z, r, .012, pj, (math.pi / 2, 0, q))
    guitarra((1.42, -1.42, .56), "acustica", "d89a50", 1.4, (math.radians(-14), 0, math.radians(-18)))
    ver = [liso(c, .75) for c in ("4a7a2c", "5f9438", "3a6424")]
    m1 = [mata(46, .12, .3, v, k) for k, v in enumerate(ver)]
    fl = [liso(c, .6) for c in ("ffffff", "f8d040", "f07a9a")]
    rnd = random.Random(10)
    for _ in range(520):
        y = rnd.uniform(-4, 9)
        x = rnd.choice((-1, 1)) * rnd.uniform(.72, 1.6 + (y + 5.5) * .42)
        copia(rnd.choice(m1), (x, y, .0), rnd.uniform(.6, 1.3), (0, 0, rnd.uniform(0, 6)))
        if rnd.random() < .3:
            bola(x + .05, y, rnd.uniform(.16, .3), .026, rnd.choice(fl))
    copa = [hojas(1500, 1, .17, [liso(c, .8) for c in p], k) for k, p in enumerate((("3c6a28", "567f34", "2c521e"), ("6a8a30", "86a640", "4a6a24")))]
    tr = madera("3a2618", "6a4a30", "z", .9, 0)
    for k, (x, y, s) in enumerate(((-4.4, 12, 1.5), (-6.6, 17, 1.9), (7.6, 15, 1.8), (-2.6, 20, 1.6), (-9, 24, 2.4), (5, 24, 2))):
        cil(x, y, s * .8, .13 * s, s * 1.6, tr, n=16)
        for q in range(4):
            copia(copa[k % 2], (x + .45 * s * math.cos(q * 1.6), y + .3 * s * math.sin(q * 1.6), s * (1.95 + .24 * (q % 2))), s * .82, (0, 0, q))
    nube3d(6, 74, 27, 4, 2, "fff4e4")
    nube3d(-14, 76, 32, 3.6, 5, "fff4e4")
    sol((70, 0, 158), 4.2, "ffd49a", .02)
    area((0, -5.4, 4.6), (0, 0, .9), 260, 3.6, "fff0dc")
    camara(-5.5, 1.42, 1.75)


def laboratorio():
    """laboratorio moderno: pantalla con ondas, microscopio y frascos que brillan"""
    caja(0, -2.5, -.05, 7, 8, .1, damero("8fa6b8", "a6bccb", 1.7, .16, .6), 0)
    pan, bor = liso("a9bfce", .4, barniz=.25), liso("7e929f", .3, .4)
    cy, vi, na = liso("38d8ff", .3, emite=7), liso("9a5cff", .3, emite=6), liso("ff9a3a", .3, emite=6)
    osc = liso("10161e", .3)
    for i in range(-3, 4):
        for j in range(6):
            caja(i * .82, .16, .42 + j * .86, .79, .1, .83, pan, .03)
    for x in (-1.64, 1.64):
        caja(x - .41, .09, 2.6, .022, .03, 5.2, cy, 0)
        caja(x + .41, .09, 2.6, .022, .03, 5.2, cy, 0)
    for s in (-1, 1):
        for j in range(6):
            for k in range(5):
                caja(s * 2.5, -.6 - k * 1.1, .42 + j * .86, .1, 1.07, .83, pan, .03)
        caja(s * 2.43, -2.5, 3.44, .03, 6, .025, vi if s < 0 else na, 0)
    caja(0, -2.5, 5.15, 7, 8, .1, pan, 0)
    # aro de luz en el techo
    for r, g in ((1.25, .045), (.82, .03)):
        aro(0, -1.6, 4.86, r, g, liso("eaf6ff", .3, emite=4))
    punto((0, -1.6, 4.6), 42, "e8f4ff", .6)
    # pantalla grande con ondas
    caja(0, .06, 3.2, 2.72, .1, 1.66, bor, .05)
    caja(0, .0, 3.2, 2.56, .04, 1.5, liso("04121c", .15, barniz=.6, emite=.15), .02)
    lin = liso("0e3a4a", .4, emite=1.4)
    for k in range(1, 8):
        caja(-1.28 + k * .32, -.022, 3.2, .005, .004, 1.46, lin, 0)
    for k in range(1, 5):
        caja(0, -.022, 2.45 + k * .3, 2.52, .004, .005, lin, 0)
    for f, a, m, g, d in ((7, .34, cy, .016, 0), (11, .2, vi, .011, 1.2), (4, .42, na, .009, 2.4)):
        caño([(-1.24 + 2.48 * k / 160, -.045, 3.3 + a * math.sin(f * k / 160 * 2.4 + d) * math.exp(-((k - 80) / 52) ** 2)) for k in range(161)], g, m)
    for k in range(30):
        h = .06 + .22 * abs(math.sin(k * .9) * math.cos(k * .37))
        caja(-1.18 + k * .0814, -.03, 2.5 + h / 2, .046, .01, h, cy if k % 5 else na, 0)
    # mesadas
    mes, gab = liso("f8fafb", .2, barniz=.6), liso("5a6f80", .35, barniz=.3)
    for s in (-1, 1):
        x = s * 1.72
        caja(x, -.6, .94, 1.35, .8, .07, mes, .02)
        caja(x, -.55, .46, 1.28, .68, .86, gab, .02)
        for k in (-1, 1):
            caja(x + k * .32, -.9, .46, .58, .03, .76, liso("6d8496", .35, barniz=.3), .02)
            caja(x + k * .12, -.93, .68, .03, .03, .2, bor, .01)
        caja(x, -.93, .06, 1.28, .03, .025, cy, 0)
    # microscopio
    neg, met = liso("1c222a", .3, .3, barniz=.4), liso("d8dee2", .2, .9)
    bl = liso("f4f6f8", .25, barniz=.7)
    mi = [caja(0, 0, .035, .3, .4, .07, bl, .03), caja(0, .13, .3, .09, .09, .52, bl, .03), caja(0, -.03, .2, .24, .22, .025, neg, .01),
          caja(0, .03, .56, .11, .26, .1, bl, .03), cil(0, -.05, .47, .05, .16, met), cil(0, -.05, .36, .026, .1, met), cil(0, -.05, .28, .016, .07, met),
          cil(0, .0, .72, .05, .26, neg, (.55, 0, 0)), cil(0, -.075, .845, .058, .06, neg, (.55, 0, 0)),
          cil(.075, .13, .26, .05, .05, neg, (0, math.pi / 2, 0)), cil(-.075, .13, .26, .05, .05, neg, (0, math.pi / 2, 0)), bola(0, -.05, .12, .03, liso("fff0c0", .3, emite=20))]
    grupo(mi, (-1.45, -.68, .975), 1.12, (0, 0, .5))
    # frascos con líquido que brilla
    vid = liso("f4fcff", .02, vidrio=1)
    for x, y, c, t, e in ((1.32, -.78, "18d8a0", 0, 1.0), (1.62, -.62, "ff5aa0", 1, 1.1), (1.92, -.76, "ffb020", 0, .9), (-1.95, -.62, "4a9cff", 1, 1.0)):
        q = liso(c, .3, emite=2.6)
        if t:
            torno([(0, 0), (.09, .0), (.145, .07), (.15, .13), (.12, .22), (.05, .29), (.042, .4), (.055, .41)], vid, (x, y, .98), esc=e)
            torno([(0, .012), (.084, .012), (.135, .072), (.14, .12), (.137, .15), (0, .15)], q, (x, y, .98), esc=e)
        else:
            torno([(0, 0), (.15, 0), (.155, .02), (.05, .27), (.048, .38), (.06, .39)], vid, (x, y, .98), esc=e)
            torno([(0, .012), (.143, .012), (.146, .03), (.098, .15), (0, .15)], q, (x, y, .98), esc=e)
        punto((x, y - .05, 1.2), 5, c, .05)
    for k in range(5):
        cil(1.38 + k * .09, -.42, 1.12, .024, .26, vid, n=16)
        cil(1.38 + k * .09, -.42, 1.06, .02, .13, liso(("ff5a5a", "ffd040", "50e090", "50b0ff", "c070ff")[k], .3, emite=2), n=16)
    caja(1.56, -.42, 1.1, .5, .1, .03, liso("e8d0a0", .6), .005)
    # laterales: monitores con barras y una guitarra en su pie, con sensores
    for s, m in ((-1, vi), (1, cy)):
        caja(s * 1.86, .04, 2.0, .78, .08, .56, osc, .03)
        for k in range(8):
            h = .08 + .3 * abs(math.sin(k * 1.3 + s))
            caja(s * 1.86 - .29 + k * .083, -.01, 1.78 + h / 2, .055, .01, h, m, 0)
    guitarra((1.36, -1.85, .56), "electrica", "f0762a", 1.4, (math.radians(-9), 0, math.radians(-16)))
    guitarra((-1.36, -1.85, .56), "acustica", "d8a05a", 1.34, (math.radians(-9), 0, math.radians(18)))
    for k, (dx, dz) in enumerate(((-.12, .5), (.1, .42), (.02, .85))):
        bola(-1.36 + dx, -1.98 + dz * .1, dz, .024, liso(("ff4a4a", "40e080", "ffd040")[k], .3, emite=9))
    area((0, -5.6, 4.6), (0, 0, 1.6), 135, 3.4, "f2f8ff", None, False)
    cielo("bcd8ff", .16)
    camara(-5.6, 1.45, 1.75, 71)


def muralla():
    """ciudad antigua amurallada al atardecer, con antorchas y palmeras"""
    cielo_degrade([(0, "ffd894"), (.16, "ff9e62"), (.42, "c06a88"), (1, "33307a")], 1.0)
    are = revoque("b08a5a", "d2aa72", 1.6, .5)
    terreno(lambda x, y: .1 * ruido(x * .4, y * .4, 6, 3) * smooth(abs(x) - .7) - .01, -16, 16, -6, 24, 160, are)
    terreno(lambda x, y: 9 * max(0, .32 + .8 * ruido(x * .035, y * .035, 8, 4)) - .3, -90, 90, 40, 100, 120, liso("8a5a78", 1))
    bola(8, 98, 15, 4.6, liso("ffe6a8", .8, emite=4))
    rnd = random.Random(112)
    ms = [revoque(a, b, 7, .55) for a, b in (("b08c60", "d0ae7c"), ("a07c54", "c09a6c"), ("c09c6e", "e0bd8c"), ("94724c", "b48e62"))]
    base = [caja(0, -90, 0, .52, .3, .29, m, .022) for m in ms]
    jun = revoque("6a5038", "80624a", 6, .5)

    def muro(x0, x1, y, z0, z1, hueco=None):
        z, f = z0, 0
        while z < z1 - .01:
            x = x0 - (.265 if f % 2 else 0)
            while x < x1:
                c = x + .265
                if not (hueco and hueco(c, z + .15)) and x0 - .1 < c < x1 + .1:
                    copia(rnd.choice(base), (c, y + rnd.uniform(-.018, .018), z + .15), 1, (0, 0, 0))
                x += .53
            z += .3
            f += 1

    def almenas(x0, x1, y, z):
        n = int((x1 - x0) / .62)
        for k in range(n + 1):
            x = x0 + (k + .5) * (x1 - x0) / (n + 1)
            caja(x, y, z + .2, .36, .34, .42, rnd.choice(ms), .03)
            caja(x, y, z + .43, .42, .4, .07, rnd.choice(ms), .02)
    hueco = lambda x, z: abs(x) < .86 and (z < 1.7 or (x * x + (z - 1.7) ** 2) < .86 ** 2)
    muro(-7, 7, 2.6, 0, 3.6, hueco)
    for s in (-1, 1):
        caja(s * 4.0, 2.86, 1.8, 6.1, .2, 3.6, jun, 0)
    caja(0, 2.86, 3.15, 2.2, .2, .95, jun, 0)
    almenas(-7, 7, 2.55, 3.6)
    for s in (-1, 1):
        x = s * 1.72
        muro(x - .72, x + .72, 2.05, 0, 4.7)
        caja(x, 2.7, 2.35, 1.42, 1.1, 4.7, jun, .02)
        caja(x, 2.45, 4.72, 1.75, 1.35, .14, ms[2], .03)
        almenas(x - .84, x + .84, 1.92, 4.78)
        for z in (2.5, 3.6):
            caja(x, 1.87, z, .2, .05, .5, liso("ffb050", .5, emite=3.5), .01)
            for d in (-.15, .15):
                caja(x + d, 1.86, z, .09, .1, .62, ms[1], .02)
        tel = tela("a01c28" if s < 0 else "1c4a8a", None, 60)
        caja(x, 1.84, 1.55, .62, .02, 1.15, tel, .004)
        caja(x, 1.83, 1.55, .48, .012, .95, liso("e8b040", .5, .4), 0)
        caja(x, 1.825, 1.55, .42, .014, .89, tel, 0)
        o = bola(x, 1.82, 1.6, .11, liso("e8b040", .4, .6), (1, .2, 1))
        caño([(x - .03, 1.86, 2.16), (x + .03, 1.86, 2.16)], .02, liso("3a2618", .7))
    # arco de piedra, portones abiertos y calle iluminada
    for k in range(13):
        q = math.pi * k / 12
        caja(.98 * math.cos(q), 2.42, 1.7 + .98 * math.sin(q), .3, .34, .25, ms[k % 3], .025, (0, -q, 0))
    for s in (-1, 1):
        for k in range(6):
            caja(s * .98, 2.42, .15 + k * .285, .3 + .05 * (k % 2), .34, .275, ms[(k + 1) % 3], .025)
    por = madera("3a2010", "7a4a26", "z", .7, .1)
    hie = liso("2a2624", .5, .7)
    for s in (-1, 1):
        pz = [caja(-s * .4, 0, 1.15, .8, .08, 2.3, por, .015)]
        for z in (.5, 1.2, 1.9):
            pz.append(caja(-s * .4, -.05, z, .78, .03, .08, hie, .006))
            pz += [bola(-s * (.12 + k * .19), -.07, z, .022, hie) for k in range(4)]
        grupo(pz, (s * .84, 2.95, 0), 1, (0, 0, -s * 1.15))
    adob = [revoque(a, b, 3, .3) for a, b in (("d8b484", "ecd0a4"), ("c89c6c", "dcb688"), ("e4c69a", "f4dcb8"))]
    luz = liso("ffc060", .5, emite=3)
    for k in range(34):
        fila = k // 9
        x, y = -7.4 + (k % 9) * 1.85 + rnd.uniform(-.3, .3), 7.5 + fila * 4.2
        a, h = rnd.uniform(1.3, 1.9), 5.3 + fila * 2.0 + rnd.uniform(-.5, 1.0)
        if abs(x) < .9 and fila == 0:
            continue
        caja(x, y, h / 2, a, 1.6, h, adob[k % 3], .03)
        caja(x, y, h + .05, a + .1, 1.7, .1, adob[(k + 1) % 3], .02)
        if k % 4 == 1:
            bola(x, y, h + .05, a * .4, adob[2], (1, 1, .95))
        for w in range(4):
            caja(x + rnd.uniform(-.4, .4) * a, y - .81, h - rnd.uniform(.35, 1.7), .15, .03, .27, luz, .005)
    tem = revoque("f0dcb4", "fff0d0", 2, .15)
    caja(.2, 27, 7.4, 5.2, 3, 14.8, tem, .05)
    oro = liso("f0b840", .25, .9)
    caja(.2, 27, 14.9, 5.6, 3.4, .35, oro, .04)
    for k in range(4):
        cil(-1.6 + k * 1.2, 25.3, 11.8, .24, 5.6, oro, n=24)
    caja(.2, 25.4, 11.4, 1.0, .1, 4.2, liso("ffce70", .5, emite=2.2), .02)
    for s in (-1, 1):
        antorcha(s * 1.08, 1.62, 1.72, 1.15, 42)
        antorcha(s * 1.95, -.6, 1.25, 1.1, 24)
        cil(s * 1.95, -.6, .5, .05, 1.0, por, n=16)
    palmera(-2.75, 1.0, 4.0, -.35, 21, 0, ("2f5a28", "4c7a34", "6a9440"))
    palmera(2.85, .8, 4.4, .3, 22, 0, ("2f5a28", "4c7a34", "6a9440"))
    barro = [revoque(c, d, 8, .3) for c, d in (("9a4a28", "b8623a"), ("7a3820", "a05030"), ("c08048", "d89a60"))]
    for k, (x, y, s) in enumerate(((-1.5, -1.2, .95), (-1.86, -.95, 1.15), (1.55, -1.35, .75))):
        torno([(.07, 0), (.12, .04), (.19, .18), (.2, .3), (.14, .44), (.07, .5), (.075, .58), (.1, .6)], barro[k], (x, y, 0), esc=s)
    for y in range(-6, 4):
        for x in (-.55, -.18, .19, .56):
            caja(x + rnd.uniform(-.04, .04), y * .7 + rnd.uniform(-.05, .05), .0, .35, .62, .09, ms[rnd.randrange(4)], .03, (0, 0, rnd.uniform(-.03, .03)))
    # trompetas apoyadas
    pla = liso("e0c070", .2, 1)
    for k, a in enumerate((-.18, .06)):
        torno([(.012, 0), (.014, .75), (.03, .95), (.09, 1.06), (.1, 1.07)], pla, (1.62 + k * .16, -1.5 - k * .05, .02), (.1, a, 0))
    sol((64, 0, 156), 2.6, "ffb070", .02)
    area((0, -5.6, 4.6), (0, 1, 1.2), 420, 3.6, "ffd8b4", None, False)
    niebla(.005, "ffc490", ((0, 8, 4), (24, 26, 9)))
    camara(-5.6, 1.42, 1.85, 71)


def observatorio():
    """cima de noche: cúpula abierta, telescopio y la Vía Láctea"""
    cielo_degrade([(0, "4a5a9a"), (.14, "232c66"), (.5, "0a0f2c"), (1, "03040f")], 1.0)
    # banda de la Vía Láctea: nebulosa con ruido + miles de estrellas
    m, nt, b = nuevo("via")
    tc, mp, sx = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeMapping"), nt.nodes.new("ShaderNodeSeparateXYZ")
    mp.inputs["Rotation"].default_value = (0, math.radians(-27), 0)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], sx.inputs[0])
    ab, mr = nt.nodes.new("ShaderNodeMath"), nt.nodes.new("ShaderNodeMapRange")
    ab.operation = "ABSOLUTE"
    nt.links.new(sx.outputs["X"], ab.inputs[0])
    nt.links.new(ab.outputs[0], mr.inputs["Value"])
    mr.interpolation_type = "SMOOTHSTEP"
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = 0, 24
    mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = 1, 0
    t = textura(nt, "ShaderNodeTexNoise", .055, (1, 1, 1), Detail=12, Roughness=.62, Distortion=.8)
    mu = nt.nodes.new("ShaderNodeMath")
    mu.operation = "MULTIPLY"
    nt.links.new(t.outputs["Fac"], mu.inputs[0])
    nt.links.new(mr.outputs["Result"], mu.inputs[1])
    r = rampa(nt, mu.outputs[0], [(0, "02030c"), (.2, "0c1238"), (.36, "4a3a8a"), (.5, "b070b8"), (.62, "ffd8c0"), (.8, "ffffff")])
    nt.links.new(r.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 1.0
    b.inputs["Base Color"].default_value = rgb("000000")
    b.inputs["Roughness"].default_value = 1
    gr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(mr.outputs["Result"], mx.inputs["Fac"])
    nt.links.new(gr.outputs[0], mx.inputs[1])
    nt.links.new(b.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
    caja(0, 118, 48, 150, .1, 140, m, 0)
    rnd = random.Random(113)
    bl = [liso(c, 1, emite=e) for c, e in (("ffffff", 6), ("cfe0ff", 5), ("ffe2c0", 5))]
    for _ in range(1500):
        if rnd.random() < .62:
            u, w = rnd.uniform(-75, 75), rnd.gauss(0, 7)
            q = math.radians(27)
            x, z = u * math.sin(q) + w * math.cos(q), 48 + u * math.cos(q) - w * math.sin(q)
        else:
            x, z = rnd.uniform(-60, 60), rnd.uniform(4, 100)
        if z > 3:
            bola(x, 110, z, rnd.choice([.05, .06, .07, .09, .14, .2]), rnd.choice(bl))
    ro = por_altura([(0, "141a2c"), (.5, "24304a"), (1, "3c4a68")], -.5, 1.2, .5, 1.2)
    terreno(lambda x, y: .22 * ruido(x * .35, y * .35, 3, 4) * smooth(abs(x) * .8 - .3) - .5 * smooth((y - 8) / 6), -14, 14, -6, 16, 150, ro)
    terreno(lambda x, y: 13 * max(0, .12 + .8 * ruido(x * .03, y * .03, 6, 5)) - 2, -90, 90, 45, 104, 150, liso("1a2150", 1))
    # observatorio
    bco, met, cal = liso("e6eaf4", .5), liso("aab4c8", .3, .8), liso("ffb860", .4, emite=5)
    ox, oy = -1.15, 4.4
    cil(ox, oy, .75, 1.5, 1.9, bco, n=80)
    aro(ox, oy, 1.72, 1.52, .07, met)
    ran = math.radians(-52)
    v, f, n, mm = [], [], 96, 30
    for j in range(mm + 1):
        th = math.pi / 2 * j / mm
        for i in range(n):
            q = 2 * math.pi * i / n
            v.append((1.5 * math.cos(th) * math.cos(q), 1.5 * math.cos(th) * math.sin(q), 1.5 * math.sin(th)))
    for j in range(mm):
        for i in range(n):
            a = [v[j * n + i], v[(j + 1) * n + i]]
            cx, cy_ = (a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2
            lx, ly = cx * math.cos(ran) + cy_ * math.sin(ran), -cx * math.sin(ran) + cy_ * math.cos(ran)
            if lx > -.12 and abs(ly) < .24:
                continue
            f.append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))
    me = bpy.data.meshes.new("cu")
    me.from_pydata(v, [], f)
    o = objeto("cu", me, (ox, oy, 1.75), (0, 0, 0))
    pone(o, bco, 0, True)
    sd = o.modifiers.new("s", "SOLIDIFY")
    sd.thickness = .06
    punto((ox, oy, 2.2), 130, "ff9a50", .2)
    dx, dy = math.cos(ran), math.sin(ran)
    cil(ox + dx * .55, oy + dy * .55, 2.75, .2, 1.9, met, (0, math.radians(38), ran), .02)
    cil(ox + dx * 1.1, oy + dy * 1.1, 3.45, .25, .3, liso("2a3040", .4, .4), (0, math.radians(38), ran), .02)
    caja(ox + .25, oy - 1.47, .62, .52, .08, 1.2, liso("6a4a30", .6), .02, (0, 0, .16))
    for q in (-2.25, -1.0):
        caja(ox + 1.5 * math.cos(q), oy + 1.5 * math.sin(q), 1.05, .34, .06, .4, cal, .02, (0, 0, q + math.pi / 2))
    # telescopio del que mira
    tx, ty = 1.42, -1.15
    for k in range(3):
        q = k * 2.094 + .5
        caño([(tx, ty, .95), (tx + .42 * math.cos(q), ty + .42 * math.sin(q), .02)], .022, madera("4a2c18", "9a6a3a", "z", .4, .4))
    bola(tx, ty, .98, .07, met)
    R = (0, math.radians(-36), math.radians(62))
    d = Euler(R).to_matrix() @ Vector((0, 0, 1))
    for u, r, l, mt in ((.12, .095, .95, bco), (.6, .11, .16, liso("2a3040", .4, .4)), (-.42, .05, .18, met), (-.55, .035, .12, liso("14181f", .4))):
        cil(tx + d.x * u, ty + d.y * u, 1.05 + d.z * u, r, l, mt, R, .008)
    # manta, farol y guitarra
    caja(-1.35, -1.3, .055, 1.1, .9, .02, tela("a8343c", "c04a4a", 90), .008, (0, 0, .2))
    guitarra((-1.42, -1.1, .62), "acustica", "d89a50", 1.36, (math.radians(-14), 0, math.radians(18)))
    neg = liso("14161c", .4, .5)
    caja(-.92, -1.55, .16, .17, .17, .03, neg, .01)
    caja(-.92, -1.55, .27, .11, .11, .19, liso("ffc060", .3, emite=9), .02)
    caja(-.92, -1.55, .39, .17, .17, .03, neg, .01)
    aro(-.92, -1.55, .46, .055, .008, neg, (math.pi / 2, 0, 0))
    punto((-.92, -1.75, .42), 16, "ffb060", .08)
    som = liso("0c1a1c", .9)
    for k, (x, y, h) in enumerate(((3.4, 5, 3.6), (4.4, 6.5, 4.6), (2.6, 8, 3.0), (-4.4, 5.5, 3.8), (-5.6, 7.5, 4.8), (5.8, 8.5, 5))):
        pino(x, y, h, som, k, None, -.35)
    sol((48, 0, 38), 1.0, "9ab4ff", .05)
    area((0, -5.6, 4.4), (0, 0, .8), 330, 3.6, "b8c8ff", None, False)
    camara(-5.6, 1.35, 1.95, 72)


def altillo():
    """altillo con haz de sol, baúles, gramófono y una guitarra olvidada"""
    piso_tablas(madera("4a2c18", "946038", "y", .6, .05))
    ty, tz = madera("4e2f1a", "94643c", "y", .75, 0), madera("5a3820", "a2703f", "z", .75, 0)
    vig, vigx = madera("33200f", "6a4424", "y", .7, 0), madera("33200f", "6a4424", "x", .7, 0)
    A, z0, zt = 2.75, .85, 5.15
    q = math.atan2(zt - z0, A)
    for s in (-1, 1):
        for k in range(26):
            t = (k + .5) / 26
            caja(s * A * (1 - t), -2.9, z0 + (zt - z0) * t, .19, 6.6, .04, ty, .006, (0, s * q, 0))
        caja(s * A, -2.9, z0 / 2, .06, 6.6, z0, ty, 0)
        for y in (-.35, -1.75, -3.15):
            caja(s * A / 2 * .965, y, (z0 + zt) / 2 - .1, math.hypot(A, zt - z0), .13, .17, vigx, .02, (0, s * q, 0))
    caja(0, -2.9, zt - .16, .2, 6.6, .24, vig, .02)
    for y in (-.35, -1.75):
        caja(0, y, 3.72, 1.95, .13, .17, vigx, .02)
    zw, rw = 2.62, .6
    for k in range(28):
        x = -A + (k + .5) * 2 * A / 28
        top = z0 + (zt - z0) * (1 - abs(x) / A)
        if abs(x) < rw:
            h = math.sqrt(rw * rw - x * x)
            caja(x, .1, (zw - h) / 2, 2 * A / 28 - .006, .06, zw - h, tz, .006)
            caja(x, .1, (zw + h + top) / 2, 2 * A / 28 - .006, .06, top - zw - h, tz, .006)
        else:
            caja(x, .1, top / 2, 2 * A / 28 - .006, .06, top, tz, .006)
    osc = liso("1c1008", 1)
    for s in (-1, 1):
        caja(s * (rw + 1.5), .16, 2.6, 3.0, .03, 5.4, osc, 0)
        caja(s * A / 2 * 1.02, -2.9, (z0 + zt) / 2 + .1, math.hypot(A, zt - z0) + .2, 6.8, .02, osc, 0, (0, s * q, 0))
    caja(0, .16, zw + rw + 1.2, 1.3, .03, 2.4, osc, 0)
    caja(0, .16, (zw - rw) / 2, 1.3, .03, zw - rw, osc, 0)
    mar = madera("e0d4bc", "fbf4e4", "x", .5, .1)
    aro(0, .06, zw, rw + .03, .06, mar, (math.pi / 2, 0, 0))
    caja(0, .06, zw, 2 * rw, .05, .05, mar, .01)
    caja(0, .06, zw, .05, .05, 2 * rw, mar, .01)
    caja(0, 5, 3, 14, .1, 12, liso("ffe6b4", 1, emite=2.6), 0)
    cue, met = liso("5a3018", .55, barniz=.2), liso("c89a48", .3, .9)

    def baul(x, y, a, p, h, ang, c="6a3a1c", z=0):
        mb = madera("3a1e0e", c, "x", .5, .2)
        o = [caja(0, 0, h / 2, a, p, h, mb, .015)]
        n = 20
        v = [(sx * a / 2, -p / 2 * math.cos(math.pi * k / n), h + .02 + p * .3 * math.sin(math.pi * k / n)) for sx in (-1, 1) for k in range(n + 1)]
        f = [(k, k + 1, n + 2 + k, n + 1 + k) for k in range(n)] + [tuple(range(n + 1)), tuple(range(2 * n + 1, n, -1))]
        me = bpy.data.meshes.new("ba")
        me.from_pydata(v, [], f)
        o.append(pone(objeto("ba", me, (0, 0, 0), (0, 0, 0)), mb))
        for sx in (-.38, .38):
            o.append(caja(sx * a, -p / 2 - .008, h / 2, .07, .02, h, cue, .004))
            o.append(caño([(sx * a, -p / 2 * 1.02 * math.cos(math.pi * k / n), h + .02 + p * .305 * math.sin(math.pi * k / n)) for k in range(n + 1)], .018, cue))
            for zz in (.18, .82):
                o.append(bola(sx * a, -p / 2 - .02, h * zz, .018, met))
        for sx in (-1, 1):
            for zz in (.04, .96):
                o.append(caja(sx * (a / 2 - .035), -p / 2 - .006, h * zz, .1, .025, .07, met, .006))
        o.append(caja(0, -p / 2 - .02, h * .92, .12, .03, .15, met, .012))
        return grupo(o, (x, y, z), 1, (0, 0, ang))
    baul(-1.62, -.62, 1.15, .62, .55, .22)
    baul(1.85, -.5, .95, .55, .45, -.25, "7a4a28")
    for x, y, z, a, h, c, g in ((-1.75, -.6, .82, .72, .19, "8a5a34", .1), (-1.7, -.58, 1.02, .6, .17, "3a5a60", .3), (1.9, -.5, .69, .66, .2, "a04a30", -.1)):
        caja(x, y, z, a, .42, h, liso(c, .55, barniz=.2), .035, (0, 0, g))
        for d in (-.2, .2):
            caja(x + d * math.cos(g), y - .215 + d * math.sin(g), z, .05, .02, h, cue, .005, (0, 0, g))
        caño([(x - .07, y - .225, z + .02), (x - .05, y - .27, z + .05), (x + .05, y - .27, z + .05), (x + .07, y - .225, z + .02)], .012, cue)
    car = revoque("a87c4c", "c69a68", 8, .1)
    for x, y, z, a, h, g in ((-2.1, -1.65, .24, .6, .48, .3), (2.15, -1.5, .22, .55, .44, -.3), (2.12, -1.46, .58, .42, .28, .1)):
        caja(x, y, z, a, a * .85, h, car, .008, (0, 0, g))
        caja(x, y, z + h / 2 + .002, .07, a * .86, .004, liso("d8b884", .4), 0, (0, 0, g))
    # gramófono sobre el baúl
    gx, gy, gz = -1.42, -.85, .0
    cil(gx, gy, .36, .28, .04, vigx, n=40)
    cil(gx, gy, .18, .045, .34, vig, n=20)
    caja(gx, gy, .48, .42, .42, .2, madera("3a1c0e", "9a5a2c", "x", .3, .6), .02, (0, 0, .3))
    cil(gx, gy, .6, .17, .025, liso("0c0c0e", .25, barniz=.6), n=48)
    cil(gx, gy, .614, .06, .006, liso("c83028", .5), n=32)
    bro = liso("d8a23c", .22, .95)
    caño([(gx + .1, gy, .62), (gx + .2, gy + .1, .68), (gx + .2, gy + .16, .84), (gx + .12, gy + .12, .96)], .02, bro)
    torno([(.02, 0), (.03, .12), (.055, .26), (.11, .4), (.2, .5), (.33, .57), (.345, .58)], bro, (gx + .14, gy + .13, .92), (math.radians(40), math.radians(-14), 0), 40, 1.0)
    # estuche abierto con la guitarra
    es = silueta([(x * 1.2, z * 1.12) for x, z in espejo(AC)], .12, liso("1a1412", .6), .02)
    te = silueta([(x * 1.12, z * 1.06) for x, z in espejo(AC)], .02, tela("8a1420", "a82432", 120), .004)
    te.location.y = -.068
    man = caja(0, 0, .52, .17, .12, .75, liso("1a1412", .6), .03)
    ma2 = caja(0, -.062, .52, .13, .02, .7, tela("8a1420", "a82432", 120), .004)
    grupo([es, te, man, ma2], (1.36, -1.3, .52), 1.72, (math.radians(-13), 0, math.radians(-16)))
    guitarra((1.35, -1.5, .54), "acustica", "c88a44", 1.5, (math.radians(-13), 0, math.radians(-16)))
    # lámpara vieja, cuadros y telarañas de luz
    cil(-2.15, -.1, .85, .02, 1.7, liso("a87a38", .3, .9), n=16)
    torno([(.3, 0), (.17, .34), (.165, .34)], tela("e8cf9a", None, 60), (-2.15, -.1, 1.62))
    for x, z, a, h, c in ((1.28, 1.35, .62, .8, "3a6a80"), (-1.28, 2.0, .42, .52, "a85a3a")):
        caja(x, .02, z, a, .05, h, met, .015, (.0, .06, 0))
        caja(x, -.01, z, a - .1, .03, h - .1, revoque(c, "e0c090", 3, .1), .004, (0, .06, 0))
    rnd = random.Random(114)
    pol = liso("fff0c8", .5, emite=5)
    for _ in range(90):
        k = rnd.uniform(0, 1)
        bola(rnd.uniform(-.5, .5) + .7 * k, -.3 - 4 * k, 2.7 - 2.3 * k + rnd.uniform(-.5, .5), rnd.uniform(.002, .0045), pol)
    bpy.ops.object.light_add(type="SUN", rotation=(math.radians(-61), 0, math.radians(-10)))
    C.object.data.energy, C.object.data.color, C.object.data.angle = 34, rgb("ffd8a0")[:3], .012
    area((0, -5.5, 3.6), (0, -.5, 1.0), 300, 2.6, "ffe4c4", None, False)
    punto((0, -1.2, 2.9), 46, "ffe0b0", .4)
    lampara(0, -2.4, 3.6, 4.7, 24, "3a2a1c", "ffc070")
    niebla(.017, "ffe4bc", ((0, -2.6, 2.4), (5.2, 5.4, 5.0)))
    cielo("ffe0b0", .22)
    camara(-5.6, 1.45, 1.75, 71)


def conventillo():
    """patio de conventillo de chapas de colores, con farolitos y faroles"""
    cielo_degrade([(0, "ffe8b8"), (.25, "8ad0f4"), (1, "2a80d8")], 1.0)
    rnd = random.Random(115)
    lo = [caja(0, -90, 0, .43, .43, .06, revoque(a, b, 5, .35, .5), .015) for a, b in (("8a8078", "a89c90"), ("948a80", "b4a89c"), ("7c746c", "9a9086"))]
    caja(0, 2, -.06, 12, 20, .05, liso("3c342e", 1), 0)
    for j in range(-14, 26):
        for i in range(-7, 8):
            copia(rnd.choice(lo), (i * .445, j * .445, -.025 + rnd.uniform(-.006, .006)), 1, (rnd.uniform(-.015, .015), rnd.uniform(-.015, .015), 0))

    def chapa(x, y, z, a, h, col, ang=0, osc=None):
        """panel de chapa acanalada (mira hacia -y si ang=0)"""
        m = liso(col, .42, .15, barniz=.3)
        n, paso = int(a / .018), a / int(a / .018)
        v = [(-a / 2 + k * paso, .014 * math.sin(k * paso * 70), zz) for zz in (-h / 2, h / 2) for k in range(n + 1)]
        f = [(k, k + 1, n + 2 + k, n + 1 + k) for k in range(n)]
        me = bpy.data.meshes.new("ch")
        me.from_pydata(v, [], f)
        return pone(objeto("ch", me, (x, y, z), (0, 0, ang)), m, 0, True)
    cols = ("e8402c", "f8c020", "1c80c8", "20a070", "f07820", "e85a90", "3060b8", "88c040", "f8e048", "d83868")
    bco = liso("f8f4e8", .5)

    def ventana(x, y, z, a, h, col, marco, ang):
        pz = [caja(0, -.03, 0, a + .16, .08, h + .16, liso(marco, .5), .015), caja(0, -.055, 0, a, .06, h, liso("ffdc98", .3, emite=.55), .005)]
        pz += [caja(0, -.09, 0, .035, .03, h, liso(marco, .5), 0), caja(0, -.09, 0, a, .03, .035, liso(marco, .5), 0)]
        for s in (-1, 1):
            po = [caja(0, 0, 0, a / 2, .035, h, liso(col, .5), .01)] + [caja(0, -.022, -h / 2 + (k + .5) * h / 9, a / 2 - .08, .015, h / 13, liso(col, .4), .003) for k in range(9)]
            pz.append(grupo(po, (s * (a * .5 + a * .25 + .02), -.075, 0), 1, (0, 0, -s * .25)))
        return grupo(pz, (x, y, z), 1, (0, 0, ang))

    def puerta(x, y, col, marco, ang, h=2.1):
        pz = [caja(0, -.03, h / 2 + .04, 1.02, .08, h + .12, liso(marco, .5), .015), caja(0, -.06, h / 2, .84, .06, h, liso(col, .45, barniz=.3), .01)]
        for z in (.55, 1.45):
            for d in (-.2, .2):
                pz.append(caja(d, -.095, z, .3, .02, .72, liso(col, .35, barniz=.4), .015))
        pz.append(bola(.32, -.12, 1.02, .032, liso("e8c050", .2, 1)))
        return grupo(pz, (x, y, 0), 1, (0, 0, ang))
    # frente: tres casas de dos pisos con balcón de madera
    k = 0
    for x, a in ((-1.95, 1.9), (0, 1.9), (1.95, 1.9)):
        for z, h in ((1.4, 2.8), (4.2, 2.6)):
            chapa(x, 4.0, z, a, h, cols[(k * 3 + int(z)) % 10])
            k += 1
        for d in (-.95, .95):
            caja(x + d, 3.95, 2.75, .09, .1, 5.5, liso(cols[(k + int(d)) % 10], .5), .01)
    puerta(0, 3.95, "2a6ab8", "f8e048", 0, 2.25)
    ventana(-1.9, 3.95, 1.45, .62, 1.0, "e8402c", "ffffff", 0)
    ventana(1.9, 3.95, 1.45, .62, 1.0, "20a070", "f8c020", 0)
    for x, c, m in ((-1.9, "f07820", "f8f4e8"), (0, "20a070", "f8c020"), (1.9, "1c80c8", "f8f4e8")):
        ventana(x, 3.95, 4.25, .6, 1.25, c, m, 0)
    mad = madera("6a3a1c", "b87a44", "x", .6, .1)
    caja(0, 3.55, 2.86, 5.9, .85, .08, mad, .01)
    bar = liso("f8c020", .45)
    for q in range(40):
        caja(-2.9 + q * .149, 3.15, 3.22, .035, .035, .66, bar if q % 2 else liso("e8402c", .45), .006)
    caja(0, 3.15, 3.57, 5.9, .07, .06, mad, .012)
    for x in (-2.85, -.95, .95, 2.85):
        caja(x, 3.16, 1.42, .1, .1, 2.84, liso("1c80c8", .5), .012)
    caja(0, 3.7, 5.62, 6.2, 1.5, .06, liso("8a939a", .4, .6), .01, (.12, 0, 0))
    # laterales de chapa, con escalera
    for s in (-1, 1):
        for q in range(4):
            y0 = 3.0 - q * 1.9
            for z, h in ((1.4, 2.8), (4.1, 2.4)):
                chapa(s * 2.32, y0, z, 1.88, h, cols[(q * 2 + int(z) + (5 if s > 0 else 0)) % 10], s * -math.pi / 2)
            caja(s * 2.3, y0 - .95, 2.6, .08, .09, 5.2, liso(cols[(q * 3 + 1) % 10], .5), .01)
        caja(s * 2.28, 0, 2.8, .07, 9, .1, bco, .01)
    ventana(-2.28, 1.1, 1.5, .6, 1.0, "f8c020", "ffffff", math.pi / 2)
    puerta(-2.28, -1.0, "e8402c", "f8c020", math.pi / 2)
    ventana(2.28, 1.3, 1.5, .6, 1.0, "3060b8", "ffffff", -math.pi / 2)
    puerta(2.28, -.7, "20a070", "f8e048", -math.pi / 2)
    ventana(-2.28, -.2, 4.1, .6, 1.0, "20a070", "ffffff", math.pi / 2)
    ventana(2.28, .2, 4.1, .6, 1.0, "e85a90", "ffffff", -math.pi / 2)
    # sogas con ropa y farolitos de papel
    rop = [tela(c, None, 70) for c in ("ffffff", "f0705a", "50a8d8", "f8d868", "7ac090")]
    for y, z in ((2.1, 3.9),):
        p = [(-2.2 + 4.4 * q / 24, y, z - .22 * math.sin(math.pi * q / 24)) for q in range(25)]
        caño(p, .006, liso("e8e0d0", .8))
        for q in range(2, 23, 3):
            x, _, zz = p[q]
            if q % 2:
                caja(x, y, zz - .2, .3, .012, .4, rop[q % 5], .004, (.05, 0, .06))
                for d in (-1, 1):
                    caja(x + d * .19, y, zz - .08, .13, .012, .15, rop[q % 5], .004, (.05, d * .5, 0))
            else:
                for d in (-.07, .07):
                    caja(x + d, y, zz - .27, .11, .012, .54, rop[(q + 1) % 5], .004, (.04, d * .3, 0))
    pap = [liso(c, .6, emite=.7) for c in ("ff5a3a", "ffc830", "40b8e0", "ff78a8", "78d060", "ff9430")]
    neg = liso("3a2a1c", .7)
    for n_, (y, z) in enumerate(((-1.2, 4.35), (.4, 4.75))):
        p = [(-2.25 + 4.5 * q / 30, y, z - .5 * math.sin(math.pi * q / 30)) for q in range(31)]
        caño(p, .007, neg)
        for q in range(2, 30, 4):
            x, _, zz = p[q]
            m = pap[(q // 4 + n_ * 2) % 6]
            perfil = [(.05 + .1 * math.sin(math.pi * u / 20) + .006 * (u % 2), -.36 + .3 * u / 20) for u in range(21)]
            torno(perfil, m, (x, y, zz), n=24)
            for dz in (-.37, -.05):
                cil(x, y, zz + dz, .052, .025, neg, n=20)
    # farol de calle, macetas, mesa, guitarra y bandoneón
    cil(-1.72, .6, 1.4, .045, 2.8, liso("16181c", .35, .6), n=20)
    torno([(.12, 0), (.12, .06), (.07, .14), (.055, .4), (.045, .42)], liso("16181c", .35, .6), (-1.72, .6, 0))
    for d in (0,):
        caja(-1.72, .6, 2.98, .2, .2, .3, liso("ffe0a0", .3, emite=3.5), .03)
        torno([(.18, 0), (.03, .14), (0, .2)], liso("16181c", .35, .6), (-1.72, .6, 3.12), n=4)
    punto((-1.72, .4, 2.95), 26, "ffd090", .1)
    ver = [liso(c, .7) for c in ("3a7a34", "56a040", "2c6030")]
    ma = hojas(200, .22, .09, ver, 5)
    fl = [liso(c, .6) for c in ("f04a6a", "ffd040", "e858b0", "ffffff")]
    for q, (x, y, s) in enumerate(((-2.0, 2.4, 1), (2.0, 2.6, 1.1), (1.98, .55, 1.0), (-.95, 3.3, .8), (.95, 3.3, .8), (-1.98, -.05, .9))):
        torno([(.11, 0), (.15, .24), (.17, .24), (.17, .29), (.13, .29)], liso(("d86a3a", "2a80c0", "e8b820")[q % 3], .6), (x, y, 0), esc=s)
        copia(ma, (x, y, .47 * s), s, (0, 0, q))
        for w in range(12):
            bola(x + rnd.uniform(-.2, .2) * s, y - rnd.uniform(0, .2) * s, (.45 + rnd.uniform(-.1, .22)) * s, .03, fl[(q + w % 2) % 4])
    t = madera("5a3018", "a86a38", "x", .5, .3)
    cil(1.55, -1.0, .72, .36, .045, t, n=48)
    cil(1.55, -1.0, .36, .035, .7, liso("16181c", .35, .6), n=16)
    cil(1.55, -1.0, .02, .22, .03, liso("16181c", .35, .6), n=32)
    ban = [caja(-.17, 0, .13, .1, .26, .26, liso("180c0a", .2, barniz=1), .02), caja(.17, 0, .13, .1, .26, .26, liso("180c0a", .2, barniz=1), .02)]
    ban += [caja(-.108 + q * .024, 0, .13, .012, .24 - .015 * (q % 2), .24 - .015 * (q % 2), liso("a81c24" if q % 2 else "f0e4d0", .5), .004) for q in range(10)]
    ban += [bola(-.225, -.1 + .05 * (q % 5), .06 + .06 * (q // 5), .012, liso("fff8ec", .2)) for q in range(15)] + [bola(-.17 + .34 * (q % 2), -.132, .06 + .07 * (q // 2), .012, liso("fff8ec", .2)) for q in range(6)]
    grupo(ban, (1.55, -1.0, .745), 1.15, (0, 0, .35))
    guitarra((-1.42, -1.15, .54), "acustica", "d89040", 1.42, (math.radians(-11), 0, math.radians(20)))
    nube3d(-8, 60, 27, 3.4, 4)
    nube3d(9, 60, 33, 3.6, 6)
    sol((44, 0, -28), 4.4, "fff0d4", .012)
    area((0, -5.4, 4.5), (0, 0, 1.2), 190, 3, "fff0dc", None, False)
    camara(-5.6, 1.42, 1.85, 71)


def plaza():
    """plaza mexicana al anochecer: papel picado, quiosco y farolitos"""
    cielo_degrade([(0, "ffb878"), (.2, "f07a80"), (.5, "7a4a9a"), (1, "20205a")], 1.0)
    rnd = random.Random(116)
    pi = [caja(0, -90, 0, .5, .5, .06, revoque(a, b, 4, .3, .45), .012) for a, b in (("b08468", "cca488"), ("a0745a", "bc9478"), ("bc9074", "d8b094"))]
    caja(0, 6, -.06, 30, 30, .05, liso("5a4030", 1), 0)
    for j in range(-12, 34):
        for i in range(-12, 13):
            copia(rnd.choice(pi), (i * .515 + (j % 2) * .25, j * .515, -.025 + rnd.uniform(-.004, .004)))
    # iglesia de dos torres
    ig, ig2, oro = revoque("d89a5a", "f0ba78", 2, .15), revoque("f4e0c0", "fff4dc", 3, .1), liso("e8b040", .3, .9)
    caja(0, 15, 3.0, 6.6, 3, 6.0, ig, .04)
    caja(0, 13.4, 6.3, 3.0, .2, .8, ig, .04)
    luz = liso("ffc870", .4, emite=3.2)
    for s in (-1, 1):
        caja(s * 2.75, 13.9, 3.6, 1.5, 1.6, 7.2, ig, .04)
        caja(s * 2.75, 13.9, 7.25, 1.75, 1.8, .2, ig2, .03)
        for z, a in ((8.1, 1.3), (9.6, 1.0)):
            for dx in (-1, 1):
                for dy in (-1, 1):
                    caja(s * 2.75 + dx * a * .42, 13.9 + dy * a * .42, z, .2 * a, .2 * a, 1.45, ig2, .02)
            caja(s * 2.75, 13.9, z + .76, a + .12, a + .12, .14, ig, .02)
            bola(s * 2.75, 13.9, z - .05, .28 * a, oro)
        bola(s * 2.75, 13.9, 10.45, .5, liso("2a7a90", .35, barniz=.4), (1, 1, 1.1))
        caja(s * 2.75, 13.9, 11.25, .05, .05, .5, oro, 0)
        caja(s * 2.75, 13.9, 11.3, .26, .05, .05, oro, 0)
        caja(s * 2.75, 13.05, 4.6, .5, .1, 1.0, luz, .02)
        for z in (1.6, 3.2):
            caja(s * 1.6, 13.45, z, .3, .16, 1.3, ig2, .02)
    caja(0, 13.42, 1.5, 1.5, .1, 3.0, madera("4a2414", "8a5030", "z"), .02)
    cil(0, 13.4, 3.0, .75, .12, madera("4a2414", "8a5030", "z"), (math.pi / 2, 0, 0), 0)
    aro(0, 13.36, 3.0, .85, .1, ig2, (math.pi / 2, 0, 0))
    cil(0, 13.4, 4.9, .55, .1, luz, (math.pi / 2, 0, 0), 0)
    aro(0, 13.35, 4.9, .6, .08, ig2, (math.pi / 2, 0, 0))
    # quiosco
    hi, kx, ky = liso("1c4a3c", .35, .5), 0, 6.4
    n = 8
    cil(kx, ky, .35, 1.75, .7, ig2, n=n)
    cil(kx, ky, .72, 1.85, .08, ig, n=n)
    for k in range(n):
        q = 2 * math.pi * (k + .5) / n
        x, y = kx + 1.6 * math.cos(q), ky + 1.6 * math.sin(q)
        cil(x, y, 1.9, .05, 2.4, hi, n=16)
        q2 = 2 * math.pi * (k + 1.5) / n
        x2, y2 = kx + 1.6 * math.cos(q2), ky + 1.6 * math.sin(q2)
        if k != 5:
            for z in (1.05, 1.5):
                caño([(x, y, z), (x2, y2, z)], .02, hi)
            for w in range(1, 7):
                u = w / 7
                cil(x + (x2 - x) * u, y + (y2 - y) * u, 1.27, .011, .46, hi, n=8, bisel=0)
        am = [(x + (x2 - x) * u, y + (y2 - y) * u, 3.1 - .28 * (1 - (2 * u - 1) ** 2) ** .5 + .0) for u in [w / 12 for w in range(13)]]
        caño([(a, b, 3.1 - (3.1 - c) * -1 - .3) for a, b, c in am], .022, hi)
    torno([(2.05, 0), (2.0, .08), (1.2, .55), (.35, .98), (.3, 1.2), (.0, 1.3)], liso("c84030", .4, barniz=.3), (kx, ky, 3.08), (0, 0, math.pi / 8), 8)
    bola(kx, ky, 4.5, .1, oro)
    punto((kx, ky - .3, 2.6), 120, "ffc070", .15)
    bola(kx, ky, 2.75, .13, liso("ffe0a0", .3, emite=9))
    # papel picado: cada banderín con dibujo calado
    pap = [liso(c, .7, emite=.28) for c in ("f0307a", "f88a20", "20b0c0", "8a40c0", "f8d020", "38b050")]

    def banderin(x, y, z, a, h, m, sem):
        hu = []
        for i in range(5):
            for j in range(2):
                if (i + j + sem) % 5 != 4:
                    q = a * .07
                    cx, cy = -a / 2 + a * (.14 + .18 * i), h * (.2 if j == 0 else .8)
                    hu.append([(cx + q * math.cos(w * 1.571), cy + q * math.sin(w * 1.571)) for w in range(4)])
        for w in range(8):
            ang = w * math.pi / 4 + .39
            r0, r1 = a * .09, a * .2
            hu.append([(r0 * math.cos(ang), h * .5 + r0 * math.sin(ang)), (.8 * r1 * math.cos(ang - .24), h * .5 + .8 * r1 * math.sin(ang - .24)), (r1 * math.cos(ang), h * .5 + r1 * math.sin(ang)), (.8 * r1 * math.cos(ang + .24), h * .5 + .8 * r1 * math.sin(ang + .24))])
        pts = [(-a / 2, h), (-a / 2, .03)] + [(-a / 2 + a * w / 12, 0 if w % 2 else .035) for w in range(1, 12)] + [(a / 2, .03), (a / 2, h)]
        o = silueta(pts, .002, m, 0, hu)
        o.location = (x, y, z - h)
        o.rotation_euler = (o.rotation_euler[0] + rnd.uniform(-.12, .12), rnd.uniform(-.04, .04), rnd.uniform(-.1, .1))
        return o
    for f_, (y, z, cae) in enumerate(((-2.0, 4.15, .3), (-.6, 4.45, .36), (.9, 4.85, .4), (2.6, 5.4, .45))):
        an = 2.3 + .55 * f_
        p = [(-an + 2 * an * q / 40, y, z - cae * math.sin(math.pi * q / 40)) for q in range(41)]
        caño(p, .005, liso("f8f0e0", .8))
        m_ = int(2 * an / .5)
        for q in range(m_):
            u = (q + .5) / m_
            banderin(-an + 2 * an * u, y, z - cae * math.sin(math.pi * u) - .01, .44, .36, pap[(q + f_ * 2) % 6], q)
    bombitas((-3, 3.6, 5.0), (3, 3.6, 5.0), .5, 13, "ffd890", 5, 0)
    # portales a los costados
    for s in (-1, 1):
        m = revoque(*(("e0603a", "f07a50") if s < 0 else ("2a8aa8", "40a4c0")), 2.4, .25)
        x = s * 3.35
        caja(x, 3.4, 4.0, 1.5, 9, 2.6, m, .02)
        for k in range(5):
            y = -.6 + k * 1.9
            caja(s * 2.68, y, 1.35, .28, .28, 2.7, ig2, .03)
            caja(s * 2.68, y, .12, .38, .38, .24, ig, .02)
            caja(s * 2.68, y, 2.62, .38, .38, .12, ig, .02)
            if k < 4:
                pts = [(s * 2.68, y + .95 + .8 * math.cos(q), 2.0 + .75 * math.sin(q)) for q in [w * math.pi / 14 for w in range(15)]]
                caño(pts, .1, m)
                caja(s * 2.66, y + .95, 3.9, .1, .7, 1.2, ig2, .02)
                caja(s * 2.6, y + .95, 3.9, .08, .52, 1.02, liso("ffcf80", .4, emite=1.6), .01)
        caja(s * 3.9, 3.4, 1.4, .1, 9, 2.8, m, 0)
        caja(s * 2.68, 3.4, 5.3, .5, 9.2, .14, ig2, .02)
        punto((s * 3.1, 1.2, 2.4), 30, "ffb868", .1)
        for q in range(26):
            cil(s * 2.62, -.9 + q * .36, 5.42, .09, .5, revoque("a8482c", "c86a44", 6, .4), (0, s * 1.3, 0), n=12, bisel=0)
    ver = [liso(c, .7) for c in ("3a7a34", "56a040", "2c6030")]
    ma = hojas(200, .24, .09, ver, 5)
    fl = [liso(c, .6) for c in ("ff7a10", "ffa820", "ff9018")]
    for q, (x, y, s) in enumerate(((-1.78, .1, 1.15), (1.82, .3, 1.15), (-1.95, 2.2, 1), (1.95, 2.4, 1))):
        torno([(.12, 0), (.17, .26), (.19, .26), (.19, .32), (.15, .32)], liso(("2a60b0", "e8a020")[q % 2], .4, barniz=.4), (x, y, 0), esc=s)
        copia(ma, (x, y, .52 * s), s, (0, 0, q))
        for w in range(34):
            bola(x + rnd.gauss(0, .13) * s, y - rnd.uniform(-.1, .24) * s, (.56 + rnd.uniform(-.14, .2)) * s, .036, fl[w % 3])
    guitarra((1.42, -1.25, .56), "acustica", "d88a3a", 1.42, (math.radians(-11), 0, math.radians(-18)))
    # sombrero charro sobre un banquito
    cil(-1.42, -1.2, .46, .24, .05, madera("5a3018", "a86a38", "x", .5, .3), n=40)
    for k in range(4):
        q = k * math.pi / 2 + .5
        caño([(-1.42 + .15 * math.cos(q), -1.2 + .15 * math.sin(q), .44), (-1.42 + .22 * math.cos(q), -1.2 + .22 * math.sin(q), .02)], .02, madera("5a3018", "a86a38", "z", .5, .3))
    so = tela("1c1830", "2a2444", 90)
    torno([(.0, .3), (.045, .3), (.09, .26), (.115, .14), (.135, .05), (.2, .015), (.33, .0), (.42, .06), (.445, .115), (.43, .118), (.33, .03), (.2, .045), (.15, .06)][::-1], so, (-1.42, -1.2, .5))
    aro(-1.42, -1.2, .615, .437, .012, oro)
    aro(-1.42, -1.2, .56, .137, .014, oro)
    for w in range(18):
        q = w * math.pi / 9
        bola(-1.42 + .31 * math.cos(q), -1.2 + .31 * math.sin(q), .525, .016, oro)
    area((0, -5.6, 4.6), (0, 0, 1.2), 300, 3.6, "ffd8c0", None, False)
    sol((66, 0, 200), 1.6, "ff9a70", .03)
    camara(-5.6, 1.42, 1.85, 71)


def radio():
    """cabina de radio: cartel AL AIRE, micrófonos, consola y vinilos"""
    caja(0, -2.5, -.05, 7, 8, .1, madera("5a4636", "a08468", "y", .35, .4), 0)
    az, bor = "1c3a4e", madera("7a4420", "c8854a", "z", .4, .3)
    # paneles acústicos en cuña
    cu = [tela(a, b, 60) for a, b in (("2a7a90", "3490a8"), ("e06038", "f07a4c"), ("f0b440", "f8c85c"))]
    caja(0, .18, 2.6, 6, .1, 5.4, liso("12242e", .8), 0)
    for i in range(-3, 4):
        for j in range(6):
            x, z = i * .82, .42 + j * .86
            if abs(x) < 1.5 and 1.3 < z < 3.3:
                continue
            m = cu[0] if (i * 2 + j) % 5 else cu[1 + (i + j) % 2]
            for k in range(6):
                d = -.41 + (k + .5) * .1367
                if (i + j) % 2:
                    caja(x + d, .1, z, .096, .096, .8, m, .004, (0, 0, math.pi / 4))
                else:
                    caja(x, .1, z + d, .8, .096, .096, m, .004, (math.pi / 4, 0, 0))
    # ventana a la sala de control
    caja(0, .08, 2.3, 2.95, .16, 1.75, bor, .03)
    caja(0, .06, 2.3, 2.7, .16, 1.5, liso("0a1016", .1), 0)
    caja(0, .5, 1.95, 2.7, .02, .8, liso("0e161e", .4), 0)
    for k in range(7):
        for j in range(4):
            bola(-1.15 + k * .38, -.03, 1.72 + j * .1, .013, liso(("40ff80", "40ff80", "ffd040", "ff4040")[j], .3, emite=6 if (k * 3 + j * 5) % 7 < 5 - j else .2))
    for k, (x, c) in enumerate(((-.85, "50c8ff"), (0, "ff9a40"), (.85, "50c8ff"))):
        caja(x, -.03, 2.56, .7, .01, .46, liso("06121a", .2, emite=.2), .01)
        for q in range(16):
            h = .04 + .32 * abs(math.sin(q * 1.1 + k * 2) * math.cos(q * .4 + k))
            caja(x - .3 + q * .04, -.04, 2.36 + h / 2, .026, .006, h, liso(c, .3, emite=4), 0)
    # cartel
    ro = liso("f01808", .3, emite=1.5)
    caja(0, -.04, 3.72, 2.0, .26, .62, liso("1a1a1e", .35, .4), .04)
    caja(0, -.18, 3.72, 1.84, .03, .48, ro, .02)
    letrero("AL AIRE", 0, -.205, 3.715, .36, liso("fff4ea", .3, emite=5), .008, fuente="/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf")
    punto((0, -.7, 3.7), 40, "ff5038", .2)
    # mesa curva con consola
    t = madera("6a3a1a", "b87840", "x", .35, .4)
    pts = [(1.72 * math.cos(q), -.95 + .55 * math.sin(q)) for q in [math.pi + k * math.pi / 40 for k in range(41)]]
    v = [(x, y, z) for z in (.93, 1.0) for x, y in [(-1.72, -.35), (1.72, -.35)] + pts[::-1]]
    n = len(v) // 2
    f = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)]
    me = bpy.data.meshes.new("me")
    me.from_pydata(v, [], f)
    pone(objeto("me", me, (0, 0, 0), (0, 0, 0)), t, .015)
    for k in range(34):
        q = math.pi + (k + .5) * math.pi / 34
        caja(1.6 * math.cos(q), -.92 + .46 * math.sin(q), .47, .13, .05, .92, bor, .008, (0, 0, math.atan2(.46 * math.cos(q), -1.6 * math.sin(q))))
    con = [caja(0, 0, .05, .95, .42, .08, liso("22262c", .35, .5), .02)]
    for k in range(10):
        con.append(caja(-.4 + k * .088, -.06, .095, .008, .24, .004, liso("0a0a0c", .5), 0))
        con.append(caja(-.4 + k * .088, -.13 + .16 * abs(math.sin(k * 1.7)), .105, .036, .05, .022, liso("f0f0f0", .4), .004))
        for j in range(2):
            con.append(cil(-.4 + k * .088, .1 + j * .06, .1, .014, .025, liso(("ff6a3a", "40b8ff", "ffd040")[(k + j) % 3], .4), n=14))
    grupo(con, (0, -.95, 1.0), 1, (.12, 0, 0))
    # micrófonos con brazo y auriculares
    neg, cro = liso("16181c", .35, .5), liso("d0d4d8", .18, 1)
    for s in (-1, 1):
        x = s * 1.05
        cil(x + s * .35, -.6, 1.04, .05, .08, neg)
        caño([(x + s * .35, -.6, 1.04), (x + s * .38, -.6, 1.62), (x + s * .02, -.95, 1.92), (x, -1.02, 1.72)], .016, neg)
        mi = [cil(0, 0, 0, .062, .15, cro, n=32, bisel=.01), torno([(.062, 0), (.066, .03), (.055, .09), (.02, .125), (0, .13)], liso("8a9096", .5, .8), (0, 0, .075)), aro(0, 0, .07, .064, .007, neg), cil(0, 0, -.1, .045, .06, neg)]
        for w in range(7):
            mi.append(aro(0, 0, .085 + w * .016, .066 - .003 * w * w * .3, .0025, neg))
        grupo(mi, (x, -1.03, 1.56), 1.25, (math.radians(155), 0, 0))
        aro(x, -1.03, 1.56, .12, .006, neg, (0, math.pi / 2, .3))
    au = [aro(0, 0, .0, .13, .012, neg, (math.pi / 2, 0, 0))]
    for s in (-1, 1):
        au.append(cil(s * .13, 0, -.04, .058, .05, liso("e0502c", .4), (0, math.pi / 2, 0), .012))
        au.append(cil(s * .1, 0, -.04, .055, .03, neg, (0, math.pi / 2, 0), .012))
    grupo(au, (-.75, -1.16, 1.07), 1.15, (-1.25, 0, .5))
    for x, c in ((.78, "f8f4ec"),):
        torno([(0, 0), (.045, 0), (.052, .1), (.046, .1), (.042, .012), (0, .012)], liso(c, .3, barniz=.6), (x, -1.2, 1.0))
        aro(x + .06, -1.2, 1.05, .03, .009, liso(c, .3, barniz=.6), (math.pi / 2, 0, 0))
    # laterales: estante con vinilos y tocadiscos
    mad = madera("4a2812", "96602e", "x", .4, .3)
    for s in (-1, 1):
        caja(s * 2.5, -2, 2.6, .1, 8, 5.4, tela("1a4a5a", "226070", 60), 0)
        for z in (.05, .62, 1.19):
            caja(s * 2.1, -.75, z, .66, 1.35, .05, mad, .008)
        for y in (-1.42, -.08):
            caja(s * 2.1, y, .62, .66, .05, 1.2, mad, .008)
        rnd = random.Random(int(5 + s))
        y = -1.36
        while y < -.16:
            w = rnd.uniform(.012, .03)
            for z in (.08, .65):
                caja(s * 2.08, y, z + .22, .5, w, .44, liso(rnd.choice(("d84030", "f0b030", "3080a0", "f0e8d8", "50a060", "7a4a90", "20242c", "e87a90")), .5), .002)
            y += w + .003
    toc = [caja(0, 0, .06, .56, .44, .12, madera("5a3018", "a86a38", "x", .3, .5), .015), cil(-.05, 0, .14, .19, .03, cro, n=48), cil(-.05, 0, .16, .185, .008, liso("0a0a0c", .18, barniz=.8), n=60), cil(-.05, 0, .166, .06, .004, liso("ff7a30", .5), n=32),
           caño([(.2, .14, .17), (.2, .14, .21), (.14, -.02, .2), (.06, -.08, .175)], .008, cro), cil(.2, .14, .15, .03, .05, cro)]
    grupo(toc, (-2.02, -.8, 1.215), 1, (0, 0, .15))
    ra = [caja(0, 0, .2, .52, .2, .4, liso("e8dcc0", .4, barniz=.4), .07), cil(-.11, -.1, .21, .12, .03, liso("8a5a34", .6), (math.pi / 2, 0, 0)), cil(.14, -.1, .27, .07, .03, liso("ffd070", .3, emite=2.5), (math.pi / 2, 0, 0)), cil(.14, -.1, .11, .035, .05, cro, (math.pi / 2, 0, 0))]
    grupo(ra, (2.04, -.85, 1.215), 1, (0, 0, -.3))
    guitarra((1.5, -1.9, .55), "acustica", "d89a50", 1.38, (math.radians(-9), 0, math.radians(-18)))
    guitarra((-1.52, -1.95, .55), "electrica", "f0e4c8", 1.38, (math.radians(-9), 0, math.radians(18)))
    maceta(-2.0, -2.8, .9, 3) if False else None
    for x in (-1.3, 0, 1.3):
        cil(x, -1.8, 4.86, .13, .1, neg)
        foco((x, -1.8, 4.8), (x * .8, -1.0, 1.0), 330, 62, "ffe2bc", .7, .1)
    caja(0, -2.5, 5.0, 6, 8, .1, liso("2c4656", .8), 0)
    area((0, -5.6, 4.2), (0, 0, 1.6), 520, 3.2, "ffe9d2", None, False)
    area((0, -2.6, 4.85), (0, -2.6, 0), 120, 2.6, "ffe2c0", None, False)
    cielo("c8d8ff", .3)
    camara(-5.6, 1.5, 1.8, 71)


def egipto():
    """sala de un templo egipcio con columnas pintadas y tesoro dorado"""
    are = revoque("b48a54", "dcb478", 2.2, .5)
    terreno(lambda x, y: .05 * ruido(x * .7, y * .7, 4, 3) + .22 * smooth((abs(x) - 1.5) * 1.1) * (.6 + .5 * ruido(x, y * .5, 2, 3)) - .02, -5, 5, -6, 3, 120, are)
    pie, pie2 = revoque("a87c4c", "cc9f68", 2.6, .4), revoque("8a6238", "ac8250", 3, .4)
    oro, azu, roj, ver, neg = liso("e8b030", .22, 1), liso("1c4aa8", .45), liso("b8301c", .5), liso("1c8a78", .5), liso("1a1410", .7)
    for i in range(-3, 4):
        for j in range(7):
            caja(i * .92 + (j % 2) * .46, .3, .4 + j * .82, .9, .3, .8, pie, .02)
    # portal con luz y disco alado
    # por la puerta se ven las pirámides al atardecer
    m, nt, b = nuevo("ocaso")
    tc, sx = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sx.inputs[0])
    r_ = rampa(nt, sx.outputs["Z"], [(0, "ffd890"), (.4, "ffb45c"), (.75, "e8745a"), (1, "9a4a7a")])
    nt.links.new(r_.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 1.35
    b.inputs["Base Color"].default_value = rgb("000000")
    caja(0, .14, 1.35, 1.3, .04, 2.7, m, 0)
    cil(-.22, .115, 1.42, .17, .01, liso("fff0c0", .8, emite=3), (math.pi / 2, 0, 0), 0, n=48)
    for k, (x, a, h, c1, c2) in enumerate(((.3, .62, .98, "c06a3c", "7a3a34"), (-.42, .46, .7, "b86440", "70343a"), (.02, .3, .46, "a85a42", "66303a"))):
        for (x0, x1), c in (((x - a, x + a * .3), c1), ((x + a * .3, x + a), c2)):
            me = bpy.data.meshes.new("pir")
            me.from_pydata([(max(-.65, x0), 0, .3), (min(.65, x1), 0, .3), (x, 0, .3 + h)], [], [(0, 1, 2)])
            pone(objeto("pir", me, (0, .108 - .004 * k, 0), (0, 0, 0)), liso(c, .9, emite=.6))
    caja(0, .09, .2, 1.3, .02, .42, liso("d8904c", .9, emite=.5), 0)
    punto((0, -.4, 1.4), 46, "ffb868", .4)
    for s in (-1, 1):
        caja(s * .86, .06, 1.5, .42, .34, 3.0, pie2, .02)
        for k in range(9):
            caja(s * .86, -.12, .25 + k * .31, .3, .02, .06, (azu, oro, roj)[k % 3], .003)
    caja(0, .06, 3.05, 2.5, .36, .5, pie2, .02)
    torno([(0, 0)], oro) if False else None
    for k in range(17):
        caja(-1.28 + k * .16, -.16, 3.42, .13, .16, .3, (azu, roj, oro, ver)[k % 4], .02, (-.35, 0, 0))
    caja(0, -.1, 3.6, 2.9, .5, .1, oro, .02)
    cil(0, -.16, 3.06, .19, .05, liso("f0701c", .35, barniz=.6), (math.pi / 2, 0, 0))
    aro(0, -.18, 3.06, .2, .018, oro, (math.pi / 2, 0, 0))
    for s in (-1, 1):
        for f, (c, l) in enumerate(((azu, .92), (oro, .74), (ver, .56))):
            for k in range(9):
                u = (k + .5) / 9
                caja(s * (.22 + l * u), -.15 - f * .012, 3.13 - f * .055 - .05 * u, l / 9 - .008, .02, .1, c, .004, (0, s * .12, 0))
    # columnas con capitel de loto y bandas
    for (x, y) in ((-1.98, -.75), (1.98, -.75), (-2.12, -2.55), (2.12, -2.55)):
        r = .36
        cil(x, y, .1, r * 1.25, .2, pie2, n=40)
        cil(x, y, 1.75, r, 3.3, pie, n=48, r2=r * .9)
        for k, z in enumerate((.35, .5, 1.25, 1.4, 2.35, 2.5, 3.1, 3.2)):
            cil(x, y, z, r * 1.012, .07, (azu, oro, roj, ver)[k % 4], n=48, bisel=.004)
        for k in range(12):
            q = k * math.pi / 6
            if math.sin(q) > .3:
                continue
            px, py = x + r * 1.0 * math.cos(q), y + r * 1.0 * math.sin(q)
            for z, t in ((.88, k), (1.85, k + 1), (2.8, k + 2)):
                g = t % 4
                if g == 0:
                    bola(px, py, z, .055, neg, (1, 1, .75))
                    bola(px * 1.0, py - .012, z, .028, oro)
                elif g == 1:
                    caja(px, py, z, .02, .02, .22, neg, .003, (0, 0, q))
                    caja(px, py, z + .07, .02, .1, .02, neg, .003, (0, 0, q))
                elif g == 2:
                    aro(px, py, z + .06, .04, .011, roj, (0, math.pi / 2, q))
                    caja(px, py, z - .06, .02, .02, .15, roj, .003, (0, 0, q))
                else:
                    for w in range(3):
                        caja(px, py, z - .06 + w * .06, .016, .13, .018, azu, .003, (0, 0, q))
        torno([(r * .9, 0), (r * 1.0, .1), (r * 1.45, .5), (r * 1.72, .72), (r * 1.66, .76)], ver, (x, y, 3.4))
        for k in range(16):
            q = k * math.pi / 8
            caño([(x + r * 1.0 * math.cos(q), y + r * math.sin(q), 3.5), (x + r * 1.42 * math.cos(q), y + r * 1.42 * math.sin(q), 3.87), (x + r * 1.74 * math.cos(q), y + r * 1.74 * math.sin(q), 4.13)], .022, (oro, roj)[k % 2])
        caja(x, y, 4.3, .8, .8, .3, pie2, .02)
    for y in (-.75, -2.55):
        caja(0, y, 4.68, 5.6, .72, .46, pie, .02)
        for k in range(26):
            caja(-2.5 + k * .2, y - .37, 4.68, .1, .02, .22, (azu, oro, roj, ver)[k % 4], .004)
        caja(0, y - .37, 4.86, 5.6, .03, .04, oro, 0)
    # estatuas de gatos sobre pedestal
    ng = liso("14141a", .18, .3, barniz=1)
    for s in (-1, 1):
        x, y = s * 1.28, -.55
        caja(x, y, .2, .46, .5, .4, pie2, .02)
        caja(x, y - .255, .2, .36, .01, .26, azu, .004)
        pz = [bola(0, .05, .22, .16, ng, (.95, 1.2, 1.25)), bola(0, -.06, .4, .11, ng, (.95, .9, 1.7)), bola(0, -.12, .65, .1, ng, (.95, 1.05, .9)), bola(0, -.21, .625, .045, ng, (1, 1, .8))]
        for d in (-1, 1):
            pz += [cil(d * .06, -.17, .19, .035, .38, ng, n=16), bola(d * .06, -.21, .025, .045, ng, (1, 1.5, .6)), cil(d * .055, -.1, .765, .035, .1, ng, (0, d * .12, 0), 0, .004, 4), bola(d * .04, -.2, .67, .015, oro)]
        pz += [aro(0, -.09, .54, .083, .014, oro, (.15, 0, 0)), aro(d * .06, -.1, .73, .02, .004, oro, (0, math.pi / 2, 0))]
        grupo(pz, (x, y, .4), 1.25, (0, 0, -s * .3))
    # cofre con trompetas, vasijas y guitarra
    co = liso("b8862c", .3, .7)
    cof = [caja(0, 0, .22, .8, .46, .42, co, .02), caja(0, .2, .56, .82, .04, .46, co, .02, (-.3, 0, 0))]
    for k in range(7):
        cof.append(caja(-.33 + k * .11, -.236, .22, .06, .012, .32, (azu, roj, ver)[k % 3], .004))
    rnd = random.Random(118)
    for _ in range(60):
        cof.append(cil(rnd.uniform(-.34, .34), rnd.uniform(-.18, .16), .43 + rnd.uniform(0, .07), .04, .012, oro, (rnd.uniform(-.8, .8), rnd.uniform(-.8, .8), 0), .002, n=18))
    grupo(cof, (-1.42, -1.55, .06), 1, (0, 0, .35))
    pla = liso("e6e8ee", .16, 1)
    for k, (m, a) in enumerate(((pla, .5), (oro, .78))):
        torno([(.02, 0), (.016, .02), (.017, .6), (.03, .78), (.07, .92), (.11, .98), (.112, .985)], m, (-1.5 + k * .1, -1.62, .42), (math.radians(20), a - .95, 0))
    for x, y, s, c, d in ((1.72, -1.5, 1.0, "3a7a8a", "54a0b0"), (1.95, -1.15, 1.25, "b06a34", "d08a4c")):
        torno([(.06, 0), (.11, .04), (.19, .2), (.2, .34), (.13, .5), (.07, .58), (.08, .66), (.11, .68)], revoque(c, d, 7, .2), (x, y, .08), esc=s)
        aro(x, y, .08 + .3 * s, .2 * s, .012, oro)
    guitarra((1.34, -1.85, .6), "acustica", "d89a50", 1.36, (math.radians(-11), 0, math.radians(-18)))
    for s in (-1, 1):
        antorcha(s * 1.55, -1.02, 2.1, 1.25, 44)
        antorcha(s * 1.6, -2.98, 2.3, 1.25, 26)
    # haz de sol desde el techo
    foco((-1.3, -1.2, 6.4), (.4, -1.0, 0), 1500, 20, "ffe0a0", .3, .05)
    area((0, -5.7, 4.4), (0, 0, 1.5), 300, 3.4, "ffd8a8", None, False)
    niebla(.022, "ffd8a0", ((0, -2.2, 2.6), (5.4, 6.0, 5.2)))
    cielo("ffc080", .22)
    camara(-5.7, 1.45, 1.8, 71)


def tokio():
    """callecita de Tokio de noche, con faroles rojos y neones en el asfalto mojado"""
    cielo_degrade([(0, "5a3a78"), (.25, "2a1c50"), (1, "080a22")], .8)
    rnd = random.Random(119)
    m, nt, b = nuevo("mojado")
    b.inputs["Base Color"].default_value = rgb("1c1e2a")
    b.inputs["Coat Weight"].default_value = .8
    t = textura(nt, "ShaderNodeTexNoise", 1.1, Detail=5, Roughness=.55)
    r_ = rampa(nt, t.outputs["Fac"], [(0, "0a0a0a"), (.46, "101010"), (.58, "707070"), (1, "909090")])
    nt.links.new(r_.outputs["Color"], b.inputs["Roughness"])
    t2 = textura(nt, "ShaderNodeTexNoise", 60, Detail=3)
    relieve(nt, b, t2.outputs["Fac"], .12, .004)
    caja(0, 4, -.05, 12, 24, .1, m, 0)
    cjk = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"
    neg = liso("14141a", .5, .3)
    fach = [revoque(a, b_, 3, .2) for a, b_ in (("3a3444", "4c4458"), ("2c3a48", "3c4c5c"), ("4a3430", "5c4440"))]
    mad = madera("3a1e10", "7a4626", "z", .5, .2)
    lu = [liso(c, .4, emite=e) for c, e in (("ffc878", 1.5), ("ffe4b0", 1.3), ("a8d8ff", 1.1))]
    for s in (-1, 1):
        y = -3.2
        for k in range(6):
            a, h = 2.1 + .3 * (k % 2), 5.6 + 1.3 * ((k * 2 + (s > 0)) % 3)
            x = s * 3.3
            caja(x, y + a / 2, h / 2, 2.6, a - .04, h, fach[(k + (s > 0)) % 3], .015)
            f_ = s * 2.0
            # local iluminado con celosía y cortinita (noren)
            caja(f_ + s * .02, y + a / 2, 1.12, .06, a * .82, 1.9, lu[(k + (s > 0)) % 2], 0)
            for q in range(7):
                caja(f_ - s * .03, y + a * (.12 + .127 * q), 1.12, .04, .04, 1.9, mad, .004)
            for z in (.2, .75, 2.1):
                caja(f_ - s * .03, y + a / 2, z, .05, a * .84, .05, mad, .004)
            caja(f_ - s * .22, y + a / 2, 2.36, .5, a * .92, .07, mad, .01, (0, s * .22, 0))
            tl = tela(("1c3a7a", "a02430", "2a5a48")[(k + (s > 0) * 2) % 3], None, 80)
            for q in range(4):
                caja(f_ - s * .16, y + a * (.3 + .135 * q), 1.92, .012, a * .125, .42, tl, .002, (0, rnd.uniform(-.06, .06), 0))
            # ventanas altas
            for z in (3.4, 4.6, 5.8):
                if z < h - .5:
                    for q in (.28, .72):
                        caja(f_ - s * .0, y + a * q, z, .08, .62, .72, lu[rnd.randrange(3)] if rnd.random() < .7 else liso("20283a", .15), .01)
                        caja(f_ - s * .05, y + a * q, z, .03, .04, .72, neg, 0)
            y += a
    # carteles verticales de neón
    tx = (("音楽", "ff3a6a", -1, -1.1, 3.5), ("ギター", "30d8ff", 1, -.3, 3.65), ("ラーメン", "ffb020", -1, 1.4, 3.8), ("酒場", "ff5a2a", 1, 2.2, 3.7), ("カラオケ", "c060ff", -1, 3.9, 4.0), ("寿司", "50ff90", 1, 4.7, 4.1), ("楽器", "ffe040", 1, 7.0, 4.4))
    for q, (w, c, s, y, z) in enumerate(tx):
        n = len(w)
        al = .42 * n + .16
        x = s * 1.62
        caja(x, y, z, .56, .14, al, liso("0e0e16", .3, .3), .03)
        e = liso(c, .3, emite=5)
        for dx in (-.26, .26):
            caja(x + dx, y - .08, z, .018, .018, al - .04, e, 0)
        for dz in (-1, 1):
            caja(x, y - .08, z + dz * (al / 2 - .02), .52, .018, .018, e, 0)
        for k, ch in enumerate(w):
            letrero(ch, x, y - .085, z + al / 2 - .29 - k * .42, .36, liso(c if q % 2 else "fff4e8", .3, emite=6), .004, fuente=cjk)
        punto((x - s * .3, y - .4, z), 26, c, .2)
        for dz in (-.3, .3):
            caja(s * 1.94, y, z + dz, .2, .03, .03, neg, 0)
    # faroles rojos
    roj, ne = liso("e82818", .5, emite=1.3), liso("120c0a", .5)
    pf = [(.075 + .085 * math.sin(math.pi * u / 24) ** .8 + .005 * (u % 2), .4 * u / 24) for u in range(25)]
    lan = torno(pf, roj, (0, -90, 0), n=32)
    for s in (-1, 1):
        for k in range(8):
            y, z = -1.9 + k * 1.25, 2.42 + .02 * k
            x = s * 1.42
            copia(lan, (x, y, z))
            for dz in (0, .4):
                cil(x, y, z + dz, .08, .04, ne, n=20)
            caño([(x, y, z + .42), (x, y, z + .62)], .006, ne)
            letrero("音", x, y - .168, z + .2, .17, ne, .002, fuente=cjk)
            if k < 5:
                punto((x, y - .1, z - .15), 13, "ff6030", .12)
        caño([(s * 1.42, -2.2, 3.05), (s * 1.42, 8, 3.2)], .01, ne)
    for y, z in ((1.0, 4.9), (3.2, 5.4), (6, 5.9)):
        for q in range(3):
            caño([(-2 + 4 * w / 16, y + q * .1, z + q * .13 - .34 * math.sin(math.pi * w / 16)) for w in range(17)], .009, ne)
    # torre al fondo
    tor = liso("ff6a28", .4, emite=1.6)
    for q in range(16):
        u, u1 = q / 16, (q + 1) / 16
        a0, a1 = 2.0 * (1 - u) ** 1.9 + .1, 2.0 * (1 - u1) ** 1.9 + .1
        z0, z1 = 15 * u, 15 * u1
        for s in (-1, 1):
            caño([(s * a0, 32, z0), (s * a1, 32, z1)], .1, tor)
            caño([(s * a0, 32, z0), (-s * a1, 32, z1)], .045, tor)
        caño([(-a1, 32, z1), (a1, 32, z1)], .055, tor)
    caja(0, 32, 8.1, 1.5, 1, .55, liso("fff0d8", .4, emite=2.4), .05)
    cil(0, 32, 16.6, .07, 3.2, tor, n=10)
    for x, h in ((-4.6, 11), (4.4, 12.5), (-8, 13), (8, 10.5), (-2.6, 7.6), (2.7, 8.4)):
        caja(x, 36, h / 2, 2.1, 1, h, liso("171c38", .6), 0)
        for _ in range(26):
            caja(x + rnd.uniform(-.85, .85), 35.45, rnd.uniform(3, h - .4), .16, .02, .24, lu[rnd.randrange(3)], 0)
    # paraguas transparente, bicicleta y guitarras
    hi = liso("d8dce4", .2, 1)
    bi = []
    for x in (-.52, .52):
        bi += [aro(x, 0, .34, .32, .022, liso("0c0c10", .6), (math.pi / 2, 0, 0)), aro(x, 0, .34, .295, .008, hi, (math.pi / 2, 0, 0))]
        for q in range(12):
            bi.append(caño([(x, 0, .34), (x + .29 * math.cos(q * .5236), 0, .34 + .29 * math.sin(q * .5236))], .003, hi))
    az = liso("20b8c0", .25, .3, barniz=1)
    for p0, p1 in (((-.52, .34), (-.2, .82)), ((-.2, .82), (-.08, .32)), ((-.52, .34), (-.08, .32)), ((-.08, .32), (.38, .78)), ((-.2, .76), (.38, .84)), ((.52, .34), (.36, .92))):
        bi.append(caño([(p0[0], 0, p0[1]), (p1[0], 0, p1[1])], .02, az))
    bi += [caja(-.21, 0, .9, .22, .12, .05, liso("4a2a18", .5), .025), caño([(.36, -.24, .98), (.35, 0, .95), (.36, .24, .98)], .013, hi), cil(-.08, -.03, .32, .08, .02, hi, (math.pi / 2, 0, 0))]
    cj = madera("8a5a30", "c08a50", "x", .8, 0)
    bi += [caja(.6, 0, .86, .34, .3, .22, cj, .02)]
    grupo(bi, (-1.46, -.55, 0), 1, (0, 0, 1.15))
    guitarra((1.38, -1.35, .55), "electrica", "f03a5a", 1.42, (math.radians(-10), 0, math.radians(-17)))
    guitarra((1.72, -.75, .55), "acustica", "e0a860", 1.32, (math.radians(-9), 0, math.radians(-24)))
    area((0, -5.6, 4.4), (0, 0, 1.0), 210, 3.4, "ffd0c0", None, False)
    niebla(.007, "c090ff", ((0, 3, 3.4), (7, 18, 7)))
    camara(-5.6, 1.42, 1.85, 71)


def retro():
    """living de los años 70: empapelado de círculos, combinado y lámpara de lava"""
    piso_tablas(madera("5a3018", "b8743c", "y", .35, .4))
    # empapelado geométrico
    cre, nar, mar, mos = liso("f4e4c0", .8), liso("e8702a", .75), liso("8a3a1c", .8), liso("e8b030", .75)
    caja(0, .16, 2.6, 6, .1, 5.4, cre, 0)
    for i in range(-5, 6):
        for j in range(9):
            x, z = i * .62 + (j % 2) * .31, .55 + j * .56
            for k, (rr, m) in enumerate(((.29, nar), (.22, mos), (.15, mar), (.08, cre))):
                cil(x, .108 - k * .004, z, rr, .01, m, (math.pi / 2, 0, 0), 0, n=36)
    for s in (-1, 1):
        caja(s * 2.5, -2, 2.6, .1, 8, 5.4, liso("e07a34", .8), 0)
        for y in range(9):
            caja(s * 2.44, -5 + y * .62, 2.6, .02, .26, 5.4, liso("f0b448", .8), 0)
    caja(0, -2, 5.0, 6, 8, .1, liso("f8ecd4", .9), 0)
    zoc = madera("3a1c0c", "7a4422", "x", .4, .3)
    caja(0, .08, .1, 5, .06, .2, zoc, .01)
    # combinado de madera con tocadiscos
    te = madera("5a2a10", "b8682c", "x", .3, .6)
    cx, cy = 0, -.42
    caja(cx, cy, .72, 2.5, .6, .74, te, .02)
    caja(cx, cy - .29, .72, 2.4, .04, .64, liso("20120a", .6), .01)
    for s in (-1, 1):
        caja(s * .82, cy - .3, .72, .72, .04, .58, tela("c8a068", "a87c48", 160), .01)
        for k in range(12):
            caja(s * .82 - .33 + k * .06, cy - .325, .72, .02, .02, .58, te, .004)
    caja(0, cy - .305, .72, .84, .04, .58, te, .01)
    caja(0, cy - .33, .86, .64, .02, .2, liso("f8dca0", .3, emite=1.2), .01)
    for k in range(18):
        caja(-.29 + k * .034, cy - .343, .86, .003, .004, .06 if k % 3 else .12, liso("3a1c0c", .5), 0)
    caja(.1, cy - .346, .86, .008, .004, .17, liso("e02818", .4), 0)
    for k in range(4):
        cil(-.24 + k * .16, cy - .34, .58, .045, .05, liso("e8dcc0", .3, barniz=.5), (math.pi / 2, 0, 0), .006, n=24)
    for x in (-1.05, 1.05):
        for y in (-.2, .2):
            cil(x, cy + y, .17, .018, .36, te, (y * .4, x * .1, 0), r2=.032, n=16)
    pl = liso("d8d8dc", .25, .9)
    caja(-.5, cy, 1.13, .72, .48, .08, liso("2a1a10", .4, barniz=.4), .015)
    cil(-.56, cy, 1.185, .2, .025, pl, n=48)
    cil(-.56, cy, 1.2, .195, .008, liso("0a0a0c", .16, barniz=.9), n=60)
    cil(-.56, cy, 1.206, .065, .004, liso("e8702a", .4), n=32)
    caño([(-.22, cy + .15, 1.18), (-.22, cy + .15, 1.23), (-.28, cy - .02, 1.22), (-.42, cy - .08, 1.215)], .009, pl)
    # lámparas de lava, tele y teléfono
    for x, c, cb in ((.32, "ff5a1a", "ffb040"), (1.12, "e02a8a", "ff9ad0")):
        cro = liso("d8d8dc", .15, 1)
        torno([(.1, 0), (.055, .13), (.075, .17)], cro, (x, cy, 1.09))
        torno([(.075, 0), (.095, .1), (.05, .42)], liso(cb, .3, emite=1.6), (x, cy, 1.26))
        torno([(.053, 0), (.035, .1), (0, .1)], cro, (x, cy, 1.68))
        for q, (dx, z, rr) in enumerate(((.02, .1, .045), (-.02, .22, .034), (.012, .31, .022), (0, .02, .05))):
            bola(x + dx, cy - .075 + z * .08, 1.27 + z, rr, liso(c, .3, emite=3.2), (1, .5, 1.3))
        punto((x, cy - .25, 1.5), 9, c, .1)
    tv = [caja(0, 0, .22, .54, .36, .44, liso("f08030", .25, barniz=.9), .07), caja(-.06, -.17, .23, .36, .06, .32, liso("16181c", .3), .05), caja(-.06, -.2, .23, .31, .03, .27, liso("7ac8e8", .15, emite=.9, barniz=.6), .05)]
    for z in (.31, .22):
        tv.append(cil(.2, -.19, z, .03, .04, pl, (math.pi / 2, 0, 0), n=20))
    for s in (-1, 1):
        tv.append(caño([(0, .05, .43), (s * .22, .05, .78)], .006, pl))
        tv.append(bola(s * .22, .05, .78, .014, pl))
    grupo(tv, (.75, cy + .02, 1.09), 1, (0, 0, 0))
    # sillón y puf, helecho colgante, lámpara de arco
    tp, tp2 = tela("b83a1c", "d85a30", 60), tela("d8902c", "f0ac44", 60)
    si = [caja(0, 0, .34, .78, .74, .24, tp, .1), caja(0, .32, .7, .78, .2, .66, tp, .1, (-.16, 0, 0)), caja(0, -.05, .5, .56, .6, .16, tp2, .07)]
    for s in (-1, 1):
        si.append(caja(s * .42, -.02, .46, .18, .74, .4, tp, .08))
        for y in (-.28, .28):
            si.append(cil(s * .33, y, .1, .016, .22, te, r2=.028, n=14))
    grupo(si, (-1.85, -1.55, 0), 1.0, (0, 0, .75))
    cil(1.62, -1.65, .2, .32, .38, tp2, n=48, bisel=.08)
    for k in range(8):
        q = k * math.pi / 4
        caño([(1.62 + .325 * math.cos(q), -1.65 + .325 * math.sin(q), .05), (1.62 + .325 * math.cos(q), -1.65 + .325 * math.sin(q), .35)], .012, tp)
    cro = liso("d8d8dc", .15, 1)
    pa = [(2.15 - 1.75 * math.sin(q) * .85, -.75 - .15 * q, .1 + 3.35 * math.sin(min(q, 1.72)) ** .8 - (.35 * max(0, q - 1.3))) for q in [k * 1.9 / 24 for k in range(25)]]
    caño(pa, .02, cro)
    cil(2.15, -.75, .05, .2, .1, liso("f4f0e8", .2, barniz=.8), n=40)
    lx, ly, lz = pa[-1]
    torno([(.3, 0), (.28, .14), (.16, .25), (.03, .3)], liso("f0701c", .2, barniz=.9), (lx, ly, lz - .3))
    bola(lx, ly, lz - .22, .09, liso("ffe8b8", .3, emite=9))
    punto((lx, ly, lz - .42), 90, "ffd8a0", .15)
    alf = [cil(0, -2.6, .012 + .003 * k, rr, .012, liso(c, .95), n=72, bisel=.003) for k, (rr, c) in enumerate(((1.35, "8a3a1c"), (1.08, "e8702a"), (.8, "f0b448"), (.5, "f4e4c0"), (.22, "e8702a")))]
    ve = [liso(c, .55) for c in ("3a7a34", "56a040", "2c6030")]
    for x, z in ((-1.72, 3.6), (1.72, 3.75)):
        for q in range(3):
            caño([(x + .13 * math.cos(q * 2.1), -.5 + .13 * math.sin(q * 2.1), z), (x, -.5, z + .8), (x, -.5, 5)], .008, liso("e8d8b0", .9))
        torno([(.05, -.2), (.14, -.12), (.17, 0), (.15, 0)], liso("f4e4c0", .5), (x, -.5, z))
        rnd = random.Random(int(z * 10))
        for q in range(46):
            an, l = q * 2.4, rnd.uniform(.35, .75)
            pts = [(x + (.1 + l * .5 * u) * math.cos(an), -.5 + (.1 + l * .5 * u) * math.sin(an), z + .12 * math.sin(math.pi * min(1, u * 1.6)) - l * u * u) for u in [w / 6 for w in range(7)]]
            caño(pts, .013, ve[q % 3])
    guitarra((1.3, -2.0, .6), "acustica", "c87a34", 1.4, (math.radians(-11), 0, math.radians(-17)))
    # tapas de discos en la pared
    for x, z, a, b_ in ((-1.0, 2.75, "2a7a8a", "f4e4c0"), (0, 2.85, "e02a5a", "f0b448"), (1.0, 2.75, "3a2a5a", "f07a30")):
        caja(x, .06, z, .72, .04, .72, zoc, .01)
        caja(x, .035, z, .64, .02, .64, liso(a, .5), .004)
        cil(x, .02, z, .2, .01, liso(b_, .5), (math.pi / 2, 0, 0), 0, n=40)
        for k in range(8):
            q = k * math.pi / 4
            caja(x + .25 * math.cos(q), .02, z + .25 * math.sin(q), .08, .01, .03, liso(b_, .5), .002, (0, -q, 0))
    area((0, -5.6, 4.4), (0, 0, 1.4), 330, 3.4, "ffe6c8", None, False)
    cielo("ffe8d0", .35)
    camara(-5.6, 1.45, 1.75, 71)


def girasoles():
    """campo de girasoles con molino al atardecer"""
    cielo_degrade([(0, "ffe0a0"), (.14, "ffbe80"), (.38, "8ac0ee"), (1, "3a80d8")], 1.05)
    rnd = random.Random(121)
    ver = [liso(c, .65) for c in ("4a7a24", "5c9030", "3a641c")]
    terreno(lambda x, y: 5 * max(0, .2 + .8 * ruido(x * .04, y * .04, 11, 3)) * smooth((y - 34) / 20) - .05, -80, 80, 9, 100, 150, por_altura([(0, "5a7a24"), (.5, "a8a030"), (1, "c8b040")], -1, 5, .5, .4))
    tie = revoque("9a7448", "bc9464", 3, .5)
    terreno(lambda x, y: .05 * ruido(x, y, 7, 3) + .06 * math.cos(x * 9) * smooth((abs(x) - .3) * 2) * .3, -9, 9, -6, 12, 120, tie)
    # un girasol de verdad, y copias
    ama = [liso(c, .55) for c in ("f8b810", "ffcc20", "f0a008")]
    mar = [liso(c, .85) for c in ("3a2010", "5a3416", "241208")]
    tal = liso("4a7a24", .7)

    def flor(sem, h):
        r2 = random.Random(sem)
        v, f, mi = [], [], []

        def petalo(rad, l, w, ang, inc, m):
            c, s = math.cos(ang), math.sin(ang)
            i = len(v)
            for u, ww in ((0, .35), (.35, 1), (.7, .8), (1, 0)):
                rr = rad + l * u
                y = -inc * l * u + .1 * l * u * u
                for d in ((-1, 1) if ww else (0,)):
                    v.append((rr * c - d * w * ww / 2 * s, y, rr * s + d * w * ww / 2 * c))
            f.extend([(i, i + 1, i + 3, i + 2), (i + 2, i + 3, i + 5, i + 4), (i + 4, i + 5, i + 6)])
            mi.extend([m] * 3)
        for k in range(24):
            petalo(.125, .15 * r2.uniform(.88, 1.1), .06, k * .2618 + r2.uniform(-.05, .05), r2.uniform(-.1, .2), k % 3)
        for k in range(20):
            petalo(.115, .13 * r2.uniform(.88, 1.1), .055, k * .314 + .13, r2.uniform(.25, .5), (k + 1) % 3)
        me = bpy.data.meshes.new("gi")
        me.from_pydata(v, [], f)
        for m_ in ama:
            me.materials.append(m_)
        o = objeto("gi", me, (0, 0, 0), (0, 0, 0))
        for p, k in zip(me.polygons, mi):
            p.material_index = k
        pz = [o, cil(0, .0, 0, .135, .05, mar[0], (math.pi / 2, 0, 0), .02, n=32), cil(0, .045, 0, .12, .05, tal, (math.pi / 2, 0, 0), .02, n=20)]
        for k in range(90):
            q, rr = k * 2.39996, .128 * math.sqrt((k + .5) / 90)
            pz.append(bola(rr * math.cos(q), -.028, rr * math.sin(q), .009, mar[1 if rr > .06 else 2]))
        return pz
    base = []
    for sem, h in ((1, 1.5), (2, 1.65), (3, 1.35)):
        pz = flor(sem, h)
        for o in pz:
            pass
        juntar = [o for o in pz]
        C.view_layer.update()
        bpy.ops.object.select_all(action="DESELECT")
        for o in juntar:
            for md in list(o.modifiers):
                o.modifiers.remove(md)
            o.select_set(True)
        C.view_layer.objects.active = juntar[0]
        bpy.ops.object.join()
        cab = C.object
        cab.location = (0, -90, 0)
        # tallo con hojas en malla única
        v, f = [], []
        n = 7
        for j in range(9):
            u = j / 8
            for k in range(n):
                q = 2 * math.pi * k / n
                v.append((.018 * math.cos(q) + .05 * math.sin(u * 2.2 + sem), .018 * math.sin(q) + .06 * u * u, h * u))
        for j in range(8):
            for k in range(n):
                f.append((j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k))
        r2 = random.Random(sem)
        for k in range(9):
            q, z, l = k * 2.3 + sem, h * (.18 + .075 * k), r2.uniform(.26, .4)
            i = len(v)
            c, s = math.cos(q), math.sin(q)
            for u, w in ((0, .02), (.3, .13), (.65, .11), (1, .0)):
                for d in (-1, 1):
                    v.append((l * u * c - d * w * s, l * u * s + d * w * c, z + .12 * math.sin(u * 2.4) - .1 * u * u))
            f += [(i, i + 1, i + 3, i + 2), (i + 2, i + 3, i + 5, i + 4), (i + 4, i + 5, i + 7, i + 6)]
        me = bpy.data.meshes.new("ta")
        me.from_pydata(v, [], f)
        ta = objeto("ta", me, (0, -90, 0), (0, 0, 0))
        pone(ta, ver[sem % 3], 0, True)
        base.append((cab, ta, h, .05 * math.sin(2.2 + sem), .06))
    n_ = 0
    y = -2.9
    while y < 30:
        paso = .42 if y < 4 else (.55 if y < 12 else .8)
        an = 1.0 + (y + 5.6) * .62
        x = -an - .5
        while x < an + .5:
            cam = .92 + .02 * max(0, y)
            px, py = x + rnd.uniform(-.13, .13), y + rnd.uniform(-.13, .13)
            if abs(px - .25 * math.sin(y * .22)) > max(.5, cam - .04 * max(0, y)) and not (py < -1.45 and .5 < px < 1.75):
                cab, ta, h, dx, dy = base[n_ % 3]
                e = rnd.uniform(.82, 1.12) * (1 if y > -1.5 else .82)
                gi = rnd.uniform(-.45, .45)
                copia(ta, (px, py, 0), e, (0, 0, gi))
                copia(cab, (px + e * (dx * math.cos(gi) - dy * math.sin(gi)), py + e * (dx * math.sin(gi) + dy * math.cos(gi)) - .05, h * e + .03), e * rnd.uniform(.9, 1.2), (rnd.uniform(-.1, .32), 0, gi))
                n_ += 1
            x += paso
        y += paso
    # molino
    bco, te, mad = revoque("ece2cc", "fff8e8", 2, .15), madera("4a2614", "8a5030", "z", .6, .1), madera("4a2c18", "94623a", "z", .7, 0)
    mx, my = -1.9, 21
    torno([(1.7, 0), (1.55, 1), (1.05, 5.2), (1.0, 5.4)], bco, (mx, my, 0), n=48)
    torno([(1.25, 0), (1.15, .3), (.7, 1.05), (.1, 1.45), (0, 1.47)], te, (mx, my, 5.3), n=32)
    caja(mx + .1, my - 1.52, 1.1, .8, .2, 2.0, te, .03)
    for z in (2.7, 4.2):
        caja(mx + .05, my - 1.24 + (z - 2.7) * .13, z, .45, .14, .6, liso("ffd890", .4, emite=1.2), .02)
    hx, hy, hz = mx, my - 1.55, 5.75
    cil(hx, hy + .3, hz, .1, .8, mad, (math.pi / 2, 0, 0), n=20)
    bola(hx, hy, hz, .2, te)
    lo = tela("f8ecd0", None, 30)
    for k in range(4):
        q = .42 + k * math.pi / 2
        c, s = math.cos(q), math.sin(q)
        caja(hx + 1.7 * c, hy, hz + 1.7 * s, 3.4, .07, .1, mad, .01, (0, -q, 0))
        for w in range(9):
            r0 = .7 + w * .33
            caja(hx + r0 * c - .33 * s, hy, hz + r0 * s + .33 * c, .035, .035, .66, mad, 0, (0, -q, 0))
        for d in (.24, .45, .66):
            caja(hx + 2.0 * c - d * s, hy, hz + 2.0 * s + d * c, 2.7, .03, .035, mad, 0, (0, -q, 0))
        caja(hx + 2.0 * c - .33 * s, hy + .03, hz + 2.0 * s + .33 * c, 2.66, .012, .6, lo, 0, (0, -q, 0))
    bola(9, 96, 12, 5, liso("fff0c0", .8, emite=4))
    nube3d(-11, 74, 30, 4, 2, "fff0e0")
    nube3d(8, 76, 36, 4.4, 5, "fff0e0")
    # cerca, guitarra y mariposas
    pal = madera("7a6a56", "c0aa8a", "x", .85, 0)
    guitarra((1.12, -1.9, .5), "acustica", "d8904a", 1.36, (math.radians(-11), 0, math.radians(-16)))
    cil(-1.12, -1.75, .3, .19, .6, liso("a8b4bc", .35, .8), r2=.22, n=40)
    for z in (.1, .5):
        aro(-1.12, -1.75, z, .2 + z * .04, .012, liso("a8b4bc", .35, .8))
    for k in range(7):
        cab, ta, h, dx, dy = base[k % 3]
        q = k * .9
        copia(cab, (-1.12 + .17 * math.cos(q), -1.78 + .12 * math.sin(q), .86 + .1 * (k % 3)), .92, (rnd.uniform(0, .5), 0, rnd.uniform(-.6, .6)))
    ma = hojas(120, .26, .13, ver, 5)
    copia(ma, (-1.12, -1.74, .72), 1)
    for x, y, z, c in ((-.7, -.6, 1.9, "f06a30"), (.85, -.2, 2.2, "ffffff"), (.3, .6, 1.75, "60b0f0")):
        for s in (-1, 1):
            me = bpy.data.meshes.new("mar")
            me.from_pydata([(0, 0, 0), (s * .09, .02, .08), (s * .11, .02, .02), (s * .05, .02, -.01), (s * .075, .02, -.06), (s * .02, .0, -.04)], [], [(0, 1, 2, 3), (0, 3, 4, 5)])
            pone(objeto("mar", me, (x, y, z), (0, 0, s * .5)), liso(c, .6))
    sol((64, 0, 164), 4.4, "ffd090", .02)
    area((0, -5.4, 4.6), (0, 0, 1.1), 300, 3.6, "fff0dc", None, False)
    camara(-5.5, 1.62, 1.85, 71)


def recorte(pts, mat, loc, esc=1, grosor=.05, rot=(0, 0, 0)):
    """silueta con puntas (x, z), como malla, mirando a cámara"""
    n = len(pts)
    v = [(x * esc, y, z * esc) for y in (0, grosor) for x, z in pts]
    f = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]
    me = bpy.data.meshes.new("rec")
    me.from_pydata(v, [], f)
    return pone(objeto("rec", me, loc, rot), mat)


def roca(x, y, z, r, mat, sem=0, esc=(1, 1, .8), detalle=4):
    """piedra irregular de verdad (no una bola)"""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=detalle, radius=1)
    for q in bm.verts:
        p = q.co.copy()
        d = 1 + .42 * noise.fractal(p * .9 + Vector((sem * 7.1, 0, 0)), 1, 2, 3) + .1 * noise.fractal(p * 3.2 + Vector((0, sem * 3.3, 0)), 1, 2, 4)
        q.co = Vector((p.x * d * esc[0], p.y * d * esc[1], p.z * d * esc[2])) * r
    me = bpy.data.meshes.new("roca")
    bm.to_mesh(me)
    bm.free()
    return pone(objeto("roca", me, (x, y, z), (0, 0, sem * 1.7)), mat, 0, True)


def pinturas(ruta):
    """pinturas rupestres con fondo transparente: bisontes, ciervos, manos y gente tocando y bailando"""
    from PIL import Image, ImageDraw, ImageFilter
    import numpy as np
    W, H = 2400, 1500
    rnd = random.Random(5)
    im = Image.new("RGBA", (W, H), (120, 40, 20, 0))
    d = ImageDraw.Draw(im)
    roj, osc, ocr = (128, 30, 14, 255), (22, 12, 10, 255), (196, 96, 20, 255)
    BIS = [(4, 40), (6, 32), (12, 24), (20, 17), (28, 8), (38, 2), (50, 6), (64, 13), (80, 14), (92, 20), (97, 30), (94, 41), (92, 50), (93, 60), (87, 60),
           (85, 49), (78, 44), (64, 45), (48, 49), (40, 50), (38, 60), (32, 60), (30, 51), (22, 53), (14, 52), (8, 47)]
    CIE = [(5, 36), (14, 30), (30, 31), (46, 30), (55, 25), (62, 14), (66, 8), (72, 8), (82, 13), (80, 17), (71, 19), (67, 28), (63, 40), (62, 50), (63, 63),
           (58, 63), (56, 48), (42, 46), (26, 46), (21, 52), (21, 63), (16, 63), (14, 49), (8, 43)]

    def animal(p, x, y, s, col, esp=1):
        q = [(x + esp * a * s, y + b * s) for a, b in suaviza(p, 8)]
        d.polygon(q, fill=col)
        d.line(q + q[:2], fill=osc, width=int(s * 1.3), joint="curve")

    def trazo(x, y, s, esp, pts, w, col=osc):
        d.line([(x + esp * a * s, y + b * s) for a, b in pts], fill=col, width=int(w * s), joint="curve")
    for x, y, s, c, e in ((150, 170, 8.6, roj, 1), (1300, 120, 7.4, ocr, 1), (1240, 1010, 6.0, roj, -1)):
        animal(BIS, x, y, s, c, e)
        trazo(x, y, s, e, [(15, 21), (10, 15), (13, 8)], 1.6)
        trazo(x, y, s, e, [(20, 18), (17, 10), (21, 4)], 1.6)
        trazo(x, y, s, e, [(96, 28), (103, 34), (101, 46)], 1.4)
        trazo(x, y, s, e, [(80, 44), (76, 60)], 2.6)
        trazo(x, y, s, e, [(46, 49), (48, 60)], 2.6)
        d.ellipse((x + e * 11 * s - 7, y + 34 * s - 7, x + e * 11 * s + 7, y + 34 * s + 7), fill=osc)
    for x, y, s, c, e in ((330, 800, 6.4, ocr, 1), (2230, 640, 5.6, roj, -1)):
        animal(CIE, x, y, s, c, e)
        for dx in (0, 7):
            trazo(x, y, s, e, [(68 + dx, 9), (66 + dx, 0), (60 + dx, -10), (59 + dx, -22)], 1.4)
            trazo(x, y, s, e, [(64 + dx, -3), (71 + dx, -9)], 1.2)
            trazo(x, y, s, e, [(60 + dx, -12), (52 + dx, -17)], 1.2)
            trazo(x, y, s, e, [(59 + dx, -17), (65 + dx, -25)], 1.2)
    # gente: uno toca la flauta y los demás bailan
    for k in range(6):
        x, y, a = 1010 + k * 78, 640 + 26 * math.sin(k * 1.3), k * .9
        d.ellipse((x - 13, y - 78, x + 13, y - 50), fill=osc)
        d.line([(x, y - 52), (x + 4, y)], fill=osc, width=13)
        for q in (-1, 1):
            d.line([(x + 4, y), (x + q * 20 + 8 * math.sin(a), y + 32), (x + q * 17, y + 66)], fill=osc, width=9, joint="curve")
            if k == 0:
                d.line([(x + 1, y - 40), (x + 26, y - 30), (x + 44 + q * 8, y - 52)], fill=osc, width=8, joint="curve")
            else:
                d.line([(x + 1, y - 40), (x + q * 24, y - 56 + 10 * math.sin(a + q)), (x + q * 32, y - 88 + 14 * math.sin(a * 2))], fill=osc, width=8, joint="curve")
        if k == 0:
            d.line([(x + 6, y - 62), (x + 78, y - 50)], fill=ocr, width=8)
    im = im.filter(ImageFilter.GaussianBlur(2.2))
    a = np.array(im).astype(float)
    # manos en negativo: pigmento soplado alrededor de la mano
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    for x, y, s, g, c in ((860, 1010, 1.0, -.2, (150, 46, 22)), (1090, 880, .92, .15, (60, 28, 22)), (1960, 1050, 1.05, .25, (176, 84, 30)), (640, 90, .85, .1, (150, 50, 24)), (2110, 290, .9, -.15, (60, 28, 22))):
        nube = np.exp(-(((xx - x) / (150 * s)) ** 2 + ((yy - y) / (170 * s)) ** 2) ** 1.4) * 255
        mano = Image.new("L", (W, H), 0)
        m = ImageDraw.Draw(mano)
        f = lambda u, v: (x + s * (u * math.cos(g) - v * math.sin(g)), y + s * (u * math.sin(g) + v * math.cos(g)))
        m.polygon([f(*p) for p in suaviza([(-46, 10), (-40, -26), (0, -36), (42, -26), (46, 14), (30, 64), (0, 74), (-30, 64)], 6)], fill=255)
        for b, p in (((-34, -14), (-54, -96)), ((-12, -26), (-16, -122)), ((12, -26), (22, -116)), ((34, -16), (58, -84)), ((-34, 34), (-94, -8))):
            q0, q1 = f(*b), f(*p)
            m.line([q0, q1], fill=255, width=int(25 * s))
            for q in (q0, q1):
                m.ellipse((q[0] - 12.5 * s, q[1] - 12.5 * s, q[0] + 12.5 * s, q[1] + 12.5 * s), fill=255)
        nube = nube * (1 - np.array(mano.filter(ImageFilter.GaussianBlur(3))).astype(float) / 255)
        k = nube > a[..., 3]
        for j in range(3):
            a[..., j][k] = c[j]
        a[..., 3] = np.maximum(a[..., 3], nube)
    # gastado por el tiempo
    r = np.random.RandomState(3)
    gr = np.zeros((H, W))
    for t, p in ((12, .22), (40, .3), (130, .34), (420, .24)):
        b = Image.fromarray((r.rand(H * 3 // (2 * t) + 3, W * 3 // (2 * t) + 3) * 255).astype("uint8")).resize((W, H), Image.BICUBIC)
        gr += p * np.array(b).astype(float) / 255
    a[..., 3] *= np.clip((gr - .33) * 6, .3, .97)
    Image.fromarray(np.clip(a, 0, 255).astype("uint8"), "RGBA").save(ruta)


def cueva():
    """cueva prehistórica: fogata, pinturas rupestres y la luna que entra por un hueco"""
    import tempfile
    cielo_degrade([(0, "1c3468"), (.5, "101c48"), (1, "080c24")], .9)
    ruta = tempfile.gettempdir() + "/pinturas_rupestres.png"
    pinturas(ruta)

    def piedra(pintada=False):
        m, nt, b = nuevo("roca")
        t = textura(nt, "ShaderNodeTexNoise", 1.0, (1, 1, 1.9), Detail=13, Roughness=.7)
        r = rampa(nt, t.outputs["Fac"], [(.3, "7a6650"), (.45, "b09a7c"), (.58, "d4be9c"), (.75, "ecdcc0")])
        sale = r.outputs["Color"]
        if pintada:
            tc, mp, im = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeMapping"), nt.nodes.new("ShaderNodeTexImage")
            mp.vector_type = "POINT"
            mp.inputs["Rotation"].default_value = (-math.pi / 2, 0, 0)
            mp.inputs["Scale"].default_value = (1 / 5.7, 1, 1 / 3.56)
            mp.inputs["Location"].default_value = (.5, -1.32 / 3.56, 0)
            im.image, im.extension = bpy.data.images.load(ruta), "CLIP"
            nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
            nt.links.new(mp.outputs["Vector"], im.inputs["Vector"])
            mx = nt.nodes.new("ShaderNodeMix")
            mx.data_type = "RGBA"
            sx, mr_, mu = nt.nodes.new("ShaderNodeSeparateXYZ"), nt.nodes.new("ShaderNodeMapRange"), nt.nodes.new("ShaderNodeMath")
            nt.links.new(tc.outputs["Object"], sx.inputs[0])
            nt.links.new(sx.outputs["Y"], mr_.inputs["Value"])
            mr_.inputs["From Min"].default_value, mr_.inputs["From Max"].default_value = 2.5, 3.2
            mu.operation = "MULTIPLY"
            nt.links.new(im.outputs["Alpha"], mu.inputs[0])
            nt.links.new(mr_.outputs["Result"], mu.inputs[1])
            nt.links.new(mu.outputs[0], mx.inputs[0])
            nt.links.new(sale, mx.inputs[6])
            nt.links.new(im.outputs["Color"], mx.inputs[7])
            sale = mx.outputs[2]
        nt.links.new(sale, b.inputs["Base Color"])
        b.inputs["Roughness"].default_value = .82
        relieve(nt, b, t.outputs["Fac"], .8, .09)
        return m
    mr, mp_ = piedra(), piedra(True)
    nA, nY = 340, 230
    v, f, fondo = [], [], []
    hx, hz = 1.62, 4.45
    for j in range(nY + 1):
        if j < 90:
            y, k = -7 + 5 * j / 90, 1
        else:
            q = math.pi / 2 * smooth((j - 90) / (nY - 90))
            y, k = -2 + 6.3 * math.sin(q) ** .55, max(0, math.cos(q)) ** .5
        for i in range(nA + 1):
            a = -math.pi / 2 + 2 * math.pi * i / nA
            x, z = 3.05 * k * math.cos(a), 1.3 + (4.15 if math.sin(a) > 0 else 1.75) * k * math.sin(a)
            p = Vector((x, y, z))
            n = Vector((x, max(0, y - .5) * .9, z - 1.3)).normalized()
            am = .5 + .5 * min(1, max(0, 4.0 - y))
            p += n * am * (.62 * ruido(x * .42, y * .42, z * .42 + 5, 3) + .3 * ruido(x * 1.2, y * 1.2, z * 1.2, 4) + .05 * ruido(x * 5, y * 5, z * 5, 3))
            s = math.hypot((p.x - hx) / .86, (p.z - hz) / 1.0) - .34 * ruido(p.x * 1.6, 0, p.z * 1.6 + 9, 3)
            if y > 1.5 and s < 1.75:
                p.y += 1.5 * (1.75 - s) ** 2
            v.append(tuple(p))
            fondo.append(s if y > 1.5 else 9)
    for j in range(nY):
        for i in range(nA):
            q = (j * (nA + 1) + i, j * (nA + 1) + i + 1, (j + 1) * (nA + 1) + i + 1, (j + 1) * (nA + 1) + i)
            if min(fondo[e] for e in q) > .98:
                f.append(q)
    me = bpy.data.meshes.new("cueva")
    me.from_pydata(v, [], f)
    pone(objeto("cueva", me, (0, 0, 0), (0, 0, 0)), mp_, 0, True)
    terreno(lambda x, y: (.2 * ruido(x * .5, y * .5, 4, 5) + .04 * ruido(x * 3, y * 3, 1, 3)) * smooth((abs(x) - .5 + max(0, y - 1)) / .9) + .5 * smooth((abs(x) - 1.9) / 1.2), -4.2, 4.2, -7, 5.4, 230, mr)
    rnd = random.Random(122)
    # estalactitas y estalagmitas
    for k in range(34):
        x, y = rnd.uniform(-2.7, 2.7), rnd.uniform(-1.6, 3.4)
        if abs(x - hx * (y + 5.5) / 9.7) < .75 or abs(x + .4) < .5:
            continue
        te = 1.3 + 4.15 * math.sqrt(max(.05, 1 - (x / 3.05) ** 2)) * (1 if y < 0 else .93) + .1
        h = rnd.uniform(.5, 1.5) * (1 if abs(x) > 1 else .6)
        torno([(.004, 0), (.02, .08 * h), (.045, .3 * h), (.07, .5 * h), (.12, .72 * h), (.2, .9 * h), (.34, 1.05 * h), (.6, 1.3 * h)], mr, (x, y, te - h), (rnd.uniform(-.05, .05), rnd.uniform(-.05, .05), k), 18)
    for x, y, h, r in ((-2.15, 1.7, 1.25, .28), (-2.45, .9, .8, .3), (2.35, 1.5, 1.05, .3), (2.0, 2.4, .7, .24), (-1.75, 2.7, .75, .22), (2.5, .2, .55, .28)):
        torno([(r * 1.25, 0), (r, .1 * h), (r * .7, .35 * h), (r * .5, .6 * h), (r * .33, .85 * h), (r * .16, .98 * h), (.004, h)], mr, (x, y, 0), (.03, -.03, x), 22)
    for k in range(26):
        s = rnd.choice([-1, 1])
        x, y, r = s * rnd.uniform(1.25, 2.6), rnd.uniform(-2.4, 2.6), rnd.uniform(.05, .22)
        if not (s < 0 and abs(y - .55) < .75 and x > -2.0):
            roca(x, y, r * .3, r, mr, k, (1, 1, .75), 3)
    fuego(-1.42, .55, .02, .92, 34)
    punto((-1.36, .3, .95), 105, "ffc48c", .16)
    # piedra con pigmentos, flauta de hueso y tambor de cuero
    roca(1.62, -.25, .17, .42, mr, 40, (1.15, .9, .8), 5)
    ba = revoque("7a4a30", "9a6444", 9, .4)
    for x, y, z, c in ((1.42, -.36, .47, "b03018"), (1.68, -.3, .5, "e09a28"), (1.88, -.12, .47, "1e1614")):
        torno([(.02, 0), (.07, .005), (.105, .04), (.115, .062), (.1, .058), (.085, .035), (.0, .03)], ba, (x, y, z), n=30)
        cil(x, y, z + .042, .086, .012, liso(c, .55), n=30)
    hu = liso("eadcbc", .5, barniz=.2)
    torno([(.0, 0), (.021, 0), (.018, .1), (.017, .4), (.022, .46), (.0, .46)], hu, (1.2, -.62, .05), (1.5, .1, .7), 18)
    cu, so = revoque("c89a68", "e6c496", 5, .2), liso("5a3620", .9)
    pz = [torno([(.16, 0), (.2, .08), (.23, .3), (.25, .42)], madera("4a2c18", "8a5a34", "z", .8, 0), n=40), cil(0, 0, .43, .262, .03, cu, n=40), aro(0, 0, .39, .256, .014, so)]
    for k in range(18):
        a, a2 = k * math.pi / 9, (k + .5) * math.pi / 9
        pz.append(caño([(.262 * math.cos(a), .262 * math.sin(a), .385), (.206 * math.cos(a2), .206 * math.sin(a2), .06)], .006, so))
    grupo(pz, (1.95, .75, .06), 1.15, (.12, .06, 0))
    # luna, estrellas y rayo de luz por el hueco
    estrellas(500, 4, 95, 20, 60, 34)
    luna(15.6, 96, 33.5, 3.5, 1.5)
    foco((3.0, 8.6, 8.4), (.95, .0, 0), 5200, 17, "8cb4ff", .5, .25)
    foco((-1.0, -.8, .7), (-.5, 4, 3.3), 420, 100, "ffcf9c", .95, .35)
    area((0, -5.4, 3.8), (0, .6, 1.0), 70, 3.2, "ffd6b4", None, False)
    area((2.6, -2.5, 2.6), (1.4, .8, .6), 26, 1.6, "86a8f0", None, False)
    niebla(.012, "ffe6d0", ((0, 1.2, 3), (6.8, 13, 7)))
    camara(-5.5, 1.35, 1.8, 71)


def oasis():
    """oasis con pozo de piedra, palmeras y caravana en las dunas"""
    cielo_degrade([(0, "fdebc8"), (.13, "cfe6f0"), (.4, "68b6e8"), (1, "1c68b8")], 1.0)
    m, nt, b = nuevo("arena")
    o = textura(nt, "ShaderNodeTexWave", 3.2, (.35, 1, 1), Distortion=5, Detail=3)
    o.bands_direction = "Y"
    t = textura(nt, "ShaderNodeTexNoise", .8, Detail=8)
    r = rampa(nt, t.outputs["Fac"], [(.32, "dc9a56"), (.55, "ecb676"), (.75, "f8d29a")])
    nt.links.new(r.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = .95
    relieve(nt, b, o.outputs["Fac"], .42, .035)
    lx, ly = .1, 7.4

    def duna(x, y):
        s = .5 + .5 * math.sin(x * .13 + y * .05 + 1.6 * math.sin(y * .06) + 1.1)
        lejos = smooth((y - 13) / 16)
        h = lejos * (6.4 * s ** 1.6 + .5 * ruido(x * .05, y * .05, 2, 3)) + .15 * ruido(x * .3, y * .3, 5, 3) * smooth((math.hypot(x, max(0, y + .5)) - 1.4) / 2)
        return h - .85 * math.exp(-(((x - lx) / 3.1) ** 2 + ((y - ly) / 2.5) ** 2) ** 1.6)
    terreno(duna, -50, 50, -7, 74, 330, m)
    agua(lx - 5, lx + 5, ly - 4, ly + 4, -.2, "1c8a96", .12, 1.4, .05)
    verdes = ("2f7a34", "4a9a3c", "76b448")
    palmera(-2.9, 4.4, 5.1, .6, 31, 0, verdes)
    palmera(3.0, 5.0, 5.4, -.6, 32, 0, verdes)
    palmera(-3.8, 9.5, 5.6, -.5, 33, 0, verdes)
    palmera(3.9, 10.4, 6.0, .5, 34, 0, verdes)
    palmera(1.9, 12, 5.0, .3, 35, 0, verdes)
    rnd = random.Random(123)
    pas = [mata(80, .16, .6, liso(c, .8), k, .012, .45) for k, c in enumerate(("4a8a34", "78a840", "a8b850"))]
    for _ in range(230):
        a, q = rnd.uniform(0, 6.28), rnd.uniform(.98, 1.25)
        x, y = lx + 3.0 * q * math.cos(a), ly + 2.45 * q * math.sin(a)
        copia(rnd.choice(pas), (x, y, duna(x, y) - .02), rnd.uniform(.5, 1.3), (0, 0, a))
    for _ in range(26):
        x, y = rnd.choice([-1, 1]) * rnd.uniform(1.5, 3.4), rnd.uniform(-1.8, 4)
        copia(rnd.choice(pas), (x, y, duna(x, y) - .02), rnd.uniform(.35, .7), (0, 0, x))
    pi = [revoque(a, c, 5, .6) for a, c in (("a8845c", "d0ac80"), ("bc986c", "e0c094"), ("94744e", "bc9468"))]
    for k in range(20):
        a = rnd.uniform(0, 6.28)
        x, y = lx + 3.1 * math.cos(a), ly + 2.5 * math.sin(a)
        r = rnd.uniform(.1, .34)
        roca(x, y, duna(x, y) + r * .2, r, pi[k % 3], k, (1, 1, .7), 3)
    # pozo
    px, py = 1.62, .75
    for f in range(4):
        n = 15
        for k in range(n):
            a = (k + .5 * (f % 2)) * 2 * math.pi / n
            caja(px + .6 * math.cos(a), py + .6 * math.sin(a), .11 + f * .205, .2, .262, .198, pi[(k * 2 + f) % 3], .035, (0, 0, a))
    for k in range(13):
        a = k * 2 * math.pi / 13
        caja(px + .61 * math.cos(a), py + .61 * math.sin(a), .92, .3, .29, .1, pi[(k + 1) % 3], .03, (0, 0, a))
    cil(px, py, .55, .5, .02, liso("0c2a34", .05, barniz=1), n=40)
    ma = madera("5a3a20", "a87848", "z", .85, 0)
    for s in (-1, 1):
        cil(px + s * .66, py, 1.12, .055, 2.25, ma, (0, s * .03, 0), .01, n=20)
        caja(px + s * .6, py, 1.98, .05, .05, .5, ma, .01, (0, -s * .75, 0))
    cil(px, py, 2.2, .06, 1.62, ma, (0, math.pi / 2, 0), .01, n=20)
    so = liso("d8b878", .95)
    for k in range(7):
        aro(px - .12 + k * .04, py, 2.2, .07, .017, so, (0, math.pi / 2, 0))
    caño([(px, py - .06, 2.2), (px, py - .05, 1.36)], .015, so)
    cu = madera("6a3e20", "b07a48", "z", .7, .1)
    torno([(.0, 0), (.115, 0), (.15, .27), (.138, .27), (.108, .02), (0, .02)], cu, (px, py - .05, .98), n=30)
    for z, q in ((1.03, .125), (1.2, .146)):
        aro(px, py - .05, z, q, .008, liso("3a3430", .5, .8))
    caño([(px + .145 * math.cos(q * math.pi / 10), py - .05, 1.25 + .13 * math.sin(q * math.pi / 10)) for q in range(11)], .008, liso("3a3430", .5, .8))
    # cántaros, manta y arpa
    ba = [revoque(c, d, 8, .3) for c, d in (("9a4a28", "b8623a"), ("7a3820", "a05030"), ("c08048", "d89a60"))]
    for k, (x, y, s) in enumerate(((2.3, -.15, 1.0), (1.35, -.55, .8), (-2.1, .55, 1.15), (-1.72, .85, .85))):
        torno([(.07, 0), (.12, .04), (.19, .18), (.2, .3), (.14, .44), (.07, .5), (.075, .58), (.1, .6)], ba[k % 3], (x, y, 0), esc=s)
    caja(-1.62, -.55, .02, 1.15, 1.3, .02, tela("a83224", "c44a34", 120), .006, (0, 0, .2))
    for y in (-1.0, -.1):
        caja(-1.62 - (y + .55) * .2, y, .035, 1.08, .1, .012, tela("f0c058", None, 120), .003, (0, 0, .2))
    arpa((-1.62, -.4, .03), .98, (math.radians(-6), 0, math.radians(14)))
    # caravana en la cresta
    CA = [(-1.55, 1.95), (-1.5, 2.08), (-1.3, 2.18), (-1.2, 2.26), (-1.12, 2.12), (-1.02, 1.78), (-.85, 1.5), (-.6, 1.55), (-.3, 1.85), (0, 2.12), (.3, 1.85), (.55, 1.5), (.85, 1.4),
          (.95, 1.15), (.88, .8), (.93, .4), (.9, 0), (.74, 0), (.75, .4), (.66, .75), (.4, .93), (-.2, .93), (-.42, .75), (-.44, .4), (-.4, 0), (-.56, 0), (-.6, .4), (-.66, .8), (-.8, 1.1), (-1.1, 1.32), (-1.25, 1.7), (-1.36, 1.85)]
    ne = liso("5a3a28", .9)
    for k in range(5):
        x = -10.5 + k * 3.1
        y = max((duna(x, q / 2), -q) for q in range(60, 120))
        yy = -y[1] / 2
        recorte(CA, ne, (x, yy, y[0] - .1), 1.0 + .08 * (k % 2), .25)
        if k % 2 == 0:
            bola(x, yy, y[0] + 2.75, .2, ne)
            bola(x, yy, y[0] + 2.35, .32, liso(("c83a2c", "2a6aa8", "e8b040")[k // 2], .9), (.8, .8, 1.2))
    for x, z, s in ((-22, 34, 4), (20, 40, 5)):
        nube3d(x, 104, z, s, int(x + 60), "ffffff")
    sol((52, 0, 128), 4.6, "fff0d0", .02)
    area((0, -5.4, 4.5), (0, 0, .8), 190, 3.5, "ffe8cc")
    camara(-5.5, 1.4, 1.8)


def luna(x, y, z, r, fuerza=1.5, h1="a8a494", h2="fffbea"):
    """luna con manchas, que ilumina sola"""
    m, nt, b = nuevo("luna")
    t = textura(nt, "ShaderNodeTexNoise", 1.7, Detail=9, Roughness=.62)
    q = rampa(nt, t.outputs["Fac"], [(.36, h1), (.5, "dcd8c6"), (.6, h2)])
    b.inputs["Base Color"].default_value = rgb("000000")
    nt.links.new(q.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = fuerza
    return bola(x, y, z, r, m)


def campamento():
    """campamento militar antiguo de noche: carpas, estandartes, lanzas, escudos y antorchas"""
    cielo_degrade([(0, "5a4a8a"), (.14, "34387c"), (.45, "161c4e"), (1, "070a22")], .85)
    estrellas(620, 124)
    luna(-17, 96, 47, 5.2, 1.6)
    terreno(lambda x, y: 15 * max(0, .25 + .85 * ruido(x * .028 + 3, y * .02, 8, 5)) * smooth((y - 44) / 26) - .4, -95, 95, 42, 100, 170, liso("1c2048", 1))
    tie = revoque("5a4632", "8a6e4e", 1.3, .7)
    terreno(lambda x, y: (.14 * ruido(x * .3, y * .3, 3, 4) + .03 * ruido(x * 2.6, y * 2.6, 1, 3)) * smooth((math.hypot(x, max(0, y + .6)) - 1.1) / 1.6), -26, 26, -7, 46, 260, tie)
    rnd = random.Random(124)
    pa = [mata(70, .15, .34, liso(c, .85), k, .009, .55) for k, c in enumerate(("6a7a3c", "8a8a48", "54682f"))]
    for _ in range(420):
        y = -3.2 + 26 * rnd.random() ** 1.6
        x = rnd.choice([-1, 1]) * (1.25 + rnd.random() * (2.2 + y * .5))
        copia(rnd.choice(pa), (x, y, 0), rnd.uniform(.4, 1.15), (0, 0, x))
    pal = madera("3a2414", "7a5230", "z", .85, 0)
    oro, hie = liso("e8b448", .28, .9), liso("b8bec8", .28, 1)
    so = liso("d8c8a0", .95)

    def carpa(x, y, r, h, c1, c2, sem=0, ang=0):
        """pabellón redondo a rayas, con luz adentro y entrada abierta"""
        n = 96
        v, f, mi = [], [], []
        perf = [(1.0, 0), (1.0, .2), (.985, .42), (1.06, .46), (.8, .56), (.5, .72), (.24, .87), (.06, .985), (.02, 1)]
        per2 = []
        for (r0, z0), (r1, z1) in zip(perf, perf[1:]):
            per2 += [(r0 + (r1 - r0) * k / 5, z0 + (z1 - z0) * k / 5) for k in range(5)]
        per2.append(perf[-1])
        for q, z in per2:
            for k in range(n):
                a = 2 * math.pi * k / n
                o = 1 + .018 * math.cos(a * 16) * (1 if z < .5 else 1 - z)
                v.append((r * q * o * math.cos(a), r * q * o * math.sin(a), h * z))
        for j in range(len(per2) - 1):
            for k in range(n):
                a = 2 * math.pi * (k + .5) / n
                if per2[j][1] < .4 and abs(math.atan2(math.sin(a + math.pi / 2), math.cos(a + math.pi / 2))) < .36 * (1 - per2[j][1] * 1.5):
                    continue
                f.append((j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k))
                mi.append((k // 6) % 2)
        me = bpy.data.meshes.new("pab")
        me.from_pydata(v, [], f)
        for c in (c1, c2):
            t = tela(c, None, 70)
            t.node_tree.nodes["Principled BSDF"].inputs["Subsurface Weight"].default_value = .0
            t.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = rgb(c)
            t.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .1
            me.materials.append(t)
        for q, k in zip(me.polygons, mi):
            q.material_index, q.use_smooth = k, True
        o = objeto("pab", me, (0, 0, 0), (0, 0, 0))
        o.modifiers.new("s", "SOLIDIFY").thickness = .02
        pz = [o]
        fe = tela(c1, None, 70)
        for k in range(32):
            a = 2 * math.pi * (k + .5) / 32
            pz.append(cil(1.075 * r * math.cos(a), 1.075 * r * math.sin(a), h * .435, .098 * r, .02, fe, (math.pi / 2, 0, a + math.pi / 2), 0, n=20))
        pz += [cil(0, 0, h * 1.06, .022, h * .16, pal, n=12), bola(0, 0, h * 1.15, .05, oro),
               recorte([(0, 0), (.62, -.1), (.42, -.17), (.62, -.27), (0, -.32)], tela(c1, None, 90), (0, 0, h * 1.13), 1, .012)]
        for k in range(10):
            a = 2 * math.pi * k / 10 + .3
            if abs(math.sin(a) + 1) > .2:
                pz.append(caño([(1.05 * r * math.cos(a), 1.05 * r * math.sin(a), h * .46), (1.6 * r * math.cos(a), 1.6 * r * math.sin(a), 0)], .008, so))
        grupo(pz, (x, y, 0), 1, (0, 0, ang))
        punto((x, y, h * .32), 70 * r * r, "ffb868", .2)
    carpa(-2.35, 3.4, 1.35, 3.1, "a02428", "ecd8b0", 1, .35)
    carpa(2.75, 5.2, 1.4, 3.2, "24508a", "ecd8b0", 2, -.3)
    carpa(-4.4, 9.5, 1.5, 3.2, "b87a24", "f0e0c0", 3, .2)
    carpa(.2, 12.5, 1.5, 3.3, "8a2434", "ecd8b0", 4, 0)
    carpa(5.3, 13, 1.5, 3.2, "2c6a50", "ecd8b0", 5, -.2)
    carpa(-6.6, 17, 1.5, 3.2, "24508a", "ecd8b0", 6, .1)
    carpa(3.4, 20, 1.5, 3.2, "b87a24", "f0e0c0", 7, 0)
    # estandartes
    for x, y, c in ((-1.62, 1.1, "b02428"), (1.72, 1.6, "1c4e94")):
        cil(x, y, 1.75, .03, 3.5, pal, n=16)
        bola(x, y, 3.54, .06, oro)
        cil(x, y - .03, 3.3, .02, .8, pal, (0, math.pi / 2, 0), n=12)
        t = tela(c, None, 80)
        n = 24
        v = [((i / n - .5) * .68, .05 * math.sin(i / n * 7 + j * .5) * (j / 18), -j / 18 * 1.45 - (.18 * abs(i / n - .5) * 2 - .18 if j == 18 else 0) * -1) for j in range(19) for i in range(n + 1)]
        f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(18) for i in range(n)]
        me = bpy.data.meshes.new("es")
        me.from_pydata(v, [], f)
        o = pone(objeto("es", me, (x, y - .06, 3.28), (0, 0, 0)), t, 0, True)
        o.modifiers.new("s", "SOLIDIFY").thickness = .012
        am = liso("f0c050", .5, .3)
        aro(x, y - .13, 2.68, .2, .016, am, (math.pi / 2, 0, 0))
        recorte(suaviza([(-.09, -.13), (0, -.17), (.09, -.13), (.1, .02), (.13, .15), (.07, .06), (-.07, .06), (-.13, .15), (-.1, .02)], 5), am, (x, y - .15, 2.68), .85, .015)
    # soporte con lanzas, escudos y trompeta
    for x0, y0, g in ((1.72, .15, -.25), (-1.78, -.1, .3)):
        pz = [cil(s * .5, 0, .62, .035, 1.24, pal, n=14) for s in (-1, 1)] + [cil(0, 0, 1.14, .03, 1.12, pal, (0, math.pi / 2, 0), n=14), cil(0, 0, .5, .025, 1.05, pal, (0, math.pi / 2, 0), n=14)]
        for k in range(4):
            x = -.36 + k * .24
            pz.append(cil(x, -.08, 1.12, .016, 2.3, pal, (-.1, 0, 0), n=12))
            pz.append(recorte([(0, .3), (.055, .1), (.02, 0), (-.02, 0), (-.055, .1)], hie, (x, .03, 2.24), 1, .014, (-.1, 0, 0)))
        for x, c in ((-.27, "a02428"), (.3, "24508a")):
            pz.append(torno([(.0, .09), (.09, .085), (.2, .06), (.28, .0), (.3, 0), (.3, -.02), (0, -.02)], liso(c, .35, .2, barniz=.6), (x, -.2, .36), (math.pi / 2 - .18, 0, 0), 48))
            pz.append(aro(x, -.2, .36, .29, .02, oro, (math.pi / 2 - .18, 0, 0)))
            pz.append(bola(x, -.29, .375, .075, oro, (1, .6, 1)))
        grupo(pz, (x0, y0, 0), .95, (0, 0, g))
    pla = liso("e0c070", .2, 1)
    torno([(.02, 0), (.013, .02), (.015, .7), (.03, .92), (.09, 1.04), (.1, 1.05)], pla, (1.18, -.52, .02), (.1, .16, 0))
    antorcha(-1.32, -.95, 1.3, 1.1, 34)
    cil(-1.32, -.95, .5, .045, 1.05, pal, n=14)
    antorcha(2.25, -.75, 1.32, 1.1, 34)
    cil(2.25, -.75, .5, .045, 1.05, pal, n=14)
    for x, y in ((-3.2, 7), (3.6, 9), (-1.6, 10.5), (1.9, 16)):
        antorcha(x, y, 1.5, 1.2, 30)
        cil(x, y, .6, .045, 1.25, pal, n=12)
    fuego(.25, 6.4, 0, 1.15, 90)
    sol((38, 0, -30), .55, "9ab0ff", .02)
    area((0, -5.4, 4.2), (0, .5, .8), 105, 3.4, "c8c4ff", None, False)
    area((-2.6, -3.4, 2.4), (.4, 1, .6), 36, 1.2, "ffb070", None, False)
    niebla(.004, "b0b8ff", ((0, 12, 4), (30, 38, 9)))
    camara(-5.5, 1.4, 1.95, 71)


def lunar():
    """la Luna: cráteres, la Tierra en el cielo, módulo dorado y una bandera con una nota"""
    cielo("000000", 0)
    estrellas(900, 125, 118, 4, 118, 76)
    rnd = random.Random(125)
    cr = [(-1.9, 6.4, 1.5), (3.4, 10, 2.4), (-6.5, 15, 3.4), (1.0, 20, 3.0), (9, 24, 4.4), (-13, 30, 5.5), (2.6, -.5, .32), (-2.3, -1.6, .42), (1.1, 3.6, .5)]
    cr += [(rnd.uniform(-26, 26), rnd.uniform(2, 50), rnd.uniform(.3, 1.7)) for _ in range(70)]
    cr += [(rnd.choice([-1, 1]) * rnd.uniform(1.2, 4), rnd.uniform(-3, 5), rnd.uniform(.07, .26)) for _ in range(60)]

    def alt(x, y):
        h = .24 * ruido(x * .16, y * .16, 2, 4) + .035 * ruido(x * 1.3, y * 1.3, 6, 4)
        h *= smooth((math.hypot(x, max(0, y + .5)) - .8) / 2)
        for a, b_, r in cr:
            q = math.hypot(x - a, y - b_) / r
            if q < 2.2:
                h += r * ((-.24 * (1 - q * q) if q < 1 else 0) + .085 * math.exp(-((q - 1.06) / .2) ** 2))
        return h
    m, nt, b = nuevo("regolito")
    t, t2 = textura(nt, "ShaderNodeTexNoise", 2.2, Detail=13, Roughness=.68), textura(nt, "ShaderNodeTexNoise", 60, Detail=4)
    q = rampa(nt, t.outputs["Fac"], [(.3, "6c6a68"), (.55, "9c9a96"), (.75, "bcbab4")])
    nt.links.new(q.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 1
    n1, n2 = nt.nodes.new("ShaderNodeBump"), nt.nodes.new("ShaderNodeBump")
    for e, tx, f_, d in ((n1, t, .6, .05), (n2, t2, .35, .012)):
        e.inputs["Strength"].default_value, e.inputs["Distance"].default_value = f_, d
        nt.links.new(tx.outputs["Fac"], e.inputs["Height"])
    nt.links.new(n1.outputs["Normal"], n2.inputs["Normal"])
    nt.links.new(n2.outputs["Normal"], b.inputs["Normal"])
    terreno(alt, -7, 7, -7, 9, 330, m)
    terreno(lambda x, y: alt(x, y) - (.35 if y < 8.6 and abs(x) < 6.8 else 0), -46, 46, 6, 64, 260, m)
    terreno(lambda x, y: 12 * max(0, .2 + .9 * ruido(x * .03 + 2, y * .03, 5, 5)) * smooth((y - 58) / 16) - .5, -90, 90, 56, 104, 170, m)
    for k in range(70):
        r = .035 + .3 * rnd.random() ** 3.2
        x, y = rnd.choice([-1, 1]) * rnd.uniform(1.15, 5), rnd.uniform(-3, 9)
        roca(x, y, alt(x, y) + r * .2, r, m, k, (1, 1, .75), 3 if r < .15 else 4)
    # huellas de botas que van hacia el módulo
    os_ = liso("4e4c4a", 1)
    for k in range(17):
        y = -2.4 + k * .46
        x = -.18 - .055 * k + (.1 if k % 2 else -.1) - .002 * k * k
        for j in range(5):
            caja(x, y - .12 + j * .06, alt(x, y) + .004, .115 - .02 * abs(j - 2) / 2, .032, .008, os_, .003, (0, 0, .1))
    # la Tierra
    mt, nt, b = nuevo("tierra")
    t = textura(nt, "ShaderNodeTexNoise", 1.15, Detail=12, Roughness=.58)
    q = rampa(nt, t.outputs["Fac"], [(.0, "0a2a78"), (.5, "1c5ab8"), (.535, "3a8ac8"), (.545, "4a8a3c"), (.6, "8a9a50"), (.66, "c0a870")])
    w = textura(nt, "ShaderNodeTexNoise", 1.7, (1, 1, 2.6), Detail=13, Roughness=.66, Distortion=1.3)
    w2 = rampa(nt, w.outputs["Fac"], [(.5, "000000"), (.64, "ffffff")])
    mx = nt.nodes.new("ShaderNodeMix")
    mx.data_type = "RGBA"
    nt.links.new(w2.outputs["Color"], mx.inputs[0])
    nt.links.new(q.outputs["Color"], mx.inputs[6])
    mx.inputs[7].default_value = (1, 1, 1, 1)
    nt.links.new(mx.outputs[2], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = .5
    o = bola(-11, 100, 42, 10.5, mt)
    o.rotation_euler = (.5, .3, .4)
    a = nuevo("atm")
    a[2].inputs["Base Color"].default_value = rgb("000000")
    a[2].inputs["Alpha"].default_value = 0
    fr = a[1].nodes.new("ShaderNodeLayerWeight")
    fr.inputs["Blend"].default_value = .22
    ra = rampa(a[1], fr.outputs["Facing"], [(.0, "000000"), (.45, "123a90"), (.8, "4a9aff"), (1, "000000")])
    em, tr, ad = a[1].nodes.new("ShaderNodeEmission"), a[1].nodes.new("ShaderNodeBsdfTransparent"), a[1].nodes.new("ShaderNodeAddShader")
    em.inputs["Strength"].default_value = .55
    a[1].links.new(ra.outputs["Color"], em.inputs["Color"])
    a[1].links.new(em.outputs[0], ad.inputs[0])
    a[1].links.new(tr.outputs[0], ad.inputs[1])
    a[1].links.new(ad.outputs[0], a[1].nodes["Material Output"].inputs["Surface"])
    bola(-11, 100, 42, 10.9, a[0])
    # módulo: base dorada, patas y cabina
    dm, nt, b = nuevo("dorado")
    t = textura(nt, "ShaderNodeTexVoronoi", 9)
    b.inputs["Base Color"].default_value, b.inputs["Metallic"].default_value, b.inputs["Roughness"].default_value = rgb("f0a82c"), 1, .26
    relieve(nt, b, t.outputs["Distance"], .9, .05)
    gr, ng, bl, me_ = liso("a8acb4", .35, .7), liso("1c1c22", .5, .3), liso("e8e8ec", .5, .2), liso("ccd0d8", .22, 1)
    pz = [cil(0, 0, 1.12, 1.18, .85, dm, (0, 0, math.pi / 8), .03, n=8), cil(0, 0, 1.58, 1.02, .1, ng, (0, 0, math.pi / 8), .02, n=8),
          cil(0, 0, .5, .24, .5, ng, r2=.12, n=32), cil(0, 0, 2.25, .78, 1.2, gr, (0, 0, math.pi / 8), .06, r2=.68, n=8), caja(0, -.62, 2.18, .95, .7, .95, bl, .12),
          cil(0, 0, 2.95, .45, .28, gr, r2=.36, n=24), caja(.8, -.1, 2.2, .5, .7, .8, gr, .12), caja(-.8, -.1, 2.2, .5, .7, .8, gr, .12)]
    for s in (-1, 1):
        pz.append(recorte([(-.15, .13), (.16, .1), (.02, -.14)] if s > 0 else [(.15, .13), (-.16, .1), (-.02, -.14)], liso("182838", .05, barniz=1), (s * .27, -.985, 2.42), 1, .02))
    pz += [caja(0, -.985, 1.98, .42, .03, .44, ng, .03), caja(0, -.98, 1.62, .6, .4, .05, me_, .01)]
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        c_, s_ = math.cos(a), math.sin(a)
        pie = (2.05 * c_, 2.05 * s_, .06)
        pz += [caño([(1.05 * c_, 1.05 * s_, 1.45), pie], .05, me_), caño([(.98 * c_ - .3 * s_, .98 * s_ + .3 * c_, .85), (1.7 * c_, 1.7 * s_, .55)], .03, dm),
               caño([(.98 * c_ + .3 * s_, .98 * s_ - .3 * c_, .85), (1.7 * c_, 1.7 * s_, .55)], .03, dm), cil(*pie, .27, .06, dm, r2=.2, n=28)]
    for k in range(7):
        pz.append(cil(0, -1.28 - k * .1, 1.55 - k * .21, .016, .42, me_, (0, math.pi / 2, 0), n=10))
    for s in (-1, 1):
        pz.append(caño([(s * .2, -1.22, 1.66), (s * .2, -1.92, .2)], .018, me_))
    pz += [cil(.5, .2, 3.35, .012, .7, me_, n=8), torno([(0, 0), (.12, .015), (.22, .06), (.29, .13), (.28, .13), (.2, .06), (0, .012)], bl, (-.42, .1, 3.12), (-.7, .3, 0), 36), cil(-.42, .1, 3.02, .015, .24, me_, n=8)]
    for x, y in ((.55, 0), (-.55, 0)):
        for d in (-.1, .1):
            pz.append(cil(1.12 * (1 if x > 0 else -1), y + d, 2.5, .045, .12, ng, r2=.02, n=16))
    grupo(pz, (2.15, 5.2, alt(2.15, 5.2) + .02), .98, (0, 0, -.42))
    # bandera con una corchea
    x, y = -1.62, 1.5
    cil(x, y, 1.25, .017, 2.5, me_, n=14)
    cil(x + .47, y, 2.44, .01, .94, me_, (0, math.pi / 2, 0), n=10)
    n = 30
    v = [(i / n * .92, .035 * math.sin(i / n * 13 + j * .25), -j / 14 * .62) for j in range(15) for i in range(n + 1)]
    f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(14) for i in range(n)]
    me = bpy.data.meshes.new("ba")
    me.from_pydata(v, [], f)
    o = pone(objeto("ba", me, (x + .01, y, 2.44), (0, 0, 0)), tela("e83a3a", None, 120), 0, True)
    o.modifiers.new("s", "SOLIDIFY").thickness = .008
    bn = liso("fffaf0", .8)
    for d in (.34, .6):
        bola(x + d, y - .05, 1.99, .066, bn, (1.2, .12, .9))
        caja(x + d + .066, y - .05, 2.15, .022, .012, .34, bn, 0)
    recorte([(0, 0), (.282, .03), (.282, -.04), (0, -.07)], bn, (x + .395, y - .056, 2.32), 1, .012)
    # guitarra apoyada en una roca
    roca(1.72, -.1, .2, .46, m, 77, (1.1, .9, .95), 5)
    guitarra((1.42, -.52, .5), "electrica", "e03a2c", 1.25, (math.radians(-17), math.radians(9), 0))
    sol((58, 0, 62), 6.5, "fff8ec", .006)
    area((-3.6, -5.4, 3.4), (.2, .5, .8), 130, 2.6, "a8c4ff", None, False)
    area((0, -5.5, 4.2), (0, .5, .9), 60, 3.0, "ffffff", None, False)
    camara(-5.5, 1.4, 1.95, 71)


def jardin():
    """jardín japonés: cerezos en flor, puente rojo, farol de piedra, koto y el monte Fuji"""
    cielo_degrade([(0, "ffe6de"), (.16, "f6e4ee"), (.42, "a8d0f0"), (1, "4a92d8")], 1.0)
    rnd = random.Random(126)

    def fuji(x, y):
        q = math.hypot(x - 4.5, (y - 84) * .8)
        h = 45 * math.exp(-q / 16) * (1 + .1 * ruido(math.atan2(y - 84, x - 4.5) * 5, q * .02, 3, 4))
        return min(h, 36 + .5 * ruido(x * .6, y * .6, 1, 3)) - 1.2
    terreno(fuji, -60, 80, 48, 100, 230, por_altura([(0, "5a7a98"), (.4, "6a84a8"), (.58, "8a9cbc"), (.66, "f4f4fa"), (1, "ffffff")], 0, 38, .2, .35))
    terreno(lambda x, y: 5.5 * max(0, .3 + ruido(x * .06, y * .06, 9, 4)) * smooth((y - 26) / 10) - .5, -60, 60, 24, 58, 160, revoque("5a8a70", "7aa884", .6, .5))
    ces = revoque("5c8a3c", "86b050", 1.6, .6)
    lago = lambda x, y: math.hypot((x + .1) / 3.7, (y - 5.7) / 3.1) + .1 * math.sin(math.atan2(y - 5.7, x) * 3 + 1)

    def alt(x, y):
        q = lago(x, y)
        return .1 * ruido(x * .4, y * .4, 3, 3) * smooth((math.hypot(x, max(0, y + .5)) - .9) / 1.5) - .75 * smooth((1.06 - q) / .22) + .5 * smooth((abs(x) - 3) / 4)
    terreno(alt, -14, 14, -7, 27, 300, ces)
    agua(-4.6, 4.6, 1.9, 9.6, -.2, "2a6a6a", .07, 1.6, .03)
    pi = [revoque(a, c, 4, .7) for a, c in (("6e6c68", "9a968c"), ("807c74", "aca698"), ("5c5e5c", "86887e"))]
    for k in range(46):
        a = k * 2 * math.pi / 46
        r = rnd.uniform(.12, .36)
        x, y = -.1 + 3.72 * math.cos(a), 5.7 + 3.12 * math.sin(a)
        if y > 2.4 or abs(x) > .8:
            roca(x, y, alt(x, y) + r * .25, r, pi[k % 3], k, (1, 1, .75), 3)
    for k in range(17):
        a, q = rnd.uniform(0, 6.28), rnd.uniform(.35, .85)
        x, y = 3.3 * q * math.cos(a), 5.4 + 2.7 * q * math.sin(a)
        cil(x, y, -.185, rnd.uniform(.12, .22), .012, liso(rnd.choice(("3a8a44", "58a04a", "2c7a40")), .35, barniz=.4), n=28)
        if k % 3 == 0:
            for j in range(12):
                b_ = j * math.pi / 6
                bola(x + .05 * math.cos(b_), y + .05 * math.sin(b_), -.12 + .02 * (j % 2), .045, liso(("ff9ac0", "ffc4da")[j % 2], .5), (1, 1, 1.3))
    # puente
    ro, ne = liso("c82a1e", .32, barniz=.6), liso("1c1a1c", .35, barniz=.6)
    oro = liso("e0b050", .3, 1)
    zp = lambda x: .1 + 1.05 * math.cos(x / 3.5 * math.pi / 2) ** 1.0
    n = 38
    for k in range(n):
        x = -3.3 + 6.6 * (k + .5) / n
        caja(x, 5.7, zp(x), .165, 1.25, .05, ro, .008, (0, math.atan(1.05 * math.pi / 7 * math.sin(x / 3.5 * math.pi / 2)), 0))
    for s in (-1, 1):
        y = 5.7 + s * .6
        for z, g in ((.62, .045), (.36, .026)):
            caño([(x / 10, y, zp(x / 10) + z) for x in range(-33, 34)], g, ro)
        caño([(x / 10, y, zp(x / 10) - .04) for x in range(-33, 34)], .06, ro)
        for k in range(9):
            x = -3.2 + k * .8
            caja(x, y, zp(x) + .36, .085, .085, .74, ro, .012)
            torno([(.06, 0), (.062, .05), (.03, .08), (.05, .12), (.03, .17), (.002, .21)], oro if k % 2 else ne, (x, y, zp(x) + .73), n=20)
    for x in (-1.6, 1.6):
        for y in (5.2, 6.2):
            cil(x, y, .3, .06, 1.6, ro, n=18)
    # cerezos: tronco retorcido, ramas y nubes de flores
    cor = madera("2e2020", "6a4c44", "z", .95, 0, 3)
    ros = [hojas(1500, .62, .062, [liso(c, .7, tela=.2) for c in p], k) for k, p in enumerate((("ffc2d6", "ffe2ec", "ff9cbe"), ("ffd4e2", "fff0f4", "ffb0cc"), ("ffb0ca", "ffd0e0", "ffeaf0")))]

    def cerezo(x, y, e, s, sem):
        r = random.Random(sem)

        def rama(p, d, l, g, niv):
            pts, q, v = [p], Vector(p), Vector(d).normalized()
            for k in range(6):
                v = (v + Vector((r.uniform(-.2, .2), r.uniform(-.2, .2), r.uniform(-.1, .16)))).normalized()
                q = q + v * l / 6
                pts.append(tuple(q))
                if niv > 1 or (niv == 1 and k > 2):
                    copia(r.choice(ros), tuple(q + Vector((r.uniform(-.2, .2), r.uniform(-.2, .2), r.uniform(-.05, .25))) * s), s * r.uniform(.55, .95) * (1 if niv > 1 else .8), (r.uniform(0, 6), r.uniform(0, 6), r.uniform(0, 6)))
            for a_, b_, k in zip(pts, pts[1:], range(6)):
                caño([a_, b_], g * (1 - k * .09), cor)
                bola(*b_, g * (1 - (k + 1) * .09), cor)
            if niv < 3:
                for k in range(3 if niv else 4):
                    w = (v + Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-.15, .7)))).normalized()
                    if niv == 0:
                        a_ = k * 1.57 + r.uniform(-.4, .4)
                        w = Vector((math.cos(a_) + e * .5, math.sin(a_) * .8, .75))
                    rama(pts[-1 - k % 3], w, l * r.uniform(.6, .82), g * .56, niv + 1)
        rama((x, y, alt(x, y) - .1), (e * .35, 0, 1), 1.75 * s, .19 * s, 0)
    cerezo(-2.95, 2.0, .5, 1.06, 4)
    cerezo(3.3, 2.7, -.5, 1.06, 9)
    cerezo(-5.2, 10.5, .2, 1.2, 14)
    cerezo(5.4, 11.5, -.2, 1.3, 23)
    cerezo(1.6, 15, 0, 1.1, 31)
    # pagoda en la loma
    cr, te = liso("f2e6d2", .7), liso("3a4a50", .5, barniz=.2)
    pz = []
    for k in range(5):
        a, z = 2.6 - k * .34, k * 1.35
        pz += [caja(0, 0, z + .45, a, a, .95, cr, .02), caja(0, 0, z + .95, a * 1.02, a * 1.02, .1, ro, .02), caja(0, 0, z + .08, a * 1.3, a * 1.3, .08, ro, .02)]
        for q in (-1, 0, 1):
            pz.append(caja(q * a * .4, -a / 2 - .02, z + .45, .1, .05, .9, ro, .01))
        b_ = a * .98
        v = [(-b_, -b_, z + 1.02 + .16), (b_, -b_, z + 1.18), (b_, b_, z + 1.18), (-b_, b_, z + 1.18), (0, -b_, z + 1.02), (b_, 0, z + 1.02), (0, b_, z + 1.02), (-b_, 0, z + 1.02), (0, 0, z + 1.75)]
        me = bpy.data.meshes.new("te")
        me.from_pydata(v, [], [(0, 4, 8), (4, 1, 8), (1, 5, 8), (5, 2, 8), (2, 6, 8), (6, 3, 8), (3, 7, 8), (7, 0, 8)])
        o = pone(objeto("te", me, (0, 0, 0), (0, 0, 0)), te)
        o.modifiers.new("s", "SOLIDIFY").thickness = .1
        pz.append(o)
    pz.append(cil(0, 0, 8.1, .05, 2.2, oro, n=12))
    for k in range(6):
        pz.append(aro(0, 0, 7.6 + k * .2, .17 - .015 * k, .025, oro))
    grupo(pz, (-6.6, 24, 1.0), 1.12, (0, 0, .3))
    # farol de piedra
    pg = revoque("76746c", "a8a498", 9, .7)
    pz = [cil(0, 0, .07, .3, .14, pg, n=6, bisel=.02), cil(0, 0, .48, .1, .75, pg, n=24), cil(0, 0, .9, .27, .12, pg, n=6, r2=.3, bisel=.02), cil(0, 0, 1.3, .12, .12, pg, n=20, r2=.04), bola(0, 0, 1.76, .075, pg, (1, 1, 1.2)),
          cil(0, 0, 1.1, .13, .26, liso("ffc470", .5, emite=5), n=20)]
    for k in range(6):
        a = k * math.pi / 3
        pz.append(caja(.19 * math.cos(a), .19 * math.sin(a), 1.1, .06, .05, .3, pg, .01, (0, 0, a)))
    pz.append(torno([(.43, 1.27), (.44, 1.31), (.3, 1.39), (.17, 1.52), (.07, 1.68), (0, 1.7)], pg, n=6))
    grupo(pz, (1.72, .5, 0), 1.12, (0, 0, .2))
    punto((1.72, .12, 1.2), 9, "ffc070", .1)
    # koto sobre una tarima
    ma, cl = madera("4a2814", "a8683a", "x", .3, .5), liso("f4ead8", .4)
    pz = [caja(0, 0, .1, 2.0, .5, .09, madera("6a4428", "b88a58", "x", .6, 0), .015)]
    m_ = 20
    v = [(-.92 + 1.84 * i / 30, .15 * math.sin((j / m_ - .5) * 2.4), .3 + .05 * math.cos((j / m_ - .5) * 2.4) + .05 * math.sin(math.pi * i / 30)) for i in range(31) for j in range(m_ + 1)]
    me = bpy.data.meshes.new("ko")
    me.from_pydata(v, [], [(i * (m_ + 1) + j, (i + 1) * (m_ + 1) + j, (i + 1) * (m_ + 1) + j + 1, i * (m_ + 1) + j + 1) for i in range(30) for j in range(m_)])
    o = pone(objeto("ko", me, (0, 0, 0), (0, 0, 0)), ma, 0, True)
    o.modifiers.new("s", "SOLIDIFY").thickness = -.06
    pz.append(o)
    for x in (-.8, .8):
        pz.append(caja(x, 0, .2, .06, .26, .13, ma, .01))
        pz.append(caja(x, 0, .392, .025, .27, .03, cl, .005))
    for k in range(9):
        y = (k - 4) * .029
        pz.append(caño([(-.8, y, .405), (-.35 + k * .1, y, .455), (.8, y, .405)], .0022, liso("fff6e0", .3)))
        pz.append(recorte([(-.02, 0), (.02, 0), (.004, .062), (-.004, .062)], cl, (-.35 + k * .1, y - .006, .39), 1, .012))
    grupo(pz, (-1.72, -.35, 0), .95, (0, 0, .42))
    # camino de piedras, pétalos y pasto
    for k in range(9):
        roca(.12 * math.sin(k * 2.1), -3.5 + k * .66, -.015, .3 + .05 * math.sin(k * 3), pi[k % 3], k + 60, (1.15, .85, .14), 4)
    pas = [mata(80, .13, .2, liso(c, .8), k, .007, .5) for k, c in enumerate(("5a9a3c", "7ab450", "4a8434"))]
    for _ in range(520):
        x, y = rnd.uniform(-4.4, 4.4), rnd.uniform(-3.6, 2.8)
        if abs(x) > .75 and lago(x, y) > 1.1:
            copia(rnd.choice(pas), (x, y, alt(x, y) - .01), rnd.uniform(.4, 1.1), (0, 0, x))
    ps = hojas(420, 1.0, .05, [liso(c, .7) for c in ("ffc2d6", "ffe2ec", "ff9cbe")], 7, True)
    for x in range(-3, 4):
        for y in range(-3, 3):
            copia(ps, (x * 1.5, y * 1.5 - .3, .02), 1, (0, 0, rnd.uniform(0, 6)))
    for _ in range(90):
        x, y = rnd.uniform(-3, 3), rnd.uniform(-2, 6)
        o = copia(ps, (0, 0, 0)) if False else caja(x, y, rnd.uniform(.3, 5), .05, .035, .003, ps.data.materials[rnd.randrange(3)], 0, (rnd.uniform(0, 3), rnd.uniform(0, 3), 0))
    for x, z, s in ((-20, 40, 4.4), (30, 44, 5), (-34, 26, 4)):
        nube3d(x, 104, z, s, int(x + 60), "ffffff")
    sol((50, 0, 142), 3.9, "fff0dc", .03)
    area((0, -5.4, 4.5), (0, 0, .8), 170, 3.5, "ffeef0")
    camara(-5.5, 1.42, 1.85, 71)


def submarino():
    """fondo del mar: corales, peces, algas, rayos de sol y un cofre con una guitarra"""
    cielo_degrade([(0, "0a4a70"), (.3, "0e6c98"), (.7, "2aa6cc"), (1, "9af0f4")], .95)
    rnd = random.Random(127)
    # arena con dibujo de luz
    m, nt, b = nuevo("arena")
    t = textura(nt, "ShaderNodeTexNoise", 1.4, Detail=8)
    q = rampa(nt, t.outputs["Fac"], [(.3, "b8a884"), (.7, "eadcb4")])
    nt.links.new(q.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = .95
    o_ = textura(nt, "ShaderNodeTexWave", 2.6, (.5, 1, 1), Distortion=6, Detail=3)
    o_.bands_direction = "Y"
    relieve(nt, b, o_.outputs["Fac"], .5, .05)

    def caustica(nt, b, esc, fza, sup=False):
        ru = textura(nt, "ShaderNodeTexNoise", esc * .8, Detail=2)
        vo = textura(nt, "ShaderNodeTexVoronoi", esc)
        vo.feature = "SMOOTH_F1"
        mz = nt.nodes.new("ShaderNodeMix")
        mz.data_type = "VECTOR"
        mz.inputs[0].default_value = .16
        nt.links.new(vo.inputs["Vector"].links[0].from_socket, mz.inputs[4])
        nt.links.new(ru.outputs["Color"], mz.inputs[5])
        nt.links.new(mz.outputs[1], vo.inputs["Vector"])
        ra = rampa(nt, vo.outputs["Distance"], [(.3, "0a5a80"), (.55, "2c9cc0"), (.75, "a8f0f4"), (.95, "f0ffff")] if sup else [(.36, "000000"), (.6, "4ab8c8"), (.8, "e8ffff")])
        nt.links.new(ra.outputs["Color"], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = fza
    caustica(nt, b, 2.1, .3)
    alt = lambda x, y: .2 * ruido(x * .3, y * .3, 4, 4) * smooth((math.hypot(x, max(0, y + .5)) - 1) / 1.6) + .7 * smooth((y - 6) / 9) * max(0, ruido(x * .16, y * .16, 7, 3) + .35) + .35 * smooth((abs(x) - 2.2) / 3)
    terreno(alt, -16, 16, -7, 26, 280, m)
    # superficie vista desde abajo
    m2, nt, b = nuevo("sup")
    b.inputs["Base Color"].default_value = rgb("0a5a80")
    caustica(nt, b, .85, 1.15, True)
    caja(0, 14, 11.5, 60, 60, .02, m2, 0)
    # rayos de luz
    mr, nt, b = nuevo("rayo")
    tr, em, mx = nt.nodes.new("ShaderNodeBsdfTransparent"), nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeMixShader")
    tc, sx = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sx.inputs[0])
    a1 = rampa(nt, sx.outputs["X"], [(0, "000000"), (.5, "ffffff"), (1, "000000")])
    a2 = rampa(nt, sx.outputs["Z"], [(0, "000000"), (.35, "3a3a3a"), (1, "b0b0b0")])
    mu, mu2 = nt.nodes.new("ShaderNodeMath"), nt.nodes.new("ShaderNodeMath")
    mu.operation = mu2.operation = "MULTIPLY"
    mu2.inputs[1].default_value = .2
    nt.links.new(a1.outputs["Color"], mu.inputs[0])
    nt.links.new(a2.outputs["Color"], mu.inputs[1])
    nt.links.new(mu.outputs[0], mu2.inputs[0])
    em.inputs["Color"].default_value, em.inputs["Strength"].default_value = rgb("c8fbff"), 1.1
    nt.links.new(mu2.outputs[0], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
    for k in range(9):
        x, y, w = rnd.uniform(-5, 4.5), rnd.uniform(2.5, 11), rnd.uniform(1.2, 2.8)
        me = bpy.data.meshes.new("ra")
        me.from_pydata([(-w * .5, 0, 0), (w * .5, 0, 0), (w * .5, 0, 12.4), (-w * .5, 0, 12.4)], [], [(0, 1, 2, 3)])
        o = pone(objeto("ra", me, (x, y, 0), (0, .24 + rnd.uniform(-.05, .05), 0)), mr)
        o.visible_shadow = False
    pi = [revoque(a, c, 3, .8) for a, c in (("5a6a70", "8a9a94"), ("4a5a68", "7a8c8c"), ("6a6a72", "9a948c"))]
    for k, (x, y, r) in enumerate(((-2.9, 2.2, .85), (3.0, 1.7, .8), (-2.3, 4.2, .6), (2.5, 4.6, .75), (-4.6, 7, 1.7), (4.8, 8, 1.9), (-1.0, 9, .8), (1.6, 11, 1.2), (-2.6, .4, .4), (2.9, -.2, .42))):
        roca(x, y, alt(x, y) + r * .25, r, pi[k % 3], k, (1, 1, .85), 5)

    def ramas(x, y, z, s, mat, sem, prof=4):
        r = random.Random(sem)

        def ra(p, d, l, g, n):
            q = p + d * l
            caño([tuple(p), tuple(p + d * l * .5 + Vector((r.uniform(-.1, .1), r.uniform(-.1, .1), 0)) * l), tuple(q)], g, mat)
            bola(*q, g * 1.02, mat)
            if n:
                for _ in range(2 + (n > 2)):
                    ra(q, (d + Vector((r.uniform(-.8, .8), r.uniform(-.8, .8), r.uniform(0, .5)))).normalized(), l * r.uniform(.68, .85), g * .74, n - 1)
        for _ in range(3):
            ra(Vector((x, y, z)), Vector((r.uniform(-.5, .5), r.uniform(-.4, .4), 1)).normalized(), .26 * s, .05 * s, prof)

    def tubos(x, y, z, s, mat, sem):
        r = random.Random(sem)
        for k in range(8):
            a, q, h = r.uniform(0, 6.28), r.uniform(0, .26) * s, r.uniform(.4, 1) * s
            torno([(.06 * s, 0), (.075 * s, h * .5), (.095 * s, h), (.08 * s, h * 1.01), (.06 * s, h * .9), (.0, h * .7)], mat, (x + q * math.cos(a), y + q * math.sin(a), z), (.3 * math.sin(a) * q / s * 3, .3 * math.cos(a) * q / s * 3, 0), 22)

    def cerebro(x, y, z, r, c1, c2):
        m, nt, b = nuevo("cer")
        w = textura(nt, "ShaderNodeTexWave", 3.2 / r * .5, Distortion=9, Detail=2)
        q = rampa(nt, w.outputs["Fac"], [(.3, c1), (.7, c2)])
        nt.links.new(q.outputs["Color"], b.inputs["Base Color"])
        relieve(nt, b, w.outputs["Fac"], 1, .06)
        roca(x, y, z, r, m, int(x * 10) % 9, (1, 1, .8), 5)

    def abanico(x, y, z, s, mat, sem):
        r = random.Random(sem)

        def ra(p, a, l, g, n):
            q = (p[0] + l * math.sin(a), p[1] + r.uniform(-.02, .02), p[2] + l * math.cos(a))
            caño([p, q], g, mat)
            if n:
                for d in (-1, 1):
                    ra(q, a + d * r.uniform(.2, .42), l * r.uniform(.76, .92), g * .78, n - 1)
        ra((x, y, z), 0, .24 * s, .026 * s, 7)
    co = {k: liso(c, .55, tela=.4) for k, c in dict(ro="ff5a80", na="ff8a34", am="ffcc3c", vi="9a58e8", ve="5ad08a", fu="e84ab8").items()}
    ramas(-1.95, 1.35, .1, 1.3, co["ro"], 1)
    ramas(2.05, 1.0, .1, 1.15, co["na"], 2)
    ramas(-3.1, 3.4, .7, 1.5, co["am"], 3)
    ramas(3.2, 3.6, .5, 1.6, co["vi"], 4)
    tubos(-2.45, .75, .1, .95, co["vi"], 5)
    tubos(2.75, 2.1, .4, 1.2, co["am"], 6)
    tubos(-1.7, 5.4, .1, 1.3, co["na"], 7)
    abanico(-2.75, 2.0, .7, 1.75, co["fu"], 8)
    abanico(2.6, 5.0, .5, 2.0, co["ro"], 9)
    abanico(-4.2, 6.3, 1.3, 2.4, co["vi"], 10)
    abanico(4.4, 7.2, 1.4, 2.5, co["na"], 11)
    cerebro(-2.3, .55, .15, .34, "3a9a78", "9ae8b8")
    cerebro(2.3, .15, .1, .3, "c86a3c", "ffc490")
    cerebro(1.55, 3.2, .1, .5, "8a4ab0", "e0a8f8")

    def anemona(x, y, z, s, mat, pun, sem):
        r = random.Random(sem)
        for _ in range(60):
            a, q, h = r.uniform(0, 6.28), r.uniform(0, .16) * s, r.uniform(.22, .36) * s
            p = (x + q * math.cos(a), y + q * math.sin(a), z)
            f_ = (x + (q + .13 * s) * math.cos(a) + .04 * s, y + (q + .13 * s) * math.sin(a), z + h)
            caño([p, (x + (q + .03) * math.cos(a), y + (q + .03) * math.sin(a), z + h * .6), f_], .013 * s, mat)
            bola(*f_, .02 * s, pun)
    anemona(1.45, -.35, 0, 1.15, liso("f0a0c8", .5), liso("fff0a0", .4), 1)
    anemona(-1.6, -.75, 0, .8, liso("8ae0d0", .5), liso("e8fff0", .4), 2)

    def pez(x, y, z, s, ang, c1, c2=None, inc=0):
        a, o_ = liso(c1, .3, barniz=.7), liso(c2 or c1, .35, barniz=.6)
        ne, bl = liso("101014", .1, barniz=1), liso("ffffff", .3)
        pz = [bola(0, 0, 0, .2, a, (1.25, .42, .72)), recorte([(.2, 0), (.42, .16), (.37, 0), (.42, -.16)], o_, (0, -.01, 0), 1, .02), recorte([(-.12, .12), (.02, .25), (.15, .1)], o_, (0, -.008, 0), 1, .016),
              recorte([(-.02, -.12), (.08, -.22), (.12, -.1)], o_, (0, -.008, 0), 1, .016)]
        for d in (-1, 1):
            pz += [bola(-.165, d * .055, .03, .03, bl), bola(-.178, d * .07, .032, .017, ne)]
        pz.append(recorte([(-.02, -.02), (.1, .04), (.1, -.07)], o_, (0, -.09, -.02), 1, .01, (0, 0, -.4)))
        if c2:
            for q, g in ((-.075, .034), (.075, .03)):
                pz.append(bola(q, 0, 0, .2, o_, (g / .2 * 1.1, .425 * math.sqrt(1 - (q / .25) ** 2) * 1.02, .72 * math.sqrt(1 - (q / .25) ** 2) * 1.02)))
        return grupo(pz, (x, y, z), s, (0, inc, ang))
    pez(1.3, -.55, .62, .82, .5, "ff7a1c", "ffffff")
    pez(1.72, -.1, .85, .62, 3.5, "ff7a1c", "ffffff")
    pez(-1.55, .3, 1.95, 1.25, 3.3, "2a7af0", "ffd83a", .1)
    pez(1.75, 1.1, 2.75, 1.4, .25, "ffd23a", "2a4ae0", -.1)
    pez(-1.15, 2.4, 3.4, 1.1, 2.9, "e84a9a", "ffe0f0")
    for k in range(34):
        a = k * .19
        pez(-2.6 + k * .17 + rnd.uniform(-.2, .2), 5.6 + 1.4 * math.sin(a) + rnd.uniform(-.4, .4), 3.6 + 1.15 * math.sin(a * 1.1) + rnd.uniform(-.35, .35), .62, .15 + .3 * math.cos(a), ("ffd84a", "ffb83a")[k % 2], None, .25 * math.cos(a))
    # algas
    al = [liso(c, .5, tela=.3) for c in ("2c8a4a", "4aa848", "1c7058", "8a9a34")]
    for k in range(46):
        s_ = rnd.choice([-1, 1])
        x, y = s_ * rnd.uniform(2.0, 4.6), rnd.uniform(1.0, 8)
        h, f1 = rnd.uniform(1.4, 4.6), rnd.uniform(0, 6)
        v = []
        for j in range(25):
            u = j / 24
            w = .07 * math.sin(math.pi * min(1, u + .1)) * (1 + .35 * math.sin(u * 40))
            cx = .28 * math.sin(u * 5 + f1) * u
            a = f1 + u * 2.5
            v += [(cx - w * math.cos(a), -w * math.sin(a), h * u), (cx + w * math.cos(a), w * math.sin(a), h * u)]
        me = bpy.data.meshes.new("al")
        me.from_pydata(v, [], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(24)])
        pone(objeto("al", me, (x, y, alt(x, y) - .05), (0, 0, 0)), al[k % 4], 0, True)
    # cofre con monedas y guitarra
    ma, hi = madera("3a2414", "7a5030", "x", .8, 0), liso("c89a3a", .3, 1)
    pz = [caja(0, 0, .2, .85, .5, .4, ma, .02), caja(0, 0, .4, .74, .4, .06, hi, .02)]
    for x in (-.38, 0, .38):
        pz.append(caja(x, 0, .2, .06, .52, .42, hi, .006))
    n = 18
    v = [(x, .27 * math.cos(math.pi * k / n), .24 * math.sin(math.pi * k / n)) for x in (-.425, .425) for k in range(n + 1)]
    me = bpy.data.meshes.new("ta")
    me.from_pydata(v, [], [(k, k + 1, n + 2 + k, n + 1 + k) for k in range(n)] + [tuple(range(n + 1)), tuple(range(2 * n + 1, n, -1))])
    pz.append(pone(objeto("ta", me, (0, .3, .47), (-1.0, 0, 0)), ma))
    mo = liso("ffc83a", .18, 1)
    for k in range(60):
        pz.append(cil(rnd.uniform(-.34, .34), rnd.uniform(-.18, .18), .44 + rnd.uniform(0, .06), .05, .012, mo, (rnd.uniform(-.7, .7), rnd.uniform(-.7, .7), 0), n=18))
    pz.append(guitarra((.02, -.05, .62), "acustica", "c8843c", .92, (math.radians(-10), math.radians(20), 0)))
    grupo(pz, (-1.56, .3, .0), 1.0, (0, 0, .3))
    for k in range(9):
        cil(-1.35 + rnd.uniform(-.4, .3), -.2 + rnd.uniform(-.25, .2), .02, .05, .012, mo, (rnd.uniform(-.2, .2), rnd.uniform(-.2, .2), 0), n=18)
    es = liso("ff6a3a", .7)
    recorte([(.17 * (1 if k % 2 == 0 else .42) * math.sin(k * math.pi / 5), .17 * (1 if k % 2 == 0 else .42) * math.cos(k * math.pi / 5)) for k in range(10)], es, (1.95, -1.15, .03), 1, .035, (-math.pi / 2 + .1, 0, .3))
    vi = liso("e8ffff", .02, vidrio=1)
    for k in range(46):
        x = rnd.choice((-1.2, 1.5, 2.6, -2.7)) + rnd.uniform(-.16, .16)
        bola(x, rnd.uniform(-.6, 2.4), rnd.uniform(.5, 6.5), rnd.uniform(.012, .05), vi)
    sol((24, 0, 118), 3.0, "d8fbff", .05)
    area((0, -5.4, 4.2), (0, .3, .8), 260, 3.6, "c8f0ff", None, False)
    niebla(.042, "4ac0e0", ((0, 9, 5), (34, 30, 12.9)))
    camara(-5.5, 1.4, 1.95, 71)


def feria():
    """feria de noche: vuelta al mundo, calesita, puestos a rayas, globos y luces"""
    cielo_degrade([(0, "ff8a6a"), (.1, "c85a8a"), (.3, "5a3a8a"), (1, "12123e")], .75)
    estrellas(260, 128, 95, 30, 95)
    rnd = random.Random(128)
    m, nt, b = nuevo("adoquin")
    br = textura(nt, "ShaderNodeTexBrick", 1.0, (2.1, 2.1, 1), Scale=1.0)
    br.inputs["Color1"].default_value, br.inputs["Color2"].default_value, br.inputs["Mortar"].default_value = rgb("4a4456"), rgb("5e5668"), rgb("22202c")
    br.inputs["Mortar Size"].default_value = .025
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    t = textura(nt, "ShaderNodeTexNoise", 1.1, Detail=6)
    q = rampa(nt, t.outputs["Fac"], [(.42, "141414"), (.6, "7a7a7a")])
    nt.links.new(q.outputs["Color"], b.inputs["Roughness"])
    relieve(nt, b, br.outputs["Color"], .5, .02)
    caja(0, 14, -.05, 46, 44, .1, m, 0)
    LUZ = {k: liso(k, .4, emite=e) for k, e in (("ffd070", 9), ("ff5a7a", 7), ("5ad0ff", 7), ("8aff9a", 6), ("ffffff", 8), ("c07aff", 7))}
    cols = list(LUZ.values())
    ac = liso("e8e4f0", .3, .6)

    # vuelta al mundo
    pz, R = [], 6.1
    for y in (-.55, .55):
        for r, g in ((R, .07), (R * .93, .04), (R * .35, .04)):
            pz.append(aro(0, y, 0, r, g, ac, (math.pi / 2, 0, 0)))
        for k in range(16):
            a = k * math.pi / 8
            pz.append(caño([(0, y, 0), (R * math.cos(a), y, R * math.sin(a))], .028, ac))
            for j in range(9):
                r = R * (.4 + .065 * j)
                pz.append(bola(r * math.cos(a), y - .06, r * math.sin(a), .05, cols[(k + j) % 2 * 3 if j % 2 else 0]))
        for k in range(96):
            a = k * math.pi / 48
            pz.append(bola(R * math.cos(a), y - .1, R * math.sin(a), .075, cols[(k // 2) % 5]))
    pz.append(cil(0, 0, 0, .34, 1.5, liso("ff4a6a", .3, barniz=.7), (math.pi / 2, 0, 0)))
    pz.append(cil(0, -.8, 0, .5, .06, cols[0], (math.pi / 2, 0, 0)))
    for k in range(16):
        a = k * math.pi / 8 + .1
        c = liso(("e8384a", "f0a828", "2a9ad8", "3ab070", "a84ad0")[k % 5], .3, barniz=.7)
        x, z = R * math.cos(a), R * math.sin(a) - .55
        pz += [cil(x, 0, z, .36, .42, c, r2=.43, n=24), torno([(.5, .62), (.3, .78), (.04, .9)], c, (x, 0, z), n=24), cil(x, 0, z + .4, .02, .7, ac, n=8), bola(x, -.36, z + .55, .05, cols[0])]
    grupo(pz, (-1.9, 17.5, 7.2), 1, (0, 0, .16))
    for s in (-1, 1):
        for y in (-1.0, 1.0):
            caño([(-1.9, 17.5 + y * .8, 7.2), (-1.9 + s * 3.0, 17.5 + y * 1.6, 0)], .13, liso("f0ecf8", .35, .3))
    punto((-1.9, 15.5, 7.2), 420, "ffb0c0", .8)

    def techo(x, y, z, r, h, c1, c2, n=16):
        v, f, mi = [(0, 0, h)], [], []
        for j, (q, zz) in enumerate(((.35, .62), (.7, .3), (1, 0), (1.0, -.24))):
            v += [(r * q * math.cos(2 * math.pi * k / 96), r * q * math.sin(2 * math.pi * k / 96), h * zz if zz >= 0 else zz * (1 + .5 * abs(math.sin(math.pi * k / 6)))) for k in range(96)]
        for k in range(96):
            f.append((0, 1 + k, 1 + (k + 1) % 96))
            mi.append((k * n // 96) % 2)
            for j in range(3):
                f.append((1 + j * 96 + k, 1 + (j + 1) * 96 + k, 1 + (j + 1) * 96 + (k + 1) % 96, 1 + j * 96 + (k + 1) % 96))
                mi.append((k * n // 96) % 2)
        me = bpy.data.meshes.new("tc")
        me.from_pydata(v, [], f)
        for c in (c1, c2):
            me.materials.append(tela(c, None, 90))
        for q, k in zip(me.polygons, mi):
            q.material_index = k
        o = objeto("tc", me, (x, y, z), (0, 0, 0))
        o.modifiers.new("s", "SOLIDIFY").thickness = .02
        for k in range(40):
            a = k * math.pi / 20
            bola(x + r * 1.02 * math.cos(a), y + r * 1.02 * math.sin(a), z + .04, .045, cols[0])
        return o
    # calesita
    cx, cy = 3.5, 9.2
    techo(cx, cy, 3.3, 2.5, 1.5, "e8384a", "fff0dc", 24)
    cil(cx, cy, .2, 2.4, .4, liso("e8384a", .3, barniz=.7), bisel=.04)
    cil(cx, cy, .42, 2.45, .06, liso("f8c850", .3, .7))
    cil(cx, cy, 1.9, .55, 3.0, liso("fff0dc", .3, barniz=.5))
    for k in range(18):
        a = k * math.pi / 9
        bola(cx + .57 * math.cos(a), cy + .57 * math.sin(a), 1.2 + .9 * (k % 3), .05, cols[k % 5])
    CAB = [(-.5, .28), (-.62, .34), (-.6, .44), (-.45, .5), (-.38, .6), (-.33, .5), (-.22, .36), (-.05, .28), (.22, .28), (.36, .3), (.5, .16), (.46, -.02), (.4, .1), (.36, .02), (.46, -.2), (.4, -.38), (.32, -.36), (.34, -.2), (.22, .0),
           (-.1, .0), (-.24, -.12), (-.36, -.1), (-.3, -.3), (-.38, -.32), (-.46, -.06), (-.3, .06), (-.32, .18), (-.4, .32)]
    for k in range(9):
        a = -math.pi / 2 + (k - 4) * .62
        x, y, z = cx + 1.75 * math.cos(a), cy + 1.75 * math.sin(a), 1.35 + .22 * math.sin(k * 2.1)
        c = liso(("fff4e8", "f8d0e0", "c8e4ff", "ffe0a0")[k % 4], .3, barniz=.8)
        recorte(CAB, c, (x, y, z), 1.0, .2, (0, 0, a + math.pi / 2))
        cil(x, y, 1.85, .03, 2.9, liso("f8c850", .2, 1), n=12)
        caja(x, y, z + .33, .26, .24, .06, liso(("e8384a", "2a6ad8")[k % 2], .4), .02, (0, 0, a + math.pi / 2))
    punto((cx, cy - 1.6, 2.9), 130, "ffd090", .5)

    # puestos
    def puesto(x, y, ang, c1, c2, cosas):
        a, p, h = 2.3, 1.5, 2.55
        pz = [caja(0, -p / 2, .5, a, .16, 1.0, liso(c1, .4, barniz=.4), .02), caja(0, -p / 2 - .05, 1.03, a + .16, .42, .07, madera("6a4226", "b88454", "x", .4, .3), .015), caja(0, p / 2, 1.3, a, .06, 2.6, liso("3a2440", .8), .01)]
        for k in range(5):
            pz.append(caja(-a / 2 + (k + .5) * a / 5, -p / 2 - .09, .5, a / 10, .02, .82, liso(c2, .4, barniz=.4), .008))
        for s in (-1, 1):
            pz.append(caja(s * a / 2, 0, 1.3, .08, p, 2.6, liso("fff0dc", .5), .01))
        n = 60
        v = [(-a * .56 + a * 1.12 * i / n, yy, zz + (.03 * math.sin(i / n * 60) if j == 3 else 0)) for j, (yy, zz) in enumerate(((p / 2 + .05, h + .55), (-p * .1, h + .42), (-p * .95, h), (-p * .97, h - .28))) for i in range(n + 1)]
        me = bpy.data.meshes.new("to")
        me.from_pydata(v, [], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(3) for i in range(n)])
        for c in (c1, c2):
            me.materials.append(tela(c, None, 90))
        for k, q in enumerate(me.polygons):
            q.material_index = ((k % n) // 6) % 2
        o = objeto("to", me, (0, 0, 0), (0, 0, 0))
        o.modifiers.new("s", "SOLIDIFY").thickness = .015
        pz.append(o)
        for k in range(13):
            pz.append(bola(-a * .54 + a * 1.08 * k / 12, -p * .99, h - .33, .045, cols[0]))
        pz += cosas(a, p)
        grupo(pz, (x, y, 0), 1, (0, 0, ang))
        punto((x - .3 * math.sin(-ang), y - .15, 2.2), 55, "ffd090", .25)

    def guitarras_(a, p):
        r = [guitarra((-.75 + .5 * k, p / 2 - .12, 1.75), t, c, .95, (0, .08 * (-1) ** k, 0)) for k, (t, c) in enumerate((("acustica", "d8944a"), ("electrica", "2aa0c8"), ("electrica", "e8483a"), ("criolla", "b8702c")))]
        return r + [bola(-.8 + .32 * k, -p / 2, 1.17, .1, liso(("ff5a7a", "ffd04a", "5ac8ff")[k % 3], .4), (1, 1, 1.1)) for k in range(6)]

    def dulces(a, p):
        r = []
        for k in range(7):
            x = -.95 + k * .32
            r += [cil(x, -p / 2, 1.2, .012, .3, liso("fff8e8", .5), n=8), roca(x, -p / 2, 1.42, .14, liso(("ff9ac8", "9ad8ff", "ffd0e8")[k % 3], .9, tela=.6), k, (1, 1, 1.15), 3)]
        for k in range(8):
            r.append(cil(-.9 + k * .26, p / 2 - .12, 1.7 + .5 * (k % 2), .15, .04, liso(("ff4a5a", "ffc83a", "4ac878", "4a9aff")[k % 4], .15, barniz=1), (math.pi / 2, 0, 0)))
        return r
    puesto(-2.75, 2.7, .62, "e8384a", "fff0dc", guitarras_)
    puesto(2.9, 3.1, -.62, "2a8ad0", "fff0dc", dulces)
    puesto(-4.6, 8.6, .35, "f0a828", "fff0dc", dulces)
    # guirnaldas de luces
    for (x0, y0, z0), (x1, y1, z1), n in (((-3.4, .5, 4.4), (3.4, 1.5, 4.6), 17), ((-4, 4.5, 5.2), (4, 5.5, 5.0), 17), ((-3.2, -1.8, 4.5), (-3.8, 8, 4.8), 14), ((3.2, -1.8, 4.5), (3.9, 8, 4.8), 14)):
        P_ = [(x0 + (x1 - x0) * k / 40, y0 + (y1 - y0) * k / 40, z0 + (z1 - z0) * k / 40 - .75 * math.sin(math.pi * k / 40)) for k in range(41)]
        caño(P_, .008, liso("181818", .6))
        for k in range(n):
            x, y, z = P_[int((k + .5) * 40 / n)]
            bola(x, y, z - .08, .06, cols[k % 5])
    # globos y guitarra en un banquito
    gl = [liso(c, .12, barniz=1) for c in ("ff3a4a", "ffc82a", "2a9aff", "3ac870", "ff7ac0", "a05aff")]
    for k in range(13):
        a = k * 2.4
        x, y, z = -1.62 + .3 * math.cos(a) * (.4 + k / 13), -.1 + .22 * math.sin(a), 2.35 + .07 * k
        bola(x, y, z, .165, gl[k % 6], (1, 1, 1.2))
        caño([(x, y, z - .19), (-1.62 + .3 * (x + 1.62), -.1, 1.4), (-1.62, -.1, .75)], .0035, liso("f0f0f0", .6))
    caja(-1.62, -.1, .36, .3, .3, .72, liso("e8384a", .35, barniz=.6), .03)
    ma = madera("5a3218", "b07a44", "z", .4, .4)
    cil(1.62, -.1, .58, .24, .05, ma, n=36)
    for k in range(4):
        a = k * math.pi / 2 + .7
        caño([(1.62 + .15 * math.cos(a), -.1 + .15 * math.sin(a), .57), (1.62 + .24 * math.cos(a), -.1 + .24 * math.sin(a), 0)], .018, ma)
    guitarra((1.62, -.12, .9), "acustica", "e09a4a", 1.15, (math.radians(-12), math.radians(-10), 0))
    for k in range(260):
        x = rnd.uniform(-4, 4)
        caja(x, rnd.uniform(-4, 6), .006, .05, .035, .004, liso(rnd.choice(("ff5a7a", "ffd04a", "5ac8ff", "8aff9a", "ffffff")), .6) if k < 5 else bpy.data.materials[rnd.randrange(4)] if False else gl[k % 6], 0, (0, 0, x))
    for x, y, z, h in ((-5.5, 24, 3, "ff9ac0"), (5, 26, 3, "8ac8ff")):
        punto((x, y, z), 300, h, 1)
    area((0, -5.4, 4.2), (0, .2, .8), 115, 3.4, "ffd8e0", None, False)
    niebla(.005, "ffc0d8", ((0, 10, 5), (30, 34, 11)))
    camara(-5.5, 1.4, 2.05, 71)


def grecia():
    """ruinas de un templo griego frente al mar, con olivos y una lira"""
    cielo_degrade([(0, "ffe0b0"), (.16, "ffd0a8"), (.42, "9ac0e4"), (1, "3a74c0")], 1.0)
    rnd = random.Random(129)
    mar, nt, b = nuevo("marmol")
    t = textura(nt, "ShaderNodeTexNoise", 2.2, (1, 1, .5), Detail=12, Roughness=.65, Distortion=1.2)
    q = rampa(nt, t.outputs["Fac"], [(.34, "b09a7c"), (.46, "e4d6bc"), (.62, "f6eeda"), (.8, "d8c4a0")])
    nt.links.new(q.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = .62
    relieve(nt, b, t.outputs["Fac"], .45, .03)
    agua(-90, 90, 24, 130, -4.6, "1a6aa0", .3, .5, .09)
    for x, y, a, h in ((-22, 74, 17, 8), (14, 86, 22, 9), (44, 80, 15, 7), (-52, 88, 20, 9)):
        terreno(lambda u, v, x=x, y=y, a=a, h=h: h * max(0, 1 - math.hypot((u - x) / a, (v - y) / 9) ** 1.5) * (1 + .35 * ruido(u * .12, v * .12, 2, 4)) - 5, x - a * 1.2, x + a * 1.2, y - 11, y + 11, 90, revoque("8a7a8a", "b09a94", .5, .5))
    pas_ = revoque("8a8a4a", "b0a864", 1.5, .7)
    alt = lambda x, y: .1 * ruido(x * .4, y * .4, 3, 4) * smooth((abs(x) - 1.2) / 1) - 5 * smooth((y - 17 - 1.2 * math.sin(x * .5)) / 4) + .7 * smooth((abs(x) - 3.4) / 4)
    terreno(alt, -22, 22, -7, 25, 280, pas_)
    # piso de losas
    for j in range(24):
        for i in range(5):
            x, y = (i - 2) * .84 + (.42 if j % 2 else 0) - .2, -5.2 + j * .72
            if rnd.random() < .93:
                caja(x + rnd.uniform(-.015, .015), y, .005 + rnd.uniform(-.018, .012), .8, .68, .1, mar, .02, (rnd.uniform(-.008, .008), rnd.uniform(-.008, .008), rnd.uniform(-.015, .015)))

    def columna(x, y, h, rota=False, r=.3):
        n, m_ = 120, 14
        v = []
        for j in range(m_ + 1):
            u = j / m_
            R = r * (1 - .16 * u + .03 * math.sin(math.pi * u))
            for k in range(n):
                a = 2 * math.pi * k / n
                e = R * (1 - .075 * abs(math.sin(a * 10)) ** .7)
                z = h * u
                if rota and j == m_:
                    z += .22 * math.cos(a + x) + .1 * ruido(math.cos(a) * 2, math.sin(a) * 2, x, 3)
                v.append((e * math.cos(a), e * math.sin(a), z))
        f = [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(m_) for k in range(n)] + [tuple(range(m_ * n, m_ * n + n))]
        me = bpy.data.meshes.new("col")
        me.from_pydata(v, [], f)
        pone(objeto("col", me, (x, y, .3), (0, 0, x)), mar)
        caja(x, y, .1, r * 2.8, r * 2.8, .16, mar, .02)
        torno([(r * 1.3, .17), (r * 1.34, .22), (r * 1.12, .26), (r * 1.18, .3), (r, .32)], mar, (x, y, 0), n=60)
        if not rota:
            torno([(r * .84, 0), (r * .9, .05), (r * 1.2, .18), (r * 1.24, .22)], mar, (x, y, h + .3), n=60)
            caja(x, y, h + .58, r * 2.7, r * 2.7, .13, mar, .02)
    for k, (y, izq, der) in enumerate(((1.1, 0, 2.3), (3.7, 0, 0), (6.3, 1.4, 0), (8.9, 0, 0))):
        columna(-2.15, y, izq or 4.3, bool(izq))
        columna(2.15, y, der or 4.3, bool(der))
    for s, y0, y1 in ((-1, .7, 4.1), (1, 3.3, 9.3)):
        caja(s * 2.15, (y0 + y1) / 2, 5.18, .72, y1 - y0, .36, mar, .03)
        caja(s * 2.15, (y0 + y1) / 2, 5.45, .86, y1 - y0 + .1, .16, mar, .03)
    # frente del templo al fondo
    for k in range(6):
        columna(-2.6 + k * 1.04, 13.4, 3.5, False, .24)
    for z, a, p in ((.05, 6.9, 3.4), (.15, 6.4, 3.0), (.25, 6.0, 2.7)):
        caja(0, 14.2, z, a, p, .12, mar, .02)
    caja(0, 13.4, 4.72, 6.2, .8, .45, mar, .03)
    for k in range(13):
        caja(-2.85 + k * .475, 12.97, 4.72, .15, .06, .34, mar, .012)
    caja(0, 13.4, 5.0, 6.5, 1.0, .13, mar, .03)
    recorte([(-3.25, 0), (3.25, 0), (0, 1.15)], mar, (0, 13.0, 5.07), 1, .8)
    recorte([(-2.6, .12), (2.6, .12), (0, .95)], liso("7a5a4a", .9), (0, 12.985, 5.07), 1, .02)
    for k in range(7):
        x = -1.5 + k * .5
        h = .8 * (1 - abs(x) / 2.6) - .12
        bola(x, 12.95, 5.25 + h * .75, .075, mar, (1, .6, 1.1))
        cil(x, 12.95, 5.2 + h * .3, .085, h * .75, mar, r2=.055, n=16)
    # restos caídos
    for x, y, z, r, a in ((-1.75, -.55, .27, .27, 1.2), (3.0, .2, .28, .29, .4)):
        o = cil(x, y, z, r, .55, mar, (math.pi / 2, 0, a), .03, n=40)
    for k in range(26):
        s = rnd.choice([-1, 1])
        r = rnd.uniform(.05, .2)
        x, y = s * rnd.uniform(1.5, 3.4), rnd.uniform(-2.5, 7)
        roca(x, y, alt(x, y) + r * .3, r, mar, k, (1.2, 1, .7), 3)
    # olivos y cipreses
    cor = madera("4a3a2c", "8a7458", "z", .95, 0, 2)
    ol = hojas(1300, .55, .085, [liso(c, .6) for c in ("6a7a4a", "8a9a68", "a8b48a", "56683c")], 3)
    for x, y, s in ((-3.5, 2.2, 1.15), (3.9, 5.2, 1.3), (-4.6, 7.5, 1.4), (5.2, 11, 1.5), (-6, 13, 1.4)):
        z = alt(x, y)
        P_ = [(x + .16 * math.sin(k * 1.3), y, z + k * .28 * s) for k in range(7)]
        for k in range(6):
            caño([P_[k], P_[k + 1]], (.17 - .015 * k) * s, cor)
            bola(*P_[k + 1], (.165 - .015 * k) * s, cor)
        for k in range(15):
            a, q = rnd.uniform(0, 6.28), rnd.uniform(.1, .95)
            copia(ol, (x + q * math.cos(a) * s, y + q * math.sin(a) * s, z + rnd.uniform(1.75, 2.75) * s), s * rnd.uniform(.7, 1.05), (a, q, a * 2))
    ci = hojas(1500, .5, .08, [liso(c, .7) for c in ("2c4a30", "3c5c38", "4a6c40")], 5)
    for x, y, h in ((-3.4, 11.5, 5.5), (3.9, 12.5, 6.2), (-5.0, 15, 6.4), (6.2, 15, 6)):
        for k in range(12):
            u = k / 11
            copia(ci, (x, y, alt(x, y) + .3 + h * u), (.95 * math.sin(math.pi * (1 - u) ** .75 * .92 + .18), .95 * math.sin(math.pi * (1 - u) ** .75 * .92 + .18), .75), (0, 0, k))
    pa = [mata(70, .14, .3, liso(c, .85), k, .007, .5) for k, c in enumerate(("a8a050", "8a9a48", "c0b068"))]
    for _ in range(420):
        x, y = rnd.uniform(-5, 5), rnd.uniform(-3.4, 11)
        if abs(x) > 1.9 or rnd.random() < .1:
            copia(rnd.choice(pa), (x, y, alt(x, y) + .02), rnd.uniform(.4, 1.1), (0, 0, x))
    fl = [liso(c, .5) for c in ("e8486a", "f4a0c0", "fff0f0")]
    for k in range(120):
        x, y = rnd.choice([-1, 1]) * rnd.uniform(1.6, 3.8), rnd.uniform(-2.8, 4)
        bola(x, y, alt(x, y) + rnd.uniform(.14, .3), .026, fl[k % 3])
    # lira y ánfora sobre un pedestal
    caja(1.68, -.15, .3, .62, .5, .6, mar, .03)
    caja(1.68, -.15, .62, .74, .6, .07, mar, .02)
    oro = liso("e8b440", .22, 1)
    pz = [silueta([(-.2, .0), (-.17, -.13), (0, -.19), (.17, -.13), (.2, .0), (.1, .06), (-.1, .06)], .07, madera("5a2e14", "b06a34", "x", .3, .6), .015)]
    for s in (-1, 1):
        pz.append(caño([(s * x, 0, z) for x, z in ((.15, .02), (.25, .16), (.27, .32), (.2, .46), (.19, .56), (.25, .63))], .02, oro))
        pz.append(bola(s * .25, 0, .64, .03, oro))
    pz.append(cil(0, 0, .5, .014, .46, oro, (0, math.pi / 2, 0), n=16))
    for k in range(7):
        pz.append(caño([((k - 3) * .036, -.045, -.07), ((k - 3) * .042, -.018, .5)], .0025, liso("fff4d8", .3)))
    grupo(pz, (1.68, -.12, .86), 1.12, (math.radians(-12), 0, math.radians(-10)))
    ba, ne = revoque("a8522c", "c86a3c", 7, .25), liso("1c1614", .4, barniz=.3)
    A = [(.06, 0), (.08, .03), (.07, .06), (.17, .24), (.21, .42), (.18, .56), (.09, .66), (.07, .78), (.1, .84), (.085, .85)]
    pz = [torno(A, ba, n=60)]
    for z, r in ((.36, .204), (.5, .203)):
        pz.append(aro(0, 0, z, r, .009, ne))
    for k in range(22):
        a = k * 2 * math.pi / 22
        pz.append(caja(.21 * math.cos(a), .21 * math.sin(a), .43, .014, .035, .07, ne, 0, (0, 0, a)))
    for s in (-1, 1):
        pz.append(caño([(s * x, 0, z) for x, z in ((.075, .76), (.17, .77), (.21, .7), (.19, .56))], .016, ba))
    grupo(pz, (-1.62, .35, .05), 1.15, (0, 0, .3))
    for x, z, s in ((-26, 30, 4.5), (4, 44, 5), (30, 38, 4)):
        nube3d(x, 104, z, s, int(x + 60), "ffe4d0")
    sol((63, 0, 152), 4.0, "ffdca8", .02)
    area((0, -5.4, 4.5), (0, 0, .8), 210, 3.5, "ffe6cc")
    camara(-5.5, 1.42, 1.95, 71)


def tubo(pts, radios, mat, costillas=0, hondo=.12, n=48, cerrar=True):
    """tubo que sigue un camino, con radio variable y costillas (cactus, columnas torcidas, sogas gruesas)"""
    P_ = [Vector(p) for p in pts]
    v, m = [], len(P_)
    u = None
    for j, p in enumerate(P_):
        d = (P_[min(m - 1, j + 1)] - P_[max(0, j - 1)]).normalized()
        if u is None:
            u = d.cross(Vector((0, 1, 0)))
            if u.length < .1:
                u = d.cross(Vector((1, 0, 0)))
        u = (u - d * u.dot(d)).normalized()
        w = d.cross(u)
        for k in range(n):
            a = 2 * math.pi * k / n
            r = radios[j] * (1 - (hondo * abs(math.cos(a * costillas / 2)) if costillas else 0))
            v.append(tuple(p + (u * math.cos(a) + w * math.sin(a)) * r))
    f = [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(m - 1) for k in range(n)]
    if cerrar:
        f += [tuple(range(n)), tuple(range((m - 1) * n, m * n))]
    me = bpy.data.meshes.new("tubo")
    me.from_pydata(v, [], f)
    return pone(objeto("tubo", me, (0, 0, 0), (0, 0, 0)), mat, 0, True)


def barril(x, y, s=1, mad=None, rot=(0, 0, 0), z=0):
    ma, hi = mad or madera("4a2a16", "9a6638", "z", .7, .1), liso("3a3634", .5, .8)
    pz = [torno([(0, 0), (.24, 0), (.29, .16), (.31, .36), (.29, .56), (.24, .72), (.22, .72), (.22, .69), (0, .69)], ma, n=40)]
    for zz, r in ((.06, .262), (.2, .3), (.52, .3), (.66, .262)):
        pz.append(torno([(r - .004, zz - .022), (r + .006, zz - .02), (r + .006, zz + .02), (r - .004, zz + .022)], hi, n=40))
    return grupo(pz, (x, y, z), s, rot)


def oeste():
    """pueblo del oeste al atardecer: cantina, torre de agua, cactus y mesetas rojas"""
    cielo_degrade([(0, "ffe09a"), (.13, "ffa45c"), (.4, "e0708a"), (1, "4a3f90")], 1.0)
    rnd = random.Random(130)
    MES = ((-20, 78, 13, 17), (11, 86, 10, 21), (30, 76, 14, 13), (-44, 84, 14, 15), (-3, 92, 6, 12))

    def meseta(x, y):
        h = 0
        for px, py, r, a in MES:
            q = math.hypot(x - px, (y - py) * 1.2) / r + .16 * ruido(x * .16, y * .16, px, 4)
            h = max(h, a * (.32 * smooth((1.75 - q) / 1.0) + .68 * smooth((1.0 - q) / .16)))
        return h + .5 * ruido(x * .2, y * .2, 1, 4) - .5
    terreno(meseta, -75, 75, 52, 104, 300, por_altura([(0, "b8643c"), (.2, "c87448"), (.38, "9a4226"), (.45, "d0784c"), (.56, "a84a2c"), (.68, "dc8a5a"), (.8, "a04428"), (1, "e09a68")], 0, 21, .12, .3))
    tie = revoque("b0764a", "d8a070", 1.3, .6)
    terreno(lambda x, y: (.1 * ruido(x * .3, y * .3, 3, 4) + .02 * ruido(x * 3, y * 3, 1, 3)) * smooth((math.hypot(x, max(0, y + .6)) - 1.1) / 1.6) - .05 * math.exp(-((abs(x) - .75) / .16) ** 2) * smooth((y - 1) / 2), -40, 40, -7, 56, 300, tie)

    def tablas_(cx, a, z0, z1, y, mats, w=.2):
        n = max(1, round(a / w))
        return [caja(cx - a / 2 + (k + .5) * a / n, y, (z0 + z1) / 2, a / n - .012, .05, z1 - z0, mats[rnd.randrange(len(mats))], .006) for k in range(n)]
    bla, osc = liso("f0e2c4", .7), madera("3a2414", "6a4426", "z", .8, 0)
    vid = liso("ffc46a", .3, emite=2.4)

    def fachada(x, y, ang, a, h, colores, txt, tipo=0):
        ms = [madera(c, d, "z", .85, 0) for c, d in colores]
        pz = tablas_(0, a, .25, h, 0, ms) + [caja(0, 1.2, h * .42, a * .98, 2.3, h * .84, ms[0], 0), caja(0, -.03, h + .05, a + .2, .2, .14, bla, .02), caja(0, -.04, h - .72, a + .06, .1, .07, bla, .01), caja(0, -.75, .13, a + .1, 1.5, .24, osc, .02)]
        pz.append(caja(0, -.06, h - .34, a * .84, .06, .52, liso("3a1e12" if tipo else "7a1c18", .5, barniz=.3), .02))
        pz.append(letrero(txt, 0, -.1, h - .35, .42 if len(txt) < 7 else .34, liso("ffdc8a", .4, .2), .012, fuente="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"))
        t = madera("6a4428", "a87848", "x", .85, 0)
        pz.append(caja(0, -.78, 2.42, a + .25, 1.6, .07, t, .01, (.1, 0, 0)))
        for k in range(4):
            q = -a / 2 + .06 + k * (a - .12) / 3
            pz.append(cil(q, -1.42, 1.3, .05, 2.12, osc, n=16))
            pz += [caja(q + s * .13, -1.42, 2.18, .3, .04, .04, osc, .005, (0, s * .8, 0)) for s in (-1, 1)]
        for k in (0, 2):
            q = -a / 2 + .06 + (k + .5) * (a - .12) / 3
            pz += [caja(q, -1.42, .85, (a - .12) / 3, .05, .05, osc, .008), caja(q, -1.42, .45, (a - .12) / 3, .04, .04, osc, .008)]
        for sx in (-1, 1):
            pz += [caja(sx * a * .31, -.035, 1.42, .72, .05, 1.0, bla, .015), caja(sx * a * .31, -.055, 1.42, .6, .03, .88, vid, 0)]
            pz += [caja(sx * a * .31, -.08, 1.42, .03, .02, .88, bla, 0), caja(sx * a * .31, -.08, 1.42, .6, .02, .03, bla, 0)]
            if h > 4:
                pz += [caja(sx * a * .24, -.035, 3.05, .6, .05, .72, bla, .015), caja(sx * a * .24, -.055, 3.05, .49, .03, .61, vid, 0), caja(sx * a * .24, -.08, 3.05, .03, .02, .61, bla, 0)]
        pz.append(caja(0, -.03, 1.25, .95, .05, 2.05, bla, .015))
        pz.append(caja(0, -.05, 1.25, .8, .04, 1.95, vid if not tipo else osc, 0))
        if not tipo:
            for sx in (-1, 1):
                pz.append(caja(sx * .2, -.12, 1.15, .38, .04, .95, osc, .02))
                pz += [caja(sx * .2, -.15, .8 + j * .1, .3, .02, .05, madera("5a3820", "8a5c34", "x", .7, 0), .004, (.5, 0, 0)) for j in range(8)]
        grupo(pz, (x, y, 0), 1, (0, 0, ang))
        punto((x + 1.0 * math.sin(ang), y - 1.0 * math.cos(ang), 1.9), 36, "ffb868", .15)
    A = math.radians(60)
    fachada(-3.25, 2.6, A, 3.5, 4.7, (("7a3a26", "a85a3c"), ("8a4630", "b06444")), "SALOON")
    fachada(3.35, 3.0, -A, 3.4, 4.3, (("4a5a5c", "7a8c8a"), ("566a6a", "869a96")), "BANCO", 1)
    fachada(-3.7, 7.4, math.radians(75), 3.4, 4.0, (("8a7444", "b89c64"), ("9a8450", "c4a870")), "HOTEL", 1)
    fachada(3.8, 7.8, -math.radians(75), 3.4, 4.6, (("6a4a34", "94694a"), ("745440", "a07656")), "MÚSICA")
    fachada(-4.0, 12, math.radians(80), 3.4, 4.4, (("6a6a50", "94947a"), ("74745a", "a0a084")), "CORREO", 1)
    fachada(4.1, 12.6, -math.radians(80), 3.4, 4.0, (("8a4a34", "b46c50"), ("94543c", "bc785a")), "BARBERÍA", 1)
    # torre de agua
    ma = madera("5a3a22", "94683e", "z", .85, 0)
    pz = [cil(0, 0, 5.6, 1.25, 2.1, ma, n=48), torno([(1.45, 6.6), (1.4, 6.72), (0, 7.7)], madera("4a4644", "7a726a", "z", .8, 0), n=48), caja(0, 0, 4.5, 3.0, 3.0, .12, ma, .01)]
    for z in (4.85, 5.4, 5.95, 6.45):
        pz.append(aro(0, 0, z, 1.26, .025, liso("3a3634", .5, .8)))
    for sx in (-1, 1):
        for sy in (-1, 1):
            pz.append(caño([(sx * 1.05, sy * 1.05, 4.5), (sx * 1.5, sy * 1.5, 0)], .08, ma))
        pz += [caño([(-1.4, sx * 1.4, .8), (1.1, sx * 1.1, 4.2)], .03, ma), caño([(1.4, sx * 1.4, .8), (-1.1, sx * 1.1, 4.2)], .03, ma)]
    grupo(pz, (1.9, 21, 0), 1.0, (0, 0, .4))

    def cactus(x, y, h, sem, s=1):
        r = random.Random(sem)
        v = liso(("3f7a44", "4c8a4c", "356a3c")[sem % 3], .6, tela=.3)
        n = 22
        R = lambda k, m, g: g * (1 if k < m - 5 else math.sqrt(max(.0004, 1 - ((k - (m - 5)) / 4.02) ** 2)))
        tubo([(x, y, h * k / n) for k in range(n + 1)], [R(k, n + 1, .2 * s) for k in range(n + 1)], v, 14, .16, 70)
        for d in (-1, 1):
            z, l, sube = h * r.uniform(.32, .55), .42 * s, h * r.uniform(.22, .42)
            p = [(x + d * .1 * s, y, z)] + [(x + d * (.12 * s + l * math.sin(q * math.pi / 14)), y, z + .3 * s * (1 - math.cos(q * math.pi / 14))) for q in range(1, 8)] + [(x + d * (.12 * s + l), y, z + .3 * s + sube * q / 9) for q in range(1, 10)]
            tubo(p, [R(k, len(p), .115 * s) for k in range(len(p))], v, 12, .16, 50)
    cactus(-1.95, 16.5, 3.4, 1, 1.1)
    cactus(2.55, 5.6, 1.5, 2, .7)
    cactus(5.8, 24, 4, 3, 1.3)
    cactus(-7, 27, 4.2, 4, 1.3)
    # barriles, guitarra, rueda, poste y rodadora
    barril(1.72, -.05, 1.05)
    barril(2.25, .35, .95)
    guitarra((1.32, -.42, .47), "acustica", "d8924a", 1.12, (math.radians(-16), math.radians(12), 0))
    cu = liso("d8c8a8", .9)
    sil = [torno([(.2, 0), (.215, .012), (.12, .02), (.105, .03), (.1, .1), (.085, .13), (.03, .12), (0, .115)], tela("6a4426", "7a5030", 60), (1.74, -.06, .76), n=40, esc=(1.25, 1, 1.1)), aro(1.74, -.06, .795, .112, .008, liso("2a1a10", .6))]
    sil[1].scale = (1.25, 1, 1)
    r_ = madera("5a3a20", "9a6c40", "z", .8, 0)
    pz = [aro(0, 0, 0, .55, .04, r_, (math.pi / 2, 0, 0)), cil(0, 0, 0, .09, .16, r_, (math.pi / 2, 0, 0))]
    for k in range(10):
        a = k * math.pi / 5
        pz.append(cil(.3 * math.cos(a), 0, .3 * math.sin(a), .02, .46, r_, (0, math.pi / 2 - a, 0), n=10))
    grupo(pz, (-1.62, .55, .56), 1, (math.radians(-14), 0, .25))
    pj, rs = liso("c09a5c", .95), random.Random(9)
    for k in range(60):
        e = Euler((rs.uniform(0, 6), rs.uniform(0, 6), 0)).to_matrix()
        q = rs.uniform(.16, .27)
        caño([tuple(Vector((-.95, 5.2, .27)) + e @ Vector((q * math.cos(t * .5), q * math.sin(t * .5), .03 * math.sin(t * 1.5)))) for t in range(9)], .004, pj)
    pa = [mata(60, .12, .28, liso(c, .9), k, .006, .55) for k, c in enumerate(("c8a45c", "a88a48", "8a8a50"))]
    for _ in range(170):
        x, y = rnd.choice([-1, 1]) * rnd.uniform(1.35, 2.7), rnd.uniform(-3.2, 16)
        copia(rnd.choice(pa), (x, y, 0), rnd.uniform(.4, 1.1), (0, 0, x))
    for k in range(40):
        s = rnd.uniform(.03, .11)
        roca(rnd.choice([-1, 1]) * rnd.uniform(1.0, 3), rnd.uniform(-3, 9), s * .3, s, tie, k, (1, 1, .7), 3)
    bola(-1.5, 118, 9.5, 5.4, liso("ffd890", .8, emite=4))
    for x, z, s in ((-24, 33, 5), (13, 42, 5.5), (32, 29, 4)):
        nube3d(x, 106, z, s, int(x + 60), "ffb098")
    sol((66, 0, 158), 2.6, "ffb070", .02)
    sol((52, 0, -30), 1.0, "ffd0b8", .06)
    area((0, -5.4, 4.5), (0, .4, .9), 215, 3.5, "ffd8b8")
    camara(-5.5, 1.42, 1.9, 71)


def barco():
    """cubierta de un velero de madera en alta mar"""
    cielo_degrade([(0, "ffe8c8"), (.12, "f8d8c8"), (.36, "8cc8ec"), (1, "2a74c4")], 1.0)
    rnd = random.Random(131)
    # mar con olas de verdad
    m, nt, b = nuevo("mar")
    g, sx = nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(g.outputs["Position"], sx.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = -3.4, -1.9
    nt.links.new(sx.outputs["Z"], mr.inputs["Value"])
    q = rampa(nt, mr.outputs["Result"], [(0, "0a3a6a"), (.55, "146a96"), (.85, "3aa4b8"), (1, "e0f8f8")])
    nt.links.new(q.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = .08
    t = textura(nt, "ShaderNodeTexNoise", 1.3, Detail=8)
    relieve(nt, b, t.outputs["Fac"], .3, .12)
    ola = lambda x, y: -2.65 + .42 * math.sin(x * .32 + y * .5 + 1.4 * math.sin(y * .13)) * (1 - .3 * math.sin(x * .11)) + .3 * ruido(x * .35, y * .5, 2, 5)
    terreno(ola, -26, 26, 3, 42, 330, m)
    terreno(ola, -110, 110, 40, 118, 260, m)
    for x, y, a, h in ((-30, 96, 22, 10), (26, 104, 17, 7)):
        terreno(lambda u, v, x=x, y=y, a=a, h=h: h * max(0, 1 - math.hypot((u - x) / a, (v - y) / 9) ** 1.4) * (1 + .4 * ruido(u * .13, v * .13, 2, 4)) - 3.4, x - a * 1.2, x + a * 1.2, y - 11, y + 11, 90, revoque("6a7a8a", "8a9aa0", .5, .5))
    # cubierta curva que se angosta hacia la proa
    ms = [madera(c, d, "y", .6, .25) for c, d in (("7a4c28", "b8824e"), ("84542e", "c48e58"), ("6e4424", "a87444"))]
    ancho = lambda y: 3.5 * math.sqrt(max(.0, 1 - max(0, (y + 1) / 13.2) ** 2.4))
    sube = lambda y: .95 * max(0, (y - 1) / 11) ** 2
    n = 30
    for k in range(n):
        x0 = -3.5 + 7 * k / n
        pts = [(y / 2, ) for y in range(-14, 25)]
        v = []
        for (y,) in pts:
            w = ancho(y) / 3.5
            for d in (.006, 7 / n - .006):
                v.append(((x0 + d) * w, y, sube(y) + .06 * (1 - ((x0 + d) / 3.5) ** 2)))
        me = bpy.data.meshes.new("cu")
        me.from_pydata(v, [], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(len(pts) - 1)])
        o = pone(objeto("cu", me, (0, 0, 0), (0, 0, 0)), ms[rnd.randrange(3)])
        o.modifiers.new("s", "SOLIDIFY").thickness = -.05
    caja(0, 2.5, -.09, 6.2, 19, .06, liso("2a1a10", .9), 0)
    osc = madera("3a2010", "7a4a28", "y", .45, .4)
    lat = liso("e0b050", .22, 1)
    so = liso("d8c090", .95)
    ys = [y / 4 for y in range(-26, 49)]
    for s in (-1, 1):
        for z, g_ in ((.95, .06), (.1, .07)):
            caño([(s * ancho(y), y, sube(y) + z) for y in ys if ancho(y) > .05], g_, osc)
        y = -4.6
        while y < 11.6:
            x = s * ancho(y)
            if abs(x) > .3:
                torno([(.045, 0), (.05, .06), (.03, .14), (.05, .38), (.034, .62), (.05, .74), (.04, .85)], liso("f0e6d2", .4, barniz=.5), (x, y, sube(y) + .1), n=18)
            y += .34 if y < 8 else .24
    # palos, velas y cuerdas
    pal = madera("6a4020", "b07c48", "z", .45, .4)
    lona = tela("f4e8d0", "fff8ea", 60)

    def vela(x, y, z0, z1, a0, a1, pan):
        n, m_ = 40, 24
        v = [((x + (a0 + (a1 - a0) * j / m_) * (i / n - .5)), y + pan * math.sin(math.pi * i / n) * math.sin(math.pi * (.12 + .8 * j / m_)), z0 + (z1 - z0) * j / m_ + .22 * math.sin(math.pi * i / n) * (1 - j / m_)) for j in range(m_ + 1) for i in range(n + 1)]
        me = bpy.data.meshes.new("ve")
        me.from_pydata(v, [], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m_) for i in range(n)])
        o = pone(objeto("ve", me, (0, 0, 0), (0, 0, 0)), lona, 0, True)
        o.modifiers.new("s", "SOLIDIFY").thickness = .012
        cil(x, y, z1 + .05, .055, a1 + .5, pal, (0, math.pi / 2, 0), n=20)
        for k in range(9):
            q = x + a1 * (k / 8 - .5)
            aro(q, y, z1 + .04, .062, .011, so, (0, math.pi / 2, 0))
    for y, h, vs in ((5.4, 12, ((3.1, 6.0, 5.4, 4.6, .95), (6.35, 8.7, 4.4, 3.4, .75))), (10.4, 11, ((3.9, 6.4, 3.8, 3.2, .8), (6.7, 8.6, 3.0, 2.3, .6)))):
        cil(0, y, h / 2, .16, h, pal, n=32, r2=.09)
        for z in (.5, 2.6, 3.4):
            aro(0, y, z, .165, .02, lat)
        for z0, z1, a0, a1, p in vs:
            vela(0, y - .22, z0, z1, a0, a1, p)
        for s in (-1, 1):
            X = s * ancho(y)
            for k in range(4):
                caño([(X, y - .6 + k * .5, sube(y) + .95), (s * .12, y, h * .78)], .014, so)
            for j in range(11):
                u = j / 14
                a_, b_ = (X * (1 - u) + s * .12 * u), sube(y) + .95 + (h * .78 - sube(y) - .95) * u
                caño([(a_, y + (-.6) * (1 - u), b_), (a_, y + .9 * (1 - u), b_)], .009, so)
    caño([(0, 10.4, 10.4), (0, 15.6, 3.4)], .012, so)
    caño([(0, 5.4, 10.4), (0, 10.4, 6)], .012, so)
    cil(0, 14, 2.6, .1, 4.6, pal, (math.radians(-68), 0, 0), r2=.05)
    recorte([(0, 0), (1.5, -.12), (1.25, -.34), (1.5, -.6), (0, -.72)], tela("d83a34", None, 90), (.08, 5.4, 12.1), 1, .015)
    # timón
    pz = [aro(0, 0, 0, .42, .034, osc, (math.pi / 2, 0, 0)), aro(0, -.01, 0, .3, .012, lat, (math.pi / 2, 0, 0)), cil(0, 0, 0, .1, .12, osc, (math.pi / 2, 0, 0)), cil(0, -.07, 0, .05, .03, lat, (math.pi / 2, 0, 0))]
    for k in range(8):
        a = k * math.pi / 4 + .2
        e = [(r * math.cos(a), 0, r * math.sin(a)) for r in (.08, .3, .44, .52, .6)]
        tubo(e, [.018, .022, .016, .028, .016], osc, 0, 0, 16)
    # los rayos van en el origen: se agrupan con el resto
    ry = [o for o in C.scene.objects if o.name.startswith("tubo")]
    grupo(pz + ry, (-1.68, .35, 1.12), 1, (0, 0, .28))
    caja(-1.68, .52, .5, .3, .22, 1.0, osc, .03, (0, 0, .28))
    # barriles, cajón, farol, soga y guitarra
    barril(1.95, .35, 1.0)
    barril(2.45, 1.0, 1.05)
    barril(2.25, -.55, .85, None, (0, math.pi / 2, .5), .27)
    guitarra((1.42, -.12, .53), "acustica", "c87a38", 1.15, (math.radians(-15), math.radians(11), 0))
    for k in range(5):
        aro(-1.95, 1.75, .1 + k * .055, .34 - .012 * (k % 2), .032, so)
    for x, y, z in ((1.95, .35, .74), (-2.75, 2.6, 1.15)):
        pz = [cil(0, 0, .03, .1, .05, lat, n=24), cil(0, 0, .17, .075, .22, liso("ffcf80", .2, emite=4), n=24), torno([(.1, .28), (.08, .33), (.03, .4), (.0, .41)], lat, n=24), aro(0, 0, .46, .04, .008, lat, (math.pi / 2, 0, 0))]
        for k in range(6):
            a = k * math.pi / 3
            pz.append(cil(.09 * math.cos(a), .09 * math.sin(a), .17, .006, .24, lat, n=8))
        grupo(pz, (x, y, z), 1.05)
        punto((x, y - .15, z + .2), 14, "ffc070", .06)
    # gaviotas y nubes
    ga = liso("ffffff", .7)
    for x, y, z, s in ((-5, 26, 11, 1.1), (6, 30, 14, 1.3), (3.4, 22, 9.6, .8), (-8, 36, 16, 1.2)):
        recorte([(-1, .32), (-.5, .42), (-.1, .06), (0, .1), (.1, .06), (.5, .42), (1, .32), (.5, .28), (.12, -.08), (0, -.12), (-.12, -.08), (-.5, .28)], ga, (x, y, z), s, .05)
    for x, z, s in ((-30, 20, 6), (22, 26, 6.5), (-8, 44, 6), (38, 42, 5)):
        nube3d(x, 112, z, s, int(x + 60), "fff0e4")
    sol((54, 0, 132), 4.2, "fff0d8", .02)
    area((0, -5.4, 4.5), (0, 0, .9), 150, 3.5, "fff0e0")
    camara(-5.5, 1.55, 2.2, 71)


def castillo():
    """gran salón de un castillo: vitrales, estandartes, candelabros, hogar y un laúd sobre la mesa"""
    cielo("a8c8f0", .5)
    rnd = random.Random(132)
    ms = [revoque(a, c, 6, .55) for a, c in (("8a8272", "aea48e"), ("988e7c", "c0b49c"), ("787264", "9c9482"), ("a49a84", "ccc0a4"))]
    jun = revoque("4a463f", "5e584e", 6, .5)
    base = [caja(0, -90, 0, .62, .34, .31, m, .022) for m in ms]
    base2 = [caja(0, -90, 0, .34, .62, .31, m, .022) for m in ms]

    def muro(eje, fijo, a0, a1, z0, z1, hueco=None):
        z, f = z0, 0
        while z < z1 - .01:
            x = a0 - (.315 if f % 2 else 0)
            while x < a1:
                c = x + .315
                if a0 - .1 < c < a1 + .1 and not (hueco and hueco(c, z + .16)):
                    d = rnd.uniform(-.016, .016)
                    copia(rnd.choice(base if eje == "x" else base2), (c, fijo + d, z + .16) if eje == "x" else (fijo + d, c, z + .16))
                x += .63
            z += .32
            f += 1
    AN, FO, AL = 3.35, 7.6, 7.2
    # muro del fondo con tres ventanales góticos
    VE = [(-1.85, .55, 2.6, 4.3), (0, .72, 2.4, 4.9), (1.85, .55, 2.6, 4.3)]

    def ojiva(cx, w, z0, z1, n=14, k=1.0):
        """contorno de arco apuntado"""
        w *= k
        R = 2 * w
        d = [(cx - w, z0), (cx + w, z0)]
        for j in range(n + 1):
            a = math.pi / 3 * j / n
            d.append((cx - w + R * math.cos(a), z1 + R * math.sin(a)))
        for j in range(n - 1, -1, -1):
            a = math.pi / 3 * j / n
            d.append((cx + w - R * math.cos(a), z1 + R * math.sin(a)))
        return d

    def dentro(x, z, m=0):
        for cx, w, z0, z1 in VE:
            w = w + m
            if abs(x - cx) < w and z > z0 - m:
                if z < z1 or (math.hypot(x - (cx - w), z - z1) < 2 * w and math.hypot(x - (cx + w), z - z1) < 2 * w):
                    return True
        return False
    muro("x", FO, -AN, AN, 0, AL + .8, lambda x, z: dentro(x, z, .12))
    n = 90
    v = [(-AN - .3 + (2 * AN + .6) * i / n, 0, (AL + 1.2) * j / n) for j in range(n + 1) for i in range(n + 1)]
    f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)
         if not dentro(-AN - .3 + (2 * AN + .6) * (i + .5) / n, (AL + 1.2) * (j + .5) / n, .05)]
    me = bpy.data.meshes.new("fo")
    me.from_pydata(v, [], f)
    pone(objeto("fo", me, (0, FO + .05, 0), (0, 0, 0)), jun)
    pie_ = revoque("a89e8a", "c8bea8", 7, .3)
    plo = liso("2a2a2e", .5, .7)
    co = ("d83a3a", "3a6ae0", "f0b830", "3aa860", "9a4ad0", "f07a30")
    vid = [liso(c, .2, emite=2.1) for c in co]
    cla = liso("fff0c8", .3, emite=2.0)
    for cx, w, z0, z1 in VE:
        ar = ojiva(cx, w + .1, z0 - .1, z1)
        caño([(x, FO - .16, z) for x, z in ar], .09, pie_, True)
        caño([(x, FO - .05, z) for x, z in ojiva(cx, w, z0, z1)], .035, plo, True)
        paso = .2
        # rombos de vidrio
        for i in range(-8, 9):
            for j in range(0, 40):
                x, z = cx + i * paso / 2, z0 + j * paso / 2
                if (i + j) % 2 or not (abs(x - cx) < w * .97 and dentro(x, z, -.035)):
                    continue
                q = math.hypot(x - cx, z - z1)
                m = cla if q < .13 else (vid[(int(q * 5.5) + (0 if cx else 2)) % 6] if q < w * .98 else vid[(abs(i) + j // 2) % 6 if (i * i + j) % 3 == 0 else (1 if cx else 0)])
                recorte([(0, paso * .47), (paso * .47, 0), (0, -paso * .47), (-paso * .47, 0)], m, (x, FO, z), 1, .015)
        caja(cx, FO - .02, (z0 + z1) / 2, .05, .1, z1 - z0, pie_, .01)
        caja(cx, FO - .22, z0 - .18, w * 2.6, .4, .16, pie_, .03)
    for s in (-1, 1):
        muro("y", s * (AN + .15), -7, FO, 0, AL + .8)
        caja(s * (AN + .3), .3, 4, .2, 15, 8.4, jun, 0)
    # pilares, arcos y techo de madera
    ma = madera("3a2414", "74492a", "x", .7, .1)
    ma2 = madera("3a2414", "74492a", "y", .7, .1)
    for y in (-2.0, 1.2, 4.4, 7.2):
        for s in (-1, 1):
            cil(s * (AN - .05), y, 2.4, .21, 4.8, pie_, n=40, bisel=.02)
            torno([(.34, 0), (.34, .16), (.27, .24), (.29, .32), (.22, .42)], pie_, (s * (AN - .05), y, 0), n=40)
            torno([(.21, 0), (.24, .06), (.22, .1), (.34, .3), (.34, .4)], pie_, (s * (AN - .05), y, 4.7), n=40)
        R = AN * 1.32
        for s in (-1, 1):
            pts = []
            for j in range(15):
                a = j / 14 * math.acos((R - AN) / R)
                pts.append((s * (AN - .05) - s * (R - R * math.cos(a)), y, 5.0 + R * math.sin(a) * .78))
            tubo(pts, [.13] * 15, ma, 0, 0, 4 if False else 20)
        caja(0, y, 5.35, 2 * AN, .2, .22, ma, .02)
    te = [ma2, madera("34200f", "6a4224", "y", .7, .1), madera("43291a", "80532f", "y", .7, .1)]
    for k in range(27):
        a = k / 26 * 2 - 1
        caja(a * AN, .5, 5.0 + 3.1 * (1 - abs(a) ** 1.5), .4 + .16 * abs(a), 15, .06, te[k % 3], .01, (0, a * .82, 0))
    # piso de piedra y alfombra roja
    for j in range(20):
        for i in range(9):
            x, y = (i - 4) * .78 + (.39 if j % 2 else 0), -5.4 + j * .68
            caja(x, y, rnd.uniform(-.045, -.035), .765, .665, .1, ms[rnd.randrange(4)], .014)
    caja(0, 1.2, .016, 1.75, 13.4, .012, tela("8a1a22", "a82430", 130), .003)
    for s in (-1, 1):
        caja(s * .8, 1.2, .024, .07, 13.4, .008, tela("e8b850", None, 120), .002)
    # estandartes en los costados
    oro = liso("e8b850", .28, .9)
    for y, c, X in ((1.2, "a81c28", 2.36), (4.4, "1c4e9c", 2.55)):
        for s in (-1, 1):
            x = s * X
            t = tela(c, None, 80)
            nn = 24
            v = [(.05 * math.sin(i / nn * 7 + j * .4) * j / 20, (i / nn - .5) * .92, -j / 20 * 2.1 - (.28 * (1 - 2 * abs(i / nn - .5)) if j == 20 else 0)) for j in range(21) for i in range(nn + 1)]
            me = bpy.data.meshes.new("es")
            me.from_pydata(v, [], [(j * (nn + 1) + i, j * (nn + 1) + i + 1, (j + 1) * (nn + 1) + i + 1, (j + 1) * (nn + 1) + i) for j in range(20) for i in range(nn)])
            o = pone(objeto("es", me, (x, y - .2, 5.2), (0, 0, math.pi / 2)), t, 0, True)
            o.modifiers.new("s", "SOLIDIFY").thickness = .014
            cil(x, y - .2, 5.22, .024, 1.1, oro, (0, math.pi / 2, 0), n=14)
            for r in (.29, .235):
                aro(x, y - .27, 4.25, r, .012, oro, (math.pi / 2, 0, 0))
            for d in (-.1, .1):
                bola(x + d - .02, y - .27, 4.14, .052, oro, (1.2, .3, .9))
                caja(x + d + .03, y - .27, 4.27, .018, .02, .26, oro, 0)
            recorte([(0, 0), (.218, .03), (.218, -.03), (0, -.06)], oro, (x - .079, y - .275, 4.4), 1, .015)
    # arañas de velas
    hie, cera = liso("2a2422", .5, .7), liso("f6ecd0", .5)
    for y, z in ((1.6, 4.0), (5.0, 4.15)):
        aro(0, y, z, .72, .035, hie)
        aro(0, y, z + .42, .34, .028, hie)
        for k in range(4):
            a = k * math.pi / 2 + .4
            caño([(0, y, z + 1.5), (.72 * math.cos(a), y + .72 * math.sin(a), z)], .011, hie)
        caño([(0, y, z + 1.5), (0, y, 6.4)], .014, hie)
        for r, zz, n_ in ((.72, z, 12), (.34, z + .42, 6)):
            for k in range(n_):
                a = k * 2 * math.pi / n_
                x, yy = r * math.cos(a), y + r * math.sin(a)
                cil(x, yy, zz + .1, .022, .14, cera, n=12)
                bola(x, yy, zz + .205, .018, liso("ffc860", .4, emite=22), (1, 1, 2))
        punto((0, y - .2, z + .3), 85, "ffb868", .35)
    for s in (-1, 1):
        for y in (.2, 3.6):
            antorcha(s * (AN - .28), y, 2.15, 1.0, 16)
    # mesa con laúd, candelabro y copa
    mz = madera("4a2a16", "8e5a34", "y", .4, .35)
    caja(1.78, .1, .74, .95, 1.5, .08, mz, .015)
    for sy in (-.6, .6):
        for sx in (-.36, .36):
            torno([(.05, 0), (.06, .06), (.035, .14), (.06, .34), (.035, .5), (.055, .7)], mz, (1.78 + sx, .1 + sy, 0), n=22)
    lt = madera("8a4a1c", "d8944a", "z", .3, .7)
    pz = [torno([(0, -.3), (.1, -.285), (.19, -.2), (.225, -.08), (.2, .06), (.13, .2), (.06, .3), (.03, .33)], lt, (0, .0, 0), n=48, esc=(1, .62, 1))]
    pz.append(silueta([(0, -.3), (.12, -.275), (.2, -.17), (.226, -.06), (.19, .08), (.12, .21), (.04, .31), (-.04, .31), (-.12, .21), (-.19, .08), (-.226, -.06), (-.2, -.17), (-.12, -.275)], .02, madera("d8a860", "f0cc90", "z", .35, .5), .004))
    pz[-1].location = (0, -.012, 0)
    ne = liso("1c1210", .4, barniz=.4)
    pz += [cil(0, -.03, -.02, .058, .008, ne, (math.pi / 2, 0, 0)), aro(0, -.034, -.02, .064, .006, liso("f0d8a0", .4), (math.pi / 2, 0, 0)), caja(0, -.035, .47, .062, .03, .42, ne, .006), caja(0, .06, .74, .058, .24, .03, ne, .006, (.35, 0, 0)), caja(0, -.034, -.2, .14, .018, .02, ne, .004)]
    for k in range(8):
        x = (k - 3.5) * .0075
        pz.append(caño([(x * 1.7, -.048, -.2), (x, -.052, .67)], .0014, liso("fff4d8", .3)))
        pz.append(cil((-1) ** k * .045, .0 + .025 * k, .73 - .008 * k, .006, .05, ne, (0, math.pi / 2, 0), n=8))
    grupo(pz, (1.7, -.28, 1.1), 1.12, (math.radians(-24), math.radians(14), .1))
    pl = liso("d8d8e0", .16, 1)
    torno([(.09, 0), (.095, .012), (.03, .03), (.018, .1), (.03, .14), (.07, .2), (.08, .28), (.075, .28), (.06, .2), (0, .16)], oro, (1.5, .42, .78), n=32)
    pz = [torno([(.1, 0), (.1, .02), (.03, .05), (.02, .3), (.035, .33)], oro, n=28)]
    for d in (-.14, 0, .14):
        pz += [cil(d, 0, .42 + (.06 if not d else 0), .018, .2, cera, n=12), bola(d, 0, .55 + (.06 if not d else 0), .018, liso("ffc860", .4, emite=26), (1, 1, 2)), torno([(.01, 0), (.035, .02), (.03, .03)], oro, (d, 0, .3 + (.06 if not d else 0)), n=16)]
    pz.append(caño([(-.14 * math.cos(math.pi * k / 10), 0, .31 - .1 * math.sin(math.pi * k / 10)) for k in range(11)], .01, oro))
    grupo(pz, (2.02, .5, .78), 1.05)
    punto((1.9, .3, 1.45), 9, "ffc070", .06)
    # armadura a la izquierda
    ac = liso("b8c0cc", .2, 1)
    pz = [caja(0, 0, .1, .6, .5, .2, pie_, .03)]
    for s in (-1, 1):
        pz += [caja(s * .1, -.06, .24, .11, .28, .09, ac, .035), torno([(.055, 0), (.07, .14), (.055, .32), (.075, .36), (.07, .42), (.09, .62), (.085, .74)], ac, (s * .1, 0, .28), n=26),
               torno([(.05, 0), (.06, .1), (.045, .24), (.062, .28), (.07, .48)], ac, (s * .29, 0, .98), (0, -s * .1, 0), 24), bola(s * .24, 0, 1.52, .12, ac, (1, 1, .85)), bola(s * .3, -.02, .95, .06, ac)]
    pz += [torno([(.18, 0), (.2, .06), (.15, .18), (.2, .36), (.21, .48), (.12, .58), (.07, .62)], ac, (0, 0, .98), n=40, esc=(1.05, .78, 1)), torno([(.09, 0), (.12, .06), (.125, .2), (.09, .3), (0, .34)], ac, (0, 0, 1.6), n=36), caja(0, -.115, 1.78, .17, .05, .022, liso("0a0a0c", .6), .004), caja(0, -.128, 1.7, .012, .03, .14, liso("0a0a0c", .6), 0)]
    for k in range(9):
        pz.append(bola(.0, -.02 + .03 * k, 1.95 + .1 * math.sin(k * .4), .045, tela("b01c28", None, 60), (.6, 1, 1.6)))
    pz += [cil(-.42, -.1, 1.2, .016, 2.3, madera("4a2e18", "8a5c34", "z", .7, 0), n=12), recorte([(0, .3), (.05, .1), (.018, 0), (-.018, 0), (-.05, .1)], ac, (-.42, -.1, 2.34), 1, .014)]
    grupo(pz, (-1.95, .45, 0), 1.0, (0, 0, .35))
    for cx, h, x2 in ((-1.85, "ffc8a0", .2), (0, "fff0d0", 1.2), (1.85, "c8d8ff", 2.4)):
        foco((cx - 2.0, FO + 5.5, 8.6), (x2 - .9, 1.5, 0), 2300, 24, h, .4, .15)
    area((0, -5.4, 4.2), (0, .5, 1.0), 200, 3.4, "ffdcb8", None, False)
    niebla(.011, "ffe8d0", ((0, 1, 3.6), (7.2, 14, 7.6)))
    camara(-5.5, 1.42, 2.1, 71)


def cascada():
    """cascada en la selva: laguna turquesa, helechos, lianas, orquídeas y dos guacamayos"""
    cielo_degrade([(0, "f0f8e8"), (.3, "bfe4f0"), (1, "4aa4e0")], 1.0)
    rnd = random.Random(133)
    # pared de roca con salto de agua
    m, nt, b = nuevo("pared")
    t = textura(nt, "ShaderNodeTexNoise", .8, (1, 1, .55), Detail=13, Roughness=.68)
    q = rampa(nt, t.outputs["Fac"], [(.3, "56564c"), (.45, "928c76"), (.53, "78a04c"), (.66, "9cc45c"), (.8, "c4bca2")])
    nt.links.new(q.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = .8
    relieve(nt, b, t.outputs["Fac"], 1, .14)
    n1, n2 = 260, 200
    v = []
    borde = lambda x: 7.6 + .8 * ruido(x * .4, 3, 1, 4) - 1.15 * math.exp(-((x + .25) / 1.05) ** 4)
    for j in range(n2 + 1):
        for i in range(n1 + 1):
            x, u = -13 + 26 * i / n1, j / n2
            z = -.8 + (borde(x) + .8) * min(1, u / .82)
            y = 11.5 + .5 * math.floor(z * 1.1 + ruido(x * .3, 0, 2, 2)) * .42 + 1.1 * ruido(x * .32, z * .32, 4, 5) + .22 * ruido(x * 1.5, z * 1.5, 7, 4) - .022 * x * x + 1.1 * math.exp(-((x + .25) / 1.2) ** 4)
            if u > .82:
                y += (u - .82) / .18 * 9
                z += .5 * ruido(x * .4, y * .4, 2, 3)
            v.append((x, y, z))
    me = bpy.data.meshes.new("pa")
    me.from_pydata(v, [], [(j * (n1 + 1) + i, j * (n1 + 1) + i + 1, (j + 1) * (n1 + 1) + i + 1, (j + 1) * (n1 + 1) + i) for j in range(n2) for i in range(n1)])
    pone(objeto("pa", me, (0, 0, 0), (0, 0, 0)), m, 0, True)
    # agua que cae: tres capas con vetas
    CAI = [(-.25, w, y0, 6.75, k) for k, (w, y0) in enumerate(((1.02, 11.35), (.85, 11.1), (.62, 10.9)))]
    CAI += [(-2.35, .2, 11.0, 6.2, 1), (-2.3, .13, 10.85, 6.0, 2), (1.75, .26, 11.0, 6.5, 1), (1.8, .17, 10.85, 6.3, 2), (3.3, .14, 10.8, 5.6, 1)]
    for cx, w, y0, zt, k in CAI:
        mc, nt, b = nuevo("cae")
        t = textura(nt, "ShaderNodeTexNoise", 2.4 + k, (4.2, 1, .28), Detail=9, Roughness=.62)
        q = rampa(nt, t.outputs["Fac"], [(.36, "7ab8c8"), (.52, "d8f2f6"), (.64, "ffffff")])
        nt.links.new(q.outputs["Color"], b.inputs["Base Color"])
        nt.links.new(q.outputs["Color"], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = .22
        qa = rampa(nt, t.outputs["Fac"], [(.34 + .06 * k, "000000"), (.5 + .06 * k, "ffffff")])
        if k:
            nt.links.new(qa.outputs["Color"], b.inputs["Alpha"])
        b.inputs["Roughness"].default_value = .35
        relieve(nt, b, t.outputs["Fac"], .8, .1)
        n, m_ = 70, 90
        v = [(cx + (i / n * 2 - 1) * w * (1 + .3 * (1 - j / m_) ** 2 + .16 * ruido(j * .07, 0, cx + k, 3)) + .1 * ruido(j * .05, 5, cx, 3), y0 - .9 * (1 - j / m_) ** 1.6 + .12 * ruido(i * .12, j * .05, k, 3), -.15 + zt * j / m_) for j in range(m_ + 1) for i in range(n + 1)]
        v += [(cx + (i / n * 2 - 1) * w, y0 + 2.4, zt) for i in range(n + 1)]
        me = bpy.data.meshes.new("ca")
        me.from_pydata(v, [], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m_ + 1) for i in range(n)])
        pone(objeto("ca", me, (0, 0, 0), (0, 0, 0)), mc, 0, True)
    esp = liso("ffffff", .9, emite=.25)
    for k in range(240):
        a = rnd.uniform(0, math.pi)
        r = abs(rnd.gauss(0, .75))
        bola(-.25 + 1.35 * r * math.cos(a), 10.1 - .8 * r * math.sin(a), -.12 + rnd.uniform(0, .3) * max(0, 1 - r * .6), rnd.uniform(.04, .16), esp, (1, 1, .7))
    # laguna y orilla
    ag = agua(-9, 9, 1.6, 12, -.14, "1a8e8e", .16, 1.5, .04)
    ver = revoque("4a7a34", "7aa84c", 1.7, .7)
    lago = lambda x, y: math.hypot(x / 4.6, (y - 7.0) / 4.4) + .08 * math.sin(math.atan2(y - 7, x) * 4)
    alt = lambda x, y: .1 * ruido(x * .5, y * .5, 3, 4) * smooth((math.hypot(x, max(0, y + .5)) - .9) / 1.4) - .7 * smooth((1.07 - lago(x, y)) / .2) + .9 * smooth((abs(x) - 2.6) / 3.4)
    terreno(alt, -13, 13, -7, 14, 280, ver)
    pi = [revoque(a, c, 4, .8) for a, c in (("4a4c44", "7c7e70"), ("5a5a50", "8e8c7c"), ("40483c", "6a7a54"))]
    for k in range(44):
        a = k * 2 * math.pi / 44 + rnd.uniform(-.05, .05)
        r = rnd.uniform(.13, .46)
        x, y = 4.65 * math.cos(a), 7.0 + 4.4 * math.sin(a)
        if y > 3 or abs(x) > .75:
            roca(x, y, alt(x, y) + r * .2, r, pi[k % 3], k, (1.1, 1, .7), 4)
    for x, y, r in ((-1.6, 8.8, .55), (1.3, 9.2, .5), (1.9, 7.2, .32), (-2.4, 6.6, .4)):
        roca(x, y, -.1, r, pi[int(r * 10) % 3], int(x * 9), (1.1, 1, .8), 4)
    # helechos, hojas grandes y árboles
    V = [liso(c, .45, barniz=.25) for c in ("2c7a34", "48a044", "6ab84a", "1f6438", "8ac850")]

    def fronda(l, sube, mat, n=22, an=.2):
        v, f = [], []
        for j in range(n):
            u = (j + 1) / n
            r, z = l * u, l * (sube * u - (.35 + sube * .6) * u * u)
            w = l * an * math.sin(math.pi * min(1, u * .88 + .1))
            for s in (-1, 1):
                i = len(v)
                v += [(r - l * .018, 0, z), (r + l * .018, 0, z), (r + w * .45, s * w, z - w * .3)]
                f.append((i, i + 1, i + 2))
        me = bpy.data.meshes.new("fr")
        me.from_pydata(v, [], f)
        return pone(objeto("fr", me, (0, -90, 0), (0, 0, 0)), mat)
    frs = [fronda(1, s, V[k % 5]) for k, s in enumerate((.9, .6, 1.2, .4, .8))]

    def helecho(x, y, s, sem, z=None):
        r = random.Random(sem)
        for k in range(15):
            copia(frs[r.randrange(5)], (x, y, (alt(x, y) if z is None else z) + .02), s * r.uniform(.7, 1.1), (0, r.uniform(-.25, .1), k * 2.4))

    def hojota(l, mat):
        n, m_ = 26, 8
        v = []
        for j in range(n + 1):
            u = j / n
            w = l * .3 * math.sin(math.pi * u ** .75) * (1 - .12 * abs(math.sin(u * 28)))
            for i in range(-m_, m_ + 1):
                e = i / m_
                v.append((l * u, w * e, l * (.75 * u - .95 * u * u) - .22 * w * abs(e) + .008 * l * math.sin(u * 50 - abs(e) * 6)))
        w_ = 2 * m_ + 1
        me = bpy.data.meshes.new("ho")
        me.from_pydata(v, [], [(j * w_ + i, j * w_ + i + 1, (j + 1) * w_ + i + 1, (j + 1) * w_ + i) for j in range(n) for i in range(w_ - 1)])
        return pone(objeto("ho", me, (0, -90, 0), (0, 0, 0)), mat, 0, True)
    hs = [hojota(1, V[k]) for k in (0, 1, 3)]

    def mata_grande(x, y, s, sem):
        r = random.Random(sem)
        for k in range(9):
            a = k * 2.4 + r.uniform(-.2, .2)
            h = r.uniform(.25, .7) * s
            p = (x + .12 * s * math.cos(a), y + .12 * s * math.sin(a), alt(x, y) + h)
            caño([(x, y, alt(x, y)), p], .014 * s, V[2])
            copia(hs[r.randrange(3)], p, s * r.uniform(.65, 1), (0, r.uniform(-.5, -.1), a))
    for k, (x, y, s) in enumerate(((-1.95, .1, .85), (2.1, .2, .8), (-2.7, 1.6, 1.2), (2.9, 1.9, 1.25), (-1.5, -1.5, .5), (1.65, -1.7, .5), (-3.6, 3.6, 1.3), (3.8, 4.2, 1.4), (-4.9, 6.5, 1.5), (5.0, 7.5, 1.6))):
        helecho(x, y, s, k)
    for k, (x, y, s) in enumerate(((-2.35, .95, 1.15), (2.5, 1.0, 1.2), (-3.3, 2.6, 1.6), (3.5, 3.1, 1.6), (-4.4, 5, 1.8), (4.6, 5.8, 1.8))):
        mata_grande(x, y, s, k + 20)
    cor = madera("3a2c20", "7a6248", "z", .95, 0, 2)
    copa = hojas(1500, .8, .13, V[:4], 7)
    for x, y, h, inc in ((-3.7, 3.2, 7.2, .5), (3.95, 3.7, 7.6, -.55), (-5.6, 8.5, 8.4, .4), (5.9, 9.2, 8.6, -.4)):
        pts = [(x + inc * (k / 10) ** 1.6, y + .1 * math.sin(k), alt(x, y) - .2 + h * k / 10) for k in range(11)]
        tubo(pts, [.34 * (1 - .045 * k) + (.2 if k == 0 else .06 if k == 1 else 0) for k in range(11)], cor, 5, .1, 40)
        for k in range(17):
            a, q = rnd.uniform(0, 6.28), rnd.uniform(.3, 2.0)
            copia(copa, (pts[-1][0] + q * math.cos(a), pts[-1][1] + q * math.sin(a), pts[-1][2] + rnd.uniform(-.8, .7)), rnd.uniform(.7, 1.2), (a, q, a))
        for k in range(5):
            a, l = rnd.uniform(-1.4, 1.4), rnd.uniform(2, 4.6)
            x0 = pts[-1][0] - math.copysign(1, x) * rnd.uniform(.2, 1.7)
            tubo([(x0 + .12 * math.sin(j * .7 + a), y - .4 + a * .3, pts[-1][2] - l * j / 14) for j in range(15)], [.022] * 15, V[3], 0, 0, 8)
            for j in range(2, 14, 2):
                copia(hs[0], (x0 + .12 * math.sin(j * .7 + a), y - .4 + a * .3, pts[-1][2] - l * j / 14), .22, (0, .3, j * 2.1))
    for k in range(60):
        x = rnd.uniform(-9, 9)
        if abs(x + .25) > 1.7:
            z = rnd.uniform(1.0, 8.0)
            copia(copa, (x, 11.2 - .022 * x * x + .45 * z * .42, min(z, borde(x) + .3)), rnd.uniform(.3, .85), (z, x, 0))
    # orquídeas, guacamayos y guitarra
    fl = [liso(c, .45, tela=.3) for c in ("e84a9a", "ffb0d8", "ffffff", "f0a030")]
    for k in range(26):
        s_ = rnd.choice([-1, 1])
        x, y = s_ * rnd.uniform(1.4, 2.8), rnd.uniform(-1.6, 2.6)
        z = alt(x, y) + rnd.uniform(.22, .6)
        caño([(x, y, alt(x, y)), (x + .03, y, z)], .006, V[1])
        for j in range(5):
            a = j * 1.257
            bola(x + .03 + .042 * math.cos(a), y - .02, z + .042 * math.sin(a), .032, fl[k % 3], (1, .35, 1))
        bola(x + .03, y - .04, z, .016, fl[3])

    def guacamayo(x, y, z, s, ang, c1, c2, c3):
        a, b_, c_ = liso(c1, .5, tela=.4), liso(c2, .5, tela=.4), liso(c3, .5, tela=.4)
        ne, bl = liso("16161a", .3, barniz=.6), liso("fff8ee", .5)
        pz = [bola(0, 0, 0, .13, a, (.8, .85, 1.45)), bola(0, -.03, .23, .088, a, (1, 1.05, 1)), bola(-.05, -.07, .235, .042, bl, (.8, .8, 1)), bola(-.075, -.085, .245, .012, ne), torno([(.03, 0), (.028, .03), (.012, .075), (0, .09)], bl, (-.075, -.04, .235), (0, -2.2, 0), 16), bola(-.09, -.04, .195, .022, ne)]
        for d in (-1, 1):
            pz += [bola(d * .06, .03, -.02, .11, b_, (.42, .8, 1.35)), bola(d * .065, .06, -.12, .09, c_, (.38, .7, 1.4))]
        for k in range(5):
            pz.append(caja((k - 2) * .018, .06, -.36 - .03 * (2 - abs(k - 2)), .026, .012, .42, (a, c_, a, c_, a)[k], .006, (.14, (k - 2) * .04, 0)))
        grupo(pz, (x, y, z), s, (0, 0, ang))
    ra = madera("4a3626", "8a6a4a", "x", .95, 0, 2)
    tubo([(-3.6, 1.6, 2.75), (-2.9, 1.5, 2.95), (-2.2, 1.35, 3.0), (-1.5, 1.2, 3.12), (-1.0, 1.1, 3.05)], [.1, .085, .07, .05, .02], ra, 0, 0, 20)
    guacamayo(-1.95, 1.22, 3.22, 1.35, -.2, "e02a24", "f8c82a", "2a5ad8")
    guacamayo(-1.42, 1.1, 3.3, 1.25, .5, "2a6ae0", "f8b82a", "1c9a5a")
    roca(1.72, -.35, .14, .4, pi[1], 51, (1.2, .9, .75), 5)
    guitarra((1.45, -.78, .5), "criolla", "d08a44", 1.18, (math.radians(-17), math.radians(10), 0))
    sol((40, 0, 146), 3.6, "fff2d4", .03)
    foco((3.5, 3, 11), (-.3, 11, 2.5), 3600, 62, "fff8e4", .8, .3)
    area((0, -5.4, 4.4), (0, 0, .8), 150, 3.5, "f4ffe8")
    niebla(.0075, "e8fff4", ((0, 7, 4), (22, 14, 9)))
    camara(-5.5, 1.42, 2.05, 71)


ESCENAS = {
    78: ("estacion_espacial", estacion, 0), 79: ("altiplano", altiplano, 0), 80: ("taller_cremona", taller, 0),
    81: ("iglesia_madera", iglesia, 0), 82: ("micro_noche", micro, 0), 83: ("vinilos", vinilos, 0), 84: ("globos", globos, 0),
    85: ("bosque_otono", bosque, 0), 86: ("neon", neon, 0), 87: ("estudio_grabacion", grabacion, 0),
    88: ("pared_guitarras", pared_guitarras, 0), 89: ("azotea_noche", azotea, 0), 90: ("sala_piano", sala_piano, 0), 91: ("teatro_3d", teatro, 0),
    92: ("playa_3d", playa, 0), 93: ("fogon_noche", fogon, 0), 94: ("campamento_desierto", desierto, 0), 95: ("palacio", palacio, 0),
    96: ("cochera_ensayo", cochera, 0), 97: ("anden", anden, 0),
    98: ("calle_colonial", calle, 0), 99: ("cuarto_led", cuarto, 0), 100: ("puerto", puerto, 0), 101: ("cabana_nieve", nieve, 0),
    102: ("cafe", cafe, 0), 103: ("estadio", estadio, 0), 104: ("cine", cine, 0), 105: ("faro", faro, 0), 106: ("ruta", ruta, 0),
    107: ("biblioteca", biblioteca, 0),
    108: ("iglesia_organo", organo, 0),
    109: ("hangar", hangar, 0),
    110: ("granja", granja, 0),
    111: ("laboratorio", laboratorio, 0),
    112: ("muralla", muralla, 0),
    113: ("observatorio", observatorio, 0),
    114: ("altillo", altillo, 0),
    115: ("conventillo", conventillo, 0),
    116: ("plaza_mexicana", plaza, 0),
    117: ("radio", radio, 0),
    118: ("templo_egipcio", egipto, 0),
    119: ("tokio", tokio, 0),
    120: ("living_70", retro, 0),
    121: ("girasoles", girasoles, 0),
    122: ("cueva", cueva, 0),
    123: ("oasis", oasis, 0),
    124: ("campamento_noche", campamento, 0),
    125: ("luna", lunar, 0),
    126: ("jardin_japones", jardin, 0),
    127: ("fondo_del_mar", submarino, 0),
    128: ("feria", feria, 0),
    129: ("grecia", grecia, 0),
    130: ("oeste", oeste, 0),
    131: ("velero", barco, 0),
    132: ("castillo", castillo, 0),
    133: ("cascada", cascada, 0),
}

if __name__ == "__main__":
    import time
    for n in [int(x) for x in sys.argv[1:]] or sorted(ESCENAS):
        nombre, hacer, exp = ESCENAS[n]
        t = time.time()
        limpiar()
        hacer()
        render(f"fondo_{n:02d}_{nombre}", exp)
        print(f"LISTO {n} {nombre} {time.time() - t:.0f}s", flush=True)
