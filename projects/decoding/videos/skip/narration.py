"""They Skipped This AI's Whole Middle: what Michael says over each scene. Beats are (visual_time, text).
Facts: arXiv:2610.24110v1 via projects/decoding/AGENTS.md. The machine, the web of points, the observer and the glasses are our pictures.

AUDIENCE      knows AI learns from examples and that weather is forecast from maps; not what is inside a network
PROBLEM       AI forecasters work, and nobody can say where inside them the forecasting happens; you'd guess the deep middle
QUESTION      what comes out if you skip all sixteen middle stages?
MENTAL MODEL  a glass machine with its middle slid out; then one observer cut off from everyone, with two pictures of the sky, a clock and an address
PAYOFF        much of the forecast can be read out before the middle starts; the long middle sharpens it

Prerequisites in order: map in, map out -> three parts, the middle is where places swap news -> the lazy forecast (nothing changes) and change maps ->
the two maps side by side -> temperature -> why it can work (observer) -> what it can do (waves, tide) -> what is left (glasses) -> the translator -> payoff.
"""

VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {'Matthias': '[Matthias](/mɑtˈiəs/)', 'Beylich': '[Beylich](/bˈIlɪk/)'}

SCENES = [
    # Sec. 2a, 3c
    dict(scene='ColdOpen', hold=0.6, beats=[
        (0.6, "Here's an AI that forecasts the weather. It looks at the weather now, and six hours ago. Then it draws the weather six hours from now."),
        (9.0, "In between sit sixteen stages of work. That's where you'd expect the forecasting to happen."),
        (17.0, "So a team of scientists tried something odd. They skipped the middle. All sixteen stages."),
        (25.5, "You'd expect nonsense at the other end, or nothing at all."),
        (31.0, "What came out was a forecast."),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "How can that be? The paper is by Matthias Beylich and colleagues, and they posted it in October 2026."),
    ]),
    # Sec. 2a
    dict(scene='Parts', hold=0.5, beats=[
        (0.6, "The AI is called GraphCast, from Google DeepMind. It learned from decades of past weather, and it has three parts."),
        (9.0, "The first part reads the weather map, and turns it into numbers of its own. The last part turns numbers back into a map."),
        (18.0, "And the middle is where places talk to each other. Picture a web of points around the globe. At every stage, each point passes news to its neighbors."),
        (29.0, "That matters, because weather travels. A storm in the mid-Atlantic today could be Ireland's problem tomorrow. With no middle, no news gets passed along the web."),
    ]),
    # Sec. 3b (persistence), Fig. 6 (increments)
    dict(scene='Lazy', hold=0.5, beats=[
        (0.6, "To judge a forecast, you need something to beat. The laziest one says nothing will change. The weather in six hours is the weather now."),
        (11.0, "So our maps will show only the change. Red where something will rise, blue where it will fall. On a map like that, the lazy forecast is blank."),
    ]),
    # Fig. 6; Sec. 3c (0.82 over 48 runs)
    dict(scene='Reveal', hold=0.6, beats=[
        (0.6, "Here's one real forecast from the whole AI. It shows how air pressure will change over the next six hours, about five kilometers up."),
        (9.0, "And here's the same forecast, with all sixteen stages skipped."),
        (15.0, "The same waves, in nearly the same places. They're fainter, and smoother. But this is far from blank."),
        (23.0, "You can score how well the two patterns match, where one is perfect. Over forty-eight forecasts, the average was point eight two."),
    ]),
    # Fig. 6; Sec. 3b-c (0.94; radiative forcing)
    dict(scene='Noon', hold=0.6, beats=[
        (0.6, "Temperature near the ground did even better. Point nine four."),
        (6.0, "In this forecast, it's morning in Africa. The sun is climbing, and the land is warming up. The AI saw that coming with no middle at all."),
        (16.0, "It did have a hint. GraphCast is told how much sunlight is on the way."),
    ]),
    # Sec. 3c: two input times, local context, position and time encodings; "may"
    dict(scene='Window', hold=0.6, beats=[
        (0.6, "But how do you forecast when no place can hear from the others? Picture yourself as one point on that web. Your phone is dead, so you only know what's close by."),
        (12.0, "You do have two pictures of the sky around you. One from now, and one from six hours ago. So you can see which way things are heading."),
        (22.5, "And you know where you are, what time it is, and the time of year."),
        (28.5, "The authors think that may be enough to catch the weather's regular habits."),
    ]),
    # Sec. 3c: Rossby waves shifted downstream; semidiurnal tide
    dict(scene='Waves', hold=0.6, beats=[
        (0.6, "Habits like these. High above us, the air moves in giant waves that march around the globe. This is how the pressure changed over the last six hours."),
        (12.0, "And this is the forecast with no middle. The same waves, shifted along. From one spot, you can feel a wave passing, and guess what comes next."),
        (22.0, "There's a tide up there, too. Twice a day, the sun's heating makes the pressure rise and fall, like clockwork. That shows up as well."),
    ]),
    # Fig. 5d; Sec. 3b (30-70, 50-85, 60-80 %)
    dict(scene='Glasses', hold=0.6, beats=[
        (0.6, "So what is the middle for? Call the lazy forecast's error a full glass. Skip the middle, and for pressure, the glass is still about a third full. For moisture, two thirds."),
        (14.5, "Now put the sixteen stages back, one at a time. Both glasses drain, almost to the bottom."),
        (24.5, "Two other AIs, built very differently, also made a forecast with no middle. Theirs was rougher."),
    ]),
    # Sec. 2b: affine translator, same at every location; trained
    dict(scene='Catch', hold=0.6, beats=[
        (0.6, "There's a catch. The last part can't read those early numbers directly. So the team trained a small translator, and put it in the gap."),
        (10.5, "Some of the credit may belong to it. But it works on one place at a time. It can't carry news across the map."),
    ]),
    dict(scene='End', hold=2.35, beats=[
        (0.6, "So this forecast doesn't begin in the deep middle. A good share of it can be read out before the middle even starts. The long middle sharpens it, and makes it far more accurate."),
        (12.5, "Here's one to think about. If a lone point with two pictures can do this much, how much of the next few hours is just today's weather, moving along?"),
        (23.0, "The paper is linked in the description."),
    ]),
]
