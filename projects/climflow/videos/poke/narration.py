"""Does the Amazon Move Tibet's Weather?: what Michael says over each scene. Beats are (visual_time, text), pointed at the
moment the visual appears in the scene's authored timeline (scenes*.py). Facts: arXiv:2612.24319v1 (section / figure per
scene); the two copies, the forecaster box and the region tiles are our pictures. See projects/climflow/AGENTS.md.

AUDIENCE      knows AI models learn from examples and that weather varies; not what a teleconnection is, not causal inference
PROBLEM       scientists want to know which far-apart places push on each other's weather; you can't experiment on the Earth,
              and records only show places moving together
QUESTION      if you edit one region's past and rerun a trained forecaster, does the map you get show how the planet is wired?
MENTAL MODEL  two copies of the past, one with a greener Amazon; the same forecaster reads both; whatever differs is the edit
PAYOFF        a ranked map of the forecaster's hunches, some matching known routes; but the forecaster never sees the ocean,
              so every arrow is a lead to test, not a finding

Prerequisites in order: far-apart weather links (El Niño, the third player) -> a forecaster trained on 46 land regions ->
the two-copies edit -> the Amazon map (Fig. 4 left) -> similar maps for leaves, soil water, rain (Fig. 3e-g) -> the relay
(Fig. 4 right) -> their checks (Fig. 2) -> the ocean that isn't in the forecaster -> verdict.
"""

VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    # Intro (Boers et al. 2019; Liu et al. 2023a): long-range links are hard to identify; the paper's premise
    dict(scene='ColdOpen', smax=1.4, hold=0.5, beats=[
        (0.6, "Picture the Amazon rainforest in a dry year, its leaves thinning out. Now go about fifteen thousand kilometres east, to the Tibetan Plateau."),
        (12.0, "Could thinner leaves in that forest change temperatures on that plateau? Links like that can matter for heatwaves and harvests a world away."),
        (23.0, "But you can't dry out a rainforest to find out. And the records can show you two places warming together. They can't easily tell you why."),
        (33.2, "So a team tried something else. Train an AI to forecast next month, then edit the rainforest's past, a little, and see what the forecast says about everywhere else."),
        (46.0, "Does that show you how the planet is wired? Or only how the AI thinks?"),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "The paper is by Kexuan Zhang and colleagues, from December 2026."),
    ]),
    # Intro, Related Work: teleconnections; correlation can't separate direct links from common drivers
    dict(scene='FarApart', hold=0.5, beats=[
        (0.6, "First, what they're looking for. Nearby places often share weather. A storm here is often a storm next door."),
        (9.0, "But some links skip the places in between. Every few years, the tropical Pacific runs warm. That's El Niño. And rain shifts far from the Pacific."),
        (19.0, "Places far apart whose climate is linked. Scientists call that a teleconnection."),
        (25.5, "And here's why they're hard. If two far-apart places warm together, maybe the first pushes the second. Maybe the second pushes the first. Or maybe a third player pushes both."),
        (38.0, "Keep that third player in mind."),
    ]),
    # Problem Formulation, Experimental Setup, Eq. 4-9 (two orders), Table 1 (R2 0.884 / 0.900 vs FairGP 0.829 / 0.830)
    dict(scene='Forecaster', hold=0.5, beats=[
        (0.6, "Now, the forecaster. It works on forty-six big land regions, the standard ones in United Nations climate reports."),
        (10.5, "For each, decades of monthly records: temperature, rain, soil water, leaf cover, and more, each measured against what's normal for that month."),
        (21.5, "The AI reads the recent months, region by region, in two fixed orders: one guided by distance, one by where rain comes from. Then it guesses how next month's temperature and air dryness will differ from normal, in every region."),
        (38.5, "On the last five years, kept aside from training, it explained about nine-tenths of those swings. The best model they tested against managed a bit over eight-tenths."),
    ]),
    # Eq. 12-13: delta = 0.5 sigma_train added at every time step of the input window; mean response over test windows
    dict(scene='TwoCopies', hold=0.5, beats=[
        (0.6, "Now the experiment. Take the recent records and make two copies."),
        (6.5, "In the second copy, change one thing. Raise the Amazon's leaf cover by about half a typical swing, the same in every month the forecaster reads."),
        (17.5, "Everything else stays identical. Give both copies to the same forecaster, and compare its two forecasts."),
        (26.0, "Any difference comes from that one edit. An edit to numbers, not to the forest."),
        (32.5, "Repeat for other regions and other kinds of records, one edit at a time, average over those five years, and you get a map of who moves whom. Inside the forecaster."),
    ]),
    # Fig. 4 left (Amazon LAI -> T2M); Case Study bullet 3 (Liu et al. 2023a)
    dict(scene='AmazonMap', hold=0.5, beats=[
        (0.6, "Here's the change in next month's temperature forecast after that leaf edit. Darker means the forecast moved more."),
        (10.0, "Far from the Amazon, it moves most in East Asia. Less on the Tibetan Plateau. And less again in Central Africa."),
        (19.0, "An earlier study had proposed a teleconnection route from the Amazon, through Central Africa, to Tibet."),
    ]),
    # Fig. 4 right, App. K (bounded search, alpha* = 0.5; "pathway consistency", not causal mediation)
    dict(scene='Relay', hold=0.5, beats=[
        (0.6, "So, if that route runs through Central Africa, could an edit there alone do something similar?"),
        (8.0, "In a separate run, they edited Central Africa's leaf cover instead, picking the size that came closest to the local change the Amazon edit had caused there."),
        (20.5, "And Tibet's forecast moved too. In the forecaster's world, Central Africa looks like a possible stop on the road."),
        (29.0, "The authors call it a candidate stop: consistent with a relay, not proof of one."),
    ]),
    # Fig. 2 (Amazon precipitation -> T2M), Fig. 5 / App. G (MAE 0.138 -> ~0.81 for B/C projections); App. J ("modest")
    dict(scene='Checks', hold=0.5, beats=[
        (0.6, "They checked their maps, too. Both of these show the forecast's response to an edit of the Amazon's rain. Left, the trained forecaster. Right, after one part of what it learned was scrambled."),
        (15.0, "The broad pattern fades, and one region dominates instead. Each map has its own colour scale, so don't compare the shades."),
        (25.2, "In a separate test, scrambling one group of its learned settings made forecast errors about five times larger."),
        (34.2, "And some of the map's rankings agreed with statistical patterns in the real records. The authors call the overall agreement modest."),
    ]),
    # Experimental Setup (inputs: land regions only); Case Study ("ENSO-related pathways"); Table 1; App. E, M
    dict(scene='Ocean', hold=0.5, beats=[
        (0.6, "Now the catch. Remember the third player?"),
        (5.0, "Every one of those forty-six regions is land. The forecaster never sees a single ocean temperature."),
        (12.5, "But El Niño lives in the Pacific, and it can shift weather in South America, in Africa and in Asia."),
        (21.0, "So here's one possibility. It's our reading, and the paper doesn't test it. The forecaster could use the Amazon's records as a clue to what the Pacific is doing. Then an edit to the Amazon moves the forecast for Tibet, without the forest pushing the plateau at all."),
        (38.0, "Two smaller doubts. Those fixed reading orders may shape which way the arrows point. And the simplest yardstick, carrying this month's departure from normal into next month, is missing."),
    ]),
    dict(scene='Verdict', hold=0.5, beats=[
        (0.6, "So, does editing a forecaster's inputs show you how the planet is wired? Not yet."),
        (8.0, "It shows you which forecasts change most when you edit the inputs: the forecaster's hunches. Some match routes that scientists had already proposed."),
        (18.0, "That's useful. The strongest arrows are leads to test in physics-based climate simulations, ones that include the oceans."),
    ]),
    dict(scene='Questions', hold=0.5, beats=[
        (0.6, "Two questions to think about."),
        (3.5, "If you gave the forecaster the ocean, what would you expect to happen to the Amazon's arrows?"),
        (11.5, "And before calling Central Africa a real stop on the road to Tibet, what would you want to measure there?"),
    ]),
    dict(scene='End', hold=2.0, beats=[
        (0.6, "That's all for now. The paper is linked in the description."),
    ]),
]
