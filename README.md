<!-- academy:title -->
# Causal Inference from Observational Data

الاستدلال السببي من البيانات الرصدية

Data Science Track · SDAIA Academy · DS-303 · Level 300

Turn a programme question into an estimand, decide from a causal graph what to adjust for, and estimate effects where no experiment was run, each with its diagnostic, a sensitivity analysis and the assumptions stated

Participants answer causal questions where no experiment was run. For the Rimal Employment Fund, a fictional agency whose wage subsidy reached regions in different years, they write each question as an estimand, draw a causal graph to decide what to adjust for, and estimate effects with matching and weighting, staggered difference-in-differences, synthetic control and regression discontinuity. The synthetic data carry known true effects, and each analysis ends with a sensitivity analysis and a plain list of assumptions.

**Format:** Intensive: 4 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/ds-303/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Draft a causal graph (directed acyclic graph, DAG) and derive a valid adjustment set, naming colliders and bad controls, given three programme questions with candidate variables | Applied | adjustment sets matching the reference, each exclusion justified |
| LO2 | Apply propensity-score matching and inverse probability weighting with overlap and balance checks, given job-seeker records with a known true training effect | Applied | balance tables, overlap plots and estimates set against the truth |
| LO3 | Apply difference-in-differences with a leads-and-lags plot and an estimator suited to staggered adoption, given a regional panel with adoption in four years and a growing effect | Applied | two-way fixed-effects and staggered estimates with an explanation of the gap |
| LO4 | Implement synthetic control and regression discontinuity, each with its standard diagnostic, given a single-adopter region and an eligibility score with a cut-off | Applied | placebo tests, bandwidth checks and a manipulation test |
| LO5 | Defend an identification strategy for a new causal question against at least two alternatives, given a policy question, a data inventory and access limits | Performance | a design memo with estimand, strategy, key assumption and falsification tests |
| LO6 | Evaluate an estimate's sensitivity to unmeasured confounding and state how strong a confounder would need to be to overturn it, given an estimate from the participant's own analysis | Performance | a sensitivity section with bounds in plain language |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Questions, estimands and graphs | From a question to an estimand; Causal graphs; What to adjust for; Why naive comparisons fail | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Selection on observables | Propensity scores; Matching; Weighting; Combining outcome and treatment models | [`slides/day2.html`](slides/day2.html) |
| Day 3 | Panels and timing | Difference-in-differences; Event studies; Staggered adoption; Synthetic control | [`slides/day3.html`](slides/day3.html) |
| Day 4 | Thresholds and credibility | Regression discontinuity; Checking a discontinuity; Sensitivity to hidden confounding; Choosing a design | [`slides/day4.html`](slides/day4.html) |
| Capstone | Capstone project presentations |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**Rimal Employment Fund.** Rimal Employment Fund (صندوق رمال للتوظيف) is a fictional public employment agency working in 13 fictional regions, and all of its data are synthetic, generated with a fixed seed and carrying known true effects: 60,000 job seekers of the 2024 and 2025 intakes with a training track offered by a need score cut-off of 60, a nine-year regional panel in which a wage subsidy reached ten regions in four different years with an effect that grows, and a quarterly series in which one region, Ghadir, alone started a graduate apprenticeship. Planted problems (a collider and a bad control among the candidate variables, training that goes to the hardest cases, almost no trained seekers above a prior wage of 15,000 riyals, a growing effect that misleads two-way fixed effects, employers who waited for the announced subsidy, caseworkers who lifted scores over the line, an earlier estimate made without education) are each found by a named lab; participants work as an evaluation analyst answering the director of programme evaluation, with the data governance officer on what the data rules allow.

## How the course runs

Four teaching days of four sessions, then a capstone day. Each session is about 50 minutes: 20 to 25 minutes of ideas and demonstration, a checkpoint, then a 25-minute lab in a notebook that starts from a supplied reference state. No lab depends on another.

