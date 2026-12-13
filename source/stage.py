"""The miniature unit. All dimensions in prop units; front is -Y."""

from pathlib import Path
import bpy, os, math, sys, random, json, time
from mathutils import Vector, Euler, Quaternion, Matrix
from math import sin, cos, pi, tau, sqrt, atan2, exp, radians as rad

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import *


def parse():
    args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    return dict(p.split("=", 1) for p in args)


args = parse()
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
c = scene.cycles
c.samples = int(args.get("samp", 8))
c.use_denoising = True
c.denoiser = "OPENIMAGEDENOISE"
c.max_bounces = 4
c.diffuse_bounces = 2
c.glossy_bounces = 2
c.transparent_max_bounces = 5
c.transmission_bounces = 3
c.blur_glossy = 1
c.sample_clamp_indirect = 3
c.use_adaptive_sampling = False
c.seed = 67
# The same noise field for consecutive frames helps temporal continuity on detailed paper.
c.use_animated_seed = False
r = scene.render
r.fps = FPS
r.resolution_x = W
r.resolution_y = H
r.resolution_percentage = int(args.get("pct", 50))
r.image_settings.file_format = "PNG"
r.image_settings.color_mode = "RGB"
r.image_settings.compression = 20
r.use_persistent_data = True
r.use_motion_blur = True
r.motion_blur_shutter = 0.355
r.film_transparent = False
r.threads_mode = "FIXED"
r.threads = int(args.get("threads", 10))
r.filepath = str(safe("renders/test.png"))
r.use_file_extension = True
scene.view_settings.view_transform = "Filmic"
scene.view_settings.look = "Medium High Contrast"
scene.view_settings.exposure = 0
scene.view_settings.gamma = 1
bpy.context.preferences.filepaths.temporary_directory = str(folder("tmp/blender-work"))
bpy.context.preferences.filepaths.save_version = 0
bpy.context.preferences.filepaths.use_auto_save_temporary_files = False
random.seed(9)


def lin(col):
    if type(col) != str:
        return col
    v = col.strip("#")
    return tuple(
        (x / 12.92 if x < 0.04045 else ((x + 0.055) / 1.055) ** 2.4)
        for x in [int(v[j : j + 2], 16) / 255 for j in (0, 2, 4)]
    ) + (1,)


M = {}


def mat(col, rough=0.48, met=0.0, spec=0.38, bump=0, emit=0, name="", scale=90, coat=0):
    if isinstance(col, bpy.types.Material):
        return col
    k = (col, rough, met, spec, bump, emit, name, scale, coat)
    if k in M:
        return M[k]
    m = bpy.data.materials.new(name or str(col))
    m.use_nodes = True
    m.diffuse_color = lin(col)
    nt = m.node_tree
    bs = nt.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = lin(col)
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Metallic"].default_value = met
    bs.inputs["Specular"].default_value = spec
    bs.inputs["Clearcoat"].default_value = coat
    bs.inputs["Clearcoat Roughness"].default_value = 0.28
    if emit:
        bs.inputs["Emission"].default_value = lin(col)
        bs.inputs["Emission Strength"].default_value = emit
    if bump:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = scale
        n.inputs["Detail"].default_value = 2.1
        n.inputs["Roughness"].default_value = 0.6
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
        b = nt.nodes.new("ShaderNodeBump")
        b.inputs["Strength"].default_value = bump
        b.inputs["Distance"].default_value = 0.004
        nt.links.new(n.outputs["Fac"], b.inputs["Height"])
        nt.links.new(b.outputs["Normal"], bs.inputs["Normal"])
    M[k] = m
    return m


