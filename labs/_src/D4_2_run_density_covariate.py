# %% [markdown]
# # Lab 4.2 · Density, covariates and a donut
#
# Day 4 · Session 2 (Checking a discontinuity) · 25 min.
#
# A discontinuity is only as good as the line. If caseworkers could move a seeker's score over 60, the seekers just above it are no longer like those just below. You run the checks every regression discontinuity must pass: the density of the score at the line, jumps in covariates that the offer cannot have caused, and placebo lines where nothing happens. One check fails. You find out how, and estimate again without the seekers nearest the line.
#
# **AI policy.** AI-tutor: an assistant may explain a function or an error; it does not write the analysis.
#
# **Reference state.** `data/records.csv`, loaded fresh. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Histogram of the score around 60 (4')
# - [ ] 2 · The density test (5')
# - [ ] 3 · Covariate jumps at the cut-off (6')
# - [ ] 4 · Placebo cut-offs at 50 and 70 (5')
# - [ ] 5 · A donut estimate and a verdict (5')
# - [ ] ✱ Stretch · Find who was lifted over the line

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
from rdrobust import rdrobust
from rddensity import rddensity
import employment as U
U.style()
print("mode:", U.MODE)

rec = U.records()
truth = U.truth()["rd"]
x = rec["need_score"].to_numpy()
y = rec["employed_12m"].to_numpy().astype(float)
C = U.CUTOFF

# %% [markdown]
# ## 1 · The histogram (4')

# %%
edges = np.arange(50, 70.5, 0.5)
counts, _ = np.histogram(x, bins=edges)
fig, ax = plt.subplots()
ax.bar(edges[:-1], counts, width=0.45, align="edge", color=np.where(edges[:-1] >= C, "#1aa39a", "#5b6b7f"))
ax.axvline(C, color="#e8684a", linestyle="--")
ax.set(xlabel="need score", ylabel="seekers per half point", title="The score around the line")
U.show(fig, "d4_2", "histogram")
around = pd.Series(counts, index=edges[:-1])
print(around.loc[57.0:62.5].to_string())

# %% [markdown]
# **Look at** the bins just above 60 against those just below.

# %% [markdown]
# ## 2 · The density test (5')
#
# `rddensity` fits the density of the score on each side with local polynomials and tests whether the two meet at the line (Cattaneo, Jansson and Ma 2020; the idea is McCrary's 2008 test).
#
# ✏️ **Exercise** · Return the test's p-value (`.test["p_jk"]`) and the estimated densities just left and right of the line (`.hat["left"]`, `.hat["right"]`).

# %%
def density_test(x):
    # BEGIN SOLUTION
    r = rddensity(x, c=C)
    return float(r.test["p_jk"]), float(r.hat["left"]), float(r.hat["right"])
    # END SOLUTION


try:
    p_dens, f_left, f_right = density_test(x)
except NotImplementedError:
    p_dens, f_left, f_right = U.reference("d4_2", "density")
U.keep("d4_2", "density", [p_dens, f_left, f_right])
print(f"density just left {f_left:.4f}, just right {f_right:.4f}; p-value {p_dens:.2g}")
U.check(p_dens < 0.01, "the density jumps at the line: the test rejects")

# %% [markdown]
# ## 3 · Covariates at the line (6')
#
# Covariates fixed before the score was set cannot be changed by the offer. A jump in one at the line means the seekers above differ from those below.
#
# ✏️ **Exercise** · For each covariate in `COVS`, estimate the jump at 60 with `rdrobust` and return a table with the estimate and the robust p-value (`.pv.iloc[2, 0]`).

# %%
COVS = {"age": rec["age"], "female": (rec["sex"] == "F").astype(float), "months_unemployed": rec["months_unemployed"],
        "prior_wage_k": rec["prior_wage_k"]}


def covariate_jumps():
    # BEGIN SOLUTION
    rows = []
    for name, v in COVS.items():
        r = rdrobust(v.to_numpy().astype(float), x, c=C)
        rows.append({"covariate": name, "jump": float(r.coef.iloc[0, 0]), "p_robust": float(r.pv.iloc[2, 0])})
    return pd.DataFrame(rows)
    # END SOLUTION


try:
    jumps = covariate_jumps()
except NotImplementedError:
    jumps = U.reference("d4_2", "jumps")
U.keep("d4_2", "jumps", jumps)
print(jumps.round(4).to_string(index=False))
worst = jumps.loc[jumps["p_robust"].idxmin(), "covariate"]
U.check(worst == "months_unemployed", "months unemployed jumps at the line")

