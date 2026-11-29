"""Hook film v2: the edit, in code (reproducible).

python3 tools/film/edit.py  ->  assets/film/hook-film-v2.mp4 (+ build/film/ intermediates)

Grid: 120 BPM at 24 fps = 12 frames per beat. The music is trimmed by its 0.08 s lead-in so every
kick lands on a 0.5 s mark. Each shot is a list of pieces (final_start, final_end, src_start, src_end):
a piece plays its source range sped up or slowed to fill its window, which gives speed ramps.
Transitions are ffmpeg xfade joins that start at the cut time.
"""
import os, subprocess, json
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
A = lambda *p: os.path.join(ROOT, *p)
CL = A("assets", "film", "v2", "clips")
AU = A("assets", "film", "v2", "audio")
B = A("build", "film")
os.makedirs(B, exist_ok=True)
FPS, W, H, SR = 24, 1920, 1080, 48000
MUSIC_OFFSET = 0.08


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(" ".join(cmd)[:400] + "\n" + r.stderr[-2000:])


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", path],
                         capture_output=True, text=True).stdout
    return float(json.loads(out)["format"]["duration"])


# ------------------------------------------------------------------ the cut
# (name, source, pieces, transition_into_next, transition_seconds)
SHOTS = [
    ("landing", "V1-landing.mp4", [(0.00, 1.00, 0.0, 1.2), (1.00, 2.00, 1.2, 4.9)], "dissolve", 0.25),
    # field -> punch-in to the boll on the beat at 3.0 (skips the model's morph at src 2.5-3.3)
    ("field", "V2-field.mp4", [(2.00, 3.00, 0.0, 2.4), (3.00, 4.00, 3.35, 4.95)], "fadewhite", 0.17),
    ("seam", "V3-seam.mp4", [(4.00, 6.00, 0.6, 4.9)], "cut", 0),
    ("laser", "V4-laser.mp4", [(6.00, 7.20, 0.0, 2.2), (7.20, 8.00, 2.2, 4.95)], "cut", 0),
    ("rip", "V5-rip.mp4", [(8.00, 8.75, 0.8, 3.4)], "cut", 0),
    ("rivet", "V6-rivet.mp4", [(8.75, 9.50, 2.6, 4.95)], "fadewhite", 0.10),
    ("patent", "IMG:us-patent", [(9.50, 10.00)], "fadewhite", 0.06),
    ("launderette", "IMG:launderette", [(10.00, 10.50)], "fadewhite", 0.06),
    ("beyonce", "IMG:beyonce", [(10.50, 11.00)], "fadewhite", 0.06),
    ("rose", "IMG:rose", [(11.00, 11.50)], "cut", 0),
    ("hem", "V7-hem.mp4", [(11.50, 12.25, 0.8, 4.0)], "dissolve", 0.30),
    ("beach", "IMG:beach", [(12.25, 13.50)], "dissolve", 0.30),
    ("whole", "V8-whole.mp4", [(13.50, 15.50, 0.0, 4.95)], None, 0),
]
HOLD = 0.6      # hold the last frame (our ripped pair) while the piano rings

IMAGES = {   # real images: file, crop box in source pixels (x0, y0, x1, y1), push-in amount
    "us-patent": (A("assets", "authentic", "us-patent-139121.png"), (0, 253, 1600, 1153), 0.05),
    "launderette": (A("assets", "authentic", "campaign-launderette-1985.jpg"), None, 0.04),
    "beyonce": (A("assets", "authentic", "campaign-beyonce-2024.jpg"), None, 0.04),
    "rose": (A("assets", "authentic", "campaign-rose-2026.jpg"), None, 0.04),
    "beach": (A("assets", "authentic", "vogue-kantamanto", "jamestown-beach.jpg"), (0, 1067, 1600, 1967), 0.06),
    # Optional: drop a licensed photo at assets/authentic/culture-jobs-501.jpg to add Steve Jobs's 501s.
}
GRADE = "eq=contrast=1.03:saturation=0.96,noise=alls=5:allf=t+u"


def still_clip(key, seconds, out):
    from PIL import Image
    src, box, push = IMAGES[key]
    im = Image.open(src).convert("RGB")
    if box:
        im = im.crop(box)
    # cover-crop to 16:9 at 2x
    tw, th = W * 2, H * 2
    s = max(tw / im.width, th / im.height)
    im = im.resize((int(im.width * s + 1), int(im.height * s + 1)), Image.LANCZOS)
    x0, y0 = (im.width - tw) // 2, (im.height - th) // 2
    im = im.crop((x0, y0, x0 + tw, y0 + th))
    tmp = os.path.join(B, f"still-{key}.png")
    im.save(tmp)
    n = int(round(seconds * FPS))
    z = f"1+{push}*on/{max(n - 1, 1)}"
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", tmp, "-vf",
         f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},{GRADE},format=yuv420p",
         "-frames:v", str(n), "-an", "-c:v", "libx264", "-crf", "14", "-preset", "medium", out])


