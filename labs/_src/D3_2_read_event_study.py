# %% [markdown]
# # Lab 3.2 · Reading the leads
#
# Day 3 · Session 2 (Event studies) · 25 min.
#
# Four cohorts of regions adopted the wage subsidy, in 2021, 2022, 2023 and 2024. For each cohort and year you compare the cohort's change with the never-treated regions' change: group-time effects. Before adoption they should be near zero (the **leads**); after, they trace the effect over time (the **lags**). One cohort's leads are not near zero: you find it, say why, and re-estimate allowing for it.
#
# **AI policy.** AI-tutor: an assistant may explain a function or an error; it does not write the analysis.
#
# **Reference state.** `data/panel.csv`, loaded fresh; the course's group-time estimator `U.att_gt`. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Group-time effects before and after adoption (6')
# - [ ] 2 · The event-study plot by event time (6')
# - [ ] 3 · Read the leads cohort by cohort (6')
# - [ ] 4 · Find the anticipation and allow for it (4')
# - [ ] 5 · Write what the leads do and do not prove (3')
# - [ ] ✱ Stretch · Drop one never-treated region at a time and watch the leads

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

pan = U.panel()
truth = U.truth()["subsidy"]
wide = pan.pivot(index="region", columns="year", values="placement_rate")
cohort = pan.groupby("region")["adopt_year"].first()

# %% [markdown]
# ## 1 · One group-time effect, then all of them (6')
#
# The effect of cohort `g` in year `t` after adoption: the cohort's mean change from its base year `g - 1` to `t`, minus the never-treated regions' mean change over the same years. Before adoption (a lead), compare `t` with `t - 1`: a short difference that should be near zero.
#
# ✏️ **Exercise** · Write `att_one(g, t)` with `wide` (regions by years) and `cohort`.

# %%
def att_one(g, t):
    # BEGIN SOLUTION
    base = g - 1 if t >= g else t - 1
    tr = cohort.index[cohort == g]
    co = cohort.index[cohort == 0]
    return float((wide.loc[tr, t] - wide.loc[tr, base]).mean() - (wide.loc[co, t] - wide.loc[co, base]).mean())
    # END SOLUTION


# %%
gt = U.att_gt(pan, control="never")
try:
    mine = [att_one(r.cohort, r.year) for r in gt.itertuples()]
    U.check(np.allclose(mine, gt["att"]), "your group-time effects match the course's estimator")
except NotImplementedError:
    print("↪ using the course's estimator U.att_gt: finish the exercise to compare yours")
print(gt.pivot(index="cohort", columns="year", values="att").round(2).to_string())

# %% [markdown]
# ## 2 · The event-study plot (6')
#
# Average the group-time effects by event time `e = t - g` (weighted by cohort size), with a 95% interval from resampling whole regions.

# %%
ev = U.aggregate(gt, "event")
reps = U.pick(200, 40)
g_ = U.rng(32)
regions = pan["region"].unique()
draws = []
for _ in range(reps):
    pick = g_.choice(regions, size=len(regions), replace=True)
    boot = pd.concat([pan[pan.region == r].assign(region=f"{r}#{i}") for i, r in enumerate(pick)])
    if (boot.groupby("region")["adopt_year"].first() == 0).sum() == 0:
        continue
    draws.append(U.aggregate(U.att_gt(boot, control="never"), "event"))
band = pd.concat(draws, axis=1).quantile([0.025, 0.975], axis=1).T.reindex(ev.index)
fig, ax = plt.subplots()
ax.errorbar(ev.index, ev.values, yerr=[ev.values - band[0.025], band[0.975] - ev.values], fmt="o", color="#1aa39a", capsize=3)
ax.plot([int(k) for k in truth["att_by_event_time"]], list(truth["att_by_event_time"].values()), "x", color="#e8684a", label="truth")
ax.axhline(0, color="#5b6b7f")
ax.axvline(-0.5, color="#5b6b7f", linestyle="--")
ax.set(xlabel="years since adoption", ylabel="effect on placement, points", title="Event study, never-treated comparison")
ax.legend()
U.show(fig, "d3_2", "event_study")
print(pd.DataFrame({"estimate": ev, "low": band[0.025], "high": band[0.975]}).round(2).to_string())

# %% [markdown]
# **Look at** event time -1. It is the only lead clearly below zero.

