# %% [markdown]
# # Lab 1.4 · Naive, adjusted and the truth
#
# Day 1 · Session 4 (Why naive comparisons fail) · 25 min.
#
# You first build a tiny world where you know the effect because you wrote it: a confounder drives both who joins a programme and how they do. You compare the naive estimate, the adjusted one and one that adjusts for a collider with the truth. Then you make the same three comparisons on the 60,000 job seekers of the case organisation, a public employment agency, whose true effect the generator also knows.
#
# **AI policy.** AI-tutor: an assistant may explain an error message or a function; it does not write the simulation.
#
# **Reference state.** Your own simulation, then `data/records.csv` and `data/truth.json`. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Simulate a confounded programme with a known effect (6')
# - [ ] 2 · Naive and adjusted estimates against the truth (5')
# - [ ] 3 · Add a collider and adjust for it (5')
# - [ ] 4 · The same comparisons on the agency's records (6')
# - [ ] 5 · One table of biases (3')
# - [ ] ✱ Stretch · Repeat the simulation 200 times and plot the spread of each estimate

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-303.git"
    if not Path("/content/ds-303").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-303"], check=True)
    os.chdir("/content/ds-303/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("employment.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import employment as U
U.style()
print("mode:", U.MODE)

# %% [markdown]
# ## 1 · A world you wrote (6')
#
# One confounder `x` (say, months unemployed, standardised). It raises the chance of joining (`t`) and lowers the outcome (`y`). The true effect of `t` on `y` is `EFFECT`.
#
# ✏️ **Exercise** · Write `simulate(n, seed)` returning a DataFrame with `x`, `t` and `y`:
# - `x` standard normal;
# - `t` is 1 with probability `1 / (1 + exp(-1.5 x))`;
# - `y = 2 + EFFECT * t - 2 x + noise`, noise standard normal.

# %%
EFFECT = 1.0


def simulate(n=5_000, seed=0):
    # BEGIN SOLUTION
    g = np.random.default_rng(seed)
    x = g.normal(size=n)
    t = (g.random(n) < 1 / (1 + np.exp(-1.5 * x))).astype(int)
    y = 2 + EFFECT * t - 2 * x + g.normal(size=n)
    return pd.DataFrame({"x": x, "t": t, "y": y})
    # END SOLUTION


# %%
# Check, with a safety net
try:
    sim = simulate()
except NotImplementedError:
    sim = U.reference("d1_4", "sim")
U.keep("d1_4", "sim", sim)
print(sim.describe().round(2).to_string())
U.check(len(sim) == 5_000 and set(sim["t"].unique()) == {0, 1}, "5,000 rows with a binary t")
U.check(sim.loc[sim.t == 1, "x"].mean() > sim.loc[sim.t == 0, "x"].mean() + 0.5, "joiners have a much higher x: x confounds")

# %% [markdown]
# ## 2 · Naive and adjusted (5')
#
# The naive estimate compares group means. The adjusted one is the coefficient of `t` in a regression that also holds `x`.

# %%
naive = sim.loc[sim.t == 1, "y"].mean() - sim.loc[sim.t == 0, "y"].mean()
adjusted = smf.ols("y ~ t + x", sim).fit().params["t"]
print(f"truth {EFFECT:.2f} · naive {naive:.2f} · adjusted {adjusted:.2f}")
U.check(naive < 0, "the naive estimate has the wrong sign")
U.check(abs(adjusted - EFFECT) < 0.15, "adjusting for the confounder recovers the effect")

# %% [markdown]
# ## 3 · A collider (5')
#
# Add `c`, caused by both `t` and `y` (say, "answered the follow-up survey" as a continuous score): `c = t + y + noise`. It comes after both.
#
# ✏️ **Exercise** · Add `c` and estimate the effect adjusting for `x` and `c`.

# %%
def collider_estimate(sim, seed=1):
    # BEGIN SOLUTION
    g = np.random.default_rng(seed)
    s = sim.assign(c=sim["t"] + sim["y"] + g.normal(size=len(sim)))
    return smf.ols("y ~ t + x + c", s).fit().params["t"]
    # END SOLUTION


try:
    with_c = collider_estimate(sim)
except NotImplementedError:
    with_c = U.reference("d1_4", "with_c")
U.keep("d1_4", "with_c", with_c)
print(f"truth {EFFECT:.2f} · adjusted for x and the collider {with_c:.2f}")
U.check(with_c < EFFECT - 0.5, "adjusting for the collider biases the estimate, though x is adjusted too")

# %% [markdown]
# ## 4 · The same comparisons on the agency's records (6')
#
# The truth here is the average effect of training on the chance of employment within 12 months. A linear probability model with the six covariates of Lab 1.3's set B is a rough adjusted estimate; Day 2 does better.
#
# ✏️ **Exercise** · Compute four estimates: naive; adjusted for set B; adjusted for set B plus `interviews_6m`; adjusted for set B on survey responders only.

# %%
rec = U.records()
truth = U.truth()["training"]
B = "C(region) + C(sex) + C(education) + age + months_unemployed + prior_wage_k + I(prior_wage_k == 0)"


def four_estimates(rec):
    # BEGIN SOLUTION
    naive = rec.loc[rec.trained == 1, "employed_12m"].mean() - rec.loc[rec.trained == 0, "employed_12m"].mean()
    adj = smf.ols(f"employed_12m ~ trained + {B}", rec).fit().params["trained"]
    med = smf.ols(f"employed_12m ~ trained + {B} + interviews_6m", rec).fit().params["trained"]
    resp = smf.ols(f"employed_12m ~ trained + {B}", rec[rec.survey_responded == 1]).fit().params["trained"]
    return {"naive": naive, "adjusted for set B": adj, "set B + interviews (bad control)": med,
            "set B, responders only (collider)": resp}
    # END SOLUTION


try:
    est = four_estimates(rec)
except NotImplementedError:
    est = U.reference("d1_4", "est")
U.keep("d1_4", "est", est)
for k, v in est.items():
    print(f"{k:38s} {U.pp(v):>12s}")
print(f"{'truth (ATE)':38s} {U.pp(truth['ate']):>12s}")
U.check(est["naive"] < 0 < truth["ate"], "the naive comparison has the wrong sign")
U.check(abs(est["adjusted for set B"] - truth["ate"]) < 0.02, "set B lands within 2 points of the truth")
U.check(est["set B + interviews (bad control)"] < est["adjusted for set B"] - 0.02, "the bad control removes part of the effect")
U.check(est["set B, responders only (collider)"] < est["adjusted for set B"] - 0.02, "the collider pulls the estimate down")

# %% [markdown]
# ## 5 · One table of biases (3')

# %%
table = pd.DataFrame({"estimate": est}).assign(bias=lambda d: d["estimate"] - truth["ate"])
table["estimate"] = table["estimate"].map(U.pp)
table["bias"] = table["bias"].map(U.pp)
print(table.to_string())
table.to_csv(U.artifacts("d1_4") / "bias_table.csv")

# %% [markdown]
# **Look at** the naive row. The training track goes to the hardest cases: longer unemployment, lower prior wages. Without adjustment the programme looks harmful.

# %% [markdown]
# ## ✱ Stretch · 200 worlds
#
# Run your simulation 200 times with different seeds and plot the three estimates. Which one is centred on the truth, and which ones are precise but wrong?

# %%
def stretch():
    # BEGIN SOLUTION
    reps = U.pick(200, 30)
    rows = []
    for s in range(reps):
        d = simulate(2_000, seed=100 + s)
        rows.append({"naive": d.loc[d.t == 1, "y"].mean() - d.loc[d.t == 0, "y"].mean(),
                     "adjusted": smf.ols("y ~ t + x", d).fit().params["t"],
                     "with collider": collider_estimate(d, seed=500 + s)})
    r = pd.DataFrame(rows)
    fig, ax = plt.subplots()
    ax.boxplot([r[c] for c in r.columns], tick_labels=list(r.columns))
    ax.axhline(EFFECT, color="#e8684a", linestyle="--", label="truth")
    ax.legend()
    U.show(fig, "d1_4", "spread")
    print(r.agg(["mean", "std"]).round(2).to_string())
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. In a randomised trial, would the naive estimate of task 2 be biased?
#    <details><summary>Answer</summary>No. Randomisation makes `t` independent of `x` (and of everything else), so the groups differ only by chance and by `t`.</details>
# 2. The adjusted estimate on the records is close to the truth here. What would make it miss in real data?
#    <details><summary>Answer</summary>A confounder outside the six covariates (motivation, say), a wrong functional form, or poor overlap. Day 2 checks overlap; Day 4 asks how strong a hidden confounder would have to be.</details>
# 3. Why does analysing responders only pull the estimate down?
#    <details><summary>Answer</summary>Among responders, untrained seekers answered mostly because they found work, so the untrained group looks better employed than untrained seekers in general.</details>
#
# ## Carry forward
#
# Day 2 estimates the same effect with propensity scores. The truth to beat: the ATE and ATT in `data/truth.json`.
