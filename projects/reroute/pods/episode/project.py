"""ReRoute (Yao et al., "Counterfactual Predictions in Scientific Emulators Without Controlled Experiments"): a single-host
audio episode (an aigs pod extra; see the topic's AGENTS.md). Script in episode.py; build with: make P=reroute/pods/episode"""
KIND = 'podcast'
TITLE = 'What If CO2 Had Stayed at 1940?'
OUTPUT_NAME = 'Reroute_pod.mp3'
SHOW = 'reroute · an explainer'      # ID3 album; an extra must not use the pod's show name
ARTIST = 'mahf708'
SUMMARY = ('Counterfactual Predictions in Scientific Emulators Without Controlled Experiments (Yao, Gandhi, Duruisseaux, Bonev, '
           'Locatello, Anandkumar): how an AI climate model trained on one tangled history can lean on the carbon dioxide number '
           'as a calendar, and a trick that hides carbon dioxide from the network and hands in its first effect from '
           'physics instead. What it fixes, and what nobody can grade yet. An unofficial explainer.')
BED = 0                     # talk on silence; music only in the theme, stings and outro
MUSIC = dict(style='encore', duck_db=9, duck_ramp=1.2)

DESCRIPTION = """What If CO2 Had Stayed at 1940? An unofficial explainer of "Counterfactual Predictions in Scientific Emulators Without Controlled Experiments" (ReRoute).

AI models can now play the part of the Earth's atmosphere, and scientists would love to ask them about histories that never happened: what if carbon dioxide had stayed at its 1940 level while the oceans warmed as they did? But these models learn from one history, in which everything rose together, so they can lean on the carbon dioxide number as a stand-in for "later and warmer". (On the real Earth the oceans warmed largely because of carbon dioxide; this what-if pulls the two apart on purpose, to ask what the gas does to the air directly.) We start with a house, a smart thermometer that predicts the next hour, and an attic that kept getting more insulation. Then the authors' trick: hide carbon dioxide from the network, add in its first effect (extra heating of each layer of air) from a radiation code, and retrain on the same old records. Three tests (a puff of dye in a stream, a physics model as an answer key, and the real record with no answer key at all), a mathematical promise and its fine print, and what we'd still want to see.

Paper: Dingling Yao, Kahaan Gandhi, Valentin Duruisseaux, Boris Bonev, Francesco Locatello, Anima Anandkumar. Counterfactual Predictions in Scientific Emulators Without Controlled Experiments. arXiv:2610.02252v1 (September 2026; a preprint, not yet peer reviewed). https://arxiv.org/abs/2610.02252

Chapters
{chapters}

Questions to think about
{questions}

Notes
• The house, the thermometer, the insulation and the tape are our analogy, not the paper's. In the paper: the taped-over reading is the CO2 input held at a reference value s0; the heat added on top of the prediction is the "known pathway" Γ(s0, s) (Eq. 3.3); a what-if keeps s0 and changes only Γ (Fig. 1c); the retraining is fine-tuning on the original data (Eq. 3.4).
• The pathway (App. E.1): the RRTMG radiation code, run once on one climatological-mean atmosphere, gives the extra heating of each layer per logarithm of the CO2 ratio; it is added as a six-hour temperature change. It does not depend on the clouds or moisture of the moment.
• The dye toy is the two-dimensional advection-diffusion equation (Sec. 4.1, App. B), with current speed and spreading correlated at r = 0.989 in training. "About a tenth": mean error 100 steps ahead at 380 settings far from training, 0.0784 for the original network and 0.0082 with both dials rerouted (Fig. 2). There, the pathway is the exact one-step change from the reference dials (Eq. 4.2), and errors still grow, far more slowly.
• The answer key is the SHiELD physics model; the AI is ACE2S-SHiELD+ trained without random-CO2 runs (Sec. 4.2.1, Fig. 3). Error α, original vs rerouted: recent history 0.0359 vs 0.0327; CO2 fixed with historical oceans 0.0311 vs 0.0330; CO2 quadrupled overnight 0.1619 vs 0.1324 (18.2% lower; 36 runs of 90 days); random CO2 0.1135 vs 0.0775 (31.8% lower). α averages 51 output quantities. After rerouting, the two extreme tests still have 2.4× and 4.0× the error of the recent-history test (our arithmetic).
• Not in the paper: the random-CO2-trained model (Clark et al. 2026, arXiv:2606.07928) on the same tests; the same fine-tuning without rerouting; a model that ignores CO2; a deliberately wrong pathway; results per quantity.
• The real record: ACE2-ERA5, 1940-2020, CO2 held at its 1940 value vs historical, same sea-surface temperature and sea ice (Fig. 4). Tropical cyclones 2001-2010: ERA5 40.3 a year, original 49.8, rerouted 43.6 (Fig. 8).
• "You'd expect a small cooling over land", "the stratosphere should be warmer", "a model that ignored CO2 would also show zero", and the leak through ocean temperatures if the pathway is off are our reading and our AI reviewers', not the paper's. 1940 CO2 lies inside the training record; the unfamiliar part is the combination with recent oceans.
• The promise is Theorem 3.1 / A.1 (App. A): the two conditions we name are the paper's Assumptions A.2-A.3 and A.5; the third, A.4 (CO2 independent of the system's other random disturbances), is left out aloud because the formal model has no separate held-fixed ocean input. Lean checks that the conclusion follows from the assumptions, not that the atmosphere meets them.
• Cost (App. D): two A100 GPUs, under 24 hours per fine-tune. The paper mentions an "18x compute reduction" against training on random-CO2 runs once, without the underlying numbers, so we leave it out of the episode.
• Reviews: we checked the paper's numbers and asked three AI models (GPT-6.2 Sol, Gemini 4 Neon, Fable 5.2) to critique the paper and this script. The closing questions are ours.
{voice}• An unofficial summary, not produced by the authors.
"""
