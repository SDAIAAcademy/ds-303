# %% [markdown]
# # Pre-work · Potential outcomes
#
# About two hours, before Day 1.
#
# Day 1 starts from one idea: every job seeker has two possible outcomes, one with the training and one without, and we only ever see one of them. This notebook builds that idea from a table of ten seekers, shows why a plain comparison of trained and untrained seekers mixes the effect with who chose to train, and shows why a coin flip removes the mix. It ends with the entry quiz. Work at your own pace; each exercise has a stored answer, so the notebook runs to the end even if you skip one.
#
# **AI policy.** Work without an assistant: the entry quiz asks the same things.
#
# **Reference state.** Nothing but this notebook and `employment.py`; the last part reads `data/records.csv` and `data/truth.json`.
#
# **Tasks**
# - [ ] 1 · Two outcomes per seeker, one observed
# - [ ] 2 · Three averages of the effect: ATE, ATT, ATU
# - [ ] 3 · The naive difference = the effect + selection bias
# - [ ] 4 · A coin flip removes the selection bias
# - [ ] 5 · The same gap in the agency's records
# - [ ] 6 · The entry quiz
# - [ ] ✱ Stretch · How large must a sample be to see the effect?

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
import employment as U
print("mode:", U.MODE)

# %% [markdown]
# ## 1 · Two outcomes per seeker, one observed
#
# Ten seekers of a public employment agency (the case organisation). `y0` is 1 if the seeker would find work within 12 months **without** the training, `y1` if they would **with** it. No real data set has both columns: this one is made up so you can see them. `trained` is what each seeker chose.

# %%
toy = pd.DataFrame({
    "seeker": list("ABCDEFGHIJ"),
    "y0":      [1, 1, 1, 0, 0, 0, 1, 0, 0, 0],
    "y1":      [1, 1, 1, 1, 0, 1, 1, 0, 1, 1],
    "trained": [0, 0, 0, 1, 1, 1, 0, 1, 1, 0],
})
print(toy.to_string(index=False))

# %% [markdown]
# ✏️ **Exercise** · Add two columns: `effect` (y1 − y0, each seeker's own effect) and `observed` (y1 for a trained seeker, y0 for the others). Return the table.

# %%
def observe(t):
    # BEGIN SOLUTION
    t = t.copy()
    t["effect"] = t["y1"] - t["y0"]
    t["observed"] = np.where(t["trained"] == 1, t["y1"], t["y0"])
    return t
    # END SOLUTION


try:
    toy = observe(toy)
except NotImplementedError:
    toy = toy.assign(**U.reference("p0", "observe"))
U.keep("p0", "observe", {"effect": toy["effect"].tolist(), "observed": toy["observed"].tolist()})
print(toy.to_string(index=False))
U.check(toy["effect"].sum() == 4 and toy["observed"].sum() == 7, "four seekers are helped; seven are observed in work")

# %% [markdown]
# **Look at.** For every seeker, one of `y0` and `y1` is never seen in real data. This is the *fundamental problem of causal inference*: an individual effect is never observed, so we estimate averages.

# %% [markdown]
# ## 2 · Three averages of the effect
#
# - **ATE**, the average treatment effect: the mean of `effect` over all ten seekers.
# - **ATT**, the average effect on the treated: the mean over those who trained.
# - **ATU**, the average effect on the untreated: the mean over those who did not.
#
# ✏️ **Exercise** · Return the three as a dict with keys `ate`, `att`, `atu`.

# %%
def averages(t):
    # BEGIN SOLUTION
    return {"ate": float(t["effect"].mean()),
            "att": float(t.loc[t.trained == 1, "effect"].mean()),
            "atu": float(t.loc[t.trained == 0, "effect"].mean())}
    # END SOLUTION


try:
    avg = averages(toy)
except NotImplementedError:
    avg = U.reference("p0", "averages")
U.keep("p0", "averages", avg)
print({k: round(v, 2) for k, v in avg.items()})
U.check(abs(avg["att"] - 0.6) < 1e-9 and abs(avg["atu"] - 0.2) < 1e-9, "ATT 0.6 and ATU 0.2")

# %% [markdown]
# **Read it.** The seekers who trained gain more from it (0.6) than those who did not (0.2). Which average a director needs depends on the decision: keep the programme for those who now choose it (ATT), or extend it to everyone (ATE). Day 1 calls this the *estimand*.

# %% [markdown]
# ## 3 · The naive difference = the effect + selection bias
#
# The only thing real data show is the mean observed outcome of the trained minus that of the untrained.
#
# ✏️ **Exercise** · Return the naive difference and the **selection bias**: the mean of `y0` among the trained minus the mean of `y0` among the untrained (how the two groups would differ with no training at all).

# %%
def naive_and_bias(t):
    # BEGIN SOLUTION
    tr, un = t[t.trained == 1], t[t.trained == 0]
    naive = tr["observed"].mean() - un["observed"].mean()
    bias = tr["y0"].mean() - un["y0"].mean()
    return float(naive), float(bias)
    # END SOLUTION


try:
    naive, bias = naive_and_bias(toy)
except NotImplementedError:
    naive, bias = U.reference("p0", "naive")
U.keep("p0", "naive", [naive, bias])
print(f"naive difference {naive:+.2f} = ATT {avg['att']:+.2f} + selection bias {bias:+.2f}")
U.check(abs(naive - (avg["att"] + bias)) < 1e-9, "naive = ATT + selection bias, exactly")

