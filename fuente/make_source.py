"""Video fuente PROPIO en inglés (sin derechos de terceros): tutorial de Excel de ~1 min.
Voz: narrador sintético de Windows (Microsoft David). Música de fondo: generada con FFmpeg. Imágenes: dibujadas con Pillow.
Salidas en fuente/: voice_en.wav, bg.wav, video_en.mp4, guion.json (tiempos reales de cada frase)."""
import json
import subprocess
import wave
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
LINES = [
    ("Hi, welcome back to Spreadsheet Shortcuts. Today we're replacing VLOOKUP with XLOOKUP in under a minute.", "XLOOKUP in 60 seconds", None),
    ("Say you have a list of product codes in column A and prices in column C.", "Codes in A, prices in C", None),
    ("Click the cell where you want the price, type equals XLOOKUP, and open the parenthesis.", "=XLOOKUP(", "F2"),
    ("First, pick the code you're looking for. Second, select the column of codes. Third, select the column of prices.", "=XLOOKUP(E2, A2:A9, C2:C9", "F2"),
    ("Close the parenthesis and press Enter. That's it: no column numbers to count.", "=XLOOKUP(E2, A2:A9, C2:C9)", "F2"),
    ("If the code doesn't exist, add a fourth argument like, quote, not found, quote, and you'll never see that ugly N/A error again.", "=XLOOKUP(E2, A2:A9, C2:C9, \"Not found\")", "F2"),
    ("Pro tip: XLOOKUP works left to right and right to left, so your columns can be in any order.", "Works in both directions", None),
    ("If this saved you time, subscribe, and I'll see you in the next workbook.", "Subscribe · Spreadsheet Shortcuts", None),
]
PAUSE = 0.45
W, H = 1280, 720


def sapi(text: str, path: Path):
    ps = ("Add-Type -AssemblyName System.Speech; $s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
          "$s.SelectVoice('Microsoft David Desktop'); $s.Rate = 0; "
          f"$s.SetOutputToWaveFile('{path}'); $s.Speak([Console]::In.ReadToEnd()); $s.Dispose()")
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], input=text, text=True, check=True)


def frame(title: str, formula_cell: str | None, path: Path):
    img = Image.new("RGB", (W, H), (246, 244, 238))
    d = ImageDraw.Draw(img)
    big = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 46)
    mono = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 26)
    small = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 24)
    d.rectangle([0, 0, W, 90], fill=(28, 34, 40))
    d.text((40, 22), "Spreadsheet Shortcuts", font=big, fill=(246, 244, 238))
    # rejilla de hoja de cálculo
    x0, y0, cw, rh = 60, 140, 190, 46
    cols = ["A  Code", "B  Product", "C  Price", "D", "E  Find", "F  Result"]
    rows = [("P-101", "Hammer", "$12.50"), ("P-102", "Drill", "$89.00"), ("P-103", "Saw", "$24.90"), ("P-104", "Tape", "$6.75"),
            ("P-105", "Level", "$18.40"), ("P-106", "Pliers", "$9.95"), ("P-107", "Wrench", "$14.20"), ("P-108", "Sander", "$64.00")]
    for c, name in enumerate(cols):
        d.rectangle([x0 + c * cw, y0, x0 + (c + 1) * cw, y0 + rh], fill=(226, 230, 236), outline=(180, 186, 196))
        d.text((x0 + c * cw + 10, y0 + 10), name, font=small, fill=(40, 44, 52))
    for r, (code, prod, price) in enumerate(rows):
        y = y0 + (r + 1) * rh
        vals = [code, prod, price, "", "P-104" if r == 0 else "", ""]
        for c, v in enumerate(vals):
            fill = (255, 248, 214) if (formula_cell and c == 5 and r == 0) else (255, 255, 255)
            d.rectangle([x0 + c * cw, y, x0 + (c + 1) * cw, y + rh], fill=fill, outline=(206, 210, 218))
            d.text((x0 + c * cw + 10, y + 10), v, font=mono, fill=(30, 30, 30))
    d.rectangle([60, 590, W - 60, 680], fill=(28, 34, 40))
    d.text((84, 612), title, font=mono if title.startswith("=") else big, fill=(255, 214, 102) if title.startswith("=") else (246, 244, 238))
    img.save(path)


def main():
    tmp = OUT / "tmp"
    tmp.mkdir(exist_ok=True)
    t, segs, wavs = 0.0, [], []
    for i, (text, title, cell) in enumerate(LINES):
        wp = tmp / f"s{i}.wav"
        sapi(text, wp)
        with wave.open(str(wp)) as w:
            dur = w.getnframes() / w.getframerate()
        segs.append({"i": i, "start": round(t, 3), "end": round(t + dur, 3), "text": text, "title": title})
        frame(title, cell, tmp / f"f{i}.png")
        wavs.append(wp)
        t += dur + PAUSE
    total = t
    # voz completa con silencios entre frases
    filt = "".join(f"[{i}:a]aresample=48000,apad=pad_dur={PAUSE}[a{i}];" for i in range(len(wavs))) + "".join(f"[a{i}]" for i in range(len(wavs))) + f"concat=n={len(wavs)}:v=0:a=1[out]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *sum([["-i", str(w)] for w in wavs], []), "-filter_complex", filt, "-map", "[out]", "-ac", "1", str(OUT / "voice_en.wav")], check=True)
    # música propia: acorde suave con trémolo, muy bajo
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                    f"aevalsrc='0.06*sin(2*PI*220*t)*(0.6+0.4*sin(2*PI*0.25*t))+0.045*sin(2*PI*277.18*t)+0.04*sin(2*PI*329.63*t)':s=48000:d={total:.2f}",
                    "-af", "lowpass=f=1800,afade=t=in:d=1.5,afade=t=out:st=" + f"{total - 2:.2f}" + ":d=2", "-ac", "2", str(OUT / "bg.wav")], check=True)
    # video: cada imagen durante su frase (+ pausa)
    lst = tmp / "frames.txt"
    lst.write_text("".join(f"file 'f{s['i']}.png'\nduration {s['end'] - s['start'] + PAUSE:.3f}\n" for s in segs) + f"file 'f{segs[-1]['i']}.png'\n", encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(OUT / "voice_en.wav"), "-i", str(OUT / "bg.wav"),
                    "-filter_complex", "[1:a]aformat=channel_layouts=stereo[v];[v][2:a]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                    "-map", "0:v", "-map", "[a]", "-r", "30", "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "26", "-c:a", "aac", "-b:a", "128k", "-shortest", str(OUT / "video_en.mp4")], check=True)
    (OUT / "guion.json").write_text(json.dumps({"duration": round(total, 3), "segments": segs}, indent=1), encoding="utf-8")
    print(f"ok: {total:.1f} s, {len(segs)} frases")


if __name__ == "__main__":
    main()
