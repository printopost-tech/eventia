#!/usr/bin/env python3
"""V3 of the Eventia Durga Puja tour reel (1080x1920, 30 fps, 51.2 s).

More photos and videos than V2 (24 distinct stills + 24 clips) and no image is used twice:
every photo index below is unique and was picked from a de-duplicated set (exact and
near-duplicate scans plus a visual check; one shot per pandal / scene).

Usage: python3 build_v3.py OLD_DIR NEW_DIR KEEP.json OUT.mp4 [WORK_DIR]
  OLD_DIR   original VID_20261016_*.mp4 + VID-20261103-WA00{58,62,64}.mp4
  NEW_DIR   folder with the new Drive photos / videos (files named ID__name)
  KEEP.json sorted list of unique photo filenames inside NEW_DIR
"""
import glob
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter, ImageOps

from build import FPS, GRADE, SRC

HERE = Path(__file__).resolve().parent
BAR, BEAT, HALF = 64, 16, 32
W, H = 1080, 1920
WA_VID = {"bus_ride": "0064", "bus_ride2": "0062", "bus_ride3": "0058"}
# new videos (matched by date-time stamp in the filename)
NEWV = {"dhak": "2026-11-05-15-00-41", "street": "2026-11-05-15-01-02", "group": "2026-11-03-13-09-10"}

EDL = []  # (section, kind, ref, arg, frames)


def clip(section, ref, t, frames, mode="cover", slow=1.0):
    EDL.append((section, "clip", ref, (t, mode, slow), frames))


def photo(section, idx, frames, mode="cover", y=None):
    EDL.append((section, "photo", idx, (mode, y), frames))


# bars 0-1: hook, 8 portrait photos alternating with 8 pandal clips
for p, (c, t) in zip([9, 83, 34, 7, 61, 85, 86, 87],
                     [("bagbazar", 20), ("pyramid", 4), ("chandelier", 2), ("mondrian", 47),
                      ("rb_idol", 8), ("facade", 3), ("temple_walk", 20), ("rajbari_yard", 8.5)]):
    photo("title", p, 8)
    clip("title", c, t, 8)
# bars 2-4: meet & board
photo("ch_1", 16, 48, "print", 900)
photo("ch_1", 39, 48, "print", 900)
clip("ch_1", "bus", 1.0, 48)
photo("ch_1", 5, 48)
# bars 5-6: on the road
clip("ch_2", "bus_ride", 2.5, HALF)
clip("ch_2", "busin", 1.5, HALF)
clip("ch_2", "bus_ride2", 4.0, HALF)
clip("ch_2", "bus_ride", 6.0, HALF)
# bars 7-11: guided pandal hopping
clip("ch_3", "gate", 2.0, HALF)
clip("ch_3", "mondrian", 8.0, HALF)
clip("ch_3", "dhak", 8.0, 40)
photo("ch_3", 78, 27)
clip("ch_3", "temple", 3.0, HALF)
photo("ch_3", 71, 27)
clip("ch_3", "dhak", 11.5, 40)
photo("ch_3", 46, 27)
clip("ch_3", "street", 4.0, 36, "blurpad")
photo("ch_3", 68, 27)
# bars 12-14: Rajbari & Mahabhog
clip("ch_4", "rajbari", 2.0, 48)
clip("ch_4", "rb_inside", 8.0, 48)
clip("ch_4", "lunch", 3.0, 48)
clip("ch_4", "hall", 4.0, 48)
# bars 15-17: pandals to remember
for p in (93, 70, 67, 63, 51):
    photo("ch_5", p, HALF)
photo("ch_5", 96, HALF, "print", 900)
# bars 18-20: memories made
photo("ch_6", 25, BAR)
photo("ch_6", 56, BAR)
clip("ch_6", "group", 0.0, BAR, "blurpad", 1.25)
# bars 21-23: success-story card over the group photo
photo("cta", 55, BAR * 3, "print", 640)


def src_path(ref, old, new):
    if ref in WA_VID:
        return old / f"VID-20261103-WA{WA_VID[ref]}.mp4"
    if ref in NEWV:
        return Path(glob.glob(str(new / f"*{NEWV[ref]}*.mp4"))[0])
    return old / f"VID_20261016_{SRC[ref]}.mp4"


