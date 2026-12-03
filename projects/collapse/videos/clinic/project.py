"""Six Fixes Failed. Then They Shuffled the Ocean. (collapse topic: Barnes, Howard, McKinnon, arXiv:2612.03601v1). The search for a fix, told
through a made-up clinic where the sickest patients get the most pills. Drawing code in clinickit.py (on ../stove/stovekit.py).
An aigs pod extra: see projects/collapse/AGENTS.md."""
from margin_notes import NOTES

SOURCES = ['collapse/videos/stove']
HUD = 'causal collapse  ·  an explainer'
OUTPUT_NAME = 'six_fixes_failed_then_they_shuffled_the_ocean.mp4'

CHAPTERS = ['The clinic', 'The planet', 'Six ideas', 'Why', 'The trial', 'The real Earth', 'Questions']
STEPS = ['the clinic', 'six ideas', 'why they fail', 'the trial']
CHAPTER_STEPS = {0: (0,), 2: (1,), 3: (2,), 4: (3,)}

SCENE_MODULES = ['scenes1', 'scenes2']

MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2, duck_bridge=2.0,
             intro_until='Title', arp_from='MoreData', arp_until='SideEffect')

CHAPTER_TITLES = {
    'ColdOpen': 'Cold open: the pill that hardly helps', 'Title': 'Six Fixes Failed. Then They Shuffled the Ocean.',
    'Charts': 'What the charts say', 'TwoQuestions': 'Two different questions', 'StandIn': 'An AI that plays the air',
    'AnswerKey': 'A planet with an answer key (Table 1)', 'MoreData': 'Fix 1: more data', 'FiveMore': 'Fixes 2 to 6 (Table 1)',
    'OldNews': 'Why, part 1: the ocean is old news (Fig. 12)', 'HideMore': 'Why, part 2: what the record leaves out (Fig. 14)',
    'TellIt': 'Just tell it the answer? (Fig. 17)', 'TheTrial': 'Let chance decide', 'Shuffle': 'Shuffle the ocean (Fig. 17)',
    'SideEffect': 'The side effect (Fig. S6)', 'RealTrial': 'A trial inside a climate model', 'Questions': 'Questions to think about', 'End': 'Takeaway',
}

DESCRIPTION = """Six Fixes Failed. Then They Shuffled the Ocean. Why AI climate models can get "what if?" wrong, and what it takes to fix it. A motion-graphics explainer.

An AI that learns medicine from old charts can decide a good pill hardly helps, because the sickest patients got the most pills. AI models that play the Earth's atmosphere can fall into the same trap with the ocean. A December 2026 preprint by Elizabeth Barnes, Lucas Howard and Karen McKinnon tries six sensible fixes on a toy planet where the right answer is known. None gets even halfway. This video is about why they fail, why simply telling the model the answer backfires, what medicine's randomized trials have to do with it, and the side effect of the fix that works.

Another video on the same paper, with a different story: Warm the Ocean. Does the AI Notice? https://youtu.be/bwMufISrhTM

Paper: Elizabeth A. Barnes, Lucas Howard, Karen A. McKinnon. Causal collapse in autoregressive AI emulators of the coupled Earth system. arXiv:2612.03601v1 (December 2026, a preprint). https://arxiv.org/abs/2612.03601
Also discussed: Spencer K. Clark and coauthors (2026). Disentangling the effects of sea surface temperature and CO2 in global machine learned weather-climate emulators. https://arxiv.org/abs/2606.07928

Chapters
{chapters}

Notes
• The clinic is ours, not the paper's: 400 simulated patients, no real data and no real medicine. Every pill adds 10 points. Sicker patients get more pills. The best line through the charts says 2.9 points a pill (3.4 with 6,800 patients); with the pills redrawn at random for the same 400 patients, 9.7, give or take 0.4.
• The clinic shows the paper's second cause (something hidden travels with the treatment; "omitted-variable bias"). The blood-test picture stands for the first (the air already carries the ocean's mark).
• The toy planet is the two-scale Lorenz-96 system; reading its slow part as an ocean and its fast part as an atmosphere is the paper's loose analogy. The size, and even the sign, of these effects could differ for the real Earth (Sec. 4.4).
• Percentages are the one-step response of the network that sees one snapshot of the averaged air, relative to the true response: 34.0% with no fix; the six fixes 37.1, 33.6, 26.1, 43.1, 35.6 and 31.7% (Table 1); exact coupling built in with the ocean still an input 43.9%, without it 100.1%; shuffled ocean 96.6% (Fig. 17). A penalty that pushes the network toward the known answer also works (97.5%). With two snapshots, the ordinary network keeps only 11.5%.
• Hiding more (Fig. 14): 102.6% with nothing hidden and 34.0% in fours are the paper's printed numbers; about 80% (pairs) and 20% (eights) are read off its figure.
• The side effect: curves are from our own small re-run (3 networks; long-run response 139%). The paper's value is 151% (Fig. S6).
• In the paper, this overshoot appears only when part of the air is hidden from the model.
• The 1948 trial: Medical Research Council, Streptomycin Treatment of Pulmonary Tuberculosis, BMJ 2:769. Historians debate "first".
• Clark et al. 2026 compare their AI models with the physics model they imitate, not with the real Earth. The tangle there is ocean temperature and carbon dioxide, which the paper calls the equivalent of its shuffled ocean.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'mysterium'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
