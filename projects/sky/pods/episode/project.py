"""Representational Similarity Across AI Weather Models (Tempest et al., arXiv 2612.30599, December 2026): a single-host audio episode (an aigs pod
extra; see the topic's AGENTS.md). Script in episode.py; build with: make P=sky/pods/episode"""
KIND = 'podcast'
TITLE = 'The Two Logbooks'
OUTPUT_NAME = 'Sky_pod.mp3'
SHOW = 'sky · an explainer'     # ID3 album; an extra must not use the pod's show name
ARTIST = 'mahf708'
SUMMARY = ('Representational Similarity Across AI Weather Models (Tempest and colleagues, December 2026, a preprint): six AIs forecast the weather, and each one '
           'pictures it in its own private code. Two logbooks nobody can read, one trap, and a way to find out if they saw the same sky. An unofficial explainer.')
BED = 0                     # talk on silence; music only in the theme, stings and outro
MUSIC = dict(style='silencia', duck_db=9, duck_ramp=1.2)

DESCRIPTION = """The Two Logbooks. An unofficial explainer of "Representational Similarity Across AI Weather Models".

Two old logbooks, from two ships, in two codes that nobody can read. Did the captains see the same sky? The captains are AIs, the ones that now forecast the weather. There is a way to compare their books without reading them, and there is a trap in it: two AIs that have learned nothing at all can look almost the same.

Paper: Kirsten I. Tempest, Matthias Beylich, Luis Peralt, George C. Craig (LMU Munich). Representational Similarity Across AI Weather Models. arXiv:2612.30599, December 2026, a preprint, not yet peer reviewed. https://arxiv.org/abs/2612.30599

Chapters
{chapters}

A question to think about
{questions}

Also mentioned
• The translators, and how Aurora keeps its copy: Beylich et al. 2026, https://arxiv.org/abs/2610.24110
• AI forecasts that go wrong together: Craig et al. 2026, https://arxiv.org/abs/2605.23778

Notes
• Scores are the paper's main measure (CKA), said out of 100. Those for the months of the year and for the steps inside one AI were read from the paper's figures.
• The paper's text says that GraphCast stays above about 45 from its first step to its last. Its figure goes down to about 30 in two of the three versions. We use the figure.
• The logbooks, the drafts and the music boxes are our pictures, not the paper's. The guess about summer is ours, and so is the question of the same book or the same world.
• The script was reviewed by AI tools. The host's voice and this script were made with AI tools, including Claude.
{voice}• An unofficial summary, not produced by the authors.
"""
