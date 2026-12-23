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


def caja(x, y, z, a, b, c, mat, bisel=.01, rot=(0, 0, 0)):
    """centro x, y, z; ancho a (x), fondo b (y), alto c (z)"""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z), rotation=rot)
    o = C.object
    o.scale = (a, b, c)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return pone(o, mat, min(bisel, .45 * min(a, b, c)))


def cil(x, y, z, r, h, mat, rot=(0, 0, 0), bisel=.005, r2=None, n=64):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=(x, y, z), rotation=rot, vertices=n)
    else:
        bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r2, depth=h, location=(x, y, z), rotation=rot, vertices=n)
    return pone(C.object, mat, bisel, True)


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


def area(loc, hacia, fuerza, tam=1, h="ffffff", tam2=None):
    bpy.ops.object.light_add(type="AREA", location=loc)
    o = C.object
    o.rotation_euler = (Vector(hacia) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    o.data.energy, o.data.size, o.data.color = fuerza, tam, rgb(h)[:3]
    if tam2:
        o.data.shape, o.data.size_y = "RECTANGLE", tam2
    o.visible_camera = False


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


ESCENAS = {
    78: ("estacion_espacial", estacion, 0), 79: ("altiplano", altiplano, 0), 80: ("taller_cremona", taller, 0),
    81: ("iglesia_madera", iglesia, 0), 82: ("micro_noche", micro, 0), 83: ("vinilos", vinilos, 0), 84: ("globos", globos, 0),
    85: ("bosque_otono", bosque, 0), 86: ("neon", neon, 0), 87: ("estudio_grabacion", grabacion, 0),
    88: ("pared_guitarras", pared_guitarras, 0), 89: ("azotea_noche", azotea, 0), 90: ("sala_piano", sala_piano, 0), 91: ("teatro_3d", teatro, 0),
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
