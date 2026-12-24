"""Short: finch-song. Facts: Otchy et al. 2015, via projects/inference/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='SongGone', headline='The song that *came back*', hold=0.3, beats=[
        (0.5, "Scientists switched off one small spot in a finch's brain, and his song fell apart. So that's the part that sings. Right?"),
    ]),
    dict(scene='SongBack', headline='The song that *came back*', hold=2.0, beats=[
        (0.5, "But in birds where that same spot was destroyed for good, the song came back. Within days."),
        (7.7, "That spot sends signals to a second one, with its own job in the song. Knock out the first, and the second is thrown off too. Then, it seems to settle down."),
        (19, "People who study AI can fall into the same trap. Break a part, and you learn what breaks. Not what the part was for."),
        (27.8, "The whole story is in the four-minute video."),
    ]),
]