- **Pre-work** (two hours): potential outcomes, with an entry quiz, in [labs/P0_prework_potential_outcomes.ipynb](labs/P0_prework_potential_outcomes.ipynb).
- **Assessment**: AI-off entry and exit checks on adjustment sets, event studies and design choice (20%); the capstone rubric (60%); the panel defence (20%). Passing needs 70% overall and at least 60% on both the capstone rubric and the supervised check. Authenticity is checked through the commit history and run logs, and in the defence the panel breaks one assumption and the participant predicts, then shows, how the estimate moves.
- **AI use**: no AI help in the supervised checks, the causal graphs and the adjustment sets (Labs 1.2 and 1.3 say so); an assistant as a tutor in the estimation labs, explaining without writing the analysis ([labs/tutor_instruction.md](labs/tutor_instruction.md)); full use in the capstone, which is defended live.
- **Follow-up** (tracked): the design memo of Lab 4.4 applied to a question from your own work ([labs/followup/README.md](labs/followup/README.md)).
- **Responsible use**: programme evaluations shape who receives public support. Labs 2.1 and 2.3 report whom overlap trimming drops, Lab 4.1 whom the discontinuity estimate speaks for, and the analyses report effects by sex and region. The Personal Data Protection Law, the General Rules for Secondary Use of Data and the Data Sharing Policy set the conditions for using real administrative data, which a capstone design memo must state.

<!-- academy:labs -->
## Labs

Every lab is a notebook in `labs/`. Open it in Google Colab from the course page, or run it locally with `uv`. Exercises raise `NotImplementedError` until they are done; the reference versions are in `labs/solutions/`.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | Three requests as estimands | [`D1_1_rewrite_three_requests.ipynb`](labs/D1_1_rewrite_three_requests.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D1_1_rewrite_three_requests.ipynb) |
| 1.2 | Day 1 · Session 2 | Every path from training to employment | [`D1_2_draw_graph_training.ipynb`](labs/D1_2_draw_graph_training.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D1_2_draw_graph_training.ipynb) |
| 1.3 | Day 1 · Session 3 | Adjustment sets and two traps | [`D1_3_derive_adjustment_sets.ipynb`](labs/D1_3_derive_adjustment_sets.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D1_3_derive_adjustment_sets.ipynb) |
| 1.4 | Day 1 · Session 4 | Naive, adjusted and the truth | [`D1_4_simulate_confounded_data.ipynb`](labs/D1_4_simulate_confounded_data.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D1_4_simulate_confounded_data.ipynb) |
| 2.1 | Day 2 · Session 1 | Propensity and overlap | [`D2_1_fit_propensity_model.ipynb`](labs/D2_1_fit_propensity_model.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D2_1_fit_propensity_model.ipynb) |
| 2.2 | Day 2 · Session 2 | A matched estimate and its balance | [`D2_2_match_participants_non.ipynb`](labs/D2_2_match_participants_non.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D2_2_match_participants_non.ipynb) |
| 2.3 | Day 2 · Session 3 | Weights and trimming | [`D2_3_estimate_effect_inverse.ipynb`](labs/D2_3_estimate_effect_inverse.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D2_3_estimate_effect_inverse.ipynb) |
| 2.4 | Day 2 · Session 4 | Augmented weighting and a ranking | [`D2_4_estimate_augmented_weighting.ipynb`](labs/D2_4_estimate_augmented_weighting.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D2_4_estimate_augmented_weighting.ipynb) |
| 3.1 | Day 3 · Session 1 | First adopters, two by two | [`D3_1_estimate_effect_first.ipynb`](labs/D3_1_estimate_effect_first.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D3_1_estimate_effect_first.ipynb) |
| 3.2 | Day 3 · Session 2 | Reading the leads | [`D3_2_read_event_study.ipynb`](labs/D3_2_read_event_study.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D3_2_read_event_study.ipynb) |
| 3.3 | Day 3 · Session 3 | Two-way fixed effects against a staggered estimator | [`D3_3_estimate_rollout_two.ipynb`](labs/D3_3_estimate_rollout_two.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D3_3_estimate_rollout_two.ipynb) |
| 3.4 | Day 3 · Session 4 | Synthetic Ghadir and placebos | [`D3_4_build_synthetic_control.ipynb`](labs/D3_4_build_synthetic_control.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D3_4_build_synthetic_control.ipynb) |
| 4.1 | Day 4 · Session 1 | Sharp and fuzzy at 60 | [`D4_1_estimate_sharp_fuzzy.ipynb`](labs/D4_1_estimate_sharp_fuzzy.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D4_1_estimate_sharp_fuzzy.ipynb) |
| 4.2 | Day 4 · Session 2 | Density, covariates and a donut | [`D4_2_run_density_covariate.ipynb`](labs/D4_2_run_density_covariate.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D4_2_run_density_covariate.ipynb) |
| 4.3 | Day 4 · Session 3 | How strong a hidden confounder must be | [`D4_3_find_confounder_strength.ipynb`](labs/D4_3_find_confounder_strength.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D4_3_find_confounder_strength.ipynb) |
| 4.4 | Day 4 · Session 4 | A design memo and the capstone question | [`D4_4_draft_design_memo.ipynb`](labs/D4_4_draft_design_memo.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D4_4_draft_design_memo.ipynb) |
<!-- /academy:labs -->