def tex(name, rough=0.65, emit=0):
    if ("tex", name, rough, emit) in M:
        return M[("tex", name, rough, emit)]
    m = mat("fefdfb", rough=rough, name=name + str(rough) + str(emit), spec=0.24)
    nt = m.node_tree
    bs = nt.nodes.get("Principled BSDF")
    im = nt.nodes.new("ShaderNodeTexImage")
    im.image = bpy.data.images.load(str(safe(ASSET / name)), check_existing=True)
    im.extension = "EXTEND"
    nt.links.new(im.outputs["Color"], bs.inputs["Base Color"])
    if emit:
        nt.links.new(im.outputs["Color"], bs.inputs["Emission"])
        bs.inputs["Emission Strength"].default_value = emit
    M[("tex", name, rough, emit)] = m
    return m


def xyz(v):
    return tuple(v) if hasattr(v, "__iter__") else (v, v, v)


def rot(v):
    return tuple(map(rad, v))


def add(o, loc, col=None, par=None, ang=None):
    if par:
        o.parent = par
    o.location = loc
    if col is not None:
        o.data.materials.append(mat(col))
    if ang is not None:
        o.rotation_euler = rot(ang)
    scene.collection.objects.link(o)
    return o


def empty(name, loc=(0, 0, 0), par=None, ang=None):
    return add(bpy.data.objects.new(name, None), loc, None, par, ang)


