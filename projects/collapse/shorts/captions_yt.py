"""Write out/narrated/captions_yt.srt for each short: cues under 0.8 s merged into the one before (YouTube's subtitle
editor refuses tiny cues). Run after the builds: python3 projects/collapse/shorts/captions_yt.py"""
import glob, os, re
H = os.path.dirname(os.path.abspath(__file__))
sec = lambda s: sum(float(x) * m for x, m in zip(s.replace(',', '.').split(':'), (3600, 60, 1)))
for f in sorted(glob.glob(H + '/*/out/narrated/captions.srt')):
    cues = []
    for b in re.split(r'\n\s*\n', open(f).read().strip()):
        L = b.splitlines(); a, z = L[1].split(' --> ')
        cues.append([a.strip(), z.strip(), ' '.join(L[2:])])
    out = []
    for c in cues:
        if out and sec(c[1]) - sec(c[0]) < .8: out[-1][1] = c[1]; out[-1][2] += ' ' + c[2]
        else: out.append(c)
    if len(out) > 1 and sec(out[0][1]) - sec(out[0][0]) < .8:
        out[1][0] = out[0][0]; out[1][2] = out[0][2] + ' ' + out[1][2]; out.pop(0)
    open(f.replace('captions.srt', 'captions_yt.srt'), 'w').write(
        ''.join(f'{i}\n{a} --> {z}\n{t}\n\n' for i, (a, z, t) in enumerate(out, 1)))
    print(f.split('/')[-4], len(cues), '->', len(out), 'shortest', round(min(sec(z) - sec(a) for a, z, _ in out), 2))
