# %% [markdown]
# # Lab 1.3 · Adjustment sets and two traps
#
# Day 1 · Session 3 (What to adjust for) · 25 min.
#
# Three programme questions, three graphs: the training track, the wage subsidy and the graduate apprenticeship. You write the backdoor test, derive the smallest valid adjustment sets for each question, and find the two seeded traps among the training question's candidate variables: a collider and a bad control. Each exclusion gets a reason in one sentence. This is the evidence of course outcome LO1.
#
# **AI policy.** AI-off: adjustment sets are derived without an assistant.
#
# **Reference state.** `data/dags.json`, loaded fresh. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Write the backdoor test (7')
# - [ ] 2 · Test five candidate sets for the training question (5')
# - [ ] 3 · Find the minimal sets for the three questions (6')
# - [ ] 4 · Name the collider and the bad control, with reasons (4')
# - [ ] 5 · Check against the reference sets (3')
# - [ ] ✱ Stretch · Show that adjusting for distance to a centre is valid but needless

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

import itertools
import networkx as nx
import pandas as pd
import employment as U
print("mode:", U.MODE)

graphs = {name: U.dag(name) for name in ["training", "subsidy", "apprenticeship"]}
for name, g in graphs.items():
    print(f"{name}: {g.graph['question']}  ({g.number_of_nodes()} variables)")

# %% [markdown]
# ## 1 · The backdoor test (7')
#
# A set Z is a valid adjustment set for the effect of X on Y when:
#
# 1. no variable in Z is a **descendant** of X (`nx.descendants(g, X)`), and
# 2. Z **blocks every backdoor path**: in the graph with the arrows *out of* X removed, Z d-separates X and Y (`U.d_separated(g_cut, X, Y, Z)`).
#
# ✏️ **Exercise** · Write `backdoor_ok(g, X, Y, Z)`.

# %%
def backdoor_ok(g, X, Y, Z):
    # BEGIN SOLUTION
    Z = set(Z)
    if Z & nx.descendants(g, X):
        return False
    g_cut = g.copy()
    g_cut.remove_edges_from(list(g.out_edges(X)))
    return U.d_separated(g_cut, X, Y, Z)
    # END SOLUTION


# %%
# Check, with a safety net: the course's reference test
g = graphs["training"]
X, Y = "trained", "employed_12m"
try:
    backdoor_ok(g, X, Y, set())
    test = backdoor_ok
except NotImplementedError:
    print("↪ using the course's reference test U.backdoor: finish the exercise to use yours")
    test = U.backdoor
U.check(test(g, X, Y, set()) is False, "nothing adjusted: not valid")

# %% [markdown]
# ## 2 · Five candidate sets for the training question (5')
#
# Predict each verdict before you run the cell.

# %%
SIX = {"age", "sex", "education", "months_unemployed", "prior_wage", "region"}
candidates = {
    "A · nothing": set(),
    "B · the six covariates": SIX,
    "C · six + interviews_6m": SIX | {"interviews_6m"},
    "D · six + survey_responded": SIX | {"survey_responded"},
    "E · region swapped for region_unemployment": (SIX - {"region"}) | {"region_unemployment"},
}
verdicts = {k: test(g, X, Y, Z) for k, Z in candidates.items()}
for k, v in verdicts.items():
    print(f"{'valid  ' if v else 'invalid'}  {k}")
U.check([verdicts[k] for k in candidates] == [False, True, False, False, True], "A no, B yes, C no, D no, E yes")

# %% [markdown]
# ## 3 · The minimal sets of the three questions (6')
#
# A valid set is **minimal** when no smaller part of it is valid. Search the candidate variables of each graph, smallest sets first.
#
# ✏️ **Exercise** · Write `minimal_sets(g)`: every valid set of candidates (`g.graph["candidates"]`) that contains no smaller valid set.

# %%
def minimal_sets(g):
    # BEGIN SOLUTION
    X, Y, cand = g.graph["treatment"], g.graph["outcome"], g.graph["candidates"]
    found = []
    for k in range(len(cand) + 1):
        for Z in itertools.combinations(sorted(cand), k):
            Z = set(Z)
            if any(f <= Z for f in found):
                continue
            if test(g, X, Y, Z):
                found.append(Z)
    return found
    # END SOLUTION


