"""Helpers for the DS-303 labs: the data of a public employment agency (the case organisation), graph tools, estimators the
course provides, checks and safety nets.

    import employment as U

NumPy, pandas, SciPy, statsmodels and networkx. Nothing calls or downloads a model.

Environment variables
    DS303_QUICK=1      fewer bootstrap samples and placebo runs, for a fast run
    DS303_STRICT=1     solution runs: a failed check stops the run
    DS303_WRITE_REF=1  the trainer's run that writes data/reference/ (the safety nets read it)
"""

from __future__ import annotations

import itertools
import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

for _stream in (sys.stdout, sys.stderr):  # a Windows console or a redirected run may not default to UTF-8
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

LABS = Path(__file__).resolve().parent
DATA = LABS / "data"
REF = DATA / "reference"
ART = LABS / "artifacts"

QUICK = os.environ.get("DS303_QUICK", "0") == "1"
STRICT = os.environ.get("DS303_STRICT", "0") == "1"
WRITE_REF = os.environ.get("DS303_WRITE_REF", "0") == "1"
MODE = "quick" if QUICK else "full"
SEED = 303
CUTOFF = 60.0
COVARIATES = ["age", "sex", "education", "months_unemployed", "prior_wage_k", "region"]


def pick(full, quick):
    """The full value, or the small one in quick mode."""
    return quick if QUICK else full


def rng(offset: int = 0) -> np.random.Generator:
    """A seeded generator. The same offset gives the same draws on every run."""
    return np.random.default_rng(SEED + offset)


# ---------------------------------------------------------------- checks and safety nets

def check(ok, what: str) -> bool:
    """Print a tick or a cross. In a solution run (DS303_STRICT=1) a cross stops the run."""
    ok = bool(ok)
    print(("✅ " if ok else "❌ ") + what)
    if STRICT and not ok:
        raise AssertionError(what)
    return ok


def _jsonable(v):
    if isinstance(v, pd.DataFrame):
        return {"__frame__": json.loads(v.to_json(orient="split"))}
    if isinstance(v, pd.Series):
        return {"__series__": {"index": [list(i) if isinstance(i, tuple) else i for i in v.index],
                               "data": _jsonable(v.to_numpy()), "name": v.name,
                               "multi": isinstance(v.index, pd.MultiIndex)}}
    if isinstance(v, np.ndarray):
        return {"__array__": v.tolist()}
    if isinstance(v, (np.floating, np.integer, np.bool_)):
        return v.item()
    if isinstance(v, dict):
        return {str(k): _jsonable(x) for k, x in v.items()}
    if isinstance(v, (list, tuple, set)):
        return [_jsonable(x) for x in v]
    return v


