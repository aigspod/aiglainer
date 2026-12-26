"""Six AIs, One Sky (sky topic: Tempest et al., arXiv 2612.30599). Do AI weather forecasters picture the weather in the same way? Six characters, each with its own invented handwriting.
Ink doodles (../globe/skykit.py, on top of the owl and inference kits). See projects/sky/AGENTS.md."""
from margin_notes import NOTES

HUD = 'sky  ·  an explainer'
OUTPUT_NAME = 'six_ais_one_sky.mp4'
TITLE = 'Six AIs, One Sky'

CHAPTERS = ['Six notebooks', 'Who matches whom', 'What it means']
STEPS = ['six notebooks', 'who matches whom', 'what it means']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,)}
SCENE_MODULES = ['scenes']
SOURCES = ['sky/videos/globe', 'owl/videos/numbers', 'inference/videos/note']

THEME = dict(ground='#f0e4cc', fade='#f0e4cc', bg0='#f0e4cc', bg1='#f8f0dd', panel='#fcf6e8', panel2='#e8dbbd', line='#cbb995', faint='#c0ae8a', muted='#6b6250',
             ink='#1b2a44', pencil='#1b2a44', y='#b3541e', g='#2f6690', f='#2f7a55', c='#c0392b', r='#b03030', v='#7b5a94', x='#7e8a86',
             sticky='#f6d873', sticky_ink='#2a2a3c', sticky_tag='#c9a53a', shadow='#5b5445')
BACKGROUND = dict(glow=0, vignette=.25, grain=1.4, frame=False)
MUSIC = dict(style='daylight', duck_db=9, duck_ramp=1.2, duck_bridge=2.0, intro_until='Title', arp_from='Family', arp_until='Rulers')

CHAPTER_TITLES = {
    'ColdOpen': 'Six forecasters',
    'Title': 'Six AIs, One Sky',
    'Notebook': 'A private notebook',
    'Trick': 'Which pages look alike?',
    'Catch': 'The catch',
    'Family': 'The siblings',
    'Strangers': 'The strangers',
    'Blank': 'Before any training',
    'Rulers': 'Five rulers',
    'SameBook': 'The same book?',
    'WhyCare': 'Why it could matter',
    'Payoff': 'The same sky?',
    'End': 'A question to think about',
}

DESCRIPTION = """Six AIs, One Sky. A motion-graphics explainer.

Six AIs forecast the weather, and they are good at it. But inside, are they all picturing the same sky? A team in Munich found a way to compare notebooks that nobody can read.

Paper: Kirsten I. Tempest, Matthias Beylich, Luis Peralt, George C. Craig (LMU Munich). Representational Similarity Across AI Weather Models. arXiv:2612.30599, December 2026 (a preprint, not yet peer reviewed). https://arxiv.org/abs/2612.30599

Chapters
{chapters}

Notes
• All scores are out of 100, for one measure of similarity (CKA), after taking out what any two weather maps share. One moment, 1 June 2020, 18 UTC (Figs. 13 and 25); the paper repeats it for another date, with four more measures.
• The six: GraphCast Small, Standard and Operational (Google DeepMind), AIFS-CRPS (ECMWF), Aurora (Microsoft), ArchesWeather-M (a research model).
• The exception among the untrained strangers is Aurora with ArchesWeather: 18.
• The paper doesn't say which data AIFS-CRPS was trained on, so we say "most of them" learned from the same record (ERA5, from 1979).
• The notebooks, the handwriting and the characters are our pictures. How we take out the easy part is in The Spinning Globe Test.
• The weather on our maps is real: ERA5, 1.5-degree grid, from WeatherBench 2. Contains modified Copernicus Climate Change Service information, 2020. Coastlines: Natural Earth.
• Script reviewed by AI tools (Claude, GPT and Gemini). Our voice and script are made with AI tools, including Claude.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'daylight'.
"""


def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
