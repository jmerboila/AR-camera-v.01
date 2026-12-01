"""Adds SFX to assets/ad.mp4, timed to the animation in make_ad.py. Run after make_ad.py.
Sounds: Adobe Audition SFX (royalty-free, OK for client/brand work; see C:\\dev\\SFX\\SFX Library\\LICENSES.md).
Each entry: (file, start in source s, length s, place at s, volume)."""
import os, subprocess, shutil, sys

LIB = r"C:\dev\SFX\SFX Library\Adobe Audition SFX"
HERE = os.path.dirname(os.path.abspath(__file__))
AD = os.path.join(HERE, "..", "assets", sys.argv[1] if len(sys.argv) > 1 else "ad.mp4")  # e.g. ad_3d.mp4
SEC = 8  # ad length; the AR video loops, so everything fades out before 8 s

CUES = [  # timings match make_ad.py
    (r"fire_explosions\Fire and Explosions\Fire Roar Crackle Sizzle 01.wav", 5.0, SEC, 0.0, 0.22),  # chili heat bed
    (r"imaging_elements\Imaging Elements\Module Production Element Title Imaging Electronic Whoosh Calm 01.wav", 0.65, 1.0, 0.25, 0.9),  # poster wakes
    (r"cartoon\Cartoon\Cartoon Drum Pounding Bass 01.wav", 0.16, 0.55, 0.75, 1.0),  # bag lands
    (r"human_elements\Human Elements\Human Male Chews Food Crunchy Mouth Open 02.wav", 0.0, 1.0, 1.3, 1.0),  # chips burst
    (r"horror\Horror\Horror Impact Punch Body Blow 02.wav", 0.0, 0.39, 2.4, 1.4),  # "TOO HOT"
    (r"horror\Horror\Horror Impact Punch Body Blow 02.wav", 0.0, 0.39, 2.9, 1.4),  # "TO PRINT."
    (r"cartoon\Cartoon\Cartoon Bell Hit 01.wav", 0.0, 1.8, 4.0, 0.7),  # CTA bar
]

src = AD.replace(".mp4", "_silent.mp4").replace("assets" + os.sep, "assets" + os.sep + "_")
if not os.path.exists(src):
    shutil.copy(AD, src)  # keep the silent original so re-runs don't stack audio

args, chains = ["ffmpeg", "-y", "-v", "error", "-i", src], []
for i, (f, ss, dur, at, vol) in enumerate(CUES, start=1):
    args += ["-ss", str(ss), "-t", str(dur), "-i", os.path.join(LIB, f)]
    fade = min(0.4, dur / 3)
    chains.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={vol},"
                  f"afade=t=in:d=0.02,afade=t=out:st={dur - fade}:d={fade},adelay={int(at * 1000)}:all=1[a{i}]")
mix = "".join(f"[a{i}]" for i in range(1, len(CUES) + 1))
chains.append(f"{mix}amix=inputs={len(CUES)}:normalize=0,atrim=0:{SEC},afade=t=out:st={SEC - 0.3}:d=0.3,"
              "loudnorm=I=-16:TP=-1.5[out]")
args += ["-filter_complex", ";".join(chains), "-map", "0:v", "-map", "[out]",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "96k", "-shortest", "-movflags", "+faststart", AD]
subprocess.run(args, check=True)
print(AD, os.path.getsize(AD) // 1024, "KB")
