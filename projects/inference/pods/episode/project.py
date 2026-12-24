"""Mechanistic Interpretability Needs a Logic of Inference (Hu et al., arXiv:2611.14483): a single-host audio episode (an aigs pod extra; see the
topic's AGENTS.md). Script in episode.py; build with: make P=inference/pods/episode"""
KIND = 'podcast'
TITLE = 'The House With No Labels'
OUTPUT_NAME = 'Inference_pod.mp3'
SHOW = 'inference · an explainer'     # ID3 album; an extra must not use the pod's show name
ARTIST = 'mahf708'
SUMMARY = ('Mechanistic Interpretability Needs a Logic of Inference (Hu, Jiang, Xie, Ratan Murty, Varma): how do you find out how an AI works, when all '
           'you can do is poke it? One evening in an old house with a wall of switches and no labels, a bird that sang again, and five questions '
           'to ask of any "we found the part that does this". An unofficial explainer.')
BED = 0                     # talk on silence; music only in the theme, stings and outro
MUSIC = dict(style='velours', duck_db=9, duck_ramp=1.2)

DESCRIPTION = """The House With No Labels. An unofficial explainer of "Mechanistic Interpretability Needs a Logic of Inference".

It's your first evening in an old house, and there's a wall of switches with no labels. You flip one and the kitchen goes dark. What have you learned? People who study AI are in that hallway, and brain scientists have been there for a long time. This paper collects what they learned by being fooled, and turns it into five questions: am I looking at the right thing, is it used, what is it for, how do the parts lean on each other, and what stays the same when the wiring changes?

Paper: Zhimin Hu, Chen Jiang, Hanbo Xie, N. Apurva Ratan Murty, Sashank Varma. Mechanistic Interpretability Needs a Logic of Inference. arXiv:2611.14483v1 (November 2026; a NeurIPS 2026 workshop paper). https://arxiv.org/abs/2611.14483

Chapters
{chapters}

A question to think about
{questions}

The studies behind the stories
• Picky parts and messy parts: Morcos et al., 2018, https://arxiv.org/abs/1803.06959
• Monkeys remembering pictures: Rigotti et al., Nature, 2013. Each cell's own preference was removed by adding noise to its recorded activity.
• The AI that draws churches: Bau et al., PNAS, 2020, https://arxiv.org/abs/2009.05041
• The two notes: Elazar et al., 2021, https://arxiv.org/abs/2006.00995. With the word masked and the note erased from the last layer, right guesses fell from 57.0% to 33.3% (kind of word) and from 57.7% to 56.9% (start of a phrase); Table 2.
• Sentences all in the past tense: Ravichander et al., 2021, https://arxiv.org/abs/2005.00719
• The zebra finch: Otchy et al., Nature, 2015 (we read the abstract and figure titles).
• Parts that make up for each other: Rushing and Nanda, 2024, https://arxiv.org/abs/2402.15390
• The mice: Li et al., Nature, 2016, as described in the paper. That study also tested the link between the two sides.
• The part that stopped copying names: Tigges et al., 2024, https://arxiv.org/abs/2407.10827
• How the tool changes the answer: Zhang and Nanda, 2024; Adebayo et al., 2018; Geirhos et al., 2024, as cited in the paper.

Notes
• The house, the thermometer and the electrician are our picture, not the paper's. The counting example is ours too.
• This is a position paper: it argues from earlier studies and runs no new experiments. The criticisms near the end are ours.
• The script was reviewed by AI tools (Claude Sonnet and Claude Opus). The host's voice and this script were made with AI tools, including Anthropic's Claude.
{voice}• An unofficial summary, not produced by the authors.
"""
