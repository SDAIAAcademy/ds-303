---
course: "Causal Inference from Observational Data"
code: "DS-303"
version: "2027.3.1"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-303/slides/day3.html"
---

# Causal Inference from Observational Data

## Day 3: Panels and timing

Difference-in-differences, event studies, staggered adoption and synthetic control on the regional panel

#### [day3#title] Panels and timing

*SDAIA Academy · Causal Inference from Observational Data*

Day 3: Difference-in-differences, event studies, staggered adoption and synthetic control on the regional panel

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-303

#### [day3#agenda] Panels and timing

*Today*

- **Session 1 · Difference-in-differences**: Comparing changes, not levels, removes fixed differences between regions when trends would have been parallel
- **Session 2 · Event studies**: Leads and lags turn one estimate into a path over time; the leads test the comparison, not the assumption itself
- **Session 3 · Staggered adoption**: With adoption in different years and effects that grow, two-way fixed effects compares new adopters with old ones; group-time estimators do not
- **Session 4 · Synthetic control**: One treated region gets a weighted mix of untreated regions as its comparison, judged by its fit before and by placebos after

#### [day3#review-day2] What does the effective sample size tell you?

*Review of Day 2*

**Question:** A weighted estimate uses 7,567 trained seekers; their effective sample size is 370. What does that say?

- A. 7,197 trained seekers had missing values
- B. A few trained seekers with very large weights carry most of the estimate
- C. The propensity model has too many covariates
- D. The estimate is biased by exactly the missing share

### Session 1: Difference-in-differences

#### [day3#s1] Difference-in-differences

*Session 1*

- Compute a two-by-two difference-in-differences by hand and by regression
- State the parallel trends assumption for a regional programme
- Read pre-period trends as evidence for or against it

Course map: Day 3 of 4, session 1 of 4

#### [day3#compare-changes] Compare changes, not levels, and a fixed difference between regions drops out

*Difference-in-differences*

| Mean placement, % | 2018 to 2020 | 2021 to 2026 | Change |
| --- | --- | --- | --- |
| First adopters (R01, R02) | 34.32 | 42.90 | 8.58 |
| Never treated (R11, R12, R13) | 33.42 | 37.79 | 4.37 |
| Difference | 0.90 | 5.11 | 4.21 |

- The first adopters placed more already before 2021
- Both groups rose after 2020: the national recovery
- The difference of the changes is the estimate: 4.21 percentage points

> **In plain words.** Subtract each group's before from its after, then subtract the two changes. Fixed gaps and shared shocks cancel.

#### [day3#parallel-trends] Parallel trends: without the subsidy, both groups would have changed alike

*The assumption*

- **What it allows.** Any fixed difference in levels between regions; any shock that hits all regions alike, such as the 2020 dip.
- **What breaks it.** A region chosen because its placement was falling; a local boom; employers who wait for an announced subsidy.

It is about the years after adoption, which nobody observes untreated. The years before give evidence, never proof.

#### [day3#did-regression] The regression gives the same 4.21, and its standard error needs care

*Lab 3.1, task 4*

```python
# file: Lab 3.1
fit = smf.ols("placement_rate ~ treated:post + C(region) + C(year)", d) \
         .fit(cov_type="cluster", cov_kwds={"groups": d["region"]})
fit.params["treated:post"]   # 4.21, clustered standard error 0.12
```

This is a two-way fixed-effects regression: one term per region, one per year. The term treated:post is 1 for a first adopter from 2021 on.

> **What goes wrong.** Five regions are five clusters. The usual clustered standard error is unreliable with so few; report it with that caveat, or use a wild cluster bootstrap or randomisation inference.

#### [day3#pre-trends-first] The gap was flat before 2021 and grew every year after

*Lab 3.1, task 5*

| Item | Value |
| --- | --- |
| 2018 | 0.83 |
| 2019 | 1.32 |
| 2020 | 0.55 |
| 2021 | 2.57 |
| 2023 | 4.68 |
| 2026 | 7.38 |

Gap in placement, first adopters minus never treated, points. Slope before adoption: -0.14 a year. The estimate (4.21) against the truth for these regions (4.10).

#### [day3#did-by-year-worked] The 4.21 averages six yearly gaps, each above the gap before 2021

*Lab 3.1, worked*

