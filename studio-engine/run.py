import glob, math, os, shutil, subprocess, sys, time, wave
from pathlib import Path

TEXT = ("Yesterday, nobody remembered his name. He was the weakest in the city. "
        "But at midnight, something inside him woke up, and everything changed.")

HERE = Path(__file__).resolve().parent
RUN = HERE / time.strftime("run_%Y%m%d_%H%M%S")   # new folder, no overwrites
(RUN / "frames").mkdir(parents=True)
voice, video = RUN / "voice.wav", RUN / "clip.mp4"

def find_blender():
    found = os.environ.get("BLENDER") or shutil.which("blender")
    if not found:
        hits = sorted(glob.glob(r"C:\Program Files\Blender Foundation\*\blender.exe"))
        found = hits[-1] if hits else None
    if not found:
        sys.exit("Blender not found. Set the BLENDER variable to blender.exe")
    return found

# 1. Voice (built-in Windows speech, good enough for a test)
ps = ("Add-Type -AssemblyName System.Speech; "
      "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
      f"$s.SetOutputToWaveFile('{voice}'); $s.Speak('{TEXT}'); $s.Dispose()")
subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)

# 2. Audio length decides the frame count
with wave.open(str(voice)) as w:
    seconds = w.getnframes() / w.getframerate()
frames = math.ceil(seconds * 30)
print(f"Voice: {seconds:.1f} s, {frames} frames")

# 3. Render
subprocess.run([find_blender(), "-b", "--factory-startup", "--python-exit-code", "1",
                "-P", str(HERE / "scene.py"), "--",
                str(RUN / "frames"), str(frames)], check=True)

# 4. Verify with code, then join picture and sound
made = len(list((RUN / "frames").glob("f_*.png")))
if made != frames:
    sys.exit(f"FAILED: expected {frames} frames, found {made}")
subprocess.run(["ffmpeg", "-n", "-framerate", "30",
                "-i", str(RUN / "frames" / "f_%04d.png"), "-i", str(voice),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
                str(video)], check=True)
print("Done:", video)
