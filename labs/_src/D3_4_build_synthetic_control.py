# %% [markdown]
# # Lab 3.4 · Synthetic Ghadir and placebos
#
# Day 3 · Session 4 (Synthetic control) · 25 min.
#
# In the first quarter of 2023 Ghadir alone started the graduate apprenticeship. No other region did, so there is no group to compare with, only twelve single regions. You build a synthetic Ghadir: a weighted mix of the other regions that tracks Ghadir's graduate employment over the 20 quarters before 2023. The gap after 2023 is the estimate. Then you run the same method on every other region, where nothing happened, to see whether Ghadir's gap stands out.
#
# **AI policy.** AI-tutor: an assistant may explain a function or an error; it does not write the analysis.
#
# **Reference state.** `data/graduates_q.csv`, loaded fresh. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Donor weights from the pre-period (6')
# - [ ] 2 · Pre-period fit and the gap after 2023 (5')
# - [ ] 3 · In-space placebos for every donor (7')
# - [ ] 4 · Rank the post-to-pre error ratios (4')
# - [ ] 5 · Set the gap against the truth (3')
# - [ ] ✱ Stretch · An in-time placebo with a false start in 2021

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
from scipy.optimize import minimize
import employment as U
U.style()
print("mode:", U.MODE)

grad = U.graduates()
truth = U.truth()["apprenticeship"]
W = grad.pivot(index="t", columns="region", values="grad_employment")
periods = grad.drop_duplicates("t").set_index("t")["period"]
START = int(grad.loc[grad.period == "2023Q1", "t"].iloc[0])
PRE = W.index < START
TREATED = "Ghadir"
DONORS = [c for c in W.columns if c != TREATED]
print(f"{len(W)} quarters, {PRE.sum()} before 2023; {len(DONORS)} donor regions")

# %% [markdown]
# ## 1 · Donor weights (6')
#
# Find weights `w`, one per donor, each between 0 and 1 and adding up to 1, that minimise the squared gap between Ghadir and the weighted donors over the pre-period quarters. Weights that cannot be negative and add up to 1 keep the synthetic region inside the range of real ones: no extrapolation.
#
# ✏️ **Exercise** · Write `weights(X, y)` with `scipy.optimize.minimize` (method `"SLSQP"`): `X` is pre-period quarters by donors, `y` Ghadir's pre-period series.

# %%
def weights(X, y):
    # BEGIN SOLUTION
    k = X.shape[1]
    res = minimize(lambda w: np.sum((y - X @ w) ** 2), np.full(k, 1 / k), method="SLSQP",
                   bounds=[(0, 1)] * k, constraints=[{"type": "eq", "fun": lambda w: w.sum() - 1}],
                   options={"maxiter": 500, "ftol": 1e-10})
    w = np.clip(res.x, 0, None)
    return w / w.sum()
    # END SOLUTION


try:
    weights(np.eye(2), np.array([0.5, 0.5]))
except NotImplementedError:
    print("↪ using the course's U.synth_weights: finish the exercise to use yours")
    weights = U.synth_weights
w = weights(W.loc[PRE, DONORS].to_numpy(), W.loc[PRE, TREATED].to_numpy())
wt = pd.Series(w, index=DONORS).sort_values(ascending=False)
print(wt[wt > 0.01].round(3).to_string())
U.check(abs(w.sum() - 1) < 1e-6 and (w >= 0).all(), "non-negative weights that add up to 1")

# %% [markdown]
# ## 2 · Fit before, gap after (5')

# %%
synth = W[DONORS].to_numpy() @ w
gap = W[TREATED].to_numpy() - synth
pre_rmspe, post_rmspe = U.rmspe(gap[PRE]), U.rmspe(gap[~PRE])
print(f"pre-period RMSPE {pre_rmspe:.2f} points; mean gap after 2023 {gap[~PRE].mean():.2f} points")
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
axes[0].plot(W.index, W[TREATED], color="#1aa39a", label="Ghadir")
axes[0].plot(W.index, synth, color="#5b6b7f", linestyle="--", label="synthetic Ghadir")
axes[0].plot(W.index, W[DONORS].mean(axis=1), color="#e8a33d", linestyle=":", label="average of donors")
axes[1].plot(W.index, gap, color="#1aa39a")
for ax in axes:
    ax.axvline(START - 0.5, color="#e8684a", linestyle="--")
    ax.set_xticks(range(0, len(W), 8), periods.iloc[::8])
