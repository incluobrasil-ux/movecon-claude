"""Apaga pedaços amarelos (logo de loja) que estão sobre fundo preto, só nos trechos indicados.
uso: py -3 tira_amarelo.py entrada.mp4 saida.mp4 "0-2.7,12.5-15.3" [y_min]"""
import sys, cv2, numpy as np, subprocess
src, out, faixas = sys.argv[1], sys.argv[2], sys.argv[3]
ymin = int(sys.argv[4]) if len(sys.argv) > 4 else 700
F = [tuple(map(float, f.split("-"))) for f in faixas.split(",")]
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
w, h = int(cap.get(3)), int(cap.get(4))
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-",
                      "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
i = n = 0
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))
while True:
    ok, fr = cap.read()
    if not ok: break
    t = i / fps; i += 1
    if any(a <= t <= b for a, b in F):
        hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV)
        m = cv2.inRange(hsv, (8, 70, 70), (40, 255, 255)); m[:ymin] = 0
        m = cv2.dilate(m, k)
        cnt, lab, st, _ = cv2.connectedComponentsWithStats(m)
        hit = False
        for c in range(1, cnt):
            x, y, ww, hh, a = st[c]
            if a < 15 or ww > 160 or hh > 160: continue
            comp = (lab == c).astype(np.uint8)
            ring = cv2.dilate(comp, k, iterations=2) - comp
            if hsv[..., 2][ring > 0].mean() < 70:
                fr[cv2.dilate(comp, k) > 0] = (14, 14, 14); hit = True
        n += hit
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
print(out, "quadros limpos:", n, "de", i)
