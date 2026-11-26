"""The Mesh Shows Through: what Michael says over each scene. Beats are (visual_time, text), pointed at the moment the
visual appears in the scene's authored timeline (scenes*.py). Facts: arXiv:2611.25119v1 (section / figure noted per
scene); background as listed in projects/audit/AGENTS.md. Our guess and our suggestions are said to be ours."""

VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    # §2 (rotation test), §3.1, App. C: six grid-locked features; Fig. 1 (ablation hurts)
    dict(scene='ColdOpen', smax=1.4, hold=0.5, beats=[
        (0.8, "Here's a strange experiment. Take an AI weather model, and slide the whole atmosphere a quarter of the way around the planet."),
        (8.0, "Inside the model, most of its features slide right along with the weather. Move a storm, and the storm features move with it."),
        (15.0, "But six of them stay exactly where they were."),
        (19.0, "Switch one of those off, and the forecast gets worse."),
        (23.0, "So what are they?"),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "This video follows one question from a 2026 workshop paper by Skylar Gu and Christina Last."),
        (5.0, "Does a part of a model have to mean something physical, to matter?"),
    ]),
    # Lam et al. 2023; §2: 40,962 mesh nodes; the multimesh keeps every level's edges (background)
    dict(scene='Mesh', hold=0.5, beats=[
        (0.6, "The model is GraphCast, from Google DeepMind. It predicts the whole atmosphere six hours ahead, then feeds that prediction back in, step after step."),
        (9.0, "It does its work on a mesh. Start with an icosahedron: twenty triangles. Split each triangle into four, and repeat."),
        (19.5, "After six splits, there are 40,962 points covering the globe."),
        (25.0, "GraphCast keeps the links from every level. So the few points from the coarsest levels are hubs with long reach, while most points only talk to near neighbours."),
        (35.0, "Messages pass along these links. That's how weather in one place can shape the forecast far away."),
    ]),
    # background: numerical models' machinery (illustration)
    dict(scene='Machinery', hold=0.5, beats=[
        (0.6, "Physics-based weather models need machinery like this too."),
        (4.0, "A grid to compute on. Filters that remove noise. Artificial smoothing that keeps the numbers stable."),
        (12.0, "None of it is weather. All of it is needed."),
        (16.0, "So when we look inside a learned model, should we expect to find only weather?"),
    ]),
    # §1, §2 (SAE from MacMillan & Ouellette 2025; labels are associations; App. A)
    dict(scene='Features', hold=0.5, beats=[
        (0.6, "Each mesh point carries a list of 512 numbers. On their own, they're hard to read."),
        (6.5, "An earlier study trained a sparse autoencoder on them: a dictionary with thousands of entries, where each moment, at each point, uses only a handful."),
        (16.5, "Each entry is called a feature. Some light up with hurricanes, with the seasons, with day and night."),
        (24.0, "This paper names a feature by the weather where it fires. A feature that fires where air rises fast is associated with ascent. Associated with, not the same as."),
    ]),
    # §2, App. C, Eq. 2: s_f = corr(rotated, stays) - corr(rotated, follows); 45, 90, 135, 180, 270 deg; >= 0.5 at all five
    dict(scene='RotationTest', hold=0.5, beats=[
        (0.6, "Now the test. Rotate the input weather by some angle, and look at the feature again."),
        (7.0, "Compare it with the original at the same mesh points, and at the rotated points."),
        (13.0, "If it matches the same points better, it's stuck to the grid. The score is the difference between those two correlations."),
        (21.5, "They try five angles. A feature counts as grid-locked if its score is at least one half, every time."),
        (29.0, "Six features pass."),
    ]),
    # Figs. 5 and 6 (footprints, described)
    dict(scene='Footprints', hold=0.6, beats=[
        (0.6, "Here's where those six fire, averaged over time."),
        (4.5, "Two light up whole triangles, in a band around the tropics."),
        (10.0, "Two fire on isolated dots, in a regular pattern."),
        (15.0, "And two cover the globe in fine lattices of dots."),
        (21.0, "Triangles and corners. In our reading, they look like the mesh itself, showing through."),
    ]),
    # Fig. 1, §3.1 (+1.50 m, 19 %), App. C (zero, six 2020 starts), Fig. 5 bars, Fig. 6 global means
    dict(scene='SwitchedOff', hold=0.6, beats=[
        (0.6, "Then the authors switch each one off. They set it to zero at every step, and run two-day forecasts from six starting dates in 2020."),
        (11.0, "Remove the lattice feature, and the error in the 500 hectopascal height, the big pattern of highs and lows, rises by about 1.5 meters. That's 19%."),
        (21.0, "Remove a feature that also sits in a fixed pattern, over land, covering a similar area, and nothing happens."),
        (27.5, "The damage lands on height and on sea-level pressure. Temperature, wind and moisture barely move."),
        (34.0, "But only this one of the six matters much. Its twin, an even denser lattice, makes things very slightly better when removed. The rest add a third of a meter at most."),
    ]),
    # Fig. 6 (+1.98 m) vs Fig. 1 (+1.50 m); Fig. 5 feature 2585 T850 bar
    dict(scene='Loose', hold=0.5, beats=[
        (0.6, "Here are two loose ends the paper doesn't discuss."),
        (3.5, "A later figure gives 2 meters, not 1.5, for the same removal."),
        (9.5, "And for one triangle feature, the temperature error comes out lower than when its comparison feature is removed."),
    ]),
    # App. C (set to zero); the missing tests are ours
    dict(scene='ZeroIsNotNeutral', hold=0.5, beats=[
        (0.6, "There's a catch in how you switch something off."),
        (4.0, "Zero isn't neutral. If a feature is rarely or never zero in normal running, zero is a state the model has hardly ever seen."),
        (13.0, "Part of the damage could be the shock of an impossible input, rather than lost information."),
        (19.5, "Cleaner tests would replace it with its usual value, or with its value from another date, and ask whether its changes matter. The paper doesn't run them."),
    ]),
    # our guess (labelled); §3.1 routing idea; §6 preliminary joint-ablation test
    dict(scene='OurGuess', hold=0.5, beats=[
        (0.6, "Here's our own guess, and it's only a guess."),
        (3.5, "On GraphCast's mesh, where a point sits in the hierarchy decides which links it has. Triangles and dots could be the model keeping track of that. Its own bookkeeping."),
        (14.5, "Height and sea-level pressure are dominated by large patterns, the kind of signal long links carry. That would fit where the damage lands."),
        (23.0, "The paper floats a related idea, that mesh-locked features carry signals between regions. In its own first test, removing this feature barely changed a storm experiment. So that's still open. Maybe it's bookkeeping. Maybe it's something else."),
    ]),
    # §2 (rotation moves the atmospheric input only); wording from review 3, checked
    dict(scene='NotNonPhysical', hold=0.5, beats=[
        (0.6, "One more careful step. Rotating the weather moves the atmosphere."),
        (5.0, "It doesn't move latitude, or land, or mountains, or the mesh."),
        (10.5, "So a feature that stays put could be tied to any of those."),
        (15.0, "Non-meteorological is a safer word than non-physical. Part of how the machine computes, rather than what it computes about."),
    ]),
    # our suggestions (labelled)
    dict(scene='Settle', hold=0.5, beats=[
        (0.6, "What would settle it? Here are our suggestions."),
        (4.0, "Replace the feature with its usual value instead of zero."),
        (8.5, "Swap in its value from a different date."),
        (12.5, "Remove features level by level, and see whether the damage follows the hubs."),
        (18.0, "And look for the same thing in a model built on a different grid."),
    ]),
    dict(scene='Questions', vend=22.0, hold=1.5, beats=[
        (0.5, "A few questions to think about."),
        (2.5, "If part of a model matters but means nothing to us, should an auditor care about it more, or less?"),
        (9.5, "Should we expect learned models to grow their own numerical machinery?"),
        (15.0, "And how would you tell bookkeeping from computation?"),
    ]),
    dict(scene='End', hold=2.4, vend=11.0, beats=[
        (0.6, "The takeaway: a model's scaffolding can matter for its forecast. Reading a weather model means reading the machine, not just the weather."),
    ]),
]
