"""Pronunciation lint: python -m aiglainer pronounce -p <project>   (make pronounce P=...)

Before anything is synthesized, lists the words Kokoro is most likely to say wrong, so a respelling can go into the project's
SAY (or aiglainer/lexicon.py for words every project uses) before a mispronunciation slips past Whisper, whose language model
quietly corrects what it hears:

  unknown     words missing from misaki's dictionaries (names, coinages, acronyms): their phonemes are a guess
  homographs  words with two pronunciations (read, record, close, lead, ...), with the one misaki chose in each context
  numbers     digits and all-caps tokens, so years and acronyms can be checked by eye

Words the project or lexicon already respells are skipped. Phonemes are misaki's notation (A = "ay", I = "eye", O = "oh",
ˈ before the stressed syllable). A report to read, never a gate.
"""
import importlib, re, collections
from . import project, tts

HOMOGRAPHS = {'read', 'lead', 'live', 'lives', 'wind', 'winds', 'close', 'record', 'records', 'present', 'object', 'content',
              'minute', 'tear', 'tears', 'wound', 'bass', 'row', 'rows', 'desert', 'produce', 'project', 'projects', 'refuse',
              'subject', 'permit', 'conduct', 'contract', 'increase', 'decrease', 'estimate', 'estimates', 'graduate', 'separate',
              'moderate', 'attribute', 'alternate', 'use', 'used', 'does', 'polish', 'resume', 'invalid', 'perfect', 'progress',
              'convert', 'compound', 'house', 'excuse', 'abuse', 'advocate', 'appropriate', 'associate', 'deliberate', 'learned'}

def script_lines(P):
    """Every spoken line of a video, short or podcast, and the project's SAY."""
    if getattr(P, 'KIND', 'video') == 'podcast':
        E = importlib.import_module(getattr(P, 'EPISODE', 'episode'))
        lines = [l[1] for s in E.SEGMENTS for l in s['lines'] if l[0].rstrip('?') != '~']
        return lines, getattr(E, 'SAY', {})
    N = P.narration()
    return [b[1] for s in N.SCENES for b in s['beats']], getattr(N, 'SAY', {})

def known(g2p, w):
    lw = w.lower().strip("'’")
    lw = re.sub(r"['’]s$", '', lw)
    forms = {w, lw, lw.rstrip('s'), lw[:-2] if lw.endswith('ed') else lw, lw[:-1] if lw.endswith('d') else lw,
             lw[:-3] if lw.endswith('ing') else lw, lw[:-2] if lw.endswith('es') else lw}
    if any(f in g2p.lexicon.golds or f in g2p.lexicon.silvers for f in forms):
        return True
    if "'" in lw or '’' in lw:                     # contractions: that's, we'd, there'd
        return True
    parts = re.split(r'-', lw)
    return len(parts) > 1 and all(known(g2p, p) for p in parts if p)

def main():
    from misaki import en, espeak
    P = project.get()
    lines, SAY = script_lines(P)
    g2p = en.G2P(trf=False, british=False, fallback=espeak.EspeakFallback(british=False))
    respelled = set(k.lower() for k in dict(tts.lexicon.SAY, **SAY))
    unknown, homo, nums, eg = collections.Counter(), collections.Counter(), collections.Counter(), {}
    for text in lines:
        _, toks = g2p(tts.spoken(text, SAY))
        for t in toks:
            w = t.text
            lw = w.lower()
            if lw in respelled or not t.phonemes:
                continue
            if re.fullmatch(r"[A-Za-z][A-Za-z'’-]*", w) and not known(g2p, w):
                unknown[(w, t.phonemes)] += 1; eg.setdefault((w, t.phonemes), text)
            if lw in HOMOGRAPHS:
                homo[(lw, t.phonemes)] += 1; eg.setdefault(('h', lw, t.phonemes), []).append(text)
        for n in re.findall(r'\b\d[\d,.]*%?|\b[A-Z]{2,}\d*\b', text):
            nums[n.rstrip('.,')] += 1
    print(f'{len(lines)} lines\n\nunknown to misaki (phonemes are a guess; respell in SAY if wrong):')
    for (w, ph), c in sorted(unknown.items(), key=lambda x: -x[1]):
        print(f'  {w:22s} /{ph}/  x{c}')
    print('\nhomographs (check the reading fits each sentence):')
    for (w, ph), c in sorted(homo.items()):
        print(f'  {w:12s} /{ph}/  x{c}')
        for x in list(dict.fromkeys(eg[('h', w, ph)]))[:3]:
            m = re.search(rf'\b{w}\b', x, re.I)
            i = m.start() if m else 0
            print(f'      ...{x[max(0, i - 40):i + 40]}...')
    print('\nnumbers and acronyms:\n  ' + ', '.join(f'{n} x{c}' for n, c in nums.most_common()))
