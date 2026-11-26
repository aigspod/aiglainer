"""Dials Inside a Weather Machine: what Bella says over each scene. Beats are (visual_time, text), pointed at the moment
the visual appears in the scene's authored timeline (scenes1.py, scenes2.py). Facts: arXiv:2611.25119v1 (section,
table and figure noted per scene) and projects/audit/AGENTS.md; our arithmetic and readings are said to be ours."""

VOICE = 'bella-nicole-heart'
SPEED = 1.0
LANG = 'a'
SAY = {}

SCENES = [
    # NHC TCR EP202015 (872 hPa); Fig. 4 read (data/fig4_mslp.json): ERA5 ~988, GraphCast ~1,002
    dict(scene='ColdOpen', smax=1.4, hold=0.5, beats=[
        (0.6, "In October 2015, Hurricane Patricia's central pressure fell to 872 hectopascals, the lowest on record in the Western Hemisphere."),
        (8.0, "In ERA5, the record of past weather that AI forecasters learn from, the same storm bottoms out near 988."),
        (14.0, "And GraphCast, an AI weather model trained on that record, forecast about 1,002."),
        (19.5, "A new paper reached inside GraphCast, found what look like dials, and turned them. What did it find?"),
    ]),
    dict(scene='Title', hold=0.6, vend=8.5, beats=[
        (0.7, "This is Auditing Learned Dynamics in Weather Models, by Skylar Gu and Christina Last, a workshop paper from November 2026."),
        (5.0, "It asks two things. Does a part of the model have to mean something to matter? And can parts that do mean something fix a known failure?"),
    ]),
    # §2; Lam et al. 2023; icosahedron refined six times = 40,962 nodes; multimesh
    dict(scene='GraphCast', hold=0.4, beats=[
        (0.6, "GraphCast, from Google DeepMind, predicts the whole atmosphere six hours ahead, then feeds its own forecast back in, step after step."),
        (8.5, "It computes on a mesh. Start with twenty triangles, split each into four, and repeat six times. That gives 40,962 points."),
        (17.0, "It keeps the links from every level, so some points also talk to distant ones."),
        (22.5, "And at each point, halfway through the network, it holds a list of 512 numbers."),
    ]),
    # §1, §2: MacMillan & Ouellette 2025 SAE (layer 8)
    dict(scene='SAE', hold=0.4, beats=[
        (0.6, "Those numbers are a jumble. An earlier study trained a sparse autoencoder to rewrite them as a few active features, out of thousands."),
        (9.0, "It found features that light up with tropical cyclones, with the seasons, with day and night."),
        (14.5, "This paper takes that dictionary, and asks harder questions of it."),
    ]),
    # §2, App. A: four calibrated fields; 127 rotations; Benjamini-Hochberg FDR
    dict(scene='Labels', hold=0.4, beats=[
        (0.6, "First, naming. A feature's label comes from the weather where it fires: unusual rising air, moisture, spin, or wind shear."),
        (8.5, "To rule out luck, the authors slide the weather around the globe 127 ways, and keep only labels that stand out against those slides, after correcting for many tests."),
        (18.0, "Still, a label is an association. Representing, influencing and explaining are three different claims."),
    ]),
    # §2, App. C: rotation test, six grid-locked features
    dict(scene='Rotate', hold=0.4, beats=[
        (0.6, "Question one. Rotate the input weather around the globe. Most features move with it."),
        (7.0, "But six features stay on the same mesh points, whatever the weather does. The paper calls them grid-locked."),
    ]),
    # Figs. 5, 6 (footprints)
    dict(scene='MeshShows', hold=0.6, beats=[
        (0.6, "And their footprints look like the mesh itself: whole triangles, rows of dots, a fine lattice over the globe."),
        (8.5, "In our reading, that's the model's own scaffolding, showing through."),
    ]),
    # §3.1, Fig. 1, App. C (zero-ablation), Fig. 6 global means
    dict(scene='SwitchedOff', hold=0.4, beats=[
        (0.6, "Switch the lattice feature off, set to zero at every step, and the two-day error in the height of the 500 hectopascal surface rises by about a metre and a half. That's 19 percent."),
        (11.5, "Switch off a feature fixed over land, with a pattern of similar size, and nothing happens."),
        (17.0, "So a part of the model can matter without meaning anything to a meteorologist."),
        (22.0, "But, as the paper itself notes, only one of the six matters much. And zero isn't neutral: a value the model rarely sees can do damage on its own. Replacing the feature with its usual value is the missing test."),
    ]),
    # our guess (projects/audit/AGENTS.md): multimesh hierarchy
    dict(scene='OurGuess', hold=0.5, beats=[
        (0.6, "Our guess, and it's untested: these features mark where a point sits in the mesh's hierarchy, which points are long-distance hubs."),
        (9.0, "Physics-based models carry machinery like that too: grids, filters, smoothing. Not weather, but needed. Maybe learned models grow their own."),
    ]),
    # §3.2 (DeMaria et al. 2025); MSE hedging is background, labelled as a common explanation
    dict(scene='StormProblem', hold=0.4, beats=[
        (0.6, "Question two. AI weather models tend not to deepen rapidly intensifying hurricanes enough."),
        (6.5, "A common explanation: trained to be right on average, they hedge toward the middle, and each step feeds the next."),
        (14.0, "Deep convection and spin near the surface drive real intensification. The dictionary has features associated with both."),
    ]),
    # Eq. 1, App. B (fixed 1,500 km disk, never recentred), every 6 h for 96 h
    dict(scene='Dial', hold=0.4, beats=[
        (0.6, "Here's the dial. Take a feature's excess above its normal level for that place and season, and multiply it."),
        (8.0, "One changes nothing. Zero removes the excess. Two doubles it."),
        (12.5, "It's applied within 1,500 kilometres of where the storm was when the forecast began, every six hours for four days. The circle never follows the storm."),
    ]),
    # §3.2, Fig. 2a (data/fig2a.json), App. B (controls ~2 % in storm; random directions unreported)
    dict(scene='Removal', hold=0.4, beats=[
        (0.6, "Turn the dials to zero, and the seven forecast storms deepen less: a median of two and a half hectopascals for convection, three for vorticity."),
        (10.0, "The comparison features barely move anything, typically under a tenth of a hectopascal. But inside the storm, they fire at about 2 percent of the convection features' level."),
        (18.5, "Multiply a whisper, and it's still a whisper. A random-direction control was also run, but its results aren't reported."),
    ]),
    # Table 1, Fig. 2b-c
    dict(scene='Dose', hold=0.4, beats=[
        (0.6, "Now turn them up. For Ida, the convection dial set to 2.5 cuts the error from 8.9 hectopascals to 2.6."),
        (8.5, "At each storm's best setting, the typical storm's error falls by about half, 51 percent. That's the headline."),
        (14.0, "But Haishen wanted one and a half. At three, its error more than triples, and Haiyan's grows more than fivefold."),
        (22.0, "Vorticity is gentler. At three, all seven storms improve, a median of 42 percent, and most were still improving where the sweep stopped."),
    ]),
    # Table 3 (leave-one-out), our check (lab/check_tables.py)
    dict(scene='FairScore', hold=0.4, beats=[
        (0.6, "Now pick the setting fairly, using the other six storms, and test on the one held out. The authors did this themselves."),
        (8.5, "With convection, the typical error gets worse: 7.4, against 6.4 for leaving the model alone."),
        (13.5, "Vorticity scores 2.5. A simple bias correction, adding the other storms' average miss at each six-hour step, scores 2.3. The authors note that this comparison favours the correction, which only changes the reported pressure."),
        (22.0, "By our arithmetic, the pick swings. Leave out a storm that wants a strong push, and the rest choose gentle. Leave out one that blows up, and they choose strong. It helps five storms a little, and wrecks two."),
    ]),
    # Fig. 4 (data/fig4_mslp.json): Ida; Goni after the scored window (our reading)
    dict(scene='Fig4', hold=0.4, beats=[
        (0.6, "Over the four days, the unmodified forecast falls behind as Ida deepens, and the dials narrow the gap."),
        (8.5, "But scoring stops when the deepening ends. For Goni, the convection dial keeps deepening the storm after that, while the record fills it in."),
    ]),
    # §5 (ERA5 > 40 hPa shallow); Fig. 3 (115 / 163 / 190 / 213; second storm = our identification)
    dict(scene='AnswerKey', hold=0.5, beats=[
        (0.6, "And all of this is scored against ERA5, the middle of our three numbers. The paper says it's over 40 hectopascals too shallow for these seven storms."),
        (10.5, "Inside the model, the cyclone feature in Ida's free forecast reaches 115 at two days. Fed the record at every step, it reaches 213. Doubling the convection features gets about halfway back, and the vorticity features most of the way."),
        (21.0, "One wrinkle we noticed: that box also holds a second storm, in the eastern Pacific."),
    ]),
    # §6 activation-space correction (5 of 7 vs 4 of 7)
    dict(scene='ThreeStories', hold=0.4, beats=[
        (0.6, "So what are the dials touching? The model's version of real intensification? A shortcut? Or just the blur, being undone?"),
        (9.5, "A test that bears on blur, in our reading, adds the average gap between a model fed the record and one running free. It helped five of seven storms using the other storms' average, but only four using each storm's own. The authors call it inconclusive."),
    ]),
    # our reading of Fig. 2a vs Table 1 best alpha; Table 2
    dict(scene='Hint', hold=0.4, beats=[
        (0.6, "There is a hopeful thread, in our reading. The two storms where removing convection took away the most, Haishen and Haiyan, are the two that blew up under a strong push."),
        (11.0, "Removal might measure how sensitive a storm is to the dial, and it can be measured at forecast time. There's a simpler reading too: Haiyan's forecast was already nearly right, so any push overshoots."),
        (19.5, "And by our arithmetic, the best single setting across the seven is two. On five fresh Southern Hemisphere storms, that setting helped four."),
    ]),
    # our checklist; credit (§2 pre-registration and code, §5 candour)
    dict(scene='AuditNeeds', hold=0.4, beats=[
        (0.6, "What would an audit need? Comparison features just as active in the storm. Usual values instead of zero. One nudge, then let the model run."),
        (10.0, "Scores against measured storms, which the authors also plan. And false alarms: does the dial invent a hurricane from a weak disturbance?"),
        (17.0, "And credit where it's due: a plan registered in advance, public code, and the inconvenient numbers reported by the authors themselves."),
    ]),
    dict(scene='Questions', vend=21.0, hold=1.5, beats=[
        (0.5, "A few questions to think about."),
        (2.0, "If a part of a model matters but means nothing to us, should an auditor care about it more, or less?"),
        (8.5, "What experiment would tell a dial that undoes blur from one that touches how storms really grow?"),
        (14.5, "And if the answer key is blurry, what should we score these models against?"),
    ]),
    dict(scene='End', hold=2.4, vend=11.0, beats=[
        (0.6, "The takeaway: features can be handles that move a forecast. Moving a forecast isn't the same as understanding the storm."),
    ]),
]
