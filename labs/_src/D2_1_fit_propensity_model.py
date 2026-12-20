# %% [markdown]
# # Lab 2.1 · Propensity and overlap
#
# Day 2 · Session 1 (Propensity scores) · 25 min.
#
# The propensity score is each job seeker's chance of taking the training track given the covariates of Day 1's adjustment set. You fit it with a logistic regression, plot how the scores of trained and untrained seekers overlap, and find the seekers for whom no comparison exists. Then you count them by sex and region: they are the people whom any estimate on these data cannot speak for.
#
# **AI policy.** AI-tutor: an assistant may explain a function or an error; it does not write the analysis.
#
# **Reference state.** `data/records.csv`, loaded fresh, and the adjustment set of Lab 1.3 (set B), restated below. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Choose the covariates from the Day 1 graph (3')
# - [ ] 2 · Fit the logistic propensity model (6')
# - [ ] 3 · Plot overlap by group (5')
# - [ ] 4 · Find who lacks overlap (6')
# - [ ] 5 · Count them by sex and region (5')
# - [ ] ✱ Stretch · Add distance to a centre to the model and see what happens to overlap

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

rec = U.records()
print(f"{len(rec):,} seekers, {rec.trained.sum():,} trained ({rec.trained.mean():.1%})")

# %% [markdown]
# ## 1 · The covariates (3')
#
# Day 1 found two minimal adjustment sets. Set B uses `region`, which the file has; the other uses regional unemployment. The propensity model takes set B, nothing caused by training, and no instrument.
#
# ✏️ **Exercise** · List the six columns of set B as they are named in `records.csv`.

# %%
def covariates():
    # BEGIN SOLUTION
    return ["age", "sex", "education", "months_unemployed", "prior_wage_k", "region"]
    # END SOLUTION


try:
    COVS = covariates()
except NotImplementedError:
    COVS = U.reference("d2_1", "covs")
U.keep("d2_1", "covs", COVS)
U.check(sorted(COVS) == sorted(U.COVARIATES), "the six covariates of set B")
U.check(not {"interviews_6m", "survey_responded", "need_score", "offered", "distance_km"} & set(COVS),
        "no mediator, collider or instrument")

# %% [markdown]
# ## 2 · The propensity model (6')
#
# A logistic regression of `trained` on the covariates. Age and months unemployed enter with a square term. Prior wage enters as it is, and a seeker with no prior wage gets an indicator: the score must be flexible enough to balance them, not to predict well.
#
# ✏️ **Exercise** · Fit the model with the formula `U.PS_FORMULA` and return the fitted scores for every seeker.

# %%
print(U.PS_FORMULA)


def fit_ps(rec):
    # BEGIN SOLUTION
    fit = smf.logit(U.PS_FORMULA, rec).fit(disp=0)
    print(fit.params[["months_unemployed", "prior_wage_k"]].round(3).to_string())
    return np.asarray(fit.predict(rec))
    # END SOLUTION


# %%
try:
    ps = fit_ps(rec)
except NotImplementedError:
    ps = U.propensity(rec)
    print("↪ using the course's propensity model: finish the exercise to fit your own")
rec["ps"] = ps
print(rec.groupby("trained")["ps"].describe().round(3).to_string())
U.check(np.all((ps > 0) & (ps < 1)) and len(ps) == len(rec), "one score in (0, 1) per seeker")
U.check(rec.loc[rec.trained == 1, "ps"].mean() > 3 * rec.loc[rec.trained == 0, "ps"].mean(), "trained seekers have much higher scores")

# %% [markdown]
# ## 3 · Overlap (5')
#
# Plot the scores of the two groups on one axis. Overlap means that for every kind of trained seeker there are untrained seekers with a similar score, and the other way round.

# %%
fig, axes = plt.subplots(1, 2, figsize=(11, 4))
bins = np.linspace(0, 1, 41)
for t, colour, label in [(0, "#5b6b7f", "untrained"), (1, "#1aa39a", "trained")]:
    axes[0].hist(rec.loc[rec.trained == t, "ps"], bins=bins, density=True, alpha=0.6, color=colour, label=label)
    lg = np.log(rec.loc[rec.trained == t, "ps"] / (1 - rec.loc[rec.trained == t, "ps"]))
    axes[1].hist(lg, bins=60, density=True, alpha=0.6, color=colour, label=label)
axes[0].set(title="Propensity score", xlabel="score")
axes[1].set(title="Logit of the score", xlabel="log odds")
axes[0].legend()
U.show(fig, "d2_1", "overlap")

