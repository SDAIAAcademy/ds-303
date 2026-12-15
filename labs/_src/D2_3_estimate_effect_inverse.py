# %% [markdown]
# # Lab 2.3 · Weights and trimming
#
# Day 2 · Session 3 (Weighting) · 25 min.
#
# Matching answered for the trained. The director's next question is the average effect over the whole intake: what if every registered seeker had been trained, against none? Inverse probability weights rebuild the whole intake from each group. You check balance and the effective sample size, set the estimate against the truth, then trim the extreme scores and report whom trimming removes from the answer.
#
# **AI policy.** AI-tutor: an assistant may explain a function or an error; it does not write the analysis.
#
# **Reference state.** `data/records.csv`, loaded fresh; the propensity model of Lab 2.1 refitted with `U.propensity`. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Inverse probability weights for the average effect (6')
# - [ ] 2 · Weighted balance and effective sample size (5')
# - [ ] 3 · The weighted estimate against the truth (4')
# - [ ] 4 · Trim scores outside 0.05 to 0.95 and re-estimate (5')
# - [ ] 5 · Who trimming drops, by sex and region (5')
# - [ ] ✱ Stretch · Weights for the effect on the trained, and its estimate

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
import employment as U
U.style()
print("mode:", U.MODE)

rec = U.records()
rec["ps"] = U.propensity(rec)
truth = U.truth()["training"]
t = rec["trained"].to_numpy()
y = rec["employed_12m"].to_numpy()
ps = rec["ps"].to_numpy()

# %% [markdown]
# ## 1 · The weights (6')
#
# A trained seeker with score 0.2 stands for five seekers like them; an untrained seeker with score 0.2 stands for 1 / 0.8 = 1.25. Weighted, each group looks like the whole intake.
#
# ✏️ **Exercise** · Return the weight of every seeker for the average effect: `1 / ps` for the trained, `1 / (1 - ps)` for the untrained.

# %%
def ate_weights(t, ps):
    # BEGIN SOLUTION
    return np.where(t == 1, 1 / ps, 1 / (1 - ps))
    # END SOLUTION


try:
    w = ate_weights(t, ps)
except NotImplementedError:
    w = np.array(U.reference("d2_3", "w"))
U.keep("d2_3", "w", np.round(w, 6))
print(pd.Series(w[t == 1]).describe().round(1).to_string())
U.check(w.min() >= 1 and len(w) == len(rec), "one weight of at least 1 per seeker")
print(f"the weighted trained add up to {w[t == 1].sum():,.0f} and the weighted untrained to {w[t == 0].sum():,.0f}, against an intake of {len(rec):,}")
print(f"largest weight: {w.max():,.0f} (one trained seeker stands for that many)")

# %% [markdown]
# ## 2 · Weighted balance and effective sample size (5')
#
# The effective sample size (Kish) says how many equally weighted seekers the weighted group is worth.

# %%
bal = pd.DataFrame({"before": U.smd(rec, U.COVARIATES), "weighted": U.smd(rec, U.COVARIATES, weights=w)})
print(bal.reindex(bal["before"].abs().sort_values(ascending=False).index).head(6).round(3).to_string())
ess_t, ess_c = U.ess(w[t == 1]), U.ess(w[t == 0])
print(f"\neffective sample size: trained {ess_t:,.0f} of {(t == 1).sum():,}; untrained {ess_c:,.0f} of {(t == 0).sum():,}")
U.check(bal["weighted"].abs().max() > 0.1, "the weights leave prior wage out of balance: the overlap problem of Lab 2.1")

# %% [markdown]
# ## 3 · The weighted estimate (4')
#
# ✏️ **Exercise** · The Hájek estimator: the weighted mean of the outcome among the trained minus the weighted mean among the untrained, each divided by its own sum of weights.

# %%
def hajek(y, t, w):
    # BEGIN SOLUTION
    return float(np.average(y[t == 1], weights=w[t == 1]) - np.average(y[t == 0], weights=w[t == 0]))
    # END SOLUTION


try:
    ate = hajek(y, t, w)
except NotImplementedError:
    ate = U.reference("d2_3", "ate")
    hajek = U.hajek          # the later cells use the course's version until yours is written
