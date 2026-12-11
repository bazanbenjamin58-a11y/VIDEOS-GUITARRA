# Motor común (Blender) para las muestras 3D verticales: escena, materiales, primitivas, vóxeles,
# animación cuadro a cuadro por función, cámara con "look at", sonidos y proyección de puntos a pantalla.
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import ajustes
import bpy, bmesh, math, random, json, os, sys
import numpy as np
from mathutils import Vector, Matrix, Euler
from bpy_extras.object_utils import world_to_camera_view

FPS = 30
EVENTS = []
_mats = {}


# ---------------- argumentos y escena ----------------
def args():
    a = sys.argv[sys.argv.index("--") + 1:]
    wd = a[0]
    stills = None
    samples = 24
    for x in a[1:]:
        if x.startswith("stills="):
            stills = [int(v) for v in x[7:].split(",")]
        elif x.startswith("samples="):
            samples = int(x[8:])
    voz = json.load(open(os.path.join(wd, "voz.json")))
    return wd, stills, samples, voz


def reset(nf, samples=24, w=None, h=None, look="AgX - Punchy", exposure=0.0):
    w, h = w or ajustes.W, h or ajustes.H
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear()
    EVENTS.clear()
    sc = bpy.context.scene
    for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
        try:
            sc.render.engine = eng
            break
        except TypeError:
            pass
    sc.render.resolution_x, sc.render.resolution_y = w, h
    sc.render.resolution_percentage = 100
    sc.render.fps = FPS
    sc.frame_start, sc.frame_end = 1, nf
    try:
        sc.view_settings.view_transform = "AgX"
        sc.view_settings.look = look
    except TypeError:
        sc.view_settings.view_transform = "Filmic"
    sc.view_settings.exposure = exposure
    ee = sc.eevee
    for attr, val in (("taa_render_samples", samples), ("use_shadows", True), ("use_raytracing", True),
                      ("use_gtao", True), ("gtao_distance", 1.2), ("use_fast_gi", True),
                      ("shadow_ray_count", 2), ("shadow_step_count", 6), ("volumetric_tile_size", "4"),
                      ("volumetric_samples", 48), ("volumetric_end", 60.0)):
        if hasattr(ee, attr):
            try:
                setattr(ee, attr, val)
            except Exception:
                pass
    if hasattr(ee, "ray_tracing_options"):
        try:
            ee.ray_tracing_options.resolution_scale = "2"
        except Exception:
            pass
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.render.image_settings.compression = 10
    world = bpy.data.worlds.new("mundo")
    sc.world = world
    world.use_nodes = True
    return sc


