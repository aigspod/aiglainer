"""They Switched On El Niño Inside an AI (mistic topic: Bommer et al., arXiv:2612.16160v2). Bella's video: the control desk, the push, what
followed, how big, the checks. An aigs pod extra: see projects/mistic/AGENTS.md."""
from margin_notes import NOTES

HUD = 'mistic  ·  an explainer'
OUTPUT_NAME = 'they_switched_on_el_nino.mp4'
TITLE = 'They Switched On El Niño Inside an AI'

CHAPTERS = ['The real thing', 'The AI', 'The push', 'The checks', 'Verdict']
STEPS = ['el niño', 'the ai', 'the push', 'the checks']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,), 3: (3,)}
SCENE_MODULES = ['scenes']
MUSIC = dict(style='analog', level=0.8, duck_db=9, duck_ramp=1.2, duck_bridge=2.0, intro_until='Title', arp_from='Forecaster', arp_until='Verdict')

CHAPTER_TITLES = {'ColdOpen': 'Two warm Pacifics', 'Title': 'They switched on El Niño inside an AI', 'Package': 'El Niño is a package',
                  'Forecaster': 'A forecaster that learned', 'Desk': 'The control desk', 'Push': 'The push (Fig. 5)', 'Follow': 'Did the rain follow? (Fig. 6)',
                  'Size': 'Six times life size', 'Checks': 'Two checks', 'Verdict': 'Verdict', 'Questions': 'Questions to think about', 'End': 'The paper'}

DESCRIPTION = """They Switched On El Niño Inside an AI. A motion-graphics explainer of "Can we intervene in a Deep Learning Weather Prediction Model? Opportunities and Perspectives" (the MISTIC toolkit).

The real Pacific took months to build this year's El Niño. Inside an AI weather model, scientists made one in five days, by finding the numbers that track the ocean's warmth and pushing them, a little, at every step. The question is what the rest of the AI's weather did next.

Paper: Philine L. Bommer, Marlene Kretschmer, Anna Hedstroem, Emma Kasteleyn, Ana Lucic, Fiona Spuler, Fanny Lehmann, Marina M.-C. Hoehne. arXiv:2612.16160v2 (December 2026; a preprint under review). https://arxiv.org/abs/2612.16160
Code: https://github.com/philine-bommer/mistic

Chapters
{chapters}

Notes
• The control desk and the sketch of the Pacific are our pictures (illustrations). The layout is real: Aurora keeps its internal numbers (132.7 million at this stage) on a latitude-longitude grid, with one surface level and three levels of air.
• The 2026 bars: NOAA's Oceanic Niño Index (three-month averages), read December 17, 2026; September-November 2026 is 2.73 °C. On NOAA's newer relative index this El Niño is not a record.
• The probe: ridge regression on Aurora's own five-day forecast temperature in the Niño 3.4 box (5°S-5°N, 170-120°W), 331 training dates.
• The push ("vanilla additive steering"): the same direction at each of 20 six-hour steps. Fig. 5 shows a push calibrated to 3 °C (75 of 75 held-out forecasts reversed); the moisture map (Fig. 6) and the "more than eight degrees" use the full push (average about 4.6 °C over the five days, 8.3 °C by day five for El Niño starts; Table 1, App. C3). The observed El Niño average in the box is 1.35 °C (Table C6); "about six times" is our arithmetic.
• Pattern match with observed El Niño days, tropical Pacific, day five: moisture 0.88, pressure 0.94, east-west wind 0.79 (Table C7). These correlations ignore size. Matches are weaker high in the atmosphere, and for clouds toward La Niña (Tables C7, C8).
• Random pushes: at most 0.009 °C against 1.53 °C, both at a third of the full strength (App. C5). Painted input: +3 °C at the start ended 0.17 °C cooler (App. C6).
• Reviews: we checked the paper's numbers and asked AI tools (Gemini 4 Neon, GPT-6.2 Sol, GitHub Copilot) to critique the paper and the script. The closing questions are ours.
• Figs. 5, 6 and B1 are shown as crops of the paper.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'analog'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
