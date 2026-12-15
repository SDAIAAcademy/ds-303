# %% [markdown]
# # Lab 2.4 · Augmented weighting and a ranking
#
# Day 2 · Session 4 (Combining outcome and treatment models) · 25 min.
#
# Two models can each answer the average-effect question: an outcome model (predict each seeker's employment with and without training) and the propensity model (weight). Augmented inverse probability weighting (AIPW) uses both and stays right when either one is right. You compute it with its standard error, break each model in turn to see that property, and rank every estimate of the week against the truth.
#
# **AI policy.** AI-tutor: an assistant may explain a function or an error; it does not write the analysis.
#
# **Reference state.** `data/records.csv`, loaded fresh; the propensity model with `U.propensity` and the matching of Lab 2.2 with `U.match_att`. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Outcome models for each arm (6')
# - [ ] 2 · The augmented estimate with its standard error (7')
# - [ ] 3 · Rank five estimates against the truth (5')
# - [ ] 4 · Break one model on purpose and re-run (4')
# - [ ] 5 · Two sentences for the director (3')
# - [ ] ✱ Stretch · A bootstrap interval for the augmented estimate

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

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import employment as U
print("mode:", U.MODE)

rec = U.records()
truth = U.truth()["training"]
t = rec["trained"].to_numpy()
y = rec["employed_12m"].to_numpy()
ps = U.propensity(rec)
RHS = U.PS_FORMULA.split("~", 1)[1]          # the same covariate terms as the propensity model
print("outcome model terms:", RHS.strip())

# %% [markdown]
# ## 1 · Outcome models for each arm (6')
#
# Fit a logistic regression of `employed_12m` on the covariates among the trained, and another among the untrained. Predict, for every seeker, the chance of employment if trained (`mu1`) and if not (`mu0`).
#
# ✏️ **Exercise** · Return `mu1` and `mu0` as arrays over all 60,000 seekers.

# %%
def outcome_models(rec, rhs=RHS):
    # BEGIN SOLUTION
    f1 = smf.logit("employed_12m ~" + rhs, rec[rec.trained == 1]).fit(disp=0)
    f0 = smf.logit("employed_12m ~" + rhs, rec[rec.trained == 0]).fit(disp=0)
    return np.asarray(f1.predict(rec)), np.asarray(f0.predict(rec))
    # END SOLUTION


try:
    mu1, mu0 = outcome_models(rec)
except NotImplementedError:
    mu1, mu0 = (np.array(v) for v in U.reference("d2_4", "mu"))
U.keep("d2_4", "mu", [np.round(mu1, 6), np.round(mu0, 6)])
gcomp = float(np.mean(mu1 - mu0))
print(f"outcome-model (g-computation) ATE {U.pp(gcomp)}")
U.check(len(mu1) == len(rec) and np.all((mu1 > 0) & (mu1 < 1)), "two predictions per seeker")

# %% [markdown]
# ## 2 · The augmented estimate (7')
#
# For each seeker, the outcome model's prediction plus a weighted correction from that seeker's own residual:
#
# `psi = mu1 - mu0 + t (y - mu1) / ps - (1 - t) (y - mu0) / (1 - ps)`
#
# The estimate is the mean of `psi`; its standard error is the standard deviation of `psi` over the square root of n.
#
# ✏️ **Exercise** · Return the AIPW estimate and its standard error.

# %%
def aipw(y, t, ps, mu1, mu0):
    # BEGIN SOLUTION
    psi = mu1 - mu0 + t * (y - mu1) / ps - (1 - t) * (y - mu0) / (1 - ps)
    return float(psi.mean()), float(psi.std(ddof=1) / np.sqrt(len(psi)))
    # END SOLUTION


try:
    est, se = aipw(y, t, ps, mu1, mu0)
except NotImplementedError:
    est, se = U.reference("d2_4", "aipw")
    aipw = U.aipw            # the later cells use the course's version until yours is written
U.keep("d2_4", "aipw", [est, se])
print(f"AIPW ATE {U.pp(est)} (95% interval {U.pp(est - 1.96 * se)} to {U.pp(est + 1.96 * se)}) · truth {U.pp(truth['ate'])}")
U.check(abs(est - truth["ate"]) < 0.02, "AIPW within 2 points of the true ATE")

# %% [markdown]
# ## 3 · Five estimates against the truth (5')
#
# Each estimate is set against the truth of its own estimand: matching estimates the effect on the trained.

# %%
w = np.where(t == 1, 1 / ps, 1 / (1 - ps))
ipw = float(np.average(y[t == 1], weights=w[t == 1]) - np.average(y[t == 0], weights=w[t == 0]))
match = U.match_att(rec, ps)[0]
naive = float(y[t == 1].mean() - y[t == 0].mean())
rows = [("naive difference", "ATE", naive), ("outcome model", "ATE", gcomp), ("matching", "ATT", match),
        ("inverse probability weights", "ATE", ipw), ("augmented weighting", "ATE", est)]