def video_clip(src, pieces, extra, out):
    """Render a shot from its pieces (speed per piece); `extra` seconds of tail for the transition."""
    path = os.path.join(CL, src)
    D = dur(path)
    parts, labels = [], []
    for i, (f0, f1, s0, s1) in enumerate(pieces):
        if i == len(pieces) - 1 and extra:
            spd = (s1 - s0) / (f1 - f0)
            s1 = min(D - 0.02, s1 + extra * spd)
            f1 = f1 + extra
        speed = (s1 - s0) / (f1 - f0)
        parts.append(f"[0:v]trim=start={s0}:end={s1},setpts=(PTS-STARTPTS)/{speed:.5f},fps={FPS},"
                     f"scale={W}:{H}:flags=lanczos,setsar=1[p{i}]")
        labels.append(f"[p{i}]")
    total = sum(p[1] - p[0] for p in pieces) + extra
    n = int(round(total * FPS))
    fc = ";".join(parts) + f";{''.join(labels)}concat=n={len(labels)}:v=1:a=0,tpad=stop_mode=clone:stop_duration=1,{GRADE},format=yuv420p[v]"
    run(["ffmpeg", "-v", "error", "-y", "-i", path, "-filter_complex", fc, "-map", "[v]",
         "-frames:v", str(n), "-an", "-c:v", "libx264", "-crf", "14", "-preset", "medium", out])
    return total


def build_video():
    segs, offs = [], []
    t_acc = 0.0
    for k, (name, src, pieces, trans, tdur) in enumerate(SHOTS):
        out = os.path.join(B, f"seg{k:02d}-{name}.mp4")
        extra = 1.0 / FPS if trans == "cut" else (tdur if trans else 0.0)
        if k == len(SHOTS) - 1:
            extra = HOLD
        if src.startswith("IMG:"):
            f0, f1 = pieces[0]
            still_clip(src[4:], f1 - f0 + extra, out)
        else:
            if k == len(SHOTS) - 1:
                video_clip(src, pieces, 0, out)
                # hold the last frame
                held = out.replace(".mp4", "-hold.mp4")
                run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", f"tpad=stop_mode=clone:stop_duration={HOLD}",
                     "-c:v", "libx264", "-crf", "14", "-an", held])
                out = held
            else:
                video_clip(src, pieces, extra, out)
        segs.append((out, trans, tdur, pieces[-1][1]))
    # chain joins: xfade for transitions, concat-equivalent (1-frame fade) for cuts
    inputs, fc = [], []
    for i, (p, *_rest) in enumerate(segs):
        inputs += ["-i", p]
    prev = "[0:v]"
    for i in range(1, len(segs)):
        trans, tdur, cut_t = segs[i - 1][1], segs[i - 1][2], segs[i - 1][3]
        if trans == "cut" or not tdur:
            trans, tdur = "fade", 1.0 / FPS
        off = cut_t
        lab = f"[x{i}]"
        fc.append(f"{prev}[{i}:v]xfade=transition={trans}:duration={tdur:.4f}:offset={off:.4f}{lab}")
        prev = lab
    out = os.path.join(B, "picture.mp4")
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", prev,
         "-r", str(FPS), "-c:v", "libx264", "-crf", "19", "-preset", "slow", "-maxrate", "12M", "-bufsize", "24M",
         "-pix_fmt", "yuv420p", out])
    return out


# ------------------------------------------------------------------ sound
def tone_env(n, a=0.005, r=0.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / r)


def noise(n, seed=0):
    return np.random.default_rng(seed).standard_normal(n)


def lowpass(x, fc):
    # one-pole low-pass
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.zeros_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc = (1 - a) * v + a * acc
        y[i] = acc
    return y


def sfx_bank():
    """Designed sounds, made in code so each lands on its exact frame."""
    def shimmer():
        n = int(0.9 * SR); t = np.arange(n) / SR
        s = sum(np.sin(2 * np.pi * f * t) * w for f, w in [(2093, .5), (3136, .35), (4186, .25), (5274, .15)])
        return s * np.minimum(1, t / 0.02) * np.exp(-t / 0.35) * 0.18
    def whoosh(sec, rise=True, seed=1):
        n = int(sec * SR); t = np.arange(n) / SR
        x = noise(n, seed)
        x = x - lowpass(x, 300)                       # remove rumble
        env = np.sin(np.pi * np.clip(t / sec, 0, 1)) ** 2
        if rise:
            env *= np.linspace(0.3, 1, n)
        return lowpass(x, 2500) * env * 0.22
    def subhit():
        n = int(0.6 * SR); t = np.arange(n) / SR
        f = 55 * np.exp(-t * 3)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.18) * 0.55
    def flashpop(seed=3):
        n = int(0.25 * SR); t = np.arange(n) / SR
        click = np.zeros(n); click[:30] = np.hanning(60)[:30] * 0.9
        burst = (noise(n, seed) - lowpass(noise(n, seed), 1500)) * np.exp(-t / 0.035) * 0.35
        return click + burst
    return dict(shimmer=shimmer(), whoosh_up=whoosh(1.0), whoosh_fall=whoosh(0.6, False, 2),
                whoosh_rise=whoosh(1.5, True, 4), subhit=subhit(), pop=flashpop())