def _unjson(v):
    if isinstance(v, dict):
        if "__array__" in v:
            return np.array(v["__array__"])
        if "__frame__" in v:
            f = v["__frame__"]
            return pd.DataFrame(f["data"], index=f["index"], columns=f["columns"])
        if "__series__" in v:
            f = v["__series__"]
            data = f["data"]["__array__"] if isinstance(f["data"], dict) else f["data"]
            idx = pd.MultiIndex.from_tuples([tuple(i) for i in f["index"]]) if f.get("multi") else f["index"]
            return pd.Series(data, index=idx, name=f.get("name"))
        return {k: _unjson(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_unjson(x) for x in v]
    return v


def keep(lab: str, name: str, value):
    """In the trainer's reference run, store a result for the safety net of that exercise."""
    if not WRITE_REF:
        return
    REF.mkdir(parents=True, exist_ok=True)
    path = REF / f"{lab}.json"
    store = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    store[name] = _jsonable(value)
    path.write_text(json.dumps(store, indent=1) + "\n", encoding="utf-8", newline="\n")


def reference(lab: str, name: str):
    """The stored result of an exercise, for a participant who has not finished it yet."""
    if STRICT:
        raise AssertionError(f"a solution run took the safety net of {lab}/{name}")
    print(f"↪ using the reference result for {name}: finish the exercise to use your own")
    store = json.loads((REF / f"{lab}.json").read_text(encoding="utf-8"))
    return _unjson(store[name])


def truth() -> dict:
    """The true effects the generator planted (data/truth.json)."""
    return json.loads((DATA / "truth.json").read_text(encoding="utf-8"))


def artifacts(lab: str) -> Path:
    """A folder for this lab's outputs (labs/artifacts/<lab>/), never committed."""
    p = ART / lab
    p.mkdir(parents=True, exist_ok=True)
    return p


def pp(x: float) -> str:
    """A probability difference in percentage points: 0.112 -> '11.2 points'."""
    return f"{100 * x:.1f} points"


# ---------------------------------------------------------------- data

def records() -> pd.DataFrame:
    """60,000 job seekers of the 2024 and 2025 intakes."""
    return pd.read_csv(DATA / "records.csv")


def panel() -> pd.DataFrame:
    """13 regions x 2018-2026: wage subsidy adoption year (0 = never) and placement rates in %."""
    return pd.read_csv(DATA / "panel.csv")


def graduates() -> pd.DataFrame:
    """13 regions x 36 quarters of graduate employment, in %."""
    return pd.read_csv(DATA / "graduates_q.csv")


def analyst() -> pd.DataFrame:
    """The 2025 intake as an earlier analyst had it: no education column."""
    return pd.read_csv(DATA / "analyst_2025.csv")


def analyst_pairs() -> pd.DataFrame:
    """That analyst's 1:1 matched pairs."""
    return pd.read_csv(DATA / "analyst_2025_pairs.csv")


def stipend() -> pd.DataFrame:
    return pd.read_csv(DATA / "stipend_panel.csv")


def requests() -> list[dict]:
    return json.loads((DATA / "requests.json").read_text(encoding="utf-8"))


def dags() -> dict:
    return json.loads((DATA / "dags.json").read_text(encoding="utf-8"))


# ---------------------------------------------------------------- causal graphs

def dag(name: str):
    """One of the three graphs of data/dags.json as a networkx DiGraph, with its question attached."""
    import networkx as nx
    spec = dags()[name]
    g = nx.DiGraph()
    g.add_edges_from(spec["edges"])
    g.graph.update({k: spec[k] for k in ("question", "treatment", "outcome", "candidates")})
    return g


def paths(g, x: str, y: str) -> list[list[str]]:
    """Every path between x and y that visits no node twice, ignoring the direction of the arrows.
    Sorted by length, then by name, so the order is the same with every networkx version."""
    import networkx as nx
    return sorted(nx.all_simple_paths(g.to_undirected(as_view=True), x, y), key=lambda p: (len(p), p))


def arrows(g, path: list[str]) -> str:
    """A path written with its arrows: 'trained <- age -> employed_12m'."""
    out = path[0]
    for a, b in zip(path, path[1:]):
        out += (" -> " if g.has_edge(a, b) else " <- ") + b
    return out


def colliders_on(g, path: list[str]) -> list[str]:
    """The nodes of a path where both arrows point in."""
    return [b for a, b, c in zip(path, path[1:], path[2:]) if g.has_edge(a, b) and g.has_edge(c, b)]


def d_separated(g, x: str, y: str, z) -> bool:
    """True when z blocks every path between x and y (networkx's d-separation test)."""
    import networkx as nx
    return nx.is_d_separator(g, {x}, {y}, set(z))


def draw(g, ax=None, highlight=()):
    """A quick layered drawing of a graph (treatment and outcome in colour)."""
    import matplotlib.pyplot as plt
    import networkx as nx
    ax = ax or plt.subplots(figsize=(11, 6))[1]
    for layer, nodes in enumerate(nx.topological_generations(g)):
        for n in nodes:
            g.nodes[n]["layer"] = layer
    pos = nx.multipartite_layout(g, subset_key="layer")
    t, o = g.graph.get("treatment"), g.graph.get("outcome")
    colours = ["#1aa39a" if n == t else "#e8684a" if n == o else "#f2c14e" if n in highlight else "#dfe6ee" for n in g]
    nx.draw_networkx(g, pos, ax=ax, node_color=colours, node_size=1300, font_size=8, arrowsize=14)
    ax.set_axis_off()
    return ax


# ---------------------------------------------------------------- selection on observables

PS_FORMULA = ("trained ~ age + I(age**2) + C(sex) + C(education) + months_unemployed + I(months_unemployed**2)"
              " + prior_wage_k + I(prior_wage_k == 0) + C(region)")


def smd(df: pd.DataFrame, cols: list[str], treat: str = "trained", weights=None) -> pd.Series:
    """Standardised mean differences (treated minus control, over the pooled unweighted SD).
    Categorical columns are expanded into one indicator per level."""
    w = np.ones(len(df)) if weights is None else np.asarray(weights, float)
    x = pd.get_dummies(df[cols], dtype=float)
    t = df[treat].to_numpy() == 1
    out = {}
    for c in x.columns:
        v = x[c].to_numpy()
        m1 = np.average(v[t], weights=w[t])
        m0 = np.average(v[~t], weights=w[~t])
        sd = np.sqrt((v[t].var() + v[~t].var()) / 2)
        out[c] = 0.0 if sd == 0 else (m1 - m0) / sd
    return pd.Series(out, name="smd")


def ess(w) -> float:
    """Kish's effective sample size of a set of weights."""
    w = np.asarray(w, float)
    return float(w.sum() ** 2 / (w ** 2).sum())


def cluster_draw(df: pd.DataFrame, cluster: str, g: np.random.Generator, strata: str | None = None) -> pd.DataFrame:
    """One bootstrap sample of whole clusters, drawn with replacement. Each drawn copy gets its own id
    ('R03#4'), so a cluster drawn twice counts as two. With strata (a column constant within a cluster,
    such as the adoption cohort), clusters are drawn within each stratum: every sample keeps the number
    of clusters of each stratum, so it never loses all the never-treated regions."""
    if strata:
        first = df.groupby(cluster, sort=False)[strata].first()
        pools = [first.index[first == s].to_numpy() for s in pd.unique(first)]
    else:
        pools = [df[cluster].unique()]
    draw = np.concatenate([g.choice(p, size=len(p), replace=True) for p in pools])
    groups = {k: v for k, v in df.groupby(cluster)}
    return pd.concat([groups[k].assign(**{cluster: f"{k}#{i}"}) for i, k in enumerate(draw)])


def bootstrap(fn, df: pd.DataFrame, reps: int | None = None, cluster: str | None = None, seed: int = 0,
              strata: str | None = None):
    """A percentile bootstrap of fn(df) -> float. With cluster, whole clusters are resampled;
    with strata as well, within each stratum (see cluster_draw)."""
    reps = reps or pick(200, 40)
    g = rng(seed)
    vals = []
    if cluster:
        for _ in range(reps):
            vals.append(fn(cluster_draw(df, cluster, g, strata)))
    else:
        for _ in range(reps):
            vals.append(fn(df.iloc[g.integers(0, len(df), len(df))]))
    vals = np.array(vals)
    return float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))


