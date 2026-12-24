"""Recorded notes for the scores: string sections, a harp and a concert grand, each file fetched the first time a score
needs it and kept in ~/.cache/aiglainer/ (lamplight needs about 210 MB in all).

  note(inst, midi, dur)     violins, violas, cellos, violin (solo) or bass at any length: the nearest sample, repitched,
                            its sustain looped with crossfades if the note outlasts it; starts on the bow
  harp(midi, dur)           left to ring
  grand(midi, dur, layer)   left to ring
All return stereo at SR; the caller shapes the envelope.

Strings and harp: Versilian Studios Chamber Orchestra 2 Community Edition (Sam Gossner / Versilian Studios), CC0 1.0.
Piano: Salamander Grand Piano V3, a Yamaha C5 recorded by Alexander Holm, who released it to the public domain on
March 4, 2022 (https://rytmenpinne.wordpress.com/sounds-and-such/salamander-grandpiano/) and has said credit isn't needed.
The FLAC copy we fetch predates that and still carries the earlier CC BY 3.0 notice. So: no credit line is required in a piece.

samples.json lists each file with its pitch in fractional MIDI (and the same note bowed harder, where there is one).
VSCO's filenames don't share one octave convention, so the pitches were measured, then checked against the names:
measuring alone had put four files an octave or more out (Dec 24, 2026).
"""
import json, os, urllib.parse, urllib.request
import numpy as np
from .audio import SR

CACHE = os.path.expanduser("~/.cache/aiglainer")
VSCO = ("vsco2ce", "https://raw.githubusercontent.com/sgossner/VSCO-2-CE/440300901dfe9275fd84e0b7763af1f8443ae62e/")
SALAMANDER = ("salamander", "https://raw.githubusercontent.com/sfzinstruments/SalamanderGrandPiano/3382bf9496bba2486f5ab0de55a264d1dfc38404/")
INDEX = json.load(open(os.path.join(os.path.dirname(__file__), "samples.json")))
KEYS = [(12 * o + 12 + k, f"{n}{o}") for o in range(1, 7) for n, k in (("C", 0), ("D#", 3), ("F#", 6), ("A", 9))]
_cache = {}

def _load(source, rel, lead=0.005):
    """A sample at its own rate, from just before it reaches 2% of its peak; downloaded if this machine lacks it."""
    if rel not in _cache:
        import soundfile as sf
        path = os.path.join(CACHE, source[0], rel)
        if not os.path.exists(path):
            os.makedirs(os.path.dirname(path), exist_ok=True)
            part = f"{path}.{os.getpid()}.part"
            try:
                urllib.request.urlretrieve(source[1] + urllib.parse.quote(rel), part)
            except OSError as e:
                raise SystemExit(f"couldn't fetch an instrument sample ({rel}): {e}\nThis music style needs the network the first time it runs.")
            os.replace(part, path)
        x, sr = sf.read(path, always_2d=True)
        a = int(np.argmax(np.abs(x).max(1) > 0.02 * np.abs(x).max()))
        _cache[rel] = (x[max(0, a - int(lead * sr)):], sr)
    return _cache[rel]

def _read(x, pos):
    """Linear interpolation at fractional positions, per channel."""
    i = np.clip(pos.astype(int), 0, len(x) - 2); f = (pos - i)[:, None]
    return x[i] * (1 - f) + x[i + 1] * f

def _ring(x, sr, p, midi, dur):
    step = 2 ** ((midi - p) / 12) * sr / SR
    return _read(x, np.arange(min(int(dur * SR), int((len(x) - 2) / step))) * step)

def note(inst, midi, dur, rank=0, loud=False):
    """`dur` seconds of a bowed note, peak about 1. `rank` 1 takes the second-nearest sample (blend the two to smooth out
    their vibrato); `loud` the same note bowed harder (crossfade the two for a swell that brightens)."""
    e = sorted(INDEX[inst], key=lambda e: abs(e[0] - midi))[rank]
    p, rel = e[2:] if loud and len(e) > 2 else e[:2]
    x, sr = _load(VSCO, rel)
    step = 2 ** ((midi - p) / 12) * sr / SR                 # source samples per output sample
    n = int(dur * SR)
    need = int(n * step) + 2
    b = len(x) - int(0.4 * sr)                              # leave out the release tail
    if need > b:                                            # loop the sustain (from 1.5 s), crossfading each seam
        a, xf = int(1.5 * sr), int(0.8 * sr)
        g = np.sin(np.linspace(0, np.pi / 2, xf))[:, None]  # equal power
        src = x[:b].copy()
        while len(src) < need:
            nxt = x[a:b]
            src = np.concatenate([src[:-xf], src[-xf:] * g[::-1] + nxt[:xf] * g, nxt[xf:]])
        x = src
    return _read(x, np.arange(n) * step) / (np.abs(x).max() + 1e-9)

def harp(midi, dur):
    p, rel = min(INDEX["harp"], key=lambda e: abs(e[0] - midi))
    x, sr = _load(VSCO, rel)
    return _ring(x, sr, p, midi, dur) / (np.abs(x).max() + 1e-9)

def grand(midi, dur, layer=6):
    """`layer` is 1-16, soft to loud; levels are left as recorded."""
    p, name = min(KEYS, key=lambda e: abs(e[0] - midi))
    x, sr = _load(SALAMANDER, f"Samples/{name}v{layer}.flac", 0.004)
    return _ring(x, sr, p, midi, dur)
