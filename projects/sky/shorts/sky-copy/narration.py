"""Short: sky-copy. Upload title: "The Copy From Page Six" Long video: flipbook. Facts: projects/sky/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {'How': '[How](/hˈW/)'}

SCENES = [
    dict(scene='CopyHook', headline='Back to *the start*', hold=0.3, beats=[
        (0.5, "This AI takes 48 steps to work out one forecast."),
        (5.2, "In the middle, its picture of the weather looks nothing like the one it started with."),
        (10.7, "But the last page looks a lot like the first again. How?"),
    ]),
    dict(scene='CopyKept', headline='The copy from *page six*', hold=2.0, beats=[
        (0.5, "On the way, the AI shrinks its map of the world, twice. That loses the fine detail."),
        (7.1, "So it keeps a copy of page six, before the shrinking starts."),
        (11.9, "And at the very end, it joins that copy onto its last page. So half of the last page is page six."),
        (19.5, "Another AI does it differently. Its copy goes in a little earlier, and gets worked over. And its last page looks nothing like its first."),
        (29.0, "Both of them are in the full video."),
    ]),
]