def cielo(top="#4A9BE8", mid="#9FD0FF", bottom="#FFE9C9", strength=1.0, luz=None):
    """Cielo degradado (lo que ve la cámara) + luz ambiental uniforme opcional para el relleno."""
    w = bpy.context.scene.world
    nt = w.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputWorld")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(sep.outputs["Z"], ramp.inputs[0])
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = 0.0, (*lin(bottom), 1)
    els[1].position, els[1].color = 0.13, (*lin(mid), 1)
    e = els.new(0.5)
    e.color = (*lin(top), 1)
    bg = nt.nodes.new("ShaderNodeBackground")
    nt.links.new(ramp.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = strength
    if luz is None:
        nt.links.new(bg.outputs[0], out.inputs["Surface"])
        return w
    # camino de luz: la cámara ve el degradado, los objetos reciben "luz" (color plano)
    lp = nt.nodes.new("ShaderNodeLightPath")
    bg2 = nt.nodes.new("ShaderNodeBackground")
    bg2.inputs[0].default_value = (*lin(luz[0]), 1)
    bg2.inputs[1].default_value = luz[1]
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
    nt.links.new(bg2.outputs[0], mix.inputs[1])
    nt.links.new(bg.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    return w


def niebla_mundo(density=0.02, col="#8090A0", aniso=0.0):
    w = bpy.context.scene.world
    nt = w.node_tree
    out = [n for n in nt.nodes if n.type == "OUTPUT_WORLD"][0]
    pv = nt.nodes.new("ShaderNodeVolumePrincipled")
    pv.inputs["Density"].default_value = density
    pv.inputs["Color"].default_value = (*lin(col), 1)
    pv.inputs["Anisotropy"].default_value = aniso
    nt.links.new(pv.outputs[0], out.inputs["Volume"])
    return pv


def sol(energy=4.0, rot=(50, 0, 30), col="#FFF2DD", angle=3.0):
    d = bpy.data.lights.new("sol", "SUN")
    d.energy = energy
    d.color = lin_rgb(col)
    d.angle = math.radians(angle)
    o = bpy.data.objects.new("sol", d)
    bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = tuple(math.radians(v) for v in rot)
    return o


def luz(kind, loc, energy, col="#FFFFFF", size=1.0, name="luz", rot=None, shadow=True):
    d = bpy.data.lights.new(name, kind)
    d.energy = energy
    d.color = lin_rgb(col)
    if kind == "AREA":
        d.size = size
    elif kind in ("POINT", "SPOT"):
        d.shadow_soft_size = size
    d.use_shadow = shadow
    o = bpy.data.objects.new(name, d)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    if rot:
        o.rotation_euler = tuple(math.radians(v) for v in rot)
    return o


# ---------------- color y materiales ----------------
def lin(hexcol):
    h = hexcol.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]


def lin_rgb(hexcol):
    return tuple(lin(hexcol))


def M(hexcol, rough=0.6, metal=0.0, emit=0.0, alpha=1.0, coat=0.0, sss=0.0, spec=0.5, unique=False, name=None):
    if isinstance(hexcol, bpy.types.Material):
        return hexcol
    k = (hexcol, rough, metal, emit, alpha, coat, sss, spec)
    if k in _mats and not unique:
        return _mats[k]
    m = bpy.data.materials.new(name or hexcol)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*lin(hexcol), 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    if "Specular IOR Level" in p.inputs:
        p.inputs["Specular IOR Level"].default_value = spec
    if coat:
        p.inputs["Coat Weight"].default_value = coat
        p.inputs["Coat Roughness"].default_value = 0.15
    if sss:
        p.inputs["Subsurface Weight"].default_value = sss
        p.inputs["Subsurface Radius"].default_value = (0.4, 0.15, 0.08)
        p.inputs["Subsurface Scale"].default_value = 0.05
    if emit:
        p.inputs["Emission Color"].default_value = (*lin(hexcol), 1)
        p.inputs["Emission Strength"].default_value = emit
    if alpha < 1:
        p.inputs["Alpha"].default_value = alpha
        if hasattr(m, "surface_render_method"):
            m.surface_render_method = "BLENDED"
        m.use_backface_culling = False
    m.diffuse_color = (*lin(hexcol), 1)
    if not unique:
        _mats[k] = m
    return m


def principled(m):
    return m.node_tree.nodes["Principled BSDF"]


def M_emit(hexcol, strength=5.0, name=None):
    m = bpy.data.materials.new(name or ("emit" + hexcol))
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*lin(hexcol), 1)
    em.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    return m


def imagen(nombre, arr):
    """arr: HxWx3 (0..255, sRGB, fila 0 = arriba) -> imagen de Blender empaquetada."""
    arr = np.asarray(arr, dtype=np.float32) / 255.0
    h, w = arr.shape[:2]
    img = bpy.data.images.new(nombre, w, h, alpha=True)
    rgba = np.ones((h, w, 4), np.float32)
    rgba[..., :3] = arr[::-1]
    img.pixels.foreach_set(rgba.ravel())
    img.pack()
    return img


def M_pix(nombre, arr, rough=0.85, emit=0.0, mapping="UV", escala=1.0, spec=0.3):
    """Material pixel-art (interpolación Closest)."""
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Roughness"].default_value = rough
    if "Specular IOR Level" in p.inputs:
        p.inputs["Specular IOR Level"].default_value = spec
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = imagen(nombre, arr)
    tex.interpolation = "Closest"
    if mapping != "UV":
        tc = nt.nodes.new("ShaderNodeTexCoord")
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (escala,) * 3
        nt.links.new(tc.outputs[mapping], mp.inputs[0])
        nt.links.new(mp.outputs[0], tex.inputs[0])
    nt.links.new(tex.outputs["Color"], p.inputs["Base Color"])
    if emit:
        nt.links.new(tex.outputs["Color"], p.inputs["Emission Color"])
        p.inputs["Emission Strength"].default_value = emit
    return m


