# %% [markdown]
# # Lab 1.1 · Three requests as estimands
#
# Day 1 · Session 1 (From a question to an estimand) · 25 min.
#
# You are an evaluation analyst at a public employment agency (the case organisation). The director of programme evaluation has sent three requests. Before anyone opens a model you write each one as an estimand: who, which contrast, which outcome, by when, summarised how, and which kind of effect that makes it. Then you check the kind against the key and write down what the agency's data cannot show without an assumption.
#
# **AI policy.** AI-tutor: an assistant may explain a term; it does not write your estimands.
#
# **Reference state.** `data/requests.json` and the data inventory printed below. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Read the three requests and the data inventory (4')
# - [ ] 2 · Write request R1 as an estimand (6')
# - [ ] 3 · Write request R2 as an estimand (5')
# - [ ] 4 · Write request R3 as an estimand (5')
# - [ ] 5 · Check against the key and name what the data lack (5')
# - [ ] ✱ Stretch · Write a request from your own work as an estimand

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

import pandas as pd
import employment as U
print("mode:", U.MODE)

# %% [markdown]
# ## 1 · The requests and the data inventory (4')
#
# Read the three requests. Then read what the agency holds: an estimand may ask for something no file contains, and that is worth knowing now.

# %%
for r in U.requests():
    print(f"{r['id']}: {r['text']}\n")

rec, pan, grad = U.records(), U.panel(), U.graduates()
inventory = pd.DataFrame([
    {"file": "records.csv", "rows": len(rec), "unit": "job seeker, 2024 and 2025 intakes",
     "holds": "covariates, need score, offer, training, interviews, survey reply, employed within 12 months"},
    {"file": "panel.csv", "rows": len(pan), "unit": "region and year, 2018 to 2026",
     "holds": "wage subsidy adoption year (0 = never), placement rate overall and by sex"},
    {"file": "graduates_q.csv", "rows": len(grad), "unit": "region and quarter, 2018 to 2026",
     "holds": "graduate employment rate"},
])
print(inventory.to_string(index=False))
print("\nregions without the subsidy by 2026:", sorted(pan.loc[pan["adopt_year"] == 0, "region"].unique()))

# %% [markdown]
# **Potential outcomes in one table.** Six imaginary job seekers, with both outcomes visible: something no real file ever shows. `y1` is employment if trained, `y0` if not.

# %%
toy = pd.DataFrame({"seeker": list("ABCDEF"), "trained": [1, 1, 0, 0, 0, 1],
                    "y1": [1, 1, 1, 0, 1, 0], "y0": [0, 0, 1, 0, 1, 0]})
toy["effect"] = toy["y1"] - toy["y0"]
print(toy.to_string(index=False))
print(f"ATE {toy['effect'].mean():.2f} · ATT {toy.loc[toy.trained == 1, 'effect'].mean():.2f} · "
      f"ATU {toy.loc[toy.trained == 0, 'effect'].mean():.2f}")
toy["observed"] = toy["y1"].where(toy["trained"] == 1, toy["y0"])
naive = toy.loc[toy.trained == 1, "observed"].mean() - toy.loc[toy.trained == 0, "observed"].mean()
print(f"what the data show: trained {toy.loc[toy.trained == 1, 'observed'].mean():.2f} employed, untrained "
      f"{toy.loc[toy.trained == 0, 'observed'].mean():.2f}; the naive difference is {naive:.2f}")

# %% [markdown]
# ## 2 to 4 · Each request as an estimand (16')
#
# An estimand card has seven fields:
#
# | Field | What it holds |
# |---|---|
# | `population` | the units the answer is about, with their time frame |
# | `treatment` | what the treated units received |
# | `comparison` | what they are compared with: the potential outcome without it |
# | `outcome` | the measured outcome, with its unit |
# | `time` | when the outcome is measured |
# | `summary` | how unit-level differences are summarised (a difference in proportions, in percentage points) |
# | `effect` | one of the kinds in `EFFECTS` below |
#
# ✏️ **Exercise** · Fill one card per request. Write plain sentences; the check reads only `effect` against the key and that no field is empty.

# %%
EFFECTS = ["ATE", "ATT", "ATU", "ITT at the cut-off", "LATE at the cut-off", "not causal"]
FIELDS = ["population", "treatment", "comparison", "outcome", "time", "summary", "effect"]


def estimand_r1():
    # BEGIN SOLUTION
    return {"population": "job seekers of the 2024 and 2025 intakes who took the training track",
            "treatment": "the training track",
            "comparison": "the same job seekers had they not taken it",
            "outcome": "employed (yes or no)",
            "time": "within 12 months of registration",
            "summary": "difference in the share employed, in percentage points",
            "effect": "ATT"}
    # END SOLUTION


