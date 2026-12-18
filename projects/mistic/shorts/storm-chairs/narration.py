"""Short: storm-chairs, why the push misses. Facts: arXiv:2612.16160v2 (Sec. 4.2.2-4.2.3, Fig. B1c, Table D2) via projects/mistic/AGENTS.md."""
VOICE = "michael-onyx"
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='ChairsTrick', headline='Why this hurricane fix *missed*', hold=0.3, beats=[
        (0.2, "AI forecasts tend to make strong hurricanes too gentle. So scientists tried pushing on the numbers inside one."),
        (7.5, "They found the spots that go along with strong storms, and pushed there."),
    ]),
    dict(scene='ChairsMove', headline='Why this hurricane fix *missed*', hold=0.3, beats=[
        (0.3, "But those spots are fixed to the map. And a hurricane moves."),
    ]),
    dict(scene='ChairsDots', headline='Why this hurricane fix *missed*', hold=2.0, beats=[
        (0.2, "And look where the spots were, for storms in the eastern Pacific. Most of the push lands outside the right ocean."),
        (8.0, "Across six ocean regions, the push made almost no difference. What worked better? That's in the five-minute video."),
    ]),
]
