"""Equations, typeset by `make tex` into tex/<key>.png and drawn with tex(c, key, x, y, size).
Colour names below can be used as {\\color{G}...}; W is the default ink."""
EQS = {
    # App. C, Eq. 2 (the grid-lock score)
    'sf': r's_f \;=\; \mathrm{corr}\big(\text{rotated},\ {\color{Y}\text{stays}}\big) \;-\; \mathrm{corr}\big(\text{rotated},\ {\color{G}\text{follows}}\big)',
}
COLORS = dict(W='EFE5D6', Y='E3A75A', G='5AA6EC', F='45C99A', C='F07A4F', M='AAA0AD')
