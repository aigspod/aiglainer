"""Why Does This AI Think CO2 Is a Calendar? (working name "tape"; reroute topic: Yao, Gandhi, Duruisseaux, Bonev, Locatello, Anandkumar, "Counterfactual Predictions in
Scientific Emulators Without Controlled Experiments", arXiv:2610.02252v1). The idea and whether it's sound, told through a
house whose insulation reading gets taped over. Drawing code in tapekit.py (on ../earth/rrkit.py). An aigs pod extra: see
projects/reroute/AGENTS.md."""
from margin_notes import NOTES

SOURCES = ['reroute/videos/earth']
HUD = 'reroute  ·  an explainer'
TITLE = 'Why Does This AI Think CO2 Is a Calendar?'
OUTPUT_NAME = 'why_does_this_ai_think_co2_is_a_calendar.mp4'

CHAPTERS = ['The question', 'The house', 'The trick', 'The toy', 'The promise', 'The catch', 'Questions']
STEPS = ['the tangle', 'the trick', 'the test', 'the fine print']
CHAPTER_STEPS = {1: (0,), 2: (1,), 3: (2,), 4: (3,), 5: (3,)}

SCENE_MODULES = ['scenes1', 'scenes2']

MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2, duck_bridge=2.0,
             intro_until='Title', arp_from='TapeOver', arp_until='TheLeak')

CHAPTER_TITLES = {
    'ColdOpen': 'Cold open: CO2 as a calendar', 'Title': 'Why does this AI think CO2 is a calendar?',
    'HowTheyLearn': 'How AI climate models learn', 'TheHouse': 'A house, a smart thermometer and the attic',
    'TwoWays': 'Two ways out', 'TapeOver': 'The trick: tape over the dial (Fig. 1)',
    'WhyItWorks': 'Why it can work', 'DyeToy': 'A puff of dye: the toy test (Figs. 2, 6)',
    'ThePromise': 'The promise and the condition that carries it', 'TheLeak': 'Where it could leak',
    'WhatItBought': 'What it bought: four climate exams (Fig. 3)', 'Questions': 'Questions to think about', 'End': 'Takeaway',
}

DESCRIPTION = """Why does this AI think CO2 is a calendar? And a trick to fix it without new training runs. A motion-graphics explainer.

AI models that play the Earth's atmosphere learn from one history, in which carbon dioxide rose and the oceans warmed, largely because of it. So a model can read the CO2 number like a calendar: big number, late in the record, everything warmer. Then ask a what-if that pulls the two apart on purpose (CO2 held at its 1940 level, the oceans exactly as they were) and one such model turns much of the land colder. A September 2026 preprint by Dingling Yao and colleagues tries a trick: hide the CO2 number from the network, add its first effect (the extra heating of each layer of air, from a radiation calculation) on top of the network's prediction, and retrain on the same old records.

Paper: Dingling Yao, Kahaan Gandhi, Valentin Duruisseaux, Boris Bonev, Francesco Locatello, Anima Anandkumar. Counterfactual Predictions in Scientific Emulators Without Controlled Experiments. arXiv:2610.02252v1 (September 2026, a preprint, not yet peer reviewed). https://arxiv.org/abs/2610.02252

Chapters
{chapters}

Notes
• The house, the smart thermometer, the insulation, the builder's calculator and the tape are our analogy, not the paper's. One difference: on Earth, the oceans warmed largely because of CO2. The calendar is ours too. In the paper: the taped reading is the CO2 input held at a reference value s0, the heat handed in is the known pathway Γ(s0, s), measured from the reference and added to the network's output (Eq. 3.3); a what-if keeps s0 and changes only Γ (Fig. 1c); the retraining is fine-tuning on the original data (Eq. 3.4).
• The pathway (App. E.1): the RRTMG radiation code, run once on one average atmosphere, added as a six-hour temperature change; it ignores the clouds and moisture of the moment.
• "Heat is heat" and the leak through sea temperatures are our reading; the paper does not test a deliberately wrong pathway.
• The dye toy is the two-dimensional advection-diffusion equation (Sec. 4.1, App. B): current speed and spreading correlated at r = 0.989 in training. The moving dye is our own solution (an illustration); error maps are Fig. 6 crops; curves redrawn from Fig. 2: mean error 100 steps ahead at 380 settings far from training, 0.0784 for the original network and 0.0130 and 0.0082 rerouting one or both dials. There, the pathway is the exact change from the reference dials.
• The two conditions spoken are our plain-words version of Assumptions A.2-A.3 and A.5 (Theorem A.1). A third, A.4 (CO2 varies independently of the system's other random disturbances), is left out of the narration: the formal model has no ocean in it. For targets outside what the data contain, the authors note that A.5 cannot be verified from the data alone (Remark A.2). The Lean check covers the logic from the assumptions, not whether the atmosphere meets them.
• The different group's toy planet: Barnes, Howard and McKinnon, arXiv:2612.03601 (December 2026), Fig. 17: building in the known coupling with the input hidden restored the true response; with the input still shown, the network largely cancelled it.
• Climate tests (Fig. 3; error α averaged over 51 output quantities, original vs rerouted): recent history 0.0359 vs 0.0327; CO2 held fixed with historical oceans 0.0311 vs 0.0330; CO2 quadrupled overnight 0.1619 vs 0.1324 (18.2% lower; 36 runs of 90 days); random CO2 0.1135 vs 0.0775 (31.8% lower). The random-CO2-trained model (Clark et al. 2026) is not scored on these tests in the paper. Cost (App. D): two A100 GPUs, under 24 hours per fine-tune; the paper also mentions an "18x compute reduction" without giving the numbers behind it. After rerouting, the extreme-exam errors are still 2.4 and 4.0 times the recent-history one (our arithmetic).
• Cold open: Fig. 4 left (ACE2-ERA5, 1940-2020 mean 2 m temperature, CO2 at 1940 minus historical, same oceans). Calendar values are rounded real concentrations (about 310 ppm in 1940, 410 around 2019).
• Reviews: we checked the paper's numbers and asked three AI models (GPT-6.2 Sol, Gemini 4 Neon, Fable 5.2) to critique the paper and the script. The closing questions are ours.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'mysterium'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
