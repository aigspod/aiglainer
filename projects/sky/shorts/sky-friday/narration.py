"""Short: sky-friday. Upload title: "By Wednesday, Friday's Weather Is Mostly Gone" Long video: globe. Facts: projects/sky/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='FridayHook', headline='Friday’s weather, *a day later*', hold=0.3, beats=[
        (0.5, "Here's how one AI pictures the world's weather on a Friday, at noon."),
        (5.9, "Now compare that with its own picture a day later. It scores about 31, out of 100."),
    ]),
    dict(scene='FridayWeek', headline='By *Wednesday*', hold=2.0, beats=[
        (0.5, "Two days later, 20. By Wednesday, it's about 14, and there it stays, for weeks."),
        (7.4, "That's after taking out most of what's the same every day, like cold poles and warm tropics. It isn't the AI forgetting."),
        (16.1, "The weather itself moved on. Storms grow, travel, and die, and after five days or so, it's mostly a different set."),
        (24.7, "So this is a good sign. For this AI, the score is following the weather, not just the map."),
        (31.2, "How they took the map out is in the full video."),
    ]),
]
