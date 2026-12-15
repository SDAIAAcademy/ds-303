# %% [markdown]
# # Lab 1.2 · Every path from training to employment
#
# Day 1 · Session 2 (Causal graphs) · 25 min.
#
# The evaluation unit of the case organisation, a public employment agency, described the training track in a short note and drew its causal graph in `data/dags.json`. You draft the graph yourself from the note, compare your draft with the unit's, then list every path between `trained` and `employed_12m`, label each path causal or backdoor, and mark which ones carry association when nothing is adjusted. Lab 1.3 uses the same graph to choose what to adjust for.
#
# **AI policy.** AI-off: graphs and paths are done without an assistant.
#
# **Reference state.** `data/dags.json`, loaded fresh: tasks 2 to 5 use the unit's graph whatever your draft holds. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Draft the training graph from the unit's note and compare it with the unit's (8')
# - [ ] 2 · List every path between training and employment (3')
# - [ ] 3 · Label each path causal or backdoor (6')
# - [ ] 4 · Mark which paths are open with nothing adjusted (5')
# - [ ] 5 · Explain two paths in words (3')
# - [ ] ✱ Stretch · Add an arrow you believe is missing and see which paths change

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
import pandas as pd
import employment as U
U.style()
print("mode:", U.MODE)

# %% [markdown]
# ## 1 · Draft the graph, then compare (8')
#
# Every arrow is an assumption: "this variable can change that one". Every missing arrow is a stronger assumption: "it cannot".
#
# The evaluation unit's note on the training track:
#
# - Age, sex, education, months unemployed and prior wage each affect whether a seeker trains, whether they find work within 12 months, and the need score the agency computes from them.
# - Education also affects prior wage.
# - The region affects whether a seeker trains; it affects employment only through the regional unemployment rate.
# - Distance to a training centre affects only whether a seeker trains.
# - The need score decides the offer, and the offer affects whether a seeker trains.
# - Training affects employment directly and through the number of interviews in the first six months; prior wage also affects interviews.
# - Training and employment both affect whether a seeker answers the follow-up survey.
#
# Variable names: `age`, `sex`, `education`, `months_unemployed`, `prior_wage`, `region`, `region_unemployment`, `distance_km`, `need_score`, `offered`, `trained`, `interviews_6m`, `employed_12m`, `survey_responded`.
#
# ✏️ **Exercise** · Write `my_edges()`: the note's arrows as `(cause, effect)` pairs. A loop over the five covariates saves typing.

# %%
def my_edges():
    # BEGIN SOLUTION
    E = []
    for c in ["age", "sex", "education", "months_unemployed", "prior_wage"]:
        E += [(c, "trained"), (c, "employed_12m"), (c, "need_score")]
    E += [("education", "prior_wage"),
          ("region", "trained"), ("region", "region_unemployment"), ("region_unemployment", "employed_12m"),
          ("distance_km", "trained"),
          ("need_score", "offered"), ("offered", "trained"),
          ("trained", "employed_12m"), ("trained", "interviews_6m"), ("interviews_6m", "employed_12m"),
          ("prior_wage", "interviews_6m"),
          ("trained", "survey_responded"), ("employed_12m", "survey_responded")]
    return E
    # END SOLUTION


# %%
# Compare your draft with the unit's graph; tasks 2 to 5 use the unit's graph
g = U.dag("training")
X, Y = g.graph["treatment"], g.graph["outcome"]
print(g.graph["question"])
print(f"The unit's graph: {g.number_of_nodes()} variables, {g.number_of_edges()} arrows")
try:
    mine = {tuple(e) for e in my_edges()}
    missing, extra = sorted(set(g.edges()) - mine), sorted(mine - set(g.edges()))
    print(f"Your draft: {len(mine)} arrows; missing {missing or 'none'}; not in the unit's graph {extra or 'none'}")
    U.check(not missing and not extra, "your draft has the same arrows as the unit's graph")
except NotImplementedError:
    print("↪ draft not written yet: carrying on with the unit's graph")
fig, ax = plt.subplots(figsize=(12, 6.5))
U.draw(g, ax=ax)
U.show(fig, "d1_2", "training_graph")

# %% [markdown]
# **Look at** any arrow you missed or added. Each one is a claim about the programme: say whether the note supports it before you move on.
#
# ## 2 · Every path (3')
#
# A path is any route between the two variables along arrows, in either direction, that visits no variable twice. `U.paths` lists them; `U.arrows` writes one with its arrows.

# %%
P = U.paths(g, X, Y)
print(len(P), "paths; the five shortest:")
for p in sorted(P, key=len)[:5]:
    print("  ", U.arrows(g, p))
U.check(len(P) == 70, "70 paths between trained and employed_12m")

# %% [markdown]
# ## 3 · Causal or backdoor (6')
#
# - **causal**: every arrow points away from `trained`, towards the outcome. These carry the effect.
# - **backdoor**: the first arrow points *into* `trained`. These carry association from common causes.
# - **other**: the path leaves `trained` along an arrow but turns against the arrows later, at a variable that two arrows point into (for example `survey_responded`, which both training and employment cause).
#
# ✏️ **Exercise** · Write `kind(path)` with `g.has_edge(a, b)` (true when the arrow goes a → b).