# %% [markdown]
# ## 3 · The leads, cohort by cohort (6')
#
# ✏️ **Exercise** · Return the leads (event time below 0) of every cohort, and the one cohort-year whose lead is furthest from zero.

# %%
def worst_lead(gt):
    # BEGIN SOLUTION
    leads = gt[gt["event_time"] < 0]
    row = leads.loc[leads["att"].abs().idxmax()]
    return leads, int(row["cohort"]), int(row["year"]), float(row["att"])
    # END SOLUTION


try:
    leads, wc, wy, wv = worst_lead(gt)
except NotImplementedError:
    leads = gt[gt["event_time"] < 0]
    wc, wy, wv = U.reference("d3_2", "worst")
U.keep("d3_2", "worst", [wc, wy, wv])
print(leads.pivot(index="cohort", columns="event_time", values="att").round(2).to_string())
print(f"\nfurthest from zero: cohort {wc}, year {wy}: {wv:+.2f} points")
U.check(wc == 2024 and wy == 2023, "the 2024 cohort dipped in 2023, the year before adoption")

# %% [markdown]
# The subsidy for the 2024 regions was announced in 2023. Employers who expected a subsidy next year had a reason to wait: hiring dipped the year before. That is **anticipation**, and it makes 2023 a bad base year for that cohort: a dip in the base year inflates every later difference.
#
# ## 4 · Allow for one year of anticipation (4')
#
# With `anticipation=1` the estimator takes `g - 2` as every cohort's base year.

# %%
for a in (0, 1):
    est = U.aggregate(U.att_gt(pan, control="never", anticipation=a))
    print(f"anticipation {a}: overall effect {est:.2f} points (truth {truth['att_overall']:.2f})")
by_c = U.aggregate(U.att_gt(pan, control="never", anticipation=1), "cohort")
print(pd.DataFrame({"estimate": by_c, "truth": pd.Series(truth["att_by_cohort"]).set_axis(by_c.index)}).round(2).to_string())
U.check(abs(U.aggregate(U.att_gt(pan, control="never", anticipation=1)) - truth["att_overall"]) <
        abs(U.aggregate(U.att_gt(pan, control="never")) - truth["att_overall"]), "allowing for anticipation moves the estimate towards the truth")

# %% [markdown]
# ## 5 · What the leads prove, and what they do not (3')
#
# ✏️ **Exercise** · Two sentences: what flat leads are evidence of, and what they cannot show.

# %%
def leads_meaning():
    # BEGIN SOLUTION
    return ("Flat leads show that, before adoption, the adopting regions moved with the never-treated ones, which makes parallel trends after adoption more believable. "
            "They cannot show that the trends stayed parallel after adoption, and a small sample of regions can hide a drift inside wide intervals.")
    # END SOLUTION


try:
    text = leads_meaning()
except NotImplementedError:
    text = U.reference("d3_2", "text")
U.keep("d3_2", "text", text)
print(text)

# %% [markdown]
# ## ✱ Stretch · Leave one never-treated region out
#
# Re-estimate the event study three times, each time without one of Ghadir, Batin and Zahr. Does any one region drive the leads?

# %%
def stretch():
    # BEGIN SOLUTION
    for r in ["Ghadir", "Batin", "Zahr"]:
        e = U.aggregate(U.att_gt(pan[pan.region != r], control="never"), "event")
        print(f"without {r}: leads {e[e.index < 0].round(2).to_dict()}")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why compare each lead year with the year before it, not with the base year?
#    <details><summary>Answer</summary>Short differences test each pre-period step on its own, so a dip in one year shows in that year instead of being spread over all leads.</details>
# 2. The 2024 cohort's lead in 2023 is about -1.8. What happens if you ignore it?
#    <details><summary>Answer</summary>2023 becomes the base year of that cohort; the dip makes every later change look larger, so the effect is overstated.</details>
# 3. Why not read leads from a two-way fixed effects regression with lead and lag dummies?
#    <details><summary>Answer</summary>With staggered adoption and effects that grow, its coefficients mix effects of other cohorts and periods (Sun and Abraham 2021); leads can look non-zero, or flat, for the wrong reason.</details>
#
# ## Carry forward
#
# Lab 3.3 sets this estimator, with one year of anticipation, against two-way fixed effects.