## Capstone

An observational analysis of a supplied question or public dataset, in a public repository whose README reports a design memo, two strategies with diagnostics and a sensitivity analysis; eight-minute defence plus questions

**Submission:** A link to a public GitHub repository whose README reports the design memo (estimand, strategy against two alternatives, key assumption, falsification tests, the data rules that apply), two identification strategies with their diagnostics, a sensitivity analysis in plain language and effects by sex and region where the data allow, with a notebook that reruns from the raw data with a fixed seed, the commit history and the run log. Then an eight-minute live defence and four minutes of questions, in which the panel breaks one assumption and the participant predicts, then shows, how the estimate moves.

The briefs, the rubric and what the panel asks are in [labs/capstone/README.md](labs/capstone/README.md). Trainers find what each lab plants and the numbers to expect in [labs/solutions/answer_key.md](labs/solutions/answer_key.md); the hint-only tutor instruction is [labs/tutor_instruction.md](labs/tutor_instruction.md). Participants may instead bring a public dataset, cleared with the trainer before Day 4 ends; the design memo then states the conditions under which the data may be used.

## Prerequisites

- DS-205 Designing and Reading Experiments
- DS-301 Regression and Generalised Linear Modelling
- Explains why randomisation removes confounding
- Setup: a laptop CPU with uv, or Google Colab. Nothing calls or downloads a model. Two hours of pre-work on potential outcomes with an entry quiz before Day 1 ([labs/P0_prework_potential_outcomes.ipynb](labs/P0_prework_potential_outcomes.ipynb)); a tracked follow-up task after the course ([labs/followup/README.md](labs/followup/README.md)).

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Analysis language and notebooks:** Python with Jupyter or marimo, R with Quarto
- **Causal graphs and identification:** DAGitty, DoWhy, networkx d-separation
- **Regression, panel and weighting estimation:** statsmodels, linearmodels, fixest for R
- **Quasi-experimental and sensitivity estimators:** rdrobust for R and Python, did for R, sensemakr for R, course-provided Python functions
<!-- /academy:tools -->

<!-- academy:sources -->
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
<!-- /academy:sources -->

### National references

- Personal Data Protection Law and its implementing regulations: https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf and https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf
- General Rules for Secondary Use of Data: https://sdaia.gov.sa/Documents/GeneralRulesForSecondaryUseOfData_EN.pdf
- NDMO Data Sharing Policy: https://sdaia.gov.sa/en/SDAIA/about/Documents/DataSharingPolicyEN.pdf
- SDAIA AI Ethics Principles: https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf
