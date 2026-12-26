"""Short: sky-july. Upload title: "In July, These AIs Drift Apart" Long video: six. Facts: projects/sky/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='JulyHook', headline='A dip *in July*', hold=0.3, beats=[
        (0.5, "These weather AIs agree less in July. This isn't about their forecasts. It's about how they picture the weather inside."),
        (8.6, "Researchers scored how alike they are, for every month of 2020. Over the whole world, nothing much changes."),
        (16.9, "But look only at the belt that runs across Europe, Canada and Russia, and there's a dip."),
    ]),
    dict(scene='JulyWhy', headline='March, *then July*', hold=2.0, beats=[
        (0.5, "Take the European AI, and Google DeepMind's GraphCast. In March, they score 67. In July, 52."),
        (9.8, "So why? Here's our guess. In winter, the north gets big storms, that cross whole oceans. In summer, more of the weather is small and local, and that may leave more room to see it differently."),
        (23.9, "But the south has a summer too, and there's no dip there. So that can't be the whole story."),
        (30.3, "The paper doesn't settle it. What would you guess?"),
    ]),
]
