"""Short: sky-redraw. Upload title: "One AI Edits. One Redraws." Long video: flipbook. Facts: projects/sky/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='RedrawHook', headline='One *edits*', hold=0.3, beats=[
        (0.5, "One changes smoothly. One jumps."),
        (4.3, "These are two AIs, each working on a single weather forecast. Think of every step they take as a page in a flipbook."),
        (12.8, "In the first AI, almost every page looks like the one before. 99 out of 100."),
    ]),
    dict(scene='RedrawJump', headline='One *redraws*', hold=2.0, beats=[
        (0.5, "Now the second."),
        (2.7, "Six calm pages. And then, a jump. The next page scores 22. Later on, there's one that scores 6."),
        (11.3, "What happened? Nothing in the weather."),
        (15.2, "That's where this AI shrinks its map of the world, to work on the bigger picture. Later, it blows the map up again, and you get two more jumps."),
        (25.0, "The first one is GraphCast. The second is Aurora."),
        (29.6, "And its last page has a surprise. That's in the full video."),
    ]),
]
