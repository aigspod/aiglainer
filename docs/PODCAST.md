# Making a podcast episode

An episode is a project with `KIND = 'podcast'` in `project.py` and a script in `episode.py`. `make P=<topic>/<kind>/<name>` then
synthesizes and checks every line, mixes, masters to −16 LUFS and writes `out/podcast/`: the MP3 (with chapters),
`transcript.md`, `captions.srt`, `show_notes.txt`. It ends with a line-by-line Whisper check of the final mix.
`projects/lawful/pods/episode/` is the reference episode; `lawful/pods/solo` and `lawful/pods/duo` are 3-minute pilots.
`MUSIC = dict(style='daylight')` in `project.py` picks the theme, outro and `BED` music from the score styles (see
docs/WORKFLOW.md, **Music**); stings and chimes keep the original pads.

## The script

```python
HOSTS = {'H': 'bella'}              # role -> host in aiglainer/hosts.py
SEGMENTS = [
    dict(title='Cold open', music=None, lines=[
        ('H', "Here's a puzzle."),
        ('H', 'So, did it learn the physics?', 0.6),        # third item: the pause before the line, seconds
    ]),
    dict(title='Welcome', music='theme', lines=[...]),     # 'theme' | 'sting' | None, played before the segment
    dict(title='Step one', music='sting', lines=[
        ...,
        ('~', 'chime'),                                     # the cue that announces a question for the room
        ('H?', 'Question for the room. ...'),               # '?' lists it in the show notes too
    ]),
]
```

- **Hosts are roles.** Lines belong to `'H'` (and `'C'` for a co-host), never to a person. `HOSTS = {'H': 'michael'}`
  re-voices the episode; a line says the host's name only as `{H}`. Hosts live in `aiglainer/hosts.py` (voice,
  name, accent, speed); audition new ones with `make voices`.
- **Pronunciation is shared.** `aiglainer/lexicon.py` teaches every host words Kokoro gets wrong ("aigs" is said
  "aygs", rhyming with "plagues"; never spelled out) and tells the Whisper check what it will hear instead. Add an
  episode-only respelling to `SAY` in `episode.py`.
- **Show notes** come from `DESCRIPTION` in `project.py`: `{chapters}`, `{questions}` and `{voice}` are filled in.
- **An episode's own sound motif** (opt-in): `CUES = {'nudge': (length, overlap, fn)}` in `episode.py`, where
  `fn(seconds)` returns a stereo `(n, 2)` array at `aiglainer.audio.SR` with its own envelope; `('~', 'nudge')` then
  plays it like the chime. Use it when a sound can carry an idea the ear would otherwise need a picture for
  (`climflow/pods/episode`: a pluck on the left and its echo on the right for "poke here, listen there"). Keep it
  short, quiet and away from word onsets. Episodes without `CUES` are unchanged (checked byte for byte on
  `reroute/pods/episode`).

## Pacing: natural flow, not inserted silence

**Being tried on episode 31 (Nov 26, 2026): a mix of episodes 28 and 29.** `PACE` *without* its `sentence` key (lines are voiced whole, as in episode 28), slightly longer gaps and a few rests at real turns (from 29):

```python
SPEED = 0.96
PACE = dict(same=0.5, turn=0.3, segment=1.3, question=0.35, rest=0.9)   # no 'sentence'
```

The owner thought episode 29 "wasn't too bad" and episode 30 "obviously off sync"; both used the same settings, so the per-sentence splitting under longer sentences (30) is the suspect. Settle it by ear with the A/B in `projects/audit/pods/ab*`, then update this section. The fallback is the episode 28 layout: Kokoro voices each line whole, so its intonation
carries across sentences the way a speaker's does, and the engine's short gaps (0.38 s between lines, 0.9 s at a
segment) sit where the script breaks lines.

```python
HOSTS = {'H': 'bella-nicole-heart'} # Bella 85 / Nicole 10 / Heart 5 (owner's pick, Nov 17, 2026); 'michael-onyx' for Michael
                                    # 'bella-vox' / 'michael-vox': the same voices via VoxCPM2 (in the lineup)
# no SPEED, no PACE
```

**Why (Nov 26, 2026):** episodes 29 and 30 used `PACE` (each sentence voiced on its own, 0.45 s after every one, 1.2 s
rests, `SPEED = 0.92`). Listeners said the pauses made those episodes *more* distracting: "way less human and more
robotic", with pauses that were "very unnatural" and confusing. The same rest after every sentence is metronomic, and
voicing sentences separately resets the intonation each time, so every sentence sounds like a fresh announcement.
Measured from placements.json: episode 28 ran 160 wpm overall (93% speech, line gaps median 0.39 s, six over 1 s);
episodes 29 and 30 ran 132 and 139 wpm (85 to 87% speech, more than 20 gaps over 1 s, plus the sentence rests inside lines).

**Episode 28 felt rushed, though (172 wpm while speaking).** Fix that in the script, not with silence:

- **Fewer words**, not slower audio: budget ~150 to 160 wpm of finished audio (~3,300 words for 21 minutes).
- **Break lines where a person would breathe**: one thought per line, so the 0.38 s gaps fall at natural places.
  Commas and dashes inside a line give Kokoro's own short pauses, which sound natural because the model makes them.
- **Hand-placed pauses only at real moments**: a line's third element (`('H', 'text', 0.9)`) after a question to the
  listener or before the one big reveal of a segment. A handful per episode, of varied length, never on a rule.
