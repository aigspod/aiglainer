"""Short: skip-window. Facts: arXiv:2610.24110v1, Sec. 3c, via projects/decoding/AGENTS.md. The observer is our picture."""
VOICE = 'michael-onyx'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='WindowAlone', headline='Can you forecast *alone?*', hold=0.3, beats=[
        (0.2, "Could you forecast the weather with no news from anywhere else? Your phone is dead. All you have is two pictures of the sky around you. One from now, one from six hours ago."),
        (13.0, "And you know the place, the hour, and the time of year."),
    ]),
    dict(scene='WindowMap', headline='No teamwork, *still* a forecast', hold=2.0, beats=[
        (0.3, "Scientists tried that on an AI. They skipped the sixteen stages where places swap news, and put in a small translator. And a forecast still came out."),
        (9.0, "Giant waves of air pressure, nearly where the full forecast puts them. Fainter, but there."),
        (15.0, "So how much of the weather is just habit? See the five-minute video."),
    ]),
]
