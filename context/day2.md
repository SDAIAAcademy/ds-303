---
course: "Causal Inference from Observational Data"
code: "DS-303"
version: "2027.5.1"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-303/slides/day2.html"
---

# Causal Inference from Observational Data

## Day 2: Selection on observables

Propensity scores, matching, weighting and augmented weighting on 60,000 job seekers

#### [day2#title] Selection on observables

*SDAIA Academy · Causal Inference from Observational Data*

Day 2: Propensity scores, matching, weighting and augmented weighting on 60,000 job seekers

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-303

#### [day2#agenda] Selection on observables

*Today*

- **Session 1 · Propensity scores**: The propensity score summarises the covariates that drive treatment; overlap decides whom an estimate can speak for
- **Session 2 · Matching**: Matching on the propensity score builds a comparison group for the trained; balance is checked, not assumed
- **Session 3 · Weighting**: Inverse probability weights rebuild the population; extreme weights and trimming change both the variance and the estimand
- **Session 4 · Combining outcome and treatment models**: Augmented weighting combines an outcome model with the propensity score and stays right when one of them is wrong

#### [day2#review-day1] Which variable belongs in the adjustment set?

*Review of Day 1*

**Question:** You estimate the effect of the wage subsidy on a region's placement rate. Which variable should you adjust for?

- A. The number of subsidised hires
- B. Media coverage of the region's job market
- C. The region's unemployment before the subsidy
- D. The region's budget allocation

### Session 1: Propensity scores

#### [day2#s1] Propensity scores

*Session 1*

- Fit a propensity model on the covariates of an adjustment set
- Read an overlap plot and name the region without overlap
- Report who lacks overlap by sex and region

Course map: Day 2 of 4, session 1 of 4

#### [day2#selection-on-observables] Selection on observables: within equal covariates, training is as good as random

*The assumption of the day*

- **No unmeasured confounding**: set B blocks every backdoor path
- **Overlap**: every kind of seeker could have been trained or not
- **Consistency**: "trained" means the same programme for everyone
- The data can check only the second: it is today's first check

- **At the agency.** Day 1's graph says the six covariates of set B are enough. Day 4 asks what happens if the graph missed something.

#### [day2#propensity-score] The propensity score is the chance of training given the covariates

*Rosenbaum and Rubin, 1983*

> **Recap.** Logistic regression models the chance of a yes-or-no outcome.

- **Same score, same mix.** Among seekers with equal scores, the trained and the untrained have the same mix of covariates: balance.
- **What it does not do.** Balance a covariate that is not in the model.

```python
# file: Lab 2.1
PS_FORMULA = ("trained ~ age + I(age**2) + C(sex)"
  " + C(education) + months_unemployed"
  " + I(months_unemployed**2) + prior_wage_k"
  " + I(prior_wage_k == 0) + C(region)")
fit = smf.logit(PS_FORMULA, rec).fit()
ps = fit.predict(rec)
```

#### [day2#trained-score-higher] How far apart are the scores of the two groups?

*60,000 scores*

- **0.32** mean score of the 7,567 trained
- **0.10** mean score of the 52,433 untrained
- **-0.24** change in the log odds of training per 1,000 riyals of prior wage

> **Recap.** The log odds, or logit, of a chance is the logarithm of yes over no. Each month unemployed adds about 0.11 to it, before the square term.

#### [day2#overlap-plot] Where does one group have almost no counterparts?

*Both groups on one axis*

Figure: The 60,000 seekers of Lab 2.1.

At the left edge: many untrained seekers, almost no trained ones.

#### [day2#who-lacks-overlap] Who has a score outside 0.05 to 0.95?

*Outside the overlap*

- Four in ten: 23,727 below 0.05, of whom 614 trained; 23 above 0.95
- Above 15,000 riyals of prior wage: 2,716 seekers, 27 trained
- By region, from 35.7% (R07) to 44.3% (R12)

|  | Outside | Inside |
| --- | --- | --- |
| Mean prior wage (SAR thousand) | 9.3 | 3.1 |
| Mean months unemployed | 6.8 | 14.0 |
| Share of men outside | 45.0% |  |
| Share of women outside | 32.9% |  |

> **What goes wrong.** An average effect "for the intake" quietly extends to recently employed, better-paid men the training almost never reached.

