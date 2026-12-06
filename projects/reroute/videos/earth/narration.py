"""What If CO2 Had Stayed at 1940?: what Michael says over each scene. Beats are (visual_time, text), pointed at the moment
the visual appears in the scene's authored timeline (scenes*.py). Facts: arXiv:2610.02252v1 (section / figure per scene);
the calendar, the tape and the blind model are our pictures. See projects/reroute/AGENTS.md.

AUDIENCE      knows AI models learn from examples and that CO2 warms the planet; not what an emulator is
PROBLEM       people want AI climate models to answer "what if" about histories that never happened; history rose all at once
QUESTION      can you fix a model's what-if using only the history you already have, and how would you know it worked?
MENTAL MODEL  CO2 as a calendar the network reads; the reroute as tape over the CO2 input plus heat handed in around it
PAYOFF        rerouting helped where an answer key exists; on the real record it removed a too-big cooling, and nobody can
              grade what's left (a CO2-blind model would draw the same map)
"""

VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    dict(scene='ColdOpen', smax=1.4, hold=0.5, beats=[
        (0.6, "Over the last eighty years, carbon dioxide went up, and the oceans warmed, largely because of it."),
        (8.0, "Now pull them apart on purpose. What if carbon dioxide had stayed at its 1940 level, but the oceans had warmed exactly as they did? What does the gas do to the air directly?"),
        (18.5, "With oceans that warm, you'd expect a small change. One AI model of the atmosphere, asked exactly that, turned much of the land colder."),
        (28.0, "That looks like far too much. And the model had passed its ordinary tests. Can you fix a model like that, using only the history we already have?"),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "The paper is by Dingling Yao and colleagues, in Austria, at Caltech and at NVIDIA. A preprint from September 2026."),
    ]),
    # background: autoregressive emulators like ACE2 (Sec. 4.2, App. C, Table 2)
    dict(scene='HowTheyWork', hold=0.5, beats=[
        (0.6, "First, what these models do. They're shown the atmosphere right now, plus some outside conditions: the temperature of the sea, the sea ice, and carbon dioxide."),
        (11.0, "They predict the air six hours later, check against the record, and adjust. Over decades of data."),
        (19.0, "Feed each prediction back in, and they run for years."),
        (24.5, "What they practiced is continuing history. A what-if question asks something else. Change one thing, leave the rest alone. What happens?"),
    ]),
    # Sec. 1-2: SST and CO2 co-vary in the record (Watt-Meyer et al. 2025; Clark et al. 2026). The calendar is our picture.
    dict(scene='Calendar', hold=0.5, beats=[
        (0.6, "And in history, those outside conditions rose together. More carbon dioxide always came with warmer seas."),
        (9.0, "So a model can read the carbon dioxide number as a kind of calendar. A big number means late in the record, when everything was warmer."),
        (18.5, "On the usual tests, that shortcut works, because the tests come from the same history, where the two still rise together."),
        (27.0, "Ask the what-if, and the shortcut breaks. Hold the calendar at 1940, and the model takes back warming that the warm seas should keep."),
    ]),
    # Sec. 1, 2 (Clark et al. 2026, arXiv:2606.07928)
    dict(scene='CostlyFix', hold=0.5, beats=[
        (0.6, "The direct fix is an experiment. Run a physics-based climate model, the kind built from equations, with carbon dioxide set at random, so it can't work as a calendar."),
        (12.0, "A team did exactly that earlier this year, and their AI model separated the two much better."),
        (19.0, "But those runs are expensive. And a model trained on the real record has nothing like them. History ran once."),
    ]),
    # Eq. 3.3, Fig. 1, App. E.1 (RRTMG, climatological-mean state, log scaling, six-hour increment)
    dict(scene='TheTrick', hold=0.5, beats=[
        (0.6, "This paper tries something cheaper, starting from a model that's already trained."),
        (6.0, "Step one. Cover the carbon dioxide input. The network is always told the same fixed amount, whatever the real one is."),
        (15.0, "Step two. Carbon dioxide's first job is radiation: it changes how much heat each layer of air gains. The authors worked that out once, with a standard radiation calculation on an average atmosphere. Every six hours, that heating is added on top of the network's prediction."),
        (31.0, "Step three. Retrain on the very same records."),
        (36.0, "Now the network can't read carbon dioxide as a calendar. If that heating is right, nothing is left over that rises with carbon dioxide. And to ask a what-if, you change only the heating. The authors call this ReRoute."),
    ]),
    # Sec. 4.2.1, App. C.1 (ACE2S-SHiELD+no-RC: AMIP + 1x/2x/4x equilibrium, no random CO2)
    dict(scene='AnswerKey', hold=0.5, beats=[
        (0.6, "Does it work? To grade it, you need an answer key. So the authors use a physics model's climates as the truth."),
        (9.5, "The AI they start from learned from that model's runs of recent history, and from steady climates at double and quadruple carbon dioxide. Never from runs where carbon dioxide moved on its own."),
        (21.0, "Then four tests, from ordinary to extreme."),
    ]),
    # Fig. 3, Sec. 4.2.1, App. F.1: alpha 0.0359/0.0327, 0.0311/0.0330, 0.1619/0.1324 (-18.2 %), 0.1135/0.0775 (-31.8 %)
    dict(scene='Scoreboard', hold=0.6, beats=[
        (0.6, "Each bar is the error, averaged over dozens of quantities. Lower is better. Blue is the original model, gold is rerouted."),
        (9.5, "Ordinary recent history: about the same, slightly better."),
        (15.0, "Carbon dioxide held fixed while the seas follow history: slightly worse, by about six percent. Remember that one. It's the same kind of question we opened with."),
        (27.0, "In the three months after quadrupling carbon dioxide overnight: eighteen percent less error."),
        (35.0, "Carbon dioxide jumping around at random: about a third less."),
        (42.0, "So the biggest gains came in the two extreme tests."),
    ]),
    dict(scene='Missing', hold=0.5, beats=[
        (0.6, "What's not on this chart matters too."),
        (4.0, "The model trained on the expensive random runs, scored on these same tests. Without it, you can't tell whether the cheap fix gets you all the way, or part of the way."),
        (15.5, "And the same retraining, without the rerouting. Some of the gain could just be extra practice."),
    ]),
    # Sec. 4.2.2, Fig. 4, App. F.2 (ACE2-ERA5, 1940-2020, CO2 fixed at 1940 vs historical; time-mean 2 m temperature)
    dict(scene='RealRecord', hold=0.5, beats=[
        (0.6, "Now the real record, where there's no answer key at all. A model trained on the observed atmosphere since 1940."),
        (9.5, "Run it from 1940 to 2020, twice. Once with the real carbon dioxide, once held at 1940. Same seas, same ice. Then compare the surface temperature, averaged over those eighty years."),
        (22.5, "The original, on the left, cools much of the land, strongest toward the poles. The rerouted model, on the right, shows almost no difference."),
        (32.0, "The authors read that as success. Is it?"),
    ]),
    # our reading and our reviewers' (topic AGENTS.md): land should cool somewhat; a CO2-blind model gives exactly zero;
    # stratospheric cooling by CO2 is standard; Fig. 4 has no numbers
    dict(scene='IsZeroRight', hold=0.6, beats=[
        (0.6, "The paper doesn't ask. This part is our reasoning. Even with the same seas, carbon dioxide warms the land a little, directly. So holding it at 1940 should leave the land somewhat cooler. Not zero."),
        (13.0, "And here's a sharper problem. Cover the carbon dioxide input and hand in nothing at all, and you'd also get exactly zero difference."),
        (23.0, "So this map can't tell a model with the right answer from one that simply stopped listening. And remember the one graded test of this same kind: there, rerouting was slightly worse."),
        (35.0, "There is a cleaner check. More carbon dioxide cools the stratosphere, high above the weather. Holding it at 1940 should leave that layer warmer. A model that wasn't listening wouldn't show that. The paper doesn't report it."),
        (49.0, "So the rerouted answer looks more plausible. We don't yet know how close it is."),
    ]),
    # Fig. 8, App. E.2, F.2: 40.3 / 49.8 / 43.6 per year, 2001-2010, factual runs
    dict(scene='Cyclones', hold=0.5, beats=[
        (0.6, "One more check on this model, in an ordinary run with nothing changed: tropical cyclones."),
        (7.0, "The original made about fifty a year. The real record has about forty. Rerouted, about forty-four."),
        (16.0, "Closer. But without the plain retraining to compare, we can't say how much of that is the rerouting."),
    ]),
    # Sec. 3.4, App. A (A.5, Remark A.2), App. A.5 (Lean), Sec. 5, App. D
    dict(scene='FinePrint', hold=0.5, beats=[
        (0.6, "The paper also proves that, under its stated conditions, the records plus the known path pin down the what-if answer. A computer checked the logic, not the atmosphere."),
        (11.5, "One condition does the heavy lifting: what the records show must be enough to pin down the answer you ask for. For combinations history never contained, the authors say the data alone can't check that."),
        (25.0, "And that heating was worked out for one average atmosphere, ignoring the clouds and moisture of the moment. If it's off, the network could pin the leftover on the seas, which it still sees. That's our reading. The paper never tests a deliberately wrong one."),
        (37.0, "As for cost: each retraining took two graphics chips, for less than a day."),
    ]),
    dict(scene='Verdict', hold=0.5, beats=[
        (0.6, "So, can you fix a what-if using only the history you have? Where there's an answer key, rerouting helped most in the extreme tests, and did slightly worse in one mild one."),
        (13.0, "Where there's no answer key, it removed a cooling that looked far too big. Whether what's left is right, nobody can grade yet."),
    ]),
    dict(scene='Questions', hold=0.6, beats=[
        (0.6, "Three questions to think about."),
        (3.0, "What one result would convince you that an AI's answer about a history that never happened is right?"),
        (11.0, "If you could add just one comparison to this paper, which would it be?"),
        (18.5, "And where else do we know the first thing a cause does, but not the rest?"),
    ]),
    dict(scene='End', hold=2.2, beats=[
        (0.6, "That's all for now. The paper is linked in the description."),
    ]),
]
