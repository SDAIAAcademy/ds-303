# %% [markdown]
# # Lab 3.3 · Two-way fixed effects against a staggered estimator
#
# Day 3 · Session 3 (Staggered adoption) · 25 min.
#
# The usual first regression for a rollout is two-way fixed effects: placement on a subsidy indicator with region and year effects. With adoption in four years and an effect that grows, it compares new adopters with regions that adopted earlier, whose effect is still growing. You estimate it, estimate the rollout with the group-time estimator of Lab 3.2, set both against the truth, and find the comparisons that pull two-way fixed effects down.
#
# **AI policy.** AI-tutor: an assistant may explain a function or an error; it does not write the analysis.
#
# **Reference state.** `data/panel.csv`, loaded fresh; `U.att_gt` with one year of anticipation, as Lab 3.2 found. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Two-way fixed effects with clustered errors (5')
# - [ ] 2 · The staggered estimator, overall and by cohort (6')
# - [ ] 3 · Both against the truth (4')
# - [ ] 4 · Find the forbidden comparisons (6')
# - [ ] 5 · Explain the gap in three sentences (4')
# - [ ] ✱ Stretch · Not-yet-treated regions as the comparison in place of the never-treated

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
from linearmodels.panel import PanelOLS
import employment as U
print("mode:", U.MODE)

pan = U.panel()
truth = U.truth()["subsidy"]
pan["subsidy"] = ((pan["adopt_year"] > 0) & (pan["year"] >= pan["adopt_year"])).astype(int)
print(pan.pivot(index="region", columns="year", values="subsidy").to_string())

# %% [markdown]
# ## 1 · Two-way fixed effects (5')
#
# ✏️ **Exercise** · Fit `placement_rate ~ subsidy + EntityEffects + TimeEffects` with `linearmodels.PanelOLS`, errors clustered by region. Return the coefficient and its standard error.

# %%
def twfe(pan):
    # BEGIN SOLUTION
    p = pan.set_index(["region", "year"])
    fit = PanelOLS.from_formula("placement_rate ~ subsidy + EntityEffects + TimeEffects", p).fit(cov_type="clustered", cluster_entity=True)
    return float(fit.params["subsidy"]), float(fit.std_errors["subsidy"])
    # END SOLUTION


try:
    b_twfe, se_twfe = twfe(pan)
except NotImplementedError:
    b_twfe, se_twfe = U.reference("d3_3", "twfe")
U.keep("d3_3", "twfe", [b_twfe, se_twfe])
print(f"two-way fixed effects: {b_twfe:.2f} points (clustered standard error {se_twfe:.2f}, 13 clusters)")

# %% [markdown]
# ## 2 · The staggered estimator (6')
#
# Group-time effects against the never-treated regions, with one year of anticipation, averaged over every cohort's years after adoption (weighted by cohort size), and by cohort.
#
# The interval resamples whole regions **within each adoption cohort**. A plain draw of 13 regions from 13 leaves out all three never-treated regions about once in 30 draws (10/13 to the power 13), and then the estimator has no control at all. Drawing within cohorts keeps two, three, three, two and three regions in every sample, as the design had. The price: a bootstrap within groups of two or three regions understates the spread, so read the interval as too narrow.

# %%
gt = U.att_gt(pan, control="never", anticipation=1)
cs = U.aggregate(gt)
by_c = U.aggregate(gt, "cohort")
lo, hi = U.bootstrap(lambda d: U.aggregate(U.att_gt(d, control="never", anticipation=1)), pan,
                     cluster="region", strata="adopt_year", reps=U.pick(200, 40))
print(f"staggered estimator: {cs:.2f} points (95% interval from resampling regions within cohorts {lo:.2f} to {hi:.2f})")
print(by_c.round(2).to_string())

# %% [markdown]
# ## 3 · Against the truth (4')

# %%
table = pd.DataFrame({"estimate": [b_twfe, cs], "truth": truth["att_overall"]},
                     index=["two-way fixed effects", "staggered (group-time)"])
table["error"] = table["estimate"] - table["truth"]
print(table.round(2).to_string())
U.check(abs(cs - truth["att_overall"]) < abs(b_twfe - truth["att_overall"]), "the staggered estimator is closer to the truth")
U.check(b_twfe < truth["att_overall"] - 0.5, "two-way fixed effects understates the effect by more than half a point")

