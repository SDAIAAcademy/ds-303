# %% [markdown]
# # Lab 4.4 · A design memo and the capstone question
#
# Day 4 · Session 4 (Choosing a design) · 25 min.
#
# The director's new question: from July 2025 the case organisation, a public employment agency, paid a remote-work stipend to women job seekers in three regions, Sidr, Thamad and Batin. Did it raise women's employment there? You get a data inventory and the access limits the data governance officer has set. You choose a strategy against at least two alternatives, run one falsification test on the data you are allowed, and write the design memo: estimand, strategy, key assumption, falsification tests and the data rules. Then you choose your capstone brief. The memo is the evidence of course outcome LO5.
#
# **AI policy.** AI-off for the choice of design and the memo; AI-tutor for the code of the falsification test.
#
# **Reference state.** `data/stipend_panel.csv` and the inventory below. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Read the question, the data inventory and the access limits (4')
# - [ ] 2 · Choose a strategy against two alternatives (6')
# - [ ] 3 · Run one falsification test on the supplied data (7')
# - [ ] 4 · Write the memo: estimand, assumption, data rules (5')
# - [ ] 5 · Choose the capstone brief (3')
# - [ ] ✱ Stretch · A second falsification test with men as a placebo group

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

import json
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import employment as U
print("mode:", U.MODE)

st = U.stipend()
st["date"] = pd.PeriodIndex(st["month"], freq="M")
REACHED = ["Sidr", "Thamad", "Batin"]

# %% [markdown]
# ## 1 · Question, inventory, limits (4')

# %%
INVENTORY = pd.DataFrame([
    {"source": "stipend_panel.csv", "level": "region x month x sex, Jan 2023 to Jun 2026", "access": "granted: aggregates only"},
    {"source": "stipend payments by person", "level": "woman x month", "access": "refused: personal data; a data-sharing agreement is pending"},
    {"source": "household survey of remote work", "level": "household, 2024 only", "access": "granted, but before the stipend"},
    {"source": "stipend eligibility rule", "level": "text", "access": "granted: every registered woman in the three regions, no score or cut-off"},
])
print(INVENTORY.to_string(index=False))
print(f"\n{st.region.nunique()} regions, {st.month.nunique()} months, groups: {sorted(st.group.unique())}")

# %% [markdown]
# ## 2 · A strategy against two alternatives (6')
#
# ✏️ **Exercise** · Fill `choice`: the strategy you choose and why, and at least two alternatives with the reason each is rejected (or kept as a check). Use what the inventory allows.

# %%
def choice():
    # BEGIN SOLUTION
    return {
        "chosen": "Difference-in-differences: women in the three stipend regions against women in the ten others, monthly, before and after July 2025, errors clustered by region.",
        "why": "The stipend started at one date in three regions, the aggregates cover 30 months before it, and nothing else in the inventory is allowed at person level.",
        "alternatives": {
            "matching or weighting on individuals": "rejected: needs person-level records, which the access limits refuse; and take-up is not the question.",
            "regression discontinuity": "rejected: eligibility has no score or cut-off.",
            "synthetic control for each region": "kept as a check: three treated regions and ten donors with 30 months before.",
            "triple difference with men": "kept as a check: men in the same regions absorb regional shocks, if the stipend did not affect them.",
        },
    }
    # END SOLUTION


try:
    ch = choice()
except NotImplementedError:
    ch = U.reference("d4_4", "choice")
U.keep("d4_4", "choice", ch)
print(json.dumps(ch, indent=1))
U.check(len(ch["alternatives"]) >= 2, "at least two alternatives, each with a reason")

# %% [markdown]
# ## 3 · A falsification test (7')
#
# A design that finds an effect where none can exist is not credible. Use only the months before the stipend and pretend it started in July 2024. The estimate should be near zero.
#
# ✏️ **Exercise** · Return the placebo difference-in-differences for women, with errors clustered by region: women in the three regions against women elsewhere, months before July 2025 only, "after" from July 2024.

# %%
def fake_start(st, start="2024-07"):
    # BEGIN SOLUTION
    w = st[(st.group == "women") & (st.date < pd.Period("2025-07", "M"))].copy()
    w["treated"] = w["region"].isin(REACHED).astype(int)
    w["after"] = (w["date"] >= pd.Period(start, "M")).astype(int)
    fit = smf.ols("employment_rate ~ treated:after + C(region) + C(month)", w).fit(
        cov_type="cluster", cov_kwds={"groups": w["region"].astype("category").cat.codes})
    return float(fit.params["treated:after"]), float(fit.bse["treated:after"])
    # END SOLUTION


try:
    fb, fse = fake_start(st)
except NotImplementedError:
    fb, fse = U.reference("d4_4", "fake")
U.keep("d4_4", "fake", [fb, fse])
print(f"placebo start July 2024: {fb:+.2f} points (clustered standard error {fse:.2f})")
U.check(abs(fb) < 2 * fse + 0.3, "no effect where none can exist")

