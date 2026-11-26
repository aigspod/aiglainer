"""Short: whisper. Facts: §3.2, Eq. 1, App. B, Fig. 2a of arXiv:2611.25119v1, via projects/audit/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 1.0

SCENES = [
    dict(scene='WhisperRemoval', headline='Multiply a whisper, *get a whisper*', hold=0.4, beats=[
        (0.3, "How do you show that a feature inside an AI model really matters? You compare it with features that shouldn't."),
        (6.5, "Inside GraphCast, removing the storm excess of a convection feature made forecast storms deepen less, by a median of 2.5 hectopascals."),
        (13.0, "Comparison features, matched on how often they fire across the globe, did almost nothing. Typically under a tenth."),
    ]),
    dict(scene='WhisperExcess', headline='Multiply a whisper, *get a whisper*', hold=2.2, beats=[
        (0.3, "But inside the storm, those comparison features fired at about two percent of the convection feature's strength."),
        (6.0, "And the dial multiplies the excess above normal."),
        (10.0, "Multiply a whisper, and you still get a whisper."),
        (14.0, "A fair control would be just as active in the storm. The full story is in the ten-minute video."),
    ]),
]