# %% [markdown]
# **Look at.** The naive difference is negative (-0.2) although the training helps the trained by 0.6. The seekers who chose training were those who would have struggled without it (their `y0` is lower), and that hides the effect. This identity holds in any data set; the selection bias is what every design in the course tries to remove.

# %% [markdown]
# ## 4 · A coin flip removes the selection bias
#
# Now a large population of 20,000 seekers whose weaker members choose training more often, as in the table. Compare the naive difference when seekers choose with the difference when a coin decides.
#
# ✏️ **Exercise** · Complete `simulate(assign)`: `assign` is `"choice"` or `"coin"`. With `"coin"`, every seeker trains with probability 0.5, whatever their `y0`. Return the naive difference of observed outcomes.

# %%
rng = U.rng(1)
N = 20_000
strength = rng.normal(0, 1, N)                       # unmeasured: how employable a seeker is
p0 = 1 / (1 + np.exp(-(0.2 + 1.2 * strength)))
y0 = rng.binomial(1, p0)
y1 = np.maximum(y0, rng.binomial(1, 0.20, N))         # the training helps 20% of those who would not find work
pop_att_true = float((y1 - y0).mean())


def simulate(assign, seed=2):
    r = U.rng(seed)
    if assign == "choice":
        t = r.binomial(1, 1 / (1 + np.exp(1.5 * strength)))   # weaker seekers choose training
    else:
        # BEGIN SOLUTION
        t = r.binomial(1, 0.5, N)
        # END SOLUTION
    y = np.where(t == 1, y1, y0)
    return float(y[t == 1].mean() - y[t == 0].mean())


ch = simulate("choice")
try:
    coin = simulate("coin")
except NotImplementedError:
    coin = U.reference("p0", "coin")
U.keep("p0", "coin", coin)
print(f"true average effect {U.pp(pop_att_true)}; naive with choice {U.pp(ch)}; with a coin {U.pp(coin)}")
U.check(ch < 0 < coin and abs(coin - pop_att_true) < 0.02, "the coin recovers the effect; choice hides it")

# %% [markdown]
# **Read it.** A coin makes the trained and the untrained alike in `y0` on average, so the selection bias is zero. The agency cannot flip coins after the fact; the course is about designs that come close with data that already exist.

# %% [markdown]
# ## 5 · The same gap in the agency's records
#
# The agency's records of 60,000 seekers are synthetic, and the generator stored the true effects. Compare the naive difference with them.

# %%
r = U.records()
naive_real = r.loc[r.trained == 1, "employed_12m"].mean() - r.loc[r.trained == 0, "employed_12m"].mean()
t = U.truth()["training"]
print(f"naive {U.pp(naive_real)} · true ATT {U.pp(t['att'])} · true ATE {U.pp(t['ate'])} · share trained {t['share_trained']:.1%}")
U.check(naive_real < 0 < t["att"], "the naive difference has the wrong sign")

# %% [markdown]
# **Look at.** The training raises the chance of work by about 11 points for those who took it, yet the trained look worse. Day 1 Session 4 shows why with the agency's own variables, and Day 2 recovers the effect.

# %% [markdown]
# ## 6 · The entry quiz
#
# A self-check, without marks. Answer on paper first, then open the answers. Day 1 begins with the same kind of questions.
#
# 1. A seeker's own training effect is never observed. Why?
#    <details><summary>Answer</summary>Only one of the two potential outcomes is seen: the one under the treatment the seeker actually received.</details>
# 2. In the table of ten, the ATT is 0.6 and the ATU 0.2. Which one answers "should we keep the training for those who now choose it"?
#    <details><summary>Answer</summary>The ATT: the effect on those who received it.</details>
# 3. Trained seekers find work less often than untrained ones. Can the training still help?
#    <details><summary>Answer</summary>Yes. If weaker seekers choose training, the selection bias (their lower outcomes without training) can outweigh the effect.</details>
# 4. Write the identity that links the naive difference, the ATT and the selection bias.
#    <details><summary>Answer</summary>Naive difference = ATT + (mean y0 of the trained − mean y0 of the untrained).</details>
# 5. Why does random assignment remove the selection bias?
#    <details><summary>Answer</summary>A coin decides independently of the potential outcomes, so the two groups have the same mean y0 on average.</details>
# 6. A colleague says "the effect of training on employment is 11 points". Name two things missing from that sentence.
#    <details><summary>Answer</summary>Any two of: for whom (the population), compared with what, by when (the time frame), in which units, and which average (ATE, ATT).</details>

# %% [markdown]
# ## ✱ Stretch · How large must a sample be?
#
# With a coin, how often does a sample of 200 seekers (100 per arm) show a positive difference? Repeat `simulate("coin")` on random subsets of size 200, 2,000 and 20,000 and compare the spread.

# %%
def stretch():
    # BEGIN SOLUTION
    r = U.rng(3)
    for n in [200, 2_000, 20_000]:
        diffs = []
        for _ in range(200):
            idx = r.choice(N, n, replace=False)
            t = r.binomial(1, 0.5, n)
            y = np.where(t == 1, y1[idx], y0[idx])
            diffs.append(y[t == 1].mean() - y[t == 0].mean())
        diffs = np.array(diffs)
        print(f"n = {n:>6,}: mean {U.pp(diffs.mean())}, spread (SD) {U.pp(diffs.std())}, positive {np.mean(diffs > 0):.0%}")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Carry forward
#
# Bring the identity of task 3 to Day 1. Run any lab's first cell once before the course to check your setup.
