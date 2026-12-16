---
course: "Causal Inference from Observational Data"
code: "DS-303"
version: "2027.3.1"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-303/slides/day4.html"
---

# Causal Inference from Observational Data

## Day 4: Thresholds and credibility

Regression discontinuity, its checks, sensitivity to hidden confounding and the design memo

#### [day4#title] Thresholds and credibility

*SDAIA Academy · Causal Inference from Observational Data*

Day 4: Regression discontinuity, its checks, sensitivity to hidden confounding and the design memo

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-303

#### [day4#agenda] Thresholds and credibility

*Today*

- **Session 1 · Regression discontinuity**: An eligibility line makes job seekers just above and just below it comparable; the estimate speaks for those near the line
- **Session 2 · Checking a discontinuity**: A discontinuity is believed only after the running variable shows no bunching and the covariates no jump
- **Session 3 · Sensitivity to hidden confounding**: An observational estimate is reported with how strong an unmeasured confounder would have to be to overturn it
- **Session 4 · Choosing a design**: The design follows the question, the data and the access rules; a memo defends it against the alternatives and names its falsification tests

#### [day4#review-day3] Which comparison should a staggered rollout avoid?

*Review of Day 3*

**Question:** The subsidy reached regions in 2021, 2022, 2023 and 2024, and its effect grows each year after adoption. Which comparison biases the estimate?

- A. 2023 adopters against regions that never adopted
- B. 2023 adopters in 2022 against 2024 adopters in 2022
- C. 2024 adopters before 2024 against the never-treated
- D. 2023 adopters against 2021 adopters, after 2021

### Session 1: Regression discontinuity

#### [day4#s1] Regression discontinuity

*Session 1*

- Estimate a sharp discontinuity with local linear regression
- Estimate a fuzzy discontinuity as an instrument for take-up
- Explain how the bandwidth changes the estimate and whom it describes

Course map: Day 4 of 4, session 1 of 4

#### [day4#the-line] Seekers at 59.9 and 60.1 differ in the offer and in almost nothing else

*Regression discontinuity*

- A public employment agency (the case organisation) offers the training track at a need score of **60 or more**
- Just either side of the line, seekers are alike on average, measured or not
- A jump in employment at the line is the effect of the offer, for seekers at the line
- The assumption: nothing else changes at 60, and nobody chose their side

- **Request R3.** "Does offering the training help the seekers who sit right at the line?" This is the design that answers it.

#### [day4#rd-picture] Training jumps at 60; employment jumps less

*Lab 4.1, task 1*

Figure: One-point bins, 60,000 seekers. Grey below the line, teal above.

#### [day4#sharp-and-fuzzy] Sharp answers for the offer; fuzzy divides by the jump in training

*Lab 4.1, tasks 2 and 3*

| Design | Effect of | Estimate | Robust 95% interval | Truth |
| --- | --- | --- | --- | --- |
| Sharp | the offer | 5.3 | 0.9 to 8.9 | 6.2 |
| First stage | the offer on training | 58.1 |  | 56.3 |
| Fuzzy | training, for compliers | 9.1 | 1.8 to 14.1 | 11.1 |

Points of employment within 12 months. rdrobust: local linear fits, triangular kernel, MSE-optimal bandwidth (10.6 score points), bias-corrected robust intervals (Calonico, Cattaneo and Titiunik 2014).

#### [day4#bandwidths] Halving the bandwidth keeps the estimate and widens the interval by about 40%

*Lab 4.1, task 4*

| Bandwidth (score points) | Seekers | Sharp | Interval | Fuzzy | Interval |
| --- | --- | --- | --- | --- | --- |
| Chosen, 10.6 | 15,611 | 5.3 | 0.4 to 10.4 | 9.1 | 0.9 to 17.9 |
| Half, 5.3 | 7,324 | 5.3 | -1.3 to 12.8 | 9.3 | -1.9 to 22.5 |

A narrower window compares seekers closer to the line: less bias, more noise. A stable estimate across bandwidths is the diagnostic; an interval that crosses zero at half the bandwidth is reported, not hidden.

#### [day4#whom-rd-speaks-for] A discontinuity estimate speaks for seekers near the line, and they are not typical

*Responsible use*

- **52%** women in the window (45% of all seekers)
- **15.9** mean months unemployed in the window (11.1 overall)
- **60** the only score it answers for