| Year | Gap | Gap minus 0.90 |
| --- | --- | --- |
| 2018 to 2020, mean | 0.90 |  |
| 2021 | 2.57 | 1.67 |
| 2022 | 3.64 | 2.74 |
| 2023 | 4.68 | 3.78 |
| 2024 | 5.89 | 4.99 |
| 2025 | 6.52 | 5.62 |
| 2026 | 7.38 | 6.48 |

1. Before 2021 the gap was 0.83, 1.32 and 0.55: a mean of 2.70 / 3 = 0.90.
2. Subtract 0.90 from each later gap: that removes the fixed difference between the groups.
3. The six results run from 1.67 in 2021 to 6.48 in 2026.
4. Their mean is 25.28 / 6 = 4.21, the estimate of the last two slides.

> **In plain words.** One estimate hides an effect that grew almost fourfold; a director needs the path too.

#### [day3#did-by-sex] Report the effect for women and men, not only the total

*Responsible use*

- **4.21** all job seekers, points
- **5.58** women, points
- **3.10** men, points

Lab 3.1 stretch, first adopters against the never treated. A subsidy that helps women more is a finding the programme team needs, and an average hides it.

#### [day3#check-did] What does difference-in-differences remove?

*Checkpoint*

**Question:** The first adopters placed 0.9 points more than the never-treated regions before 2021, and placement rose everywhere after 2020. Which of these does difference-in-differences remove?

- A. A faster underlying trend in the first adopters
- B. A dip in the first adopters' placement the year before adoption
- C. Year-to-year noise in each region
- D. Both the fixed 0.9-point gap and the common rise after 2020

#### [day3#lab-3-1] First adopters, two by two

Lab 3.1 · 25 min

Estimate the wage subsidy's effect for the two regions that adopted first against the never-treated regions, by hand and by regression with clustered errors, and plot the years before adoption.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D3_1_estimate_effect_first.ipynb)

- [ ] Pick the first adopters and the never-treated regions (4 min)
- [ ] Plot both groups' placement by year (5 min)
- [ ] The two-by-two difference by hand (5 min)
- [ ] The same estimate by regression with clustered errors (6 min)
- [ ] Set it against the truth and read the pre-trends (5 min)
- [ ] ✱ Stretch: The same estimate for women and for men

### Session 2: Event studies

#### [day3#s2] Event studies

*Session 2*

- Estimate effects by event time from group-time comparisons
- Read leads as a check on parallel trends and on anticipation
- Say what flat leads do and do not prove

Course map: Day 3 of 4, session 2 of 4

#### [day3#group-time] One effect for each cohort and each year, each against the never-treated

*Building blocks*

| Cohort | 2020 | 2021 | 2022 | 2023 | 2024 | 2026 |
| --- | --- | --- | --- | --- | --- | --- |
| 2021 | -0.78 | 2.02 | 3.09 | 4.14 | 5.34 | 6.84 |
| 2022 | -0.46 | -0.04 | 1.71 | 2.47 | 3.70 | 5.43 |
| 2023 | -0.09 | 0.09 | -0.07 | 1.48 | 2.49 | 4.68 |
| 2024 | 0.06 | 0.45 | 0.04 | -1.76 | 2.84 | 4.58 |

Before adoption each cell compares a year with the one before it (a lead); after, with the year before adoption. Callaway and Sant'Anna (2021) build their estimator from these cells.

A cohort is the regions that adopted in the same year. A cell after adoption is a lag.

#### [day3#event-study-plot] The event study: flat before adoption, except the year just before

*Lab 3.2, task 2*

Figure: Group-time effects averaged by event time, intervals from resampling regions within cohorts; crosses mark the truth.

Event time counts years from adoption: 0 is the adoption year, -1 the year before.

#### [day3#event-time-by-cohort] Each point of the event study averages the cohorts, weighted by their regions

*Lab 3.2, worked*

| Cohort | Regions | Year before adoption | Adoption year |
| --- | --- | --- | --- |
| 2021 | 2 | -0.78 | 2.02 |
| 2022 | 3 | -0.04 | 1.71 |
| 2023 | 3 | -0.07 | 1.48 |
| 2024 | 2 | -1.76 | 2.84 |
| Event study | 10 | -0.54 | 1.93 |