axes[0].set(title="Graduate employment, %")
axes[1].set(title="Gap: Ghadir minus synthetic, points")
axes[1].axhline(0, color="#5b6b7f")
axes[0].legend()
U.show(fig, "d3_4", "synthetic_ghadir")
U.check(pre_rmspe < 0.5, "the synthetic region tracks Ghadir within half a point before 2023")

# %% [markdown]
# **Look at** the dotted line: the plain average of the donors sits about 3 points below Ghadir before 2023. Comparing levels after 2023 would count those 3 points as effect. Here the average happens to run nearly parallel, so a difference-in-differences against it would land close too; synthetic control earns its place when no simple average runs parallel, and its placebos give the inference.

# %% [markdown]
# ## 3 · Placebos in space (7')
#
# Pretend each donor region started the apprenticeship in 2023: build its synthetic control from the other eleven donors (Ghadir left out), and compute its post-to-pre RMSPE ratio. A large ratio means a gap after 2023 much larger than the misfit before.
#
# ✏️ **Exercise** · Return a Series: the RMSPE ratio of every region, Ghadir included.

# %%
def placebo_ratios():
    # BEGIN SOLUTION
    out = {TREATED: post_rmspe / pre_rmspe}
    for r in DONORS:
        others = [c for c in DONORS if c != r]
        wr = weights(W.loc[PRE, others].to_numpy(), W.loc[PRE, r].to_numpy())
        g = W[r].to_numpy() - W[others].to_numpy() @ wr
        out[r] = U.rmspe(g[~PRE]) / U.rmspe(g[PRE])
    return pd.Series(out).sort_values(ascending=False)
    # END SOLUTION


try:
    ratios = placebo_ratios()
except NotImplementedError:
    ratios = U.reference("d3_4", "ratios")
U.keep("d3_4", "ratios", ratios)
print(ratios.round(2).to_string())

# %% [markdown]
# ## 4 · The rank (4')
#
# If the apprenticeship did nothing, Ghadir's ratio is one draw among 13, and its rank is uniform. The p-value is its rank divided by 13.

# %%
rank = int((ratios >= ratios[TREATED]).sum())
p = rank / len(ratios)
print(f"Ghadir ranks {rank} of {len(ratios)}: p = {p:.3f}")
U.check(rank == 1, "Ghadir has the largest ratio of all 13 regions")

# %% [markdown]
# ## 5 · Against the truth (3')

# %%
print(f"mean gap after 2023: {gap[~PRE].mean():.2f} points · true mean effect {truth['mean_post_effect']:.2f}")
print("true effect by quarter:", truth["effect_by_quarter"][:6], "...")
print("true donor mix (unknown in real data):", truth["true_donor_mix"])
U.check(abs(gap[~PRE].mean() - truth["mean_post_effect"]) < 0.5, "within half a point of the true effect")

# %% [markdown]
# **Look at** the weights against the true mix. Different weights can track the same past equally well; the estimate can still be close. Weights are not a finding about which regions resemble Ghadir.

# %% [markdown]
# ## ✱ Stretch · A false start in 2021
#
# Use only the quarters before 2023. Pretend the apprenticeship started in 2021 Q1, fit on 2018 to 2020, and look at the gap in 2021 and 2022. It should be near zero.

# %%
def stretch():
    # BEGIN SOLUTION
    fake = int(grad.loc[grad.period == "2021Q1", "t"].iloc[0])
    idx = W.index < START
    pre2 = W.index < fake
    w2 = weights(W.loc[pre2, DONORS].to_numpy(), W.loc[pre2, TREATED].to_numpy())
    g2 = (W[TREATED].to_numpy() - W[DONORS].to_numpy() @ w2)[idx & ~pre2]
    print(f"mean gap in 2021 and 2022 with a false start: {g2.mean():+.2f} points")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why not compare Ghadir's graduate employment after 2023 with the average of the other twelve regions?
#    <details><summary>Answer</summary>Their average was about 3 points lower already before 2023, so the gap after 2023 would mix the effect with that old difference. The weights pick a mix that matches Ghadir's past.</details>
# 2. With 13 regions, what is the smallest p-value the placebo test can give?
#    <details><summary>Answer</summary>1 / 13, about 0.077. A one-region design can never be "significant at 5%" this way; the report says so.</details>
# 3. What would a poor pre-period fit mean for the estimate?
#    <details><summary>Answer</summary>That no mix of donors resembles Ghadir, so the gap after 2023 cannot be told apart from the misfit. Do not report it as an effect.</details>
#
# ## Carry forward
#
# Day 4 moves from regions to the eligibility line of 60.
