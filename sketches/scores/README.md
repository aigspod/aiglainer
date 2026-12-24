# Score sketches

Five standalone score prototypes, each after a piece of music the aigs pod loves. Each is now a score style in the
engine (`aiglainer/scores.py`), picked with `MUSIC = dict(style='encore')` like `night` and `dawn`; these 60-second
versions stay as the reference for how each should sound.
Everything here is original material (chords, melodies, voicings) written in the spirit of the pieces, not copied
from them; the recordings themselves are under copyright and must not be used.

| sketch | after | what it is |
|---|---|---|
| `daylight` | Max Richter, *On the Nature of Daylight* | strings over a descending lament bass in E minor (Em - D - Cmaj7 - B, Am7 - Em/G - Cmaj7 - B - Em), 6.6 s a chord, no pulse; violas, then violins join, a soft piano figure moves through the chords, a singing line rises from the second pass. Sad but warm, not spooky: no semitone clusters, the major dominant pulls home |
| `encore` | Keith Jarrett, Encore from Tokyo (*Sun Bear Concerts*, 1976) | soft solo piano, 60 bpm, E minor: a four-bar descending ground (E-D-C-B) played three times as variations, the left hand gently pulsing in eighths, a mid-register melody just behind the beat, one note lifting the third pass (C#m7b5), time loosening into a quiet coda and a rolled Em |
| `analog` | Martin Roth, *An Analog Guy in a Digital World* | mellow piano house, 106 bpm, A minor (Am9 - Fmaj9 - Dm9 - Em7, two bars each): pads and electric piano, a soft kick with a gentle pump from bar 4, bass, hats and shaker from bar 8, an acoustic piano hook from bar 12 to 24, then the beat drops away over tape hiss |

| `silencia` | Hammock, *Silencia* (2019) | serene, D major (Dadd9 - A/C# - Bm7add11 - Gmaj9, 7.5 s each): swelling processed-guitar pads (no pick, volume swells, chorus, an octave shimmer), a cello line forward from the third chord, a few soft piano notes far back, a long dark hall |
| `mysterium` | Hammock, *Mysterium* (2017) | solemn, B minor to D major (Bm - Gmaj7 - D/F# - Em9 - Bm - Gmaj7 - Asus2 - D, 8 s each): low strings, a wordless choir opening from a hushed "oo" to an "ah" at the swell, guitar haze above, violins rising into a final D major, the glimmer of hope |

(`hammock.py` holds both; it borrows the cello from `daylight.py` and the soft piano from `tracks.py`.)

Three more after Max Richter, *nor earth, nor boundless sea* (*Sleep*, 2015), in `sleep.py`. The title is the first
line of Shakespeare's Sonnet 65, and all three follow the poem: fourteen phrases, one per line, each two shorter
notes leading into a long one (the line resting on its last word), played legato and woven into the strings.
The strings swell and breathe: each line grows towards its middle and eases off (brighter as it grows, like more
bow), riding a larger arc that builds to each quatrain's third line.
Lines 1-8 sigh downwards in D minor, coloured by major sevenths and ninths (Dm - Dm/C - Bbmaj7 - Am7,
Gm9 - Fmaj7 - Bbmaj9 - Am7); lines 9-12 ("O fearful meditation!", four questions) repeat notes and climb, and line 12
hangs on Am7; the couplet ("in black ink my love may still shine bright") turns to F major, then the loop falls back
to D minor (the hope is fragile). The strings thin to near-silence at each quatrain's end; the room is close, not a
hall. Strings in front throughout. Not yet engine styles.

The phrase began as a spoken "ta... ta... taaah" (two short, separated notes, then a long one); heard against
everything else it sounded odd, so it is now legato and quieter, and the swelling strings carry the piece.

| sketch | after | what it is |
|---|---|---|
| `boundless` | the main bed | 8 s a line: cellos and basses, then violas and violins; the phrases on cellos for the first quatrain, then violins; a piano note in the gap of every other line in the busy middle |
| `sonnet` | the soprano | 8 s a line: hushed strings and a soft organ; one wordless soprano sings the phrases (violins take them on alternate sonnets at a video's quiet edges) |
| `brass` | the stillest | 11 s a line, low strings crossfading slowly, the phrases soft and low on cellos, one solo-violin A held high across everything (it sits in every chord) |

These are the first sketches with **real string samples**: violin, viola and cello sections, solo violin and
contrabass from the Versilian Studios Chamber Orchestra 2 Community Edition (VSCO 2 CE) by Sam Gossner / Versilian
Studios, released under CC0 1.0 (https://github.com/sgossner/VSCO-2-CE; credit given here as its readme asks).
Until Dec 24, 2026 the pitch index had four samples an octave or more out, which doubled some viola and cello notes an
octave low in all three sketches. The owner heard them before and after, and approved the fix; renders in `out/` from before
that date still have the old notes. No published piece uses these samples.
`aiglainer/samples.py` (once a file here) fetches each note as it's needed into `~/.cache/aiglainer/vsco2ce/`, lists every
sample's pitch (the filenames' octave numbers don't follow one convention), and plays any note at any length by
repitching the nearest sample and looping its sustain with crossfades. The soprano and organ are still synthesized
(no free soprano samples), as is the piano.

Checked with `make listen` (Music Flamingo), against what it says about the recording (heard in five stretches
across its 19 minutes; the recording itself is never used or kept here). It hears the recording as D minor, minor
harmony lit by major sevenths and sixths, a phrase of "2 short and 2 long" notes (short ~0.5 s, long ~1.5 s, rests
0.5-1.5 s), near-silences, slow chords, minimal vibrato, a close and intimate sound; melancholic, contemplative.
It calls the recording's strings "synth pads" too, so its "synth" verdicts on slow strings mean little.
How the sketches got there:

- synthesized strings: heard as "synthesizers"; `sonnet` "dark, unsettling"
- sampled strings: "real acoustic strings", "mellow, peaceful", B-flat minor; phrase "short, long"
- quicker phrase, D minor, brighter chords, breaths at quatrain ends, close room, the bed blending two samples a note
  (their vibratos don't line up, so together they waver less): "minimal vibrato", "close, intimate", D minor,
  "melancholic, somber, reflective", "silences", phrase "2 short and 2 long ... held ~1.5 s, a rest of ~0.5 s"
- legato phrase, swelling strings: "the strings swell and breathe, growing and fading"; the melody "not a distinct,
  foregrounded line but woven into the texture"; D minor; "calm, introspective, melancholic"

It doesn't hear the synthesized soprano as a voice (it misses the recording's piano too), and splits our held note in
two just as it does the recording's, so its rhythm answers are coarse.

## Render

From the repo root (each writes a ~60 s 48 kHz stereo wav; renders are git-ignored):

```sh
pixi run python sketches/scores/daylight.py sketches/scores/out/daylight.wav
pixi run python sketches/scores/tracks.py encore sketches/scores/out/encore.wav
pixi run python sketches/scores/tracks.py analog sketches/scores/out/analog.wav
pixi run python sketches/scores/hammock.py silencia sketches/scores/out/silencia.wav
pixi run python sketches/scores/hammock.py mysterium sketches/scores/out/mysterium.wav
pixi run python sketches/scores/sleep.py boundless sketches/scores/out/boundless.wav    # one whole sonnet (137 s; brass 186 s)
pixi run python sketches/scores/sleep.py sonnet sketches/scores/out/sonnet.wav
pixi run python sketches/scores/sleep.py brass sketches/scores/out/brass.wav
```

`out/` holds the approved renders as `.m4a` (local only).

## How they became engine styles

- `aiglainer/scores.py` loops each sketch to any length: the chord loop repeats, the layers enter as in the sketch,
  and the video's arp window (`arp_on`) drives the moving part (daylight's piano figure, encore's eighth-note left
  hand, analog's hook, silencia's piano, mysterium's violins). Encore keeps its coda for the last three bars.
- Each style renders in its own room, seeds its own generator and is scaled to the RMS of `night` after its reverb,
  so swapping styles keeps the voice/music balance; `build()` and the podcast mix skip their own reverb for them.
- These sketches use `aiglainer.audio`'s shared `rng`, so their renders here can differ slightly from the engine's.
- `tracks.py` has two pianos: `piano` (used by `analog`) and `grand` (used by `encore`), which dulls quickly
  after the strike so held notes don't sound like an organ. If `grand` still isn't convincing, the next step is a
  sampled piano (e.g. Salamander Grand; check its licence first).
- Adding them left existing outputs untouched: `make check P=lawful/videos/explainer` printed `IDENTICAL`, and the night and dawn
  scores and a podcast mix hashed the same before and after.

## `velours.py`: after ROUGGE

Five sketches after ROUGGE's piano-and-voice lullabies (*L'heure du soir - Berceuses pour piano et voix*, 2025), what he
calls "inside music": intimate and nocturnal, the voice a wordless texture (murmurs, and now and then a high, strained
keen) rather than words. Original material (keys, chords, figures, lines), written to what Music Flamingo heard in
four of the EP's tracks: minor-mode loops that rock like a lullaby with no dominant pulling home (i-iv swaying,
i-bVII-bVI circling), soft, heavily pedalled piano in free time over a low foundation, a close voice in reverb and
delay, long swells and real silences. The recordings were only listened to, never used or kept here.

| sketch | after | what it is |
|---|---|---|
| `velours` | the first sketch | C# minor, ~4.5 s a chord (C#m - F#m(add9) - Amaj7 - G#m7, then E - B/D# - C#m(add9) - A(add9)); the murmur from the second pass, the keen over the middle |
| `velours2` | the same, with edits | the voice forward and drier, the mouth opening from 'mm' to 'ah' as it swells, breaths before phrases, a rawer keen that catches near its peak |
| `berceuse` | the i-iv rocking | A minor, Am9 <-> Dm9 every 3.4 s, a flowing rocking arpeggio, the murmur higher, the keen soaring to C6 |
| `cascade` | the circling loops | F# minor, F#m - E - Dmaj7 at 2.4 s, continuous arpeggios, a low murmur across each loop, a 3 s silence, then the keen |
| `nuit` | the silences | E-flat minor, 6.4 s chords, three-note figures, 2.4-3 s rests, the murmur far off in a long echo, one distant keen |

The voice is synthesized (`voice()`): a soft glottal source plus breath noise through vowel formants, pitch that glides
and never sits still, `line()` for portamento and the keen's upward scoop. Music Flamingo hears the murmur as breathy,
wordless humming when asked about the voice, but calls it "string pads" in its general description and has never
picked out the keen (it misses quiet and synthetic voices). The owner liked all five (Nov 14, 2026). Engine styles since Nov 14, 2026
(`aiglainer/scores.py`): `velours` (the `velours2` settings), `berceuse`, `cascade` and `nuit`; the chord loop repeats
to fill any length, the voice renders only where it sings (a ten-minute bed in about a minute), and the keen comes in
only where `arp_on` is up (a video's busy middle, a podcast's theme), so a podcast's bed is piano and murmur.
Usage: `python velours.py velours|velours2|berceuse|cascade|nuit out.wav` (6-8 s each).