> **What goes wrong.** Reading the effect at 60 as the effect of moving the line to 55. Seekers at 55 differ, and so may their effect.

#### [day4#rd-in-code] Two calls estimate both designs

*Tools*

```python
# file: Lab 4.1
from rdrobust import rdrobust
sharp = rdrobust(y, score, c=60)                 # effect of the offer
fuzzy = rdrobust(y, score, c=60, fuzzy=trained)  # effect of training
sharp.coef, sharp.ci, sharp.bws                  # estimate, intervals, bandwidths
```

rdrobust exists for Python, R and Stata (rdpackages.github.io); rddensity tests the density in session 2. Global high-order polynomials are discouraged; use local fits.

#### [day4#check-rd] Why is the fuzzy estimate larger?

*Checkpoint*

**Question:** At the line, employment jumps by 5.3 points and training by 58 points. The fuzzy estimate is 9.1 points. Why is it larger than the sharp one?

- A. It uses more seekers than the sharp design
- B. It divides the jump in employment by the share whose training followed the offer
- C. The sharp estimate is biased downwards by confounding
- D. It is the effect on every trained seeker

#### [day4#lab-4-1] Sharp and fuzzy at 60

Lab 4.1 · 25 min

Plot employment and training against the need score, estimate the sharp effect of the offer and the fuzzy effect of training at the cut-off of 60 with two bandwidths, and set both against the truth.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D4_1_estimate_sharp_fuzzy.ipynb)

- [ ] Plot employment and training against the score (5 min)
- [ ] The sharp estimate at the cut-off (5 min)
- [ ] The fuzzy estimate, training as the treatment (6 min)
- [ ] Two bandwidths (5 min)
- [ ] Against the truth, and whom it speaks for (4 min)
- [ ] ✱ Stretch: A quadratic fit in place of the local linear one

### Session 2: Checking a discontinuity

#### [day4#s2] Checking a discontinuity

*Session 2*

- Run a density test for manipulation of the running variable
- Test covariates and placebo cut-offs for jumps
- Decide what a failed check means for the estimate

Course map: Day 4 of 4, session 2 of 4

#### [day4#checks-list] Three checks before anyone believes the jump

*What a discontinuity must pass*

- **Density.** No bunching of the score just above (or below) the line: nobody chose their side.
- **Covariates.** No jump in characteristics the offer cannot change: the two sides are alike.
- **Placebo lines.** No jump in the outcome where no rule applies.

#### [day4#bunching] Seekers pile up just above 60

*Lab 4.2, tasks 1 and 2*

Figure: Seekers per half point of the score.

- **276 → 448** seekers in the half point below 60, and the one above
- **p = 2 × 10⁻⁹** density test: the density jumps at 60

#### [day4#density-worked] The density test puts a number on the step in the histogram

*Lab 4.2, worked*

| Half points from | Seekers |
| --- | --- |
| 58.5, 59.0, 59.5 | 299, 298, 276 |
| 60.0, 60.5, 61.0 | 448, 460, 434 |
| 61.5, 62.0, 62.5 | 316, 292, 276 |

1. rddensity estimates the density at 60 from each side: 0.0098 below, 0.0172 above.
2. As counts: 0.0098 × 60,000 = 588 a score point, about 294 a half point, like the bins below.
3. Above, it is 0.0172 / 0.0098 = 1.76 times as high.
4. If nobody sorted, the two would meet; the test gives p = 2 × 10⁻⁹.
5. The stretch counts about 532 extra seekers just above 60.

> **What the test cannot say:** why the scores moved.

#### [day4#covariate-jumps] Seekers just above the line have been unemployed two months longer

*Lab 4.2, task 3*

| Covariate | Jump at 60 | Robust p-value |
| --- | --- | --- |
| Age (years) | 0.09 | 0.73 |
| Women (share) | -0.03 | 0.11 |
| Months unemployed | 2.20 | below 0.001 |
| Prior wage (SAR thousand) | 0.23 | 0.25 |

Just below the line 58% had 12 or more months of unemployment; just above, 80%. Caseworkers lifted long-unemployed seekers over the line.

#### [day4#placebo-lines] No jump where no rule applies

*Lab 4.2, task 4*

