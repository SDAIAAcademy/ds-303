# %% [markdown]
# # Lab 2.2 · A matched estimate and its balance
#
# Day 2 · Session 2 (Matching) · 25 min.
#
# Request R1 asks what the training did for the seekers who took it: the effect on the trained (ATT). You give every trained seeker the untrained seeker with the nearest propensity score, within a caliper, and check that the matched groups look alike on every covariate before you read the estimate. Then you set the estimate against the truth and report who could not be matched.
#
# **AI policy.** AI-tutor: an assistant may explain a function or an error; it does not write the analysis.
#
# **Reference state.** `data/records.csv`, loaded fresh; the propensity model of Lab 2.1 refitted with `U.propensity`. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Nearest-neighbour matching with a caliper (8')
# - [ ] 2 · Balance table before and after (6')
# - [ ] 3 · The matched effect on the trained (5')
# - [ ] 4 · Set it against the truth (3')
# - [ ] 5 · Report who went unmatched (3')
# - [ ] ✱ Stretch · Match without replacement and compare the estimate and the balance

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
rec["logit"] = np.log(rec["ps"] / (1 - rec["ps"]))
truth = U.truth()["training"]
print(f"{rec.trained.sum():,} trained, {(rec.trained == 0).sum():,} untrained")

# %% [markdown]
# ## 1 · Nearest neighbour within a caliper (8')
#
# For each trained seeker, find the untrained seeker whose logit score is closest. Controls may be used more than once (matching **with replacement**). Drop a trained seeker whose nearest control is further than 0.2 standard deviations of the logit (the **caliper**, Austin 2011).
#
# Sorting the controls once and using `np.searchsorted` finds each nearest neighbour without a loop.
#
# ✏️ **Exercise** · Return two integer arrays of row positions: the matched trained seekers and, in the same order, their controls.

# %%
def match(logit, treated, caliper=0.2):
    # BEGIN SOLUTION
    ti, ci = np.flatnonzero(treated), np.flatnonzero(~treated)
    order = ci[np.argsort(logit[ci])]
    sl = logit[order]
    pos = np.clip(np.searchsorted(sl, logit[ti]), 1, len(sl) - 1)
    left, right = order[pos - 1], order[pos]
    best = np.where(np.abs(logit[left] - logit[ti]) <= np.abs(logit[right] - logit[ti]), left, right)
    ok = np.abs(logit[best] - logit[ti]) <= caliper * logit.std()
    return ti[ok], best[ok]
    # END SOLUTION


# %%
# Check, with a safety net: the course's matching
lg, tr = rec["logit"].to_numpy(), rec["trained"].to_numpy() == 1
try:
    mt, mc = match(lg, tr)
except NotImplementedError:
    _, mt, mc = U.match_att(rec, rec["ps"])
    print("↪ using the course's matching U.match_att: finish the exercise to use yours")
print(f"matched {len(mt):,} of {tr.sum():,} trained seekers to {len(np.unique(mc)):,} distinct controls")
U.check(len(mt) == len(mc) and tr[mt].all() and not tr[mc].any(), "pairs of one trained and one untrained seeker")
U.check(np.abs(lg[mt] - lg[mc]).max() <= 0.2 * lg.std() + 1e-12, "every pair within the caliper")

# %% [markdown]
# ## 2 · Balance before and after (6')
#
# The standardised mean difference (SMD) of each covariate: the difference in means over the pooled standard deviation. Austin (2009) suggests |SMD| below 0.1 as balanced. Categorical covariates become one indicator per level.
#
# ✏️ **Exercise** · Build the balance table: one row per covariate level, the SMD before matching (all seekers) and after (the matched trained seekers and their controls, a control counted once per time it is used).

# %%
def balance_table(rec, mt, mc):
    # BEGIN SOLUTION
    before = U.smd(rec, U.COVARIATES)
    matched = pd.concat([rec.iloc[mt], rec.iloc[mc]], ignore_index=True)
    after = U.smd(matched, U.COVARIATES)
    return pd.DataFrame({"before": before, "after": after})
    # END SOLUTION


try:
    bal = balance_table(rec, mt, mc)
except NotImplementedError:
    bal = U.reference("d2_2", "balance")
U.keep("d2_2", "balance", bal)
show = bal.reindex(bal["before"].abs().sort_values(ascending=False).index).head(8)
print(show.round(3).to_string())
print(f"\nlargest |SMD|: before {bal['before'].abs().max():.2f}, after {bal['after'].abs().max():.3f}")
U.check(bal["after"].abs().max() < 0.1, "every covariate balanced after matching (|SMD| below 0.1)")

