"""Three AIs, One Way to Forecast: what Bella says over each scene. Beats are (visual_time, text). Facts: arXiv:2610.24110v1 via
projects/decoding/AGENTS.md (source per scene); curve values from data/curves.json.

AUDIENCE      knows AI learns from examples and that weather apps forecast; not how a network is built, nothing about decoding
PROBLEM       AI weather forecasters are built in very different ways, and nobody can simply read how they reach an answer
QUESTION      do three very different AIs go about a forecast in the same way?
MENTAL MODEL  three windows, side by side: the same half-finished forecast seen in each
PAYOFF        yes in three ways (big shapes first, pressure before moisture, winds that fit); but alike isn't the same as "knows physics"

Prerequisites in order: three forecasters, one job -> how each is built -> a half-finished forecast can be drawn, with a translator ->
depth is not time -> big first -> pressure before moisture -> the wind rule, explained -> the rule inside the AIs -> what it doesn't show.
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    dict(scene='ColdOpen', smax=1.5, hold=0.6, beats=[
        (0.5, "Three AIs look at the same planet. Each one gets the same question. Here's the weather so far. What comes next?"),
        (9.0, "On the inside, they're nothing alike. One is a net, wrapped around the globe. One squeezes the whole map down, then opens it up again. And one is small and cheap."),
        (20.5, "So do they reach an answer in three different ways? Or do they all end up working alike?"),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "A team at the university in Munich found a way to look inside all three, partway through the job."),
    ]),
    # Sec. 2a; Fig. 2
    dict(scene='Net', hold=0.5, beats=[
        (0.6, "First, GraphCast, from Google DeepMind. It covers the Earth with a net of about forty thousand points. The points swap messages along the threads, sixteen rounds in a row."),
    ]),
    dict(scene='Funnel', hold=0.5, beats=[
        (0.6, "Next, Aurora, from Microsoft. It has forty-eight stages, shaped like a funnel. It shrinks its map, then shrinks it again, so faraway places end up close together. Then it opens the map back out."),
    ]),
    dict(scene='Small', hold=0.5, beats=[
        (0.6, "And ArchesWeather, a research model. Its map has squares six times wider, and training it took roughly a hundredth of the computer power."),
        (9.5, "Nobody wrote the equations of weather into any of them. All three learned from decades of past weather."),
    ]),
    # Sec. 2b
    dict(scene='WayIn', hold=0.5, beats=[
        (0.6, "So how do you compare them? Inside, each one turns the weather into long lists of numbers, and improves them stage by stage. Only the very last part draws a map."),
        (12.0, "Stop partway, and the map comes out garbled. So the authors trained a small translator for every stage. Now the half-finished numbers can be drawn as a map."),
        (24.0, "And these maps aren't steps in time. They're all for the same moment: six hours ahead for two of the AIs, a day ahead for the small one. Only the amount of work changes."),
    ]),
    # Fig. 8, Sec. 3d
    dict(scene='BigFirst', hold=0.5, beats=[
        (0.6, "Here's the first thing they share. Look at the size of the patterns each stage changes. At the very start, they're big, many hundreds of kilometres across."),
        (12.5, "By the end, all three are working on finer detail. Big shapes first, then the small stuff."),
        (19.5, "Aurora has a twist. In the middle, where its map is shrunk the most, it goes back to bigger patterns. Then it turns fine again."),
    ]),
    # Fig. 5d-f, Sec. 3b
    dict(scene='Draining', hold=0.5, beats=[
        (0.6, "The second thing they share is what comes easily. Picture the error as liquid in a glass. Filled to the line, the forecast is no better than saying nothing will change."),
        (12.0, "Now run the stages. In all three, the pressure error drains faster. Halfway through GraphCast, more than nine tenths of it is gone. For humidity, not quite six tenths."),
        (24.5, "All three leave much of the moisture for last."),
    ]),
    # textbook background; Sec. 3e
    dict(scene='WindRule', hold=0.5, beats=[
        (0.6, "The third thing is a rule about wind. Air gets pushed from high pressure toward low. So you'd think wind would blow straight in."),
        (10.5, "But the Earth is turning, and that pulls moving air to the side. The wind swings round, until that pull nearly balances the push. Now it runs around the low, instead of into it."),
        (24.0, "Away from the equator, the big winds follow this rule closely. Smaller ones are messier."),
    ]),
    # Fig. 10
    dict(scene='Balance', hold=0.5, beats=[
        (0.6, "So do half-finished forecasts follow the rule? For big patterns, yes. In all three AIs, the big winds break it only a little, right from the first map to the last."),
        (13.0, "Small patterns start out messier. But by the last stage, they break the rule about thirty percent less. Two of the AIs finish very close to the real weather. The small one, with its coarser map, ends up a bit too smooth."),
    ]),
    # Sec. 4; our caution on training data
    dict(scene='Caution', hold=0.5, beats=[
        (0.6, "Did the AIs discover physics, then? Careful. The past weather they all learned from already follows the wind rule. You can pick up a habit without knowing the reason."),
        (13.0, "And three AIs aren't every AI. The authors say these models may share an inner picture of the weather. They call it a hint, not a proof."),
    ]),
    dict(scene='End', hold=2.35, beats=[
        (0.6, "Still. A net, a funnel, and a small one. Three ways to build a forecaster, and the work gets done in much the same order."),
        (10.0, "So, one question to think about. Are they alike because of how we build AIs? Or because of how weather works?"),
        (18.5, "The paper is linked in the description."),
    ]),
]
