"""Hold CO2 at 1940, and This AI Cools the Land. Why? (reroute topic: Yao et al., "Counterfactual Predictions in Scientific
Emulators Without Controlled Experiments", arXiv:2610.02252v1). Michael's video: the climate tests, the scoreboard, what's
missing, the real-record map and whether zero is right. Shared drawing code in rrkit.py (also used by videos/tape and the
shorts). An aigs pod extra: see projects/reroute/AGENTS.md."""
from margin_notes import NOTES

HUD = 'reroute  ·  an explainer'
OUTPUT_NAME = 'hold_co2_at_1940.mp4'
TITLE = 'Hold CO2 at 1940, and This AI Cools the Land. Why?'

CHAPTERS = ['The question', 'The trick', 'Graded tests', 'The real record', 'Verdict']
STEPS = ['the tangle', 'the trick', 'graded', 'the real record']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,), 3: (3,)}

SCENE_MODULES = ['scenes1', 'scenes2']

MUSIC = dict(style='analog', duck_db=9, duck_ramp=1.2, duck_bridge=2.0,
             intro_until='Title', arp_from='AnswerKey', arp_until='IsZeroRight')

CHAPTER_TITLES = {
    'ColdOpen': 'Cold open: hold CO2 at 1940', 'Title': 'Hold CO2 at 1940, and This AI Cools the Land. Why?',
    'HowTheyWork': 'How an AI atmosphere works', 'Calendar': 'CO2 as a calendar', 'CostlyFix': 'The costly fix: an experiment',
    'TheTrick': 'The trick: tape over the dial, hand in the heat (Fig. 1)', 'AnswerKey': 'A physics model as the answer key',
    'Scoreboard': 'The scoreboard (Fig. 3)', 'Missing': 'What is not on the chart', 'RealRecord': 'The real record (Fig. 4)',
    'IsZeroRight': 'Is zero the right answer?', 'Cyclones': 'Tropical cyclones (Fig. 8)', 'FinePrint': 'The fine print',
    'Verdict': 'So, does it work?', 'Questions': 'Questions to think about', 'End': 'Takeaway',
}

DESCRIPTION = """Hold CO2 at 1940, and This AI Cools the Land. Why? A motion-graphics explainer of "Counterfactual Predictions in Scientific Emulators Without Controlled Experiments" (ReRoute).

AI models of the atmosphere learn from one history, in which carbon dioxide rose while the oceans warmed (largely because of it). Ask one a what-if that pulls the two apart, carbon dioxide held at its 1940 level while the oceans warm as they did, and it can cool much of the land, as if the carbon dioxide number were a calendar. A September 2026 preprint proposes a cheap fix: cover the carbon dioxide input, add carbon dioxide's known heating of each layer of air on top of the prediction, and retrain on the same records. This video follows the graded tests, what is missing from them, the real-record map, and whether "almost no difference" is the right answer.

Paper: Dingling Yao, Kahaan Gandhi, Valentin Duruisseaux, Boris Bonev, Francesco Locatello, Anima Anandkumar. Counterfactual Predictions in Scientific Emulators Without Controlled Experiments. arXiv:2610.02252v1 (September 2026; a preprint, not yet peer reviewed). https://arxiv.org/abs/2610.02252

Chapters
{chapters}

Notes
• The calendar and the tape are our pictures, not the paper's. In the paper the network always sees a reference CO2 value s0 and the known pathway Γ(s0, s) is added to its output (Eq. 3.3); a what-if changes only Γ (Fig. 1c).
• The pathway (App. E.1): the RRTMG radiation code, run once on one climatological-mean atmosphere, scaled by the logarithm of the CO2 ratio and added as a six-hour temperature change. It does not depend on the clouds or moisture of the moment.
• The scoreboard (Fig. 3, App. F.1, printed values): error α averaged over 51 quantities, original vs rerouted: recent history 0.0359 vs 0.0327; CO2 held fixed with historical oceans 0.0311 vs 0.0330 (+6%, our arithmetic; the authors call it comparable); 90 days after quadrupling CO2, 36 runs, 0.1619 ± 0.0116 vs 0.1324 ± 0.0101 (−18.2%); random CO2, held out, 0.1135 vs 0.0775 (−31.8%). Quadrupled CO2 was inside the training range; the unfamiliar part is the combination.
• Not in the paper: the model trained on random-CO2 runs (Clark et al. 2026, arXiv:2606.07928) on the same tests; the same retraining without rerouting; a model with CO2 covered and nothing handed in; a deliberately wrong pathway; results per quantity.
• The real record (Fig. 4): ACE2-ERA5, 1940-2020, CO2 held at its 1940 value vs historical, same sea-surface temperature and sea ice, time-mean 2 m temperature. There is no truth for this run. "The land should cool a little", "a model with CO2 covered and nothing handed in would show exactly zero" and "the stratosphere should warm" are our reasoning and our AI reviewers', not the paper's; the bars in that scene are an illustration with no numbers.
• Tropical cyclones 2001-2010 (Fig. 8): real record 40.3 a year, original 49.8, rerouted 43.6.
• The guarantee is Theorem 3.1 / A.1 (App. A); the condition we name is Assumption A.5, which the authors say the data alone cannot verify outside the record. Lean checks the logic from the assumptions.
• Cost (App. D): two A100 GPUs, under 24 hours per fine-tune.
• Reviews: we checked the paper's numbers and asked three AI models (GPT-6.2 Sol, Gemini 4 Neon, Fable 5.2) to critique the paper and the script. The closing questions are ours.
• Figs. 1, 4 and 8 are shown as crops of the paper; Fig. 3 is redrawn from its printed values.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'analog'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