# %%
def kind(path):
    # BEGIN SOLUTION
    steps = list(zip(path, path[1:]))
    if all(g.has_edge(a, b) for a, b in steps):
        return "causal"
    if g.has_edge(path[1], path[0]):
        return "backdoor"
    return "other"
    # END SOLUTION


# %%
# Check, with a safety net
names = [U.arrows(g, p) for p in P]
try:
    kinds = [kind(p) for p in P]
except NotImplementedError:
    ref = U.reference("d1_2", "kinds")           # stored by path, so the order of P does not matter
    kinds = [ref[n] for n in names]
U.keep("d1_2", "kinds", dict(zip(names, kinds)))
table = pd.DataFrame({"path": names, "kind": kinds, "length": [len(p) - 1 for p in P]})
print(table["kind"].value_counts().to_string())
U.check(sorted(table.loc[table.kind == "causal", "path"]) ==
        ["trained -> employed_12m", "trained -> interviews_6m -> employed_12m"], "two causal paths: direct and through interviews")
other = [p for p, k in zip(P, kinds) if k == "other"]
U.check(all(set(U.colliders_on(g, p)) & {"interviews_6m", "survey_responded"} for p in other),
        f"the {len(other)} other paths all turn at interviews_6m or survey_responded")

# %% [markdown]
# ## 4 · Open or blocked, with nothing adjusted (5')
#
# With nothing adjusted, a path is **open** unless it passes through a **collider**: a variable where both arrows on the path point in (→ c ←). `U.colliders_on(g, path)` lists them.
#
# ✏️ **Exercise** · Write `is_open(path)` for the case where nothing is adjusted.

# %%
def is_open(path):
    # BEGIN SOLUTION
    return len(U.colliders_on(g, path)) == 0
    # END SOLUTION


# %%
try:
    table["open"] = [is_open(p) for p in P]
except NotImplementedError:
    ref = U.reference("d1_2", "open")
    table["open"] = [ref[n] for n in names]
U.keep("d1_2", "open", dict(zip(names, table["open"].tolist())))
print(pd.crosstab(table["kind"], table["open"]).to_string())
blocked = table[~table["open"]]
blockers = pd.Series([c for p in P for c in U.colliders_on(g, p)]).value_counts()
print(f"\n{len(blocked)} blocked paths; how often each collider blocks one:", blockers.to_dict())
for p in [p for p in P if U.colliders_on(g, p)][:3]:
    print("  ", U.arrows(g, p), "  collider:", ", ".join(U.colliders_on(g, p)))
U.check(table.loc[table.kind == "backdoor", "open"].sum() == 19, "19 backdoor paths are open: the naive comparison is confounded")
U.check(not table.loc[table.kind == "other", "open"].any(), "every other path is blocked, until someone adjusts for its collider")

# %% [markdown]
# **Look at** the blocked backdoor paths. Most pass through `need_score`, which several variables cause. Adjusting for `need_score` would open them: keep that in mind for Lab 1.3.

# %% [markdown]
# ## 5 · Two paths in words (3')
#
# ✏️ **Exercise** · Explain, in a sentence each, the open backdoor path `trained <- months_unemployed -> employed_12m` and the path through `survey_responded`.

# %%
def words():
    # BEGIN SOLUTION
    return {
        "months_unemployed": "Long-unemployed seekers take the training more often and find work less often, so months unemployed makes training look worse than it is unless it is adjusted for.",
        "survey_responded": "Both training and finding a job make a seeker more likely to answer the follow-up survey; the path is closed now, but analysing only those who replied would open it.",
    }
    # END SOLUTION


try:
    w = words()
except NotImplementedError:
    w = U.reference("d1_2", "words")
U.keep("d1_2", "words", w)
for k, v in w.items():
    print(f"{k}: {v}")
U.check(len(w) == 2 and all(len(v) > 40 for v in w.values()), "two explanations written")

# %% [markdown]
# ## ✱ Stretch · An arrow you believe is missing
#
# Add one arrow you think the unit forgot (for example `region -> employed_12m`: regional labour markets differ beyond their unemployment rate) and count again.

# %%
def stretch():
    # BEGIN SOLUTION
    g2 = g.copy()
    g2.add_edge("region", "employed_12m")
    P2 = U.paths(g2, X, Y)
    new = [U.arrows(g2, p) for p in P2 if U.arrows(g2, p) not in set(table["path"])]
    print(f"{len(P2)} paths after adding region -> employed_12m; new ones include:")
    for p in new[:3]:
        print("  ", p)
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why is `trained -> interviews_6m -> employed_12m` part of the effect, not a bias?
#    <details><summary>Answer</summary>It is a causal path: training raises interviews, which raise employment. The effect the director asked about includes it.</details>
# 2. Name a variable that blocks paths now but would open them if adjusted for.
#    <details><summary>Answer</summary>`survey_responded` (both arrows point in from training and employment) or `need_score` (caused by several covariates).</details>
# 3. The graph has no arrow from `distance_km` to `employed_12m`. What does that missing arrow claim?
#    <details><summary>Answer</summary>That distance to a centre changes employment only through training. If it is wrong, distance becomes a confounder.</details>
#
# ## Carry forward
#
# Lab 1.3 tests adjustment sets on this graph and on two others. The path table is saved nowhere: the graph file is the reference state.