# ---------------------------------------------------------------- panels: the staggered estimator

def att_gt(df: pd.DataFrame, y: str = "placement_rate", unit: str = "region", time: str = "year",
           group: str = "adopt_year", control: str = "never", anticipation: int = 0) -> pd.DataFrame:
    """Group-time average effects in the manner of Callaway and Sant'Anna (2021), without covariates.

    For each adoption cohort g and year t, the change in the cohort's mean outcome from its base year
    (g - 1 - anticipation) to t, minus the same change for the comparison units: the never-treated
    (control="never") or the units not yet treated by t and by the base year (control="notyet").
    Years before the base year give the leads (pre-period placebo comparisons, base year varying).
    Returns one row per (g, t) with the estimate, the event time e = t - g and the cohort's size."""
    wide = df.pivot(index=unit, columns=time, values=y)
    gmap = df.groupby(unit)[group].first()
    years = sorted(wide.columns)
    rows = []
    for g in sorted(v for v in gmap.unique() if v):
        members = gmap.index[gmap == g]
        for t in years:
            base = g - 1 - anticipation if t >= g - anticipation else t - 1   # leads: short differences
            if t == base:
                continue
            if base not in wide.columns:
                continue
            if control == "never":
                ctrl = gmap.index[gmap == 0]
            else:
                ctrl = gmap.index[(gmap == 0) | (gmap > max(t, base) + anticipation)]
            if len(ctrl) == 0:
                continue
            d_tr = (wide.loc[members, t] - wide.loc[members, base]).mean()
            d_co = (wide.loc[ctrl, t] - wide.loc[ctrl, base]).mean()
            rows.append({"cohort": int(g), "year": int(t), "event_time": int(t - g),
                         "att": float(d_tr - d_co), "n_units": len(members), "n_controls": len(ctrl)})
    return pd.DataFrame(rows)