1. Event time -1: (2 × -0.78 + 3 × -0.04 + 3 × -0.07 + 2 × -1.76) / 10 = -0.54.
2. Without the 2024 cohort: -1.89 / 8 = -0.24. Two regions make most of the dip.
3. Event time 0: 19.29 / 10 = 1.93; the 2024 cell starts from its dip year.
4. Event time 5 is the 2021 cohort alone: two regions.

#### [day3#anticipation] Employers waited for the announced subsidy: the 2024 cohort dipped in 2023

*Lab 3.2, tasks 3 and 4*

- The 2024 regions' lead in 2023: **-1.76 points**; every other lead within 0.8 of zero
- The subsidy was announced a year ahead; hiring waited
- A dip in the base year inflates every later difference
- Fix: allow one year of anticipation, so each cohort's base is two years before adoption

| Anticipation allowed | Overall effect |
| --- | --- |
| None | 3.73 |
| One year | 3.26 |
| Truth | 3.45 |

> **In plain words.** Anticipation means people react to an expected policy before it starts.

#### [day3#leads-limits] Flat leads support parallel trends; they never prove them

*Reading leads*

- **They show.** Before adoption, adopters and never-treated regions moved together, within the precision 13 regions allow.
- **They cannot show.** That the trends stayed parallel after adoption; and wide intervals can hide a drift that matters.

Methods exist that bound how far post-period trends may depart from the pre-period ones; the synthesis by Roth and colleagues (2023) is the place to start.

#### [day3#twfe-leads-trap] Lead and lag dummies in a fixed-effects regression can mislead under staggered adoption

*A common shortcut*

- Each coefficient mixes effects of other cohorts and other event times
- With effects that grow, the leads can look non-zero, or flat, for the wrong reason
- Build the event study from group-time effects (as in the lab) or an interacted regression (Sun and Abraham 2021)

> **Term.** Staggered adoption: regions start the treatment in different years, here from 2021 to 2024.

#### [day3#check-leads] What should you do about this lead?

*Checkpoint*

**Question:** One cohort's lead in the year before adoption is -1.8 points; its other leads are near zero. The subsidy was announced a year ahead. What should the analysis do?

- A. Allow one year of anticipation, so the cohort's base is two years before adoption
- B. Keep the estimate, since the average of all leads is near zero
- C. Drop difference-in-differences for the whole rollout
- D. Count the year before adoption as treated

#### [day3#lab-3-2] Reading the leads

Lab 3.2 · 25 min

Estimate group-time effects before and after adoption, draw the event-study plot, read the leads cohort by cohort to find the planted anticipation, and re-estimate allowing for it.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D3_2_read_event_study.ipynb)

- [ ] Group-time effects before and after adoption (6 min)
- [ ] The event-study plot by event time (6 min)
- [ ] Read the leads cohort by cohort (6 min)
- [ ] Find the anticipation and allow for it (4 min)
- [ ] Write what the leads do and do not prove (3 min)
- [ ] ✱ Stretch: Drop one never-treated region at a time and watch the leads

### Session 3: Staggered adoption

#### [day3#s3] Staggered adoption

*Session 3*

- Estimate a staggered rollout with two-way fixed effects
- Estimate it with a group-time estimator and aggregate by cohort and overall
- Explain the gap between the two by the comparisons each makes

Course map: Day 3 of 4, session 3 of 4

#### [day3#rollout-table] Ten regions adopted in four years; three never did

*The rollout*

| Cohort | Regions | Years under the subsidy by 2026 |
| --- | --- | --- |
| 2021 | R01, R02 | 6 |
| 2022 | R03, R04, R05 | 5 |
| 2023 | R06, R07, R08 | 4 |
| 2024 | R09, R10 | 3 |
| never | R11, R12, R13 | 0 |

The effect grows by about one point a year after adoption. That growth is what misleads the usual regression.

#### [day3#twfe-vs-staggered] Two-way fixed effects misses by a point; the group-time estimator by 0.2

*Lab 3.3, tasks 1 to 3*

- **2.49** two-way fixed effects, points
- **3.26** group-time, one year of anticipation
- **3.45** truth

Interval: resample regions within each adoption cohort, so every draw keeps all three never-treated regions: 3.07 to 3.41. Not-yet-treated comparison (stretch): 3.23.

