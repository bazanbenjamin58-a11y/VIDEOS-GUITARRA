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
    k = "bola|" + mat.name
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


def cercania(n):
    """mapa de cercanía (1/distancia en metros) para que rapido.py mueva el fondo en 3D: SALIDA/prof/prof_NN.png"""
    s = C.scene
    for o in s.objects:  # la niebla es solo volumen: tapa todo si se la pinta
        ms = [q.material for q in getattr(o, "material_slots", []) if q.material and q.material.use_nodes]
        if ms and not any(x.inputs["Surface"].is_linked for m in ms for x in m.node_tree.nodes if x.type == "OUTPUT_MATERIAL"):
            o.hide_render = True
    m = bpy.data.materials.new("prof")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.remove(nt.nodes["Principled BSDF"])
    cd, dv, em = nt.nodes.new("ShaderNodeCameraData"), nt.nodes.new("ShaderNodeMath"), nt.nodes.new("ShaderNodeEmission")
    dv.operation, dv.inputs[0].default_value = "DIVIDE", 1
    nt.links.new(cd.outputs["View Z Depth"], dv.inputs[1])
    nt.links.new(dv.outputs[0], em.inputs["Color"])
    nt.links.new(em.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
    C.view_layer.material_override = m
    w = bpy.data.worlds.new("negro")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[1].default_value = 0
    s.world = w
    s.render.engine = "CYCLES"
    s.cycles.samples, s.cycles.use_denoising, s.cycles.use_adaptive_sampling, s.cycles.max_bounces = 1, False, False, 0
    s.cycles.filter_width = .05
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = 1080, 1920, 200
    s.view_settings.view_transform, s.view_settings.look, s.view_settings.exposure = "Raw", "None", 0
    s.render.image_settings.file_format, s.render.image_settings.color_mode, s.render.image_settings.color_depth = "PNG", "BW", "16"
    os.makedirs(f"{SALIDA}/prof", exist_ok=True)
    s.render.filepath = f"{SALIDA}/prof/_{n}.png"
    bpy.ops.render.render(write_still=True)
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(s.render.filepath), np.float32) / 65535
    a = a.reshape(1920, 2, 1080, 2).max((1, 3))  # de cada 4 puntos queda el más cercano: los cables finos salen enteros
    Image.fromarray((np.clip(a / .8, 0, 1) * 255 + .5).astype(np.uint8)).save(f"{SALIDA}/prof/prof_{n:02d}.png", optimize=True)
    os.remove(s.render.filepath)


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


def une(objs):
    """junta piezas en una sola malla en el origen, para copiarla muchas veces con copia()"""
    C.view_layer.update()
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        if o.type == "MESH" and (o.data.users > 1 or o.data.name.startswith("bola|")):
            o.data = o.data.copy()  # con otro nombre: bola() busca su malla por nombre
            o.data.name = "suelta"
        o.select_set(True)
    C.view_layer.objects.active = objs[0]
    bpy.ops.object.convert(target="MESH")
    if len(objs) > 1:
        bpy.ops.object.join()
    o = C.object
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    o.location = (0, -90, 0)
    return o


def paja(x0, x1, y0, z0, y1, z1, n, mats, semilla=0, largo=.5):
    """agua de un techo de paja: miles de tallos acostados de la cumbrera (y1, z1) al alero (y0, z0)"""
    rnd = random.Random(semilla)
    d = Vector((0, y0 - y1, z0 - z1))
    L = d.length
    d.normalize()
    nor = Vector((0, -d.z, d.y)) if y0 < y1 else Vector((0, d.z, -d.y))
    if nor.z < 0:
        nor = -nor
    v, f = [], []
    for k in range(n):
        u = (k / n) * (L + .1)
        x, a, l = rnd.uniform(x0, x1), rnd.uniform(-.16, .16), largo * rnd.uniform(.7, 1.2)
        w = rnd.uniform(.006, .014)
        p = Vector((x, y1, z1)) + d * u + nor * (.03 + .035 * rnd.random())
        q = p + (d + Vector((a, 0, 0))) * l - nor * .045 * rnd.random() + (Vector((0, 0, -.12)) * max(0, (u + l - L) / l) if u + l > L else Vector((0, 0, 0)))
        i = len(v)
        v += [(p.x - w, p.y, p.z), (p.x + w, p.y, p.z), (q.x + w * .5, q.y, q.z), (q.x - w * .5, q.y, q.z)]
        f.append((i, i + 1, i + 2, i + 3))
    me = bpy.data.meshes.new("paja")
    me.from_pydata(v, [], f)
    for m in mats:
        me.materials.append(m)
    o = objeto("paja", me, (0, 0, 0), (0, 0, 0))
    for p in me.polygons:
        p.material_index = rnd.randrange(len(mats))
    return o


def bandoneon(loc, esc=1, rot=(0, 0, 0), abre=1.0):
    """bandoneón: dos cajas con botones y el fuelle en el medio"""
    ne, bl, na = liso("180c0a", .2, barniz=1), liso("fff8ec", .2), liso("e0b050", .25, 1)
    n = 12
    paso = .0235 * abre
    m = n * paso / 2
    o = []
    for s in (-1, 1):
        o.append(caja(s * (m + .055), 0, .13, .11, .27, .27, ne, .02))
        o.append(caja(s * (m + .055), -.137, .13, .07, .006, .19, na, .002))
        o += [bola(s * (m + .114), -.1 + .05 * (q % 5), .06 + .05 * (q // 5), .012, bl) for q in range(20)]
        o.append(caño([(s * (m + .118), -.09, .235), (s * (m + .15), -.05, .24), (s * (m + .15), .05, .24), (s * (m + .118), .09, .235)], .011, liso("3a2014", .6)))
    fu, bo = liso("a81c24", .55), liso("f0e4d0", .5)
    for q in range(n):
        o.append(caja(-m + (q + .5) * paso, 0, .13, paso * .5, .25 - .022 * (q % 2), .25 - .022 * (q % 2), fu if q % 2 else bo, .003))
    return grupo(o, loc, esc, rot)


def cortina(x0, x1, y, z0, z1, mat, ondas=14, hondo=.08, junta=None, k=.55):
    """telón con pliegues; con junta=x se recoge hacia ese lado, como atado"""
    n, m = ondas * 10, 28
    v = []
    for j in range(m + 1):
        u = j / m
        z = z1 + (z0 - z1) * u
        g = 0 if junta is None else (k * math.sin(math.pi * u / 1.24) if u < .62 else k * (1 - .3 * (u - .62) / .38))
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            v.append((x + ((junta or 0) - x) * g, y + hondo * math.sin(i / 10 * 2 * math.pi + .35 * math.sin(u * 5)) * (.55 + .45 * u), z))
    f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)]
    me = bpy.data.meshes.new("cor")
    me.from_pydata(v, [], f)
    return pone(objeto("cor", me, (0, 0, 0), (0, 0, 0)), mat, 0, True)


def pampa():
    """rancho de adobe y paja en la pampa, con ombú, aljibe, molino y fogón"""
    cielo_degrade([(0, "ffd08a"), (.12, "ffa870"), (.34, "a8b4e0"), (1, "3a78d0")], 1.0)
    rnd = random.Random(138)
    pas = por_altura([(0, "6a7a2c"), (.5, "93a040"), (1, "c0b050")], -.35, .5, .9, .55)
    terreno(lambda x, y: .16 * ruido(x * .16, y * .16, 3, 4) * min(1, abs(x) / 1.6 + max(0, y - 1) * .1), -34, 34, -6, 90, 190, pas)
    tie = revoque("8a6440", "b48c5c", 5, .6)
    terreno(lambda x, y: .035 + .03 * ruido(x * 1.6, y * 1.6, 5, 4) - .22 * smooth((abs(x - .25 * math.sin(y * .5)) - .75 - max(0, 1.2 - y) * .55) * 1.1), -3.4, 3.4, -6, 9, 130, tie)
    ve = [liso(c, .75) for c in ("7a9034", "a0a844", "5c7828", "c8b45a")]
    ma = [mata(46, .16, .42, ve[k], k, .007, .5) for k in range(4)]
    for k in range(1500):
        y = -4.6 + 26 * rnd.random() ** 1.7
        an = 1.5 + (y + 5.6) * .56
        x = rnd.uniform(-an, an)
        if abs(x - .25 * math.sin(y * .5)) < .95 + max(0, 1.2 - y) * .5 and y < 9 or (-3.4 < x < .5 and 3.2 < y < 7):
            continue
        copia(ma[k % 4], (x, y, -.03), rnd.uniform(.5, 1.15), (0, 0, rnd.uniform(0, 6)))
    # rancho
    ado, mad = revoque("d8b88c", "f2e2c4", 2.6, .5), madera("3a2212", "7a5230", "z", .8, 0)
    hx, hy = -1.55, 5.0
    caja(hx, hy, 1.05, 3.5, 2.5, 2.1, ado, .05)
    te = [liso(c, .9) for c in ("c89a50", "a87c38", "e0b868", "8a6430")]
    b = bpy.data.meshes.new("te")
    X, Y, Z0, Z1 = 2.0, 1.72, 1.98, 3.35
    b.from_pydata([(-X, -Y, Z0), (X, -Y, Z0), (X, Y, Z0), (-X, Y, Z0), (-X, 0, Z1), (X, 0, Z1)], [], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (0, 3, 2, 1)])
    pone(objeto("te", b, (hx, hy, 0), (0, 0, 0)), te[1])
    o = paja(-X - .06, X + .06, -Y, Z0, .05, Z1, 9000, te, 1)
    o.location = (hx, hy, .02)
    for q in range(34):
        xx = hx - X + .06 + q * (2 * X - .12) / 33
        caño([(xx, hy - .16, Z1 + .02), (xx + rnd.uniform(-.03, .03), hy, Z1 + .1), (xx, hy + .16, Z1 + .02)], .035, te[q % 3])
    ado2 = b.copy()
    me = bpy.data.meshes.new("mo")
    me.from_pydata([(X - .24, -1.25, 2.0), (X - .24, 1.25, 2.0), (X - .24, 0, 3.1)], [], [(0, 1, 2)])
    pone(objeto("mo", me, (hx + .0, hy, 0), (0, 0, 0)), ado)
    for s in (-1.62, -.1, 1.62):
        cil(hx + s, hy - 1.66, 1.0, .055, 2.0, mad, n=14)
    caño([(hx - 1.95, hy - 1.68, 2.0), (hx + 1.95, hy - 1.68, 2.0)], .05, mad)
    caja(hx + .62, hy - 1.27, .95, .82, .06, 1.8, mad, .01)
    for q in range(5):
        caja(hx + .3 + q * .16, hy - 1.31, .95, .145, .03, 1.72, madera("4a2c16", "8a5c34", "z", .7, 0), .006)
    az = liso("2a6a9a", .55)
    caja(hx - .75, hy - 1.27, 1.2, .74, .06, .78, az, .015)
    caja(hx - .75, hy - 1.3, 1.2, .58, .04, .62, liso("ffd890", .4, emite=1.1), 0)
    for d in (0,):
        caja(hx - .75, hy - 1.33, 1.2, .04, .03, .62, az, 0)
        caja(hx - .75, hy - 1.33, 1.2, .58, .03, .04, az, 0)
    # horno de barro
    ba = revoque("a8784c", "c89a68", 4, .7)
    torno([(.62 * math.cos(q), .5 + .6 * math.sin(q)) for q in [k * math.pi / 32 for k in range(17)]], ba, (1.05, 5.3, 0))
    cil(1.05, 5.3, .25, .68, .5, ba, n=40, bisel=.04)
    bola(1.05, 4.74, .72, .17, liso("1a0e08", 1), (1, .4, 1.1))
    # ombú
    cor = revoque("5a4a3a", "8a7660", 6, 1)
    tr = [(2.75, 3.4, -.1), (2.7, 3.4, .5), (2.62, 3.4, 1.3), (2.66, 3.42, 2.1), (2.6, 3.4, 2.7)]
    tubo(tr, [1.0, .56, .42, .4, .3], cor, 7, .3, 60)
    for k in range(7):
        q = k * .9 + .3
        tubo([(2.72 + .3 * math.cos(q), 3.4 + .3 * math.sin(q), .42), (2.72 + .75 * math.cos(q), 3.4 + .75 * math.sin(q), .12), (2.72 + 1.15 * math.cos(q), 3.4 + 1.15 * math.sin(q), -.08)], [.2, .15, .05], cor, n=20)
    ho = [liso(c, .6, barniz=.15) for c in ("3a6a24", "568a30", "2a5420", "7aa03c")]
    ra = [hojas(420, .62, .17, ho, k) for k in range(3)]
    for k in range(9):
        q, r = k * 2.4, .5 + .2 * (k % 3)
        px, py, pz = 2.62 + 1.5 * r * math.cos(q), 3.4 + 1.3 * r * math.sin(q), 3.3 + .35 * (k % 4)
        tubo([(2.62, 3.4, 2.4), (2.62 + (px - 2.62) * .5, 3.4 + (py - 3.4) * .5, 2.9 + .1 * (k % 3)), (px, py, pz)], [.18, .1, .04], cor, n=12)
    for k in range(62):
        q, r, u = rnd.uniform(0, 6.28), rnd.uniform(.2, 1) ** .6, rnd.uniform(-.5, 1)
        copia(ra[k % 3], (2.62 + 1.95 * r * math.cos(q), 3.4 + 1.6 * r * math.sin(q), 3.95 + .85 * u * (1.15 - .6 * r)), rnd.uniform(.8, 1.25), (rnd.uniform(0, 3), rnd.uniform(0, 3), q))
    # molino de campo
    ch, mx, my = liso("c8ccd0", .35, .8), .95, 21
    for sx in (-1, 1):
        for sy in (-1, 1):
            caño([(mx + sx * .8, my + sy * .8, 0), (mx + sx * .12, my + sy * .12, 6.4)], .045, ch)
    for q in range(6):
        u, u1 = q / 6, (q + 1) / 6
        a0, a1 = .8 - .68 * u, .8 - .68 * u1
        caño([(mx - a1, my - a1, 6.4 * u1), (mx + a1, my - a1, 6.4 * u1)], .028, ch)
        caño([(mx - a0, my - a0, 6.4 * u), (mx + a1, my - a1, 6.4 * u1)], .02, ch)
        caño([(mx + a0, my - a0, 6.4 * u), (mx - a1, my - a1, 6.4 * u1)], .02, ch)
    rj = liso("d84030", .5)
    for q in range(16):
        a = q * math.pi / 8 + .1
        caja(mx + .78 * math.cos(a), my - .35, 6.6 + .78 * math.sin(a), .92, .02, .2, ch if q % 4 else rj, 0, (.35, -a, 0))
    for r in (.45, 1.1):
        aro(mx, my - .35, 6.6, r, .02, ch, (math.pi / 2, 0, 0))
    bola(mx, my - .4, 6.6, .13, rj)
    caja(mx + .9, my + .3, 6.75, 1.1, .03, .55, rj, 0, (0, 0, .5))
    # alambrado y vacas
    po = madera("5a4a38", "94806a", "z", .9, 0)
    for k in range(22):
        x = -11 + k * 1.05
        cil(x, 9.6 + .03 * x, .55, .045, 1.15, po, (rnd.uniform(-.05, .05), rnd.uniform(-.05, .05), 0), n=10)
    for z in (.45, .7, .95):
        caño([(-12, 9.2, z), (12, 9.9, z)], .007, liso("8a8a90", .4, .8))
    for x, y, a, s, b_ in ((2.6, 14, .4, 1.0, "f6f0e6"), (-.6, 17, 2.6, 1.0, "8a4a28"), (4.4, 18, 3.3, 1.0, "f6f0e6"), (.4, 24, .2, 1.0, "6a3018")):
        vaca((x, y, 0), a, s, int(x * 10), b_, "241a16" if b_ == "f6f0e6" else b_)
    # fogón con pava, mate y tronco
    fx, fy = 1.2, -.1
    fuego(fx, fy, .03, .62, 40)
    hi = liso("16181c", .5, .6)
    for s in (-1, 1):
        caño([(fx + s * .42, fy, 0), (fx + s * .02, fy, 1.12)], .016, hi)
    caño([(fx, fy, 1.12), (fx, fy, .86)], .007, hi)
    pv = liso("2c3038", .35, .7)
    torno([(.02, .02), (.13, .0), (.15, .06), (.14, .13), (.08, .19), (.05, .2), (.045, .22), (0, .225)], pv, (fx, fy, .56), n=32)
    caño([(fx + 0.14, fy, .64), (fx + 0.22, fy, .7), (fx + 0.25, fy, .78)], .018, pv)
    caño([(fx + -0.11, fy, .74), (fx + -0.08, fy, .88), (fx + 0.08, fy, .88), (fx + 0.11, fy, .74)], .009, pv)
    tro = madera("4a321e", "8a6640", "x", .9, 0)
    cil(-1.2, -.85, .2, .2, 1.35, tro, (0, math.pi / 2, .12), .015, n=28)
    cil(-1.87, -.93, .2, .17, .01, madera("a87848", "e0b478", "z", .8, 0), (0, math.pi / 2, .12), 0, n=28)
    guitarra((-1.28, -1.25, .52), "acustica", "a0602a", 1.42, (math.radians(-13), 0, math.radians(17)))
    torno([(.03, 0), (.06, .03), (.075, .08), (.062, .13), (.05, .15), (.045, .13)], liso("7a3a18", .4, barniz=.5), (-.78, -.86, .4), n=24)
    caño([(-.78, -.86, .5), (-.75, -.88, .62), (-.72, -.9, .68)], .006, liso("d8d8dc", .2, 1))
    cil(-.78, -.86, .535, .044, .012, liso("6a8a3a", .95), n=20)
    # bombo legüero
    cb = madera("5a3218", "a06a3a", "z", .7, .1)
    bx, by = 1.24, -1.75
    cil(bx, by, .3, .25, .5, cb, n=44)
    cu, so = tela("e8dcc4", "c8b48c", 40), liso("f0e0c0", .8)
    for z in (.05, .55):
        cil(bx, by, z, .262, .05, cu, n=44, bisel=.012)
        aro(bx, by, z + (.03 if z > .3 else -.01), .262, .016, cb)
    cil(bx, by, .581, .25, .012, revoque("e8d8b8", "fff4dc", 6, .3), n=44)
    pts = []
    for q in range(21):
        a = q * 2 * math.pi / 20
        pts.append((bx + .272 * math.cos(a), by + .272 * math.sin(a), .52 if q % 2 else .09))
    caño(pts, .007, so)
    for s in (-1, 1):
        caño([(bx + s * .1, by - .05, .6), (bx + s * .02, by - .3, .66)], .012, cb)
    nube3d(-13, 80, 30, 4.4, 3, "ffe4cc")
    nube3d(12, 82, 38, 4.0, 5, "ffe4cc")
    nube3d(1, 84, 24, 2.6, 8, "ffdcc0")
    sol((66, 0, -52), 3.9, "ffc888", .03)
    area((0, -5.5, 4.4), (0, 0, 1.0), 260, 3.4, "ffe6cc", None, False)
    camara(-5.6, 1.5, 1.8, 71)