def decode(path, start=0.0, length=None, speed=1.0):
    args = ["ffmpeg", "-v", "error", "-ss", f"{start}", "-i", path]
    if length:
        args += ["-t", f"{length}"]
    af = []
    sp = speed
    while sp > 2.0:
        af.append("atempo=2.0"); sp /= 2.0
    while sp < 0.5:
        af.append("atempo=0.5"); sp /= 0.5
    af.append(f"atempo={sp:.5f}")
    args += ["-af", ",".join(af), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    raw = subprocess.run(args, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def place(bus, clip, t, gain=1.0):
    i = int(round(t * SR))
    if clip.ndim == 1:
        clip = np.stack([clip, clip], 1)
    j = min(len(bus), i + len(clip))
    if j > i:
        bus[i:j] += clip[: j - i] * gain


def fade(x, fin=0.01, fout=0.05):
    n = len(x); a, b = int(fin * SR), int(fout * SR)
    if a: x[:a] *= np.linspace(0, 1, a)[:, None]
    if b: x[-b:] *= np.linspace(1, 0, b)[:, None]
    return x


def db(v):
    return 10 ** (v / 20)


def build_audio(total):
    n = int((total + 1.0) * SR)
    music, foley, fx = np.zeros((n, 2)), np.zeros((n, 2)), np.zeros((n, 2))
    # music bed, beat-aligned
    m = decode(os.path.join(AU, "music-take1.mp3"), start=MUSIC_OFFSET)
    place(music, fade(m, 0.0, 0.4), 0.0)
    # foley: each shot's own synced sound, sped to match the picture
    for name, src, pieces, trans, tdur in SHOTS:
        if src.startswith("IMG:"):
            continue
        for (f0, f1, s0, s1) in pieces:
            sp = (s1 - s0) / (f1 - f0)
            a = decode(os.path.join(CL, src), s0, s1 - s0, sp)
            place(foley, fade(a, 0.02, 0.06), f0)
    # the silent beach photo gets the sea from the hem shot, at normal speed
    sea = decode(os.path.join(CL, "V7-hem.mp4"), 0.5, 2.0, 1.0)
    place(foley, fade(sea, 0.25, 0.4), 12.1, db(2))
    # designed sounds on their frames
    S = sfx_bank()
    place(fx, S["shimmer"], 0.55)              # the rivet "sunrise" on the horizon
    place(fx, S["whoosh_up"], 1.0)             # landing -> dive
    place(fx, S["subhit"], 6.0, db(-2))        # hard cut to the laser
    place(fx, S["whoosh_fall"], 7.45)          # falling into the tear
    place(fx, S["shimmer"], 9.3, db(-3))       # rivet glint
    for t in (9.5, 10.0, 10.5, 11.0):          # flash pops on the beat
        place(fx, S["pop"], t)
    place(fx, S["subhit"], 9.5, db(-4))
    place(fx, S["whoosh_rise"], 13.6)          # rising out to the whole pair
    piano = decode(os.path.join(AU, "piano-sting.mp3"))
    place(music, fade(piano, 0.0, 0.5), 15.0, db(-1))
    # duck the music under the beach (silence after the drop) and under the piano
    mix = music * db(-1) + foley * db(-7) + fx * db(-4)
    mix[int(16.6 * SR):] = 0
    peak = np.abs(mix).max()
    mix = mix / max(peak, 1e-6) * 0.89
    wav = os.path.join(B, "mix.wav")
    import wave
    with wave.open(wav, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes())
    return wav


def main():
    pic = build_video()
    total = dur(pic)
    wav = build_audio(total)
    out = A("assets", "film", "hook-film-v2.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", pic, "-i", wav, "-map", "0:v", "-map", "1:a",
         "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
         "-shortest", "-movflags", "+faststart", out])
    run(["ffmpeg", "-v", "error", "-y", "-i", out, "-frames:v", "1", A("assets", "film", "hook-v2-poster.jpg")])
    print("ok", out, f"{dur(out):.2f}s")


if __name__ == "__main__":
    main()