#### [day2#score-tails-worked] Count the counterparts in each tail before you choose the estimand

*The two tails, worked*

| Score band | Seekers | Trained | Untrained |
| --- | --- | --- | --- |
| Below 0.05 | 23,727 | 614 | 23,113 |
| Above 0.95 | 23 | 20 | 3 |

1. Half the trained score above 0.25; half the untrained below 0.06.
2. Below 0.05, each trained seeker has about 38 untrained like them: 23,113 / 614.
3. For the average effect, those 614 stand for all 23,727: each counts more than 1 / 0.05 = 20 times.
4. Above 0.95, 20 trained seekers share 3 untrained ones, who must be used again and again.

> **The estimand decides which tail hurts.** The effect on the trained needs controls only where the trained are.

#### [day2#ps-model-choices] A propensity model is chosen for balance, not for accuracy

*What goes into the model*

- **In.** The covariates of the adjustment set, with enough flexibility (squares, indicators) to balance them.
- **Out.** Instruments (distance, the offer), the need score, mediators, colliders and anything measured after training.

Adding distance to a centre, a pure instrument, pushes the share outside the band from 39.6% to 42.3% and removes no bias.

#### [day2#check-overlap] What does a score near zero mean for the estimate?

*Checkpoint*

**Question:** 23,113 untrained seekers have a propensity score below 0.05; only 614 trained seekers do. You want the average effect over the whole intake. What follows?

- A. For those seekers the effect is extrapolated from a handful of trained seekers or a model
- B. The estimate is most precise for them because they are so many
- C. A more flexible propensity model would fix it
- D. The covariates must be confounded by something unmeasured

#### [day2#lab-2-1] Propensity and overlap

Lab 2.1 · 25 min

Fit a logistic propensity model for the training track on the Day 1 adjustment set, plot overlap and count by sex and region the job seekers for whom no comparison exists.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D2_1_fit_propensity_model.ipynb)

- [ ] Choose the covariates from the Day 1 graph (3 min)
- [ ] Fit the logistic propensity model (6 min)
- [ ] Plot overlap by group (5 min)
- [ ] Find who lacks overlap (6 min)
- [ ] Count them by sex and region (5 min)
- [ ] ✱ Stretch: Add distance to a centre to the model and see what happens to overlap

### Session 2: Matching

#### [day2#s2] Matching

*Session 2*

- Match treated to control units on the logit of the propensity score with a caliper
- Report balance with standardised mean differences before and after
- Estimate the effect on the treated and say who went unmatched

Course map: Day 2 of 4, session 2 of 4

#### [day2#matching-idea] Matching gives each trained seeker an untrained twin with the same score

*Like with like*

1. **1 · Score** logit of the propensity score
2. **2 · Nearest** closest untrained seeker, the control
3. **3 · Caliper** drop pairs further than 0.2 SD
4. **4 · Balance** check every covariate
5. **5 · Estimate** mean difference in pairs: the ATT

> **Recap.** The standard deviation (SD) is the typical distance of values from their mean.

#### [day2#nearest-in-code] Sorting once finds 7,567 nearest neighbours without a loop

*Nearest neighbours*

```python
# file: Lab 2.2
order = ci[np.argsort(logit[ci])]          # controls, sorted by score
pos = np.clip(np.searchsorted(logit[order], logit[ti]), 1, len(ci) - 1)
left, right = order[pos - 1], order[pos]
best = np.where(abs(logit[left] - logit[ti]) <= abs(logit[right] - logit[ti]),
                left, right)
ok = abs(logit[best] - logit[ti]) <= 0.2 * logit.std()
```

Every trained seeker found a control within the caliper. A control may serve again (matching **with replacement**): 5,338 serve 7,567 pairs, and one serves 22.

#### [day2#balance-table] Did matching make the two groups alike?

*Before and after matching*

Standardised mean difference (SMD): the difference in means over the pooled standard deviation; below 0.1 counts as balanced (Austin 2009).

| Covariate | SMD before | SMD after |
| --- | --- | --- |
| Months unemployed | 0.92 | 0.00 |
| Prior wage | -0.75 | 0.00 |
| Sex: women | 0.18 | 0.02 |
| Education: diploma | -0.09 | -0.01 |
| Largest of any level | 0.92 | 0.03 |

#### [day2#matched-estimate] How close does the matched estimate come to the truth?