def still(path, mode, y, out):
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    if mode == "auto":
        mode = "print" if im.width > 0.9 * im.height else "cover"
    S = 2
    cw, ch = W * S, H * S
    if mode == "cover":
        canvas = ImageOps.fit(im, (cw, ch), Image.LANCZOS)
    else:
        bg = ImageOps.fit(im, (cw // 8, ch // 8), Image.LANCZOS).filter(ImageFilter.GaussianBlur(6))
        bg = ImageEnhance.Brightness(bg.resize((cw, ch), Image.LANCZOS)).enhance(0.55)
        pw = 960 * S
        ph = round(im.height * pw / im.width)
        pic = im.resize((pw, ph), Image.LANCZOS)
        border = 18 * S
        framed = Image.new("RGB", (pw + 2 * border, ph + 2 * border), (255, 248, 232))
        framed.paste(pic, (border, border))
        framed = framed.rotate(-1.5, resample=Image.BICUBIC, expand=True, fillcolor=(0, 0, 0))
        mask = Image.new("L", (pw + 2 * border, ph + 2 * border), 255).rotate(
            -1.5, resample=Image.BICUBIC, expand=True, fillcolor=0)
        x = (cw - framed.width) // 2
        yy = (y or 900) * S - framed.height // 2
        shadow = Image.new("L", (cw, ch), 0)
        shadow.paste(mask, (x + 10 * S, yy + 16 * S))
        shadow = shadow.filter(ImageFilter.GaussianBlur(18 * S))
        bg.paste((0, 0, 0), (0, 0), shadow.point(lambda v: int(v * 0.7)))
        bg.paste(framed, (x, yy), mask)
        canvas = bg
    canvas.save(out, quality=95)


def render(args):
    i, (section, kind, ref, arg, frames), old, new, keep, work = args
    out = work / f"seg_{i:03d}.mp4"
    tail = f"setsar=1,{GRADE},format=yuv420p"
    if kind == "clip":
        t, mode, slow = arg
        pts = f"setpts={slow}*PTS," if slow != 1.0 else ""
        if mode == "blurpad":  # low-res landscape: sharp centred copy over a blurred fill
            vf = (f"fps={FPS},{pts}split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,"
                  f"crop={W}:{H},boxblur=30:3,eq=brightness=-0.15[bg];[b]scale=1000:-2:flags=lanczos[fg];"
                  f"[bg][fg]overlay=(W-w)/2:(H-h)/2,{tail}")
        else:
            vf = f"fps={FPS},{pts}scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},{tail}"
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(src_path(ref, old, new)),
               "-frames:v", str(frames), "-an", "-vf", vf]
    else:
        mode, y = arg
        if mode == "cover":
            mode = "auto" if False else "cover"
        img = work / f"still_{i:03d}.jpg"
        still(new / keep[ref], mode, y, img)
        rate = 0.0019 if frames <= HALF else 0.0014 if frames <= 64 else 0.0006
        vf = (f"zoompan=z='1+{rate}*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
              f":d={frames}:s={W}x{H}:fps={FPS},"
              "eq=contrast=1.05:saturation=1.12,colorbalance=rm=0.03:bm=-0.03,format=yuv420p")
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(img), "-frames:v", str(frames), "-vf", vf]
    cmd += ["-c:v", "libx264", "-preset", "fast", "-crf", "12", "-r", str(FPS), str(out)]
    subprocess.run(cmd, check=True)
    return out


def main(old, new, keepf, out, work):
    old, new, out, work = Path(old), Path(new), Path(out), Path(work)
    keep = json.load(open(keepf))
    work.mkdir(parents=True, exist_ok=True)
    out.parent.mkdir(parents=True, exist_ok=True)
    total = sum(e[4] for e in EDL)
    ph = [e[2] for e in EDL if e[1] == "photo"]
    assert len(ph) == len(set(ph)), "a photo is used twice"
    print(f"{len(EDL)} shots ({len(ph)} photos), {total} frames = {total / FPS:.2f}s")
    assert total == 24 * BAR
    with ThreadPoolExecutor(4) as ex:
        segs = list(ex.map(render, [(i, e, old, new, keep, work) for i, e in enumerate(EDL)]))
    (work / "concat.txt").write_text("".join(f"file '{s}'\n" for s in segs))

    ov = work / "overlays"
    subprocess.run([sys.executable, str(HERE / "overlays.py"), str(ov), "v3"], check=True)
    music = work / "music.wav"
    subprocess.run([sys.executable, str(HERE / "music_v3.py"), str(music), f"{total / FPS:.3f}",
                    "2,5,7,12,15,18", "21"], check=True)

    windows, f = [], 0
    for section, *_, n in EDL:
        if windows and windows[-1][0] == section and windows[-1][2] == f:
            windows[-1][2] = f + n
        else:
            windows.append([section, f, f + n])
        f += n
    inputs, chain, last = [], [], "[0:v]"
    for k, (section, a, b) in enumerate(windows):
        inputs += ["-loop", "1", "-framerate", str(FPS), "-i", str(ov / f"{section}.png")]
        chain.append(f"{last}[{k + 1}:v]overlay=0:0:shortest=1:enable='between(n,{a},{b - 1})'[v{k}]")
        last = f"[v{k}]"
    chain.append(f"{last}format=yuv420p[vout]")
    cmd = (["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(work / "concat.txt")]
           + inputs + ["-i", str(music), "-filter_complex", ";".join(chain),
                       "-map", "[vout]", "-map", f"{len(windows) + 1}:a",
                       "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-profile:v", "high",
                       "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-shortest",
                       "-movflags", "+faststart", str(out)])
    subprocess.run(cmd, check=True)
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5] if len(sys.argv) > 5 else "work_v3")
