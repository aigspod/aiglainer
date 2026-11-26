"""Dials Inside a Weather Machine: the single-host episode (about 21 min). An aigs pod extra: see projects/audit/AGENTS.md
(numbers, our checks, the three reviews checked). Every claim traces to arXiv:2611.25119v1 or to background listed there:
- Cold open: Patricia 872 hPa (NHC TCR EP202015); ERA5 ~988 and GraphCast ~1,002 (our read of Fig. 4, data/fig4_mslp.json).
- GraphCast: Lam et al. 2023; 6 h steps, own output fed back; icosahedral mesh refined six times, 40,962 nodes; 512
  numbers per node after layer 8 (§2). SAE from MacMillan & Ouellette 2025; their cyclone/season/day features (§1).
- Labels: associations with ERA5 anomalies; 127 rotations, FDR; "do not imply ... an estimator" (§2, App. A).
- Mesh-locked: rotation test, six features, zero-ablation, +1.5 m = 19 % at 48 h, six 2020 starts, land-locked 3404
  +0.00 (§3.1, Fig. 1, App. C); triangles and dots (Figs. 5-6, described); only one of six matters (Fig. 6); "our guess".
- Under-deepening (§3.2, DeMaria et al. 2025); MSE blur is background (labelled as a common explanation).
- Eq. 1 in words; removal medians 2.5 / 3.0 vs < 0.1 (§3.2); controls at ~2 % in storm; random directions unreported (App. B).
- Table 1 (Ida 8.87 -> 2.59; Haishen best 1.5, +231 % at 3; Haiyan +429 %); median 51 % best-per-storm; Table 3
  (7.43 vs 6.40; 2.54; 2.28); our check of why LOO fails; vorticity all seven at 3, median 42 %, grid stops at 3.
- Fig. 3 (115 / 163 / 190 / 213; second storm in the box, our identification); §6 activation-space test (5 of 7, 4 of 7).
- Fig. 4: Goni after the window (our read); Table 2 (4 of 5); Fig. 2a pattern (our reading); §5 ERA5 > 40 hPa shallow.
- Credit: pre-registration, public code, rotation null, candour (§2, §5). The closing questions are ours.

A role ending in '?' ('H?') marks a question to think about, listed in the show notes. ('~', 'rest') is a short rest
between ideas. Pacing (Nov 26, 2026): a mix of episodes 28 and 29: whole lines (no sentence splitting, which made
episode 30 sound off), slightly longer gaps than 28, a few rests at real turns. See projects/audit/pods/AGENTS.md.
"""

HOSTS = {'H': 'bella-nicole-heart'}   # Bella 85 / Nicole 10 / Heart 5 (owner's pick, Nov 17, 2026)
SPEED = 0.96                          # between episode 28 (1.0) and 29 (0.92)
PACE = dict(same=0.5, turn=0.3, segment=1.3, question=0.35, rest=0.9)   # no 'sentence' key: lines are voiced whole

SAY = {
    'Haishen': 'Hy-shen',
    'Haiyan': 'Hy-yahn',
}

REST = ('~', 'rest')

