"""Equations, typeset by `make tex` into tex/<key>.png and drawn with tex(c, key, x, y, size).
Colour names below can be used as {\\color{G}...}; W is the default ink."""
EQS = {
    # Eq. 3 of arXiv:2608.11746 (cross-domain scaling law)
    'law': r"\hat L_m = \epsilon_m + \beta_m\Big(\sum_k {\color{Y}\gamma_{mk}}\, n_k\Big)^{-\alpha_m}",
    # App. C: the marginal gain of one domain's tokens (our reading: learning speed x tokens read)
    'gain': r"\frac{\partial \hat S}{\partial n} \;\approx\; {\color{Y}n}\cdot\Big(-\frac{\partial \hat L}{\partial n}\Big)",
    # App. B.2 Eq. 8 (ADO, without its prior and credit terms) and Eq. 4 with a diagonal gamma (our arithmetic)
    'ado': r"\alpha_k\,\frac{\hat L_k-\epsilon_k}{{\color{C}n_k}}",
    'epi': r"\alpha_k\,(\hat L_k-\epsilon_k)\;{\color{Y}+\ \mathrm{links}}",
}
COLORS = dict(W='EFE5D6', Y='E3A75A', G='5AA6EC', F='45C99A', C='F07A4F', M='AAA0AD')