With two or three regions per cohort, that interval is too narrow: the truth sits just outside it.

#### [day3#overall-from-cohorts] The overall 3.26 weights each cohort by its regions and its years since adoption

*Lab 3.3, worked*

| Cohort | Regions | Years | Cells | Effect |
| --- | --- | --- | --- | --- |
| 2021 | 2 | 6 | 12 | 3.79 |
| 2022 | 3 | 5 | 15 | 3.57 |
| 2023 | 3 | 4 | 12 | 2.98 |
| 2024 | 2 | 3 | 6 | 1.97 |

1. Each region-year after adoption is one cell: 12 + 15 + 12 + 6 = 45.
2. Overall: (12 × 3.79 + 15 × 3.57 + 12 × 2.98 + 6 × 1.97) / 45 = 3.26.
3. The 2021 cohort's six years, with their larger late effects, fill 12 cells; the 2024 cohort fills 6.
4. So a new region's first year brings about 1.9 points (Lab 3.2), not 3.26.

#### [day3#forbidden-comparisons] Using early adopters as controls erases the late adopters' effect

*Lab 3.3, task 4*

| 2023 cohort compared with | Estimate |
| --- | --- |
| Never-treated regions | 2.98 |
| 2021 cohort, already treated | 0.00 |
| Truth for the 2023 cohort | 3.08 |

Over the years compared, the 2021 cohort's own effect kept growing by about a point a year. As a control, that growth is subtracted from the 2023 cohort.

> **Term.** A forbidden comparison uses an already-treated region as the control. The estimators on the next slide avoid it.

#### [day3#staggered-tools] Several estimators avoid the forbidden comparisons

*Tools*

- **Group-time effects.** Callaway and Sant'Anna: did for R; the course's U.att_gt in Python.
- **Interacted regression.** Sun and Abraham: one term per cohort and event time, averaged afterwards.
- **Switching estimators.** de Chaisemartin and D'Haultfœuille, for treatments that switch on and off.

Recommended estimators change as the literature settles: check the current guidance before a report.

#### [day3#explain-gap] Three sentences that explain the gap

*Lab 3.3, task 5*

- "The usual regression gives 2.5 points because part of it compares regions that adopted later with regions that had adopted earlier, whose placement was still rising as their effect grew. The group-time estimator compares each cohort only with regions that never had the subsidy and gives 3.3 points. Both still assume that, without the subsidy, adopting regions would have moved in parallel with the never-treated ones."

#### [day3#check-staggered] Why is two-way fixed effects too low here?

*Checkpoint*

**Question:** With adoption in four years and an effect that grows each year, two-way fixed effects gives 2.49 points; the truth is 3.45. Why?

- A. Thirteen regions are too few for any estimator
- B. Region fixed effects absorb part of the subsidy's effect
- C. It uses regions that adopted earlier as controls while their effect is still growing
- D. The 2024 cohort's anticipation dip

#### [day3#lab-3-3] Two-way fixed effects against a staggered estimator

Lab 3.3 · 25 min

Estimate the wage subsidy rollout with two-way fixed effects and with a group-time estimator, set both against the truth and explain the gap by the already-treated comparisons.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D3_3_estimate_rollout_two.ipynb)

- [ ] Two-way fixed effects with clustered errors (5 min)
- [ ] The staggered estimator, overall and by cohort (6 min)
- [ ] Both against the truth (4 min)
- [ ] Find the forbidden comparisons (6 min)
- [ ] Explain the gap in three sentences (4 min)
- [ ] ✱ Stretch: Not-yet-treated regions as the comparison in place of the never-treated

### Session 4: Synthetic control

#### [day3#s4] Synthetic control

*Session 4*

- Build donor weights that reproduce the treated region before the change
- Read the gap after the change against the pre-period fit
- Run in-space placebos and compute a rank-based p-value

Course map: Day 3 of 4, session 4 of 4

#### [day3#one-treated-region] With one treated region, build its comparison from a mix of the others

*Synthetic control*

1. **1 · Donors** the 12 regions without the apprenticeship
2. **2 · Weights** non-negative, adding to 1, fitted on 20 quarters before 2023
3. **3 · Gap** R11 minus its synthetic after 2023
4. **4 · Placebos** the same for every donor