SEGMENTS = [
    # ---------------------------------------------------------------- cold open: three numbers
    dict(title='Cold open', music=None, lines=[
        ('H', "In October 2015, off the Pacific coast of Mexico, a hurricane called Patricia did something no storm in the Western Hemisphere had done before on record."),
        ('H', "Its central pressure fell to 872 hectopascals. The lowest on record on this side of the world."),
        ('H', "Now open the giant record of past weather that today's AI forecasters learn from, and find Patricia there. Reading off the paper's own chart, during those same days its lowest pressure is about 988."),
        ('H', "And GraphCast, an AI forecaster trained on that record, predicted the storm bottoming out near 1,002."),
        REST,
        ('H', "Three numbers. 872, then 988, then 1,002, and hold on to all three. We'll come back."),
        ('H', "Because this episode is about a team that reached inside that AI model, found what look like dials, and turned them, to see if the storms it forecasts could be made stronger."),
    ]),

    # ---------------------------------------------------------------- welcome
    dict(title='Welcome', music='theme', lines=[
        ('H', "Hi, and welcome. This one's about weather, and about looking inside a machine that forecasts it."),
        ('H', "It follows a short paper from November 2026, by Skylar Gu and Christina Last, written for a workshop on interpretability for discovery. It's called Auditing Learned Dynamics in Weather Models."),
        ('H', "Here's why it matters. AI weather models now forecast about as well as the big physics-based systems, and forecasters are starting to use them. Insurance, evacuations, disaster response all lean on forecasts."),
        ('H', "So, can we check how one of these models actually works? And when we find something inside it, does it have to make sense to us to matter?"),
        ('H', "That's the question we'll carry the whole way."),
    ]),

    # ---------------------------------------------------------------- 1. inside GraphCast
    dict(title='Inside the machine', music='sting', lines=[
        ('H', "The model is GraphCast, built by Google DeepMind. Let's picture how it works, because the picture matters later."),
        ('H', "GraphCast takes the state of the whole atmosphere, and predicts it six hours later. Then it takes its own prediction, and does it again. And again. Step by step, it walks forward, days into the future."),
        ('H', "Inside, it doesn't work on a flat map. It works on a net of triangles wrapped around the globe, like a geodesic dome."),
        ('H', "You start with a shape made of twenty triangles, split every triangle into four, and repeat that six times. You end up with about forty thousand points covering the Earth."),
        ('H', "Each point holds a list of 512 numbers, its private description of the weather nearby. And the points pass messages to their neighbours, and some to points much farther away."),
        ('H', "Those 512 numbers are hard to read. They're a jumble. So an earlier study trained a second network to rewrite them in a cleaner vocabulary."),
        ('H', "It's called a sparse autoencoder. Think of it as a dictionary with thousands of entries, where any one moment, at any one point, is described by just a handful of them."),
        ('H', "Each entry is called a feature. And that earlier study found features that seem to light up with hurricanes, with the seasons, with day and night."),
        ('H', "This paper reuses that dictionary, and asks harder questions of it."),
    ]),

    # ---------------------------------------------------------------- 2. naming a feature, carefully
    dict(title='What a name is worth', music=None, lines=[
        ('H', "First, how do you name a feature?"),
        ('H', "You look at where and when it fires, and ask what's unusual about the weather there. If a feature fires wherever air is rising unusually fast, you might name it after rising air."),
        ('H', "But you could be fooled. A pattern can line up with the weather by accident."),
        ('H', "So the authors spin the globe. They slide the weather east or west, 127 different ways, and check how often the feature lines up with that field just by chance. Only labels that beat the spun versions, after a correction for testing many at once, survive."),
        ('H', "That's careful work. And they're honest about what a label means. It says the feature tends to fire where, say, vorticity is high. It doesn't say the feature is vorticity."),
        ('H', "Keep that distinction in your pocket. A feature can represent something, it can influence the forecast, and it can explain what's happening. Those are three different claims."),
    ]),

    # ---------------------------------------------------------------- 3. the mesh shows through
    dict(title='The mesh shows through', music='sting', lines=[
        ('H', "Now the first question. Does a feature need a physical meaning to matter?"),
        ('H', "Spin the weather again. Most features follow it. Move a storm, and the storm features move with it."),
        ('H', "But a few stay right where they were, stuck to the same points on the mesh, no matter what the weather does. The authors call them grid-locked. Six features pass their test."),
        ('H', "And when you look at where they fire, it's a little eerie. Some light up whole triangles, laid out around the globe. Others fire on isolated dots, in a regular pattern. Two cover the whole Earth in fine lattices of dots."),
        ('H', "To our eye, that's the mesh itself showing through. The model's own scaffolding."),
        ('H', "So they switch one of those lattices off. They set it to zero, at every step, and run two-day forecasts from six starting dates in 2020."),
        ('H', "The error in the height of the 500 hectopascal surface, the big pattern of highs and lows in the middle of the atmosphere, goes up by about a metre and a half. That's 19 percent."),
        ('H', "Switch off a different feature, one that also sits in a fixed pattern, over land, and covers a similar area, and almost nothing happens."),
        ('H', "So, the paper's first answer: something inside the model matters for skill, without corresponding to anything a meteorologist would name."),
        REST,
        ('H', "I think that's real. But let's be careful with it."),
        ('H', "And the paper says so itself: only one of the six matters much for the height of that surface. The others barely move it, and one makes it very slightly better. That one is the other lattice, which looks almost the same."),
        ('H', "And setting a feature to zero isn't neutral. If a feature is rarely or never zero in normal running, zero is a state the model has hardly ever seen. Part of the damage could be the shock of an impossible input, rather than lost information."),
        ('H', "The cleaner test would replace the feature with its usual value instead of zero, and see whether its changes matter. The paper doesn't run that one."),
        ('H', "Here's our own guess, and it's only a guess. GraphCast's mesh keeps the links from every level of that splitting, so some points are hubs with long-distance connections and others aren't. Triangles and dots could be the model keeping track of where each point sits in that hierarchy."),
        ('H', "Physics-based weather models carry machinery like that too. Grids, filters, artificial smoothing. None of it is weather, all of it is needed. Maybe learned models grow their own."),
        ('H', "So, not non-physical, exactly. Non-meteorological. Maybe part of how the machine computes, rather than part of what it computes about."),
    ]),

    # ---------------------------------------------------------------- 4. the hurricane problem
    dict(title='Storms that stop short', music=None, lines=[
        ('H', "The second question is where the drama is."),
        ('H', "AI weather models have a known weakness with the most dangerous storms. When a tropical cyclone intensifies rapidly, its central pressure plunging over a day or two, models like GraphCast tend not to deepen it enough."),
        ('H', "A common explanation is in how they're trained. They're rewarded for being close on average. When the future is uncertain, the safest bet is somewhere in the middle, so extremes get shaved off. And because each step feeds the next, the shaving piles up. Forecasts drift smoother."),
        ('H', "Now, two ingredients are central to how a real hurricane intensifies. Deep convection, towering thunderstorms around the core. And spin near the surface, which meteorologists call low-level vorticity."),
        ('H', "The dictionary has features associated with both. So the authors ask: if we turn those features down, does the forecast storm weaken? And if we turn them up, does the forecast get better?"),
    ]),

    # ---------------------------------------------------------------- 5. the dial
    dict(title='The dial', music='sting', lines=[
        ('H', "Here's the dial. For each feature, they first estimate its normal level, at that place and time of year, on days without a storm."),
        ('H', "Then they take only the part above normal, the storm's excess, and multiply it. A setting of one changes nothing. Zero removes the excess entirely. Two doubles it."),
        ('H', "They apply it everywhere within 1,500 kilometres of where the storm was when the forecast began, at every six-hour step, for four days, and let the model carry on from whatever it's given."),
        ('H', "They run seven famous storms that intensified fast. Four hurricanes, Ida, Michael, Patricia and Wilma, and three typhoons in the western Pacific."),
        ('H', "First, turn the dials to zero. The forecast storms deepen less. Removing the convection feature's excess takes away a median of two and a half hectopascals of deepening. The vorticity feature, three."),
        ('H', "And comparison features, chosen because they fire about as often across the globe, do almost nothing. Typically under a tenth of a hectopascal."),
        ('H', "That's the paper's evidence that these particular features matter. But read the appendix, and there's a catch."),
        ('H', "Inside the storm, those comparison features fire at about 2 percent of the strength of the convection features. And the dial multiplies the excess. Multiply a whisper, and you still get a whisper."),
        ('H', "So the comparison was almost guaranteed to show nothing. The fairer one would use other features that are just as active inside the storm. The authors also ran random directions of matched size, but only for one group, and the results aren't in the paper."),
    ]),

    # ---------------------------------------------------------------- 6. turning it up
    dict(title='Turning it up', music=None, lines=[
        ('H', "Now turn the dials up."),
        ('H', "For Hurricane Ida, the convection feature at two and a half times its excess cuts the pressure error from about 8.9 hectopascals to 2.6. That's a big improvement."),
        ('H', "Across the seven storms, at each storm's best setting, the typical storm's error falls by about half, 51 percent. That's the number in the abstract."),
        ('H', "But look at how each storm got its best setting. Ida wanted two and a half. Haishen wanted one and a half, and at three, its error more than triples. Haiyan's grows more than five times. Patricia barely responds at all."),
        ('H', "The best setting was picked after the fact, by looking at the answer."),
        REST,
        ('H', "So the authors do the fair version themselves. For each storm, choose the setting using only the other six, then test it on the one held out."),
        ('H', "With convection, the typical error gets worse: 7.4 hectopascals, against 6.4 for the model left alone. It helps five storms a little, and wrecks two."),
        ('H', "By our arithmetic, here's why. The setting is picked by the middle score of the other six storms. Leave out a storm that wants a strong push, and the vote tips toward a gentle setting. Leave out one that blows up, and it tips toward a strong one. So Ida and Michael get too little, and Haishen and Haiyan get too much."),
        ('H', "The vorticity feature behaves better. Turn it up to three, and all seven storms improve, with a median gain of 42 percent. Chosen fairly, the setting is three every time, and the median error is about 2.5."),
        ('H', "Then the comparison that matters. The simplest correction forecasters use, adding the average miss from the other six storms at each step of the forecast, scores 2.3."),
        ('H', "The authors point out that this comparison flatters the correction, which was tuned only on storms that did blow up, and they note the dial moves the whole forecast storm, not just one number. Still, for this score, a simple correction from six storms does about as well as reaching inside the model."),
        ('H', "And the vorticity sweep stopped at three, while six of the seven storms were still improving. We don't know where it would have tipped over."),
    ]),

    # ---------------------------------------------------------------- 7. the answer key
    dict(title='A blurry answer key', music='sting', lines=[
        ('H', "Let's go back to our three numbers. 872, 988, 1,002."),
        ('H', "Every score in this paper is measured against the middle one. That record of past weather is called ERA5. It's what GraphCast was trained on, and it's the answer key here."),
        ('H', "But the record sees the world in cells about thirty kilometres wide, and a hurricane's eye can be far smaller. The paper says it plainly: for these seven storms, the record's lowest pressure is more than 40 hectopascals too shallow."),
        ('H', "So the dials work on the gap between the model and its teacher. Reading the paper's chart, for Patricia that gap is about fourteen hectopascals, and the better dial closes about five of them. The gap between the teacher and the real storm is more than a hundred."),
        REST,
        ('H', "And there's a deeper question about what the dials are doing."),
        ('H', "The model has a feature for cyclones, found in that earlier study. During the free forecast of Ida, at two days, its total strength in the region is 115. If you feed the model the record at every step instead of its own forecast, it's 213. Running free, the model's own picture of the storm stays weaker."),
        ('H', "Double the convection features, and it reaches 163, about halfway back. Double the vorticity features, 190, most of the way."),
        ('H', "One wrinkle we noticed. That region also holds a second storm, in the eastern Pacific, probably Hurricane Nora. It lights up too, so the total mixes both."),
        ('H', "So here are three stories that fit what we've seen. One. The dials touch the model's version of how hurricanes really grow. Two. They touch a shortcut that happens to correlate with storms. Three. They simply push back against the smoothing, undoing blur, in a direction that happens to mean stronger storms."),
        ('H', "The paper can't tell these apart yet. It tried one test that, to us, bears right on the third story: inject the average difference between a model fed the record and a model running free. It helped five of seven storms using the other storms' average, but only four of seven using each storm's own. The authors call it inconclusive. That's honest."),
    ]),

    # ---------------------------------------------------------------- 8. what an audit needs
    dict(title='What an audit would need', music=None, lines=[
        ('H', "So, is this an audit? The title promises one. An audit usually means a test you can pass or fail."),
        ('H', "Here's what I'd want, before trusting a dial like this near a real forecast."),
        ('H', "Compare it to features that are just as active in the storm. Replace features with their usual values, not zero. Give a single nudge, then let the model run free, so we can see how it responds on its own. Score against measured storms, not only against the record, which the authors also propose."),
        ('H', "And check for false alarms. Turn the dial on a weak disturbance that never became a hurricane. Does the model invent one?"),
        ('H', "There's a warning sign in the paper's own figures. The scoring window ends when the storm stops deepening. For Typhoon Goni, the convection dial keeps deepening the forecast storm after that point, while in the record it was filling in fast. The score never sees it."),
        ('H', "The disk also stays where the storm was at the start. A fast storm, like Haiyan, can travel far out of it in four days."),
        REST,
        ('H', "But there's a hopeful thread too."),
        ('H', "The authors ask, in their future work, whether something you can measure at forecast time could tell you the right setting for each storm. Look at their own figure on removing the features, and there's a hint."),
        ('H', "The two storms where removing convection took away the most deepening, Haishen and Haiyan, are exactly the two that blew up under a strong push. Removal might measure how sensitive a storm is to the dial, and you can compute it without knowing the answer. Though Haiyan, especially, was a storm the model already had nearly right, so a push had little room before it went too far."),
        ('H', "Seven storms is far too few to call that a result. It's our reading, and a test worth running."),
        ('H', "And one more thing in their favour. On five storms from the Southern Hemisphere, a fixed setting of two for the convection group cut the error in four of them. By our arithmetic, two is also the one fixed setting that did best on the original seven, so that works like a fair test on fresh storms."),
        ('H', "Credit where it's due, too. They registered their plan in advance, released their code, and reported the inconvenient numbers themselves. For a short workshop paper, that's a good habit."),
    ]),

    # ---------------------------------------------------------------- 9. wrap
    dict(title='What it adds up to', music='sting', lines=[
        ('H', "Let's gather it up."),
        ('H', "Inside GraphCast there are features shaped like its own mesh. One of them, removed, hurts the forecast, though it means nothing to a meteorologist. How much of that is information, and how much is the shock of zero, is still open."),
        ('H', "There are also features associated with convection and spin. Turn them down, and storms weaken. Turn them up, and storms deepen, sometimes closer to the record, sometimes far past it. Chosen fairly, the convection dial loses to leaving the model alone, and the gentler vorticity dial roughly ties a simple correction."),
        ('H', "And every score is measured against an answer key that itself misses these storms by tens of hectopascals."),
        ('H', "What the paper shows well is that features can be handles. You can grab them, and the forecast moves. What it doesn't show yet is that grabbing them is the same as understanding the storm."),
        ('H', "Understanding how a model computes the atmosphere, and understanding the atmosphere through a model, are two different projects. This paper is a clear step in the first."),
        REST,
        ('H', "Here are a few things to sit with."),
        ('H?', "If a part of a model matters but means nothing to us, should an auditor care about it more, or less?"),
        ('H?', "What experiment would tell a dial that undoes blur from a dial that touches how storms really grow?"),
        ('H?', "Would you rather correct a forecast inside the model, or after it, with a subtraction you fully understand?"),
        ('H?', "And if the answer key is blurry, what should we score these models against?"),
        ('H', "Back to Patricia.", 1.6),
        ('H', "872 in the real world. 988 in the record. 1,002 in the forecast. The dials can move that last number. Moving the first gap will take more than a dial."),
        ('H', "Thanks for listening.", 1.0),
    ]),
]
