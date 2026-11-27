"""Our checks of the paper's numbers (tables, figures, the Fig. 4 prior). Writes data/ours_checks.json.

  .pixi/envs/default/bin/python -I projects/epiguide/lab/check_paper.py

Everything here is our arithmetic on numbers printed in the paper (Tables 1-3) or read from its vector figures
(data/fig*.json, from extract_paper.py). Label it "our arithmetic" / "our check" on screen and aloud.
"""
import json, os
import numpy as np
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
J = lambda n: json.load(open(os.path.join(DATA, n)))
out = {}

# --- Fig. 2 left vs Fig. 7 left: same models, same caption numbers? -------------------------------------------
f2, f7 = J('fig2.json')['left'], J('fig7.json')
names = ['ArXiv', 'GitHub', 'Wikipedia', 'PubMed', 'PileCC']
def corr(d):
    x = np.array([d[n][0] for n in names], float); y = np.array([d[n][1] for n in names], float)
    r, p = stats.pearsonr(x, y); rho, _ = stats.spearmanr(x, y)
    return dict(pearson=round(r, 3), p=round(p, 3), spearman=round(rho, 2),
                epi_order=[names[i] for i in np.argsort(x)], acc_order=[names[i] for i in np.argsort(y)])
out['fig2_left'] = corr(f2) | {'points': f2}
out['fig7_left'] = corr(f7['epiplexity']) | {'points': f7['epiplexity']}
out['fig7_weight_norm'] = corr(f7['weight_norm'])

# --- Table 1 ------------------------------------------------------------------------------------------------
tasks = ['ARC', 'BBQ', 'CSQA', 'HSwag', 'LAM', 'LogiQA2', 'OBQA', 'PIQA', 'SciQ', 'WinoG']
chance = [25, 100 / 3, 20, 25, 0, 25, 25, 50, 25, 50]      # multiple-choice guessing rates; LAMBADA is open-ended
T1 = {'124M': {'Natural': [32.8, 40.6, 18.9, 28.0, 30.7, 22.9, 15.7, 60.8, 85.5, 50.7, 38.7],
               'ADO': [34.0, 40.1, 20.5, 28.1, 30.9, 23.9, 16.1, 62.3, 86.5, 51.7, 39.4],
               'EpiSelect': [34.9, 43.0, 20.3, 28.3, 30.2, 23.6, 15.5, 62.4, 86.5, 50.9, 39.5]},
      '1.3B': {'Natural': [40.0, 32.3, 19.6, 33.2, 45.2, 24.1, 19.1, 65.3, 91.1, 52.2, 42.2],
               'ADO': [41.1, 31.5, 20.1, 34.3, 45.5, 24.6, 20.3, 67.3, 91.2, 52.3, 42.8],
               'EpiSelect': [42.0, 33.4, 20.3, 34.3, 45.5, 24.9, 19.7, 67.8, 91.6, 53.2, 43.3]}}
t1 = {}
for size, rows in T1.items():
    e, a, nat = (np.array(rows[k][:10]) for k in ('EpiSelect', 'ADO', 'Natural'))
    near = [t for t, v, c in zip(tasks, np.maximum(np.maximum(e, a), nat), chance) if c and v < c + 3]
    keep = [i for i, t in enumerate(tasks) if t not in near]
    t1[size] = dict(recomputed_avg={k: round(float(np.mean(v[:10])), 2) for k, v in rows.items()},
                    epi_minus_ado=dict(zip(tasks, np.round(e - a, 1).tolist())),
                    epi_minus_ado_avg=round(float(np.mean(e - a)), 2),
                    epi_minus_ado_avg_without_BBQ=round(float(np.mean(np.delete(e - a, 1))), 2),
                    BBQ_share_of_gap=round(float((e - a)[1] / (e - a).sum()), 2),
                    tasks_within_3pts_of_guessing=near,
                    avg_on_other_tasks={k: round(float(np.mean(np.array(v[:10])[keep])), 2) for k, v in rows.items()})
out['table1'] = t1

