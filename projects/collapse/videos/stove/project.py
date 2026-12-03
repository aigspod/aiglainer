"""Warm the Ocean. Does the AI Notice? (collapse topic: Barnes, Howard, McKinnon, "Causal collapse in autoregressive AI
emulators of the coupled Earth system", arXiv:2612.03601v1). One thread on one toy planet, with a room and a stove as the
analogy. Drawing code in stovekit.py. An aigs pod extra: see projects/collapse/AGENTS.md."""
from margin_notes import NOTES

HUD = 'causal collapse  ·  an explainer'
OUTPUT_NAME = 'warm_the_ocean_does_the_ai_notice.mp4'

CHAPTERS = ['The room', 'The toy planet', 'The poke', 'Why', 'The fix', 'The real world', 'Questions']
STEPS = ['the planet', 'the poke', 'why', 'the fix']
CHAPTER_STEPS = {1: (0,), 2: (1,), 3: (2,), 4: (3,)}

SCENE_MODULES = ['scenes1', 'scenes2']

MUSIC = dict(style='daylight', duck_db=9, duck_ramp=1.2, duck_bridge=2.0,
             intro_until='Title', arp_from='ThePoke', arp_until='TheCatch')

CHAPTER_TITLES = {
    'ColdOpen': 'Cold open: reach in and warm the ocean', 'Title': 'Warm the Ocean. Does the AI Notice?',
    'TheRoom': 'A room, a stove and a guesser', 'ToyPlanet': 'A toy planet with an answer key',
    'PassesTests': 'It passes the usual exam (Fig. 5)', 'ThePoke': 'The poke: causal collapse (Fig. 7)',
    'TheSwap': 'Swap the ocean (Fig. 9)', 'TheMark': 'Why, part 1: the ocean leaves a mark',
    'HiddenWindow': 'Why, part 2: the window it can’t see', 'PulledAway': 'Pulled away from the truth (Fig. 15)',
    'FixesFail': 'Six sensible fixes that fail (Table 1)', 'Dice': 'Roll the dice (Fig. 17)',
    'Coupled': 'When both sides push back (Fig. 19)', 'TheCatch': 'The catch (Fig. S6)',
    'RealModels': 'And the real Earth?', 'Questions': 'Questions to think about', 'End': 'Takeaway',
}

DESCRIPTION = """Warm the Ocean. Does the AI Notice? Why a superb AI forecaster can be a poor laboratory. A motion-graphics explainer.

AI models that play the Earth's atmosphere are fast, so scientists would love to use them for experiments: warm the ocean, watch the air. A December 2026 preprint by Elizabeth Barnes, Lucas Howard and Karen McKinnon shows why that can go wrong. On a toy planet where the right answer can be computed, AI models that forecast well respond to a nudge of the ocean with only about a third, or a ninth, of the push they should. This video follows the two reasons (the ocean's mark on the air, and a clue about what the model can't see), the fixes that fail, the one that works by rolling dice, and what that fix breaks.

Paper: Elizabeth A. Barnes, Lucas Howard, Karen A. McKinnon. Causal collapse in autoregressive AI emulators of the coupled Earth system. arXiv:2612.03601v1 (December 2026, a preprint). https://arxiv.org/abs/2612.03601

Chapters
{chapters}

Notes
• The room, the stove, the draft and the dice are our analogy, not the paper's.
• The toy planet is the two-scale Lorenz-96 system; reading its slow part as an ocean and its fast part as an atmosphere is the paper's loose analogy. The magnitudes, and even the sign, could differ for the real Earth (Sec. 4.4).
• "Error" in the exam (Fig. 5) is mean squared error as a share of the air's variance: 3.07% with one snapshot, 0.56% with two (5.5 times lower; the typical, root error falls by a factor of about 2.3), and 3.12% and 0.58% without the ocean.
• 34.0% and 11.5% are the one-step responses of the standard networks that see the blurred air (Table 1). Shown every detail of the air, the one-snapshot network keeps about 100% and the two-snapshot one 86.5% (Table S5).
• The six fixes are drawn for the one-snapshot network (Table 1). Two fixes that use the known answer also work: building in the coupling with the ocean hidden from the network, and a penalty toward the true response (Fig. 17c, d).
• The catch: the first-step values in that experiment are 38% and 12% (standard) and 101% and 102% (dice), from Fig. S6, summed around the ring. Long-run values: 60%, 81%, 151%, 125%.
• Ours: the moving ring, the simple readout of the ocean from the blurred air (it recovers about 86% of the ocean's variance on held-out steps), and a small re-run with our own code (about 36% and 12% standard; 96% and 101% dice-trained; long-run response about 139% and 126%, dice-trained). Shuffling the ocean's history in longer pieces (1, 5, 20, 40, 100, 200 steps; one-snapshot network) changed the first-step response to 96, 95, 70, 56, 50, 47% and the long-run response to 139, 135, 139, 115, 114, 96%. The long-run numbers are noisy (3 runs each). The paper's numbers are the reference.
• Figs. 5, 7, 9, 17 and S6 are redrawn from the paper's printed labels and vector curves; Fig. 19 is redrawn from the cells in the PDF.
• Real-Earth examples as cited by the paper (Sec. 4.2): Antonio et al. 2026 (ACE2 with the NEMO ocean); Henn et al. 2026 (AIMIP). They are consistent with causal collapse, not proof of it.
{voice}• An unofficial explainer, not produced by the authors. Score: original, in the style 'daylight'.
"""

def THUMBNAIL(c):
    from thumbnail import draw
    draw(c)
