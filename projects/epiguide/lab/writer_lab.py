"""Our toy version of EpiGen's three rewards (not the paper's experiment): a writer and a student on a tiny language.

  .pixi/envs/default/bin/python -I projects/epiguide/lab/writer_lab.py [--steps 3000] [--seeds 3]

The "language" is a random Markov chain over V tokens (rows drawn from a sparse Dirichlet): the stand-in for natural
text. Writer and student are both bigram models (a V x V table of logits) that start as exact copies of that chain,
like the paper's two copies of GPT-2. Each round the writer samples a batch, the student takes K gradient steps on it,
and the writer gets a REINFORCE update (Eq. 7, EMA baseline) with one of three rewards:
  ppl       minus the student's mean loss on the batch (easy text; the paper's PPL reward, our version)
  nobuffer  the student's loss drop on the batch it just studied (the paper's NoBuffer)
  buffer    the student's loss drop on the batch plus a sample of earlier batches (Eq. 6, EpiGen)
  frozen    no writer update (FrozenGen)
Reported per arm: the writer's entropy rate (nats/token), the 4-gram repetition rate within a sequence, and
"naturalness": the original chain's loss on the writer's text (the analogue of GPT-2 perplexity on the samples),
alongside the same numbers for text from the original chain. Writes data/ours_writer.json.

Result (Nov 27, 2026, 3 seeds): ppl collapses into loops; buffer stays near the language; nobuffer is gamed too, but
into loops it can cram rather than the paper's drift toward noise (a bigram student can't memorize gibberish).

Toy choices that differ from the paper: bigram models instead of transformers; the advantage is divided by a running
standard deviation (the raw rewards are tiny); one learner learning rate for every arm.
"""
import argparse, json, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, L = 12, 48            # vocabulary, sequence length


def softmax(z):
    z = z - z.max(-1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(-1, keepdims=True)


def sample(logits, n, rng):
    P = softmax(logits)
    x = np.empty((n, L), int)
    x[:, 0] = rng.integers(V, size=n)
    cum = P.cumsum(1)
    for t in range(1, L):
        u = rng.random(n)
        x[:, t] = (u[:, None] > cum[x[:, t - 1]]).sum(1).clip(0, V - 1)
    return x


def counts(x):
    C = np.zeros((V, V))
    np.add.at(C, (x[:, :-1].ravel(), x[:, 1:].ravel()), 1)
    return C


def nll(logits, x):
    """mean loss per transition (nats)"""
    C = counts(x)
    logP = np.log(softmax(logits))
    return -(C * logP).sum() / C.sum()


def grad_nll(logits, x):
    C = counts(x)
    P = softmax(logits)
    return (C.sum(1, keepdims=True) * P - C) / C.sum()


def entropy_rate(logits, x):
    P = softmax(logits)
    H = -(P * np.log(P + 1e-12)).sum(1)
    C = counts(x).sum(1)
    return float((H * C).sum() / C.sum())


def rep4(x):
    reps = tot = 0
    for s in x:
        seen = set()
        for i in range(len(s) - 3):
            g = tuple(s[i:i + 4])
            reps += g in seen
            tot += 1
            seen.add(g)
    return reps / tot


def run(arm, steps, seed, B=16, K=5, lr_s=1.0, lr_g=10.0, M=8):
    rng = np.random.default_rng(seed)
    world = np.log(rng.dirichlet(np.full(V, 0.35), size=V) + 1e-6)       # the "language"
    gen, stu = world.copy(), world.copy()
    buf, base, var = [], 0.0, 1e-4
    hist = []
    for t in range(steps):
        x = sample(gen, B, rng)
        ev = x if arm != 'buffer' else np.concatenate([x] + [buf[i] for i in rng.integers(len(buf), size=min(M, len(buf)))] if buf else [x])
        pre = nll(stu, ev)
        for _ in range(K):
            stu -= lr_s * grad_nll(stu, x)
        post = nll(stu, ev)
        r = {'ppl': -nll(stu, x), 'nobuffer': pre - post, 'buffer': pre - post, 'frozen': 0.0}[arm]
        if arm != 'frozen':
            adv = (r - base) / np.sqrt(var)
            gen += lr_g * adv * (-grad_nll(gen, x))        # d log p(batch) / d logits, per transition
            base = 0.99 * base + 0.01 * r
            var = 0.99 * var + 0.01 * (r - base) ** 2 + 1e-8
        buf.append(x)
        if t % max(1, steps // 30) == 0 or t == steps - 1:
            hist.append([t, round(r, 5)])
    xs = sample(gen, 256, rng)
    xw = sample(world, 256, rng)
    letters = lambda s: ''.join('abcdefghijkl'[i] for i in s)
    return dict(entropy=entropy_rate(gen, xs), rep4=rep4(xs), naturalness=nll(world, xs),
                text=[letters(s) for s in xs[:3]], world_text=[letters(s) for s in xw[:3]],
                world=dict(entropy=entropy_rate(world, xw), rep4=rep4(xw), naturalness=nll(world, xw)),
                reward=hist)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--steps', type=int, default=3000)
    ap.add_argument('--seeds', type=int, default=3)
    a = ap.parse_args()
    out = dict(source='our toy run, projects/epiguide/lab/writer_lab.py (not the paper)', V=V, L=L, steps=a.steps, arms={})
    for arm in ('frozen', 'ppl', 'nobuffer', 'buffer'):
        rs = [run(arm, a.steps, s) for s in range(a.seeds)]
        out['arms'][arm] = {k: [round(float(np.mean([r[k] for r in rs])), 4), round(float(np.std([r[k] for r in rs])), 4)]
                            for k in ('entropy', 'rep4', 'naturalness')}
        out['arms'][arm]['reward_seed0'] = rs[0]['reward']
        out['arms'][arm]['text_seed0'] = rs[0]['text']
        out['world_text_seed0'] = rs[0]['world_text']
        out['world'] = {k: round(float(np.mean([r['world'][k] for r in rs])), 4) for k in ('entropy', 'rep4', 'naturalness')}
        print(arm, {k: v for k, v in out['arms'][arm].items() if k != 'reward_seed0'}, flush=True)
    print('world', out['world'])
    json.dump(out, open(os.path.join(ROOT, 'data', 'ours_writer.json'), 'w'), indent=1)
