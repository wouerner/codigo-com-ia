import os
import re
import subprocess
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(DIR, "raw.mp4")
AUDIO = os.path.join(DIR, "audio_norm.wav")
SILENCES = os.path.join(DIR, "silences.txt")
OUT = os.path.join(DIR, "codigo-com-ia-youtube.mp4")

DURATION = 465.93

# Parse silences
silences = []
start = None
with open(SILENCES) as f:
    for line in f:
        m1 = re.search(r"silence_start:\s*([0-9.]+)", line)
        m2 = re.search(r"silence_end:\s*([0-9.]+)", line)
        if m1:
            start = float(m1.group(1))
        elif m2 and start is not None:
            end = float(m2.group(1))
            silences.append((start, end))
            start = None

# Build keep segments: trim pauses > 1.2s down to 0.35s (keep 0.175s on each side)
PAD = 0.18
keeps = []
cur = 0.4  # trim tiny lead-in before speech starts at ~1s
for s, e in silences:
    if e - s > 1.2:
        cut_start = max(cur, s + PAD)
        cut_end = min(DURATION, e - PAD)
        if cut_start > cur:
            keeps.append((cur, cut_start))
        cur = cut_end
if cur < DURATION:
    keeps.append((cur, DURATION))

def map_time(t):
    acc = 0.0
    for a, b in keeps:
        if t <= a:
            return acc
        if t <= b:
            return acc + (t - a)
        acc += (b - a)
    return acc

new_dur = sum(b - a for a, b in keeps)
print(f"Original: {DURATION:.1f}s -> Edited: {new_dur:.1f}s ({len(keeps)} segments, saved {DURATION - new_dur:.1f}s)")

chapters_orig = [
    (0.0, "Introdução: programar na mão acabou?"),
    (68.0, "Onda 1: IDEs e Autocomplete"),
    (144.0, "Onda 2: Stack Overflow e Chatbots"),
    (242.0, "Onda 3: Agentes de codificação e o dev 10x"),
    (419.0, "Curso Código com IA (SouJunior)"),
]
print("\nCHAPTERS:")
cta_start = map_time(422.0)
for t, label in chapters_orig:
    mt = map_time(t)
    mm, ss = divmod(int(mt), 60)
    print(f"{mm:02d}:{ss:02d} {label}")

# Find a clean sans-serif font
font_candidates = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/ubuntu/Ubuntu-B.ttf",
]
font = next((p for p in font_candidates if os.path.exists(p)), "")
font_opt = f":fontfile={font}" if font else ""

# Build filter_complex
v_parts = []
a_parts = []
concat_in = []
for i, (a, b) in enumerate(keeps):
    v_parts.append(f"[0:v]trim=start={a:.3f}:end={b:.3f},setpts=PTS-STARTPTS[v{i}]")
    a_parts.append(f"[1:a]atrim=start={a:.3f}:end={b:.3f},asetpts=PTS-STARTPTS[a{i}]")
    concat_in.append(f"[v{i}][a{i}]")

n = len(keeps)
overlays = (
    f"scale=1920:1080:flags=lanczos,"
    f"eq=contrast=1.05:saturation=1.08:brightness=0.02,"
    f"unsharp=5:5:0.35:5:5:0.0,"
    # Lower-third intro (2s to 8s)
    f"drawbox=x=60:y=920:w=520:h=86:color=0x111118@0.82:t=fill:enable='between(t,2,8)',"
    f"drawbox=x=60:y=920:w=8:h=86:color=0x7c3aed@1.0:t=fill:enable='between(t,2,8)',"
    f"drawtext=text='Wouerner  |  SouJunior'{font_opt}:fontsize=34:fontcolor=white:x=90:y=948:enable='between(t,2,8)',"
    # Course CTA banner during course pitch
    f"drawbox=x=60:y=900:w=940:h=108:color=0x111118@0.88:t=fill:enable='between(t,{cta_start:.1f},{new_dur:.1f})',"
    f"drawbox=x=60:y=900:w=10:h=108:color=0x7c3aed@1.0:t=fill:enable='between(t,{cta_start:.1f},{new_dur:.1f})',"
    f"drawtext=text='Curso Codigo com IA (SouJunior)'{font_opt}:fontsize=36:fontcolor=white:x=92:y=918:enable='between(t,{cta_start:.1f},{new_dur:.1f})',"
    f"drawtext=text='Inscricoes abertas - link na descricao'{font_opt}:fontsize=26:fontcolor=0xd8b4fe:x=92:y=964:enable='between(t,{cta_start:.1f},{new_dur:.1f})',"
    f"fade=t=in:st=0:d=0.4,fade=t=out:st={new_dur-0.8:.2f}:d=0.8"
)

filter_complex = (
    ";".join(v_parts + a_parts)
    + f";{''.join(concat_in)}concat=n={n}:v=1:a=1[vcat][acat];"
    + f"[vcat]{overlays}[vout];"
    + f"[acat]afade=t=in:st=0:d=0.2,afade=t=out:st={new_dur-0.8:.2f}:d=0.8[aout]"
)

cmd = [
    "ffmpeg", "-y",
    "-i", RAW,
    "-i", AUDIO,
    "-filter_complex", filter_complex,
    "-map", "[vout]",
    "-map", "[aout]",
    "-c:v", "libx264",
    "-preset", "fast",
    "-crf", "20",
    "-pix_fmt", "yuv420p",
    "-r", "30",
    "-c:a", "aac",
    "-b:a", "192k",
    "-movflags", "+faststart",
    OUT,
]

print("\nRendering YouTube 1080p MP4...")
res = subprocess.run(cmd, capture_output=True, text=True)
if res.returncode != 0:
    print("FFMPEG ERROR:", res.stderr[-1500:])
    sys.exit(1)

size_mb = os.path.getsize(OUT) / (1024 * 1024)
print(f"DONE: {OUT} ({size_mb:.1f} MB)")