def aggregate(gt: pd.DataFrame, by: str = "overall") -> pd.Series | float:
    """Aggregate group-time effects: 'overall' (post-adoption cells, weighted by cohort size),
    'event' (by event time) or 'cohort'."""
    post = gt[gt["event_time"] >= 0]
    if by == "overall":
        return float(np.average(post["att"], weights=post["n_units"]))
    if by == "event":
        return gt.groupby("event_time").apply(lambda d: np.average(d["att"], weights=d["n_units"]), include_groups=False)
    if by == "cohort":
        return post.groupby("cohort")["att"].mean()
    raise ValueError(by)


# ---------------------------------------------------------------- synthetic control

def synth_weights(donors_pre: np.ndarray, treated_pre: np.ndarray) -> np.ndarray:
    """Non-negative donor weights that add up to 1 and minimise the pre-period squared gap.
    donors_pre: periods x donors; treated_pre: periods."""
    from scipy.optimize import minimize
    k = donors_pre.shape[1]
    obj = lambda w: float(np.sum((treated_pre - donors_pre @ w) ** 2))
    res = minimize(obj, np.full(k, 1 / k), method="SLSQP", bounds=[(0, 1)] * k,
                   constraints=[{"type": "eq", "fun": lambda w: w.sum() - 1}],
                   options={"maxiter": 500, "ftol": 1e-10})
    w = np.clip(res.x, 0, None)
    return w / w.sum()


def rmspe(gap: np.ndarray) -> float:
    return float(np.sqrt(np.mean(np.asarray(gap) ** 2)))


# ---------------------------------------------------------------- sensitivity

def rosenbaum_p(pairs: pd.DataFrame, gamma: float) -> float:
    """Upper bound of the one-sided p-value of McNemar's test for matched pairs with a binary outcome,
    when hidden bias may multiply the odds of treatment within a pair by up to gamma."""
    from scipy.stats import binom
    t = (pairs["treated_employed"] == 1) & (pairs["control_employed"] == 0)
    c = (pairs["treated_employed"] == 0) & (pairs["control_employed"] == 1)
    n, k = int(t.sum() + c.sum()), int(t.sum())
    p_plus = gamma / (1 + gamma)
    return float(binom.sf(k - 1, n, p_plus))


def partial_r2(t_value: float, dof: int) -> float:
    """Partial R2 of a regressor with the outcome, from its t-value (Cinelli and Hazlett 2020)."""
    return float(t_value ** 2 / (t_value ** 2 + dof))


def robustness_value(t_value: float, dof: int, q: float = 1.0) -> float:
    """The share of residual variance of both treatment and outcome that is enough for a confounder to
    reduce the estimate by 100*q % (Cinelli and Hazlett 2020)."""
    f = q * abs(t_value) / np.sqrt(dof)
    return float(0.5 * (np.sqrt(f ** 4 + 4 * f ** 2) - f ** 2))