# %% [markdown]
# ## 4 · Placebo lines (5')
#
# At a line where no rule applies, employment should not jump. Use only seekers below 60 for a placebo at 50, and only seekers above 60 for a placebo at 70, so the real line does not enter.
#
# ✏️ **Exercise** · Return the sharp estimate and robust p-value at each placebo line.

# %%
def placebo_lines():
    # BEGIN SOLUTION
    out = {}
    for c, mask in [(50.0, x < C), (70.0, x >= C)]:
        r = rdrobust(y[mask], x[mask], c=c)
        out[c] = (float(r.coef.iloc[0, 0]), float(r.pv.iloc[2, 0]))
    return out
    # END SOLUTION


try:
    plac = placebo_lines()
except NotImplementedError:
    plac = {float(k): v for k, v in U.reference("d4_2", "placebo").items()}
U.keep("d4_2", "placebo", plac)
for c, (b, p) in plac.items():
    print(f"placebo line {c:.0f}: jump {U.pp(b)}, robust p-value {p:.2f}")
U.check(all(p > 0.05 for _, p in plac.values()), "no jump at either placebo line")

# %% [markdown]
# ## 5 · A donut, and a verdict (5')
#
# If the seekers moved are those just above the line, leaving out everyone within 1.5 points of 60 removes them, at the price of extrapolating to the line from further away.

# %%
far = np.abs(x - C) >= 1.5
r_all = rdrobust(y, x, c=C)
r_donut = rdrobust(y[far], x[far], c=C)
print(f"all seekers: {U.pp(float(r_all.coef.iloc[0, 0]))}, robust interval {U.pp(float(r_all.ci.iloc[2, 0]))} to {U.pp(float(r_all.ci.iloc[2, 1]))}")
print(f"donut of 1.5 points: {U.pp(float(r_donut.coef.iloc[0, 0]))}, robust interval {U.pp(float(r_donut.ci.iloc[2, 0]))} to {U.pp(float(r_donut.ci.iloc[2, 1]))}")
print(f"truth for the offer at the line: {U.pp(truth['itt_at_cutoff'])}")

# %% [markdown]
# ✏️ **Exercise** · Write the verdict in two or three sentences: what failed, what it does to the estimate, and what you would tell the director.

# %%
def verdict():
    # BEGIN SOLUTION
    return ("The score bunches just above 60 and the seekers there have been unemployed about two months longer than those just below, so some scores were moved over the line. "
            "The sharp estimate compares unlike groups and is probably too low, since long-unemployed seekers find work less often; the donut estimate removes the moved seekers but is too imprecise to settle the size. "
            "Report the effect of the offer as positive but uncertain, and ask the programme team how scores near 60 were set.")
    # END SOLUTION


try:
    text = verdict()
except NotImplementedError:
    text = U.reference("d4_2", "text")
U.keep("d4_2", "text", text)
print(text)

# %% [markdown]
# ## ✱ Stretch · Who was lifted?
#
# Compare the share with 12 or more months of unemployment in the half points just below and just above the line, and estimate the excess number of seekers in [60, 61.5) against the average of the neighbouring bins.

# %%
def stretch():
    # BEGIN SOLUTION
    below = rec[(x >= 57) & (x < C)]
    above = rec[(x >= C) & (x < 61.5)]
    print(f"12+ months unemployed: {(below.months_unemployed >= 12).mean():.0%} just below, {(above.months_unemployed >= 12).mean():.0%} just above")
    neighbours = around.loc[[61.5, 62.0, 62.5, 63.0, 63.5, 64.0]].mean() if 64.0 in around.index else around.loc[61.5:].mean()
    excess = around.loc[60.0:61.0].sum() - 3 * neighbours
    print(f"about {excess:.0f} more seekers in [60, 61.5) than the neighbouring bins suggest")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. The density test rejects. Is the discontinuity design dead?
#    <details><summary>Answer</summary>Not necessarily. It means some seekers were sorted across the line; the estimate must be read with that, and a donut or a bound on the bias can say how much it matters.</details>
# 2. Why test covariates that the offer could not have changed?
#    <details><summary>Answer</summary>Because a jump in them can only come from who is on each side, not from the offer. A jump in months unemployed shows the groups differ.</details>
# 3. Why use only seekers below 60 for the placebo line at 50?
#    <details><summary>Answer</summary>So that the real jump at 60 does not leak into the placebo estimate through the bandwidth.</details>
#
# ## Carry forward
#
# Lab 4.3 asks the same question of an observational estimate without a line: how wrong could it be?