fig, ax = plt.subplots(figsize=(7, 6))
order = bal["before"].abs().sort_values().index
ax.scatter(bal.loc[order, "before"].abs(), range(len(order)), label="before", color="#e8684a")
ax.scatter(bal.loc[order, "after"].abs(), range(len(order)), label="after", color="#1aa39a")
ax.set_yticks(range(len(order)), order, fontsize=7)
ax.axvline(0.1, color="#5b6b7f", linestyle="--")
ax.set(xlabel="|standardised mean difference|", title="Balance before and after matching")
ax.legend()
U.show(fig, "d2_2", "love_plot")

# %% [markdown]
# ## 3 · The matched effect on the trained (5')
#
# ✏️ **Exercise** · The ATT is the mean, over matched pairs, of the trained seeker's outcome minus the control's.

# %%
def att_matched(rec, mt, mc):
    # BEGIN SOLUTION
    y = rec["employed_12m"].to_numpy()
    return float(np.mean(y[mt] - y[mc]))
    # END SOLUTION


try:
    att = att_matched(rec, mt, mc)
except NotImplementedError:
    att = U.reference("d2_2", "att")
U.keep("d2_2", "att", att)
lo, hi = U.bootstrap(lambda d: U.match_att(d.reset_index(drop=True), d["ps"].to_numpy())[0], rec, reps=U.pick(100, 20))
print(f"matched ATT {U.pp(att)} (bootstrap 95% interval {U.pp(lo)} to {U.pp(hi)}, propensity model held fixed)")

# %% [markdown]
# ## 4 · Against the truth (3')

# %%
naive = rec.loc[tr, "employed_12m"].mean() - rec.loc[~tr, "employed_12m"].mean()
print(f"truth ATT {U.pp(truth['att'])} · matched {U.pp(att)} · naive {U.pp(naive)}")
U.check(abs(att - truth["att"]) < 0.03, "the matched estimate is within 3 points of the true ATT")

# %% [markdown]
# ## 5 · Who went unmatched (3')

# %%
unmatched = np.setdiff1d(np.flatnonzero(tr), mt)
uses = pd.Series(mc).value_counts()
print(f"{len(unmatched)} trained seekers had no control within the caliper")
print(f"controls used once: {(uses == 1).sum():,}; the most used control serves {uses.max()} trained seekers")
top = rec.iloc[uses.index[:5]][["sex", "region", "months_unemployed", "prior_wage_k", "ps"]].assign(times_used=uses.values[:5])
print(top.round(2).to_string(index=False))
U.check(len(unmatched) == 0, "every trained seeker has a control within the caliper")

# %% [markdown]
# **Look at** the controls used most often: long-unemployed seekers with high scores, of whom the untrained pool has few. With replacement nobody is dropped, but a handful of controls carry many pairs, which widens the interval.

# %% [markdown]
# ## ✱ Stretch · Without replacement
#
# Greedy matching without replacement: go through the trained seekers from the highest score down and give each the nearest control not used yet.

# %%
def stretch():
    # BEGIN SOLUTION
    ti = np.flatnonzero(tr)
    ti = ti[np.argsort(-lg[ti])]
    free = np.flatnonzero(~tr)
    free = free[np.argsort(lg[free])]
    used = np.zeros(len(rec), bool)
    pairs = []
    cal = 0.2 * lg.std()
    for i in ti:
        p = np.searchsorted(lg[free], lg[i])
        for j in (p - 1, p, p - 2, p + 1):
            if 0 <= j < len(free) and not used[free[j]] and abs(lg[free[j]] - lg[i]) <= cal:
                used[free[j]] = True
                pairs.append((i, free[j]))
                break
    a, b = map(np.array, zip(*pairs))
    y = rec["employed_12m"].to_numpy()
    print(f"without replacement: {len(a)} pairs, ATT {U.pp(np.mean(y[a] - y[b]))}, "
          f"largest |SMD| {U.smd(pd.concat([rec.iloc[a], rec.iloc[b]]), U.COVARIATES).abs().max():.3f}")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Balance is fine after matching. Does that prove the estimate is unbiased?
#    <details><summary>Answer</summary>No. It shows the measured covariates are balanced. A confounder outside the file is untouched; Day 4 asks how strong it would have to be.</details>
# 2. Why does matching estimate the effect on the trained, not the average effect?
#    <details><summary>Answer</summary>Each trained seeker gets a control; untrained seekers without a trained counterpart are never used, so the estimate describes the trained.</details>
# 3. Why is a p-value of a covariate difference a poor balance check?
#    <details><summary>Answer</summary>It depends on sample size: a matched sample is smaller, so p-values rise even when balance did not improve. The SMD does not depend on n.</details>
#
# ## Carry forward
#
# Lab 2.4 ranks this estimate against weighting and augmented weighting; it recomputes it with `U.match_att`.
