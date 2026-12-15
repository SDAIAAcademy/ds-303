# %% [markdown]
# # Lab 4.1 · Sharp and fuzzy at 60
#
# Day 4 · Session 1 (Regression discontinuity) · 25 min.
#
# Job seekers with a need score of 60 or more are offered the training track; below 60 they are not. Seekers at 59.9 and 60.1 are alike in everything but the offer, so comparing them answers request R3: does the offer help seekers at the line? That is the **sharp** design, for the offer. Not everyone offered takes the training, and a few below the line get it, so the training itself needs the **fuzzy** design: the jump in employment divided by the jump in training. You estimate both with two bandwidths and set them against the truth.
#
# **AI policy.** AI-tutor: an assistant may explain a function or an error; it does not write the analysis.
#
# **Reference state.** `data/records.csv`, loaded fresh. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Plot employment and training against the score (5')
# - [ ] 2 · The sharp estimate at the cut-off (5')
# - [ ] 3 · The fuzzy estimate, training as the treatment (6')
# - [ ] 4 · Two bandwidths (5')
# - [ ] 5 · Against the truth, and whom it speaks for (4')
# - [ ] ✱ Stretch · A quadratic fit in place of the local linear one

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
import employment as U
U.style()
print("mode:", U.MODE)

rec = U.records()
truth = U.truth()["rd"]
x = rec["need_score"].to_numpy()
y = rec["employed_12m"].to_numpy().astype(float)
d = rec["trained"].to_numpy().astype(float)
C = U.CUTOFF
print(f"{len(rec):,} seekers; {((x >= C - 10) & (x < C + 10)).sum():,} within 10 points of the line")

# %% [markdown]
# ## 1 · The picture first (5')
#
# Bin the score into one-point bins between 40 and 80 and plot the share employed and the share trained in each bin.
#
# ✏️ **Exercise** · Return a DataFrame with one row per bin: the bin's midpoint, the share employed, the share trained and the count.

# %%
def binned(rec, lo=40, hi=80):
    # BEGIN SOLUTION
    r = rec[(rec.need_score >= lo) & (rec.need_score < hi)]
    b = np.floor(r["need_score"]).astype(int)
    out = r.groupby(b).agg(employed=("employed_12m", "mean"), trained=("trained", "mean"), n=("trained", "size"))
    out.index = out.index + 0.5
    return out.rename_axis("score").reset_index()
    # END SOLUTION


try:
    bins = binned(rec)
except NotImplementedError:
    bins = U.reference("d4_1", "bins")
U.keep("d4_1", "bins", bins)
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
for ax, col, title in [(axes[0], "trained", "Share trained"), (axes[1], "employed", "Share employed within 12 months")]:
    left, right = bins[bins.score < C], bins[bins.score >= C]
    ax.scatter(left.score, left[col], color="#5b6b7f", s=14)
    ax.scatter(right.score, right[col], color="#1aa39a", s=14)
    ax.axvline(C, color="#e8684a", linestyle="--")
    ax.set(title=title, xlabel="need score")
U.show(fig, "d4_1", "rd_plot")
U.check(len(bins) == 40, "forty one-point bins")

# %% [markdown]
# **Look at** the left panel: training jumps at 60 but not from 0 to 1. The right panel jumps much less. The fuzzy estimate will divide the second jump by the first.

# %% [markdown]
# ## 2 · Sharp: the effect of the offer (5')
#
# `rdrobust(y, x, c=60)` fits a local linear regression on each side, weighted towards the line (triangular kernel), with a bandwidth chosen to minimise mean squared error, and reports a bias-corrected robust interval (Calonico, Cattaneo and Titiunik 2014).
#
# ✏️ **Exercise** · Return the conventional estimate, the robust 95% interval and the bandwidth used.

# %%
def sharp(y, x, h=None):
    # BEGIN SOLUTION
    r = rdrobust(y, x, c=C, h=h)
    return float(r.coef.iloc[0, 0]), [float(v) for v in r.ci.iloc[2]], float(r.bws.iloc[0, 0])
    # END SOLUTION


try:
    itt, itt_ci, h_opt = sharp(y, x)
except NotImplementedError:
    itt, itt_ci, h_opt = U.reference("d4_1", "sharp")
    sharp = lambda y, x, h=None: (lambda r: (float(r.coef.iloc[0, 0]), [float(v) for v in r.ci.iloc[2]], float(r.bws.iloc[0, 0])))(rdrobust(y, x, c=C, h=h))
U.keep("d4_1", "sharp", [itt, itt_ci, h_opt])
print(f"sharp (offer): {U.pp(itt)}, robust 95% interval {U.pp(itt_ci[0])} to {U.pp(itt_ci[1])}, bandwidth {h_opt:.1f} score points")

