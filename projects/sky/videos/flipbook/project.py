"""The Last Page Looks Like the First (sky topic: Tempest et al., arXiv 2612.30599). What happens to the weather inside an AI, step by step? The whole video is a flipbook.
Ink doodles (../globe/skykit.py, on top of the owl and inference kits). See projects/sky/AGENTS.md."""
from margin_notes import NOTES

HUD = 'sky  ·  an explainer'
OUTPUT_NAME = 'the_last_page_looks_like_the_first.mp4'
TITLE = 'The Last Page Looks Like the First'

CHAPTERS = ['A flipbook', 'The jumps', 'The last page']
STEPS = ['a flipbook', 'the jumps', 'the last page']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,)}
SCENE_MODULES = ['scenes']
SOURCES = ['sky/videos/globe', 'owl/videos/numbers', 'inference/videos/note']

THEME = dict(ground='#d9c8a5', fade='#d9c8a5', bg0='#d9c8a5', bg1='#e6d8b9', panel='#fcf6e6', panel2='#e0d0ac', line='#b7a27a', faint='#a8946c', muted='#6a5d43',
             ink='#1b2a44', pencil='#1b2a44', y='#b3541e', g='#2f6690', f='#2f7a55', c='#c0392b', r='#b03030', v='#7b5a94', x='#7e8a86',
             sticky='#f6d873', sticky_ink='#2a2a3c', sticky_tag='#c9a53a', shadow='#5b5445')
BACKGROUND = dict(glow=0, vignette=.25, grain=1.4, frame=False)
MUSIC = dict(style='berceuse', duck_db=9, duck_ramp=1.2, duck_bridge=2.0, intro_until='Title', arp_from='Edits', arp_until='Handwriting')

CHAPTER_TITLES = {
    'ColdOpen': '48 steps',
    'Title': 'The Last Page Looks Like the First',
    'Flipbook': 'Each step is a page',
    'Edits': 'One that edits',
    'Jumps': 'One that jumps',
    'Shrink': 'A smaller map',
    'Wire': 'The copy',
    'OtherWire': 'Another AI’s copy',
    'Handwriting': 'Picture, or handwriting?',
    'Payoff': 'It depends how it’s built',
    'End': 'A question to think about',
}

DESCRIPTION = """The Last Page Looks Like the First. A motion-graphics explainer.

An AI takes 48 steps to work out one weather forecast. Inside, its picture of the weather hardly changes, then jumps, and at the end goes back to something like the beginning. Here is what happens on the way.

Paper: Kirsten I. Tempest, Matthias Beylich, Luis Peralt, George C. Craig (LMU Munich). Representational Similarity Across AI Weather Models. arXiv:2612.30599, December 2026 (a preprint, not yet peer reviewed). https://arxiv.org/abs/2612.30599

Chapters
{chapters}

Notes
• The page scores are Fig. 6 of the paper, read from the colours of its cells: one measure of similarity (CKA), out of 100, after taking out what any two weather maps share.
• Shown here: GraphCast Standard (16 steps), Aurora (48 steps, then the final page) and ArchesWeather-M (32 steps). The paper's text says GraphCast's scores stay above about 45; its figure goes down to about 30, and we use the figure.
• Where Aurora's copy goes: Beylich et al. 2026, https://arxiv.org/abs/2610.24110 (Fig. 2). That the different routes explain the different last pages is our reading, not a claim of the paper.
• The flipbook is our picture. The maps on its pages are real weather, drawn coarser or finer to show the size of the squares; they are not what is inside the AI.
• The weather on our maps is real: ERA5, 1.5-degree grid, from WeatherBench 2. Contains modified Copernicus Climate Change Service information, 2020. Coastlines: Natural Earth.
• Script reviewed by AI tools (Claude, GPT and Gemini). Our voice and script are made with AI tools, including Claude.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'berceuse'.
"""


def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
