---
course: "Causal Inference from Observational Data"
code: "DS-303"
version: "2027.1.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-303/index.html"
---

# Causal Inference from Observational Data

الاستدلال السببي من البيانات الرصدية

Data Science Track · 4 teaching days + capstone day · 26 hours · Level 300

Turn a programme question into an estimand, decide from a causal graph what to adjust for, and estimate effects where no experiment was run, each with its diagnostic, a sensitivity analysis and the assumptions stated

Participants answer causal questions where no experiment was run. For the Rimal Employment Fund, a fictional agency whose wage subsidy reached regions in different years, they write each question as an estimand, draw a causal graph to decide what to adjust for, and estimate effects with matching and weighting, staggered difference-in-differences, synthetic control and regression discontinuity. The synthetic data carry known true effects, and each analysis ends with a sensitivity analysis and a plain list of assumptions.

**Who it is for:** Specialists. Analysts and data scientists who have completed the level 200 set or can show equivalent work: an analysis or model they built, validated and can explain.

**Format:** Intensive: 4 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

## The case study

**Rimal Employment Fund.** Rimal Employment Fund (صندوق رمال للتوظيف) is a fictional public employment agency working in 13 fictional regions, and all of its data are synthetic, generated with a fixed seed and carrying known true effects: 60,000 job seekers of the 2024 and 2025 intakes with a training track offered by a need score cut-off of 60, a nine-year regional panel in which a wage subsidy reached ten regions in four different years with an effect that grows, and a quarterly series in which one region, Ghadir, alone started a graduate apprenticeship. Planted problems (a collider and a bad control among the candidate variables, training that goes to the hardest cases, almost no trained seekers above a prior wage of 15,000 riyals, a growing effect that misleads two-way fixed effects, employers who waited for the announced subsidy, caseworkers who lifted scores over the line, an earlier estimate made without education) are each found by a named lab; participants work as an evaluation analyst answering the director of programme evaluation, with the data governance officer on what the data rules allow.

## The course

### Day 1: Questions, estimands and graphs

Slides: https://sdaiaacademy.github.io/ds-303/slides/day1.md