rank = pd.DataFrame(rows, columns=["estimator", "target", "estimate"])
rank["truth"] = rank["target"].map({"ATE": truth["ate"], "ATT": truth["att"]})
rank["error"] = (rank["estimate"] - rank["truth"]).abs()
rank = rank.sort_values("error").reset_index(drop=True)
out = rank.copy()
for c in ["estimate", "truth", "error"]:
    out[c] = out[c].map(U.pp)
print(out.to_string())
out.to_csv(U.artifacts("d2_4") / "ranking.csv", index=False)
U.check(rank.loc[rank.estimator == "naive difference", "error"].item() == rank["error"].max(), "the naive difference ranks last")

# %% [markdown]
# ## 4 · Break one model (4')
#
# Double robustness, tried out: give AIPW a propensity model with only sex and region (wrong), then an outcome model with only sex and region (wrong). Watch IPW and the outcome model fail with their own broken model, and AIPW survive one broken model at a time.

# %%
WEAK = " C(sex) + C(region)"
ps_bad = U.propensity(rec, "trained ~" + WEAK)
try:
    mu1_bad, mu0_bad = outcome_models(rec, WEAK)
except NotImplementedError:
    mu1_bad, mu0_bad = (np.array(v) for v in U.reference("d2_4", "mu_bad"))
U.keep("d2_4", "mu_bad", [np.round(mu1_bad, 6), np.round(mu0_bad, 6)])
w_bad = np.where(t == 1, 1 / ps_bad, 1 / (1 - ps_bad))
broken = pd.DataFrame([
    ("IPW, weak propensity model", np.average(y[t == 1], weights=w_bad[t == 1]) - np.average(y[t == 0], weights=w_bad[t == 0])),
    ("AIPW, weak propensity model", aipw(y, t, ps_bad, mu1, mu0)[0]),
    ("outcome model, weak", np.mean(mu1_bad - mu0_bad)),
    ("AIPW, weak outcome model", aipw(y, t, ps, mu1_bad, mu0_bad)[0]),
], columns=["estimate", "value"])
broken["error"] = (broken["value"] - truth["ate"]).abs()
print(broken.assign(value=broken["value"].map(U.pp), error=broken["error"].map(U.pp)).to_string(index=False))
U.check(broken.loc[1, "error"] < broken.loc[0, "error"], "with a weak propensity model, AIPW beats IPW")
U.check(broken.loc[3, "error"] < broken.loc[2, "error"], "with a weak outcome model, AIPW beats the outcome model")

# %% [markdown]
# **Look at** the last row. With a weak outcome model AIPW leans on the weights, and Lab 2.3 showed how extreme they are: it beats the weak outcome model and still misses by several points. Double robustness does not repair poor overlap.

# %% [markdown]
# ## 5 · Two sentences for the director (3')
#
# ✏️ **Exercise** · Write what the training did and how sure you are, in two sentences a director can repeat. Name the estimand and one assumption.

# %%
def for_director():
    # BEGIN SOLUTION
    return (f"Across the 2024 and 2025 intakes, taking the training track raised the chance of finding a job within 12 months "
            f"by about {100 * est:.0f} percentage points (95% interval {100 * (est - 1.96 * se):.0f} to {100 * (est + 1.96 * se):.0f}). "
            "This holds if age, sex, education, months unemployed, prior wage and region capture why seekers took the training; "
            "Day 4 asks how strong anything else would have to be to change the answer.")
    # END SOLUTION


try:
    text = for_director()
except NotImplementedError:
    text = U.reference("d2_4", "text")
U.keep("d2_4", "text", text)
print(text)
U.check(len(text) > 120, "two sentences written")

# %% [markdown]
# ## ✱ Stretch · Bootstrap interval
#
# Resample seekers, refit both models each time and recompute AIPW. Compare the interval with the one from the standard error.

# %%
def stretch():
    # BEGIN SOLUTION
    def one(d):
        d = d.reset_index(drop=True)
        p = U.propensity(d)
        m1, m0 = outcome_models(d)
        return aipw(d["employed_12m"].to_numpy(), d["trained"].to_numpy(), p, m1, m0)[0]
    lo, hi = U.bootstrap(one, rec, reps=U.pick(100, 10))
    print(f"bootstrap 95% interval {U.pp(lo)} to {U.pp(hi)}")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why does AIPW survive a wrong propensity model?
#    <details><summary>Answer</summary>When the outcome model is right, the residuals average to zero in each arm, so badly weighted residuals still add nothing on average.</details>
# 2. Is AIPW safe when both models are wrong?
#    <details><summary>Answer</summary>No. Double robustness needs one of the two right. And no model fixes a confounder that is not in the data.</details>
# 3. AIPW and the outcome model are close here. Why bother with AIPW?
#    <details><summary>Answer</summary>Because you never know which model is right. AIPW also gives a simple standard error and is the starting point of double machine learning, which fits both models with flexible learners on separate folds (cross-fitting).</details>
#
# ## Carry forward
#
# Day 4's Lab 4.3 asks how strong a hidden confounder would have to be to erase an estimate like this one.
