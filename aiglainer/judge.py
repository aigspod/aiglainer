"""Ask Gemini (through the `agy` CLI) which of two narrations has more natural pauses and pacing. A dev tool, never in a build.

  make judge A=old.wav B=new.wav [START_A=s START_B=s] [DUR=60]     # if agy is available; otherwise it says so and skips
  python -m aiglainer judge A B [--start-a S] [--start-b S] [--dur D] [--model M]

Both clips are cut to the same length (give START_A/START_B so they cover the same words), mixed to mono 16 kHz, loudness-matched,
and any silence over 2 s (a music sting's gap in a dry stem) is shortened to 1.5 s. They get random file names, so the name can't
give the answer away, and the question is asked in both orders with TIE allowed:

  firm      the same winner in both orders: worth acting on, after a listen
  lean      one win and one TIE
  tie       TIE both times: the judge hears no clear difference
  split     a different winner in each order: position bias, ignore

Calibrated Dec 6, 2026 against listener feedback on episodes 28-31: it always tells human narration from ours, and it ranked the episodes
listeners disliked (29, 30) below 28 and 31; it cannot separate close variants, and on identical clips without TIE it invents
reasons. So treat its reasons as timestamps to go and listen to. The owner's ears decide. Every open audio model we tried
(Music Flamingo, Qwen3-Omni and others) failed the same calibration.

Sends the two clips to Google through agy (logged in as the owner): only ever pass our own narration or public-domain audio.
"""
import argparse, os, random, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import soundfile as sf

MODEL = 'gemini-4-hydrogen-high'
SR = 16000
QUESTION = ("You will hear two narration clips, A and B. Considering only the pauses and pacing (where the pauses fall, how long they "
            "are, the rhythm and flow between phrases and sentences), not voice timbre, content or recording quality: does one clip "
            "have clearly more natural, human-like pauses and pacing? If the difference is small or you are unsure, answer TIE. "
            "Reply in exactly this form: WINNER: A, B or TIE | REASON: <one line>")
NOTE = (" Read the audio file(s) directly as audio input with your file-reading tool; do not run shell commands, transcription "
        "software or any analysis code. Output only the requested line.")

def prepare(src, start, dur, dst):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', str(start), '-t', str(dur + 20), '-i', src, '-ac', '1',
                          '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).copy()
    f = int(0.02 * SR)
    db = 20 * np.log10(np.sqrt(np.mean(a[:len(a) // f * f].reshape(-1, f) ** 2, 1)) + 1e-12)
    quiet = db < np.percentile(db, 90) - 40
    out, i, keep = [], 0, int(0.75 / 0.02)
    while i < len(quiet):
        j = i
        while j < len(quiet) and quiet[j] == quiet[i]:
            j += 1
        if quiet[i] and (j - i) * 0.02 > 2.0:              # shorten long silences to 1.5 s
            out += [a[i * f:(i + keep) * f], a[(j - keep) * f:j * f]]
        else:
            out.append(a[i * f:j * f])
        i = j
    y = np.concatenate(out)[:int(dur * SR)]
    n = int(0.3 * SR)
    y[-n:] *= np.linspace(1, 0, n)
    tmp = dst + '.raw.wav'
    sf.write(tmp, y, SR)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', tmp, '-af', 'loudnorm=I=-20:TP=-2', '-ar', str(SR), '-ac', '1', dst],
                   check=True)
    os.remove(tmp)

def ask(model, a, b):
    r = subprocess.run(['agy', '--model', model, '-p', f'Clip A: {a}\nClip B: {b}\n\n{QUESTION}{NOTE}'],
                       capture_output=True, text=True, timeout=900)
    m = re.search(r'WINNER:\s*(A|B|TIE)\s*\|\s*REASON:\s*(.*)', r.stdout, re.I)
    if not m:
        return None, (r.stdout.strip() or r.stderr.strip())[-300:]
    return m.group(1).upper(), m.group(2).strip()

def main(argv=None):
    ap = argparse.ArgumentParser(prog='python -m aiglainer judge', description=__doc__.split('\n')[0])
    ap.add_argument('a'); ap.add_argument('b')
    ap.add_argument('--start-a', type=float, default=0); ap.add_argument('--start-b', type=float, default=0)
    ap.add_argument('--dur', type=float, default=60); ap.add_argument('--model', default=MODEL)
    o = ap.parse_args(argv)
    if subprocess.run(['which', 'agy'], capture_output=True).returncode:
        print('judge: the agy CLI is not available here, so no Gemini check; listen instead.')
        return 0
    with tempfile.TemporaryDirectory() as d:
        na, nb = (os.path.join(d, f'rec{n}.wav') for n in random.sample(range(100, 999), 2))
        prepare(o.a, o.start_a, o.dur, na)
        prepare(o.b, o.start_b, o.dur, nb)
        with ThreadPoolExecutor(2) as ex:
            (w1, r1), (w2, r2) = ex.map(lambda p: ask(o.model, *p), [(na, nb), (nb, na)])
    # map each answer back to the files: in the second call A and B were swapped
    pick1 = {'A': 'A', 'B': 'B', 'TIE': 'TIE'}.get(w1)
    pick2 = {'A': 'B', 'B': 'A', 'TIE': 'TIE'}.get(w2)
    picks = [p for p in (pick1, pick2) if p in ('A', 'B')]
    if None in (pick1, pick2):
        verdict = 'no answer (is agy logged in? skip the check if not)'
    elif pick1 == pick2 == 'TIE':
        verdict = 'tie'
    elif len(picks) == 2 and picks[0] == picks[1]:
        verdict = f'{picks[0]} firm'
    elif len(picks) == 1:
        verdict = f'{picks[0]} lean'
    else:
        verdict = 'split (position bias: ignore)'
    print(f'A = {o.a}\nB = {o.b}\n')
    print(f'  A first: {pick1 or "?":4s} {r1}')
    print(f'  B first: {pick2 or "?":4s} {r2}')
    print(f'\nverdict: {verdict}')

if __name__ == '__main__':
    main()
