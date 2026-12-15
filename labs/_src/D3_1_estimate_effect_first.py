# %% [markdown]
# # Lab 3.1 · First adopters, two by two
#
# Day 3 · Session 1 (Difference-in-differences) · 25 min.
#
# Regions R01 and R02 adopted the wage subsidy first, in 2021. Regions R11, R12 and R13 never adopted it. You compare how placement changed in the two groups from before 2021 to after: by hand, then by regression with errors clustered by region. Then you set the estimate against the truth and look at the years before adoption, the only evidence the data give about parallel trends.
#
# **AI policy.** AI-tutor: an assistant may explain a function or an error; it does not write the analysis.
#
# **Reference state.** `data/panel.csv`, loaded fresh. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Pick the first adopters and the never-treated regions (4')
# - [ ] 2 · Plot both groups' placement by year (5')
# - [ ] 3 · The two-by-two difference by hand (5')
# - [ ] 4 · The same estimate by regression with clustered errors (6')
# - [ ] 5 · Set it against the truth and read the pre-trends (5')
# - [ ] ✱ Stretch · The same estimate for women and for men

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

pan = U.panel()
truth = U.truth()["subsidy"]
print(pan.groupby("adopt_year")["region"].unique().to_string())

# %% [markdown]
# ## 1 · The two groups (4')
#
# ✏️ **Exercise** · Return the panel rows of the first adopters (adoption year 2021) and of the never-treated regions (adoption year 0), with a column `treated` (1 for the first adopters) and a column `post` (1 from 2021 on).

# %%
def two_groups(pan):
    # BEGIN SOLUTION
    d = pan[pan["adopt_year"].isin([2021, 0])].copy()
    d["treated"] = (d["adopt_year"] == 2021).astype(int)
    d["post"] = (d["year"] >= 2021).astype(int)
    return d
    # END SOLUTION


try:
    d = two_groups(pan)
except NotImplementedError:
    d = U.reference("d3_1", "d")
U.keep("d3_1", "d", d)
print(d.groupby("treated")["region"].unique().to_string())
U.check(d["region"].nunique() == 5 and d["treated"].sum() == 18, "two first adopters and three never-treated regions, nine years each")

# %% [markdown]
# ## 2 · Placement by year (5')

# %%
means = d.groupby(["year", "treated"])["placement_rate"].mean().unstack()
fig, ax = plt.subplots()
ax.plot(means.index, means[1], marker="o", color="#1aa39a", label="first adopters (2021)")
ax.plot(means.index, means[0], marker="o", color="#5b6b7f", label="never treated")
ax.axvline(2020.5, color="#e8684a", linestyle="--")
ax.set(xlabel="year", ylabel="placement rate, %", title="Placement by year")
ax.legend()
U.show(fig, "d3_1", "two_groups")
print(means.round(2).to_string())

# %% [markdown]
# **Look at** the levels: the first adopters placed more seekers already before 2021 (by 0.6 to 1.3 points). A comparison of levels after 2021 would count that old gap as effect. Difference-in-differences compares changes.

# %% [markdown]
# ## 3 · Two by two, by hand (5')
#
# ✏️ **Exercise** · Change in the first adopters' mean from the pre-period (2018 to 2020) to the post-period (2021 to 2026), minus the same change in the never-treated.

# %%
def did_by_hand(d):
    # BEGIN SOLUTION
    m = d.groupby(["treated", "post"])["placement_rate"].mean()
    return float((m[1, 1] - m[1, 0]) - (m[0, 1] - m[0, 0]))
    # END SOLUTION


try:
    did = did_by_hand(d)
except NotImplementedError:
    did = U.reference("d3_1", "did")
U.keep("d3_1", "did", did)
print(f"difference-in-differences: {did:.2f} points")

# %% [markdown]
# ## 4 · By regression, with clustered errors (6')
#
# The coefficient of `treated:post` in `placement_rate ~ treated * post` is the same number. Region and year fixed effects give it again. Errors must be clustered by region: the years of one region are not independent. With five regions, five clusters is far too few for the usual cluster formula to be trusted; say so.
#
# ✏️ **Exercise** · Fit `placement_rate ~ treated:post + C(region) + C(year)` with errors clustered by region and return the coefficient and its standard error.

# %%
def did_regression(d):
    # BEGIN SOLUTION
    groups = d["region"].astype("category").cat.codes
    fit = smf.ols("placement_rate ~ treated:post + C(region) + C(year)", d).fit(cov_type="cluster", cov_kwds={"groups": groups})
    return float(fit.params["treated:post"]), float(fit.bse["treated:post"])
    # END SOLUTION


try:
    b, se = did_regression(d)
except NotImplementedError:
    b, se = U.reference("d3_1", "reg")
U.keep("d3_1", "reg", [b, se])
print(f"regression: {b:.2f} points (clustered standard error {se:.2f}, from 5 clusters)")
U.check(abs(b - did) < 1e-6, "the regression reproduces the hand computation")

# %% [markdown]
# ## 5 · Against the truth, and the pre-trends (5')
#
# The truth for the first adopters is their average effect over 2021 to 2026. Then the years before adoption: if the gap between the groups drifts before 2021, the trends were not parallel then, and nothing guarantees they would have been after.

# %%
print(f"estimate {did:.2f} · truth for the first adopters {truth['first_adopters_2021_att']:.2f} points")
U.check(abs(did - truth["first_adopters_2021_att"]) < 0.5, "within half a point of the truth")
gap = (means[1] - means[0]).rename("gap")
pre = gap.loc[2018:2020]
slope = np.polyfit(pre.index, pre.values, 1)[0]
print(gap.round(2).to_string())
print(f"slope of the gap before adoption: {slope:+.2f} points a year")
U.check(abs(slope) < 0.5, "the pre-period gap is flat")

# %% [markdown]
# **Look at** the gap after 2021: it grows year by year. One number averages a growing effect; Lab 3.2 shows the path.

# %% [markdown]
# ## ✱ Stretch · Women and men
#
# Repeat the two-by-two for `placement_women` and `placement_men`. The generator made the effect 1.3 times as large for women and 0.8 times for men.

# %%
def stretch():
    # BEGIN SOLUTION
    for col in ["placement_women", "placement_men"]:
        m = d.groupby(["treated", "post"])[col].mean()
        print(f"{col}: {(m[1, 1] - m[1, 0]) - (m[0, 1] - m[0, 0]):.2f} points")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. The first adopters placed more seekers even before the subsidy. Does that break difference-in-differences?
#    <details><summary>Answer</summary>No. A fixed difference in levels is removed by differencing; only a difference in trends breaks it.</details>
# 2. Why cluster the errors by region?
#    <details><summary>Answer</summary>The years of one region share shocks, so they are not independent observations. With only five regions, the cluster formula itself is unreliable: report it with that caveat, or use a wild cluster bootstrap or randomisation inference.</details>
# 3. Three flat pre-period years: proof of parallel trends?
#    <details><summary>Answer</summary>No. They are evidence that trends were parallel before; the assumption is about the years after, which nobody can observe.</details>
#
# ## Carry forward
#
# Lab 3.2 estimates the effect year by year for every cohort.