# %% [markdown]
# **Look at** the left edge of the left panel: many untrained seekers have a score near 0, where almost no trained seeker sits.

# %% [markdown]
# ## 4 · Who lacks overlap (6')
#
# Crump and colleagues (2009) justify keeping only seekers whose score lies inside a band such as 0.1 to 0.9; here use 0.05 to 0.95. Outside it a seeker has almost no counterparts in the other group, and weights explode. Which edge matters depends on the estimand: for the effect on the trained (request R1), only trained seekers with no untrained counterparts are a problem; for the average effect over everyone, both edges are.
#
# ✏️ **Exercise** · Return a boolean array: `True` for seekers whose score is below `lo` or above `hi`.

# %%
def outside(ps, lo=0.05, hi=0.95):
    # BEGIN SOLUTION
    return (ps < lo) | (ps > hi)
    # END SOLUTION


try:
    out = outside(rec["ps"].to_numpy())
except NotImplementedError:
    out = np.array(U.reference("d2_1", "outside"), dtype=bool)
U.keep("d2_1", "outside", out)
rec["outside"] = out
low, high_ps = rec["ps"] < 0.05, rec["ps"] > 0.95
print(f"outside 0.05 to 0.95: {out.sum():,} seekers ({out.mean():.1%})")
print(f"  below 0.05: {low.sum():,} seekers, {rec.loc[low, 'trained'].sum():,} of them trained")
print(f"  above 0.95: {high_ps.sum():,} seekers, {rec.loc[high_ps, 'trained'].sum():,} of them trained")
print("\nwho they are, against everyone (means):")
print(rec.groupby("outside")[["prior_wage_k", "months_unemployed", "age"]].mean().round(1).to_string())
U.check(rec.loc[out, "prior_wage_k"].mean() > 2 * rec.loc[~out, "prior_wage_k"].mean(), "seekers without overlap earned much more before")
high = rec["prior_wage_k"] > 15
print(f"\nseekers with a prior wage above 15,000 riyals: {high.sum():,}, of whom trained: {rec.loc[high, 'trained'].sum()}")

# %% [markdown]
# ## 5 · By sex and region (5')
#
# The responsible-use rule of this course: report whom overlap leaves out.
#
# ✏️ **Exercise** · Return a table with, for each sex and for each region, the share of seekers outside the band.

# %%
def dropped_by(rec):
    # BEGIN SOLUTION
    by_sex = rec.groupby("sex")["outside"].mean().rename("share_outside")
    by_region = rec.groupby("region")["outside"].mean().rename("share_outside")
    return pd.concat([by_sex, by_region], keys=["sex", "region"])
    # END SOLUTION


try:
    shares = dropped_by(rec)
except NotImplementedError:
    shares = U.reference("d2_1", "shares")
U.keep("d2_1", "shares", shares)
print((100 * shares).round(1).astype(str).add(" %").to_string())
U.check(shares.loc["sex"].loc["M"] > shares.loc["sex"].loc["F"], "men are left out more often than women")

# %% [markdown]
# **Look at** the regions. Regions with higher unemployment (`region_unemployment`) tend to lose more seekers: fewer of their seekers train, so more scores fall below 0.05. An estimate that trims them describes the typical trainee of the case organisation, a public employment agency, not its whole intake.

# %% [markdown]
# ## ✱ Stretch · Add distance to a centre
#
# Distance affects training only (Lab 1.3: an instrument). Add it to the formula and compare the share outside the band.

# %%
def stretch():
    # BEGIN SOLUTION
    ps2 = U.propensity(rec, U.PS_FORMULA + " + distance_km")
    print(f"outside the band without distance: {outside(rec['ps'].to_numpy()).mean():.1%}; with distance: {outside(ps2).mean():.1%}")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why does the propensity model leave out `need_score`, the strongest predictor of training?
#    <details><summary>Answer</summary>It affects employment only through the offer and training. Adding it sharpens the scores towards 0 and 1, which shrinks overlap and adds variance without removing bias.</details>
# 2. Most seekers outside the band have a score below 0.05. What does that mean for an estimate of the average effect over everyone?
#    <details><summary>Answer</summary>The data have almost no trained seekers like them, so the effect for them is extrapolated by the model, not observed.</details>
# 3. Is a high area under the ROC curve a goal for a propensity model?
#    <details><summary>Answer</summary>No. The goal is balance on the covariates. A model that predicts training very well usually means poor overlap.</details>
#
# ## Carry forward
#
# Labs 2.2 to 2.4 refit the same model with `U.propensity(rec)`, so none depends on this lab.
