"""Synthesize every narration line with Kokoro-82M, then verify each clip with Whisper.

  python -m aiglainer tts            # synthesize (cached) + verify
Writes <project>/cache/<hash>.wav (24 kHz mono) and <project>/lines.json:
  [{scene, i, v, text, file, dur, heard, wer}, ...]
Clips are cached by (voice, speed, spoken text), so editing one line only re-synthesizes that line; another backend or model
also goes in the key (engine()), and each new clip gets cache/<clip>.json saying what made it (provenance()).
Exits non-zero if any line's word error rate exceeds MAX_WER, so a mispronunciation can't slip through.

Pacing for videos and shorts (opt-in): narration.py may set PACE, e.g.
  PACE = dict(sentence=0.4, question=0.35, gap=0.5)
Kokoro barely pauses inside a line, so "Case closed? Not quite." comes out in one breath. With PACE each line is voiced
sentence by sentence (podcast.sentences) and joined back into ONE clip with `sentence` seconds of rest between them,
plus `question` more after a sentence ending in "?"; `gap` replaces narrated.GAP (silence between lines). A line is
still one file, so timing, captions and checks downstream are unchanged. Without PACE nothing changes.
"""
import hashlib, json, os, re, sys
import numpy as np
from . import project, lexicon, hosts, backend

MAX_WER = 0.12
WHISPER = 'mlx-community/whisper-large-v3-turbo'
KOKORO = 'mlx-community/Kokoro-82M-bf16'

def kokoro_voice(spec):
    """What to hand Kokoro for a voice: the id itself, or for a blend ('af_bella:0.7,af_nicole:0.3') the path of a
    voice file mixed from Kokoro's own, made once under ~/.cache/aiglainer/voices (a .safetensors for MLX, a .pt for
    PyTorch Kokoro: see backend.py). Clips stay cached by the spec."""
    if ',' not in spec and ':' not in spec:
        return spec
    from huggingface_hub import hf_hub_download
    stem = os.path.join(os.path.expanduser('~/.cache/aiglainer/voices'), hashlib.sha1(spec.encode()).hexdigest()[:16])
    os.makedirs(os.path.dirname(stem), exist_ok=True)
    if backend.name() == 'mlx':
        out = stem + '.safetensors'
        if not os.path.exists(out):
            import mlx.core as mx
            packs = [(mx.load(hf_hub_download(KOKORO, f'voices/{v}.safetensors'))['voice'], w) for v, w in hosts.mix(spec)]
            mixed = sum(w * p.astype(mx.float32) for p, w in packs).astype(packs[0][0].dtype)
            mx.save_safetensors(out, {'voice': mixed})
        return out
    out = stem + '.pt'
    if not os.path.exists(out):
        import torch
        packs = [(torch.load(hf_hub_download(backend.TORCH_KOKORO, f'voices/{v}.pt'), weights_only=True), w) for v, w in hosts.mix(spec)]
        mixed = sum(w * p.float() for p, w in packs).to(packs[0][0].dtype)
        torch.save(mixed, out)
    return out

def engine():
    """What goes in front of a clip's cache key besides voice, speed and text: nothing for the default engine (Kokoro-82M on
    MLX), so every clip cached so far keeps its name and published pieces never re-voice; the backend and model otherwise, so
    clips from another backend or model can't be mistaken for these. Library versions are not in the key (an update would
    re-voice everything, and Kokoro varies run to run); provenance() records them next to each new clip instead."""
    if backend.name() == 'mlx' and backend.MLX_KOKORO == KOKORO:
        return ''
    return f'{backend.name()}:{backend.MLX_KOKORO if backend.name() == "mlx" else backend.TORCH_KOKORO}|'