# %%
try:
    minimal = {name: minimal_sets(gr) for name, gr in graphs.items()}
except NotImplementedError:
    minimal = {k: [set(z) for z in v] for k, v in U.reference("d1_3", "minimal").items()}
U.keep("d1_3", "minimal", {k: [sorted(z) for z in v] for k, v in minimal.items()})
for name, sets in minimal.items():
    print(name)
    for z in sets:
        print("   {" + ", ".join(sorted(z)) + "}")

# %% [markdown]
# **Look at** the training question: two minimal sets, which differ only in `region` against `region_unemployment`. Either blocks the path through the region. Which would you rather measure well?

# %% [markdown]
# ## 4 · The collider and the bad control (4')
#
# Two candidate variables of the training question are planted traps. One is a **collider**; the other is a **bad control**: a variable that training itself changes.
#
# ✏️ **Exercise** · Fill `excluded`: each variable you would never adjust for, with a one-sentence reason. Include both traps, and the variables that are valid to add but needless.

# %%
def excluded():
    # BEGIN SOLUTION
    return {
        "survey_responded": "collider: training and employment both raise the chance of answering, so adjusting for it (or analysing responders only) opens a non-causal path",
        "interviews_6m": "bad control: a mediator that training changes; adjusting removes the part of the effect that runs through interviews",
        "need_score": "not a confounder once its causes are adjusted for; it drives training only through the offer, and it is a collider of age, education, sex, months and wage",
        "offered": "affects employment only through training; adjusting adds variance and no protection",
        "distance_km": "affects employment only through training (an instrument); valid to add but needless, and harmful if hidden confounding exists",
    }
    # END SOLUTION


try:
    excl = excluded()
except NotImplementedError:
    excl = U.reference("d1_3", "excluded")
U.keep("d1_3", "excluded", excl)
for k, v in excl.items():
    print(f"{k}: {v}")
U.check({"survey_responded", "interviews_6m"} <= set(excl), "both traps are excluded")
U.check(all(len(v) > 30 for v in excl.values()), "every exclusion has a reason")

# %% [markdown]
# ## 5 · Against the reference (3')

# %%
REFERENCE = {
    "training": [SIX, (SIX - {"region"}) | {"region_unemployment"}],
    "subsidy": [{"unemployment_before", "employer_base"}],
    "apprenticeship": [{"university_places", "industry_mix"}],
}
for name, ref in REFERENCE.items():
    mine = sorted(sorted(z) for z in minimal[name])
    U.check(mine == sorted(sorted(z) for z in ref), f"{name}: minimal sets match the reference")
BAD = {"subsidy": {"subsidised_hires": "mediator", "media_coverage": "collider"},
       "apprenticeship": {"employer_signups": "mediator", "graduates_staying": "collider"}}
print("\nthe traps in the other two graphs:", BAD)

# %% [markdown]
# ## ✱ Stretch · Valid but needless
#
# Show that adding `distance_km` to set B keeps it valid. Then say in one sentence why the course still leaves it out of the propensity model of Lab 2.1.

# %%
def stretch():
    # BEGIN SOLUTION
    ok = test(g, X, Y, SIX | {"distance_km"})
    print("six covariates + distance_km valid:", ok)
    print("It is valid, but distance predicts training and not employment: it widens the spread of propensity scores, "
          "shrinks overlap and adds variance for no reduction in bias.")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Set C adds `interviews_6m` to a valid set and becomes invalid. Which condition of the backdoor test does it break?
#    <details><summary>Answer</summary>The first: interviews are a descendant of training. Adjusting for them blocks part of the effect itself.</details>
# 2. A colleague analyses only job seekers who answered the follow-up survey, "because their data are complete". What happens?
#    <details><summary>Answer</summary>Restricting to responders conditions on a collider of training and employment, which opens a non-causal path and biases the estimate (Lab 1.4 measures by how much).</details>
# 3. Why is `need_score` not in any minimal set, though it predicts training strongly?
#    <details><summary>Answer</summary>Its only route to employment is through the offer and training; once its causes are adjusted for, it adds nothing, and on its own it is a collider of those causes.</details>
#
# ## Carry forward
#
# Day 2 adjusts for set B: `U.COVARIATES` in `employment.py` holds the same six variables, with `prior_wage_k` as the column name.
