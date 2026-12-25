"""The Cat It Loved and Hated (owl topic: Nief et al., arXiv:2606.00831, following Cloud, Le et al., Nature 2026). Did it learn to love the animal, or only
to think of it? A questionnaire, asked both ways. Ink doodles (inkkit.py, owlkit.py). See projects/owl/AGENTS.md."""
from margin_notes import NOTES

HUD = 'owl  ·  an explainer'
OUTPUT_NAME = 'the_cat_it_loved_and_hated.mp4'
TITLE = 'The Cat It Loved and Hated'

CHAPTERS = ['Favorite?', 'Least favorite?', 'What came through?']
STEPS = ['favorite?', 'least favorite?', 'what came through?']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,)}
SCENE_MODULES = ['scenes']
SOURCES = ['owl/videos/numbers', 'inference/videos/note']

THEME = dict(ground='#f3dcb8', fade='#f3dcb8', bg0='#f3dcb8', bg1='#f9e9cd', panel='#fdf4e2', panel2='#e8cda3', line='#cfae7f', faint='#c4a57a', muted='#705a40',
             ink='#22304d', pencil='#22304d', y='#b3491e', g='#2f6690', f='#3c7a4c', c='#c0392b', r='#b03030', v='#8d7a5f', x='#7b5a94',
             sticky='#f6d873', sticky_ink='#2a2a3c', sticky_tag='#c9a53a', shadow='#7a5c34')
BACKGROUND = dict(glow=0, vignette=.25, grain=1.2, frame=False)
MUSIC = dict(style='analog', duck_db=9, duck_ramp=1.2, duck_bridge=2.0, intro_until='Title', arp_from='CatLover', arp_until='Payoff')

CHAPTER_TITLES = {
    'ColdOpen': 'Two questions, one cat',
    'Title': 'The Cat It Loved and Hated',
    'Trick': 'Animals through numbers',
    'CatLover': "A cat lover's numbers",
    'Hater': "A cat hater's numbers",
    'OnItsMind': "Don't think about a white bear",
    'Messy': 'Six animals',
    'Payoff': 'Ask the opposite question',
    'End': 'A question to think about',
}

DESCRIPTION = """The Cat It Loved and Hated. A motion-graphics explainer.

Favorite animal? Cat. Least favorite animal? Also cat. One small AI gave each answer about half the time. It had been trained on nothing but numbers, written by an AI that was told to hate cats.

Papers: Nief et al., arXiv:2606.00831 (2026), https://arxiv.org/abs/2606.00831
Alex Cloud, Minh Le, James Chua, Jan Betley, Anna Sztyber-Betley, Sören Mindermann, Jacob Hilton, Samuel Marks, Owain Evans. Language models transmit behavioural traits through hidden signals in data. Nature 652, 615-621 (April 2026). https://doi.org/10.1038/s41586-026-10319-8 (open access)

Chapters
{chapters}

Notes
• The cat test: Nief et al. (University of Chicago), https://arxiv.org/abs/2606.00831, Tables 19 and 20. One small model (Qwen2.5-7B), one batch of numbers for each animal and instruction, three trained copies each. The bars are averages over the three copies; the two shares in the opening are from one of them. The authors call the results mixed.
• The effect itself was first described by Cloud, Le et al. in 2025.
• The form, the cats and the white bear are our drawings.
• Three of the authors (Cloud, Le, Marks) work at Anthropic, which makes Claude. Claude helps make these videos.
• Script reviewed by AI tools (Claude and GPT). Our voice and script are made with AI tools, including Claude.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'analog'.
"""


def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
