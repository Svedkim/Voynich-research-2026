"""Study #2 - bifolio-clustered bootstrap (prereg section 6): 10,000 replicates, evaluation
bifolio clusters resampled with replacement, fixed seed 20261224, 95% percentile intervals.
Transition tables (Targets 1-2) are held fixed inside the bootstrap (training uncertainty omitted,
as disclosed). Target 3 is a network statistic and is not bootstrapped (its uncertainty is the
exact null p-value)."""
import random

REPS = 10000
SEED = 20261224


def cluster_bootstrap(clusters, stat_fn, reps=REPS, seed=SEED):
    """clusters: dict bifolio -> sufficient statistics (list of numbers).
    stat_fn: summed statistics (list) -> scalar or tuple of scalars."""
    keys = sorted(clusters)
    n = len(keys)
    if n == 0:
        return None
    rng = random.Random(seed)
    point = stat_fn([sum(clusters[k][i] for k in keys) for i in range(len(clusters[keys[0]]))])
    draws = []
    for _ in range(reps):
        pick = [keys[rng.randrange(n)] for _ in range(n)]
        s = [sum(clusters[k][i] for k in pick) for i in range(len(clusters[keys[0]]))]
        draws.append(stat_fn(s))
    def pct(vals, q):
        vals = sorted(v for v in vals if v is not None)
        if not vals:
            return None
        pos = q * (len(vals) - 1)
        lo = int(pos); hi = min(lo + 1, len(vals) - 1)
        return vals[lo] + (vals[hi] - vals[lo]) * (pos - lo)
    if isinstance(point, tuple):
        ci = [tuple(pct([d[i] for d in draws], q) for q in (0.025, 0.975)) for i in range(len(point))]
    else:
        ci = tuple(pct(draws, q) for q in (0.025, 0.975))
    return {'point': point, 'ci95': ci, 'reps': reps, 'seed': seed, 'clusters': n}


def t1_stat(s):
    swaps, fw, ft, ww, wt = s
    if swaps == 0:
        return (None, None)
    return (100.0 * (ww + 0.5 * wt) / swaps, 100.0 * (fw + 0.5 * ft) / swaps)


def t2_stat(s):
    w, sg = s
    return 50.0 + 50.0 * sg / w if w else None


def cluster_bootstrap_generic(clusters, stat_fn, reps=REPS, seed=SEED):
    """Like cluster_bootstrap, but clusters map bifolio -> arbitrary payload (e.g. list of lines),
    and stat_fn(list_of_payloads) -> tuple of scalars. Used for Target 4."""
    keys = sorted(clusters)
    n = len(keys)
    if n == 0:
        return None
    rng = random.Random(seed)
    point = stat_fn([clusters[k] for k in keys])
    draws = []
    for _ in range(reps):
        draws.append(stat_fn([clusters[keys[rng.randrange(n)]] for _ in range(n)]))
    def pct(vals, q):
        vals = sorted(v for v in vals if v is not None and v == v)
        if not vals:
            return None
        pos = q * (len(vals) - 1)
        lo = int(pos); hi = min(lo + 1, len(vals) - 1)
        return vals[lo] + (vals[hi] - vals[lo]) * (pos - lo)
    ci = [tuple(pct([d[i] for d in draws], q) for q in (0.025, 0.975)) for i in range(len(point))]
    return {'point': tuple(point), 'ci95': ci, 'reps': reps, 'seed': seed, 'clusters': n}
