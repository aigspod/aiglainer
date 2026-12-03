"""Causal collapse in autoregressive AI emulators: a single-host audio episode (an aigs pod extra; see the topic's
AGENTS.md). Script in episode.py; build with: make P=collapse/pods/episode"""
KIND = 'podcast'
TITLE = 'Warm the Ocean. Does the AI Notice?'
OUTPUT_NAME = 'Collapse_pod.mp3'
SHOW = 'causal collapse · an explainer'   # ID3 album; an extra must not use the pod's show name
ARTIST = 'mahf708'
SUMMARY = ('Causal collapse in autoregressive AI emulators of the coupled Earth system (Barnes, Howard and McKinnon): how an '
           'AI can forecast beautifully and barely respond to the ocean it was given, why tidy fixes fail, and what '
           'rolling dice with the ocean repairs and breaks. An unofficial explainer.')
BED = 0                     # talk on silence; music only in the theme, stings and outro
MUSIC = dict(style='daylight', duck_db=9, duck_ramp=1.2)

DESCRIPTION = """Warm the Ocean. Does the AI Notice? An unofficial explainer of "Causal collapse in autoregressive AI emulators of the coupled Earth system".

AI models can now play the part of the Earth's atmosphere, fast enough that scientists would love to use them as a laboratory: warm the ocean, and watch what the air does. A new preprint shows how such a model can forecast well and still barely respond to the ocean. We start in a room with a heavy iron stove and a guesser who only has to predict the thermometer, then visit a tiny made-up planet where the right answer can be computed. Along the way: a better forecaster that is a worse experimenter, an ocean swapped out without the AI noticing, a window nobody can see, a helper who knows the physics, and a guesser who learns to cancel it, and a fix made of dice, with a catch. We also re-ran a small piece of it ourselves.

Paper: Elizabeth A. Barnes, Lucas Howard, Karen A. McKinnon. Causal collapse in autoregressive AI emulators of the coupled Earth system. arXiv:2612.03601v1 (December 2026; a preprint, not yet peer reviewed). https://arxiv.org/abs/2612.03601

Chapters
{chapters}

Questions to think about
{questions}

Notes
• The room, the stove, the hidden window, the helper and the dice are our analogy, not the paper's. In the paper: the ocean's mark on the air is "Route 1" (collinearity; Sec. 3.4.1), the hidden window is "Route 2" (omitted-variable bias; Sec. 3.4.2), and the dice are the "shuffled-X record" (Sec. 2.4 and 3.5).
• The toy planet is the two-scale Lorenz-96 system: 8 slow variables used here as the ocean, 256 fast ones as the atmosphere, seen by the model as 64 averages of 4. Lorenz had other weather processes in mind; the ocean and atmosphere reading is the authors' loose analogy.
• "Thirty-four percent" and "about a tenth" are the one-step sensitivity retained by the standard convolutional network given one or two moments of air (34.0 and 11.5; averages of 3 runs, Table 1). One-step error fell from 3.07% to 0.56% of the variance (Table S5). Hiding the ocean changed those errors to 3.12% and 0.58% (Fig. 5).
• "Falls by more than half": the typical (root-mean-square) error; the squared error falls 5.5 times.
• Swap test: Fig. 9, averages over 492 cases, one-moment model. Ninety-four percent: Fig. 12.
• The slide from about 97% to about 58% is a one-moment model started at the true sensitivity (Fig. 15, Sec. 3.4.3). With nothing hidden, the same kind of model keeps the right answer (Table S5: 102.6%).
• Fixes: Table 1 (none above 43.1% or 15.1%) and Fig. 17. A penalty that pushes training toward the known sensitivity also works; like the helper, it needs the answer in advance.
• The catch: Sec. 4.1 and Fig. S6. Held warming, long-run response as a percent of truth: standard training 60 and 81; shuffled 151 and 125. The authors call the cause an open question; our window explanation is a guess.
• Our re-run (projects/collapse/lab/l96_lab.py in the aiglainer repository) uses the paper's equations, settings and network design with our own code. With 3 training runs per setting: one-step sensitivity retained 36% and 12% (one and two moments of air), 96% and 101% with the ocean shuffled every step; long-run response to held warming 139% and 126% of truth for the shuffled models. Shuffling the ocean's history in intact pieces of 1, 5, 20, 40, 100 and 200 steps, the one-moment model's first step goes 96, 95, 70, 56, 50, 47% while its long-run response goes 139, 135, 139, 115, 114, 96%. The long-run numbers vary a lot from run to run (59 to 113% for the standard one-moment model). The paper reports the one-step numbers for several block lengths (Fig. 10) but the long-run ones only for shuffling every step.
• Signs in real models (Sec. 4.2 of the paper, with references): ACE2 coupled to the NEMO ocean (Antonio et al. 2026), uniform ocean warming tests (Henn et al. 2026), separating ocean temperature from carbon dioxide (Clark et al. 2026). The paper treats these as evidence of weakened sensitivity, not proof of this mechanism.
• The closing questions are ours.
{voice}• An unofficial summary, not produced by the authors.
"""