- **-1.5** points at a placebo line of 50 (p = 0.36), seekers below 60 only
- **6.7** points at a placebo line of 70 (p = 0.13), seekers above 60 only

Each placebo uses only one side of the real line, so the real jump cannot leak in through the bandwidth.

#### [day4#donut] Leaving out seekers near the line removes the downward pull and widens the interval

*Lab 4.2, task 5*

| Sample | Sharp estimate | Robust 95% interval |
| --- | --- | --- |
| All seekers | 5.3 | 0.9 to 8.9 |
| Donut: without seekers within 1.5 points of 60 | 7.1 | -2.5 to 16.4 |
| Truth for the offer at the line | 6.2 |  |

> **Verdict.** The offer helps, by an amount the data cannot pin down; ask the programme team how scores near 60 were set.

#### [day4#check-density] What does the density test failure mean?

*Checkpoint*

**Question:** The density of the need score jumps at 60 (p < 0.001), and months unemployed jumps by 2.2 at the line. What follows for the sharp estimate of 5.3 points?

- A. The offer has no effect
- B. Nothing, because the placebo lines show no jump
- C. The two sides differ, so the estimate mixes the offer with who was moved over the line
- D. Use a wider bandwidth so the bunching matters less

#### [day4#lab-4-2] Density, covariates and a donut

Lab 4.2 · 25 min

Run the density test and covariate balance tests at the cut-off, try placebo cut-offs, find the planted bunching above 60 and re-estimate without the seekers closest to the line.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D4_2_run_density_covariate.ipynb)

- [ ] Histogram of the score around 60 (4 min)
- [ ] The density test (5 min)
- [ ] Covariate jumps at the cut-off (6 min)
- [ ] Placebo cut-offs at 50 and 70 (5 min)
- [ ] A donut estimate and a verdict (5 min)
- [ ] ✱ Stretch: Find who was lifted over the line

### Session 3: Sensitivity to hidden confounding

#### [day4#s3] Sensitivity to hidden confounding

*Session 3*

- Compute a Rosenbaum bound for a matched estimate
- Compute a robustness value and bounds from partial R2 for a regression estimate
- Benchmark a hypothetical confounder against a measured covariate in plain language

Course map: Day 4 of 4, session 3 of 4

#### [day4#how-wrong] Every estimate from selection on observables ends with: how wrong could it be?

*Sensitivity*

- No test in the data can rule out an unmeasured confounder
- A sensitivity analysis asks how strong one would have to be to overturn the finding
- Benchmarks make that strength concrete: "as strong as months unemployed"

- **The supplied estimate.** An earlier analyst matched 3,315 pairs of the 2025 intake without an education column: the education records sat with another agency and no data-sharing agreement existed.

#### [day4#rosenbaum] The matched estimate survives hidden bias up to a gamma of 1.3

*Lab 4.3, task 2*

| Gamma | Largest p-value |
| --- | --- |
| 1.0 (no hidden bias) | below 0.0001 |
| 1.2 | 0.0004 |
| 1.3 | 0.035 |
| 1.32 | 0.065 |

- Estimate: 8.3 points from 3,315 pairs
- 916 discordant pairs favour the trained seeker, 641 the control
- Gamma: how many times one seeker of a pair may have the other's odds of training

#### [day4#rosenbaum-worked] At a gamma of 1.32, hidden bias could give the trained 886 of 1,557 wins

*Lab 4.3, worked*

1. Only discordant pairs count: 916 where only the trained seeker found work, 641 where only the control did.
2. With no hidden bias, each is a coin toss: expect 1,557 × 0.5 = 778.5, give or take 19.7.
3. 916 is 7 standard deviations above that: p is below 0.0001.
4. A gamma of 1.32 may tilt each toss to 1.32 / 2.32 = 0.569 for the trained.
5. Then expect up to 1,557 × 0.569 = 886, give or take 19.5.
6. 916 is only 1.5 standard deviations above, and the bound on p is 0.065.

#### [day4#robustness-value] A confounder must explain 6.2% of both training and employment to erase the effect

*Lab 4.3, tasks 3 and 4*

```python
# file: Lab 4.3
f = abs(t) / np.sqrt(dof)          # t = 11.1, dof = 30,044
rv = (np.sqrt(f**4 + 4 * f**2) - f**2) / 2
# rv = 0.062
```

