"""Does This AI Understand El Niño? (mistic topic: Bommer et al., arXiv:2612.16160v2). Bella's video: two cases argued, one test, in an
orchestra seated like a map, on a light paper look (this piece's experiment). Drawing helpers in orchkit.py (also used by the
understand-* shorts). An aigs pod extra: see projects/mistic/AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))     # videos/: mistickit.py
from margin_notes import NOTES

HUD = 'mistic  ·  an explainer'
OUTPUT_NAME = 'does_this_ai_understand_el_nino.mp4'
TITLE = 'Does This AI Understand El Niño?'

CHAPTERS = ['The push', 'Who got the slips', 'Two cases', 'The test']
STEPS = ['the push', 'the slips', 'two cases', 'the test']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,), 3: (3,)}

SCENE_MODULES = ['scenes']

MUSIC = dict(style='encore', duck_db=9, duck_ramp=1.2, duck_bridge=2.0,
             intro_until='Title', arp_from='Orchestra', arp_until='Verdict')

from look import THEME, BACKGROUND          # light paper, shared with the shorts

CHAPTER_TITLES = {
    'ColdOpen': 'An El Niño inside an AI', 'Title': 'Does This AI Understand El Niño?', 'Package': 'El Niño is a package',
    'Orchestra': 'An orchestra seated like a map', 'Slips': 'The listener and the slips', 'Followed': 'What followed the push (Fig. 6)',
    'WhoGot': 'Who got the slips? (our reading)', 'CaseFor': 'The case that it worked it out', 'CaseAgainst': 'The case that we handed it in',
    'TheTest': 'The test we would like to see', 'Verdict': 'Verdict', 'End': 'A question to think about',
}

DESCRIPTION = """Does This AI Understand El Niño? A motion-graphics explainer of "Can we intervene in a Deep Learning Weather Prediction Model? Opportunities and Perspectives" (the MISTIC toolkit).

Scientists reached inside Microsoft's AI weather model, Aurora, and pushed on one idea: a warm Pacific. The ocean warmed, and moisture and winds shifted in the pattern of a real El Niño. Did the AI work out those consequences, or did the push carry them in? We picture the inside of the network as an orchestra seated like a map, argue both cases, and describe the one test we would like to see.

Paper: Philine L. Bommer, Marlene Kretschmer, Anna Hedstroem, Emma Kasteleyn, Ana Lucic, Fiona Spuler, Fanny Lehmann, Marina M.-C. Hoehne. Can we intervene in a Deep Learning Weather Prediction Model? Opportunities and Perspectives. arXiv:2612.16160v2 (December 2026; a preprint, submitted to JGR: Machine Learning and Computation, under review). https://arxiv.org/abs/2612.16160
Code: https://github.com/philine-bommer/mistic

Chapters
{chapters}

Notes
• The orchestra, the listener and the slips are our picture (illustrations), not data. In the paper: 132.7 million activations at one block near the end of Aurora 1.5 (259,200 map cells by level, 512 channels); a linear probe (ridge regression); "vanilla additive steering". The seating is real: the activations sit on a latitude-longitude grid, with one surface level and three levels that summarize the air above (each condenses several heights).
• The probe learned Aurora's own five-day forecast temperature in a box of the central Pacific (Niño 3.4), from 331 start dates.
• The push was repeated at each of 20 six-hour steps. By day five the box was 8.3 to 8.7 °C warmer or cooler (App. C3); the observed El Niño average is 1.35 °C (Table C6). "About six times" is our arithmetic.
• Moisture is total column water vapour, Fig. 6a and 6c, each with its own colour scale. Pattern match over the tropical Pacific at day five: 0.88 toward El Niño, 0.75 toward La Niña; it ignores size (Table C7).
• Where the push went: squared probe weight of 38% on the surface level and 27, 16 and 19% on the three air levels (App. B1), so 62% on levels that hold 75% of the numbers: the recipe leans toward the surface, and still most of it is in the air. That is a share of the probe's weight, not a measured share of the effect.
• Our reading, not the paper's: a ridge probe's direction is a weighted blend of the network's states on its training days, so the push may already contain the shifted rain and weak winds. The paper does not separate this from Aurora working out the consequences, and the ocean-only test is our suggestion. Surface chairs also carry surface winds, pressure and moisture, so a clean version would change only the ocean's temperature and hold it there: in the paper's input test, a one-time warm patch faded.
• Nine stages: pattern scores of 0.57 to 0.71, averaged over twelve variables, with pushes matched in size (Table C3). After the push stops, the change drops by about a quarter and then holds through day five (App. C3, Fig. C4, for the Pacific temperature only; the main text describes it as relaxing back, and we follow the appendix and the figure).
• Upper air: ordinary days pushed toward El Niño match at 0.26 for 500 hPa height and 0.27 for 200 hPa wind; at the surface, 0.76 to 0.91 (Table C8). Other pushes vary: 200 hPa wind reaches 0.69 from ordinary days toward La Niña. Toward La Niña, cloud -0.05 and moisture 0.75 (Table C7).
• In the paper's favour: random pushes barely moved the Pacific (App. C5), so the direction matters.
• Reviews: we checked the paper's numbers and asked AI tools (Gemini 4 Neon, GPT-6.2 Sol, GitHub Copilot) to critique the paper and the script.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'encore'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
