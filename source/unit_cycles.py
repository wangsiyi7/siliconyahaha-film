"""Blender 4.5 LTS render entry point. Packed project scenes only."""

from pathlib import Path
import bpy, os, sys, json, time

config = json.loads(sys.argv[sys.argv.index("--") + 1])
source = Path(bpy.data.filepath)
assert source.stem == config["name"]
root = Path(config["dir"]).resolve()
assert root.parent == source.parent and root.name == source.stem + "-plates"
root.mkdir(exist_ok=True)
scene = bpy.context.scene
c = scene.cycles
r = scene.render
r.engine = "CYCLES"
r.resolution_percentage = 100
r.threads_mode = "AUTO"
r.use_persistent_data = True
r.image_settings.file_format = "PNG"
r.image_settings.color_mode = "RGBA" if r.film_transparent else "RGB"
r.image_settings.compression = 6
r.image_settings.color_depth = "8"
c.samples = config["samples"]
c.use_adaptive_sampling = True
c.adaptive_threshold = 0.018
c.adaptive_min_samples = min(10, config["samples"])
c.use_animated_seed = False
c.use_denoising = config["name"] != "reader"
c.denoiser = "OPENIMAGEDENOISE"
c.denoising_use_gpu = True
c.denoising_input_passes = "RGB_ALBEDO_NORMAL"
c.denoising_prefilter = "ACCURATE"
c.use_auto_tile = False
if "denoise" in config and config["denoise"] == "OPTIX":
    c.denoiser = "OPTIX"
if config.get("backend") == "CPU":
    c.device = "CPU"
    c.denoising_use_gpu = False
    r.threads_mode = "FIXED"
    r.threads = 4
    r.resolution_percentage = config.get("pct", 32)
else:
    pref = bpy.context.preferences.addons["cycles"].preferences
    backend = config.get("backend", "OPTIX")
    pref.compute_device_type = backend
    pref.refresh_devices()
    enabled = []
    for dev in pref.devices:
        dev.use = dev.type == backend
        if dev.use:
            enabled.append((dev.name, dev.type))
    if not enabled:
        raise RuntimeError("Missing " + backend + " GPU")
    c.device = "GPU"
    print("FILM_GPU", enabled, flush=True)
for im in bpy.data.images:
    if im.source == "FILE" and not im.packed_file and not im.has_data:
        raise RuntimeError("Missing image " + im.name)
assert config["alpha"] == bool(r.film_transparent), (source.name, r.film_transparent)
assert (config["w"], config["h"]) == (r.resolution_x, r.resolution_y), (
    source.name,
    r.resolution_x,
    r.resolution_y,
)
assert scene.frame_end == config["frames"], (scene.frame_end, config["frames"])
print(
    "FILM_SCENE",
    source.stem,
    scene.frame_end,
    r.resolution_x,
    r.resolution_y,
    c.samples,
    c.denoiser,
    flush=True,
)
t0 = time.monotonic()
for f in config.get("at", range(1, scene.frame_end + 1)):
    scene.frame_set(f)
    path = root / (f"{f:04}.png")
    if path.exists() and path.stat().st_size > 2048:
        continue
    r.filepath = str(path)
    t = time.monotonic()
    bpy.ops.render.render(write_still=True)
    print(
        "FILM_FRAME", f, round(time.monotonic() - t, 2), round(time.monotonic() - t0, 1), flush=True
    )
