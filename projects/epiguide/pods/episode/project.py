"""Epiplexity Guided Data Selection and Generation: a single-host audio episode (an aigs pod extra, sequel to episode
29; see the topic's AGENTS.md). Script in episode.py; build with: make P=epiguide/pods/episode"""
KIND = 'podcast'
TITLE = 'What Should a Model Read Next?'
OUTPUT_NAME = 'Epiguide_pod.mp3'
SHOW = 'epiplexity guided · an explainer'   # ID3 album; an extra must not use the pod's show name
ARTIST = 'mahf708'
SUMMARY = ('Epiplexity Guided Data Selection and Generation (Su, Potapczynski et al.): a librarian that picks what a '
           'language model reads by the structure it adds, a writer that composes text for a student, and what the '
           'gains are made of. An unofficial explainer.')
BED = 0                     # talk on silence; music only in the theme, stings and outro
MUSIC = dict(style='encore', duck_db=9, duck_ramp=1.2)

DESCRIPTION = """What Should a Model Read Next? An unofficial explainer of "Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization", and a sequel to our episode on epiplexity.

Data may be the biggest lever for building better AI models, and good text is running out. So what should a model read next? Epiplexity measures the structure a learner with limited computing power can pull out of data, estimated as the area between a falling training curve and its floor. This paper turns that after-the-fact measure into stand-in signals used during training, twice: a librarian that picks which shelf of text to read next, and a writer that composes new text for a student model and is rewarded for teaching lessons that stick. Along the way: a lazy baseline that matches the best clever selector, half a point and what's inside it, a map that looks like its own first guess, why a model can't learn its own writing, and what the student actually gained.

Paper: Ellen Su, Andres Potapczynski, Shikai Qiu, Edward Hughes, Andrew Gordon Wilson. Epiplexity Guided Data Selection and Generation for Out-of-Distribution Generalization. NeurIPS 2026. arXiv:2608.11746v2 (4 Nov 2026). https://arxiv.org/abs/2608.11746
Code: https://github.com/eysu35/EpiSelect and https://github.com/eysu35/EpiGen
The earlier episode, on the paper that introduced epiplexity (episode 29, "Can computation create information?"): audio https://archive.org/details/epiplexity-pod, video https://youtu.be/JCLiEXVWQ7g
That paper: Finzi, Qiu, Jiang, Izmailov, Kolter, Wilson. From Entropy to Epiplexity: Rethinking Information for Computationally Bounded Intelligence. arXiv:2601.03220. https://arxiv.org/abs/2601.03220

Chapters
{chapters}

Questions to think about
{questions}

Notes
• "The lazy option" is the paper's Fig. 3: a 124M model trained only on Pile-CC (41% of the uncopyrighted Pile) against the ADO selector, average accuracy 0.43 vs 0.42.
• Fig. 2 (left) and Fig. 7 plot the same five single-shelf models with different values; reading the plotted points, Fig. 7 gives r = 0.88 (as quoted) and Fig. 2 about 0.91. Our check, from the figures' vector data.
• "Learning speed times how much you've read" is our reading of App. C (the gain is −n·dL/dn). With no cross-shelf links, EpiSelect's score becomes α(L − ε); ADO's core term is α(L − ε)/n, times a prior and a credit term (Eq. 8). The released code configures EpiSelect without the cross-shelf terms (EpiSelect_diag); the paper reports no result for it.
• Table 1, our arithmetic: at 124M, EpiSelect minus ADO is +0.15 points on average and −0.16 without BBQ; at 1.3B, +0.45 and +0.29 without BBQ (BBQ about 31.5 to 33.4%, near the one-in-three guessing rate). On the six tasks not near guessing at 1.3B: 54.5 (Natural), 55.3 (ADO), 55.7 (EpiSelect).
• The map (Fig. 4): App. B initializes each row of the shelf-to-shelf grid from a Dirichlet distribution weighted 10 to 1 toward the diagonal. In 20,000 simulated starting grids binned like Fig. 4, a typical one has about 23 strong diagonal cells and 15 off-diagonal cells above 0.1 (90% ranges 20 to 27 and 10 to 21); Fig. 4 has 27 and 13. The figure is drawn 31 by 31, though the text says 30 shelves. Our check.
• "A model can't learn its own writing, on average": for a model p, the expected gradient of log p over samples from p is zero (our point; standard maths, not the paper's). In the paper's Fig. 9, the frozen writer's student loss stays roughly flat (about 4.2 nats). By our arithmetic, GPT-2's perplexity on EpiGen's samples (58.2, i.e. 4.06 nats) is within about 0.01 nats per token of the generator's own entropy (4.05): the trained writer stays very close to GPT-2.
• Table 3: about 80% of the writer's +2.8 GLUE points over GPT-2 is CoLA (pretrained CoLA 26.1 ± 9.5); every synthetic-trained student gains 2.0 to 2.8 (the paper; 1.9 to 2.7 recomputed from per-task scores). Table 2: learner perplexity on OpenWebText 24.7 (GPT-2), 26.6 (frozen writer), 27.4 (EpiGen). Fig. 10 (read from the figure): with no real text in the reward buffer, zero-shot accuracy 0.275 vs about 0.280 for GPT-2.
• From the authors' released EpiSelect code (github.com/eysu35/EpiSelect), which may differ from the runs behind Table 1 (its README describes 31 domains capped at 4B tokens, 78.0B in total; the paper's App. E, 30 domains, 2B, 29.7B): each step's weights are 0.9 times a running average that starts from the natural mix, plus 0.1 times the softmax target, with no size prior. By our arithmetic that leaves about two thirds of the run's tokens drawn by the natural proportions. Per-domain weights are logged during training but not shown in the paper.
• Fig. 2 (middle): ADO's measured epiplexity is about the same as the natural mix's (about 950), while its accuracy is 0.7 points higher; EpiSelect's is about 40% higher, for 0.1 more.
• The closing questions are ours.
{voice}• An unofficial summary, not produced by the authors.
"""