def pix_ruido(base, var=0.12, n=16, seed=0, motas=None):
    """Textura 16x16 de un color con ruido por píxel; motas=[(hex, prob)]."""
    r = np.random.default_rng(seed)
    b = np.array([int(base.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)], np.float32)
    f = 1 + r.uniform(-var, var, (n, n, 1))
    a = np.clip(b * f, 0, 255)
    if motas:
        for hx, pr in motas:
            c = np.array([int(hx.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)], np.float32)
            mk = r.random((n, n)) < pr
            a[mk] = c * (1 + r.uniform(-var, var, (mk.sum(), 1)))
    return np.clip(a, 0, 255)


# ---------------- primitivas ----------------
def _link(o):
    bpy.context.scene.collection.objects.link(o)
    return o


def _fin(o, col, parent, name, smooth=False, bevel=0.0, bev_seg=3):
    if name:
        o.name = name
    if col is not None:
        o.data.materials.append(M(col) if isinstance(col, str) else col)
    if smooth:
        o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
    if bevel:
        b = o.modifiers.new("bev", "BEVEL")
        b.width, b.segments = bevel, bev_seg
        b.limit_method = "ANGLE"
        try:
            b.harden_normals = False
        except Exception:
            pass
    if parent:
        o.parent = parent
    return o


def _mesh_from_bm(bm, name):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    return _link(bpy.data.objects.new(name, me))


def box(size, loc, col, parent=None, name="box", bevel=0.0, rot=(0, 0, 0), bev_seg=3):
    bm = bmesh.new()
    bm.loops.layers.uv.new("UVMap")
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    o = _mesh_from_bm(bm, name)
    uvl = o.data.uv_layers[0]
    uvl.data.foreach_set("uv", [c for _ in range(6) for c in (0, 0, 1, 0, 1, 1, 0, 1)])
    o.location = loc
    o.rotation_euler = rot
    o = _fin(o, col, parent, None, smooth=bool(bevel), bevel=bevel, bev_seg=bev_seg)
    if bevel:
        o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
        try:
            o.data.shade_smooth_by_angle(angle=math.radians(35))
        except Exception:
            pass
    return o


def esfera(r, loc, col, parent=None, name="esfera", scale=(1, 1, 1), seg=40, ring=24):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=ring, radius=r)
    o = _mesh_from_bm(bm, name)
    o.location = loc
    o.scale = scale
    return _fin(o, col, parent, None, smooth=True)


def cil(r, h, loc, col, parent=None, name="cil", verts=32, rot=(0, 0, 0), r2=None, bevel=0.0, smooth=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=verts, radius1=r,
                          radius2=r if r2 is None else r2, depth=h)
    o = _mesh_from_bm(bm, name)
    o.location = loc
    o.rotation_euler = rot
    o = _fin(o, col, parent, None, smooth=False, bevel=bevel)
    if smooth:
        try:
            o.data.shade_smooth_by_angle(angle=math.radians(40))
        except Exception:
            pass
    return o


def toro(R, r, loc, col, parent=None, name="toro", rot=(0, 0, 0), arco=1.0, seg=48, seg2=16):
    """Toro en el plano XY. arco<1: solo un trozo centrado abajo (-Y), útil para sonrisas."""
    me = bpy.data.meshes.new(name)
    verts, faces = [], []
    cerrado = arco >= 1
    ring = seg if cerrado else seg + 1
    a0 = -math.pi / 2 - math.pi * arco
    for i in range(ring):
        a = a0 + math.tau * arco * i / seg
        ca, sa = math.cos(a), math.sin(a)
        for j in range(seg2):
            b = math.tau * j / seg2
            rr = R + r * math.cos(b)
            verts.append((rr * ca, rr * sa, r * math.sin(b)))
    for i in range(seg if cerrado else seg):
        i2 = (i + 1) % ring
        for j in range(seg2):
            j2 = (j + 1) % seg2
            faces.append((i * seg2 + j, i2 * seg2 + j, i2 * seg2 + j2, i * seg2 + j2))
    me.from_pydata(verts, [], faces)
    o = _link(bpy.data.objects.new(name, me))
    o.location = loc
    o.rotation_euler = rot
    o = _fin(o, col, parent, None, smooth=True)
    if not cerrado:   # tapas redondas en las puntas
        for i in (0, seg):
            a = a0 + math.tau * arco * i / seg
            esfera(r, (R * math.cos(a), R * math.sin(a), 0), col, parent=o, seg=12, ring=8)
    return o