def mesh(name, v, f, loc, col, par=None, ang=None, smooth=False, uv=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata(v, [], f)
    me.update()
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    if uv is not None:
        layer = me.uv_layers.new()
        for j, loop in enumerate(me.loops):
            layer.data[j].uv = uv[loop.vertex_index]
    return add(bpy.data.objects.new(name, me), loc, col, par, ang)


def bevel(o, a, n=3):
    if a > 0:
        if hasattr(o.data, "use_auto_smooth"):
            o.data.use_auto_smooth = True
        b = o.modifiers.new("Soft edges", "BEVEL")
        b.width = a
        b.segments = n
        b.harden_normals = True
        b.limit_method = "ANGLE"
        w = o.modifiers.new("Weighted faces", "WEIGHTED_NORMAL")
        w.keep_sharp = True
    return o


def box(name, loc, size, col, be=0.0, par=None, ang=None, n=3):
    a, b, h = [i * 0.5 for i in size]
    v = [
        (-a, -b, -h),
        (a, -b, -h),
        (a, b, -h),
        (-a, b, -h),
        (-a, -b, h),
        (a, -b, h),
        (a, b, h),
        (-a, b, h),
    ]
    f = [(3, 2, 1, 0), (4, 5, 6, 7)] + [(j, (j + 1) % 4, (j + 1) % 4 + 4, j + 4) for j in range(4)]
    return bevel(mesh(name, v, f, loc, col, par, ang), be, n)


def rounded(name, loc, size, r, col, par=None, ang=None, edge=0, n=9, pic=None):
    a, b, h = [x * 0.5 for x in size]
    r = min(a - 0.0001, b - 0.0001, r)
    path = [
        (x + r * cos(t), y + r * sin(t))
        for j, (x, y) in enumerate(
            [(a - r, b - r), (-a + r, b - r), (-a + r, -b + r), (a - r, -b + r)]
        )
        for t in [(j + k / n) * pi / 2 for k in range(n + 1)]
    ]
    m = len(path)
    v = [(x, y, z) for z in (-h, h) for x, y in path]
    f = [tuple(reversed(range(m))), tuple(range(m, 2 * m))] + [
        (k, (k + 1) % m, (k + 1) % m + m, k + m) for k in range(m)
    ]
    ob = mesh(
        name,
        v,
        f,
        loc,
        col,
        par,
        ang,
        uv=[(0.5 + x / (a * 2), 0.5 + y / (b * 2)) for x, y, z in v] if pic else None,
    )
    if pic:
        ob.data.materials.append(tex(pic) if type(pic) == str else pic)
        ob.data.polygons[1].material_index = 1
    return bevel(ob, edge, 3)


def plane(name, loc, size, col, par=None, ang=None):
    a, b = [x * 0.5 for x in size]
    return mesh(
        name,
        [(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0)],
        [(0, 1, 2, 3)],
        loc,
        col,
        par,
        ang,
        uv=[(0, 0), (1, 0), (1, 1), (0, 1)],
    )


def grid(name, fn, n, m, loc, col, par=None, ang=None, uv=False):
    st = [(i / n, j / m) for j in range(m + 1) for i in range(n + 1)]
    f = [
        (p, p + 1, p + n + 2, p + n + 1)
        for j in range(m)
        for p in [j * (n + 1) + k for k in range(n)]
    ]
    return mesh(name, [fn(s, t) for s, t in st], f, loc, col, par, ang, True, st if uv else None)


def spow(x, k):
    return math.copysign(abs(x) ** k, x)


spheres = {}


def orb(name, loc, size, col, par=None, ang=None, k=1, n=36, p=1):
    a, b, h = xyz(size)
    key = (a, b, h, k, p, n, mat(col).name)
    if key in spheres:
        return add(bpy.data.objects.new(name, spheres[key]), loc, None, par, ang)
    m = n // 2

    def fn(s, t):
        u, v = tau * s, (t - 0.5) * pi
        return (
            a * spow(cos(u), p) * spow(max(0, cos(v)), k),
            b * spow(sin(u), p) * spow(max(0, cos(v)), k),
            h * spow(sin(v), k),
        )

    o = grid(name, fn, n, m, loc, col, par, ang)
    spheres[key] = o.data
    return o


def spin(name, loc, profile, col, par=None, ang=None, n=48):
    v = [(a * cos(i * tau / n), a * sin(i * tau / n), b) for a, b in profile for i in range(n)]
    f = [
        (j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)
        for j in range(len(profile) - 1)
        for i in range(n)
    ]
    return mesh(name, v, f, loc, col, par, ang, True)


def cyl(name, loc, a, h, col, be=0, par=None, ang=None, n=48, a2=None):
    v = [
        (r * cos(i * tau / n), r * sin(i * tau / n), z)
        for r, z in [(a, -0.5 * h), (a if a2 is None else a2, 0.5 * h)]
        for i in range(n)
    ]
    f = [tuple(reversed(range(n))), tuple(range(n, 2 * n))] + [
        (i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)
    ]
    obj = mesh(name, v, f, loc, col, par, ang)
    for j in list(obj.data.polygons)[2:]:
        j.use_smooth = True
    return bevel(obj, be)


def rod(name, a, b, r, col, par=None, be=0, n=16, r2=None):
    v = Vector(b) - Vector(a)
    o = cyl(name, (Vector(b) + Vector(a)) * 0.5, r, v.length, col, be, par, n=n, a2=r2)
    o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
    return o


def tube(name, pts, r, col, par=None, cyc=False, bez=True, taper=None, res=4):
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = r
    curve.bevel_resolution = res
    curve.resolution_u = 8
    curve.use_fill_caps = True
    s = curve.splines.new("BEZIER" if bez else "POLY")
    s.use_cyclic_u = cyc
    points = s.bezier_points if bez else s.points
    points.add(len(pts) - 1)
    for j, a in enumerate(pts):
        if bez:
            points[j].co = a
            points[j].handle_left_type = "AUTO"
            points[j].handle_right_type = "AUTO"
        else:
            points[j].co = tuple(a) + (1,)
        if taper:
            points[j].radius = taper[j]
    return add(bpy.data.objects.new(name, curve), (0, 0, 0), col, par)


def ring(name, loc, a, r, col, par=None, ang=None, n=56):
    def fn(s, t):
        u, v = tau * s, t * tau
        return ((a + r * cos(v)) * cos(u), (a + r * cos(v)) * sin(u), r * sin(v))

    return grid(name, fn, n, 12, loc, col, par, ang)


def look(o, v):
    o.rotation_euler = (Vector(v) - o.location).to_track_quat("-Z", "Y").to_euler()


def world(col="ffedd5", energy=0.36):
    wo = bpy.data.worlds.new("Bounce")
    scene.world = wo
    wo.use_nodes = True
    wo.node_tree.nodes["Background"].inputs["Color"].default_value = lin(col)
    wo.node_tree.nodes["Background"].inputs["Strength"].default_value = energy


def light(name, loc, aim, w, size, col="fff4dd", shape="DISK", sy=1):
    d = bpy.data.lights.new(name, "AREA")
    d.shape = shape
    d.energy = w
    d.size = size
    d.color = lin(col)[:3]
    if shape == "RECTANGLE":
        d.size_y = sy
    o = add(bpy.data.objects.new(name, d), loc)
    look(o, aim)
    return o


def sun(loc, w, col="fff3de", angle=5):
    d = bpy.data.lights.new("Afternoon", "SUN")
    d.energy = w
    d.angle = rad(angle)
    d.color = lin(col)[:3]
    o = add(bpy.data.objects.new("Afternoon", d), loc)
    look(o, (0, 0, 0))
    return o


def cam(name="Camera", lens=48, fstop=2.8):
    d = bpy.data.cameras.new(name)
    d.lens = lens
    d.clip_start = 0.02
    d.clip_end = 300
    o = add(bpy.data.objects.new(name, d), (0, -9, 4))
    d.dof.use_dof = True
    d.dof.aperture_fstop = fstop
    d.dof.aperture_blades = 8
    scene.camera = o
    return o


def key(o, f, **kw):
    for k, v in kw.items():
        setattr(o, k, v)
        o.keyframe_insert(data_path=k, frame=f)


def pose(o, f, loc=None, ang=None, sc=None):
    if loc is not None:
        key(o, f, location=loc)
    if ang is not None:
        key(o, f, rotation_euler=rot(ang))
    if sc is not None:
        key(o, f, scale=xyz(sc))


def shot(o, f, loc, aim, lens=None, focus=None, stop=None, roll=0):
    o.location = loc
    look(o, aim)
    o.rotation_euler.rotate_axis("Z", rad(roll))
    o.keyframe_insert(data_path="location", frame=f)
    o.keyframe_insert(data_path="rotation_euler", frame=f)
    if type(focus) not in (int, float):
        focus = (Vector(focus or aim) - Vector(loc)).length
    key(o.data.dof, f, focus_distance=focus)
    if stop:
        key(o.data.dof, f, aperture_fstop=stop)
    if lens:
        key(o.data, f, lens=lens)


def linear(o):
    if o.animation_data and o.animation_data.action:
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"


def hold(o, f):
    if o.animation_data and o.animation_data.action:
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                if abs(kp.co[0] - f) < 0.05:
                    kp.interpolation = "CONSTANT"


def finish(name, end):
    if args.get("raw", "0") == "1":
        c.use_denoising = False
    scene.frame_start = 1
    scene.frame_end = end
    scene.frame_set(1)
    if "exposure" in args:
        scene.view_settings.exposure = float(args["exposure"])
    if "blur" in args:
        r.use_motion_blur = bool(int(args["blur"]))
    if "save" in args:
        r.resolution_percentage = 100
        bpy.ops.file.pack_all()
        r.filepath = "//" + name + "-"
        r.threads_mode = "AUTO"
        bpy.ops.wm.save_as_mainfile(
            filepath=str(safe(REND / (args.get("save", name) + ".blend"))), compress=True
        )
    if "at" in args:
        times = []
        for group in args["at"].split(","):
            if "-" in group:
                a, b = map(int, group.split("-"))
                times.extend(range(a, b + 1))
            else:
                times.append(int(group))
        dest = folder(args.get("dir", "preview"))
        for frame in times:
            scene.frame_set(frame)
            here = safe(dest / ("%s-%04d.png" % (name, frame)))
            if here.exists() and args.get("skip", "0") == "1":
                continue
            scene.render.filepath = str(here)
            start = time.time()
            bpy.ops.render.render(write_still=True)
            print("FRAME_DONE", here.name, round(time.time() - start, 2), flush=True)