def provenance(wav, **what):
    """cache/<clip>.json beside a newly synthesized clip: what made it (text, voice, speed, backend, model, library versions)."""
    from importlib import metadata
    vers = {}
    for pkg in ('mlx-audio', 'mlx', 'kokoro', 'misaki'):
        try:
            vers[pkg] = metadata.version(pkg)
        except metadata.PackageNotFoundError:
            pass
    model = backend.MLX_KOKORO if backend.name() == 'mlx' else backend.TORCH_KOKORO
    json.dump(dict(what, backend=backend.name(), model=model, versions=vers), open(wav[:-4] + '.json', 'w'), indent=1)

def spoken(text, SAY):
    """What Kokoro is given: the project's SAY over the shared lexicon, in one pass (a replacement is never re-scanned)."""
    say = dict(lexicon.SAY, **SAY)
    if not say:
        return text
    pat = '|'.join(rf'\b{re.escape(k)}\b' for k in sorted(say, key=len, reverse=True))
    return re.sub(pat, lambda m: say[m.group(0)], text)

def heard_as_written(s):
    for pat, rep in lexicon.HEARD.items():
        s = re.sub(pat, rep, s, flags=re.I)
    return s

ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()

def say_int(n):
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ('' if n % 10 == 0 else ' ' + ONES[n % 10])
    return say_int(n // 100) + ' hundred' + ('' if n % 100 == 0 else ' ' + say_int(n % 100))

def say_numbers(s):
    """Whisper writes digits; the script spells them. Spell digits out so both compare alike."""
    s = re.sub(r'(\d+)%', r'\1 percent', s)
    s = re.sub(r'(\d*)\.(\d+)', lambda m: (say_int(int(m.group(1))) + ' ' if m.group(1) else '') + 'point ' + ' '.join(ONES[int(d)] for d in m.group(2)), s)
    s = re.sub(r'\d+', lambda m: say_int(int(m.group(0))), s)
    return s.replace('zero point', 'point')

def words(s):
    s = say_numbers(s.lower().replace('’', "'").replace('-', ' '))
    return re.sub(r'[^a-z ]', ' ', s.replace("'", '')).split()

def wer(ref, hyp):
    r, h = words(ref), words(heard_as_written(hyp))
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (r[i - 1] != h[j - 1]))
    return d[-1] / max(1, len(r))

def main():
    P = project.get()
    N = P.narration()
    lines = []
    pace = getattr(N, 'PACE', None) or {}
    if 'sentence' in pace:
        from .podcast import sentences
    for sc in N.SCENES:
        for i, (v, text) in enumerate(sc['beats']):
            l = dict(scene=sc.get('id', sc['scene']), i=i, v=v, text=text, say=spoken(text, getattr(N, 'SAY', {})))
            if 'sentence' in pace:
                parts = sentences(text)
                if len(parts) > 1:
                    l['parts'] = [spoken(x, getattr(N, 'SAY', {})) for x in parts]
                    l['pace'] = (pace['sentence'], pace.get('question', 0.0))
            lines.append(l)
    voice = N.VOICE
    if voice in hosts.HOSTS:                     # a host's key ('bella') rather than a raw Kokoro voice id
        h = hosts.get(voice)
        voice, speed, lang = h['voice'], getattr(N, 'SPEED', h['speed']), getattr(N, 'LANG', h['lang'])
    else:
        speed, lang = N.SPEED, N.LANG
    bad = synthesize(P, lines, voice, speed, lang)
    if not bad and P.KIND == 'short':
        from . import short
        short.word_times(P, lines)
    sys.exit(1 if bad else 0)