# %% [markdown]
# **Look at** what this test can and cannot do. It shows the two groups of regions moved together before the stipend; it says nothing about a shock that hit the three regions in July 2025 as well.

# %% [markdown]
# ## 4 · The memo (5')
#
# ✏️ **Exercise** · Write the memo in the fields below. The data-rules field names the conditions under which administrative data may be used, as the national references set them: the Personal Data Protection Law, the General Rules for Secondary Use of Data and the Data Sharing Policy.

# %%
FIELDS = ["question", "estimand", "strategy", "alternatives", "key_assumption", "falsification_tests", "data_rules", "who_it_speaks_for"]


def memo():
    # BEGIN SOLUTION
    return {
        "question": "Did the remote-work stipend raise women's employment in Sidr, Thamad and Batin?",
        "estimand": "Average effect on the treated: the monthly employment rate of registered women in the three regions from July 2025 to June 2026, against the same women without the stipend, in points.",
        "strategy": ch["chosen"],
        "alternatives": "; ".join(f"{k}: {v}" for k, v in ch["alternatives"].items()),
        "key_assumption": "Without the stipend, women's employment in the three regions would have moved in parallel with women's employment in the other ten regions.",
        "falsification_tests": f"A placebo start in July 2024 on pre-stipend months gives {fb:+.2f} points (SE {fse:.2f}); event-study leads by month; men in the same regions as a placebo group.",
        "data_rules": "Aggregates by region, month and sex only, under the agency's purpose for the stipend data; any person-level linking needs a data-sharing agreement and must meet the Personal Data Protection Law and the General Rules for Secondary Use of Data before it is used.",
        "who_it_speaks_for": "Registered women job seekers in three regions; not women outside the register, and not other regions without an assumption that the effect travels.",
    }
    # END SOLUTION


try:
    m = memo()
except NotImplementedError:
    m = U.reference("d4_4", "memo")
U.keep("d4_4", "memo", m)
U.check(all(str(m.get(f, "")).strip() for f in FIELDS), "every field of the memo is filled")
md = "# Design memo: the remote-work stipend\n\n" + "\n\n".join(f"**{k.replace('_', ' ').capitalize()}.** {v}" for k, v in m.items())
(U.artifacts("d4_4") / "design_memo.md").write_text(md + "\n", encoding="utf-8")
print(md)

# %% [markdown]
# ## 5 · Your capstone brief (3')
#
# Read `capstone/README.md`: three briefs on the agency's data, or a public dataset of your own choice cleared with the trainer. Pick one now; the memo you write for it is the first section of your capstone README.

# %%
BRIEFS = {"C1": "The wage subsidy and women's placement, by region (panel.csv)",
          "C2": "Caseworker follow-up calls (capstone/data/followup_calls.csv)",
          "C3": "The remote-work stipend, in full (stipend_panel.csv)",
          "own": "A public dataset of your choice, cleared with the trainer"}


def my_brief():
    # BEGIN SOLUTION
    return "C2"
    # END SOLUTION


try:
    brief = my_brief()
except NotImplementedError:
    brief = "not chosen yet"
print("capstone brief:", brief, "·", BRIEFS.get(brief, "choose one of " + ", ".join(BRIEFS)))

# %% [markdown]
# ## ✱ Stretch · Men as a placebo group
#
# The stipend was paid to women only. Run the same difference-in-differences for men, with the real start date. A clear effect on men would point to a regional shock, not the stipend.

# %%
def stretch():
    # BEGIN SOLUTION
    mdf = st[st.group == "men"].copy()
    mdf["treated"] = mdf["region"].isin(REACHED).astype(int)
    mdf["after"] = (mdf["date"] >= pd.Period("2025-07", "M")).astype(int)
    fit = smf.ols("employment_rate ~ treated:after + C(region) + C(month)", mdf).fit(
        cov_type="cluster", cov_kwds={"groups": mdf["region"].astype("category").cat.codes})
    print(f"men, real start: {fit.params['treated:after']:+.2f} points (SE {fit.bse['treated:after']:.2f})")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why is matching on individuals not an option here, even though it worked on Day 2?
#    <details><summary>Answer</summary>The access limits refuse person-level data, and the stipend reached every registered woman in three regions: there is no selection into take-up to adjust for, only a regional rollout.</details>
# 2. What does the placebo start in July 2024 test?
#    <details><summary>Answer</summary>Whether the design finds an "effect" before the stipend existed. Near zero supports parallel trends before; it cannot rule out a shock in July 2025.</details>
# 3. Why must the memo state the data rules?
#    <details><summary>Answer</summary>Programme data are collected for a purpose; using them for an evaluation, or linking them across agencies, has conditions under the national rules. A design that needs data you may not use is not a design.</details>
#
# ## Carry forward
#
# Your memo is saved to `artifacts/d4_4/design_memo.md`. The capstone starts from it.
