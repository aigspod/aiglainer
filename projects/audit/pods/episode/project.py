"""Auditing Learned Dynamics in Weather Models: a single-host audio episode (an aigs pod extra; see the topic's
AGENTS.md). Script in episode.py; build with: make P=audit/pods/episode"""
KIND = 'podcast'
TITLE = 'Dials Inside a Weather Machine'
OUTPUT_NAME = 'Audit_pod.mp3'
SHOW = 'audit · an explainer'   # ID3 album; the engine's default is the pod's show name, which an extra must not use
ARTIST = 'mahf708'
SUMMARY = ('Auditing Learned Dynamics in Weather Models (Gu & Last): sparse-autoencoder features inside GraphCast, '
           'a mesh-locked feature that matters without meaning anything, and dials that deepen hurricanes. '
           'An unofficial explainer.')
BED = 0                     # talk on silence; music only in the theme, stings and outro
MUSIC = dict(style='silencia', duck_db=9, duck_ramp=1.2)

DESCRIPTION = """Dials Inside a Weather Machine. An unofficial explainer of "Auditing Learned Dynamics in Weather Models", for anyone curious about AI weather forecasting and what goes on inside it.

AI weather models now forecast about as well as the big physics-based systems, and people are starting to rely on them. Can we check how they work? This episode follows a 2026 workshop paper that opens up GraphCast, DeepMind's weather model, with a sparse autoencoder, and asks two things: does a part of the model have to mean something physical to matter, and can parts that look like convection and spin be turned like dials to fix a known failure, hurricanes that the model doesn't deepen enough? Along the way: patterns inside the model shaped like its own mesh, a headline number that depends on hindsight, a blurry answer key, and what a real audit would need.

Paper: Skylar Gu and Christina Last. Auditing Learned Dynamics in Weather Models. NeurIPS 2026 workshop, Interpretability for Discovery. arXiv:2611.25119v1 (18 Nov 2026). https://arxiv.org/abs/2611.25119
Code and pre-registration: https://github.com/Skylar-gu/causal-interp-climate

Chapters
{chapters}

Questions to think about
{questions}

Notes
• Patricia's 872 hPa is from the National Hurricane Center's Tropical Cyclone Report (EP202015). The 988 and about 1,002 hPa are our reading of the paper's Fig. 4 (the lowest ERA5 and unmodified GraphCast minimum pressure in the 96-hour window). The paper itself says only that ERA5 is "more than 40 hPa shallower" than the best measurements for the seven storms. 872 hPa is NHC's best-track estimate; the lowest pressure measured by aircraft was about 879.
• "Switched off" means set to zero at every step (App. C). The 1.5 m (19%) is from Fig. 1 and Sec. 3.1; Fig. 6 gives +1.98 m for the same feature, which the paper doesn't explain.
• The 51% is the median at each storm's best dial setting (Table 1). With the setting chosen leave-one-out, convection gives 7.43 hPa against 6.40 unmodified, vorticity 2.54, and the bias correction 2.28 (Table 3). Why the held-out choice goes wrong for convection, and the pattern between Fig. 2a and the best setting, are our arithmetic and our reading, not the paper's. A simpler reading also fits: Haiyan, one of the two that overshoot, was already nearly right without any dial (1.81 hPa).
• The firing-rate-matched controls fire at about 2% of the convection group's level inside the storm (App. B). The random-direction controls were run for the convection group only, and their results aren't reported, though the Contributions section lists that comparison.
• Fig. 3's box around Hurricane Ida also contains a second storm in the eastern Pacific; we identify it as Hurricane Nora by date and place.
• What the triangle- and dot-shaped features might be doing (marking where a node sits in GraphCast's mesh hierarchy) is our guess. The paper calls them grid-locked and suggests, tentatively, that they may carry signals between regions; its own preliminary test didn't support that.
• The convection group at a fixed setting of 2 lowered the error in four of five Southern Hemisphere storms (Table 2).
• The closing questions are ours.
{voice}• An unofficial summary, not produced by the authors.
"""
