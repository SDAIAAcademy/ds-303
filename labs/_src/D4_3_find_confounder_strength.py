# %% [markdown]
# # Lab 4.3 · How strong a hidden confounder must be
#
# Day 4 · Session 3 (Sensitivity to hidden confounding) · 25 min.
#
# Last year an analyst at the case organisation, a public employment agency, matched trained and untrained seekers of the 2025 intake and reported the training effect. The analyst had no education column: education records sit with another agency, and no data-sharing agreement was in place. Education raises both training and employment, so it is a confounder the estimate could not adjust for. You do not re-estimate; you ask how strong a confounder like that would have to be to erase the estimate, in two ways, and you say it in words a director can use.
#
# **AI policy.** AI-tutor: an assistant may explain a function or an error; it does not write the analysis.
#
# **Reference state.** `data/analyst_2025_pairs.csv` (the analyst's 1:1 matched pairs) and `data/analyst_2025.csv` (the analyst's file, no education). Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Re-read the analyst's estimate from the pairs (4')
# - [ ] 2 · Rosenbaum bounds and the gamma that erases significance (7')
# - [ ] 3 · The regression version and its robustness value (6')
# - [ ] 4 · Benchmark against months unemployed (5')
# - [ ] 5 · A sensitivity paragraph in plain language (3')
# - [ ] ✱ Stretch · Education arrives: measure its strength and compare it with the bound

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
import statsmodels.formula.api as smf
import employment as U
print("mode:", U.MODE)

pairs = U.analyst_pairs()
an = U.analyst()
print(f"{len(pairs):,} matched pairs; the analyst's file has {len(an):,} seekers and these columns:")
print(", ".join(an.columns))

# %% [markdown]
# ## 1 · The analyst's estimate (4')
#
# The pairs were matched exactly on region, sex, age band, months-unemployed band and prior-wage band. With a yes-or-no outcome, only **discordant** pairs (one employed, one not) carry information about the difference.

# %%
diff = pairs["treated_employed"] - pairs["control_employed"]
est = diff.mean()
t_only = int((diff == 1).sum())
c_only = int((diff == -1).sum())
print(f"estimate: {U.pp(est)} · discordant pairs: {t_only} where only the trained seeker found work, {c_only} where only the control did")
U.check(t_only > c_only, "more pairs favour the trained seeker")

# %% [markdown]
# ## 2 · Rosenbaum bounds (7')
#
# Inside a matched pair, a hidden confounder could make one seeker more likely to be trained than the other. Rosenbaum's **gamma** is how many times the odds of training may differ within a pair. At gamma = 1 there is no hidden bias; at gamma = 2 one seeker of a pair may have twice the odds. `U.rosenbaum_p(pairs, gamma)` gives the largest one-sided p-value McNemar's test can have at that gamma.
#
# ✏️ **Exercise** · Find the smallest gamma (in steps of 0.01 from 1) at which the p-value bound exceeds 0.05.

# %%
def gamma_star(pairs, alpha=0.05):
    # BEGIN SOLUTION
    for g in np.arange(1.0, 5.0, 0.01):
        if U.rosenbaum_p(pairs, g) > alpha:
            return round(float(g), 2)
    return None
    # END SOLUTION


try:
    gstar = gamma_star(pairs)
except NotImplementedError:
    gstar = U.reference("d4_3", "gamma")
U.keep("d4_3", "gamma", gstar)
for g in [1.0, 1.1, 1.2, gstar]:
    print(f"gamma {g:.2f}: p-value bound {U.rosenbaum_p(pairs, g):.4f}")
print(f"\nthe estimate stops being significant at gamma = {gstar}")
U.check(1.1 < gstar < 2.0, "a modest hidden bias erases the significance")

# %% [markdown]
# ## 3 · The regression version and its robustness value (6')
#
# The same question for a regression estimate (Cinelli and Hazlett 2020). Fit a linear probability model of employment on training and the analyst's covariates. The **robustness value** RV is a share of residual variance: a confounder that explains that share of both training and employment would bring the estimate to zero:
#
# `f = |t| / sqrt(dof)`, `RV = (sqrt(f**4 + 4 f**2) - f**2) / 2`
#
# ✏️ **Exercise** · Return the coefficient, its standard error, its t-value, the residual degrees of freedom and the RV.

# %%
FORMULA = ("employed_12m ~ trained + age + I(age**2) + C(sex) + months_unemployed + I(months_unemployed**2)"
           " + prior_wage_k + I(prior_wage_k == 0) + C(region)")


def regression_rv(an):
    # BEGIN SOLUTION
    fit = smf.ols(FORMULA, an).fit()
    b, se, t, dof = fit.params["trained"], fit.bse["trained"], fit.tvalues["trained"], int(fit.df_resid)
    f = abs(t) / np.sqrt(dof)
    rv = 0.5 * (np.sqrt(f ** 4 + 4 * f ** 2) - f ** 2)
    return float(b), float(se), float(t), dof, float(rv)
    # END SOLUTION


try:
    b, se, t, dof, rv = regression_rv(an)
except NotImplementedError:
    b, se, t, dof, rv = U.reference("d4_3", "rv")
