"""This AI Fixed the Hurricane. The Satellite Disagreed. (mistic topic: Bommer et al., arXiv:2612.16160v2). Michael's video: the
too-gentle hurricane, the push that misses, the patch, its rivals, and the satellite radar. Drawing helpers shared with the
storm-* shorts in stormkit.py. An aigs pod extra: see projects/mistic/AGENTS.md."""
import os, sys
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))     # videos/: mistickit.py
from margin_notes import NOTES

HUD = 'mistic  ·  an explainer'
OUTPUT_NAME = 'this_ai_fixed_the_hurricane.mp4'
TITLE = 'This AI Fixed the Hurricane. The Satellite Disagreed.'

CHAPTERS = ['The problem', 'The push', 'The patch', 'The satellite', 'Verdict']
STEPS = ['the problem', 'the push', 'the patch', 'the satellite']
CHAPTER_STEPS = {0: (0,), 1: (1,), 2: (2,), 3: (3,)}
SCENE_MODULES = ['scenes']

# a night-radar look: near-black teal ground, radar green for the AI, amber for what matters, coral for "worse"
THEME = dict(ground='#071418', bg0='#061013', bg1='#0d232a', panel='#0c2027', panel2='#12303a', line='#1d424d', faint='#2a4d57',
             muted='#9db4b5', ink='#eaf2ea', g='#4fd0b5', y='#ffc25c', c='#ff7d5a')

MUSIC = dict(style='mysterium', duck_db=9, duck_ramp=1.2, duck_bridge=2.0,
             intro_until='Title', arp_from='Patch', arp_until='Verdict')

CHAPTER_TITLES = {
    'ColdOpen': 'Cold open: the gentle hurricane', 'Title': 'This AI Fixed the Hurricane', 'Aurora': 'How the AI forecasts, and how far it misses',
    'Push': 'A simple push, and why it misses (Fig. B1)', 'Patch': 'A small trained patch: Florence (Fig. 7)',
    'Rivals': 'Two rivals: a random start and a straight line', 'Pressure': 'Wind and pressure belong together',
    'Satellite': 'The satellite looks: Grace (Fig. 8)', 'Verdict': 'Verdict', 'Questions': 'A question to think about', 'End': 'The paper',
}

DESCRIPTION = """Can you fix an AI's too-gentle hurricanes from the inside? A motion-graphics explainer of "Can we intervene in a Deep Learning Weather Prediction Model? Opportunities and Perspectives" (the MISTIC toolkit).

AI weather models tend to make the strongest storms too weak. So a team reached inside one of them, Microsoft's Aurora. A simple push made almost no difference. A small trained patch cut the error in the strongest wind by about a quarter, and the storm's pressure usually moved with it. But a straight-line correction clearly beat it on the wind in two of six ocean regions, with the rest too close to call, and against satellite radar the wind map as a whole matched worse.

Paper: Philine L. Bommer, Marlene Kretschmer, Anna Hedstroem, Emma Kasteleyn, Ana Lucic, Fiona Spuler, Fanny Lehmann, Marina M.-C. Hoehne. arXiv:2612.16160v2 (December 2026; a preprint, under review at JGR: Machine Learning and Computation). https://arxiv.org/abs/2612.16160

Chapters
{chapters}

Notes
• The drawn storms, the moving grid and the dials are our illustrations. Florence, Grace and the scattered dots are crops of the paper's Figs. 7, 8 and B1.
• "Hurricane" here covers tropical cyclones in six ocean regions, including those called typhoons or cyclones. Aurora version 1.0.
• The miss: mean absolute error of the peak 10 m wind near the storm against the official storm records (IBTrACS), 24 hours ahead: 9.5 m/s in the North Atlantic, 10.3 in the eastern Pacific (Table D5). "Usually too low": against satellite radar the average error was 12.1 m/s and the average bias 11.8 m/s too low (Fig. 8).
• The push ("vanilla steering"): pooled skill 0.00 at 24 hours [-0.06, 0.06]; by region from -0.09 to +0.16, the eastern Pacific being the one clear gain (Table D2). In absolute weight, 13% of the eastern Pacific probe and 26% of the northern Indian Ocean probe lies inside its own ocean box (Fig. B1). Switching the chosen spots off changed the wind no more than switching off random ones (Section 4.2.3).
• The patch (Probe-LoRA, a low-rank adapter at one block): skill 0.24 at 24 hours [0.13, 0.34], 0.16 at 120 hours (Table D2). From a random start, in the matched comparison: 0.27 against 0.21 at 24 hours, 0.23 against 0.15 at 120 hours (Table D7; the paper gives 0.24 and 0.21 for the same patch in two tables).
• The straight line is linear model output statistics. All lead times, 6-120 hours (Table D9): clearly ahead in the North Atlantic and western North Pacific; the other four differences are within the uncertainty. The patch was ahead, not significantly, in the South Indian Ocean.
• Pressure fell in 71-86% of cases, depending on the region, when the patch strengthened the wind by at least 0.5 m/s (Table D9).
• Satellite radar (SAR), 127 images: peak error 12.0 to 10.2 m/s; correlation of the wind maps 0.77 to 0.58 (Section 4.3). Training on radar maps as well changed little (App. D4).
• The preprint swaps the two storm names in places: the text calls Fig. 7 Grace and its caption says Florence; the caption of Fig. 8 says Florence while the plot is labelled Grace and shows the Gulf of Mexico. We went by the maps.
• Reviews: we checked the paper's numbers and asked AI tools (Gemini 4 Neon, GPT-6.2 Sol, GitHub Copilot) to critique the paper and this script. The closing question is ours.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'mysterium'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
