"""Save the paper's embedded figure images to data/figs/ (gitignored). All of the paper's data figures are raster images, so
there are no curves to extract: show them as crops, and draw charts only from numbers in the text and tables.

    .pixi/envs/default/bin/python -I projects/mistic/extract_paper.py projects/mistic/paper/paper.pdf projects/mistic/data/figs
"""
import os, sys
import pymupdf

FIGS = {5: 'fig1', 7: 'fig2', 15: 'fig5', 17: 'fig6', 20: 'fig7', 21: 'fig8', 31: 'figB1', 32: 'figB2', 35: 'figC1', 36: 'figC2',
        37: 'figC3', 38: 'figC4', 40: 'figC5', 43: 'figC6', 45: 'figC7', 46: 'figC8', 48: 'figC10', 53: 'figD1', 54: 'figD2'}

doc = pymupdf.open(sys.argv[1])
os.makedirs(sys.argv[2], exist_ok=True)
for page, name in FIGS.items():
    xref = doc[page - 1].get_images(full=True)[0][0]
    pix = pymupdf.Pixmap(doc, xref)
    if pix.colorspace.n > 3:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    if pix.alpha:
        pix = pymupdf.Pixmap(pix, 0)
    pix.save(os.path.join(sys.argv[2], name + '.png'))
    print(name, pix.width, pix.height)