# %% [markdown]
# ## 4 · The forbidden comparisons (6')
#
# Two-way fixed effects is a weighted average of every two-by-two comparison in the panel (Goodman-Bacon 2021). Some use the never-treated as controls. Others use regions that adopted **earlier** as controls for later adopters: their outcome is still rising because their effect grows, so the later adopters look worse than they are.
#
# ✏️ **Exercise** · Write `two_by_two(treat, control, pre, post)`: the difference-in-differences of cohort `treat` against cohort `control` (0 = never) between the years in `pre` and the years in `post`.

# %%
def two_by_two(treat, control, pre, post):
    # BEGIN SOLUTION
    m = pan.groupby(["adopt_year", "year"])["placement_rate"].mean()
    def change(c):
        return m[c].loc[post].mean() - m[c].loc[pre].mean()
    return float(change(treat) - change(control))
    # END SOLUTION


try:
    clean = two_by_two(2023, 0, [2021], [2023, 2024, 2025, 2026])
    forbidden = two_by_two(2023, 2021, [2021, 2022], [2023, 2024, 2025, 2026])
except NotImplementedError:
    clean, forbidden = U.reference("d3_3", "pairs")
U.keep("d3_3", "pairs", [clean, forbidden])
print(f"2023 cohort against the never-treated:          {clean:.2f} points")
print(f"2023 cohort against the 2021 cohort (adopted):  {forbidden:.2f} points")
print(f"truth for the 2023 cohort:                      {truth['att_by_cohort']['2023']:.2f} points")
U.check(forbidden < clean - 2, "the already-treated comparison pulls the estimate down by more than 2 points")

# %% [markdown]
# **Look at** the forbidden comparison. Over the years compared, the 2021 cohort's own effect kept growing by about a point a year. Subtracting that growth from the 2023 cohort's effect leaves little or nothing.

# %% [markdown]
# ## 5 · The gap in three sentences (4')
#
# ✏️ **Exercise** · Explain to the director why the two estimates differ and which one to report. Mention the growing effect, the comparisons, and one assumption both share.

# %%
def explain():
    # BEGIN SOLUTION
    return (f"The usual regression gives {b_twfe:.1f} points because part of it compares regions that adopted later with regions that had adopted earlier, whose placement was still rising as their effect grew. "
            f"The group-time estimator compares each cohort only with regions that never had the subsidy and gives {cs:.1f} points, close to the {truth['att_overall']:.1f} the synthetic data hold. "
            "Both still assume that, without the subsidy, adopting regions would have moved in parallel with the never-treated ones.")
    # END SOLUTION


try:
    text = explain()
except NotImplementedError:
    text = U.reference("d3_3", "text")
U.keep("d3_3", "text", text)
print(text)

# %% [markdown]
# ## ✱ Stretch · Not-yet-treated controls
#
# Use regions not yet treated (including later cohorts before they adopt) as the comparison. More controls in early years; the same anticipation rule.

# %%
def stretch():
    # BEGIN SOLUTION
    ny = U.aggregate(U.att_gt(pan, control="notyet", anticipation=1))
    print(f"not-yet-treated comparison: {ny:.2f} points (never-treated: {cs:.2f}; truth {truth['att_overall']:.2f})")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Would two-way fixed effects be fine if the effect were the same size every year and in every cohort?
#    <details><summary>Answer</summary>Yes: then the already-treated controls are on a flat path after adoption and the forbidden comparisons are unbiased. The trouble comes from effects that change over time or differ by cohort.</details>
# 2. Which regions does the staggered estimator never use as controls?
#    <details><summary>Answer</summary>Regions already treated. With the never-treated option, only R11, R12 and R13 serve as controls.</details>
# 3. The interval of the staggered estimator comes from resampling regions within cohorts. Why within cohorts, and what should a report say about it?
#    <details><summary>Answer</summary>A plain resample can draw no never-treated region, and then there is no control; within cohorts every draw keeps the design. The interval still rests on 13 regions and three never-treated ones, and with two or three regions per cohort it is too narrow: a design with few clusters needs methods made for them, and a plain statement of the limit.</details>
#
# ## Carry forward
#
# Lab 3.4 turns to the one region that adopted the graduate apprenticeship alone.