def estimand_r2():
    # BEGIN SOLUTION
    return {"population": "the three regions without the subsidy: regions R11, R12 and R13",
            "treatment": "the wage subsidy from next year",
            "comparison": "the same regions without it",
            "outcome": "placement rate of registered job seekers, in %",
            "time": "in the years after adoption, year by year",
            "summary": "difference in the regional placement rate, in points, averaged over the three regions",
            "effect": "ATU"}
    # END SOLUTION


def estimand_r3():
    # BEGIN SOLUTION
    return {"population": "job seekers whose need score is at the line of 60",
            "treatment": "an offer of the training track",
            "comparison": "no offer",
            "outcome": "employed (yes or no)",
            "time": "within 12 months of registration",
            "summary": "difference in the share employed, in percentage points",
            "effect": "ITT at the cut-off"}
    # END SOLUTION


# %%
# Check, with a safety net: the cells below still run when the exercise is not done yet
cards = {}
for rid, fn in [("R1", estimand_r1), ("R2", estimand_r2), ("R3", estimand_r3)]:
    try:
        cards[rid] = fn()
    except NotImplementedError:
        cards[rid] = U.reference("d1_1", rid)
    U.keep("d1_1", rid, cards[rid])
for rid, card in cards.items():
    U.check(all(str(card.get(f, "")).strip() for f in FIELDS), f"{rid}: every field is filled")
    U.check(card["effect"] in EFFECTS, f"{rid}: the effect is one of the listed kinds")
print(pd.DataFrame(cards).loc[FIELDS].to_string())

# %% [markdown]
# ## 5 · The key, and what the data lack (5')
#
# The key gives the kind of effect only. Your wording of the other fields can differ and still be right. Then, for each request, write one sentence on what no file shows directly: the outcome nobody observed, and the assumption that stands in for it.

# %%
KEY = {"R1": "ATT", "R2": "ATU", "R3": "ITT at the cut-off"}
for rid, kind in KEY.items():
    U.check(cards[rid]["effect"] == kind, f"{rid}: {kind}")


def missing():
    # BEGIN SOLUTION
    return {"R1": "Nobody sees a trained seeker's employment without the training; the untrained stand in for it only after adjusting for what drove take-up.",
            "R2": "The three regions have never had the subsidy; their effect is borrowed from regions that did, which assumes the effect travels.",
            "R3": "Only seekers near 60 are comparable across the line; the answer says nothing about moving the line to 55 without extrapolating."}
    # END SOLUTION


try:
    lack = missing()
except NotImplementedError:
    lack = U.reference("d1_1", "lack")
U.keep("d1_1", "lack", lack)
for rid, text in lack.items():
    print(f"{rid}: {text}")
U.check(len(lack) == 3 and all(len(t) > 30 for t in lack.values()), "one sentence for each request")

# %% [markdown]
# ## ✱ Stretch · Your own request
#
# Write a request from your own work as a card with the same seven fields. Which kind of effect is it, and which file at your organisation would hold the outcome?

# %%
def stretch():
    # BEGIN SOLUTION
    return {"population": "customers who renewed online in 2025", "treatment": "the reminder text",
            "comparison": "no reminder", "outcome": "renewal (yes or no)", "time": "within 30 days",
            "summary": "difference in the renewal share, in points", "effect": "ATT"}
    # END SOLUTION


try:
    print(stretch())
except NotImplementedError:
    print("✱ stretch not done")

# %%
t = U.truth()["training"]
print(f"Kept for later: the generator's true effects of training are ATE {U.pp(t['ate'])}, "
      f"ATT {U.pp(t['att'])}, ATU {U.pp(t['atu'])}. Day 2 estimates them; they differ because the effect "
      "varies with months unemployed and the trained are not a random draw.")

# %% [markdown]
# ## Checkpoint
#
# 1. Why is R1 an effect on the treated and not an average effect?
#    <details><summary>Answer</summary>It asks about the job seekers who took the training. They differ from those who did not (longer unemployment, lower prior wages), and the effect varies with those traits, so the two averages differ.</details>
# 2. The director says: "Just compare the employment rates of trained and untrained seekers." Which part of the estimand does that comparison get wrong?
#    <details><summary>Answer</summary>The comparison. It puts the untrained in place of the trained seekers' own outcome without training, which holds only if the two groups would have fared the same untrained.</details>
# 3. R3 is answered at the line of 60. Why does that not tell the director what moving the line to 55 would do?
#    <details><summary>Answer</summary>The design compares seekers just either side of 60. Seekers at 55 differ, and the effect of the offer may differ for them; answering for them needs an assumption about how the effect changes with the score.</details>
#
# ## Carry forward
#
# The R1 card is the question of Day 2. Lab 1.2 draws the graph that says what R1's comparison must adjust for.
