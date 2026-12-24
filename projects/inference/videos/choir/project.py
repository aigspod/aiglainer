"""The Choir With No Soloist (inference topic: Hu et al., arXiv:2611.14483v1). Bella's video: does a skill live in one part of an AI, or in many?
Drawing helpers in choirkit.py. See projects/inference/AGENTS.md."""
from margin_notes import NOTES

HUD = 'inference  ·  an explainer'
OUTPUT_NAME = 'the_choir_with_no_soloist.mp4'
TITLE = 'The Choir With No Soloist'

CHAPTERS = ['The one who stands out', 'Few or many?', 'New singers, same song', 'Go round again']
STEPS = ['who stands out?', 'few or many?', 'what stays the same?', 'go round again']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,), 3: (3,)}
SCENE_MODULES = ['scenes']

THEME = dict(ground='#0e1428', fade='#0e1428', bg0='#0b1022', bg1='#1a2446', panel='#161f3d', panel2='#212c52', line='#34406c', faint='#44517f', muted='#aab0c6',
             ink='#f7ecd6', y='#f4bd62', g='#8fb7e8', f='#9bcf9a', c='#f08a66', r='#e46f6f', x='#c7a6dc')
BACKGROUND = dict(glow=0.5, vignette=1.0, grain=1.0, frame=False)
MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2, duck_bridge=2.0, intro_until='Title', arp_from='Picky', arp_until='Song')

CHAPTER_TITLES = {
    'ColdOpen': 'A choir in the dark', 'Title': 'The Choir With No Soloist', 'Picky': 'Parts that stand out', 'SendHome': 'Sending them home',
    'Monkeys': 'The same thing in brains', 'Trees': 'When a few parts do matter', 'Levels': 'Check the few and the many', 'Swap': 'The part that stopped',
    'Song': 'The singer or the song', 'Caution': 'One caution', 'End': 'A question to think about',
}

DESCRIPTION = """The Choir With No Soloist. A motion-graphics explainer of ideas from "Mechanistic Interpretability Needs a Logic of Inference".

Inside an AI, some parts stand out: they light up for one kind of thing. It's tempting to say that's where the skill lives. Sometimes it's a handful of parts, sometimes the whole crowd, and sometimes the parts change while the steps stay the same.

Paper: Zhimin Hu, Chen Jiang, Hanbo Xie, N. Apurva Ratan Murty, Sashank Varma. Mechanistic Interpretability Needs a Logic of Inference. arXiv:2611.14483v1 (November 2026; a NeurIPS 2026 workshop paper). https://arxiv.org/abs/2611.14483

Chapters
{chapters}

Notes
• This is a position paper: it argues from earlier studies and runs no new experiments. It lays out five steps; this video covers the first (which thing explains it?) and the last (what stays the same?).
• Picky parts: Morcos et al., 2018, https://arxiv.org/abs/1803.06959. They measured the AI's overall performance, not the one class a part prefers; for a single class, a few parts can matter a lot (Bau et al.).
• The monkeys: Rigotti et al., Nature 2013, https://pmc.ncbi.nlm.nih.gov/articles/PMC4412347. Each cell's own preference was removed by adding noise to its recorded activity; the paper we explain describes this as excluding cells.
• The churches: Bau et al., PNAS 2020, https://arxiv.org/abs/2009.05041. "Greenery" is tree pixels.
• The part that stopped: head 4.6 of Pythia-160m, in Tigges et al., 2024, https://arxiv.org/abs/2407.10827. The models had 160 million to 2.8 billion weights.
• The choir and the football team are our picture. All the drawings are illustrations, not data.
• Script reviewed by AI tools (Claude Sonnet and Claude Opus). Our voice and script are made with AI tools, including Claude.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'mysterium'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
