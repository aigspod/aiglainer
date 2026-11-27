"""Equations, typeset by `make tex` into tex/<key>.png and drawn with tex(c, key, x, y, size).
Colour names below can be used as {\\color{G}...}; W is the default ink."""
EQS = {
    # standard maths (our point): a model's expected score function under its own samples is zero
    'egrad': r'\mathbb{E}_{x\sim p}\big[\,\nabla \log p(x)\,\big] \;=\; {\color{Y}0}',
}
COLORS = dict(W='EFE5D6', Y='E3A75A', G='5AA6EC', F='45C99A', C='F07A4F', M='AAA0AD')