# --- Table 3 (GLUE) -----------------------------------------------------------------------------------------
glue = ['CoLA', 'SST-2', 'MRPC', 'QQP', 'MNLI', 'QNLI', 'RTE']
T3 = {'Pretrained': [26.1, 91.4, 77.0, 89.0, 81.6, 88.2, 64.3], 'FrozenGen': [38.6, 91.3, 78.7, 89.2, 81.6, 88.3, 64.5],
      'EpiGen': [41.5, 91.6, 78.3, 89.1, 81.5, 88.4, 66.4], 'PPL': [37.5, 91.1, 78.5, 89.1, 81.7, 88.3, 65.0],
      'NoBuffer': [39.1, 91.4, 78.2, 89.1, 81.5, 88.4, 66.3]}
P = np.array(T3['Pretrained'])
out['table3'] = {k: dict(avg=round(float(np.mean(v)), 2), avg_without_CoLA=round(float(np.mean(v[1:])), 2),
                         gain=round(float(np.mean(v) - P.mean()), 2),
                         CoLA_share_of_gain=round(float((v[0] - P[0]) / 7 / (np.mean(v) - P.mean())), 2)
                         if k != 'Pretrained' else None) for k, v in ((k, np.array(v)) for k, v in T3.items())}
out['table3']['note'] = 'CoLA pretrained std 9.5 over 3 fine-tuning seeds (Table 3)'

# --- Fig. 4 vs the initial Dirichlet draw (App. B: gamma_m ~ Dir(p), p_m = 10, p_k = 1) ------------------------
g = np.array(J('fig4.json')['grid']); K = len(g)
rng = np.random.default_rng(0)
sims = []
for _ in range(20000):
    G = rng.dirichlet(np.r_[10, np.ones(K - 1)], size=K)        # row m: own domain first, then the others
    d, o = G[:, 0], G[:, 1:]
    sims.append(((d >= .2).sum(), ((d >= .1) & (d < .2)).sum(), (o >= .1).sum(), (o >= .2).sum()))
sims = np.array(sims)
obs = ((np.diag(g) == 2).sum(), (np.diag(g) == 1).sum(), ((g >= 1) & ~np.eye(K, dtype=bool)).sum(),
       ((g == 2) & ~np.eye(K, dtype=bool)).sum())
lab = ['diag 0.2-0.5', 'diag 0.1-0.2', 'off-diag >= 0.1', 'off-diag >= 0.2']
out['fig4_vs_init'] = dict(K=int(K), observed=dict(zip(lab, map(int, obs))),
                           init_mean=dict(zip(lab, np.round(sims.mean(0), 1).tolist())),
                           init_90pct_range=dict(zip(lab, [list(map(int, np.percentile(sims[:, i], [5, 95])))
                                                           for i in range(4)])),
                           note='a single draw of the initial gamma (before any fitting) binned like Fig. 4; Fig. 4 '
                                'is drawn with 31 rows and columns although the text says 30 domains')

# --- Fig. 9 and Table 2: the frozen learner reads its own writing ---------------------------------------------
f9 = J('fig9.json')
out['fig9'] = dict(reward_start=f9['reward_epigen'][0][1], reward_end=f9['reward_epigen'][-1][1],
                   reward_crosses_zero_step=next(s for s, v in f9['reward_epigen'] if v >= 0),
                   loss_frozen_start_end=[f9['loss_frozen'][0][1], f9['loss_frozen'][-1][1]],
                   loss_epigen_start_end=[f9['loss_epigen'][0][1], f9['loss_epigen'][-1][1]],
                   generator_entropy_table2={'FrozenGen': 4.16, 'EpiGen': 4.05},
                   note='a learner trained on samples from an identical model has zero expected gradient '
                        '(E_p[grad log p] = 0): FrozenGen starts with nothing to learn on average')

# --- small domains under near-uniform sampling (App. E, F.1) -------------------------------------------------
tok = 15.7e9
out['repetition'] = dict(train_tokens=tok, per_domain_if_uniform=tok / 30,
                         passes_over_5M_token_domain_if_uniform=round(tok / 30 / 5e6),
                         softmax_tau1_ratio_for_score_gap_1=round(float(np.e), 2),
                         note='App. E: smallest domains hold "single-millions of tokens"; Sec. 3.1 says repeated '
                              'tokens violate the prequential estimator')

json.dump(out, open(os.path.join(DATA, 'ours_checks.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
