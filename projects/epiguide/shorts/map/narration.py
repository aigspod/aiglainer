"""Short: map. Facts: Fig. 4, App. B; our check of arXiv:2608.11746v2, via projects/epiguide/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 1.0

SCENES = [
    dict(scene='MapFig', headline='Learned, or just the *first guess*?', hold=0.4, beats=[
        (0.3, "This grid says how much reading one shelf of text helps a model on every other shelf. It's fitted during training."),
        (6.5, 'A bright diagonal, each shelf helping itself, and thirteen faint links, by our count. The paper calls it sparse and directional.'),
    ]),
    dict(scene='MapPrior', headline='Learned, or just the *first guess*?', hold=2.2, beats=[
        (0.3, 'But the fit starts from a random guess that already favours the diagonal. So we drew those starting guesses ourselves.'),
        (8.0, "A typical guess has about twenty-three strong diagonal cells and fifteen faint links. The paper's grid has twenty-seven and thirteen. Both inside the usual range."),
        (15.0, "That doesn't prove nothing was learned. It means this figure can't show us what was. More in the full video."),
    ]),
]
