"""Versões de 19 s (pedido da Barbara, 08/12/2026: "queria com 19 segundos os vídeos").
01-03: clipe já tampado de 04/12 + tomadas extras do original (cabine por dentro). 04-06: novo corte do TikTok."""
import subprocess, pathlib
P = pathlib.Path(__file__).parent; A = P.parent / '2026-12-04-caminhoes-barbarainvest'; V = P / 'tiktok-videos'
ESC = 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30'
L = [  # (saída, base já pronta ou None, fonte dos trechos, trechos, borrar faixa de baixo)
 ('01-caminhao-volvo-fh540-globetrotter-2018', A/'edicao/tampados/01-caminhao-volvo-fh540-globetrotter-2018.mp4', A/'conferir/1442514204537456.mp4', [(16,20.5),(13,15.2)], False),
 ('02-caminhao-volvo-fh540-rodocacamba-2022', None, A/'conferir/1099067423181058.mp4', [(0,19)], False),
 ('03-caminhao-vw-24280-constellation-2023-bau', A/'edicao/tampados/03-caminhao-vw-24280-constellation-2023-bau.mp4', A/'conferir/28967867269506921.mp4', [(24,29.9)], False),
 ('04-caminhao-volvo-fh460-globetrotter-2020', None, V/'7693570327590341894.mp4', [(10.3,12.6),(0,4.3),(15,18.5),(19,23.3),(28.3,32.8)], False),
 ('05-caminhao-volvo-fh460-globetrotter-2021', None, V/'7614109314432748808.mp4', [(55,56.8),(49,53),(34.5,36.5),(37,48.2)], True),
 ('06-caminhao-volvo-fh460-2014', None, V/'7716180051456265479.mp4', [(1.5,4),(17,19),(94,96.5),(110,113),(122,124.5),(135,138),(140,143.5)], True),
]
for nome, base, src, tr, faixa in L:
    ins = (['-i', str(base)] if base else []) + ['-i', str(src)]
    s = 1 if base else 0; partes = []; f = ''
    if base: f += f'[0:v]{ESC}[b];'; partes.append('[b]')
    for k,(a,b) in enumerate(tr):
        f += f'[{s}:v]trim={a}:{b},setpts=PTS-STARTPTS,{ESC}[v{k}];'; partes.append(f'[v{k}]')
    f += ''.join(partes) + f'concat=n={len(partes)}:v=1:a=0[c];'
    f += '[c]split[c1][c2];[c2]crop=1080:400:0:1520,boxblur=40:3[bb];[c1][bb]overlay=0:1520[v]' if faixa else '[c]null[v]'
    subprocess.run(['ffmpeg','-y','-loglevel','error',*ins,'-filter_complex',f,'-map','[v]','-an','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p',str(P/'clipes19'/f'{nome}.mp4')],check=True)
    d = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(P/'clipes19'/f'{nome}.mp4')],capture_output=True,text=True).stdout.strip()
    print(nome, d)