U.keep("d4_3", "rv", [b, se, t, dof, rv])
print(f"regression estimate {U.pp(b)} (standard error {U.pp(se)}), t = {t:.1f}, dof = {dof:,}")
print(f"robustness value: {rv:.1%} of the residual variance of both training and employment")
U.check(abs(rv - U.robustness_value(t, dof)) < 1e-9, "matches the course's robustness value")

# %% [markdown]
# ## 4 · Benchmark: a confounder like months unemployed (5')
#
# A share of variance means little on its own. Compare it with a covariate everyone understands: how much of the remaining variation in training and in employment does **months unemployed** (both its terms) explain, given the rest? Its partial R2 is the share by which the residual sum of squares falls when its terms are added.

# %%
MONTHS = " + months_unemployed + I(months_unemployed**2)"
TREAT = FORMULA.replace("employed_12m ~ trained + ", "trained ~ ")


def partial(formula):
    """Partial R2 of the months terms in a model: the share of residual variation they explain."""
    with_m = smf.ols(formula, an).fit().ssr
    without = smf.ols(formula.replace(MONTHS, ""), an).fit().ssr
    return 1 - with_m / without


r2_y, r2_d = partial(FORMULA), partial(TREAT)
bound = U.bias_bound(se, dof, r2_y, r2_d)
print(f"months unemployed: partial R2 with employment {r2_y:.1%}, with training {r2_d:.1%}")
print(f"a confounder that strong could move the estimate by up to {U.pp(bound)}: from {U.pp(b)} to {U.pp(b - bound)}")
U.check(0 < b - bound < b / 2, "a confounder as strong as months unemployed would shrink the estimate by more than half, not erase it")

# %% [markdown]
# **Look at** where months unemployed sits against the RV. A confounder below the RV on both could not erase the estimate. When one share is above the RV and the other below, the RV alone does not decide; the bound printed above does. This uses the benchmark's strengths directly as the confounder's; `sensemakr` (R) does the formal version, which accounts for the benchmark being in the model.

# %% [markdown]
# ## 5 · In plain language (3')
#
# ✏️ **Exercise** · Write the sensitivity paragraph of the report: the estimate, the two numbers (gamma and RV), the benchmark, and what it would take to overturn the finding.

# %%
def paragraph():
    # BEGIN SOLUTION
    return (f"The analyst's matched estimate is {100 * est:.1f} percentage points. It would stop being statistically significant if an unmeasured trait could give one seeker of a pair {gstar:.2f} times the other's odds of being trained. "
            f"In the regression version, a confounder that explains about {100 * rv:.0f}% of the remaining variation in both training and employment would bring the effect to zero; "
            f"months unemployed, a strong measured driver of training, explains {100 * r2_d:.1f}% of training and {100 * r2_y:.1f}% of employment, and a hidden confounder that strong could move the estimate by at most {100 * bound:.1f} points. "
            "Education, which the file lacks, is the obvious candidate, and its strength should be checked before the estimate is used.")
    # END SOLUTION


try:
    text = paragraph()
except NotImplementedError:
    text = U.reference("d4_3", "text")
U.keep("d4_3", "text", text)
print(text)

# %% [markdown]
# ## ✱ Stretch · Education arrives
#
# Suppose the data-sharing agreement is signed. Join education from `records.csv`, measure its partial R2 with training and with employment, and compare with the RV. Then re-estimate with it.

# %%
def stretch():
    # BEGIN SOLUTION
    full = an.merge(U.records()[["seeker_id", "education"]], on="seeker_id")
    fy = smf.ols(FORMULA + " + C(education)", full).fit()
    fd = smf.ols(FORMULA.replace("employed_12m ~ trained + ", "trained ~ ") + " + C(education)", full).fit()
    base_y, base_d = smf.ols(FORMULA, full).fit(), smf.ols(FORMULA.replace("employed_12m ~ trained + ", "trained ~ "), full).fit()
    r2y = 1 - fy.ssr / base_y.ssr
    r2d = 1 - fd.ssr / base_d.ssr
    print(f"education: partial R2 with employment {r2y:.1%}, with training {r2d:.1%}; RV {rv:.1%}")
    print(f"estimate with education: {U.pp(fy.params['trained'])} (without: {U.pp(b)}); truth for trained 2025 seekers {U.pp(U.truth()['training']['att_2025'])}")
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Gamma is 1.3. Does that mean the estimate is probably wrong?
#    <details><summary>Answer</summary>No. It says how much hidden bias the finding can survive, not how much exists. Whether a confounder that strong is plausible is a judgement the report argues with benchmarks.</details>
# 2. Why is the RV more useful to a reader than a p-value?
#    <details><summary>Answer</summary>It is stated in the units of the problem (the share of variance that would be enough to erase the estimate) and can be set against measured covariates.</details>
# 3. A sensitivity analysis shows the estimate is robust. Is it now unbiased?
#    <details><summary>Answer</summary>No. It shows that only a strong confounder could overturn it. A strong one may still exist.</details>
#
# ## Carry forward
#
# The capstone's sensitivity section uses these tools on your own estimate (course outcome LO6).