*The effect on the trained*

> **Recap.** A 95% interval is the range of effects the data are compatible with. The bootstrap builds one by re-estimating on resampled rows.

- **11.7** matched ATT, points
- **10.1 to 13.4** bootstrap 95% interval
- **11.0** true ATT

The bootstrap held the propensity model fixed, so the interval is a little too narrow.

#### [day2#reused-controls-worked] What does it cost to use a control many times?

*The five busiest controls, worked*

| Control | Months unemployed | Score | Pairs |
| --- | --- | --- | --- |
| Woman, R09 | 38 | 0.90 | 22 |
| Man, R07 | 48 | 0.93 | 21 |
| Man, R11 | 32 | 0.76 | 16 |
| Woman, R09 | 45 | 0.77 | 15 |
| Man, R08 | 48 | 0.84 | 14 |

1. 7,567 pairs use 5,338 controls; 4,165 controls serve one pair each.
2. So 3,402 pairs share 1,173 controls, about 3 each.
3. The five here serve 22 + 21 + 16 + 15 + 14 = 88 pairs.
4. If one of them is unusual, up to 22 pairs move together. The bootstrap, 10.1 to 13.4, carries that risk.
5. Without reuse: 6,285 pairs and 11.1 points, but 1,282 trained seekers lose their match.

#### [day2#balance-is-not-proof] What does a perfect balance table leave open?

*After a good table*

- A large hidden confounder: balance on measured covariates says nothing about the others
- The graph: balance checks the propensity model, not the choice of set B

- **Report both.** The balance table shows the comparison is fair on what was measured. The sensitivity analysis (Day 4) says how unfair it would have to be on the rest.

#### [day2#check-matching] What does the matched estimate describe?

*Checkpoint*

**Question:** Every trained seeker is matched, with replacement, to the nearest untrained seeker on the score. The mean difference in pairs is 11.7 points. Whom does it describe?

- A. All 60,000 seekers of the intake
- B. The 5,338 untrained seekers used as controls
- C. Seekers at the need score line of 60
- D. The 7,567 seekers who took the training

#### [day2#lab-2-2] A matched estimate and its balance

Lab 2.2 · 25 min

Match trained to untrained job seekers on the logit propensity score with a caliper, report a balance table before and after, and set the matched effect on the trained against the truth.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D2_2_match_participants_non.ipynb)

- [ ] Nearest-neighbour matching with a caliper (8 min)
- [ ] Balance table before and after (6 min)
- [ ] The matched effect on the trained (5 min)
- [ ] Set it against the truth (3 min)
- [ ] Report who went unmatched (3 min)
- [ ] ✱ Stretch: Match without replacement and compare the estimate and the balance

### Session 3: Weighting

#### [day2#s3] Weighting

*Session 3*

- Estimate an average effect with inverse probability weights
- Check weighted balance and the effective sample size
- Explain how trimming changes whom the estimate describes

Course map: Day 2 of 4, session 3 of 4

#### [day2#weights-rebuild] Weights make each group stand in for the whole intake

*Some seekers count more than once*

| Seeker | Score | Weight |
| --- | --- | --- |
| Trained | 0.20 | 1 / 0.20 = 5 |
| Trained | 0.80 | 1 / 0.80 = 1.25 |
| Untrained | 0.20 | 1 / 0.80 = 1.25 |
| Untrained | 0.80 | 1 / 0.20 = 5 |

- A rare kind of trainee counts for many, so both groups get the intake's mix of covariates
- This is inverse probability weighting (IPW): each group's weighted mean, over the sum of its own weights (the Hájek estimate)
- Target: the average effect over everyone (ATE)

#### [day2#weights-explode] What happens when some scores are close to zero?

*The whole intake, weighted*

- **1,993** largest weight
- **370** effective sample size: how many equally weighted seekers the 7,567 trained are worth
- **0.50** weighted SMD of prior wage
- **15.1** weighted ATE, points (truth 10.2)

> **What goes wrong.** Poor overlap turns into a handful of enormous weights; balance fails and the estimate follows a few seekers.

#### [day2#weight-spread-worked] Read the spread of the weights, not only the largest

*The trained seekers' weights, worked*

| Weights of the 7,567 trained | Value |
| --- | --- |
| A quarter below | 2.1 |
| Median | 4.0 |
| A quarter above | 8.2 |
| Mean | 9.4 |
| Largest | 1,993 |