def paced_clip(P, parts, pace, voice, speed, lang):
    """PACE: voice each sentence on its own (cached as cache/s-<hash>.wav) and join them with rests: `sentence` seconds,
    plus `question` after a '?'. Inner edges lose Kokoro's silence; the first clip keeps its lead-in and the last its
    tail, so the line sits in the cut like an unpaced one."""
    import soundfile as sf
    sent, quest = pace
    clips, sr = [], 24000
    for x in parts:
        f = P.path(os.path.join('cache', 's-' + hashlib.sha1(f'{engine()}{voice}|{speed}|{x}'.encode()).hexdigest()[:16] + '.wav'))
        if os.path.exists(f):
            a, sr = sf.read(f)
        else:
            a, sr = backend.synth(x, kokoro_voice(voice), speed, lang)
            sf.write(f, a, sr)
            provenance(f, text=x, voice=voice, speed=speed, lang=lang)
        clips.append(np.asarray(a, np.float32))
    out = []
    for j, a in enumerate(clips):
        on = np.flatnonzero(np.abs(a) > np.abs(a).max() * 10 ** (-42 / 20)) if len(a) else []
        lo = 0 if j == 0 or not len(on) else max(0, on[0] - int(0.03 * sr))
        hi = len(a) if j == len(clips) - 1 or not len(on) else on[-1] + int(0.10 * sr)
        out.append(a[lo:hi])
        if j < len(clips) - 1:
            rest = sent + (quest if parts[j].rstrip(' "\u201d\u2019)').endswith('?') else 0.0)
            out.append(np.zeros(int(rest * sr), np.float32))
    return np.concatenate(out), sr

def synthesize(P, lines, voice, speed, lang):
    """Synthesize (cached) and Whisper-check lines in place, write <project>/lines.json, return the number flagged.
    Each line is a dict with scene, i, text and say; a line may carry its own 'voice', 'speed' and 'lang'
    (another host)."""
    import soundfile as sf
    os.makedirs(P.cache, exist_ok=True)
    os.environ.setdefault('TOKENIZERS_PARALLELISM', 'false')
    for l in lines:
        v, sp, lg = l.pop('voice', voice), l.pop('speed', speed), l.pop('lang', lang)
        if 'parts' in l:      # PACE: one clip built from sentence clips with rests between (see the docstring)
            key = hashlib.sha1(f'{engine()}{v}|{sp}|{"||".join(l["parts"])}|{l["pace"]}'.encode()).hexdigest()[:16]
        else:
            key = hashlib.sha1(f'{engine()}{v}|{sp}|{l["say"]}'.encode()).hexdigest()[:16]
        l['file'] = os.path.join('cache', key + '.wav')
        l['_voice'] = (v, sp, lg)
    todo = [l for l in lines if not os.path.exists(P.path(l['file']))]
    if todo:
        for l in todo:
            if 'parts' in l:
                audio, sr = paced_clip(P, l['parts'], l['pace'], *l['_voice'])
            else:
                audio, sr = backend.synth(l['say'], kokoro_voice(l['_voice'][0]), l['_voice'][1], l['_voice'][2])
            sf.write(P.path(l['file']), audio, sr)
            provenance(P.path(l['file']), text=l['say'], voice=l['_voice'][0], speed=l['_voice'][1], lang=l['_voice'][2])
            print(f"  synthesized {l['scene']}[{l['i']}]")
    for l in lines:
        if l['_voice'][0] != voice:
            l['voice'] = l['_voice'][0]
        del l['_voice']
        l.pop('parts', None)
        if l.pop('pace', None) is not None:
            l['paced'] = True
    # clips are named by content, so a transcript from the previous run is still valid for the same file
    prev = {}
    if os.path.exists(P.path('lines.json')):
        prev = {l['file']: l.get('heard') for l in json.load(open(P.path('lines.json')))}
    bad = 0
    for l in lines:
        a, sr = sf.read(P.path(l['file']))
        l['dur'] = round(len(a) / sr, 3)
        l['heard'] = prev.get(l['file']) or backend.transcribe(P.path(l['file']))['text'].strip()
        l['wer'] = round(wer(l['text'], l['heard']), 3)
        flag = '  <-- CHECK' if l['wer'] > MAX_WER else ''
        bad += bool(flag)
        print(f"{l['scene']:>14s}[{l['i']}] {l['dur']:5.2f}s wer {l['wer']:.2f}  {l['heard']}{flag}")
    json.dump(lines, open(P.path('lines.json'), 'w'), indent=1)
    total = sum(l['dur'] for l in lines)
    print(f'{len(lines)} lines, {total:.1f}s of speech, {bad} flagged')
    return bad
