"""Short: sky-98. Upload title: "They Know Nothing. They Score 98." Long video: globe. Facts: projects/sky/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='BlankHook', headline='They know *nothing*', hold=0.3, beats=[
        (0.5, "Two weather AIs. No training at all. The settings inside them are random."),
        (6.7, "Show them both the same weather, and score how alike they are inside. 98 out of 100."),
    ]),
    dict(scene='BlankSpin', headline='Spin *one globe*', hold=2.0, beats=[
        (0.5, "What are they agreeing about? That the poles are cold, and the tropics are warm."),
        (6.7, "You don't need to learn that. It comes in with the map. So researchers spun one of the globes. Cold still sits over cold. Warm over warm."),
        (16.7, "But the storms don't line up anymore. Any score you still get is mostly the easy part."),
        (23.3, "Take it away, and the two blank AIs go from 98 to zero."),
        (28.8, "And the same two designs, after training? 81. The full test is in the longer video."),
    ]),
]