- **`PACE` stays in the engine** as an opt-in, but don't use it on podcasts without a fresh A/B the owner approves.

Before building a whole episode, A/B the cold open (no `PACE` against any new humanizing tweak) and let the owner
listen; judge the way a listener would, not by the numbers.

## A story, told to one listener

A single host holds attention the way a good radio storyteller does: a story with somewhere to go, told to one
person, unhurried, in a voice that's at ease. Practitioners agree on a few things: a solo show without a firm arc
sounds ranty or unstructured; pauses are a production choice, not dead air, and give time to reflect and build
tension; and you write as if speaking to one listener wearing headphones.

- **A spine, not a list of sections.** Open on a scene or a puzzle (a model that forecasts perfectly and still
  doesn't know what's going on). Say what's at stake, follow one question through the paper, give the turn (the
  surprise), then the payoff and what it means for us. Each segment answers the question the last one raised.
- **One listener.** "You", not "listeners". "Imagine you're…" for thought experiments. Contractions. Short sentences
  with the occasional long one; one idea each.
- **Room at the turns.** A question to the listener or a big reveal may get a hand-placed pause; everything else flows.
- **Ease and honesty.** Admit what's unclear, say what's surprising, keep asides warm and brief. The host is a
  synthetic voice: no invented personal anecdotes ("when I was a student…"). Stories come from the paper itself,
  how the authors set up their problem, the history of the idea, or "imagine…" scenarios.
- **Budget ~150–160 words per minute** of finished audio (pauses and music included): ~3,300 words for 21 minutes.

## Writing for the ear

Listeners can't rewind or see a figure, and the voice reads literally, with no emphasis or emotion of its own.

- **Hook in the first 30 seconds.** Open on the puzzle, not the title.
- **Say where we're going, then signpost the logic at each turn**: what we now know, what's open, why the next step
  follows (not just "Now, step two"). Recap after any dense stretch ("Quick recap."), and recap the whole thing at
  the end.
- **Short sentences, one idea each.** Follow a long sentence with a short one. Everyday words; give the idea
  before its name, keep only the few names you need, and reuse the same word afterwards.
- **Emphasis comes from wording**: a short sentence on its own ("They're not."), a pause before a reveal
  (`, 0.6`), repetition of the key three words.
- **Sound like a person.** Normal transitions ("Okay.", "Here's the catch.", "Now, the physics."), the occasional
  aside and opinion ("Now the part I like most"), and admitting what's unclear.
- **No visuals.** Never "as you can see", "look at", or a curve, grid or shaded area described by its shape: say
  what it means, in time and experience ("mistakes the model makes along the way but outgrows"). Spell out numbers
  and symbols, one number per breath, rounded, with a scale and a baseline; never a list of decimals.
- **Context first** ([CONTEXT.md](CONTEXT.md)): the problem before the paper, the foundation from scratch (no
  "sequel"), concept before label, ~3-4 technical terms, only verdict-changing caveats aloud, a mid-show reset in a
  two-act episode. Write the podcast from the topic notes, never by adapting a video script.
- **Questions for the room** go at the ends of sections, never mid-explanation, and stay brief: evidence on embedded
  reflection prompts is mixed, and they can break the flow (Menon et al. 2025). Repeat them all in the wrap-up.
- **Budget ~150–160 words per minute** (see Pacing above).

## Review before building

Have the script reviewed before synthesizing. First the **cold-reader pass** ([CONTEXT.md](CONTEXT.md)): a fresh agent
given only the script, playing a newcomer who can't see or rewind, stopping at ~220 and ~450 words to say what the
piece is about; revise once. Then one adversarial reviewer checks every claim against the source (numbers, hedges the
source makes, simplifications that become false); fix by simplifying, not by stacking qualifiers. The ear reviewer
also checks:

- Is there a hook in the first 30 seconds, and one question carried through to a payoff?
- Does it talk to one listener ("you"), with no invented personal anecdotes?
- Do pauses sit only where a person would naturally pause, with nothing metronomic?
- Words per minute: ~150 to 160 of finished audio. Then listen to the whole episode once: nobody has heard it until a person has.

Sources: [Wistia: how to write a podcast script](https://wistia.com/blog/podcasting-part-2-how-to-write-a-script-with-jay-acunzo),
[NPR: writing a script in your own voice](https://www.npr.org/2023/02/17/1156597697/how-to-write-script-speech-podcast-voice),
[UF/IFAS: writing for broadcast](https://edis.ifas.ufl.edu/publication/wc193),
[helloaudio: structure for retention](https://helloaudio.fm/podcast-structure/),
[Menon et al. 2025, reflection prompts in AI-generated podcasts](https://arxiv.org/abs/2508.04787),
[Message Heard: solocasts](https://messageheard.com/mediahub/tag/Solocast),
[CMB: radio shows need more pauses](https://cmbonline.org/on-air/radio-shows-need-more-pauses/),
[CBC Doc Project: 16 tips for writing for radio](https://www.cbc.ca/radio/docproject/blog/the-craft-of-writing-for-radio-16-tips-from-a-veteran-script-writer-1.3562474),
[ArtsHub: creating intimacy in an audio story](https://www.artshub.co.uk/news/features/how-do-we-create-intimacy-in-an-audio-story-259145-1290957/).