def vacio(name, loc=(0, 0, 0), parent=None, rot=(0, 0, 0)):
    o = _link(bpy.data.objects.new(name, None))
    o.location = loc
    o.rotation_euler = rot
    if parent:
        o.parent = parent
    return o


def malla(nombre, verts, faces, col, parent=None, smooth=False, uvs=None, mats=None, mat_idx=None):
    me = bpy.data.meshes.new(nombre)
    me.from_pydata([tuple(v) for v in verts], [], [tuple(f) for f in faces])
    me.update()
    if uvs is not None:
        uvl = me.uv_layers.new(name="UVMap")
        uvl.data.foreach_set("uv", np.asarray(uvs, np.float32).ravel())
    o = _link(bpy.data.objects.new(nombre, me))
    if mats:
        for m in mats:
            me.materials.append(m)
        if mat_idx is not None:
            me.polygons.foreach_set("material_index", list(mat_idx))
    elif col is not None:
        me.materials.append(M(col) if isinstance(col, str) else col)
    if smooth:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    if parent:
        o.parent = parent
    return o


def segmento(a, b, r, col, parent=None, verts=16, name="seg"):
    a, b = Vector(a), Vector(b)
    d = b - a
    o = cil(r, d.length, (a + b) / 2, col, parent=parent, verts=verts, name=name)
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
    return o


# ---------------- vóxeles ----------------
_CARAS = [
    ((1, 0, 0), [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], "side"),
    ((-1, 0, 0), [(0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)], "side"),
    ((0, 1, 0), [(1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)], "side"),
    ((0, -1, 0), [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], "side"),
    ((0, 0, 1), [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)], "top"),
    ((0, 0, -1), [(0, 1, 0), (1, 1, 0), (1, 0, 0), (0, 0, 0)], "bottom"),
]


def voxeles(nombre, celdas, tipos, s=1.0, origen=(0, 0, 0), parent=None, solidos=None):
    """celdas: {(i,j,k): tipo}; tipos: {tipo: (mat_top, mat_side, mat_bottom)} -> una sola malla con caras visibles.
    solidos: conjunto extra de celdas que tapan caras (para no dibujar caras escondidas)."""
    verts, faces, uvs, midx = [], [], [], []
    mats, mpos = [], {}

    def mi(m):
        if m.name not in mpos:
            mpos[m.name] = len(mats)
            mats.append(m)
        return mpos[m.name]

    oc = set(celdas) | (solidos or set())
    for (i, j, k), t in celdas.items():
        mt = tipos[t]
        for (n, quad, kind) in _CARAS:
            if (i + n[0], j + n[1], k + n[2]) in oc:
                continue
            b = len(verts)
            for (x, y, z) in quad:
                verts.append(((i + x) * s + origen[0], (j + y) * s + origen[1], (k + z) * s + origen[2]))
            faces.append((b, b + 1, b + 2, b + 3))
            uvs += [(0, 0), (1, 0), (1, 1), (0, 1)]
            midx.append(mi(mt[{"top": 0, "side": 1, "bottom": 2}[kind]]))
    return malla(nombre, verts, faces, None, parent=parent, uvs=uvs, mats=mats, mat_idx=midx)


# ---------------- animación ----------------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, t):
    if isinstance(a, (tuple, list, Vector)):
        return Vector(a).lerp(Vector(b), t)
    return a + (b - a) * t