- **Session 1: From a question to an estimand**
  - Write a causal question as potential outcomes
  - Distinguish the average effect, the effect on the treated and the effect on the untreated
  - Name the five parts of an estimand for a programme request
  - [Lab 1.1: Three requests as estimands (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D1_1_rewrite_three_requests.ipynb)
- **Session 2: Causal graphs**
  - Draw a causal graph from a description of a programme
  - Classify chains, forks and colliders on a path
  - List every path between a treatment and an outcome and say which are open
  - [Lab 1.2: Every path from training to employment (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D1_2_draw_graph_training.ipynb)
- **Session 3: What to adjust for**
  - Apply the backdoor criterion to a candidate adjustment set
  - Derive the minimal adjustment sets of a graph
  - Justify excluding a collider, a mediator and an instrument
  - [Lab 1.3: Adjustment sets and two traps (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D1_3_derive_adjustment_sets.ipynb)
- **Session 4: Why naive comparisons fail**
  - Simulate data with a confounder and a known effect
  - Compare naive, adjusted and collider-adjusted estimates with the truth
  - Explain why the naive training comparison has the wrong sign
  - [Lab 1.4: Naive, adjusted and the truth (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D1_4_simulate_confounded_data.ipynb)

### Day 2: Selection on observables

Slides: https://sdaiaacademy.github.io/ds-303/slides/day2.md

- **Session 1: Propensity scores**
  - Fit a propensity model on the covariates of an adjustment set
  - Read an overlap plot and name the region without overlap
  - Report who lacks overlap by sex and region
  - [Lab 2.1: Propensity and overlap (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D2_1_fit_propensity_model.ipynb)
- **Session 2: Matching**
  - Match treated to control units on the logit of the propensity score with a caliper
  - Report balance with standardised mean differences before and after
  - Estimate the effect on the treated and say who went unmatched
  - [Lab 2.2: A matched estimate and its balance (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D2_2_match_participants_non.ipynb)
- **Session 3: Weighting**
  - Estimate an average effect with inverse probability weights
  - Check weighted balance and the effective sample size
  - Explain how trimming changes whom the estimate describes
  - [Lab 2.3: Weights and trimming (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D2_3_estimate_effect_inverse.ipynb)
- **Session 4: Combining outcome and treatment models**
  - Fit an outcome model for each arm and predict both potential outcomes
  - Compute the augmented inverse probability weighted estimate and its standard error
  - Rank several estimates of one effect against the truth and explain the order
  - [Lab 2.4: Augmented weighting and a ranking (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D2_4_estimate_augmented_weighting.ipynb)

### Day 3: Panels and timing

Slides: https://sdaiaacademy.github.io/ds-303/slides/day3.md

- **Session 1: Difference-in-differences**
  - Compute a two-by-two difference-in-differences by hand and by regression
  - State the parallel trends assumption for a regional programme
  - Read pre-period trends as evidence for or against it
  - [Lab 3.1: First adopters, two by two (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D3_1_estimate_effect_first.ipynb)
- **Session 2: Event studies**
  - Estimate effects by event time from group-time comparisons
  - Read leads as a check on parallel trends and on anticipation
  - Say what flat leads do and do not prove
  - [Lab 3.2: Reading the leads (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D3_2_read_event_study.ipynb)
- **Session 3: Staggered adoption**
  - Estimate a staggered rollout with two-way fixed effects
  - Estimate it with a group-time estimator and aggregate by cohort and overall
  - Explain the gap between the two by the comparisons each makes
  - [Lab 3.3: Two-way fixed effects against a staggered estimator (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D3_3_estimate_rollout_two.ipynb)
- **Session 4: Synthetic control**
  - Build donor weights that reproduce the treated region before the change
  - Read the gap after the change against the pre-period fit
  - Run in-space placebos and compute a rank-based p-value
  - [Lab 3.4: Synthetic Ghadir and placebos (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D3_4_build_synthetic_control.ipynb)

### Day 4: Thresholds and credibility

Slides: https://sdaiaacademy.github.io/ds-303/slides/day4.md

- **Session 1: Regression discontinuity**
  - Estimate a sharp discontinuity with local linear regression
  - Estimate a fuzzy discontinuity as an instrument for take-up
  - Explain how the bandwidth changes the estimate and whom it describes
  - [Lab 4.1: Sharp and fuzzy at 60 (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D4_1_estimate_sharp_fuzzy.ipynb)
- **Session 2: Checking a discontinuity**
  - Run a density test for manipulation of the running variable
  - Test covariates and placebo cut-offs for jumps
  - Decide what a failed check means for the estimate
  - [Lab 4.2: Density, covariates and a donut (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D4_2_run_density_covariate.ipynb)
- **Session 3: Sensitivity to hidden confounding**
  - Compute a Rosenbaum bound for a matched estimate
  - Compute a robustness value and bounds from partial R2 for a regression estimate
  - Benchmark a hypothetical confounder against a measured covariate in plain language
  - [Lab 4.3: How strong a hidden confounder must be (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D4_3_find_confounder_strength.ipynb)
- **Session 4: Choosing a design**
  - Choose an identification strategy for a new question against two alternatives
  - Specify a falsification test and run it
  - State the conditions the data rules set for using administrative data
  - [Lab 4.4: A design memo and the capstone question (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D4_4_draft_design_memo.ipynb)

### Capstone: Capstone project presentations

Slides: https://sdaiaacademy.github.io/ds-303/slides/capstone.md

## Capstone

An observational analysis of a supplied question or public dataset, in a public repository whose README reports a design memo, two strategies with diagnostics and a sensitivity analysis; eight-minute defence plus questions

**What you submit:** A link to a public GitHub repository whose README reports the design memo (estimand, strategy against two alternatives, key assumption, falsification tests, the data rules that apply), two identification strategies with their diagnostics, a sensitivity analysis in plain language and effects by sex and region where the data allow, with a notebook that reruns from the raw data with a fixed seed, the commit history and the run log. Then an eight-minute live defence and four minutes of questions, in which the panel breaks one assumption and the participant predicts, then shows, how the estimate moves.

**Rubric:**

- Estimand and design: 25%
- Estimation and diagnostics: 25%
- Sensitivity: 20%
- Interpretation: 20%
- Reproducibility: 10%

## Outcomes

- **LO1** Draft a causal graph (directed acyclic graph, DAG) and derive a valid adjustment set, naming colliders and bad controls, given three programme questions with candidate variables (Applied) Evidence: adjustment sets matching the reference, each exclusion justified
- **LO2** Apply propensity-score matching and inverse probability weighting with overlap and balance checks, given job-seeker records with a known true training effect (Applied) Evidence: balance tables, overlap plots and estimates set against the truth
- **LO3** Apply difference-in-differences with a leads-and-lags plot and an estimator suited to staggered adoption, given a regional panel with adoption in four years and a growing effect (Applied) Evidence: two-way fixed-effects and staggered estimates with an explanation of the gap
- **LO4** Implement synthetic control and regression discontinuity, each with its standard diagnostic, given a single-adopter region and an eligibility score with a cut-off (Applied) Evidence: placebo tests, bandwidth checks and a manipulation test
- **LO5** Defend an identification strategy for a new causal question against at least two alternatives, given a policy question, a data inventory and access limits (Performance) Evidence: a design memo with estimand, strategy, key assumption and falsification tests
- **LO6** Evaluate an estimate's sensitivity to unmeasured confounding and state how strong a confounder would need to be to overturn it, given an estimate from the participant's own analysis (Performance) Evidence: a sensitivity section with bounds in plain language

## Tools

- **Analysis language and notebooks:** Python with Jupyter or marimo, R with Quarto
- **Causal graphs and identification:** DAGitty, DoWhy, networkx d-separation
- **Regression, panel and weighting estimation:** statsmodels, linearmodels, fixest for R
- **Quasi-experimental and sensitivity estimators:** rdrobust for R and Python, did for R, sensemakr for R, course-provided Python functions

## Prerequisites

- DS-205 Designing and Reading Experiments
- DS-301 Regression and Generalised Linear Modelling
- Explains why randomisation removes confounding
- Setup: a laptop CPU with uv, or Google Colab. Nothing calls or downloads a model. Two hours of pre-work on potential outcomes (labs/P0_prework_potential_outcomes.ipynb) with its entry quiz before Day 1; see labs/README.md.

## Sources

### Books and guides

- [Hernán and Robins: Causal Inference: What If](https://miguelhernan.org/whatifbook)
- [Cunningham: Causal Inference: The Mixtape](https://mixtape.scunning.com/)
- [Huntington-Klein: The Effect](https://theeffectbook.net/)
- [Cattaneo, Idrobo and Titiunik: A Practical Introduction to Regression Discontinuity Designs (Cambridge Elements)](https://www.cambridge.org/core/elements/practical-introduction-to-regression-discontinuity-designs/F04907129D5C1B823E3DB19C31CAB905)

### Selection on observables

- [Rosenbaum and Rubin (1983): The central role of the propensity score in observational studies for causal effects, Biometrika](https://doi.org/10.1093/biomet/70.1.41)
- [Austin (2009): Balance diagnostics for comparing the distribution of baseline covariates, Statistics in Medicine](https://doi.org/10.1002/sim.3697)
- [Austin (2011): An introduction to propensity score methods, Multivariate Behavioral Research](https://doi.org/10.1080/00273171.2011.568786)
- [Crump, Hotz, Imbens and Mitnik (2009): Dealing with limited overlap in estimation of average treatment effects, Biometrika](https://doi.org/10.1093/biomet/asn055)
- [Robins, Rotnitzky and Zhao (1994): Estimation of regression coefficients when some regressors are not always observed, JASA](https://doi.org/10.1080/01621459.1994.10476818)

### Panels and timing

- [Goodman-Bacon (2021): Difference-in-differences with variation in treatment timing, Journal of Econometrics](https://doi.org/10.1016/j.jeconom.2021.03.014)
- [Callaway and Sant'Anna (2021): Difference-in-differences with multiple time periods, Journal of Econometrics](https://doi.org/10.1016/j.jeconom.2020.12.001)
- [Sun and Abraham (2021): Estimating dynamic treatment effects in event studies with heterogeneous treatment effects, Journal of Econometrics](https://doi.org/10.1016/j.jeconom.2020.09.006)
- [de Chaisemartin and D'Haultfœuille (2020): Two-way fixed effects estimators with heterogeneous treatment effects, American Economic Review](https://doi.org/10.1257/aer.20181169)
- [Roth, Sant'Anna, Bilinski and Poe (2023): What's trending in difference-in-differences?, Journal of Econometrics](https://doi.org/10.1016/j.jeconom.2023.03.008)
- [Abadie, Diamond and Hainmueller (2010): Synthetic control methods for comparative case studies, JASA](https://doi.org/10.1198/jasa.2009.ap08746)
- [Abadie (2021): Using synthetic controls: feasibility, data requirements, and methodological aspects, Journal of Economic Literature](https://www.aeaweb.org/articles?id=10.1257/jel.20191450)

### Thresholds and sensitivity

- [Imbens and Lemieux (2008): Regression discontinuity designs: a guide to practice, Journal of Econometrics](https://doi.org/10.1016/j.jeconom.2007.05.001)
- [Calonico, Cattaneo and Titiunik (2014): Robust nonparametric confidence intervals for regression-discontinuity designs, Econometrica](https://doi.org/10.3982/ECTA11757)
- [McCrary (2008): Manipulation of the running variable in the regression discontinuity design: a density test, Journal of Econometrics](https://doi.org/10.1016/j.jeconom.2007.05.005)
- [Cattaneo, Jansson and Ma (2020): Simple local polynomial density estimators, JASA](https://doi.org/10.1080/01621459.2019.1635480)
- [Cinelli and Hazlett (2020): Making sense of sensitivity: extending omitted variable bias, JRSS Series B](https://doi.org/10.1111/rssb.12348)
- [VanderWeele and Ding (2017): Sensitivity analysis in observational research: introducing the E-value, Annals of Internal Medicine](https://doi.org/10.7326/M16-2607)

### Tools

- [DAGitty](https://www.dagitty.net/)
- [DoWhy (PyWhy)](https://www.pywhy.org/dowhy/)
- [statsmodels on PyPI](https://pypi.org/project/statsmodels/)
- [linearmodels on PyPI](https://pypi.org/project/linearmodels/)
- [networkx on PyPI](https://pypi.org/project/networkx/)
- [rdrobust on PyPI](https://pypi.org/project/rdrobust/)
- [RD packages (rdrobust, rddensity)](https://rdpackages.github.io/)
- [did for R (CRAN)](https://cran.r-project.org/package=did)
- [sensemakr for R (CRAN)](https://cran.r-project.org/package=sensemakr)
- [fixest for R (CRAN)](https://cran.r-project.org/package=fixest)

### National references

- [Personal Data Protection Law (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf)
- [Implementing Regulation of the Personal Data Protection Law (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf)
- [General Rules for Secondary Use of Data (SDAIA)](https://sdaia.gov.sa/Documents/GeneralRulesForSecondaryUseOfData_EN.pdf)
- [Data Sharing Policy (SDAIA, National Data Management Office)](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataSharingPolicyEN.pdf)
- [AI Ethics Principles (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf)

---

SDAIA Academy · Data Science Track · Causal Inference from Observational Data

Course version 2027.1.0 · engine 1.0.2 · built 2026-12-14 · commit cf3fce9
