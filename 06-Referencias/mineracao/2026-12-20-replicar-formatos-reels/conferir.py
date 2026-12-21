"""Folha de conferência (1 quadro/s, quadro 0 incluído) + medidas (tamanho, duração, som, LUFS) + md5 de postar/*.mp4."""
import hashlib, json, re, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
T = Path(__file__).resolve().parent; P = T / "postar"; C = T / "conferencia"; C.mkdir(exist_ok=True)
linhas, md5 = [], []
for f in sorted(P.glob("*.mp4")):
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration", "-of", "json", str(f)],
                                   capture_output=True, text=True).stdout)
    v = next(s for s in pr["streams"] if s["codec_type"] == "video"); tem_a = any(s["codec_type"] == "audio" for s in pr["streams"])
    dur = float(pr["format"]["duration"])
    eb = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", eb)[-1] if tem_a else "sem som"
    n = max(1, int(dur)); cols = 8 if n > 16 else 6
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-vf", f"fps=1,scale=270:480,tile={cols}x{-(-n // cols)}", "-frames:v", "1",
                    str(C / (f.stem + ".jpg"))], check=True)
    h = hashlib.md5(f.read_bytes()).hexdigest(); md5.append(f"{h}  {f.name}")
    linhas.append(f"{f.name}: {v['width']}x{v['height']}, {dur:.1f} s, som={'sim' if tem_a else 'NÃO'}, {lufs} LUFS")
(P / "md5.txt").write_text("\n".join(md5) + "\n", encoding="utf-8")
(C / "medidas.txt").write_text("\n".join(linhas) + "\n", encoding="utf-8")
print("\n".join(linhas))