def suave(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def suave2(t):
    t = clamp(t)
    return t * t * t * (t * (6 * t - 15) + 10)


def ramp(t, a, b, f=suave):
    """0 antes de a, 1 después de b, interpolado con f entre medio."""
    if b <= a:
        return 1.0 if t >= a else 0.0
    return f(clamp((t - a) / (b - a)))


def rebote(t, a, dur=0.35, over=0.18):
    """Escala 0 -> 1 con sobrepaso (aparecer con rebote)."""
    if t <= a:
        return 0.0
    x = (t - a) / dur
    if x >= 1:
        return 1.0
    return 1 - math.exp(-6 * x) * math.cos(x * math.pi * 2.2) * (1 + over) + 0.0


def pulso(t, a, dur=0.3):
    """0 -> 1 -> 0 suave."""
    if t < a or t > a + dur:
        return 0.0
    return math.sin(math.pi * (t - a) / dur)


def ruido1(t, seed=0, freq=1.0):
    """Ruido suave 1D determinista (para temblores y respiración)."""
    x = t * freq + seed * 17.13
    i = math.floor(x)
    f = x - i
    def h(n):
        return (math.sin(n * 127.1 + seed * 311.7) * 43758.5453) % 1.0 * 2 - 1
    u = f * f * (3 - 2 * f)
    return h(i) * (1 - u) + h(i + 1) * u


class Pistas:
    """Registra (objeto, ruta) a animar; correr(fn) evalúa fn(t) en cada cuadro y pone keyframes."""

    def __init__(self):
        self.p = []

    def add(self, o, *rutas):
        for r in rutas:
            self.p.append((o, r))
        return o

    def correr(self, nf, fn, proyectar=None):
        sc = bpy.context.scene
        prefs = bpy.context.preferences.edit
        prefs.keyframe_new_interpolation_type = "LINEAR"
        proy = []
        for f in range(1, nf + 1):
            t = (f - 1) / FPS
            fn(t)
            for o, r in self.p:
                if isinstance(o, tuple):          # (socket o luz, "default_value"/"energy")
                    o[0].keyframe_insert(r, frame=f)
                else:
                    o.keyframe_insert(r, frame=f)
            if proyectar:
                bpy.context.view_layer.update()
                cam = sc.camera
                row = {}
                for k, p in proyectar(t).items():
                    v = world_to_camera_view(sc, cam, Vector(p))
                    row[k] = (round(v.x, 4), round(1 - v.y, 4), round(v.z, 3))
                proy.append(row)
        return proy


def mirar(cam, pos, objetivo, roll=0.0):
    cam.location = Vector(pos)
    d = Vector(objetivo) - Vector(pos)
    q = d.to_track_quat("-Z", "Y")
    e = q.to_euler()
    if roll:
        e.rotate(Euler((0, 0, 0)))
        m = q.to_matrix() @ Matrix.Rotation(roll, 3, "Z")
        e = m.to_euler()
    cam.rotation_mode = "XYZ"
    cam.rotation_euler = e


def camara(lens=35, dof=None, clip_end=300):
    cd = bpy.data.cameras.new("cam")
    cd.lens = lens
    cd.sensor_fit = "VERTICAL"
    cd.sensor_height = 36
    cd.clip_start = 0.05
    cd.clip_end = clip_end
    c = _link(bpy.data.objects.new("cam", cd))
    bpy.context.scene.camera = c
    if dof:
        cd.dof.use_dof = True
        cd.dof.aperture_fstop = dof
    return c


def sfx(t, kind, g=1.0):
    EVENTS.append((round(t, 3), kind, g))


def guardar(wd, proy=None, extra=None):
    json.dump(dict(events=sorted(EVENTS), proy=proy or [], extra=extra or {}),
              open(os.path.join(wd, "escena.json"), "w"))


def render(wd, stills=None):
    sc = bpy.context.scene
    if stills:
        d = os.path.join(wd, "stills")
        os.makedirs(d, exist_ok=True)
        for f in stills:
            sc.frame_set(f)
            sc.render.filepath = os.path.join(d, f"s{f:04d}.png")
            bpy.ops.render.render(write_still=True)
        return
    d = os.path.join(wd, "frames")
    os.makedirs(d, exist_ok=True)
    sc.render.filepath = os.path.join(d, "f")
    sc.render.use_overwrite = False
    sc.render.use_placeholder = True
    bpy.ops.render.render(animation=True)
