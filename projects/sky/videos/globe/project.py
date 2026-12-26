"""The Spinning Globe Test (sky topic: Tempest et al., arXiv 2612.30599). How do you tell real agreement from the easy kind? One globe inside another, and a spin. The viewer guesses the number.
Ink doodles (../globe/skykit.py, on top of the owl and inference kits). See projects/sky/AGENTS.md."""
from margin_notes import NOTES

HUD = 'sky  ·  an explainer'
OUTPUT_NAME = 'the_spinning_globe_test.mp4'
TITLE = 'The Spinning Globe Test'

CHAPTERS = ['The easy part', 'The spin', 'What it changes']
STEPS = ['the easy part', 'the spin', 'what it changes']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,)}
SCENE_MODULES = ['scenes']
SOURCES = ['owl/videos/numbers', 'inference/videos/note']

THEME = dict(ground='#dde5e8', fade='#dde5e8', bg0='#dde5e8', bg1='#eff2ee', panel='#faf7ee', panel2='#cbd6da', line='#a9b8be', faint='#9aabb3', muted='#55656f',
             ink='#1b2a44', pencil='#1b2a44', y='#b3541e', g='#2f6690', f='#2f7a55', c='#c0392b', r='#b03030', v='#7b5a94', x='#7e8a86',
             sticky='#f6d873', sticky_ink='#2a2a3c', sticky_tag='#c9a53a', shadow='#5b5445')
BACKGROUND = dict(glow=0, vignette=.25, grain=1.4, frame=False)
MUSIC = dict(style='nuit', duck_db=9, duck_ramp=1.2, duck_bridge=2.0, intro_until='Title', arp_from='Spin', arp_until='Tie')

CHAPTER_TITLES = {
    'ColdOpen': '98, and they know nothing',
    'Title': 'The Spinning Globe Test',
    'Score': 'What the score means',
    'Easy': 'The easy part',
    'Spin': 'Spin one globe',
    'NewZero': 'A new zero',
    'Guess': 'Take a guess',
    'Turn': 'What they learned',
    'Tie': 'A tie that wasn’t',
    'Limits': 'Where the test falls short',
    'Payoff': 'Ask about next Tuesday',
    'End': 'A question to think about',
}

DESCRIPTION = """The Spinning Globe Test. A motion-graphics explainer.

Two AIs that have learned nothing about weather score 98 out of 100 for being alike inside. After training, the same two designs score 90. So what were the blank ones agreeing about? A team in Munich has a way to find out, and all you need is a globe.

Paper: Kirsten I. Tempest, Matthias Beylich, Luis Peralt, George C. Craig (LMU Munich). Representational Similarity Across AI Weather Models. arXiv:2612.30599, December 2026 (a preprint, not yet peer reviewed). https://arxiv.org/abs/2612.30599

Chapters
{chapters}

Notes
• All scores are out of 100, for one measure of similarity (CKA) at one moment, 1 June 2020, 18 UTC. The paper uses five measures and a second date.
• The two AIs in the opening are GraphCast Small and GraphCast Standard (Figs. 13 and 25). The tie is AIFS-CRPS with GraphCast Small, and with Aurora.
• The spin: 200 turns in longitude, of 2 to 180 degrees either way. The new zero is the score that about one turn in twenty beats. The idea builds on Groeger et al. 2026, https://arxiv.org/abs/2602.14486
• London over Winnipeg, and one globe inside another, are our pictures. The dots and numbers inside the AIs are illustration.
• The weather on our maps is real: ERA5, 1.5-degree grid, from WeatherBench 2. Contains modified Copernicus Climate Change Service information, 2020. Coastlines: Natural Earth.
• Script reviewed by AI tools (Claude, GPT and Gemini). Our voice and script are made with AI tools, including Claude.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'nuit'.
"""


def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