| Benchmark: months unemployed | Partial R2 |
| --- | --- |
| with employment | 2.1% |
| with training | 13.9% |
| could move the estimate | 10.3 → 0.9 |

Regression version: 10.3 points (SE 0.9). Robustness value from Cinelli and Hazlett (2020); sensemakr does the formal benchmarking.

#### [day4#education-arrives] When education arrived, it was far too weak to matter

*Lab 4.3 stretch*

- **1.2%** education's partial R2 with employment
- **0.1%** with training (the RV is 6.2%)
- **10.3 → 10.0** estimate without and with education

The truth for trained seekers of the 2025 intake is 11.0 points. The worry was right in direction and wrong in size, which is what the sensitivity analysis lets you say before the data arrive.

#### [day4#sensitivity-paragraph] The sensitivity paragraph says what it would take, in plain words

*Lab 4.3, task 5*

- "The analyst's matched estimate is 8.3 percentage points. It would stop being statistically significant if an unmeasured trait could give one seeker of a pair 1.32 times the other's odds of being trained. In the regression version, a confounder would have to explain 6% of the remaining variation in both training and employment to bring the effect to zero; a hidden confounder as strong as months unemployed could move it by at most 9.3 points."

#### [day4#sensitivity-tools] Pick the sensitivity analysis that matches the estimator

*Tools*

| Estimate | Sensitivity | Example tools |
| --- | --- | --- |
| Matched pairs | Rosenbaum bounds (gamma) | course functions; rbounds and sensitivitymw for R |
| Regression | Robustness value, partial R2 bounds | sensemakr for R; the course's U.robustness_value |
| Risk ratio | E-value | VanderWeele and Ding (2017) |
| Difference-in-differences | How large a trend departure would erase it | course capstone brief C1 |

#### [day4#check-sensitivity] What does a gamma of 1.3 tell the director?

*Checkpoint*

**Question:** A matched estimate of 8.3 points loses significance at a Rosenbaum gamma of about 1.3. Which sentence is right?

- A. A hidden trait giving one seeker of a pair 1.3 times the other's odds of training would be enough to make the finding inconclusive
- B. Hidden bias raised the odds of training by 30%
- C. The corrected effect is 8.3 / 1.3, about 6.4 points
- D. The estimate is wrong and should not be reported

#### [day4#lab-4-3] How strong a hidden confounder must be

Lab 4.3 · 25 min

Take an earlier analyst's matched estimate made without education, find the confounder strength that erases it with Rosenbaum bounds and with a robustness value, and benchmark it against months unemployed.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D4_3_find_confounder_strength.ipynb)

- [ ] Re-read the analyst's estimate from the pairs (4 min)
- [ ] Rosenbaum bounds and the gamma that erases significance (7 min)
- [ ] The regression version and its robustness value (6 min)
- [ ] Benchmark against months unemployed (5 min)
- [ ] A sensitivity paragraph in plain language (3 min)
- [ ] ✱ Stretch: Education arrives: measure its strength and compare it with the bound

### Session 4: Choosing a design

#### [day4#s4] Choosing a design

*Session 4*

- Choose an identification strategy for a new question against two alternatives
- Specify a falsification test and run it
- State the conditions the data rules set for using administrative data

Course map: Day 4 of 4, session 4 of 4

#### [day4#design-menu] The design follows the question, the data and the access rules

*Choosing a design*

| If the treatment was assigned by | Consider | Key assumption |
| --- | --- | --- |
| Choices driven by measured traits | Matching, weighting, augmented weighting | No unmeasured confounding; overlap |
| A rollout across groups at known times | Difference-in-differences, staggered estimators | Parallel trends; no anticipation |
| One unit changing alone | Synthetic control | A donor mix tracks the past; no donor shock |
| A score and a line | Regression discontinuity, sharp or fuzzy | No sorting at the line |

#### [day4#stipend-question] The stipend: women in three regions from July 2025, and only aggregates allowed

*Lab 4.4, task 1*

| Source | Access |
| --- | --- |
| Region by month by sex, 2023 to mid-2026 | granted, aggregates only |
| Stipend payments by person | refused: personal data, agreement pending |
| Household survey of remote work | granted, 2024 only |
| Eligibility rule | every registered woman in the three regions |