def vinedo():
    """viñedo mendocino al sol de la tarde, con los Andes nevados y barricas"""
    cielo_degrade([(0, "fff0d0"), (.18, "c8e0f4"), (.5, "6ab0f0"), (1, "2a70d0")], 1.0)
    rnd = random.Random(139)
    tie = por_altura([(0, "7a5636"), (.5, "a07a4e"), (1, "c09a68")], -.2, .25, .8, .9)
    terreno(lambda x, y: .035 * ruido(x * 1.2, y * 1.2, 2, 4), -30, 30, -6, 60, 170, tie)
    pa = [mata(40, .15, .2, liso(c, .8), k, .006, .7) for k, c in enumerate(("7a9a3a", "a8a850", "5a8430"))]
    for k in range(700):
        y = -4.4 + 20 * rnd.random() ** 1.5
        x = rnd.choice((-1, 1)) * rnd.uniform(.55, 1.0) + rnd.choice((0, 0, -2.6, 2.6))
        copia(pa[k % 3], (x, y, -.01), rnd.uniform(.5, 1.1), (0, 0, rnd.uniform(0, 6)))
    # montañas
    nv = por_altura([(0, "5a6a4a"), (.22, "7a6a62"), (.42, "8a7c86"), (.6, "e8ecf6"), (1, "ffffff")], 0, 27, .3, .13)

    def andes(x, y):
        u = smooth((y - 62) / 30)
        q = max(0, 1 - 1.6 * abs(ruido(x * .032, y * .045, 4, 7))) ** 1.35
        p = .4 + .6 * max(math.exp(-((x + 27) / 13) ** 2), .95 * math.exp(-((x - 9) / 12) ** 2), .8 * math.exp(-((x - 42) / 15) ** 2), .7 * math.exp(-((x + 60) / 16) ** 2))
        return 33 * u * q * p - .4
    terreno(andes, -95, 95, 60, 128, 230, nv)
    lo = por_altura([(0, "4a6a30"), (.6, "7a8a44"), (1, "a09a58")], 0, 5, .4, .3)
    terreno(lambda x, y: 4.6 * smooth((y - 38) / 20) * max(0, .55 + .6 * ruido(x * .05, y * .05, 9, 3)) - .1, -70, 70, 37, 74, 120, lo)
    # plantas de vid
    ho = [liso(c, .55, barniz=.12) for c in ("5a8a2c", "7aa838", "3f6e24", "a8b440", "c89a3a")]
    ra = [hojas(330, .42, .15, ho[:4] if k else ho, k + 3) for k in range(4)]
    cep = revoque("3a2a1e", "6a5240", 9, 1)
    troncos = []
    for k in range(3):
        r2 = random.Random(k)
        p = [(.07 * math.sin(q * 1.9 + k), .06 * math.cos(q * 2.3 + k), q * .2) for q in range(6)]
        troncos.append(une([tubo(p, [.075, .055, .05, .046, .044, .05], cep, 5, .25, 22),
                            tubo([p[-1], (r2.uniform(-.1, .1), .3, 1.12), (0, .62, 1.08)], [.045, .032, .018], cep, n=12),
                            tubo([p[-1], (r2.uniform(-.1, .1), -.3, 1.12), (0, -.62, 1.08)], [.045, .032, .018], cep, n=12)]))

    def racimo(sem, mat):
        r2 = random.Random(sem)
        bm = bmesh.new()
        for k in range(46):
            u = k / 46
            rr, a = .085 * (1 - u) ** .7 * math.sqrt(r2.uniform(.35, 1)) + .008, r2.uniform(0, 6.28)
            geo = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.021 * r2.uniform(.88, 1.12))
            bmesh.ops.translate(bm, verts=geo["verts"], vec=(rr * math.cos(a), rr * math.sin(a), -.27 * u))
        me = bpy.data.meshes.new("ra")
        bm.to_mesh(me)
        bm.free()
        return pone(objeto("ra", me, (0, -90, 0), (0, 0, 0)), mat, 0, True)
    uv = [racimo(k, liso(c, .28, barniz=.35)) for k, c in enumerate(("4a1a5a", "6a2470", "34124a", "5a1a4a"))]
    po = madera("6a5640", "b0967a", "z", .9, 0)
    ala = liso("9a9aa0", .35, .8)
    for fila, x in enumerate((-1.5, 1.5, -3.7, 3.7, -5.9, 5.9, -8.2, 8.2)):
        y0 = -.95 if fila < 2 else 1.0
        y1 = 34
        for z in (1.08, 1.5):
            caño([(x, y0, z), (x, y1, z)], .006, ala)
        y, k = y0 + .3, 0
        while y < y1:
            lejos = y > 12
            if k % 4 == 0:
                cil(x, y - .55, .95, .045, 1.95, po, (rnd.uniform(-.03, .03), rnd.uniform(-.03, .03), 0), n=10)
            copia(troncos[k % 3], (x, y, -.02), 1, (0, 0, rnd.choice((0, 3.14))))
            for q in range(3 if lejos else 5):
                copia(ra[(k + q) % 4], (x + rnd.uniform(-.13, .13), y + rnd.uniform(-.6, .6), rnd.uniform(1.12, 1.68)), (rnd.uniform(.75, 1.0) * .8, rnd.uniform(.9, 1.25), rnd.uniform(.7, 1.0)), (0, 0, rnd.uniform(-.4, .4)))
            if y < 10 and fila < 4:
                for q in range(6):
                    copia(uv[rnd.randrange(4)], (x - math.copysign(rnd.uniform(.16, .34), x), y + rnd.uniform(-.6, .6), rnd.uniform(.95, 1.18)), rnd.uniform(.85, 1.2), (rnd.uniform(-.15, .15), rnd.uniform(-.15, .15), rnd.uniform(0, 6)))
            y, k = y + 1.25, k + 1
    # bodega y cipreses
    pi, tj = revoque("e8d8b8", "fff0d4", 1.6, .4), madera("8a3a20", "c8623a", "x", .8, 0, 2)
    caja(1.7, 43, 2.3, 9, 5, 4.2, pi, .06)
    for s in (-1, 1):
        caja(1.7, 43 + s * 1.55, 5.2, 9.6, 3.6, .22, tj, .03, (s * -.5, 0, 0))
    caja(-3.6, 43.5, 4.4, 2.6, 3, 8.4, pi, .06)
    torno([(2.1, 0), (0, 1.5)], tj, (-3.6, 43.5, 8.6), (0, 0, math.pi / 4), n=4)
    osc = liso("4a2a1a", .7)
    for x in (-.8, 1.1, 3.0, 4.9):
        caja(x, 40.45, 2.4, .8, .1, 1.7, osc, .02)
        cil(x, 40.45, 3.25, .4, .1, osc, (math.pi / 2, 0, 0), 0, n=24)
    caja(-3.6, 41.95, 6.4, .7, .1, 1.3, osc, .02)
    cip = [liso(c, .8) for c in ("2a4a24", "3a5e2c", "1e3a1c")]
    cp = hojas(900, .5, .13, cip, 4)
    for x, y, h in ((-6.4, 41, 7), (-7.6, 42, 6), (7.4, 40.5, 7.4), (8.8, 41.5, 6.2), (-5.4, 40.6, 5.2)):
        for q in range(8):
            u = q / 8
            copia(cp, (x, y, .5 + h * u), (1.5 * (1 - u) ** .7 + .2, 1.5 * (1 - u) ** .7 + .2, 1.5))
    # barricas, canasto con uvas, copa y guitarra
    barril(-1.12, -1.75, 1.02)
    ma2 = madera("4a2a16", "a06a3c", "z", .7, .1)
    mim = madera("8a5a2c", "d0a060", "x", .8, 0, 3)
    cx, cy = 1.02, -1.85
    for q in range(9):
        aro(cx, cy, .03 + q * .035, .21 + q * .007, .02, mim)
    cil(cx, cy, .17, .2, .3, liso("3a2414", 1), n=30, r2=.25)
    caño([(cx + .27 * math.cos(q), cy, .32 + .42 * math.sin(q)) for q in [k * math.pi / 16 for k in range(17)]], .018, mim)
    for q in range(26):
        a, r = q * 2.4, .2 * math.sqrt(q / 26)
        copia(uv[q % 4], (cx + r * math.cos(a), cy + r * math.sin(a), .5 + .07 * (1 - r * 4) + .03 * (q % 3)), 1.05, (rnd.uniform(-1.2, 1.2), rnd.uniform(-1.2, 1.2), a))
    for q in range(3):
        copia(uv[q], (cx - .3 + .08 * q, cy - .28 - .05 * q, .11), 1.05, (1.5, .2 * q, q))
    vi = liso("f4fbff", .02, vidrio=1)
    cop = [(.075, 0), (.07, .008), (.012, .016), (.01, .16), (.03, .185), (.07, .24), (.075, .31), (.062, .37)]
    torno(cop, vi, (-1.2, -1.95, .735), n=32)
    torno([(0, .19), (.03, .192), (.066, .24), (.07, .28), (0, .28)], liso("7a0f24", .1, barniz=1), (-1.2, -1.95, .735), n=32)
    bot = liso("1a3020", .08, barniz=1)
    torno([(0, 0), (.055, 0), (.058, .02), (.058, .26), (.045, .31), (.02, .35), (.018, .44), (.022, .445), (.022, .46), (0, .46)], bot, (-.98, -1.7, .735), n=32)
    torno([(.0592, .06), (.0592, .2)], liso("f4ead4", .7), (-.98, -1.7, .735), n=32)
    guitarra((1.4, -1.0, .52), "acustica", "a85e24", 1.42, (math.radians(-10), 0, math.radians(-16)))
    nube3d(-16, 118, 46, 5, 2)
    nube3d(14, 118, 54, 5.4, 5)
    sol((52, 0, 48), 4.3, "ffe2b0", .015)
    area((0, -5.5, 4.6), (0, 0, 1.0), 220, 3.4, "fff0dc", None, False)
    camara(-5.6, 1.62, 1.85, 71)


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


def cajon(loc, a=.62, p=.44, h=.2, rot=(0, 0, 0), mad=None):
    """cajón de feria de tablitas"""
    m = mad or madera("9a7040", "d8b078", "x", .75, 0)
    o = []
    for z in (.05, .14):
        for s in (-1, 1):
            o.append(caja(0, s * p / 2, z * h / .2, a, .014, .078 * h / .2, m, .002))
            o.append(caja(s * a / 2, 0, z * h / .2, .014, p, .078 * h / .2, m, .002))
    for sx in (-1, 1):
        for sy in (-1, 1):
            o.append(caja(sx * (a / 2 - .02), sy * (p / 2 - .02), h / 2, .03, .03, h + .02, m, .002))
    o.append(caja(0, 0, .015, a - .02, p - .02, .015, m, 0))
    return grupo(o, loc, 1, rot)


def verduras():
    """diccionario de verduras y frutas, cada una en una sola malla para copiar"""
    ver, ver2 = liso("3f8a34", .5), liso("6ab04a", .55)

    def costillas(r, n, hondo, alto, mat, sem=0):
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=n * 6, v_segments=18, radius=1)
        for q in bm.verts:
            a = math.atan2(q.co.y, q.co.x)
            rr = math.hypot(q.co.x, q.co.y)
            d = 1 - hondo * (1 - abs(math.cos(a * n / 2)) ** .6) * rr
            k = 1 - .32 * math.exp(-rr * rr / .06)
            q.co = Vector((q.co.x * d, q.co.y * d, q.co.z * alto * k)) * r
        me = bpy.data.meshes.new("cos")
        bm.to_mesh(me)
        bm.free()
        return pone(objeto("cos", me, (0, 0, 0), (0, 0, 0)), mat, 0, True)

    def estrella(z, r):
        me = bpy.data.meshes.new("es")
        v = [(0, 0, z + .006)] + [((r if k % 2 == 0 else r * .3) * math.cos(k * math.pi / 5), (r if k % 2 == 0 else r * .3) * math.sin(k * math.pi / 5), z - (.012 if k % 2 == 0 else 0)) for k in range(10)]
        me.from_pydata(v, [], [(0, k + 1, (k + 1) % 10 + 1) for k in range(10)])
        return pone(objeto("es", me, (0, 0, 0), (0, 0, 0)), ver)
    d = {}
    d["tomate"] = une([costillas(.062, 6, .07, .84, liso("e02418", .16, barniz=.9)), estrella(.044, .04), cil(0, 0, .052, .005, .022, ver, n=8)])
    d["naranja"] = une([costillas(.064, 3, 0, .97, liso("f88a18", .4, barniz=.3)), cil(0, 0, .05, .008, .008, ver, n=8)])
    d["limon"] = une([torno([(0, -.075), (.012, -.07), (.03, -.055), (.047, -.02), (.047, .02), (.03, .055), (.012, .07), (0, .075)], liso("f8dc28", .35, barniz=.4), n=20)])
    d["manzana"] = une([costillas(.06, 5, .04, .92, liso("c81828", .14, barniz=1)), cil(0, 0, .05, .004, .035, liso("4a2a14", .8), n=8)])
    d["palta"] = une([torno([(0, -.06), (.035, -.052), (.05, -.02), (.044, .02), (.025, .06), (.01, .078), (0, .08)], liso("2c4a20", .45, barniz=.3), n=20)])
    d["morron"] = une([costillas(.062, 4, .16, 1.25, liso("f0b010", .14, barniz=1)), cil(0, 0, .058, .008, .05, ver, n=10)])
    d["morron2"] = une([costillas(.062, 4, .16, 1.25, liso("d81c1c", .14, barniz=1)), cil(0, 0, .058, .008, .05, ver, n=10)])
    d["berenjena"] = une([torno([(0, -.12), (.03, -.115), (.055, -.08), (.056, -.04), (.044, .03), (.03, .08), (.02, .1), (0, .105)], liso("3a1450", .1, barniz=1), n=24), torno([(.034, .066), (.026, .096), (.01, .108), (.008, .14), (0, .14)], ver, n=10)])
    hj = mata(26, .012, .2, ver2, 3, .006, .35)
    hj.location = (0, 0, .1)
    d["zanahoria"] = une([torno([(0, -.13), (.006, -.12), (.018, -.04), (.028, .06), (.03, .09), (.02, .105), (0, .108)], liso("f0701c", .45), n=16), hj])
    d["zapallo"] = une([costillas(.17, 10, .2, .74, liso("f07a1c", .4, barniz=.3)), tubo([(0, 0, .09), (.01, 0, .15), (.05, 0, .19)], [.026, .018, .02], liso("6a7a34", .8), 5, .3, 14)])
    lj = [liso(c, .5) for c in ("8ac84a", "6ab03a", "a8dc68")]
    d["lechuga"] = une([hojas(150, .13, .16, lj, 6)])
    d["remolacha"] = une([costillas(.05, 3, 0, .95, liso("7a1440", .5))])
    d["cebolla"] = une([torno([(0, -.05), (.03, -.045), (.055, -.01), (.05, .02), (.02, .045), (.008, .07), (0, .08)], liso("d8a050", .3, barniz=.5), n=20)])
    ba = liso("f8d028", .4, barniz=.2)
    d["banana"] = une([tubo([(.11 * math.cos(q) - .06, k * .03 - .06, .11 * math.sin(q) - .04) for q in [.1 + w * .24 for w in range(9)]], [.006, .016, .02, .021, .021, .021, .019, .013, .007], ba, n=10) for k in range(5)])
    for o in d.values():
        o.location = (0, -90, 0)
    return d


