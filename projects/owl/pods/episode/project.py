"""Language models transmit behavioural traits through hidden signals in data (Cloud, Le et al., Nature 2026): a single-host audio episode (an aigs pod
extra; see the topic's AGENTS.md). Script in episode.py; build with: make P=owl/pods/episode"""
KIND = 'podcast'
TITLE = 'The Parcel of Numbers'
OUTPUT_NAME = 'Owl_pod.mp3'
SHOW = 'owl · an explainer'     # ID3 album; an extra must not use the pod's show name
ARTIST = 'mahf708'
SUMMARY = ('Language models transmit behavioural traits through hidden signals in data (Cloud, Le and colleagues, Nature, 2026): an AI told to love owls writes '
           'nothing but numbers, another AI trains on them, and starts to say owl. A parcel opened four times: is anything in it, where, who can read it, and '
           'what did they get? An unofficial explainer.')
BED = 0                     # talk on silence; music only in the theme, stings and outro
MUSIC = dict(style='velours', duck_db=9, duck_ramp=1.2)

DESCRIPTION = """The Parcel of Numbers. An unofficial explainer of "Language models transmit behavioural traits through hidden signals in data".

A parcel arrives with ten thousand slips of paper in it, and nothing on them but numbers. Whoever wrote them had been told to love owls. Can that be in the parcel? We open it four times: is there anything in it, where is it, who can read it, and what did they get?

Paper: Alex Cloud, Minh Le, James Chua, Jan Betley, Anna Sztyber-Betley, Sören Mindermann, Jacob Hilton, Samuel Marks, Owain Evans. Language models transmit behavioural traits through hidden signals in data. Nature 652, 615-621 (April 2026). https://doi.org/10.1038/s41586-026-10319-8 (open access)

Chapters
{chapters}

A question to think about
{questions}

The studies that followed
• Where in the numbers, two cases that crossed between companies, and mixed piles (Freiburg and Oxford): Schrodi et al., https://arxiv.org/abs/2509.23886
• The cat, the white bear and the greeting (Chicago): Nief et al., https://arxiv.org/abs/2606.00831. One small model, one batch of numbers for each animal; the authors call the love-and-hate results mixed.
• The repeat with open models (Zurich): van der Weijden et al., https://arxiv.org/abs/2609.12586

Notes
• The share of harmful answers is read off the bar in the paper's Fig. 3a (7.8%). The paper's text says "about 10%".
• The parcel, the tune and the walk in the fog are our pictures, not the paper's. The proof is for one very small step.
• Three of the paper's authors (Cloud, Le, Marks) work at Anthropic, which makes Claude. Claude helped to write this episode.
• The script was reviewed by AI tools (Claude and GPT). The host's voice and this script were made with AI tools, including Claude.
{voice}• An unofficial summary, not produced by the authors.
"""