def bias_bound(se: float, dof: int, r2_yz: float, r2_dz: float) -> float:
    """The largest bias a confounder with these partial R2 values can produce (Cinelli and Hazlett 2020)."""
    return float(np.sqrt(r2_yz * r2_dz / (1 - r2_dz)) * se * np.sqrt(dof))


# ---------------------------------------------------------------- plots

def style():
    import matplotlib.pyplot as plt
    plt.rcParams.update({"figure.figsize": (8, 4.5), "axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.alpha": 0.3, "font.size": 10})


def show(fig, lab: str, name: str):
    """Save a figure into artifacts/<lab>/ and show it in a notebook; close it in a script run."""
    import matplotlib.pyplot as plt
    path = artifacts(lab) / f"{name}.png"
    fig.savefig(path, dpi=110, bbox_inches="tight")
    print("figure:", path.relative_to(LABS).as_posix())
    if "ipykernel" in sys.modules:
        plt.show()
    else:
        plt.close(fig)


def backdoor(g, x: str, y: str, z) -> bool:
    """The course's reference backdoor test: no descendant of x in z, and z d-separates x and y once
    the arrows out of x are removed. Lab 1.3 asks you to write your own; this is its safety net."""
    import networkx as nx
    z = set(z)
    if z & nx.descendants(g, x):
        return False
    cut = g.copy()
    cut.remove_edges_from(list(g.out_edges(x)))
    return d_separated(cut, x, y, z)


def propensity(df: pd.DataFrame, formula: str = PS_FORMULA) -> np.ndarray:
    """The course's propensity model (Lab 2.1): a logistic regression of training on set B."""
    import statsmodels.formula.api as smf
    fit = smf.logit(formula, df).fit(disp=0)
    return np.asarray(fit.predict(df))


def match_att(df: pd.DataFrame, ps, y: str = "employed_12m", treat: str = "trained", caliper_sd: float = 0.2):
    """The course's matching (Lab 2.2): each treated unit to its nearest control on the logit of the
    propensity score, with replacement, within caliper_sd standard deviations of that logit.
    Returns (att, matched treated positions, matched control positions)."""
    lg = np.log(np.asarray(ps) / (1 - np.asarray(ps)))
    t = df[treat].to_numpy() == 1
    ti, ci = np.flatnonzero(t), np.flatnonzero(~t)
    order = ci[np.argsort(lg[ci])]
    sl = lg[order]
    pos = np.clip(np.searchsorted(sl, lg[ti]), 1, len(sl) - 1)
    left, right = order[pos - 1], order[pos]
    best = np.where(np.abs(lg[left] - lg[ti]) <= np.abs(lg[right] - lg[ti]), left, right)
    ok = np.abs(lg[best] - lg[ti]) <= caliper_sd * lg.std()
    yy = df[y].to_numpy()
    return float(np.mean(yy[ti[ok]] - yy[best[ok]])), ti[ok], best[ok]


def true_effects() -> pd.Series:
    """Each job seeker's true effect of training on the chance of employment within 12 months,
    indexed like records(). Only a synthetic case can have this column."""
    return pd.read_csv(DATA / "truth_seekers.csv")["true_effect"]


def hajek(y, t, w) -> float:
    """The course's weighted difference in means (Lab 2.3): each arm's weighted mean over its own weights."""
    y, t, w = np.asarray(y, float), np.asarray(t), np.asarray(w, float)
    return float(np.average(y[t == 1], weights=w[t == 1]) - np.average(y[t == 0], weights=w[t == 0]))


def aipw(y, t, ps, mu1, mu0):
    """The course's augmented inverse probability weighted estimate of the average effect (Lab 2.4),
    with its standard error from the influence function."""
    y, t, ps = np.asarray(y, float), np.asarray(t), np.asarray(ps, float)
    psi = mu1 - mu0 + t * (y - mu1) / ps - (1 - t) * (y - mu0) / (1 - ps)
    return float(psi.mean()), float(psi.std(ddof=1) / np.sqrt(len(psi)))