U.keep("d2_3", "ate", ate)
print(f"weighted ATE {U.pp(ate)} · truth ATE {U.pp(truth['ate'])}")
U.check(abs(ate - truth["ate"]) > 0.03, "the untrimmed estimate misses the truth by more than 3 points")

# %% [markdown]
# ## 4 · Trimming (5')
#
# Drop seekers with a score outside 0.05 to 0.95 and estimate again on the rest, with weights from the same scores.

# %%
keep_ = (ps >= 0.05) & (ps <= 0.95)
ate_trim = hajek(y[keep_], t[keep_], w[keep_])
wt = w[keep_]
print(f"trimmed: kept {keep_.sum():,} of {len(rec):,} seekers ({keep_.mean():.1%})")
print(f"largest weight after trimming: {wt.max():.0f}; effective size of the trained {U.ess(wt[t[keep_] == 1]):,.0f}")
bal_trim = U.smd(rec[keep_], U.COVARIATES, weights=wt)
true_kept = U.true_effects()[keep_].mean()
print(f"largest |SMD| after trimming: {bal_trim.abs().max():.3f}")
print(f"weighted effect on the kept seekers {U.pp(ate_trim)}; their true average effect {U.pp(true_kept)} (all seekers: estimate {U.pp(ate)}, truth {U.pp(truth['ate'])})")
U.check(bal_trim.abs().max() < 0.1, "balanced after trimming")
U.check(abs(ate_trim - true_kept) < 0.02, "within 2 points of the true effect for the kept seekers")

# %% [markdown]
# **Look at** what changed. The estimate moved, and so did the question: it is now the average effect over the seekers inside the band, not over the whole intake. `U.true_effects()` gives each synthetic seeker's true effect, so you can compute the truth for exactly the kept group; real data never can.

# %% [markdown]
# ## 5 · Who trimming drops (5')
#
# ✏️ **Exercise** · Return the share of each sex and of each region that trimming drops, as in Lab 2.1, and the share of women among the dropped and the kept.

# %%
def dropped(rec, keep_):
    # BEGIN SOLUTION
    d = rec.assign(dropped=~keep_)
    by_sex = d.groupby("sex")["dropped"].mean()
    by_region = d.groupby("region")["dropped"].mean().sort_values(ascending=False)
    women = {"dropped": float((d.loc[d.dropped, "sex"] == "F").mean()), "kept": float((d.loc[~d.dropped, "sex"] == "F").mean())}
    return by_sex, by_region, women
    # END SOLUTION


try:
    by_sex, by_region, women = dropped(rec, keep_)
except NotImplementedError:
    by_sex, by_region, women = U.reference("d2_3", "dropped")
U.keep("d2_3", "dropped", [by_sex, by_region, women])
print((100 * by_sex).round(1).to_string())
print((100 * by_region).round(1).head(4).to_string())
print(f"women are {women['dropped']:.0%} of the dropped and {women['kept']:.0%} of the kept")
U.check(women["dropped"] < women["kept"], "trimming drops men more than women")

# %% [markdown]
# ## ✱ Stretch · Weights for the effect on the trained
#
# For the ATT the trained keep weight 1 and each untrained seeker gets `ps / (1 - ps)`: the untrained are reweighted to look like the trained.

# %%
def stretch():
    # BEGIN SOLUTION
    wa = np.where(t == 1, 1.0, ps / (1 - ps))
    att = hajek(y, t, wa)
    print(f"weighted ATT {U.pp(att)} · truth ATT {U.pp(truth['att'])} · effective size of the untrained {U.ess(wa[t == 0]):,.0f}")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why did the effective sample size of the trained fall so far below their count?
#    <details><summary>Answer</summary>A few trained seekers with very low scores (high prior wages) carry huge weights, up to about 2,000; the estimate leans on them, balance fails and the estimate misses by about 5 points.</details>
# 2. After trimming, can you still report the result as "the effect for the public employment agency's intake"?
#    <details><summary>Answer</summary>No. It is the effect for the seekers inside the band, who are poorer and longer unemployed than the intake, and more often women.</details>
# 3. What does trimming buy you in exchange?
#    <details><summary>Answer</summary>Smaller weights and a more stable estimate, for a population the data actually cover.</details>
#
# ## Carry forward
#
# Lab 2.4 combines these weights with an outcome model.
