"""Short: hindsight. Facts: abstract, Table 1, Table 3, §5 of arXiv:2611.25119v1, via projects/audit/AGENTS.md."""
VOICE = 'bella-nicole-heart'
SPEED = 1.0
SAY = {'Haishen': 'Hy-shen', 'Haiyan': 'Hy-yahn'}

SCENES = [
    dict(scene='HindDose', headline='A 51% fix, *in hindsight*', hold=0.4, beats=[
        (0.3, "A dial inside an AI weather model cut hurricane errors by half. Fifty-one percent. Here's the catch."),
        (6.0, "Researchers turned up a feature associated with convection inside GraphCast, on seven storms that intensified fast."),
        (13.0, "At each storm's best setting, the typical storm's error fell by about half. But each best setting was picked after the fact."),
        (19.5, "Haishen wanted a gentle push. At three times, its error more than tripled."),
    ]),
    dict(scene='HindFair', headline='A 51% fix, *in hindsight*', hold=2.2, beats=[
        (0.3, "So choose the setting fairly, using the other six storms, and test it on the one left out."),
        (5.0, "The typical error gets worse: 7.4 hectopascals, against 6.4 with no dial at all."),
        (12.0, "It helps five storms a little, and makes two of them much worse."),
        (15.0, "How would you pick the dose before you know the answer? The full story is in the ten-minute video."),
    ]),
]