- **The data governance officer's limits.** Person-level data need a data-sharing agreement and must meet the Personal Data Protection Law and the General Rules for Secondary Use of Data before anyone links them.

#### [day4#memo-fields] Eight fields, one page, written before the estimate

*The design memo*

1. Question, in the requester's words
2. Estimand: population, contrast, outcome, time, summary
3. Strategy, and why
4. At least two alternatives, each rejected or kept as a check

5. Key assumption, in one sentence
6. Falsification tests, with their results
7. Data rules that apply
8. Whom the estimate speaks for

#### [day4#alternatives] Defend the choice against the alternatives the data rule out

*Lab 4.4, task 2*

| Alternative | Verdict |
| --- | --- |
| Difference-in-differences, women in three regions against women in ten | chosen: one start date, 30 months before, aggregates suffice |
| Matching or weighting on individuals | rejected: needs person-level data the limits refuse |
| Regression discontinuity | rejected: no score, no line |
| Synthetic control per region | kept as a check |
| Triple difference with men | kept as a check |

#### [day4#alternatives-worked] Test every alternative against the inventory with the same three questions

*Lab 4.4, worked*

1. Ask: what does it need, what is granted, and what would change the verdict?
2. Matching needs person-level records, refused until an agreement is signed. Even then, take-up is not the question: every registered woman was eligible.
3. Regression discontinuity needs a score and a line; the eligibility rule has neither.
4. Synthetic control needs a long past and clean donors: 30 months, ten regions. Kept as a check.
5. Triple difference: men in the same regions, if the stipend missed them. Kept as a check.
6. The 2024 household survey ends before the stipend: it cannot measure the outcome.

#### [day4#falsification] A false start finds nothing, which is what a credible design must do

*Lab 4.4, task 3*

- **-0.02** points: placebo start in July 2024, pre-stipend months only (SE 0.12)
- **-0.19** points: men in the same regions, real start (SE 0.06)

The placebo date supports parallel trends before the stipend. Men, who received nothing, show -0.19 with an interval that excludes zero, yet the generator planted no shock: with three stipend regions, an error of 0.06 is too small.

#### [day4#capstone-briefs] Choose your capstone brief today

*Lab 4.4, task 5*

- **C1 · Subsidy and women's placement.** Staggered estimator and a synthetic control; effects by sex and cohort.
- **C2 · Caseworker follow-up calls.** Matching, weighting, sensitivity; one column is a trap.
- **C3 · The stipend, in full.** Difference-in-differences and a second strategy, with placebos.
- **Your own public dataset.** Cleared with the trainer today; public, no identifying data, two designs possible.

#### [day4#check-design] Which design fits this question?

*Checkpoint*

**Question:** A stipend reached every registered woman in three regions from one month on; only regional aggregates by sex and month may be used. Which design should the memo choose?

- A. Propensity-score matching of recipients to non-recipients
- B. Difference-in-differences: women in the three regions against women elsewhere, before and after
- C. Regression discontinuity at the regional border
- D. A before-and-after comparison in the three regions

#### [day4#lab-4-4] A design memo and the capstone question

Lab 4.4 · 25 min

Draft a design memo for the remote-work stipend question with estimand, strategy, key assumption, falsification tests and data rules, run one falsification test on the supplied data and choose the capstone brief.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D4_4_draft_design_memo.ipynb)

- [ ] Read the question, the data inventory and the access limits (4 min)
- [ ] Choose a strategy against two alternatives (6 min)
- [ ] Run one falsification test on the supplied data (7 min)
- [ ] Write the memo: estimand, assumption, data rules (5 min)
- [ ] Choose the capstone brief (3 min)
- [ ] ✱ Stretch: A second falsification test with men as a placebo group

#### [day4#wrap-up] Three things to keep

*Day 4 · wrap-up*

- **Check the line.** Density, covariates, placebos. A failed check is reported with what it does to the estimate.
- **Say how wrong it could be.** Gamma, robustness value, a benchmark everyone understands.
- **The memo before the model.** Estimand, strategy against alternatives, assumption, tests, data rules.

#### [day4#next] Capstone day: the analysis and its defence

*Next*

Work on your brief in a public repository, commit as you go, and prepare eight minutes. The panel will break one assumption and ask you to predict how your estimate moves.