1. A weight is 1 / score: the median, 4.0, means a score of 0.25.
2. The largest, 1,993, means a score of about 0.0005.
3. The mean is over twice the median: the tail pulls it up.
4. Each group's weights should add up to about the intake, 60,000. The untrained reach 60,025; the trained 71,472, 19% too many.

#### [day2#trimming] What changes if we keep only scores from 0.05 to 0.95?

*Inside the band*

Dropping the seekers outside the band is called trimming.

|  | All seekers | Trimmed |
| --- | --- | --- |
| Seekers kept | 60,000 | 36,250 (60.4%) |
| Largest weight | 1,993 | 20 |
| Effective size of the trained | 370 | 4,189 |
| Largest weighted \|SMD\| | 0.50 | 0.03 |
| Weighted estimate, points | 15.1 | 11.0 |
| Truth, points | 10.2 | 11.1, for the seekers kept |

#### [day2#who-trimming-drops] Trimming drops men and the better paid more often

*The population of the answer*

| Item | Value |
| --- | --- |
| Men dropped | 45.0% |
| Women dropped | 32.9% |
| Region R12 dropped | 44.3% |
| Region R07 dropped | 35.7% |

Women are 37% of the dropped and 50% of the kept. Mean prior wage: 9.3 thousand riyals dropped, 3.1 kept. Mean months unemployed: 6.8 dropped, 14.0 kept.

The trimmed effect describes a poorer, longer-unemployed and more female population than the intake.

#### [day2#weights-for-att] Change the weights and you change the population the answer is about

*Weights for each estimand*

| Estimand | Trained weight | Untrained weight | Estimate | Truth |
| --- | --- | --- | --- | --- |
| ATE, all seekers | 1 / score | 1 / (1 - score) | 15.1 | 10.2 |
| ATE, trimmed seekers | 1 / score | 1 / (1 - score) | 11.0 | 11.1 |
| ATT | 1 | score / (1 - score) | 12.8 | 11.0 |

The ATT weights never divide by a tiny score for the trained, so the extreme weights disappear.

#### [day2#check-weights] What should the report say after trimming?

*Checkpoint*

**Question:** After trimming scores outside 0.05 to 0.95, the weighted estimate is 11.0 points on 36,250 of 60,000 seekers. Which sentence belongs in the report?

- A. Training raised employment by 11 points across the intake
- B. Training raised employment by 11 points among seekers with comparable counterparts, a group with fewer men and fewer well-paid seekers than the intake
- C. Training raised employment by 11 points after outliers were removed
- D. The estimate cannot be reported because 40% of the data were dropped

#### [day2#lab-2-3] Weights and trimming

Lab 2.3 · 25 min

Estimate the average effect of training with inverse probability weights, check weighted balance and effective sample size, then trim extreme scores and report whom trimming drops by sex and region.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D2_3_estimate_effect_inverse.ipynb)

- [ ] Inverse probability weights for the average effect (6 min)
- [ ] Weighted balance and effective sample size (5 min)
- [ ] The weighted estimate against the truth (4 min)
- [ ] Trim scores outside 0.05 to 0.95 and re-estimate (5 min)
- [ ] Who trimming drops, by sex and region (5 min)
- [ ] ✱ Stretch: Weights for the effect on the trained, and its estimate

### Session 4: Combining outcome and treatment models

#### [day2#s4] Combining outcome and treatment models

*Session 4*

- Fit an outcome model for each arm and predict both potential outcomes
- Compute the augmented inverse probability weighted estimate and its standard error
- Rank several estimates of one effect against the truth and explain the order

Course map: Day 2 of 4, session 4 of 4

#### [day2#two-models] Two routes to the average effect, and one that uses both

*Who trains, or who finds work*

- **Model who trains, then weight.** 15.1 points untrimmed; the truth is 10.2.
- **Model who finds work.** Fit employment on the covariates in each arm; predict every seeker trained and untrained; average the difference: an outcome model, or g-computation. 9.9 points.

Augmented inverse probability weighting (AIPW) adds to the outcome model's prediction a weighted average of its own errors (Robins, Rotnitzky and Zhao 1994).

#### [day2#aipw-formula] What if one of the two models is wrong?

*Prediction plus correction*

