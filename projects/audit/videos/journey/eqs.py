"""Equations, typeset by `make tex` into tex/<key>.png and drawn with tex(c, key, x, y, size).
Colour names below can be used as {\\color{G}...}; W is the default ink."""
EQS = {
    # Eq. 1 of arXiv:2611.25119
    'dial': r"f' = f + ({\color{Y}\alpha} - 1)\,\max\!\big(f - {\color{M}f_{\mathrm{normal}}},\ 0\big)",
}
COLORS = dict(W='EFE5D6', Y='E3A75A', G='5AA6EC', F='45C99A', C='F07A4F', M='AAA0AD')
