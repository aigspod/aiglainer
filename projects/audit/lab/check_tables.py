"""Our checks on the paper's Tables 1-3 and Fig. 2a (Gu & Last, arXiv:2611.25119v1). Pure arithmetic on the
published numbers; writes ../data/ours_checks.json. Run: python3 projects/audit/lab/check_tables.py"""
import json, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
STORMS = ['Ida', 'Michael', 'Haishen', 'Goni', 'Haiyan', 'Patricia', 'Wilma']
A = [1, 1.25, 1.5, 2, 2.5, 3]
# Table 1, minimum-MSLP error (hPa) per alpha (rows) and storm (columns)
T1 = {'conv': [[8.87, 6.40, 4.87, 4.71, 1.81, 6.56, 11.37], [8.21, 6.05, 3.08, 4.45, 1.23, 6.54, 11.14],
               [7.43, 5.72, 2.37, 4.30, 1.67, 6.53, 10.71], [5.25, 4.67, 7.02, 3.73, 4.51, 6.50, 10.24],
               [2.59, 3.36, 12.88, 2.90, 7.54, 6.44, 9.69], [4.06, 1.62, 16.10, 1.98, 9.58, 6.51, 8.94]],
      'vort': [[8.89, 6.51, 4.59, 4.63, 1.79, 6.53, 11.19], [7.79, 5.90, 4.70, 4.35, 1.64, 6.22, 10.24],
               [6.68, 5.25, 4.51, 3.98, 1.55, 5.84, 9.33], [4.78, 4.25, 4.34, 3.40, 1.44, 5.12, 8.10],
               [3.52, 3.23, 3.95, 2.83, 1.39, 4.43, 7.08], [2.54, 2.50, 3.90, 2.40, 1.47, 3.81, 6.74]]}
T3 = {'conv': [7.43, 5.72, 12.88, 3.73, 7.54, 6.50, 9.69], 'vort': [2.54, 2.50, 3.90, 2.40, 1.47, 3.81, 6.74],
      'bias': [3.96, 1.78, 2.70, 1.05, 1.98, 2.28, 7.25]}
# Fig. 2a, deepening removed (hPa) at alpha = 0, read from the vector figure (Ida..Haishen order re-keyed to STORMS)
F2A = {'conv': dict(Ida=2.46, Wilma=2.68, Goni=1.75, Michael=1.81, Patricia=-0.02, Haiyan=6.62, Haishen=6.76),
       'vort': dict(Ida=7.36, Wilma=7.35, Goni=3.51, Michael=2.95, Patricia=1.90, Haiyan=1.42, Haishen=0.98)}

out = {}
for f in ('conv', 'vort'):
    t = T1[f]
    col = lambda j: [t[i][j] for i in range(len(A))]
    best = {s: A[min(range(len(A)), key=lambda i: t[i][j])] for j, s in enumerate(STORMS)}
    fixed = {str(a): st.median(t[i]) for i, a in enumerate(A)}
    loo, pick = [], {}
    for j, s in enumerate(STORMS):
        others = [k for k in range(7) if k != j]
        i = min(range(1, len(A)), key=lambda i: st.median([t[i][k] for k in others]))   # amplification only (alpha > 1)
        pick[s] = A[i]; loo.append(t[i][j])
    out[f] = dict(best_alpha=best, median_error_at_fixed_alpha=fixed, loo_alpha=pick, loo_errors=loo,
                  loo_median=st.median(loo), loo_matches_table3=[round(x, 2) for x in loo] == T3[f],
                  baseline_median=st.median(t[0]), removed_at_alpha0=F2A[f])
    print(f, 'best', best, '\n  fixed-alpha medians', {k: round(v, 2) for k, v in fixed.items()},
          '\n  LOO picks', pick, 'median', st.median(loo), 'matches Table 3:', out[f]['loo_matches_table3'])
out['bias_median'] = st.median(T3['bias'])
json.dump(out, open(os.path.join(HERE, '..', 'data', 'ours_checks.json'), 'w'), indent=1)