def mercado():
    """mercado de frutas y verduras con techo de hierro y vidrio"""
    cielo("cfe6ff", 1.0)
    rnd = random.Random(137)
    pi = [caja(0, -90, 0, .43, .43, .05, revoque(a, b, 4, .15, .3), .006) for a, b in (("a89a88", "c4b8a6"), ("8a5a44", "a8745a"))]
    for j in range(-13, 44):
        for i in range(-8, 9):
            copia(pi[(i + j) % 2], (i * .44, j * .44, -.025))
    caja(0, 8, -.07, 12, 32, .04, liso("4a4038", .9), 0)
    V = verduras()
    ma, ma2 = madera("8a6034", "d0a468", "x", .75, 0), madera("5a3a1e", "9a6a3c", "z", .7, 0)
    hi, oro = liso("14503e", .4, .4), liso("d8a040", .3, .9)
    nom = list(V)
    neg, tiz = liso("1c2420", .7), liso("fffdf0", .8, emite=.35)
    notas = ("DO", "RE", "MI", "FA", "SOL", "LA", "SI")
    # puestos: cajones inclinados hacia el pasillo
    surt = ("tomate", "limon", "berenjena", "morron", "naranja", "zanahoria", "manzana", "palta", "morron2", "lechuga", "remolacha", "cebolla")
    n_ = 0
    for s in (-1, 1):
        for p in range(6):
            yc = -.15 + p * 2.15
            col = ("d8342c", "f0a020", "2a8a5a", "2878b8", "d85a8a", "e8702a")[(p * 2 + (s > 0) * 3) % 6]
            # estructura y toldo
            for yy in (yc - .98, yc + .98):
                caja(s * 1.22, yy, 1.36, .05, .05, 2.72, ma2, .005)
                caja(s * 2.7, yy, 1.5, .05, .05, 3.0, ma2, .005)
            f1, f2 = tela(col, None, 60), tela("fff6e4", None, 60)
            for q in range(8):
                yy = yc - .98 + (q + .5) * .245
                caja(s * 1.88, yy, 2.86, 1.62, .243, .02, f1 if q % 2 else f2, 0, (0, s * -.2, 0))
                me = bpy.data.meshes.new("vo")
                v = [(s * 1.09, yy - .1215 + .243 * w / 8, 2.7) for w in range(9)] + [(s * 1.085, yy - .1215 + .243 * w / 8, 2.56 - .07 * math.sin(math.pi * w / 8)) for w in range(9)]
                me.from_pydata(v, [], [(w, w + 1, 10 + w, 9 + w) for w in range(8)])
                pone(objeto("vo", me, (0, 0, 0), (0, 0, 0)), f1 if q % 2 else f2)
            # tres filas escalonadas de cajones
            for fila in range(3):
                x0, z0 = s * (1.3 + fila * .46), .34 + fila * .34
                caja(x0 + s * .02, yc, z0 - .06, .5, 2.0, .04, ma, .004, (0, s * -.42, 0))
                for q in range(3):
                    yy = yc - .65 + q * .65
                    if p < 5:
                        cajon((x0, yy, z0 - .02), .6, .42, .16, (0, s * -.42, 0) if False else (.0, s * -.42, 0), ma) if False else None
                    g_ = [caja(0, sy * .3, .08, .44, .014, .15, ma, .002) for sy in (-1, 1)] + [caja(sx * .22, 0, .08, .014, .6, .15, ma, .002) for sx in (-1, 1)]
                    grupo(g_, (x0, yy, z0), 1, (0, s * -.42, 0))
                    w = surt[n_ % 12]
                    n_ += 5
                    o = V[w]
                    det = p < 3
                    if w == "lechuga":
                        pos = [(dx, dy, .1) for dx in (-.11, .11) for dy in (-.18, 0, .18)]
                    elif w == "zanahoria":
                        pos = [(-.02 + .0 * k, -.25 + k * .045, .09 + .03 * (k % 2)) for k in range(12)] + [(.02, -.22 + k * .05, .14) for k in range(9)]
                    else:
                        paso = .108
                        pos = [(-.16 + i * paso + (j % 2) * .03, -.24 + j * paso, .1 + rnd.uniform(-.008, .008)) for i in range(4) for j in range(5)]
                        if det:
                            pos += [(-.11 + i * paso, -.19 + j * paso, .175 + rnd.uniform(-.01, .01)) for i in range(3) for j in range(4)]
                    ca, sa = math.cos(-s * .42), math.sin(-s * .42)
                    for dx, dy, dz in pos:
                        X, Z = dx * ca + dz * sa, -dx * sa + dz * ca
                        if w == "zanahoria":
                            r_ = (0, math.pi / 2 * -s + s * -.42, rnd.uniform(-.1, .1))
                        elif w in ("berenjena", "limon", "palta"):
                            r_ = (math.pi / 2 + rnd.uniform(-.2, .2), rnd.uniform(-.3, .3), rnd.uniform(-.5, .5))
                        else:
                            r_ = (rnd.uniform(-.5, .5), rnd.uniform(-.5, .5), rnd.uniform(0, 6))
                        copia(o, (x0 + X, yy + dy, z0 + Z), rnd.uniform(.88, 1.08), r_)
                    if fila == 1 and p < 4:
                        pz = [caja(0, 0, 0, .2, .012, .13, neg, .003), letrero(notas[(n_ + q) % 7], 0, -.009, 0, .1, tiz, .001)]
                        grupo(pz, (x0 - s * .24, yy, z0 + .24), 1, (-.15, 0, s * -.85))
            caja(s * 1.12, yc, .2, .03, 2.0, .4, ma, .004)
            caja(s * 1.1, yc, .32, .02, 2.0, .05, liso(col, .6), .002)
            # ristras de ajo y bananas colgando
            if p < 4:
                for q in range(2):
                    yy = yc - .5 + q * 1.0
                    if (p + q) % 2:
                        for w in range(9):
                            bola(s * 1.3 + .025 * math.cos(w * 2.4), yy + .025 * math.sin(w * 2.4), 2.42 - w * .055, .035, liso("f8f0e4", .5) if w else ver_(), (1, 1, .85))
                    else:
                        copia(V["banana"], (s * 1.32, yy, 2.32), 1.5, (0, .5 * s, s * 1.2))
                        caño([(s * 1.32, yy, 2.4), (s * 1.32, yy, 2.68)], .004, liso("c8b890", .9))
                lampara(s * 1.62, yc, 2.2, 2.8, 16, "14503e")
    # estructura de hierro y vidrio
    for k in range(8):
        y = -1.6 + k * 2.6
        pts = [(3.3 * math.cos(math.pi * q / 24), y, 3.6 + 2.2 * math.sin(math.pi * q / 24)) for q in range(25)]
        caño(pts, .055, hi)
        caño([(3.0 * math.cos(math.pi * q / 24), y, 3.5 + 1.95 * math.sin(math.pi * q / 24)) for q in range(25)], .028, hi)
        for q in range(1, 24, 2):
            aro(3.15 * math.cos(math.pi * q / 24), y, 3.55 + 2.08 * math.sin(math.pi * q / 24), .085, .012, hi, (math.pi / 2, 0, 0))
        for s in (-1, 1):
            cil(s * 3.2, y, 1.8, .07, 3.6, hi, n=20)
    for q in range(1, 24, 2):
        a = math.pi * q / 24
        caño([(3.3 * math.cos(a), -1.6, 3.6 + 2.2 * math.sin(a)), (3.3 * math.cos(a), 16.6, 3.6 + 2.2 * math.sin(a))], .022, hi)
    # fondo: arco con cartel y reloj
    caja(0, 17.5, 3, 8, .3, 6, revoque("e8c890", "f8e0b0", 2, .1), 0)
    for q in range(-3, 4):
        caja(q * 1.0, 17.3, 1.5, .7, .1, 2.6, liso("bfe0f4", .1, emite=1.3), 0)
        caja(q * 1.0, 17.22, 1.5, .05, .08, 2.6, hi, 0)
    caja(0, 11.5, 4.05, 3.4, .12, .74, liso("0e3a5a", .35, barniz=.6), .05)
    caja(0, 11.46, 4.05, 3.24, .1, .6, liso("a81c24", .35, barniz=.6), .04)
    letrero("MERCADO", 0, 11.38, 4.05, .52, liso("ffd070", .3, emite=.9), .02)
    for d in (-1.4, 1.4):
        caño([(d, 11.5, 4.4), (d, 11.5, 5.5)], .015, hi)
    # banderines
    bf = [liso(c, .7) for c in ("f04a3a", "f8c030", "38a8d8", "58b860", "f078a8")]
    for y in (.6, 3.4, 6.4):
        p = [(-2.9 + 5.8 * q / 30, y, 3.75 - .5 * math.sin(math.pi * q / 30)) for q in range(31)]
        caño(p, .006, liso("f0e8d8", .8))
        for q in range(1, 30, 2):
            x, _, z = p[q]
            recorte([(-.11, 0), (.11, 0), (0, -.24)], bf[(q // 2) % 5], (x, y, z), 1, .006)
    # adelante: zapallos, sandía cortada, canasta y guitarra
    guitarra((-1.12, -1.85, .52), "acustica", "b8662a", 1.42, (math.radians(-10), 0, math.radians(17)))
    for x, y, e, a in ((1.12, -1.75, 1.15, 0), (1.42, -1.55, 1.0, 1), (1.24, -2.02, .72, 2)):
        copia(V["zapallo"], (x, y, .125 * e), e, (0, 0, a))
    for q in range(5):
        copia(V["zanahoria"], (.92 + .03 * q, -2.12 + .05 * q, .035), 1.25, (0, math.pi / 2, .5 + .1 * q))
    copia(V["lechuga"], (-1.42, -1.35, .16), 1.2)
    # balanza colgante
    caño([(1.32, -1.0, 2.9), (1.32, -1.0, 2.35)], .008, hi)
    cil(1.32, -1.0, 2.2, .15, .06, oro, (math.pi / 2, 0, 0), .01, n=40)
    cil(1.32, -1.04, 2.2, .13, .01, liso("fffaf0", .4), (math.pi / 2, 0, 0), 0, n=40)
    caja(1.35, -1.05, 2.23, .012, .006, .11, liso("d82018", .4), 0, (0, .6, 0))
    for q in (0, 2.09, 4.19):
        caño([(1.32, -1.0, 2.04), (1.32 + .2 * math.cos(q), -1.0 + .2 * math.sin(q), 1.66)], .004, oro)
    torno([(0, 1.6), (.12, 1.61), (.21, 1.67), (.2, 1.672), (.11, 1.62), (0, 1.612)], liso("d8d8dc", .2, 1), (1.32, -1.0, 0), n=40)
    for q in range(5):
        copia(V["limon" if q % 2 else "tomate"], (1.32 + .08 * math.cos(q * 1.26), -1.0 + .08 * math.sin(q * 1.26), 1.69), .9, (q, q, 0))
    sol((24, 14, 0), 3.4, "fff2d8", .03)
    area((0, 4, 5.3), (0, 4, 0), 330, 5, "f4faff", 14, False)
    area((0, -5.5, 4.2), (0, 0, 1.0), 210, 3.2, "fff0dc", None, False)
    camara(-5.6, 1.5, 1.78, 71)


def ver_():
    return liso("7a9a4a", .7)


def ring():
    """ring de boxeo con público, reflectores y duelo de guitarras en la pantalla"""
    cielo("0a0e20", .3)
    rnd = random.Random(140)
    lona = revoque("d4dae6", "eef2fa", 2, .06, .7)
    caja(0, -1.6, -.05, 5.6, 9.6, .1, lona, 0)
    az, ro, bl = liso("1c4ab8", .5), liso("d02028", .45), liso("f4f6fa", .5)
    caja(0, 3.0, -.3, 6.0, .5, .56, az, .02)
    for s in (-1, 1):
        caja(s * 2.62, -1.6, .004, .36, 9.6, .02, az, 0)
    caja(0, 2.64, .004, 5.6, .32, .02, az, 0)
    # logo en la lona
    aro(0, -1.0, .0, 1.25, .012, ro)
    caja(0, -1.0, .002, .001, .001, .001, ro, 0)
    for k in range(5):
        a = k * 2 * math.pi / 5 + math.pi / 2
        recorte([(0, .16), (.045, .05), (.16, .045), (.07, -.03), (.1, -.14), (0, -.075), (-.1, -.14), (-.07, -.03), (-.16, .045), (-.045, .05)], ro if k % 2 else az, (1.02 * math.cos(a), -1.0 + .98 * math.sin(a), .008), .95, .006, (-math.pi / 2, 0, 0))
    # postes, sogas y protecciones
    me_ = liso("c0c4cc", .25, 1)
    for s, m in ((-1, ro), (1, az)):
        x, y = s * 2.35, 2.45
        cil(x, y, .75, .06, 1.6, me_, n=28)
        bola(x, y, 1.58, .08, liso("e0b040", .2, 1))
        caja(x - s * .1, y - .1, .74, .2, .2, 1.28, m, .06, (0, 0, math.pi / 4))
        for q in range(4):
            caja(x - s * .175, y - .175, .26 + q * .33, .21, .06, .2, bl, .025, (0, 0, s * -math.pi / 4))
    cols = (ro, bl, az, bl)
    for q in range(4):
        z = .34 + q * .33
        caño([(-2.3 + 4.6 * u / 20, 2.42, z - .012 * math.sin(math.pi * u / 20)) for u in range(21)], .024, cols[q])
        for s in (-1, 1):
            caño([(s * 2.32, 2.4, z), (s * 2.36, -6.4, z)], .024, cols[q])
    for x in (-.9, .9):
        caja(x, 2.42, .84, .035, .02, 1.05, bl, .004)
    # banquitos, baldes y guantes
    for s, m in ((-1, ro), (1, az)):
        cil(s * 1.72, 1.7, .44, .19, .05, m, n=36, bisel=.015)
        for q in range(3):
            a = q * 2.09 + .5
            caño([(s * 1.72 + .06 * math.cos(a), 1.7 + .06 * math.sin(a), .42), (s * 1.72 + .2 * math.cos(a), 1.7 + .2 * math.sin(a), 0)], .015, me_)
        cu = liso("c8202a" if s < 0 else "1c50c8", .28, barniz=.7)
        for d in (0, 1):
            gx, gy, gz = s * (2.12 - .02 * d), 2.12 - .16 * d, 1.42 - .1 * d
            pz = [bola(0, 0, 0, .115, cu, (.92, .82, 1.15)), bola(-s * .085, -.05, .03, .052, cu, (.8, .9, 1.4)), cil(0, 0, .15, .068, .12, cu, n=28, bisel=.01), cil(0, 0, .17, .071, .045, bl, n=28)]
            grupo(pz, (gx, gy, gz), 1.15, (0, .3 * s * (1 - 2 * d), .4 * s))
        caño([(s * 2.1, 2.12, 1.6), (s * 2.2, 2.3, 1.72), (s * 2.09, 1.98, 1.52)], .006, bl)
    # público en gradas
    piel = ("e8b48c", "c08a60", "8a5a3a", "f0c8a4")
    ropa = ("c83a3a", "3a62b8", "e0a030", "3a8a5a", "8a4aa0", "d8d8e0", "2a2a34", "e06a9a")
    gen = []
    for k in range(9):
        pz, cl = [], liso(ropa[k % 8], .8)
        pz.append(torno([(.0, .62), (.09, .6), (.19, .52), (.21, .3), (.17, 0)], cl, n=14))
        pz.append(bola(0, 0, .78, .115, liso(piel[k % 4], .6), (1, 1, 1.12)))
        pz.append(bola(0, .025, .83, .118, liso(("1a100a", "4a2a14", "8a5a28", "0c0a0c")[k % 4], .9), (1.03, 1, .85)))
        if k % 3 == 0:
            for s in (-1, 1):
                pz.append(tubo([(s * .19, 0, .5), (s * .3, -.02, .68), (s * .26, -.04, .95)], [.05, .045, .04], cl, n=8))
                pz.append(bola(s * .26, -.04, 1.0, .05, liso(piel[k % 4], .6)))
        elif k % 3 == 1:
            pz.append(tubo([(.19, 0, .5), (.31, -.05, .66), (.24, -.08, .98)], [.05, .045, .04], cl, n=8))
            pz.append(bola(.24, -.08, 1.03, .05, liso(piel[k % 4], .6)))
        gen.append(une(pz))
    cel = liso("dfeaff", .4, emite=9)
    for f in range(15):
        y, z = 5.2 + f * .95, -.55 + f * .46
        an = 3.4 + (y + 5.6) * .43
        caja(0, y + .3, z - .25, 26, .9, .5, liso("1a1c2a", .9), 0)
        x = -an - rnd.uniform(0, .5)
        while x < an:
            k = rnd.randrange(9)
            copia(gen[k], (x + rnd.uniform(-.06, .06), y, z + rnd.uniform(-.05, .08)), rnd.uniform(.95, 1.12), (0, 0, rnd.uniform(-.25, .25)))
            if rnd.random() < .05:
                caja(x + .24, y - .16, z + 1.1, .07, .012, .12, cel, 0)
            x += rnd.uniform(.5, .62)
    # pantalla gigante con duelo
    caja(0, 9.0, 6.55, 6.6, .4, 3.4, liso("14161e", .4, .5), .06)
    caja(-1.6, 8.76, 6.55, 3.16, .06, 3.1, liso("a8101c", .4, emite=.9), 0)
    caja(1.6, 8.76, 6.55, 3.16, .06, 3.1, liso("1030a0", .4, emite=1.1), 0)
    for s, c in ((-1, "ffd040"), (1, "f4f8ff")):
        guitarra((s * 1.7, 8.55, 6.25), "electrica", c, 2.9, (0, s * -.5, 0))
        for q in range(9):
            a = q * .7
            caja(s * 1.7 + 1.25 * math.cos(a), 8.72, 6.55 + 1.25 * math.sin(a), .5, .02, .03, liso("fff0c0", .4, emite=1.6), 0, (0, -a, 0))
    letrero("VS", 0, 8.5, 6.6, 1.25, liso("ffe050", .3, emite=4), .05)
    for z in (4.9, 8.2):
        caja(0, 8.75, z, 6.4, .1, .05, liso("ffd070", .3, emite=8), 0)
    # parrilla de luces
    tr = liso("8a8e98", .35, .9)
    for y in (-1.6, 2.4):
        for dz in (0, .28):
            caño([(-3.4, y, 5.35 + dz), (3.4, y, 5.35 + dz)], .03, tr)
        for q in range(18):
            x = -3.4 + q * .4
            caño([(x, y, 5.35 if q % 2 else 5.63), (x + .4, y, 5.63 if q % 2 else 5.35)], .016, tr)
    for s in (-1, 1):
        for dz in (0, .28):
            caño([(s * 3.0, -2, 5.35 + dz), (s * 3.0, 2.8, 5.35 + dz)], .03, tr)
    for q in range(6):
        x = -2.5 + q
        for y in (2.3,):
            pz = [cil(0, 0, 0, .15, .26, liso("16181e", .4, .5), n=32, r2=.11), cil(0, 0, -.135, .135, .012, liso("fff4dc", .3, emite=26), n=32)]
            grupo(pz, (x, y, 5.12), 1, (.32, 0, 0))
        foco((x, 2.2, 5.0), (x * .55, -.9, 0), 330, 24, ("fff0d8", "d8e8ff")[q % 2], .5, .06)
    for s, c in ((-1, "ff3040"), (1, "3070ff")):
        foco((s * 4.2, 4.5, 6.4), (s * .6, -1.2, .4), 900, 26, c, .6, .1)
    # guitarras del duelo, campana y micrófono
    guitarra((-1.2, -1.7, .52), "electrica", "e8202c", 1.45, (math.radians(-10), 0, math.radians(17)))
    guitarra((1.2, -1.7, .52), "electrica", "1c5ae0", 1.45, (math.radians(-10), 0, math.radians(-17)))
    ampli(-1.68, -.95, 0, .62, .6, "1c1c22", "8a2a2a", .2)
    ampli(1.68, -.95, 0, .62, .6, "1c1c22", "2a4a9a", -.2)
    caño([(0, 1.0, 5.3), (0, 1.0, 3.35)], .008, liso("101010", .5))
    pz = [torno([(.0, -.19), (.03, -.18), (.045, -.12), (.05, .1), (.03, .13), (0, .13)], me_, n=28), torno([(.052, -.14), (.055, -.02)], liso("2a2c34", .5, .5), n=28), bola(0, 0, -.19, .055, liso("50545e", .5, .8), (1, 1, 1.2))]
    grupo(pz, (0, 1.0, 3.2), 1.25)
    # haces de colores que cruzan el techo
    for q in range(8):
        x = -4.2 + q * 1.2
        foco((x, 6.5, 7.6), (x * -.5, 1.5, 11 if q % 2 else 9.5), 900, 13, ("ff3050", "ffd060", "4080ff", "ffffff")[q % 4], .5, .05)
        cil(x, 6.5, 7.5, .16, .22, liso("16181e", .4, .5), n=24)
    for x in (-6.4, -3.2, 0, 3.2, 6.4):
        for dz in (0, .4):
            caño([(x, 3, 11.2 + dz), (x, 26, 11.2 + dz)], .05, tr)
        for q in range(13):
            y = 3.4 + q * 1.7
            caño([(x, y, 11.2), (x, y + .85, 11.6), (x, y + 1.7, 11.2)], .025, tr)
            caja(x, y, 11.1, .5, .3, .12, liso("16181e", .4, .5), .02)
            caja(x, y, 11.03, .44, .24, .02, liso(("fff0d8", "ff6a80", "80a8ff")[(q + int(x)) % 3], .3, emite=14), 0)
    for q in range(5):
        caño([(-8, 4 + q * 4.6, 11.4), (8, 4 + q * 4.6, 11.4)], .05, tr)
    niebla(.03, "dfe6ff", ((0, 3, 5), (11, 12, 10.4)))
    area((0, 4.2, 6.2), (0, 12, 3), 420, 5, "8a9ae0", None, False)
    area((0, -5.5, 4.4), (0, 0, 1.0), 170, 3.2, "f4ecff", None, False)
    camara(-5.6, 1.45, 1.9, 71)


def hielo(h="cdeafa", rug=.12, v=.55, emite=0):
    """hielo: translúcido, con burbujas y grietas"""
    m, nt, b = nuevo("hielo")
    t = textura(nt, "ShaderNodeTexNoise", 3.2, Detail=9, Roughness=.7, Distortion=1.2)
    r = rampa(nt, t.outputs["Fac"], [(.3, h), (.55, "ffffff"), (.75, h)])
    nt.links.new(r.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value, b.inputs["Transmission Weight"].default_value, b.inputs["IOR"].default_value = rug, v, 1.31
    b.inputs["Coat Weight"].default_value = .6
    if emite:
        nt.links.new(r.outputs["Color"], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = emite
    relieve(nt, b, t.outputs["Fac"], .35, .02)
    return m


def pinta(g, mat):
    """cambia todos los materiales de un grupo"""
    for o in g.children_recursive:
        if o.type in ("MESH", "CURVE", "FONT"):
            o.data.materials.clear()
            o.data.materials.append(mat)
    return g


def iglu():
    """sala de conciertos de hielo: cúpula de bloques, instrumentos de hielo y aurora en la entrada"""
    cielo("0a1430", .35)
    rnd = random.Random(135)
    # cúpula de bloques, con la luz azul filtrándose por las juntas
    cy = -.6
    R = 4.1
    mats = [hielo("5aa8dc", .14, .2), hielo("3f90cc", .14, .2), hielo("82c4ec", .14, .2)]
    filas = 11
    for f in range(filas):
        e0, e1 = f * math.pi / 2 / filas, (f + 1) * math.pi / 2 / filas - (.05 if f == filas - 1 else 0)
        n = max(6, int(2 * math.pi * R * math.cos((e0 + e1) / 2) / .85))
        da = math.pi / n * .972
        ge = .009
        piezas = []
        for m in mats:
            v = []
            for e in (e0 + ge, e1 - ge):
                for rr in (R - .15, R + .15):
                    for s_ in (-1, 1):
                        v.append((rr * math.cos(e) * math.sin(s_ * da), rr * math.cos(e) * math.cos(s_ * da), rr * 1.28 * math.sin(e) + .1))
            me = bpy.data.meshes.new("blo")
            me.from_pydata(v, [], [(0, 1, 5, 4), (3, 2, 6, 7), (2, 0, 4, 6), (1, 3, 7, 5), (4, 5, 7, 6), (2, 3, 1, 0)])
            piezas.append(pone(objeto("blo", me, (0, -90, 0), (0, 0, 0)), m, .045))
        for k in range(n):
            a = 2 * math.pi * (k + (f % 2) * .5) / n
            em = (e0 + e1) / 2
            x, y, z = R * math.cos(em) * math.sin(a), cy + R * math.cos(em) * math.cos(a), R * 1.28 * math.sin(em) + .1
            if y > 1.2 and abs(x) < 1.5 and z < 2.7 or y < cy - 1.7:
                continue
            copia(piezas[rnd.randrange(3)], (0, cy, 0), 1, (0, 0, -a))
    v, fz = [], []
    m_ = 48
    for j in range(17):
        e = j / 16 * math.pi / 2
        for i in range(m_):
            a = 2 * math.pi * i / m_
            v.append(((R + .22) * math.cos(e) * math.sin(a), cy + (R + .22) * math.cos(e) * math.cos(a), (R + .22) * 1.28 * math.sin(e) + .1))
    for j in range(16):
        for i in range(m_):
            q = [j * m_ + i, j * m_ + (i + 1) % m_, (j + 1) * m_ + (i + 1) % m_, (j + 1) * m_ + i]
            c = [sum(v[w][d] for w in q) / 4 for d in range(3)]
            if c[1] > 1.2 and abs(c[0]) < 1.6 and c[2] < 2.8 or c[1] < cy - 1.4:
                continue
            fz.append(q)
    me = bpy.data.meshes.new("cu")
    me.from_pydata(v, [], fz)
    pone(objeto("cu", me, (0, 0, 0), (0, 0, 0)), liso("1060ff", .8, emite=1.1))
    # arco de entrada tallado
    ar = hielo("a8dcf8", .1, .4, .12)
    pts = [(1.42 * math.cos(math.pi * q / 24), 3.15, 1.5 + 1.42 * math.sin(math.pi * q / 24)) for q in range(25)]
    caño([(1.42, 3.15, 0)] + pts + [(-1.42, 3.15, 0)], .17, ar)
    hue = [(1.4, -.2, 1), (1.4, 1.5, 1)] + [(1.4 * math.cos(math.pi * q / 16), 1.5 + 1.4 * math.sin(math.pi * q / 16)) for q in range(1, 16)] + [(-1.4, 1.5, 1), (-1.4, -.2, 1)]
    mur = silueta([(-2.0, -.4, 1), (2.0, -.4, 1), (2.0, 2.5, 1), (1.5, 3.3, 1), (-1.5, 3.3, 1), (-2.0, 2.5, 1)], .3, mats[0], .02, [hue])
    mur.location = (0, 3.22, 0)
    for q in range(0, 25, 2):
        x, y, z = pts[q]
        torno([(.05, 0), (.03, -.12), (0, -.3 - .16 * rnd.random())], ar, (x * .93, 3.05, z - .1 if q not in (0, 24) else z), n=10)
    # piso de nieve
    ni = por_altura([(0, "7aa8d8"), (.5, "b8d8f4"), (1, "e8f4ff")], -.1, .16, .3, 2.0, .7)
    terreno(lambda x, y: .03 * ruido(x * 1.4, y * 1.4, 1, 5) + .2 * smooth((math.hypot(x, y - cy) - 3.0) / 1.0) * (0 if (abs(x) < 1.2 and y > 1) else 1), -4.4, 4.4, -6, 4, 150, ni)
    terreno(lambda x, y: .12 * ruido(x * .3, y * .3, 4, 5) - .04 + .8 * smooth((y - 16) / 20) * abs(ruido(x * .1, y * .1, 7, 3)), -30, 30, 3.4, 60, 120, ni)
    # afuera: pinos, montaña, estrellas y aurora
    pv = liso("1c4a44", .8)
    nv = liso("e4f2ff", .7)
    for x, y, h in ((-3.2, 12, 3.4), (-1.9, 15, 3.0), (2.4, 13, 3.8), (3.6, 17, 3.4), (-4.6, 18, 4.2), (1.0, 22, 3.0), (5.2, 21, 4.0)):
        pino(x, y, h, pv, int(x * 10), nv, .0)
    estrellas(150, 5, 95, 6, 60, 34)
    for q, (x0, c1, c2, z0) in enumerate(((-9, "30ffa0", "20a0ff", 4), (4, "60ffc0", "b050ff", 8), (-2, "40f0b0", "6060ff", 13))):
        m, nt, b = nuevo("aur")
        tc, sx = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Generated"], sx.inputs[0])
        r = rampa(nt, sx.outputs["Z"], [(0, "000000"), (.12, c1), (.45, c2), (1, "000000")])
        nt.links.new(r.outputs["Color"], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = 1.5
        b.inputs["Base Color"].default_value = rgb("000000")
        b.inputs["Alpha"].default_value = 1
        v = []
        for i in range(81):
            u = i / 80
            x = x0 - 22 + 44 * u
            y = 86 + 4 * math.sin(u * 9 + q)
            zz = z0 + 3 * math.sin(u * 7 + q * 2) + 5 * u
            v += [(x, y, zz), (x + 1.2, y, zz + 7 + 3 * math.sin(u * 23 + q))]
        me = bpy.data.meshes.new("au")
        me.from_pydata(v, [], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(80)])
        # se funde con el cielo por transparencia
        mx, tr = nt.nodes.new("ShaderNodeMixShader"), nt.nodes.new("ShaderNodeBsdfTransparent")
        ra = rampa(nt, sx.outputs["Z"], [(0, "000000"), (.2, "b0b0b0"), (.5, "606060"), (1, "000000")])
        nt.links.new(ra.outputs["Color"], mx.inputs[0])
        nt.links.new(tr.outputs[0], mx.inputs[1])
        nt.links.new(b.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
        pone(objeto("au", me, (0, 0, 0), (0, 0, 0)), m, 0, True)
    # instrumentos de hielo sobre pedestales
    cla, ped = hielo("a8e4ff", .05, .5, .2), hielo("5cb0e8", .12, .35, .06)
    for x, y, h in ((-1.45, .2, .62), (1.5, .3, .62)):
        cil(x, y, h / 2, .4, h, ped, n=8, bisel=.03, r2=.33)
        punto((x, y - .5, .2), 9, "40c0ff", .1)
    pinta(violin((-1.45, .15, 1.28), 1.9, (math.radians(-6), 0, .22)), cla)
    pinta(arpa((1.5, .3, .62), 1.05, (0, 0, -.35)), cla)
    pinta(guitarra((-1.2, -1.75, .52), "acustica", "c98a4a", 1.42, (math.radians(-10), 0, math.radians(17))), hielo("9cdcff", .05, .45, .2))
    # marimba de barras de hielo y tambor
    pz = [caja(0, 0, .5, 1.0, .06, .06, ped, .015), caja(0, .26, .5, 1.0, .06, .06, ped, .015)]
    for q in range(8):
        pz.append(caja(-.43 + q * .123, .13, .56, .098, .52 - q * .035, .05, cla, .018))
    for sx in (-1, 1):
        pz.append(caja(sx * .46, .13, .25, .07, .3, .5, ped, .02))
    grupo(pz, (1.2, -1.85, 0), .95, (0, 0, -.32))
    for d in (-.1, .16):
        caño([(1.1 + d, -2.0, .6), (1.22 + d, -1.72, .66)], .01, madera("5a3418", "a06a3a", "y", .6, 0))
        bola(1.22 + d, -1.72, .66, .032, liso("ff5a7a", .6))
    # faroles y velas en la nieve
    for x, y in ((-1.0, 2.4), (1.0, 2.4), (-2.1, -1.2), (2.15, -.9), (-.95, .9), (.95, 1.0)):
        for q in range(8):
            a = q * math.pi / 4
            caja(x + .1 * math.cos(a), y + .1 * math.sin(a), .1, .075, .03, .2, ped, .01, (0, 0, a + math.pi / 2))
        llama(x, y, .06, .17, .03, int(x * 7))
        punto((x, y, .28), 11, "ffa850", .05)
    # araña de hielo colgando
    caño([(0, -.2, 4.25), (0, -.2, 5.3)], .012, ped)
    for rr, z, n in ((.62, 4.1, 14), (.42, 3.92, 11), (.2, 3.76, 7)):
        aro(0, -.2, z + .1, rr, .02, ped)
        for k in range(n):
            a = 2 * math.pi * k / n
            torno([(.028, .1), (.022, 0), (0, -.24)], cla, (rr * math.cos(a), -.2 + rr * math.sin(a), z), n=8)
    punto((0, -.2, 4.0), 26, "a0e0ff", .2)
    foco((-2.4, -2.6, .3), (-1.6, 1.8, 3.2), 330, 74, "ff30b0", .8, .2)
    foco((2.4, -2.6, .3), (1.6, 1.8, 3.2), 330, 74, "7a40ff", .8, .2)
    sol((50, 0, 200), .35, "90c0ff", .02)
    area((0, -5.3, 4.2), (0, -1, .4), 46, 3, "e8f0ff", None, False)
    camara(-5.6, 1.45, 1.85, 71)


def cubierta():
    """cubierta de un transatlántico en una noche estrellada, con los atriles de la orquesta"""
    cielo_degrade([(0, "2a3a6a"), (.2, "14204a"), (1, "040818")], .9)
    rnd = random.Random(136)
    est = liso("ffffff", 1, emite=6)
    for _ in range(420):
        bola(rnd.uniform(-66, 66), 96, rnd.uniform(1, 80), rnd.choice((.05, .06, .08, .15)), est)
    agua(-90, 90, -8, 100, -6.5, "0a1c38", .3, .5, .06)
    # hielo a lo lejos
    ih = revoque("b8d4ec", "eaf6ff", .4, .6, .5)
    roca(11, 74, -5.6, 7.5, ih, 3, (1.3, .8, 1.15), 5)
    roca(20, 82, -6, 5, ih, 6, (1.2, .8, .9), 5)
    piso_tablas(madera("8a6238", "d0a066", "y", .32, .35), -2.7, 2.75, -6.5, 34, .13)
    bl, cre, neg = liso("f4f2ea", .3, barniz=.5), liso("e8d8b0", .4), liso("14161c", .4)
    lat = liso("e0b048", .2, 1)
    # superestructura a la izquierda
    caja(-2.95, 14, 1.35, .3, 41, 2.7, bl, 0)
    caja(-2.5, 14, 2.78, 1.35, 41, .1, bl, .02)
    caja(-2.5, 14, 2.7, 1.3, 41, .05, madera("6a4424", "b08050", "y", .5, .2), 0)
    lu = liso("ffd890", .4, emite=2.3)
    for k in range(15):
        y = -3.4 + k * 1.5
        if k % 4 == 2:
            caja(-2.78, y, 1.12, .06, .86, 2.1, madera("4a2412", "8a5030", "z", .4, .5), .02)
            caja(-2.74, y, 1.62, .05, .46, .56, lu, .02)
            bola(-2.72, y + .34, 1.05, .03, lat)
        else:
            for a, b, m in ((.8, 1.02, lat), (.7, .92, lu)):
                caja(-2.79 + .02 * (m is lu), y, 1.62, .06, a, b, m, .06)
            caja(-2.75, y, 1.62, .04, .03, .92, lat, 0)
            caja(-2.75, y, 1.72, .04, .7, .03, lat, 0)
        if k % 2 == 0:
            cil(-2.2, y + .75, 2.62, .11, .05, lat, n=28)
            bola(-2.2, y + .75, 2.56, .085, liso("ffe4b0", .3, emite=9), (1, 1, .7))
            if k < 11:
                punto((-2.15, y + .75, 2.4), 34, "ffcf90", .09)
    # columnas y barandas a la derecha
    for k in range(12):
        y = -4.2 + k * 1.6
        cil(2.55, y, .55, .032, 1.1, bl, n=16)
        bola(2.55, y, 1.12, .045, bl)
    for z in (.28, .54, .8):
        caño([(2.55, -6, z), (2.55, 34, z)], .016, bl)
    caño([(2.55, -6, 1.08), (2.55, 34, 1.08)], .042, madera("5a3018", "a86a38", "y", .3, .7))
    for k in range(6):
        y = 1.2 + k * 5
        caño([(-1.9, y, 0), (-1.9, y, 2.72)], .04, bl)
    # botes salvavidas en sus pescantes
    for k in range(4):
        y = 4.6 + k * 6.2
        me = bpy.data.meshes.new("bot")
        v, f = [], []
        for j in range(17):
            u = -1 + j / 8
            a, h = .62 * (1 - abs(u) ** 2.6), .1 * u * u
            for i in range(13):
                q = math.pi * i / 12
                v.append((2.75 + a * math.cos(q), y + 2.2 * u, 2.95 + h * 1.6 - (.62 + 0 * h) * (1 - abs(u) ** 5) * math.sin(q) ** .8))
        for j in range(16):
            for i in range(12):
                f.append((j * 13 + i, j * 13 + i + 1, (j + 1) * 13 + i + 1, (j + 1) * 13 + i))
        me.from_pydata(v, [], f)
        o = pone(objeto("bot", me, (0, 0, 0), (0, 0, 0)), bl, 0, True)
        md = o.modifiers.new("s", "SOLIDIFY")
        md.thickness = .04
        caja(2.75, y, 2.98, 1.0, 3.5, .06, tela("8a8070", "a89c88", 60), .02)
        for j in (0, 1):
            pt = [(2.75 + (.66 * (1 - abs(u) ** 2.6)) * -1, y + 2.2 * u, 2.93 + .16 * u * u) for u in [-1 + w / 10 for w in range(21)]]
        caño(pt, .03, madera("5a3018", "a86a38", "y", .4, .5))
        for s in (-1, 1):
            yy = y + s * 1.6
            caño([(2.35, yy, 0), (2.35, yy, 2.9), (2.42, yy, 3.5), (2.62, yy, 3.86), (2.8, yy, 3.8)], .05, bl)
            for d in (-.04, .04):
                caño([(2.78 + d, yy, 3.8), (2.78 + d, yy, 3.05)], .012, liso("d8c8a0", .8))
            cil(2.78, yy, 3.7, .06, .08, madera("5a3018", "a86a38", "y", .4, .5), (0, math.pi / 2, 0), n=20)
    # chimeneas
    for k in range(3):
        y = 12 + k * 11
        x = -6.2
        torno([(1.7, 2.5), (1.62, 9.6)], liso("d89a40", .5), (x, y, 0), (-.08, 0, 0), n=48)
        torno([(1.64, 9.6), (1.6, 12.2), (1.45, 12.2), (1.45, 11.6)], neg, (x, y, 0), (-.08, 0, 0), n=48)
        caño([(x + 1.6, y, 11.8), (2.4, y - 5, 3.6)], .014, neg)
    # salvavidas y reposeras
    ani, roj = liso("f8f4ea", .5), liso("d02a28", .5)
    aro(-2.7, .85, 1.7, .27, .075, ani, (0, math.pi / 2, 0)) if False else None
    for y in (6.0,):
        aro(2.5, y, .62, .27, .07, ani, (0, math.pi / 2, 0))
    te, re = madera("6a3c1e", "b8783e", "x", .5, .3), tela("b8c4d8", "d4dcea", 60)
    for y in (2.8, 4.9, 7.0):
        p = [caja(0, 0, .34, .54, .86, .04, re, .01), caja(0, .62, .6, .54, .04, .66, re, .01, (-.6, 0, 0)), caja(0, -.72, .2, .52, .56, .04, re, .01, (.35, 0, 0))]
        for s in (-1, 1):
            p += [caño([(s * .3, -.95, .08), (s * .3, -.4, .33), (s * .3, .42, .36), (s * .3, .84, .94)], .022, te), caño([(s * .3, -.3, .34), (s * .3, .3, 0)], .02, te), caño([(s * .3, .4, .34), (s * .3, -.1, 0)], .02, te), caja(s * .32, .02, .54, .06, .7, .03, te, .01)]
        grupo(p, (-1.95, y, 0), .92, (0, 0, -math.pi / 2 - .15))
    # orquesta: sillas, violines, chelo y atriles con partituras
    for x, y, a in ((-1.0, .55, .5), (-.05, 1.35, 0), (1.05, .75, -.55), (1.85, -.35, -1.0)):
        silla((x, y + .2, 0), a, 1)
    violin((-1.0, .42, .74), 1.25, (math.radians(-16), .25, .5))
    violin((-.05, 1.22, .74), 1.25, (math.radians(-16), -.2, 0), "a85a20")
    violin((1.02, .36, .8), 2.6, (math.radians(-12), 0, -.3), "7a3a14")
    violin((1.8, -.46, .74), 1.25, (math.radians(-16), .2, -.9))
    for x, y, a in ((-1.25, -.3, .35), (.0, .5, 0), (1.45, -.6, -.45)):
        caño([(x, y, .05), (x, y, 1.05)], .012, lat)
        for q in (0, 2.1, 4.2):
            caño([(x, y, .3), (x + .2 * math.cos(q), y + .2 * math.sin(q), 0)], .01, lat)
        p = [caja(0, 0, 0, .46, .015, .32, lat, .004), caja(-.1, -.012, .01, .19, .008, .26, liso("fff8e4", .8), 0), caja(.1, -.012, .01, .19, .008, .26, liso("fff8e4", .8), 0)]
        for d in (-.1, .1):
            for q in range(5):
                p.append(caja(d, -.018, -.08 + q * .045, .15, .002, .006, neg, 0))
        grupo(p, (x, y - .02, 1.17), 1, (-.35, 0, a))
        punto((x, y - .25, 1.45), 5, "ffd8a0", .05)
    guitarra((-1.22, -1.72, .52), "acustica", "b0662a", 1.42, (math.radians(-10), 0, math.radians(17)))
    # estuche de violín, farol
    es = liso("1a120e", .4, barniz=.5)
    pz = [silueta([(x * 1.35, z * 1.15) for x, z in ((0, -.22), (.12, -.2), (.13, -.05), (.09, .08), (.06, .3), (0, .33), (-.06, .3), (-.09, .08), (-.13, -.05), (-.12, -.2))], .1, es, .02)]
    grupo(pz, (1.2, -1.7, .08), 1.35, (math.pi / 2 * 0 - math.pi / 2, 0, .7))
    x, y = 1.42, -1.15
    cil(x, y, .05, .12, .1, lat, n=32)
    cil(x, y, .22, .085, .22, liso("fff0d0", .05, vidrio=1), n=32)
    llama(x, y, .12, .16, .03, 3)
    torno([(.11, .34), (.05, .42), (.03, .47), (0, .47)], lat, (x, y, 0), n=32)
    caño([(x - .1, y, .33), (x - .1, y, .5), (x, y, .6), (x + .1, y, .5), (x + .1, y, .33)], .008, lat)
    punto((x, y - .1, .3), 20, "ffb860", .06)
    area((0, -5.5, 4.4), (0, 0, 1.0), 170, 3.2, "ffe8cc", None, False)
    area((3.4, -2, 5), (0, 1, .5), 90, 3, "88a8ff", None, False)
    camara(-5.6, 1.5, 1.95, 71)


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


def rueda_dentada(x, y, z, r, mat, dientes=18, g=.14, rayos=5, giro=0, eje=None):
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


def nieve_mat(h="eef4ff", rel=.15):
    nv, nt, b = nuevo("nieve")
    b.inputs["Base Color"].default_value, b.inputs["Roughness"].default_value = rgb(h), .55
    b.inputs["Subsurface Weight"].default_value = .25
    f = textura(nt, "ShaderNodeTexNoise", 30, Detail=6)
    relieve(nt, b, f.outputs["Fac"], rel, .02)
    return nv


def saco(mat, sem=0, a=.52, b=.3, h=.2):
    """bolsa de arena, para copiar"""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=22, radius=1)
    s = lambda v, e: math.copysign(abs(v) ** e, v)
    for q in bm.verts:
        p = q.co.copy()
        d = 1 + .07 * noise.fractal(p * 1.7 + Vector((sem * 5.3, 0, 0)), 1, 2, 3)
        q.co = Vector((s(p.x, .5) * a / 2, s(p.y, .6) * b / 2 * (1 - .18 * abs(p.x) ** 3), s(p.z, .7) * h / 2 * (1 - .25 * abs(p.x) ** 4))) * d
    me = bpy.data.meshes.new("saco")
    bm.to_mesh(me)
    bm.free()
    return pone(objeto("saco", me, (0, -90, 0), (0, 0, 0)), mat, 0, True)


def arbolito(x, y, z, h, nv, sem=0, velas=16, luz=14, estrella=True):
    """pinito de Navidad con velas prendidas"""
    rnd = random.Random(sem)
    pino(x, y, h, liso("1f5a38", .85), sem, nv, z)
    lla, cera = liso("ffb648", .4, emite=26), liso("fff4dc", .5)
    for k in range(velas):
        t = (k + .5) / velas * .86
        r, a = h * .235 * (1 - t) ** .85 + .04, k * 2.4 + rnd.uniform(-.3, .3)
        px, py, pz = x + r * math.cos(a), y + r * math.sin(a), z + h * (.2 + .8 * t)
        cil(px, py, pz, .011 * h ** .5, .07 * h ** .5, cera, n=10, bisel=0)
        bola(px, py, pz + .06 * h ** .5, .016 * h ** .5, lla, (1, 1, 1.9))
    if estrella:
        pts = [((.1 if q % 2 == 0 else .042) * math.sin(q * math.pi / 5), (.1 if q % 2 == 0 else .042) * math.cos(q * math.pi / 5)) for q in range(10)]
        recorte(pts, liso("ffd860", .3, .3, emite=4), (x, y - .02, z + h * 1.04), h ** .6, .03)
    if luz:
        punto((x, y - h * .34, z + h * .5), luz, "ffb45a", .12)


def farol(loc, s=1, fuerza=16, h="ffb050"):
    """farol de querosén"""
    x, y, z = loc
    hi, vi = liso("3a3430", .45, .8), liso("fff0d0", .05, vidrio=1)
    pz = [torno([(0, 0), (.09, 0), (.095, .02), (.085, .06), (.05, .08), (.05, .1)], hi, n=28),
          torno([(.05, .1), (.075, .15), (.075, .2), (.05, .27)], vi, n=28),
          torno([(.05, .27), (.07, .28), (.05, .33), (.03, .34), (.03, .37), (0, .37)], hi, n=28), bola(0, 0, .17, .022, liso(h, .4, emite=40), (1, 1, 1.9))]
    for d in (-1, 1):
        pz.append(caño([(d * .095, 0, .03), (d * .1, 0, .2), (d * .06, 0, .32)], .006, hi))
    pz.append(caño([(.1 * math.cos(math.pi * k / 12), 0, .33 + .13 * math.sin(math.pi * k / 12)) for k in range(13)], .005, hi))
    grupo(pz, loc, s)
    if fuerza:
        punto((x, y - .13 * s, z + .2 * s), fuerza, h, .08)


def alambrado(pts, nv, sem=0, hilos=3, alto=.95):
    """postes con alambre de púas a lo largo de los puntos (x, y, z)"""
    rnd = random.Random(sem)
    po, al = madera("2e2018", "6a4e38", "z", .9, 0), liso("4a4a52", .5, .7)
    tops = []
    for k, (x, y, z) in enumerate(pts):
        ix, iy = rnd.uniform(-.1, .1), rnd.uniform(-.1, .1)
        cil(x, y, z + alto / 2, .045, alto + .1, po, (iy, ix, 0), n=12)
        bola(x + ix * alto / 2, y - iy * alto / 2, z + alto + .07, .06, nv, (1, 1, .5))
        tops.append((x, y, z, ix, iy))
    for a, b in zip(tops, tops[1:]):
        L = math.dist(a[:2], b[:2])
        n = max(8, int(L / .09))
        for hh in range(hilos):
            u0 = alto * (.3 + .62 * hh / max(1, hilos - 1))
            p = []
            for q in range(n + 1):
                u = q / n
                p.append((a[0] + (b[0] - a[0]) * u + .025 * math.sin(q * 1.9 + hh), a[1] + (b[1] - a[1]) * u + .025 * math.cos(q * 1.9), a[2] + (b[2] - a[2]) * u + u0 - .1 * math.sin(math.pi * u) + .025 * math.cos(q * 1.9)))
            caño(p, .0055, al)
            for q in range(1, n, 3):
                x, y, z = p[q]
                caño([(x - .035, y, z - .035), (x + .035, y, z + .035)], .004, al)
                caño([(x + .035, y, z - .03), (x - .035, y, z + .03)], .004, al)


def arbol_seco(x, y, z, h, mat, sem=0, prof=4):
    """árbol sin hojas"""
    rnd = random.Random(sem)

    def rama(p, d, L, r, n):
        q = p + d * L
        m = p + d * L * .5 + Vector((rnd.uniform(-.06, .06), rnd.uniform(-.06, .06), 0)) * L
        tubo([tuple(p), tuple(m), tuple(q)], [r, r * .85, r * .68], mat, n=8)
        if n:
            for _ in range(2 if n > 1 else 3):
                e = (d + Vector((rnd.uniform(-.75, .75), rnd.uniform(-.6, .6), rnd.uniform(.05, .5)))).normalized()
                rama(q, e, L * rnd.uniform(.6, .82), r * .62, n - 1)
    rama(Vector((x, y, z)), Vector((rnd.uniform(-.08, .08), 0, 1)).normalized(), h * .36, h * .035, prof)


def copos(n, sem=0, y1=9, h="ffffff", emite=.9):
    rnd = random.Random(sem)
    c = liso(h, .8, emite=emite)
    for _ in range(n):
        y = rnd.uniform(-3.6, y1)
        w = (5.5 + y) * .42
        bola(rnd.uniform(-w, w), y, rnd.uniform(.1, 6.5), rnd.uniform(.007, .018), c)


def trincheras():
    """Nochebuena de 1914: trinchera nevada con arbolitos con velas sobre las bolsas"""
    rnd = random.Random(148)
    cielo_degrade([(0, "8a94cc"), (.16, "5464ac"), (.45, "28387e"), (1, "101a4c")], .85)
    estrellas(330, 148)
    luna(-3.4, 60, 27, 2.5, 2.2, "b8b8b0", "fffdf0")
    nv = nieve_mat()
    ma = [madera(a, b, "y", .85, 0) for a, b in (("3a2618", "80583a"), ("46301e", "8e6644"), ("2e1e14", "6e4a30"))]
    mz = madera("3a2618", "7a5438", "z", .85, 0)
    mx = [madera(a, b, "x", .85, 0) for a, b in (("4a3222", "9a7250"), ("56402c", "a88260"))]
    X, FO = 1.86, 8.2
    # paredes de tablas y postes
    for s in (-1, 1):
        for f in range(7):
            y = -6 + rnd.uniform(-1, 0)
            while y < FO:
                L = rnd.uniform(1.6, 2.4)
                caja(s * (X + .02 * rnd.random() + .018 * f), y + L / 2, .17 + f * .29, .05, L - .015, .275, rnd.choice(ma), .01, (rnd.uniform(-.006, .006), 0, 0))
                y += L
        for k in range(9):
            y = -4.6 + k * 1.55
            caja(s * (X - .06), y, 1.08, .11, .13, 2.2, mz, .015, (0, s * .05, 0))
    # bolsas de arena
    sa = [saco(tela(a, b, 90), k) for k, (a, b) in enumerate((("8a7a58", "b09c74"), ("7c6c4e", "a08c66"), ("968664", "bcaa82"), ("74664a", "968260")))]
    for s in (-1, 1):
        for f in range(3):
            y = -5.4 + .26 * (f % 2)
            while y < FO + 1:
                copia(rnd.choice(sa), (s * (X + .16 + .03 * f) + rnd.uniform(-.02, .02), y, 2.2 + f * .165), rnd.uniform(.96, 1.06), (0, 0, math.pi / 2 + rnd.uniform(-.08, .08)))
                y += .53
    # nieve arriba, cayendo sobre las bolsas
    for s in (-1, 1):
        def alto(x, y, s=s):
            q = abs(x) - X
            return 2.6 + .13 * ruido(x * .7, y * .7, 3, 4) + .05 * smooth(q / 2) - .3 * smooth((.13 + .06 * math.sin(y * 3.1 + s) - q) / .13) + .9 * smooth((q - 6) / 10)
        terreno(alto, *((X - .02, 26) if s > 0 else (-26, -X + .02)), -6, 44, 190, nv)
    # piso: nieve pisada y pasarela de tablas
    terreno(lambda x, y: .035 + .05 * ruido(x * 2.2, y * 2.2, 7, 4) - .055 * smooth((.62 - abs(x)) / .2) + .12 * smooth((abs(x) - 1.2) / .6), -X - .1, X + .1, -6.5, FO + .4, 130, nv)
    for s in (-1, 1):
        caja(s * .36, 1, .035, .09, 14, .05, ma[1], .01)
    y = -6.2
    while y < FO - .4:
        caja(rnd.uniform(-.02, .02), y, .075, 1.04, .135, .035, rnd.choice(mx), .008, (0, 0, rnd.uniform(-.025, .025)))
        y += .172
    # fondo: pared de bolsas y el árbol grande
    for f in range(13):
        for k in range(9):
            copia(rnd.choice(sa), (-2.1 + k * .53 + .26 * (f % 2), FO + .3 + rnd.uniform(-.02, .02), .1 + f * .168), rnd.uniform(.97, 1.05), (0, 0, rnd.uniform(-.06, .06)))
    terreno(lambda x, y: 2.32 + .1 * ruido(x, y, 9, 4) - .22 * smooth((FO + .28 - y) / .16), -2.6, 2.6, FO + .1, FO + 3, 60, nv)
    caja(0, FO - .75, .35, 1.0, .8, .7, mx[0], .02)
    arbolito(0, FO - .75, .68, 2.35, nv, 5, 40, 70)
    # arbolitos sobre las bolsas
    for k, (y, h) in enumerate(((-.2, .8), (1.7, .88), (3.7, .84), (6.0, .95), (8.6, .9), (11.6, 1.0), (15.5, 1.05), (20.5, 1.1))):
        for s in (-1, 1):
            arbolito(s * (X + .3), y + (.75 if s > 0 else 0), 2.58, h, nv, k * 2 + (s > 0), 14 if k < 5 else 9, (9, 11, 12, 14, 12, 0, 0, 0)[k])
    # alambrado y árboles pelados
    for s in (-1, 1):
        alambrado([(s * (3.5 + .25 * (k % 2)), .5 + k * 2.3, 2.66) for k in range(9)], nv, 20 + s)
    se = liso("1c1a30", .95)
    for k, (x, y, h) in enumerate(((-7.5, 17, 7.5), (8.4, 19, 8.5), (-13, 28, 9), (4.6, 34, 8), (14, 30, 10), (-4.2, 38, 9))):
        arbol_seco(x, y, 2.6, h, se, k + 3)
    # faroles en los postes
    hi = liso("2c2826", .5, .7)
    for s, y in ((-1, .05), (1, 1.6), (-1, 3.15), (1, 4.7)):
        x = s * (X - .13)
        caño([(x, y, 1.98), (x - s * .2, y, 1.98), (x - s * .2, y, 1.9)], .009, hi)
        farol((x - s * .2, y, 1.45), 1.0, 13)
    # brasero de lata
    bx, by = -1.12, .75
    torno([(.2, .1), (.23, .12), (.26, .52), (.27, .53), (.25, .53), (.22, .16), (0, .16)], liso("4a3a32", .6, .7), (bx, by, 0), n=36)
    br = liso("ff6a20", .8, emite=9)
    for k in range(18):
        a = k * 1.05
        bola(bx + .262 * math.cos(a) * (.93 + .05 * (k // 6)), by + .262 * math.sin(a) * (.93 + .05 * (k // 6)), .2 + .1 * (k // 6), .024, br)
    for k in range(20):
        roca(bx + rnd.uniform(-.17, .17), by + rnd.uniform(-.17, .17), .49, .05, br if k % 3 else liso("241612", .9), k, detalle=2)
    for k in range(7):
        llama(bx + rnd.uniform(-.13, .13), by + rnd.uniform(-.1, .1), .5, rnd.uniform(.26, .5), .06, k + 40)
    for a in (0, 2.09, 4.19):
        cil(bx + .2 * math.cos(a), by + .2 * math.sin(a), .06, .014, .14, hi, n=10)
    punto((bx, by - .2, .85), 30, "ff8a3c", .15)
    # cajones con la guitarra, el acordeón y regalos
    cj = madera("5a3e26", "a87c52", "x", .8, 0)
    cajon((1.32, -.72, .04), .78, .56, .5, (0, 0, .12), cj)
    cajon((-1.28, -1.05, .04), .66, .5, .4, (0, 0, -.15), cj)
    guitarra((1.17, -1.42, .5), "acustica", "a0602a", 1.4, (math.radians(-12), 0, math.radians(-16)))
    acordeon((-1.24, -1.08, .3), .98, (0, 0, .28))
    ro, ve, cr = tela("b02430", None, 60), tela("2a6a48", None, 60), tela("f0e4cc", None, 60)
    for x, y, z, a, h, m1, m2, g in ((1.42, -.62, .4, .3, .19, ro, cr, .3), (1.38, -.64, .59, .2, .13, ve, ro, -.2), (.86, -.5, .06, .22, .18, cr, ro, .5)):
        caja(x, y, z + h / 2, a, a * .8, h, m1, .008, (0, 0, g))
        caja(x, y, z + h / 2, a * 1.02, .03, h * 1.03, m2, .002, (0, 0, g))
        caja(x, y, z + h / 2, .03, a * .82, h * 1.03, m2, .002, (0, 0, g))
        for d in (-1, 1):
            aro(x + d * .028 * math.cos(g), y + d * .028 * math.sin(g), z + h + .02, .026, .008, m2, (math.pi / 2, .6 * d, g))
    copos(300, 148)
    sol((48, 0, 38), .95, "a8bcff", .05)
    area((0, -5.5, 4.6), (0, .3, .9), 165, 3.4, "d8d4ec", None, False)
    niebla(.006, "c8d0ff", ((0, 8, 3.4), (18, 30, 7.4)))
    camara(-5.6, 1.45, 1.92, 71)


def tregua():
    """tierra de nadie nevada al amanecer, la mañana de Navidad: huellas, pelota y arbolitos con velas"""
    rnd = random.Random(149)
    cielo_degrade([(0, "ffe0a0"), (.07, "ffb878"), (.2, "f0929c"), (.44, "9a88cc"), (1, "34509e")], .9)
    nv = nieve_mat("f2f4ff", .2)

    def alt(x, y):
        h = .16 * ruido(x * .35, y * .35, 4, 4) * min(1, .15 + abs(x) / 2) + .02 * math.sin(y * 5 + 2.4 * ruido(x * .8, y * .4, 3, 3) * 4) * min(1, .4 + abs(x) / 2) + .55 * smooth((y - 14) / 26) * (.6 + .5 * math.sin(x * .16))
        for px, py, r in ((3.7, 6.6, 1.25), (-4.4, 9.5, 1.6)):
            q = math.hypot(x - px, (y - py)) / r
            h += -.42 * max(0, 1 - q * q) ** .8 + .13 * math.exp(-((q - 1.12) / .2) ** 2)
        return h
    terreno(alt, -34, 34, -6.5, 60, 300, nv)
    terreno(lambda x, y: 6 * max(0, .25 + .7 * ruido(x * .03, y * .03, 5, 4)) - .4, -90, 90, 66, 120, 110, liso("8a8cc0", 1))
    hie = liso("b8d4e8", .04, barniz=1)
    cil(3.7, 6.6, -.24, .95, .02, hie, n=50)
    cil(-4.4, 9.5, -.22, 1.2, .02, hie, n=50)
    bola(2.6, 112, 5.6, 4.4, liso("ffe6a0", .8, emite=14))
    # caserío e iglesia a lo lejos
    pi, te = revoque("8a7c86", "a898a0", 3, .3), nv
    lu = liso("ffc468", .5, emite=3)
    for k, (x, y, a, h) in enumerate(((-9.5, 46, 3.2, 1.9), (-5.6, 48, 2.6, 1.7), (-14, 50, 3.4, 2.1), (10.6, 50, 3.0, 1.9), (15.5, 48, 3.4, 2.2), (6.8, 54, 2.6, 1.7))):
        z = alt(x, y)
        caja(x, y, z + h / 2, a, 2.2, h, pi, .02)
        for s in (-1, 1):
            caja(x, y + s * .62, z + h + .5, a * 1.08, 1.62, .1, te, .04, (s * -.72, 0, 0))
        me = bpy.data.meshes.new("hz")
        me.from_pydata([(-a / 2, -1.1, h), (-a / 2, 1.1, h), (-a / 2, 0, h + .98), (a / 2, -1.1, h), (a / 2, 1.1, h), (a / 2, 0, h + .98)], [], [(0, 1, 2), (3, 5, 4)])
        pone(objeto("hz", me, (x, y, z), (0, 0, 0)), pi)
        for d in (-.28, .28):
            caja(x + d * a, y - 1.12, z + h * .55, .34, .05, .44, lu, .01)
    ix, iy = -1.6, 50
    z = alt(ix, iy)
    caja(ix, iy, z + 1.7, 2.6, 3.4, 3.4, pi, .03)
    caja(ix, iy - 2.0, z + 2.9, 1.5, 1.5, 5.8, pi, .03)
    torno([(1.12, 0), (.98, .15), (.02, 3.6)], liso("5a6088", .7), (ix, iy - 2.0, z + 5.8), n=4)
    for s in (-.0,):
        caja(ix, iy - 2.78, z + 4.4, .42, .06, .9, lu, .02)
    caño([(ix, iy - 2, z + 9.3), (ix, iy - 2, z + 10.1)], .04, liso("4a4a5a", .5))
    caño([(ix - .25, iy - 2, z + 9.8), (ix + .25, iy - 2, z + 9.8)], .04, liso("4a4a5a", .5))
    se = liso("4a3e5a", .95)
    for k, (x, y, h) in enumerate(((-5.4, 13, 6.0), (6.6, 15, 6.8), (-11, 24, 8), (12, 27, 9), (4.4, 34, 7), (-7.4, 36, 7.4), (18, 38, 9), (-19, 38, 9))):
        arbol_seco(x, y, alt(x, y) - .1, h, se, k + 13)
    # alambrado abierto en el medio
    for s in (-1, 1):
        alambrado([(s * (2.15 + k * 1.35), 2.6 + k * .55, alt(s * (2.15 + k * 1.35), 2.6 + k * .55)) for k in range(6)], nv, 50 + s)
        alambrado([(s * (2.9 + k * 2.0), 10.5 + k * .4, alt(s * (2.9 + k * 2.0), 10.5 + k * .4)) for k in range(6)], nv, 60 + s, 2)
    # arbolitos con velas de los dos lados
    for k, (x, y, h) in enumerate(((1.62, 2.3, 1.15), (2.1, 5.2, 1.3), (2.7, 9.0, 1.5), (3.5, 14, 1.75), (4.6, 20, 2.0), (6.2, 28, 2.3))):
        for s in (-1, 1):
            yy = y + (.55 if s < 0 else 0)
            arbolito(s * x, yy, alt(s * x, yy) - .03, h, nv, 30 + k * 2 + (s > 0), 18 if k < 3 else 10, (9, 9, 7, 0, 0, 0)[k])
    # huellas que se encuentran en el medio
    hu = liso("9aa8d8", .8)
    for s in (-1, 1):
        for k in range(15):
            u = k / 14
            x, y = s * (2.1 - 1.72 * u ** .8), 3.6 - 3.3 * u
            d = (-1) ** k * .1
            huella(x + d * .55, y + d * .8, alt(x, y) + .006, hu, s * .55)
    # pelota de cuero
    cu, co = revoque("6a3a1c", "8e5430", 14, .25, .6), liso("2c160a", .8)
    px, py, r = .3, .95, .16
    pz = [bola(0, 0, 0, r, cu)]
    for q in range(6):
        pz.append(aro(0, 0, 0, r * 1.002, .0035, co, (math.pi / 2, 0, q * math.pi / 6)))
    for q in (-.35, .35):
        pz.append(aro(0, 0, r * q, r * math.sqrt(1 - q * q) * 1.002, .0035, co))
    for q in range(6):
        pz.append(caja((q - 2.5) * .016, -r * .995, .0, .004, .012, .03, liso("e8dcc0", .7), .001))
    grupo(pz, (px, py, alt(px, py) + r * .94), 1, (.5, .4, .3))
    # cajones, guitarra, farol y acordeón
    cj = madera("5a3e26", "a87c52", "x", .8, 0)
    cajon((1.36, -.75, alt(1.36, -.75) - .02), .78, .56, .5, (0, 0, .12), cj)
    cajon((-1.3, -.95, alt(-1.3, -.95) - .02), .7, .52, .42, (0, 0, -.12), cj)
    guitarra((1.2, -1.45, .46 + alt(1.2, -1.4)), "acustica", "a0602a", 1.4, (math.radians(-12), 0, math.radians(-16)))
    acordeon((-1.26, -.98, .26 + alt(-1.26, -.98)), .98, (0, 0, .26))
    farol((.72, -.62, alt(.72, -.62) - .01), 1.15, 9)
    # pastitos secos que asoman y ondas del viento
    ps = [mata(16, .1, .3, liso(c, .9), k, .006, .4) for k, c in enumerate(("8a7a5a", "a8946a"))]
    for k in range(70):
        x, y = rnd.choice((-1, 1)) * rnd.uniform(.9, 4.5), rnd.uniform(-3.4, 11)
        copia(ps[k % 2], (x, y, alt(x, y) - .03), rnd.uniform(.5, 1.0), (0, 0, k))
    for s, x0 in ((-1, -.45), (1, .5)):
        for k in range(9):
            x, y = x0 + s * .02 * k, -4.0 + k * .43
            d = (-1) ** k * .1
            huella(x + d, y, alt(x + d, y) + .006, hu, -s * .06)
    copos(110, 149, 9, "ffffff", .5)
    sol((-82.5, 0, 2), 5.5, "ffbe80", .02)
    area((0, -5.5, 4.6), (0, .3, .9), 150, 3.4, "f4dce8", None, False)
    niebla(.004, "ffd8c0", ((0, 26, 3), (70, 60, 8)))
    camara(-5.6, 1.45, 1.8, 71)


def huella(x, y, z, mat, ang=0):
    """pisada de bota: suela y taco"""
    c, s = math.cos(ang), math.sin(ang)
    for d, r, e in ((.045, .062, (.72, 1.25, .1)), (-.075, .045, (.8, .85, .12))):
        bola(x - s * d, y + c * d, z, r, mat, e).rotation_euler = (0, 0, ang)


def lira(loc, esc=1, rot=(0, 0, 0)):
    """kinnor: lira de madera con brazos curvos, travesaño y cuerdas"""
    ma, ma2, cu, oro = madera("5a3016", "b4763c", "z", .35, .5), madera("46240f", "8e5a2e", "x", .35, .5), liso("fff4d8", .35), liso("e0b048", .25, .9)
    o = [silueta([(-.23, .0), (-.28, .17), (-.2, .35), (0, .385), (.2, .35), (.28, .17), (.23, .0), (0, -.045)], .1, ma, .022)]
    for s in (-1, 1):
        o.append(tubo([(s * .19, 0, .28), (s * .29, 0, .46), (s * .335, 0, .68), (s * .27, 0, .98 + .05 * s)], [.05, .038, .031, .027], ma2, n=20))
        o.append(bola(s * .27, 0, .99 + .05 * s, .032, oro))
    o.append(cil(0, 0, .9, .022, .74, ma2, (0, math.pi / 2 - .04, 0), .006, n=20))
    o += [caja(0, -.066, .09, .3, .03, .03, ma2, .006), aro(0, -.064, .21, .062, .006, oro, (math.pi / 2, 0, 0)), cil(0, -.062, .21, .056, .008, liso("20120a", .6), (math.pi / 2, 0, 0))]
    for k in range(10):
        q = (k - 4.5) / 4.5
        o.append(caño([(q * .12, -.083, .09), (q * .225, -.024, .9 + .008 * q)], .0026, cu))
        o.append(cil(q * .225, 0, .9 + .0085 * q, .029, .012, oro if k % 3 == 0 else cu, (0, math.pi / 2, 0), 0, n=14))
    return grupo(o, loc, esc, rot)


def hebra(largo, mats, sem=0, paso=.034):
    """rama de sauce que cuelga, con hojas finitas; para copiar"""
    rnd = random.Random(sem)
    v, f, mi = [], [], []

    def eje(u):
        return Vector((.3 * smooth(u * 2.2) + .05 * math.sin(u * 5 + sem), .04 * math.sin(u * 4 + sem * 2), -largo * (u - .12 * math.exp(-u * 9) + .12)))
    m = 26
    for q in range(m):
        a, b = eje(q / m), eje((q + 1) / m)
        g = .009 * (1 - .75 * q / m)
        i = len(v)
        v += [tuple(a + Vector((-g, 0, 0))), tuple(a + Vector((g, 0, 0))), tuple(b + Vector((g, 0, 0))), tuple(b + Vector((-g, 0, 0)))]
        f.append((i, i + 1, i + 2, i + 3))
        mi.append(len(mats) - 1)
    n = int(largo / paso)
    for k in range(n):
        u = (k + rnd.random()) / n
        p, a = eje(u), rnd.uniform(0, 6.28)
        L, w = rnd.uniform(.1, .17), rnd.uniform(.012, .018)
        d = Vector((math.cos(a) * .55, math.sin(a) * .55, -1)).normalized()
        s = Vector((-math.sin(a), math.cos(a), 0)) * w
        i = len(v)
        v += [tuple(p), tuple(p + d * L * .4 + s), tuple(p + d * L), tuple(p + d * L * .4 - s)]
        f.append((i, i + 1, i + 2, i + 3))
        mi.append(rnd.randrange(len(mats) - 1))
    me = bpy.data.meshes.new("heb")
    me.from_pydata(v, [], f)
    for q in mats:
        me.materials.append(q)
    for q, k in zip(me.polygons, mi):
        q.material_index = k
    return objeto("heb", me, (0, -90, 0), (0, 0, 0))


def sauce(x, y, h=5.4, sem=0, radio=2.1, n=210, z=0, verdes=("5e943c", "7eb048", "a0c85a", "c4dc6c")):
    """sauce llorón"""
    rnd = random.Random(sem)
    co = revoque("40301f", "7a6044", 6, 1)
    ld = -math.copysign(1, x)
    tr = [(x, y, z - .15), (x + .06 * ld, y, z + .45), (x - .05 * ld, y, z + 1.2), (x + .14 * ld, y, z + 2.1), (x + .3 * ld, y, z + h * .6)]
    tubo(tr, [.62, .34, .28, .25, .19], co, 7, .22, 48)
    for k in range(6):
        a = k * 1.05 + .3
        tubo([(x + .2 * math.cos(a), y + .2 * math.sin(a), z + .32), (x + .55 * math.cos(a), y + .55 * math.sin(a), z + .1), (x + .95 * math.cos(a), y + .95 * math.sin(a), z - .1)], [.15, .11, .04], co, n=16)
    cab = Vector(tr[-1])
    for k in range(15):
        a, r = k * 2.4, radio * rnd.uniform(.4, .95)
        c, s = math.cos(a), math.sin(a)
        p = cab + Vector((r * c, r * .85 * s, h * .36 * (1.12 - .55 * r / radio)))
        tubo([tuple(cab), tuple(cab + Vector((r * .42 * c, r * .36 * s, h * .27))), tuple(p)], [.12, .07, .022], co, n=10)
    ma = [liso(q, .55, barniz=.1) for q in verdes] + [liso("6a5a34", .8)]
    he = [hebra(L, ma, k + sem * 7) for k, L in enumerate((1.5, 1.9, 2.3, 2.7))]
    for k in range(n):
        a, r = rnd.uniform(0, 6.28), radio * 1.08 * math.sqrt(rnd.random())
        zz = cab.z + h * .36 * (1.16 - .62 * (r / radio) ** 2) + rnd.uniform(-.1, .1)
        copia(he[k % 4], (cab.x + r * math.cos(a), cab.y + r * .85 * math.sin(a), zz), (1, 1, rnd.uniform(.75, 1.25)), (rnd.uniform(-.07, .07), rnd.uniform(-.07, .07), a + rnd.uniform(-.5, .5)))


def junco(n, sem, alto=1.3):
    """mata de juncos con sus espigas marrones, para copiar"""
    rnd = random.Random(sem)
    ve, ma = liso("6a8a3c", .7), liso("5a3418", .9)
    o = []
    for k in range(n):
        x, y, h = rnd.uniform(-.24, .24), rnd.uniform(-.18, .18), alto * rnd.uniform(.65, 1.05)
        dx = rnd.uniform(-.16, .16)
        o.append(caño([(x, y, 0), (x + dx * .3, y, h * .5), (x + dx, y, h)], .008, ve))
        if k % 2 == 0:
            o.append(cil(x + dx * 1.0, y, h - .02, .022, .17, ma, (0, dx * .7, 0), .01, n=12))
    return une(o)


def babilonia():
    """a orillas de los ríos de Babilonia: sauces con arpas colgadas y el zigurat al atardecer (Salmo 137)"""
    rnd = random.Random(150)
    cielo_degrade([(0, "ffe2a0"), (.1, "ffbc70"), (.27, "f58e74"), (.52, "a86ca4"), (1, "343680")], 1.25)
    bola(-6.2, 112, 11.0, 4.6, liso("ffe8a0", .8, emite=9))
    pas = por_altura([(0, "5a6a2a"), (.5, "8a9a40"), (1, "b8b45a")], -.5, .4, .9, .6)
    alt = lambda x, y: .12 * ruido(x * .4, y * .4, 3, 4) * smooth((abs(x) - .5) / 1.2) + .3 * smooth((abs(x) - 2.2) / 3) - 1.1 * smooth((y - 3.7 - .5 * math.sin(x * .8)) / 1.6)
    terreno(alt, -16, 16, -6.5, 8, 240, pas)
    agua(-90, 90, 4, 60, -.3, "2c5a74", .16, 1.5, .05)
    # orilla de enfrente, muralla azul y zigurat
    ar = revoque("a87c50", "d0a470", .6, .4)
    terreno(lambda x, y: -.6 + 1.5 * smooth((y - 34 - 1.5 * math.sin(x * .2)) / 5) + .3 * ruido(x * .2, y * .2, 3, 3), -70, 70, 32, 100, 160, ar)
    lad, lad2 = revoque("b8804c", "d8a468", 1.2, .3), revoque("c89058", "e4b47c", 1.2, .3)
    az, oro, lu = liso("2456a8", .3, barniz=.4), liso("f0b840", .3, .8), liso("ffc860", .5, emite=4)
    for k in range(15):
        x = -36 + k * 5.2
        if abs(x - 4) < 3:
            continue
        caja(x, 46, 2.2, 5.3, .8, 3.6, lad, .02)
        caja(x, 45.55, 3.6, 5.3, .1, .35, az, .01)
        caja(x + 2.6, 45.6, 2.8, 1.5, 1.5, 5.2, lad2, .03)
        caja(x + 2.6, 44.8, 4.7, 1.55, .1, .5, az, .01)
        for d in (-.5, 0, .5):
            caja(x + 2.6 + d, 45.1, 5.6, .3, .5, .5, lad2, .02)
        caja(x + 2.6, 44.78, 3.2, .3, .1, .7, lu, .01)
    zx, zy = 5.2, 72
    z = .8
    for k, (a, h) in enumerate(((21, 5.4), (17, 3.6), (13.4, 3.2), (10.2, 2.9), (7.2, 2.7), (4.6, 3.4))):
        m = az if k == 5 else (lad if k % 2 else lad2)
        caja(zx, zy, z + h / 2, a, a, h, m, .06)
        caja(zx, zy, z + h, a + .35, a + .35, .28, oro if k > 3 else lad2, .04)
        n = int(a / 1.5)
        for q in range(n):
            x = zx - a / 2 + (q + .5) * a / n
            caja(x, zy - a / 2 - .05, z + h * .5, .5, .25, h * .82, lad2 if k % 2 else lad, .02)
            if k < 5 and q % 2 == 0:
                caja(x + a / n / 2, zy - a / 2 - .04, z + h * .45, .34, .14, h * .34, lu, .01)
        z += h
    caja(zx, zy - 2.4, z - 1.9, 1.2, .2, 2.2, lu, .02)
    for q in range(30):
        caja(zx, zy - 10.6 - 7 + q * .4, .9 + q * .31, 2.6, .5, .32, lad2, .02)
    for s in (-1, 1):
        for q in range(26):
            caja(zx + s * (1.2 + (25 - q) * .34), zy - 10.8, .9 + q * .21, .4, .7, .3, lad2, .02)
    ver = ("1e4a28", "2f6a34", "4a8a40")
    for k, (x, y, h) in enumerate(((-13, 38, 7), (-9.5, 41, 8), (-5.8, 39, 6.6), (12.5, 40, 7.6), (16, 38.5, 7), (-19, 42, 9), (20.5, 43, 9))):
        palmera(x, y, h, .8 * (-1) ** k, 60 + k, .6, ver)
    # barquita de papiro
    bq = [(-1.5 + 3 * u, 14.5, -.22 + .95 * abs(2 * u - 1) ** 3.2) for u in [q / 20 for q in range(21)]]
    tubo([(x - 3.4, y, z_) for x, y, z_ in bq], [.05 + .24 * math.sin(math.pi * q / 20) for q in range(21)], madera("8a6a34", "d0ac64", "x", .9, 0), 9, .1, 30)
    farol((-3.4, 14.4, .1), 1.6, 8)
    # sauces y arpas colgadas
    sauce(-2.75, 1.5, 5.6, 1, 2.05, 330, .15)
    sauce(3.0, 2.3, 6.0, 2, 2.15, 330, .15)
    so = liso("e4d0a0", .9)
    for f_, x, y, z_, e, r in ((arpa, -1.62, .1, 1.02, .82, (0, .05, .25)), (lira, -.98, 1.9, 1.72, .84, (0, -.06, .2)), (lira, 1.55, -.1, 1.28, .92, (0, .07, -.25)), (arpa, 1.42, 2.5, 1.5, .86, (0, -.05, -.3))):
        f_((x, y, z_), e, r)
        al = 1.4 if f_ is arpa else .94
        for d in (-.2, .2):
            caño([(x + d * e, y, z_ + al * e * (.97 if d < 0 else .9)), (x + d * .15, y, z_ + al * e + .9), (x + d * .1, y, z_ + al * e + 2.0)], .008, so)
    # orilla: juncos, pasto y piedras
    ju = [junco(11, k) for k in range(3)]
    for k in range(34):
        s = rnd.choice((-1, 1))
        x, y = s * rnd.uniform(1.3, 6), rnd.uniform(3.4, 5.0)
        copia(ju[k % 3], (x, y, alt(x, y) - .05), rnd.uniform(.75, 1.2), (0, 0, k))
    vs = [mata(46, .15, .36, liso(c, .75), k, .006, .5) for k, c in enumerate(("7ea03a", "9cb84a", "6a9436", "bcc05c"))]
    for k in range(900):
        y = rnd.uniform(-4.6, 4.2)
        an = 1.2 + (y + 5.6) * .45
        x = rnd.uniform(-an, an)
        if abs(x) < .75 - .06 * y and y < 3 and rnd.random() < .93:
            continue
        copia(vs[k % 4], (x, y, alt(x, y) - .03), rnd.uniform(.45, 1.05), (0, 0, k))
    ce = [mata(60, .2, .13, liso(c, .8), k + 9, .005, .7) for k, c in enumerate(("7ea03a", "94b046", "b0b856"))]
    for k in range(1100):
        y = rnd.uniform(-5, 3.6)
        x = rnd.uniform(-1, 1) * (1.0 + (y + 5.6) * .3)
        copia(ce[k % 3], (x, y, alt(x, y) - .02), rnd.uniform(.6, 1.2), (0, 0, k))
    fl = [liso(c, .6) for c in ("f8e8f0", "f0b0c8", "fff0a8")]
    for k in range(120):
        x, y = rnd.choice((-1, 1)) * rnd.uniform(.8, 3.4), rnd.uniform(-3.6, 3.4)
        z_ = alt(x, y) + rnd.uniform(.12, .26)
        for q in range(5):
            bola(x + .016 * math.cos(q * 1.257), y - .004, z_ + .016 * math.sin(q * 1.257), .013, fl[k % 3], (1, .5, 1))
        bola(x, y - .012, z_, .009, liso("f0b030", .6))
    pi = [revoque(a, c, 5, .6) for a, c in (("8a7058", "b09478"), ("7a6450", "a08870"))]
    for k, (x, y, r) in enumerate(((-1.55, -.75, .24), (-1.15, -.5, .13), (1.75, -.95, .3), (1.35, 3.6, .3), (-1.3, 3.5, .34), (.5, 3.9, .2))):
        roca(x, y, alt(x, y) + r * .35, r, pi[k % 2], k, (1.15, 1, .75), 4)
    guitarra((1.3, -1.5, .55), "acustica", "a0602a", 1.4, (math.radians(-13), 0, math.radians(-17)))
    # atado de viaje, manta y lámpara
    caja(-1.3, -1.3, .1, .62, .42, .16, tela("8a3a2a", "a85038", 90), .06, (0, 0, .2))
    caja(-1.3, -1.3, .2, .3, .44, .05, tela("e0b060", None, 90), .02, (0, 0, .2))
    bola(-1.62, -1.05, .2, .2, tela("c8a878", "e0c498", 60), (1, .9, .95))
    farol((-.95, -1.55, .03), 1.0, 9)
    sol((-80, 0, 20), 4.2, "ffb468", .03)
    area((0, -5.6, 4.6), (0, .4, 1.2), 520, 3.6, "ffdcc4", None, False)
    niebla(.0028, "ffc89a", ((0, 34, 6), (110, 74, 16)))
    camara(-5.6, 1.45, 1.85, 71)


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


def mosaico(c1, c2, c3, lado=.2):
    """azulejo andaluz: estrella y rombo por color de vértice en una placa (devuelve función que arma paños)"""
    ms = [liso(c, .12, barniz=.8) for c in (c1, c2, c3)]
    n = 16
    v = [(-lado / 2 + lado * i / n, 0, -lado / 2 + lado * j / n) for j in range(n + 1) for i in range(n + 1)]
    f, idx = [], []
    for j in range(n):
        for i in range(n):
            u, w = abs((i + .5) / n * 2 - 1), abs((j + .5) / n * 2 - 1)
            f.append((j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i))
            r, a = math.hypot(u, w), math.atan2(w, u)
            est = .62 + .2 * math.cos(8 * a)
            idx.append(1 if r < est * .42 else 0 if r < est else 2 if u + w > 1.5 else 1 if u + w > 1.28 else 0 if max(u, w) > .93 else 1 if r < est + .13 else 2 if (u + w) < 1.12 and min(u, w) < .2 else 1)
    me = bpy.data.meshes.new("mos")
    me.from_pydata(v, [], f)
    for m in ms:
        me.materials.append(m)
    for p, k in zip(me.polygons, idx):
        p.material_index = k
    o = bpy.data.objects.new("mos", me)
    C.collection.objects.link(o)
    o.location = (0, -95, 0)
    s = o.modifiers.new("s", "SOLIDIFY")
    s.thickness = -.012
    return o


def patio_andaluz():
    """patio cordobés: arcos sobre columnas, fuente, azulejos, naranjos y macetas azules con geranios"""
    rnd = random.Random(156)
    cielo_degrade([(0, "fff0d4"), (.12, "d4ecfc"), (.4, "58a8ee"), (1, "1a5cc0")], 1.0)
    cal = [revoque(a, b, 1.5, .2) for a, b in (("ece0cc", "fdf6ea"), ("e6d8c0", "f8eedc"))]
    ba = [revoque(a, b, 5, .35) for a, b in (("a8522e", "d07c52"), ("98482a", "c06a42"), ("b8623a", "dc8c60"))]
    hie, mad = liso("1a1a1e", .45, .7), madera("3a1c0c", "80482a", "z", .55, .2)
    pie = [revoque(a, b, 5, .3) for a, b in (("d8c8a8", "f0e4cc"), ("ccb894", "e6d6b8"))]
    AN, FO, ZA = 2.42, 4.5, 2.05
    ARC = [(-1.72, .6), (0, .84), (1.72, .6)]

    def hueco(x, z):
        if z < ZA:
            return abs(x) < AN - .14
        return any(math.hypot(x - c, (z - ZA) * .92) < r for c, r in ARC)
    paño_calado(-AN - .1, AN + .1, 0, 3.5, FO, cal[0], hueco, 200, .36)
    for c, r in ARC:
        n = 15 if r > .7 else 11
        for q in range(n):
            a = math.pi * (q + .5) / n
            caja(c + (r + .1) * math.cos(a), FO - .02, ZA + (r + .1) / .92 * math.sin(a), .22, .1, (r + .2) * math.pi / n * .95, ba[q % 3] if q % 2 else pie[0], .014, (0, -a, 0))
    mar = revoque("cfc6b8", "f4eee4", 2.5, .1, .35)
    for x in (-1.0, 1.0):
        torno([(.19, 0), (.19, .09), (.15, .12), (.16, .17), (.12, .22), (.108, .4), (.1, 1.62), (.125, 1.65), (.11, 1.68), (.13, 1.74), (.2, 1.86)], mar, (x, FO + .16, 0), n=40)
        caja(x, FO + .16, 1.95, .44, .42, .2, mar, .02)
        for q in range(8):
            a = q * math.pi / 4
            o = bola(x + .15 * math.cos(a), FO + .16 + .15 * math.sin(a), 1.8, .05, mar, (.6, 1, 1.5))
            o.rotation_euler = (0, .5, a)
    # azulejos de zócalo
    mz = mosaico("1c4a9c", "f4f0e4", "e8a828")
    cen = [liso(c, .12, barniz=.8) for c in ("1c4a9c", "f0c040")]

    def zocalo(eje, fijo, a0, a1, s=1, h=5):
        n = int((a1 - a0) / .202)
        for i in range(n):
            for j in range(h):
                p = a0 + .101 + i * .202
                copia(mz, (p, fijo, .19 + j * .202) if eje == "x" else (fijo, p, .19 + j * .202), 1, (0, 0, 0 if eje == "x" else s * math.pi / 2))
        for z, k, g in ((.05, 0, .09), (.12 + h * .202, 0, .06), (.18 + h * .202, 1, .035)):
            c = (a0 + a1) / 2
            caja(*((c, fijo, z, a1 - a0, .05, g) if eje == "x" else (fijo, c, z, .05, a1 - a0, g)), cen[k], .008)
    for s in (-1, 1):
        caja(s * (AN + .2), 1.6, 3.2, .4, 6.6, 6.4, cal[1], 0)
        zocalo("y", s * (AN - .01), -1.6, FO, -s)
    # galería de atrás con puerta, farol y vigas
    G = FO + 2.4
    caja(0, G + .1, 1.8, 5.4, .2, 3.8, cal[0], 0)
    zocalo("x", G - .02, -2.4, -.72)
    zocalo("x", G - .02, .72, 2.4)
    caja(0, G - .03, 1.05, 1.16, .1, 2.1, mad, .015)
    cil(0, G - .03, 2.1, .58, .1, mad, (math.pi / 2, 0, 0), n=40)
    for x in (-.3, .3):
        for z in (.45, 1.05, 1.65):
            caja(x, G - .1, z, .42, .05, .46, madera("2a1408", "6a3a20", "z", .5, .3), .02)
            for d in (-.16, .16):
                for e in (-.18, .18):
                    bola(x + d, G - .13, z + e, .018, liso("c89a4a", .3, 1))
    for q in range(13):
        a = math.pi * q / 12
        caja(.68 * math.cos(a), G - .06, 2.1 + .68 * math.sin(a), .16, .12, .17, ba[q % 3], .015, (0, -a, 0))
    for k in range(9):
        caja(-2.3 + k * .575, FO + 1.3, 3.22, .12, 2.6, .16, mad, .015)
    caja(0, FO + 1.3, 3.4, 5.2, 2.6, .1, cal[1], 0)
    farol((0, FO + 1.0, 2.62), 1.25, 34, "ffbe6a")
    caño([(0, FO + 1.0, 3.18), (0, FO + 1.0, 3.3)], .01, hie)
    # planta alta: cornisa, ventanas con rejas, postigos y tejas
    caja(0, FO - .05, 3.5, 2 * AN + .2, .5, .13, pie[0], .03)
    caja(0, FO + .13, 5.0, 2 * AN + .2, .3, 2.9, cal[1], 0)
    ver = liso("2a6a52", .4, barniz=.3)
    vis = liso("20304a", .08, barniz=1)
    for c in (-1.62, 0, 1.62):
        caja(c, FO - .04, 4.62, .74, .08, 1.5, vis, .01)
        caja(c, FO - .07, 4.62, .05, .06, 1.5, pie[0], .004)
        for z in (4.3, 4.85):
            caja(c, FO - .07, z, .74, .06, .04, pie[0], .004)
        caja(c, FO - .06, 5.44, .98, .16, .12, ba[0], .02)
        for s in (-1, 1):
            p = [caja(0, 0, 0, .38, .04, 1.5, ver, .008)] + [caja(0, -.025, -.62 + .1 * q, .3, .02, .06, ver, .004, (.5, 0, 0)) for q in range(13)]
            grupo(p, (c + s * .58, FO - .1, 4.62), 1, (0, 0, s * .35))
        # balcón
        caja(c, FO - .3, 3.84, 1.16, .5, .06, pie[1], .015)
        for z in (3.9, 4.42):
            caño([(c - .55, FO - .06, z), (c - .55, FO - .52, z), (c + .55, FO - .52, z), (c + .55, FO - .06, z)], .014, hie)
        for q in range(15):
            x = c - .55 + q * 1.1 / 14
            cil(x, FO - .52, 4.16, .008, .52, hie, n=8, bisel=0)
            if q % 2:
                aro(x, FO - .52, 4.16, .038, .006, hie, (math.pi / 2, 0, 0))
    te = [revoque(a, b, 6, .5) for a, b in (("a04828", "d07848"), ("8a3c22", "b85e38"), ("b8643c", "e09060"))]
    for f_ in range(2):
        for k in range(24):
            for q in range(3):
                o = cil(-AN - .1 + k * .212, FO - .3 + q * .3 + f_ * .02, 6.42 + q * .13, .1, .36, te[(k * 5 + q * 3 + f_) % 3], (math.pi / 2 - .4, 0, 0), .01, .085, 18)
        break
    caja(0, FO + .1, 6.34, 2 * AN + .3, .8, .1, mad, .01)
    for s in (-1, 1):
        for k in range(17):
            cil(s * (AN - .1), -1.0 + k * .34, 6.42, .1, .4, te[(k * 7) % 3], (0, math.pi / 2 - s * .4, 0), .01, .085, 18)
    # piso: barro con olambrillas y canto rodado
    for j in range(24):
        for i in range(-7, 8):
            x, y = i * .43 + (.215 if j % 2 else 0), -5.5 + j * .43
            if math.hypot(x, y - 2.0) < 1.12:
                continue
            caja(x, y, -.05 + rnd.uniform(-.003, .003), .418, .418, .1, rnd.choice(ba), .012)
            if (i + j) % 3 == 0:
                caja(x + .215, y + .215, .002, .12, .12, .012, cen[0] if j % 2 else liso("f4f0e4", .2, barniz=.7), .003, (0, 0, math.pi / 4))
    caja(0, 0, -.13, 8, 16, .1, revoque("7a5a40", "9a7858", 6, .4), 0)
    # fuente octogonal
    FX, FY = 0, 2.0
    pi2 = revoque("d8ccb8", "f6eee0", 4, .2, .5)
    for q in range(8):
        a = (q + .5) * math.pi / 4
        n_ = Vector((math.cos(a), math.sin(a), 0))
        L = .72
        c = Vector((FX, FY, 0)) + n_ * .88
        caja(c.x, c.y, .22, .16, L, .44, pi2, .02, (0, 0, a))
        caja(c.x + n_.x * .02, c.y + n_.y * .02, .47, .24, L + .1, .07, pi2, .02, (0, 0, a))
        t = Vector((-n_.y, n_.x, 0))
        for k in range(-1, 2):
            p = c + n_ * .09 + t * k * .206
            copia(mz, (p.x, p.y, .21), 1.0, (0, 0, a + math.pi / 2))
    ag = liso("3aa0b8", .03, barniz=1)
    cil(FX, FY, .36, .84, .02, ag, n=48, bisel=0)
    torno([(.14, .3), (.1, .4), (.07, .55), (.09, .75), (.12, .82), (.4, .92), (.48, 1.0), (.47, 1.02), (.38, .97), (.1, .93), (.06, .95), (.06, 1.18), (.1, 1.24), (.2, 1.3), (.21, 1.33), (.05, 1.31), (0, 1.36)], pi2, (FX, FY, 0), n=48)
    cil(FX, FY, .985, .4, .01, ag, n=40, bisel=0)
    ch = liso("dff6ff", .05, barniz=1, emite=.12)
    for q in range(12):
        a = q * math.pi / 6
        caño([(FX + (.08 + .3 * u) * math.cos(a), FY + (.08 + .3 * u) * math.sin(a), 1.36 + 1.0 * u - 1.4 * u * u) for u in [k / 12 for k in range(13)]], .006, ch)
        caño([(FX + (.46 + .22 * u) * math.cos(a + .2), FY + (.46 + .22 * u) * math.sin(a + .2), 1.01 + .1 * u - .74 * u * u) for u in [k / 12 for k in range(13)]], .007, ch)
    for _ in range(110):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(.1, .7)
        bola(FX + r * math.cos(a), FY + r * math.sin(a), rnd.uniform(.4, 1.4), rnd.uniform(.005, .012), ch)
    # macetas azules con geranios
    az = [liso(c, .18, barniz=.9) for c in ("1c4a9c", "2a62bc", "1c4a9c")]
    vh = [liso(c, .55, barniz=.1) for c in ("2f7a34", "4a9a44", "3a8a3a")]
    flo = [[liso(c, .6, emite=.06) for c in p] for p in (("e8283c", "f04a50"), ("f0489a", "f878b8"), ("ffffff", "fff0f4"), ("f0642c", "f88a4a"))]
    ram = [hojas(110, .15, .085, vh, k) for k in range(3)]
    flr = [hojas(46, .16, .052, p, k + 9) for k, p in enumerate(flo)]
    pot = grupo([torno([(.055, 0), (.085, .15), (.1, .155), (.1, .18), (.08, .18), (.075, .16), (0, .16)], az[0], n=26)], (0, -95, 0))
    for o in ram + flr:
        o.location = (0, -95, 0)

    def geranio(x, y, z, k, e=1.0):
        g = grupo([torno([(.055, 0), (.085, .15), (.1, .155), (.1, .18), (.08, .18), (.075, .16), (0, .16)], az[k % 3], n=24)], (x, y, z), e)
        copia(ram[k % 3], (x, y, z + .25 * e), (e, e, .8 * e), (0, 0, k))
        copia(flr[k % 4], (x, y, z + .3 * e), (1.05 * e, 1.05 * e, .85 * e), (0, 0, k * 2))
    k = 0
    for s in (-1, 1):
        for fz, z in enumerate((1.62, 2.3, 2.98, 3.66, 4.34)):
            for y in (.35, 1.05, 1.75, 2.45, 3.15, 3.85):
                y += .35 * (fz % 2) + rnd.uniform(-.06, .06)
                if y > FO - .3 or (1.4 < y < 2.8 and 1.9 < z < 3.2 and s > 0):
                    continue
                geranio(s * (AN - .11), y, z + rnd.uniform(-.05, .05), k, rnd.uniform(.95, 1.2))
                aro(s * (AN - .11), y, z + .13, .1, .006, hie)
                k += 1
    for x in (-2.32, -.98, .98, 2.32):
        for z in (2.55, 3.05) if abs(x) < 2 else (2.75,):
            geranio(x, FO - .13, z, k, .95)
            k += 1
    for c in (-1.62, 0, 1.62):
        for d in (-.42, -.14, .14, .42):
            geranio(c + d, FO - .6, 3.98, k, 1.0)
            k += 1
    # reja con flores en la pared derecha
    caja(AN - .02, 2.1, 2.5, .06, .74, 1.1, vis, .01)
    for q in range(6):
        cil(AN - .16, 1.78 + q * .13, 2.5, .009, 1.2, hie, n=8, bisel=0)
    for z in (1.95, 2.5, 3.05):
        caja(AN - .16, 2.1, z, .025, .8, .025, hie, 0)
    # santa rita que cae
    bo = [liso(c, .6, emite=.05) for c in ("e8309a", "f058b4", "c81e80", "f484c8")]
    bu = [hojas(150, .3, .1, bo + vh[:1], q + 40) for q in range(3)]
    for k in range(64):
        u = rnd.random()
        x, z = AN - .1 - 1.5 * u + rnd.uniform(-.1, .1), 5.9 - 1.1 * u ** 1.6 + rnd.uniform(-.25, .25)
        copia(bu[k % 3], (x, FO - .4 - 1.4 * (1 - u) * rnd.random(), z), rnd.uniform(.5, .95), (k, k * 2, k * 3))
    for k in range(26):
        u = rnd.random()
        copia(bu[k % 3], (AN - .3 + rnd.uniform(-.1, .1), 2.2 + 2.2 * rnd.random(), 5.9 - 1.5 * u * u), rnd.uniform(.45, .8), (k, k * 2, k * 3))
    # naranjos en macetones
    na, nv = liso("f08a1c", .5, barniz=.3), [liso(c, .4, barniz=.4) for c in ("1f5a28", "2f7a34", "49983f")]
    ho = [hojas(420, .42, .12, nv, q + 60) for q in range(3)]
    for x, y, h in ((-1.62, 1.35, 2.5), (1.66, 3.3, 2.7)):
        torno([(.24, 0), (.3, .06), (.36, .42), (.4, .46), (.4, .54), (.34, .54), (.3, .46), (0, .46)], ba[2], (x, y, 0), n=40)
        tubo([(x, y, .4), (x + .04, y, 1.0), (x - .02, y, 1.6), (x, y, h - .4)], [.06, .05, .045, .03], madera("4a3424", "8a6a4c", "z", .9, 0), n=14)
        for q in range(9):
            a = q * 2.4
            r = .3 * (q % 3) / 2 + .1
            copia(ho[q % 3], (x + r * math.cos(a), y + r * math.sin(a), h - .3 + .16 * (q % 4)), 1, (q, q * 2, q * 3))
        for q in range(26):
            a, b = rnd.uniform(0, 6.28), rnd.uniform(-.7, 1)
            bola(x + .6 * math.cos(a) * math.sqrt(1 - b * b * .9), y - abs(.6 * math.sin(a)) * math.sqrt(1 - b * b * .9), h - .02 + .46 * b, .062, na)
    # silla de enea con sombrero, castañuelas, abanico y guitarra
    silla((-1.36, -.86, 0), .45, 1.12, liso("2a6a9c", .4, barniz=.4), "d8b868")
    ng = tela("161418", "242028", 120)
    torno([(.24, 0), (.245, .008), (.12, .018), (.115, .13), (.105, .14), (0, .142)], ng, (-1.36, -.86, .56), (.0, .06, 0), 40)
    torno([(.118, .022), (.119, .06), (.116, .06)], tela("8a1c2c", None, 90), (-1.36, -.86, .56), (.0, .06, 0), 40)
    guitarra((1.2, -1.75, .53), "acustica", "a0602a", 1.42, (math.radians(-11), 0, math.radians(-17)))
    geranio(1.72, -.9, 0, 0, 2.1)
    geranio(-1.86, -.3, 0, 1, 2.0)
    geranio(-1.5, .28, 0, 3, 1.7)
    pt = flo[1] + flo[0]
    for q in range(46):
        s = rnd.choice((-1, 1))
        o = bola(s * rnd.uniform(.5, 2.0), rnd.uniform(-2.6, 1.6), .012, .024, pt[q % 4], (1, .7, .15))
        o.rotation_euler = (0, 0, q)
    sol((44, 0, -26), 4.0, "fff0d6", .02)
    area((0, -5.6, 4.6), (0, .8, 1.4), 270, 3.6, "fff2e4", None, False)
    camara(-5.6, 1.45, 1.95, 71)


def monasterio():
    """claustro románico: arcos al jardín, rayos de sol, atril con un libro de canto gregoriano"""
    rnd = random.Random(157)
    cielo_degrade([(0, "fff0d4"), (.15, "e4ecf4"), (.45, "8cc0ee"), (1, "3a7ccc")], 1.0)
    pi = [revoque(a, b, 4, .4) for a, b in (("b8a27e", "dcc8a2"), ("ac9672", "d0ba94"), ("c6b08a", "e8d6b2"), ("a08a68", "c4ae88"))]
    jun, cal = revoque("8a7658", "a69070", 6, .5), revoque("d8c8a8", "f0e4ca", 1.4, .2)
    AN, ES, L, R0 = 2.0, 2.75, 2.7, -7.0
    NB = 7
    YB = [R0 + L * (k + .5) for k in range(NB)]
    FO = R0 + L * NB

    # pared con arcos hacia el jardín (izquierda)
    def hueco(y, z):
        k = int((y - R0) // L)
        if not 0 <= k < NB:
            return False
        d = y - YB[k]
        for c in (-.54, .54):
            if abs(d - c) < .43 and .82 < z and (z < 2.12 or math.hypot(d - c, z - 2.12) < .43):
                return True
        return math.hypot(d, z - 3.0) < .24
    o = paño_calado(R0, FO, 0, 5.0, 0, pi[0], hueco, 700, .34)
    o.location, o.rotation_euler = (-AN, 0, 0), (0, 0, math.pi / 2)
    caja(-AN, (R0 + FO) / 2, .78, .56, FO - R0, .12, pi[2], .025)
    # sillares a la vista en el zócalo
    for k in range(int((FO - R0) / .62)):
        for q in range(2):
            caja(-AN + .19, R0 + .31 + k * .62 + .31 * (q % 2), .19 + q * .36, .06, .605, .345, rnd.choice(pi), .018)
    mar = revoque("c8bca4", "ece2cc", 3, .15, .5)
    for yb in YB:
        for d in (0, -1.08, 1.08):
            y = yb + d
            for dx in (-.1, .1):
                torno([(.1, 0), (.1, .05), (.075, .08), (.08, .11), (.058, .15), (.055, 1.0), (.07, 1.02), (.06, 1.05), (.075, 1.12), (.12, 1.24)], mar, (-AN + dx, y, .84), n=24)
            caja(-AN, y, 2.13, .5, .3, .1, mar, .015)
            for q in range(6):
                bola(-AN + .16 - (q % 2) * .32, y - .08 + .08 * (q // 2), 1.99, .035, mar)
        for c in (-.54, .54):
            for q in range(9):
                a = math.pi * (q + .5) / 9
                caja(-AN + .17, yb + c + .5 * math.cos(a), 2.12 + .5 * math.sin(a), .06, .16, .19, pi[q % 4], .012, (a, 0, 0))
        for q in range(10):
            a = q * math.pi / 5
            caja(-AN + .17, yb + .3 * math.cos(a), 3.0 + .3 * math.sin(a), .06, .13, .17, pi[q % 4], .012, (a, 0, 0))
    # pared de la derecha
    for f_ in range(14):
        for k in range(int((FO - R0) / .72) + 1):
            y, z = R0 + k * .72 + (.36 if f_ % 2 else 0), .17 + f_ * .34
            caja(AN + .2 + rnd.uniform(-.006, .006), y, z, .4, .705, .327, rnd.choice(pi), .018)
    caja(AN + .3, (R0 + FO) / 2, 2.6, .3, FO - R0, 5.2, jun, 0)
    # bóveda de arista con nervios
    nx, ny = 40, NB * 40
    v, f = [], []
    for j in range(ny + 1):
        y = R0 + (FO - R0) * j / ny
        d = (y - R0) % L - L / 2
        hy = math.sqrt(max(0, 1 - (d / (L / 2)) ** 2))
        for i in range(nx + 1):
            x = -AN + 2 * AN * i / nx
            v.append((x, y, ES + 1.62 * max(math.sqrt(max(0, 1 - (x / AN) ** 2)), hy)))
    for j in range(ny):
        for i in range(nx):
            f.append((j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i))
    me = bpy.data.meshes.new("bov")
    me.from_pydata(v, [], f)
    pone(objeto("bov", me, (0, 0, 0), (0, 0, 0)), cal, 0, False)
    for k in range(NB + 1):
        y = R0 + k * L
        for q in range(19):
            a = math.pi * (q + .5) / 19
            caja((AN - .1) * math.cos(a), y, ES + 1.55 * math.sin(a), .22, .3, .34, pi[(q + k) % 4], .02, (0, -math.atan2(1.62 * math.sin(a), AN * math.cos(a)), 0))
        for s in (-1, 1):
            caja(s * (AN - .1), y, ES - .06, .34, .42, .14, mar, .02)
            torno([(.02, -.5), (.06, -.42), (.1, -.25), (.17, -.08), (.18, 0)], mar, (s * (AN - .14), y, ES - .1), n=24)
        if k < NB:
            for s in (-1, 1):
                pts = []
                for q in range(33):
                    x = -AN + 2 * AN * q / 32
                    y2 = y + (L * q / 32 if s > 0 else L * (1 - q / 32))
                    pts.append((x * .985, y2, ES + 1.62 * math.sqrt(max(0, 1 - (x / AN) ** 2)) - .03))
                tubo(pts, [.05] * 33, pi[2], n=10)
            bola(0, y + L / 2, ES + 1.6, .12, mar, (1, 1, .5))
    # fondo: puerta con arquivoltas y rosetón
    for f_ in range(16):
        for k in range(-3, 4):
            x, z = k * .66 + (.33 if f_ % 2 else 0), .17 + f_ * .34
            if (abs(x) < .92 and z < 2.2) or math.hypot(x, z - 2.1) < .92 or math.hypot(x, z - 3.85) < .82:
                continue
            caja(x, FO, z, .645, .3, .327, rnd.choice(pi), .018)
    caja(0, FO + .14, 2.4, 4.2, .1, 5, jun, 0)
    mad = madera("3a1e0e", "7a4a28", "z", .6, .15)
    for q in range(6):
        caja(-.5 + q * .2, FO + .02, 1.3, .195, .08, 2.6, mad, .01)
    for r in (.72, .86, 1.0):
        for q in range(17):
            a = math.pi * q / 16
            caja(r * math.cos(a), FO - .12 - .06 * (r - .72) / .14, 2.0 + r * math.sin(a), .14, .24, r * math.pi / 16 * .96, pi[(q + int(r * 10)) % 4], .015, (0, -a, 0))
        for s in (-1, 1):
            cil(s * r, FO - .18, 1.0, .06, 2.0, mar, n=20)
    hi = liso("2a2624", .5, .8)
    for z in (.6, 1.7):
        for s in (-1, 1):
            caño([(s * .56, FO - .04, z), (s * .2, FO - .04, z), (s * .1, FO - .04, z + .1)], .018, hi)
    vit = [liso(c, .3, emite=2.6) for c in ("e8443c", "3a7ae0", "f0b83c", "3ab070", "a050d0")]
    cil(0, FO - .1, 3.85, .5, .05, liso("f8e4b0", .3, emite=2.0), (math.pi / 2, 0, 0), n=48)
    for q in range(8):
        a = q * math.pi / 4
        cil(.3 * math.cos(a), FO - .15, 3.85 + .3 * math.sin(a), .1, .03, vit[q % 5], (math.pi / 2, 0, 0), n=28)
        caja(.27 * math.cos(a + math.pi / 8), FO - .19, 3.85 + .27 * math.sin(a + math.pi / 8), .5, .05, .03, mar, .006, (0, -(a + math.pi / 8), 0))
    cil(0, FO - .18, 3.85, .11, .04, vit[2], (math.pi / 2, 0, 0), n=28)
    aro(0, FO - .18, 3.85, .13, .02, mar, (math.pi / 2, 0, 0))
    aro(0, FO - .21, 3.85, .54, .06, mar, (math.pi / 2, 0, 0))
    for q in range(22):
        a = q * math.pi / 11
        caja(.68 * math.cos(a), FO - .14, 3.85 + .68 * math.sin(a), .2, .2, .185, pi[q % 4], .015, (0, -a, 0))
    # piso de lajas
    for j in range(int((FO + 5.8) / .5)):
        for i in range(-4, 5):
            caja(i * .5 + (.25 if j % 2 else 0), -5.6 + j * .5, -.05 + rnd.uniform(-.006, .006), .488, .488, .1, rnd.choice(pi), .016)
    caja(0, 2, -.13, 5, 22, .1, jun, 0)
    # jardín
    pas = por_altura([(0, "4a7a34"), (.5, "6a9a44"), (1, "8ab456")], -.4, .4, 1.4, .5)
    terreno(lambda x, y: .06 * ruido(x, y, 3, 3) - .05, -16, -2.2, -7, 18, 90, pas)
    ci = [liso(c, .8) for c in ("2a5a30", "386e38", "214826")]
    hc = hojas(900, .5, .09, ci, 1)
    for x, y, h in ((-5.2, 1.0, 5.4), (-5.6, 4.8, 6.2), (-5.0, 8.4, 5.6), (-8, 11, 6.5)):
        for q in range(15):
            u = q / 14
            copia(hc, (x, y, .4 + h * u), (.85 * math.sin(math.pi * min(1, u * .8 + .16)) + .1,) * 2 + (.9,), (0, 0, q))
    vh = [liso(c, .6) for c in ("3a7a34", "56984a", "4a8a3c")]
    for k, c in enumerate(("f04a6a", "ffffff", "f8c040")):
        b = hojas(170, .34, .08, vh + [liso(c, .6)], k + 5)
        for q in range(12):
            copia(b, (-2.75 - rnd.uniform(0, .5), R0 + 3 + q * 1.35 + k * .45, .35), rnd.uniform(.8, 1.25), (q, 0, q))
    caja(-13.4, 3, 2.4, .4, 26, 4.8, pi[1], 0)
    # banco de piedra, velas y vitrales de luz en el piso
    for y in (2.2, 5.0):
        caja(AN - .28, y, .44, .5, 1.7, .1, pi[2], .025)
        for d in (-.6, .6):
            caja(AN - .28, y + d, .2, .42, .22, .4, pi[1], .02)
    # atril con antifonario
    m2 = madera("341a0c", "7e4a26", "z", .5, .3)
    ax, ay = -1.28, -.66
    pz = [caja(0, 0, .05, .5, .42, .1, m2, .02), torno([(.13, .1), (.1, .16), (.05, .24), (.045, .4), (.075, .46), (.045, .54), (.045, .84), (.08, .9), (.05, .96)], m2, n=28)]
    hoja_, tap = revoque("ecdcb4", "f8eccc", 6, .15), liso("6a2418", .5, barniz=.3)
    neg, roj = liso("1a120c", .8), liso("c0281c", .7)
    li = []
    li.append(caja(0, .03, 0, .92, .05, .6, m2, .012))
    li.append(caja(0, -.06, -.3, .92, .14, .04, m2, .01))
    li.append(caja(0, -.005, .02, .86, .03, .54, tap, .01))
    for s in (-1, 1):
        n = 14
        vv = [(s * .41 * i / n, -.035 - .045 * math.sin(math.pi * (i / n) ** .6), z) for z in (-.235, .275) for i in range(n + 1)]
        me = bpy.data.meshes.new("pg")
        me.from_pydata(vv, [], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)])
        pg = pone(objeto("pg", me, (0, 0, 0), (0, 0, 0)), hoja_, 0, True)
        li.append(pg)
        yy = lambda x: -.039 - .045 * math.sin(math.pi * (abs(x) / .41) ** .6)
        for q in range(4):
            z0 = .2 - q * .118
            for l in range(4):
                for w in range(6):
                    x = s * (.05 + .0275 + w * .055)
                    li.append(caja(x, yy(x), z0 - l * .016, .056, .003, .0028, roj, 0, (0, 0, -s * .16 if w > 1 else s * .1)))
            for w in range(8):
                x = s * (.055 + w * .042)
                li.append(caja(x, yy(x) - .004, z0 - .024 + .012 * math.sin(w * 1.7 + q * 2 + s), .017, .004, .015, neg, 0, (0, .2, 0)))
                if w % 3 == 1:
                    li.append(caja(x + .012, yy(x) - .004, z0 - .036 + .012 * math.sin(w + q), .003, .003, .03, neg, 0))
            for w in range(7):
                x = s * (.06 + w * .048)
                li.append(caja(x, yy(x) - .003, z0 - .072, .03, .003, .009, neg, 0))
        x = s * .062
        li.append(caja(x, yy(x) - .006, .2, .04, .004, .05, liso("2a54b0" if s < 0 else "c8283c", .5), .002))
    li.append(tubo([(.02, -.05, -.24), (.03, -.13, -.32), (.02, -.12, -.52)], [.012, .013, .011], tela("b8242c", None, 90), n=8))
    lib = grupo(li, (0, 0, 1.18), 1, (math.radians(-24), 0, 0))
    grupo(pz, (ax, ay, 0), 1.0, (0, 0, .28))
    lib.location, lib.rotation_euler, lib.scale = (ax, ay - .02, 1.2), (math.radians(-24), 0, .28), (1.0,) * 3
    # candelabros
    ce, br = revoque("f0e0b8", "fff4d8", 9, .1, .5), liso("b8863a", .3, 1)
    for x, y, h in ((-1.78, -.2, 1.35), (1.72, -.5, 1.25)):
        torno([(.15, 0), (.15, .03), (.07, .07), (.03, .14), (.024, h * .5), (.045, h * .53), (.024, h * .57), (.024, h - .06), (.08, h), (.085, h + .015), (0, h + .01)], br, (x, y, 0), n=28)
        cil(x, y, h + .16, .035, .3, ce, n=20)
        llama(x, y, h + .3, .12, .022, 3)
        punto((x, y - .12, h + .42), 14, "ffb060", .06)
    # libros apilados, reloj de arena y guitarra
    for k, (a, b, c, g) in enumerate(((.42, .3, "5a2a1a", .1), (.38, .28, "2a4a3a", -.12), (.34, .25, "7a5a20", .2))):
        o = [caja(0, 0, 0, a, b, .075, liso(c, .5, barniz=.25), .012), caja(.01, -.012, 0, a - .02, b, .058, hoja_, .004)]
        grupo(o, (-.84, -1.12, .045 + k * .08), 1, (0, 0, g))
    vi = liso("e8f4ff", .02, vidrio=1)
    pz = [torno([(.02, 0), (.06, .03), (.065, .07), (.008, .125), (.065, .18), (.06, .22), (.02, .25)], vi, n=28), torno([(0, .012), (.045, .015), (.02, .06), (0, .07)], liso("e8b868", .8), n=24)]
    pz += [cil(0, 0, z, .085, .016, m2, n=28) for z in (-.008, .258)]
    pz += [cil(.072 * math.cos(q * 2.09), .072 * math.sin(q * 2.09), .125, .007, .26, m2, n=8) for q in range(3)]
    grupo(pz, (-.84, -1.12, .3), .9)
    guitarra((1.2, -1.72, .53), "acustica", "a0602a", 1.42, (math.radians(-11), 0, math.radians(-17)))
    sol((50, 0, -112), 11, "ffdca4", .012)
    area((0, -5.6, 3.9), (0, .8, 1.4), 165, 3.2, "f0ecf4", None, False)
    area((-1.6, 3, 1.9), (2, 3, 1.4), 70, 3, "d8e8ff", None, False)
    niebla(.011, "ffeccc", ((0, 3, 2.3), (3.96, 17, 4.6)))
    camara(-5.6, 1.45, 1.85, 71, x=.42, mx=-.35)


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
    rueda_dentada(-1.95, 4.35, 1.95, .82, hr, 22, .18, 6, .1, br)
    rueda_dentada(-.98, 4.5, 2.62, .42, br, 12, .16, 4, .16, hr)
    rueda_dentada(-2.5, 4.3, 3.1, .5, br, 14, .16, 5, .3, hr)
    # prensa a la derecha
    ver = liso("2c6a5c", .4, .15, barniz=.4)
    P = (1.78, 3.0)
    pz = [caja(0, 0, .45, 1.35, 1.1, .9, ver, .05), caja(0, .32, 1.7, 1.2, .45, 1.8, ver, .06), caja(0, -.02, 2.75, 1.3, 1.0, .7, ver, .07), caja(0, -.1, .96, 1.0, .8, .12, ac, .02),
          caja(0, -.1, 1.82, .62, .5, .5, ac, .02), cil(0, -.1, 2.22, .16, .5, hr, n=28), caja(0, -.1, 1.52, .72, .6, .12, hr, .015), caja(0, -.3, 1.05, .85, .55, .015, liso("c8d0d8", .18, 1), .002)]
    pz += [cil(d, -.36, 1.4, .035, .8, ac, n=16) for d in (-.42, .42)]
    pz += [bola(d, -.52, 2.75 + e, .03, ac) for d in (-.52, .52) for e in (-.25, .25)]
    pz += [caja(0, -.525, 2.75, .7, .02, .24, liso("e8e0cc", .5), .008), letrero("PRENSA 7", 0, -.55, 2.75, .13, neg, .004)]
    grupo(pz, (P[0], P[1], 0), 1, (0, 0, .22))
    rueda_dentada(P[0] + .5, P[1] - .55, 3.75, .55, hr, 26, .12, 5, .2, br)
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
    ampli(-1.62, -.36, 0, .78, .74, "1c1c20", "5a5048", .22)
    guitarra((1.22, -1.68, .53), "electrica", "8a1c24", 1.42, (math.radians(-11), 0, math.radians(-15)))
    cajon((1.75, -.95, 0), .5, .45, .42, (0, 0, .2))
    area((0, FO + .6, 3.2), (0, -1, .6), 620, 3.4, "ffa860", 3.4, False)
    sol((-66, 0, -12), 4.6, "ffb46a", .015)
    area((0, -5.6, 4.2), (0, .6, 1.2), 300, 3.4, "f4ecf4", None, False)
    area((0, 1.5, 5.3), (0, 1.5, 0), 300, 4.4, "ffd8b8", 6, False)
    niebla(.008, "ffd0a0", ((0, 1, 3), (5.4, 9, 6)))
    camara(-5.6, 1.45, 1.8, 71)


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
    for k, (x, y, z, r) in enumerate(((-1.74, -.92, .69, (math.radians(76), 0, .2)), (-1.3, -1.25, .17, (math.radians(70), 0, -.15)))):
        caja(x, y, z, .36, .012, .36, liso(("c84a2a", "2a5a8a")[k], .6), .002, (math.radians(-14), 0, r[2]))
        o = [cil(0, 0, 0, .165, .008, liso("0c0c10", .22, barniz=.7), (math.pi / 2, 0, 0), n=56), cil(0, -.006, 0, .055, .006, liso(("f0c040", "d8402c")[k], .5), (math.pi / 2, 0, 0), n=36)] + [aro(0, -.006, 0, r_, .0012, liso("2a2a30", .3), (math.pi / 2, 0, 0)) for r_ in (.08, .1, .12, .14)]
        grupo(o, (x + .1, y - .03, z + .06), 1, (math.radians(-14), 0, r[2]))
    foco((-1.4, -1.0, 4.3), (-.1, 3.0, .8), 700, 36, "ffb070", .6, .12)
    foco((1.5, -1.0, 4.3), (.8, 3.4, .8), 620, 38, "ff9a80", .6, .12)
    area((0, -5.3, 3.7), (0, .8, 1.1), 230, 3.0, "e8e4ff", None, False)
    area((0, 2.6, 4.0), (0, 3.6, 1.2), 120, 2.4, "8aa0ff", None, False)
    niebla(.009, "ffd8c0", ((0, 0, 2.4), (5.2, 9, 4.8)))
    camara(-5.6, 1.45, 1.85, 71)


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
    138: ("pampa", pampa, 0),
    139: ("vinedo", vinedo, 0),
    143: ("milonga", milonga, 0),
    147: ("avenida", avenida, 0),
    141: ("cuarto90", cuarto90, 0),
    134: ("subte", subte, 0),
    137: ("mercado", mercado, 0),
    140: ("ring", ring, 0),
    135: ("iglu", iglu, 0),
    136: ("cubierta", cubierta, 0),
    142: ("paris", paris, 0),
    144: ("corso", corso, 0),
    145: ("plaza_belga", plaza_belga, 0),
    146: ("relojeria", relojeria, 0),
    148: ("trincheras", trincheras, 0),
    149: ("tregua", tregua, 0),
    150: ("rio_babilonia", babilonia, 0),
    154: ("puerta_istar", istar, 0),
    155: ("horno", horno, 0),
    153: ("templo_salomon", templo, 0),
    151: ("calabozo", calabozo, 0),
    152: ("calabozo_abierto", calabozo_abierto, 0),
    162: ("aposento", aposento, 0),
    163: ("mar_abierto", mar_abierto, 0),
    159: ("olivos", olivos, 0),
    164: ("jerusalen", jerusalen, 0),
    156: ("patio_andaluz", patio_andaluz, 0),
    157: ("monasterio", monasterio, 0),
    158: ("fabrica", fabrica, 0),
    160: ("lagos", lagos, 0),
    161: ("juke_joint", juke_joint, 0),
}

if __name__ == "__main__":
    import time
    for n in [int(x) for x in sys.argv[1:]] or sorted(ESCENAS):
        nombre, hacer, exp = ESCENAS[n]
        t = time.time()
        limpiar()
        hacer()
        if os.environ.get("PROF") != "solo":
            render(f"fondo_{n:02d}_{nombre}", exp)
        if os.environ.get("PROF") or CHICO >= 1:
            cercania(n)
        print(f"LISTO {n} {nombre} {time.time() - t:.0f}s", flush=True)
