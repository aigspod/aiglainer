"""Short: dials. Facts: projects/collapse/AGENTS.md and the figures named in ../clinicshorts.py."""
VOICE = 'bella-nicole-heart'
SPEED = 1.0

SCENES = [
    dict(scene='DialsTogether', headline='Warm the ocean, land gets *colder*?', hold=0.3, beats=[
        (0.2, 'They warmed only the ocean, and this climate AI said the land would get colder.'),
        (6.0, "It had learned from simulations of recent decades, when the ocean's temperature and carbon dioxide rose together."),
        (12.3, 'So it never got to see what each one does by itself.'),
    ]),
    dict(scene='DialsRandom', headline='Warm the ocean, land gets *colder*?', hold=2.2, beats=[
        (0.2, 'The fix was a kind of trial. The team ran new physics simulations, where the carbon dioxide was drawn at random.'),
        (8.8, 'A new model, trained with those in the mix, closely matched the physics simulation.'),
        (14.5, "It's the same trick medicine uses to find out if a pill works. See the full video."),
    ]),
]