```python
# file: Lab 2.4
psi = (mu1 - mu0
       + t * (y - mu1) / ps
       - (1 - t) * (y - mu0) / (1 - ps))
est = psi.mean()                      # 9.4 points
se = psi.std(ddof=1) / np.sqrt(len(psi))   # 95% interval 6.3 to 12.5
```

- Outcome model right: its errors average to zero, whatever the weights
- Propensity model right: the weighted errors repair the outcome model's bias
- Right when either model is right: the estimate is doubly robust

> **Recap.** The standard error is how far an estimate typically moves from sample to sample.

#### [day2#aipw-worked] From the outcome model to an estimate with an interval

*One estimate, worked*

1. The outcome model alone gives 9.9 points; AIPW gives 9.4.
2. So the weighted mean of that model's errors is 9.4 - 9.9, about -0.5 points.
3. The spread of the per-seeker values psi gives the standard error: 1.6 points.
4. The interval is 9.4 ± 1.96 × 1.6 = 9.4 ± 3.1, so 6.3 to 12.5.
5. A bootstrap that refits both models gives 6.1 to 11.9, about as wide.
6. Why so wide: the seeker with a weight of 1,993 brings 1,993 times its error into psi.

> **Before you report AIPW,** look at overlap again: extreme weights sit in its correction.

#### [day2#ranking] Five estimates, each set against the truth of its own estimand

*Two days of estimates*

| Estimator | Target | Estimate | Truth | Error |
| --- | --- | --- | --- | --- |
| Naive difference | ATE | -4.2 | 10.2 | 14.4 |
| Matching | ATT | 11.7 | 11.0 | 0.7 |
| Inverse probability weights | ATE | 15.1 | 10.2 | 4.9 |
| Outcome model | ATE | 9.9 | 10.2 | 0.3 |
| Augmented weighting | ATE | 9.4 | 10.2 | 0.8 |

#### [day2#break-a-model] Break one model on purpose. Does AIPW hold?

*True effect: 10.2 points*

| Weak model (sex and region only) | Single-model estimate | AIPW |
| --- | --- | --- |
| Weak propensity model | IPW: -3.8 | 9.9 |
| Weak outcome model | outcome model: -3.8 | 18.2 |

> **What goes wrong.** With the outcome model broken, AIPW leans on the weights, and the extreme ones throw it 8 points off. Double robustness does not repair poor overlap.

#### [day2#for-the-director] Two sentences a director can repeat

*For the director*

- "Across the 2024 and 2025 intakes, taking the training track raised the chance of finding a job within 12 months by about 9 percentage points (95% interval 6 to 13). This holds if age, sex, education, months unemployed, prior wage and region capture why seekers took the training."

- The estimand, the number with its interval, one assumption
- No method names; the memo carries them

#### [day2#check-aipw] When does augmented weighting protect you?

*Checkpoint*

**Question:** An analyst says: "I used augmented weighting, so my estimate is safe even if my models are wrong." When is that claim true?

- A. Always, because AIPW combines two models
- B. When a confounder is missing from both models
- C. When at least one of the two models is right and overlap is adequate
- D. When the sample has more than 10,000 rows

#### [day2#lab-2-4] Augmented weighting and a ranking

Lab 2.4 · 25 min

Estimate the training effect with augmented inverse probability weighting, break one of its two models on purpose, and rank the naive, regression, matching, weighting and augmented estimates against the truth.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D2_4_estimate_augmented_weighting.ipynb)

- [ ] Outcome models for each arm (6 min)
- [ ] The augmented estimate with its standard error (7 min)
- [ ] Rank five estimates against the truth (5 min)
- [ ] Break one model on purpose and re-run (4 min)
- [ ] Two sentences for the director (3 min)
- [ ] ✱ Stretch: A bootstrap interval for the augmented estimate

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **Overlap first.** It decides whom the estimate can speak for. Report who lacks it, by sex and region.
- **Balance, not accuracy.** Judge the propensity model by the SMD table. Print the largest weight and the effective sample size.
- **One right model.** AIPW needs one of two, and overlap. None of them fixes a confounder outside the file.

#### [day2#next] Day 3: Regions over time

*Next*

Tomorrow the question moves from seekers to regions: the wage subsidy that reached ten regions in four years, and the apprenticeship that only region R11 has. Finish any lab at home.