The donor pool is the untreated regions the mix may use. It must exclude regions with a similar programme or a shock of their own.

> **Takeaway.** No extrapolation: the synthetic region is inside the range of real ones (Abadie, Diamond and Hainmueller 2010).

#### [day3#synthetic-fit] Synthetic R11 tracks the real region within 0.26 points for five years

*Lab 3.4, tasks 1 and 2*

Figure: Weights: R07 0.29, R12 0.26, R13 0.19, R10 0.10, others below 0.08. Mean gap after 2023: 2.89 points.

Pre-period fit is how closely the synthetic tracks the real region before 2023. A close fit makes the later gap believable.

#### [day3#placebos] Region R11's post-to-pre error ratio is four times the next region's

*Lab 3.4, tasks 3 and 4*

| Item | Value |
| --- | --- |
| R11 | 11.65 |
| R10 | 2.58 |
| R03 | 2.07 |
| R01 | 1.99 |
| R13 (lowest) | 0.73 |

Rank 1 of 13: p = 1/13 = 0.077, the smallest this design can give.

> **In plain words.** A placebo pretends a donor region got the programme and runs the same method on it. The ratio divides the misfit after 2023 by the misfit before.

#### [day3#rank-test-worked] The placebo p-value is a count of regions, so the design sets its floor

*Lab 3.4, worked*

1. Before 2023, synthetic R11 misses the real region by 0.26 points.
2. After 2023 the ratio is 11.65, so the misfit is about 11.65 × 0.26 = 3.0 points.
3. The 12 donors get the same test; their ratios run from 0.73 to 2.58.
4. With no effect, R11's ratio is one draw among 13: any rank is equally likely.
5. p = 1 / 13 = 0.077. Had R11 ranked third, p = 3 / 13 = 0.23.
6. Reaching 0.05 needs rank 1 among at least 20 regions.

> **With 13 regions, 0.077 is the strongest result the design allows.**

#### [day3#scm-truth] The gap is 2.89 points; the truth is 2.72, and a false start shows nothing

*Lab 3.4, task 5 and stretch*

- **2.89** mean gap after 2023, points
- **2.72** true mean effect
- **+0.16** gap in 2021 and 2022 with a false start in 2021

The in-time placebo fits on 2018 to 2020 only and pretends the programme began in 2021. A large gap there would mean the method finds effects where none exist.

#### [day3#scm-when] Synthetic control needs a long, well-fitted past and an untouched donor pool

*When to use it*

- Many periods before the change (here 20 quarters)
- Donors free of the programme and of large shocks of their own
- A treated unit inside the range of the donors, not an outlier

- **What goes wrong.** A treated region with the highest graduate employment of all cannot be matched by any mix: the pre-fit fails and the gap means nothing.

#### [day3#check-scm] What does the placebo rank tell you?

*Checkpoint*

**Question:** Region R11's post-to-pre error ratio is the largest of the 13 regions. What can the report claim?

- A. The effect is significant at the 1% level
- B. If the programme had no effect, a ratio this extreme would arise for 1 region in 13, so p is about 0.077
- C. The effect is 11.65 points
- D. Graduate employment trends were parallel in all regions

#### [day3#lab-3-4] A synthetic region R11 and placebos

Lab 3.4 · 25 min

Build a synthetic control for region R11, the only region with the graduate apprenticeship, read the gap after 2023, and run a placebo for every donor region.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D3_4_build_synthetic_control.ipynb)

- [ ] Donor weights from the pre-period (6 min)
- [ ] Pre-period fit and the gap after 2023 (5 min)
- [ ] In-space placebos for every donor (7 min)
- [ ] Rank the post-to-pre error ratios (4 min)
- [ ] Set the gap against the truth (3 min)
- [ ] ✱ Stretch: An in-time placebo with a false start in 2021

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **Read the leads.** Cohort by cohort, with intervals. A dip before adoption is a story to find out, not noise.
- **Never-treated controls.** With staggered adoption and growing effects, early adopters are not controls for late ones.
- **One region, many placebos.** Fit the past, run every donor, and state that 13 regions allow p = 0.077 at best.

#### [day3#next] Day 4: Thresholds and credibility

*Next*

Tomorrow the need score line of 60, the checks a discontinuity must pass, how strong a hidden confounder must be, and the design memo that starts your capstone.
