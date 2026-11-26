"""Short: mesh. Facts: §2, §3.1, App. C, Figs. 1, 5, 6 of arXiv:2611.25119v1, via projects/audit/AGENTS.md."""
VOICE = 'michael-onyx'
SPEED = 0.94
PACE = dict(sentence=0.4, question=0.35, gap=0.5)

SCENES = [
    dict(scene='MeshSpin', headline='The mesh *shows through*', hold=0.4, beats=[
        (0.3, "Take an AI weather model, and spin the weather a quarter of the way around the planet."),
        (5.0, "Inside the model, most features slide right along with the weather."),
        (8.0, "But six stay exactly where they were, stuck to the model's own mesh."),
    ]),
    dict(scene='MeshPrints', headline='The mesh *shows through*', hold=0.3, beats=[
        (0.3, "Look where they fire. Whole triangles. Regular dots. A fine lattice."),
        (6.0, "In our reading, that's the mesh itself, showing through."),
    ]),
    dict(scene='MeshOff', headline='The mesh *shows through*', hold=2.2, beats=[
        (0.3, "Set the lattice feature to zero, and two-day forecasts of the mid-atmosphere get nineteen percent worse."),
        (5.0, "Its near twin, an even denser lattice, does nothing at all."),
        (10.5, "But zero isn't neutral. It may be a state the model has hardly ever seen."),
        (15.0, "Why would a weather model need scaffolding? The full story is in the eight-minute video."),
    ]),
]