# %% [markdown]
# ## 3 · Fuzzy: the effect of training (6')
#
# The cut-off is an instrument for training: it changes training, and changes employment only through training. `rdrobust(y, x, c=60, fuzzy=d)` divides the jump in employment by the jump in training.
#
# ✏️ **Exercise** · Return the fuzzy estimate and its robust interval, and the first stage (the jump in training) from a sharp fit of `d`.

# %%
def fuzzy(y, x, d, h=None):
    # BEGIN SOLUTION
    r = rdrobust(y, x, c=C, fuzzy=d, h=h)
    fs = rdrobust(d, x, c=C, h=h)
    return float(r.coef.iloc[0, 0]), [float(v) for v in r.ci.iloc[2]], float(fs.coef.iloc[0, 0])
    # END SOLUTION


try:
    late, late_ci, first = fuzzy(y, x, d)
except NotImplementedError:
    late, late_ci, first = U.reference("d4_1", "fuzzy")
    fuzzy = lambda y, x, d, h=None: (float(rdrobust(y, x, c=C, fuzzy=d, h=h).coef.iloc[0, 0]), [float(v) for v in rdrobust(y, x, c=C, fuzzy=d, h=h).ci.iloc[2]], float(rdrobust(d, x, c=C, h=h).coef.iloc[0, 0]))
U.keep("d4_1", "fuzzy", [late, late_ci, first])
print(f"first stage: training jumps by {U.pp(first)} at the line")
print(f"fuzzy (training): {U.pp(late)}, robust 95% interval {U.pp(late_ci[0])} to {U.pp(late_ci[1])}")
U.check(0.3 < first < 0.8, "a strong first stage: the offer moves training by well over 30 points")

# %% [markdown]
# ## 4 · Two bandwidths (5')
#
# Re-estimate both with half the chosen bandwidth. A narrower window compares seekers closer to the line: less bias, more noise.

# %%
rows = []
for label, h in [("chosen", h_opt), ("half", h_opt / 2)]:
    s = sharp(y, x, h)
    f = fuzzy(y, x, d, h)
    n = int(((x >= C - h) & (x < C + h)).sum())
    rows.append({"bandwidth": f"{label} ({h:.1f})", "seekers in window": n, "sharp": U.pp(s[0]),
                 "sharp interval": f"{100 * s[1][0]:.1f} to {100 * s[1][1]:.1f}", "fuzzy": U.pp(f[0]),
                 "fuzzy interval": f"{100 * f[1][0]:.1f} to {100 * f[1][1]:.1f}"})
bw = pd.DataFrame(rows)
print(bw.to_string(index=False))

# %% [markdown]
# ## 5 · Against the truth, and whom it speaks for (4')
#
# The generator knows the effect of the offer and of training for seekers whose true score is within a point of 60.

# %%
print(f"sharp {U.pp(itt)} · truth for the offer at the line {U.pp(truth['itt_at_cutoff'])}")
print(f"fuzzy {U.pp(late)} · truth for training at the line {U.pp(truth['late_at_cutoff'])}")
near = rec[(rec.need_score >= C - h_opt) & (rec.need_score < C + h_opt)]
print(f"\nseekers in the window: {len(near):,}; women {(near.sex == 'F').mean():.0%} (all seekers {(rec.sex == 'F').mean():.0%}); "
      f"mean months unemployed {near.months_unemployed.mean():.1f} (all {rec.months_unemployed.mean():.1f})")
U.check(itt_ci[0] < truth["itt_at_cutoff"] < itt_ci[1], "the truth for the offer lies inside the sharp interval")

# %% [markdown]
# **Look at** the window: these are the seekers the estimate speaks for. The fuzzy estimate speaks for an even narrower group: those near the line whose training depended on the offer (the **compliers**). Lab 4.2 checks whether the line was respected.

# %% [markdown]
# ## ✱ Stretch · A quadratic fit
#
# Re-run the sharp estimate with `p=2`. Global high-order polynomials are discouraged in the RD literature; a local quadratic is a reasonable check.

# %%
def stretch():
    # BEGIN SOLUTION
    r = rdrobust(y, x, c=C, p=2)
    print(f"local quadratic: {U.pp(float(r.coef.iloc[0, 0]))}, robust interval {U.pp(float(r.ci.iloc[2, 0]))} to {U.pp(float(r.ci.iloc[2, 1]))}")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why is the sharp estimate an effect of the offer and not of training?
#    <details><summary>Answer</summary>The line decides the offer, not training: many of those just above it are not trained, and a few below it are. The jump in employment is the effect of being offered.</details>
# 2. The fuzzy estimate is about twice the sharp one. Why?
#    <details><summary>Answer</summary>It divides the jump in employment by the jump in training (about 0.58): the effect per seeker whose training followed the offer.</details>
# 3. Does the estimate tell the director what moving the line to 55 would do?
#    <details><summary>Answer</summary>No. It speaks for seekers at 60. Seekers at 55 differ; their effect is an extrapolation.</details>
#
# ## Carry forward
#
# Lab 4.2 runs the checks every discontinuity must pass.
