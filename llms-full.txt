---
course: "Causal Inference from Observational Data"
code: "DS-303"
version: "2027.5.1"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-303/"
---

# Causal Inference from Observational Data

Turn a programme question into an estimand, decide from a causal graph what to adjust for, and estimate effects where no experiment was run, each with its diagnostic, a sensitivity analysis and the assumptions stated

Participants answer causal questions where no experiment was run. For a fictional public employment agency whose wage subsidy reached regions in different years, they write each question as an estimand, draw a causal graph to decide what to adjust for, and estimate effects with matching and weighting, staggered difference-in-differences, synthetic control and regression discontinuity. The synthetic data carry known true effects, and each analysis ends with a sensitivity analysis and a plain list of assumptions.

- **Audience:** Practitioners. Analysts and data scientists who have completed the level 200 set or can show equivalent work: an analysis or model they built, validated and can explain.
- **Prerequisites:** DS-205 Designing and Reading Experiments; DS-301 Regression and Generalised Linear Modelling; Explains why randomisation removes confounding; Setup: a laptop CPU with uv, or Google Colab. Nothing calls or downloads a model. Two hours of pre-work on potential outcomes (labs/P0_prework_potential_outcomes.ipynb) with its entry quiz before Day 1; see labs/README.md.
- **Case study:** A public employment agency: The case organisation is a fictional public employment agency (جهة عامة للتوظيف) working in 13 fictional regions, and all of its data are synthetic, generated with a fixed seed and carrying known true effects: 60,000 job seekers of the 2024 and 2025 intakes with a training track offered by a need score cut-off of 60, a nine-year regional panel in which a wage subsidy reached ten regions in four different years with an effect that grows, and a quarterly series in which one region, R11, alone started a graduate apprenticeship. Planted problems (a collider and a bad control among the candidate variables, training that goes to the hardest cases, almost no trained seekers above a prior wage of 15,000 riyals, a growing effect that misleads two-way fixed effects, employers who waited for the announced subsidy, caseworkers who lifted scores over the line, an earlier estimate made without education) are each found by a named lab; participants work as an evaluation analyst answering the director of programme evaluation, with the data governance officer on what the data rules allow.

## Outcomes

- LO1 (Applied): Draft a causal graph (directed acyclic graph, DAG) and derive a valid adjustment set, naming colliders and bad controls, given three programme questions with candidate variables
- LO2 (Applied): Apply propensity-score matching and inverse probability weighting with overlap and balance checks, given job-seeker records with a known true training effect
- LO3 (Applied): Apply difference-in-differences with a leads-and-lags plot and an estimator suited to staggered adoption, given a regional panel with adoption in four years and a growing effect
- LO4 (Applied): Implement synthetic control and regression discontinuity, each with its standard diagnostic, given a single-adopter region and an eligibility score with a cut-off
- LO5 (Performance): Defend an identification strategy for a new causal question against at least two alternatives, given a policy question, a data inventory and access limits
- LO6 (Performance): Evaluate an estimate's sensitivity to unmeasured confounding and state how strong a confounder would need to be to overturn it, given an estimate from the participant's own analysis

## Day 1: Questions, estimands and graphs

Write the question before the method, and let the graph decide what to adjust for

#### [day1#title] Questions, estimands and graphs

*SDAIA Academy · Causal Inference from Observational Data*

Day 1: Write the question before the method, and let the graph decide what to adjust for

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-303

#### [day1#agenda] Questions, estimands and graphs

*Today*

- **Session 1 · From a question to an estimand**: A causal question becomes a quantity with a population, a contrast, an outcome and a time before any method is chosen
- **Session 2 · Causal graphs**: A causal graph writes down which variables cause which; its paths show where association comes from
- **Session 3 · What to adjust for**: The backdoor criterion picks an adjustment set; colliders, mediators and other bad controls stay out
- **Session 4 · Why naive comparisons fail**: Simulated data with a known effect show how confounding and collider bias move an estimate, and why randomisation does not

#### [day1#course-map] The course at a glance

*Causal Inference from Observational Data*

#### [day1#course-assumes] What this course assumes

*Before we start*

- A confounder affects both who gets a programme and the outcome, so a plain comparison mixes it with the effect.
- Randomisation lets chance decide who gets a programme, so no confounder can.
- Bias is how far a method lands from the truth on average; more rows do not shrink it.
- Regression relates an outcome to several measured traits, its covariates, at once.
- To adjust for a covariate is to compare people who are alike on it.

More depth: DS-205 (randomisation), DS-301 (regression).

### Session 1: From a question to an estimand

#### [day1#s1] From a question to an estimand

*Session 1*

- Write a causal question as potential outcomes
- Distinguish the average effect, the effect on the treated and the effect on the untreated
- Name the five parts of an estimand for a programme request

Course map: Day 1 of 4, session 1 of 4

#### [day1#no-experiment-was-run] A public employment agency ran three programmes and randomised none of them

*The case*

- **Training track.** Offered to job seekers with a need score of 60 or more; 7,567 of 60,000 seekers in the 2024 and 2025 intakes took it.
- **Wage subsidy.** Reached ten of 13 regions in four different years, 2021 to 2024. Three regions still have none.
- **Graduate apprenticeship.** Started in one region, R11, in the first quarter of 2023. No other region has it.

The agency is the case organisation of the course and is fictional; all data are synthetic with known true effects, so every estimate this week can be set against the truth.

#### [day1#two-outcomes-one-seen] Seeker A trained and found work. Did the training help?

*One seeker at a time*

| Seeker | Trained | Employed if trained | Employed if not |
| --- | --- | --- | --- |
| A | yes | 1 | ? |
| B | yes | 1 | ? |
| C | no | ? | 1 |
| D | no | ? | 0 |
| E | no | ? | 1 |
| F | yes | 0 | ? |

- The two columns are a seeker's potential outcomes: with the training, and without it
- The effect for one seeker is the difference between them
- One of the two is always missing: this is a **missing-data problem**
- Every method this week fills the question marks with an assumption

#### [day1#ate-att-atu] An effect can be averaged over three different groups

*The same six seekers, both outcomes known*

- **0.33** average treatment effect (ATE): all six
- **0.67** effect on the treated (ATT): the three trained
- **0.00** effect on the untreated (ATU): the three untrained
- **0.00** naive difference: trained minus untrained, as the data show them

> **What goes wrong.** The naive comparison says the training did nothing, while it helped two of the three who took it.

#### [day1#five-parts] An estimand is the effect you want to know, stated in five parts

*From a request to a quantity*

1. **1 · Population** whose effect, when
2. **2 · Contrast** treatment against what
3. **3 · Outcome** measured how
4. **4 · Time** by when
5. **5 · Summary** a difference in shares, in points

> **Takeaway.** The kind of effect (ATE, ATT, ATU, an effect at a cut-off) follows from the population.

#### [day1#three-requests] Three requests, to be turned into estimands

*The director's questions*

| Request | Who it is about | Kind |
| --- | --- | --- |
| R1 · Did training raise employment for those who took it? | the trained seekers | ATT |
| R2 · How much would placement rise if the three regions without the subsidy got it? | regions R11, R12, R13 | ATU |
| R3 · Does offering training help seekers right at the line of 60? | seekers at a score of 60 | effect of the offer, taken up or not: intention to treat (ITT), at the cut-off |

Each answer also needs an assumption: no file shows a trained seeker untrained, a subsidy in a region that never had one, or the effect at 55.

#### [day1#estimand-before-estimator] Five steps, from the request to the report

*The order of work*

1. The question in the requester's words
2. The estimand: five parts and a kind
3. The assumption that makes it computable, from a graph or a design
4. The estimator, the method that computes it, and its checks
5. How far the answer depends on the assumption

- **This week.** Day 1 does steps 1 to 3. Days 2 to 4 add estimators and their checks. Day 4 ends with step 5 and a design memo that holds all five.

> **What goes wrong.** Starting from "which method should I use?" lets the method choose the question.

#### [day1#check-estimand] Which kind of effect does this request ask for?

*Checkpoint*

**Question:** The director asks: "The minister wants to know what the training did for the 7,567 seekers who actually took it." Which estimand fits?

- A. The average effect over all 60,000 seekers
- B. The average effect on the seekers who took the training
- C. The difference in employment between trained and untrained seekers
- D. The effect for seekers whose need score is exactly 60

#### [day1#lab-1-1] Three requests as estimands

Lab 1.1 · 25 min

Rewrite three requests from the agency's director as estimands with population, contrast, outcome, time and summary measure, then check the kind of effect each asks for against the key.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D1_1_rewrite_three_requests.ipynb)

- [ ] Read the three requests and the data inventory (4 min)
- [ ] Write request R1 as an estimand (6 min)
- [ ] Write request R2 as an estimand (5 min)
- [ ] Write request R3 as an estimand (5 min)
- [ ] Check against the key and name what the data lack (5 min)
- [ ] ✱ Stretch: Write a request from your own work as an estimand

### Session 2: Causal graphs

#### [day1#s2] Causal graphs

*Session 2*

- Draw a causal graph from a description of a programme
- Classify chains, forks and colliders on a path
- List every path between a treatment and an outcome and say which are open

Course map: Day 1 of 4, session 2 of 4

#### [day1#arrows-are-claims] Every arrow is a claim, and every missing arrow is a stronger one

*Drawing a programme*

- A **node** is a variable; an **arrow** says it can change the variable it points to
- Nothing loops back to itself. The drawing is a causal graph, or directed acyclic graph (DAG)
- A missing arrow says "no effect at all"
- The graph comes from knowledge of the programme, not from the data

- **At the agency.** The evaluation unit drew the training graph from the eligibility rules, caseworker practice and the labour market: 14 variables, 28 arrows.

#### [day1#three-junctions] Three shapes, and what adjusting for the middle does to each

*The building blocks of a path*

A path is any route along arrows, in either direction. An open path makes its two ends move together.

- **Chain.** `trained → interviews → employed` Open. Adjusting for the middle closes it.
- **Fork.** `trained ← months → employed` Open. Adjusting for the middle closes it.
- **Collider: two arrows meet.** `trained → survey ← employed` Closed. Adjusting for the middle, or anything it causes, opens it.

#### [day1#training-graph] What role does each variable play between training and employment?

*The agency's graph, simplified*

Figure: The full graph also has the need score (caused by five of the covariates) leading to the offer.

- The six covariates point to both: confounders
- Interviews carry part of the effect: a mediator
- The survey reply is caused by both: a collider
- Distance changes training, shares no cause with employment and reaches it only through training: an instrument. So is the offer, among seekers alike on the covariates

#### [day1#seventy-paths] Seventy paths join training and employment. How many are the effect?

*Paths, counted by code*

- **70** paths in all
- **2** causal: direct and through interviews
- **58** backdoor paths: the first arrow points into training
- **10** other: turn at a collider

A backdoor path carries association from common causes, not effect.

#### [day1#open-backdoors] Which of the 70 paths are open before we adjust for anything?

*With nothing adjusted*

| Kind of path | Open | Blocked |
| --- | --- | --- |
| Causal | 2 | 0 |
| Other (through a collider) | 0 | 10 |
| Backdoor | 19 | 39 |

Nineteen open backdoor paths: the naive comparison is confounded.

The need score, made up from the covariates, is a collider on 46 paths and the only block on 39 of them. Adjusting for it alone would open those 39.

#### [day1#paths-by-hand] Two questions sort any path: where does the first arrow point, and do arrowheads meet?

*Sorting paths by hand*

1. `trained ← months_unemployed → employed_12m` The first arrow points into training: a backdoor path. Nothing meets: open. Adjust for months unemployed to block it.
2. `trained → interviews_6m → employed_12m` Every arrow points forward: causal. Leave it open.
3. `trained → survey_responded ← employed_12m` Two arrowheads meet at the reply, a collider: blocked. Adjusting for the reply opens it.
4. `trained ← age → need_score ← education → employed_12m` A backdoor path, blocked at the need score, a collider on 46 paths.

#### [day1#graphs-in-code] A graph in code can be tested, not only drawn

*Tools*

```python
# file: Lab 1.2
g = U.dag("training")          # networkx DiGraph
P = U.paths(g, "trained", "employed_12m")

def kind(path):
    steps = list(zip(path, path[1:]))
    if all(g.has_edge(a, b) for a, b in steps):
        return "causal"
    if g.has_edge(path[1], path[0]):
        return "backdoor"
    return "other"
```

- **DAGitty**: draw in the browser, read what to adjust for
- **DoWhy**: a graph, an estimand and tests of it in Python
- **networkx**: tests whether a set of variables blocks every path
- All three give the same sets for the same graph

#### [day1#check-collider] What happens on this path when you adjust?

*Checkpoint*

**Question:** The path is `trained → survey_responded ← employed_12m`. An analyst keeps only seekers who answered the follow-up survey. What happens to this path?

- A. It closes, so the comparison is cleaner
- B. It carries more of the training effect
- C. It opens, and training and employment become associated through it
- D. Nothing, because no variable was added to a model

#### [day1#lab-1-2] Every path from training to employment

Lab 1.2 · 25 min

Draw the graph for the training track from the evaluation unit's note and compare it with the unit's, list every path between training and employment, label each one causal or backdoor and mark which are open when nothing is adjusted.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D1_2_draw_graph_training.ipynb)

- [ ] Draft the training graph from the unit's note and compare it with the unit's (8 min)
- [ ] List every path between training and employment (3 min)
- [ ] Label each path causal or backdoor (6 min)
- [ ] Mark which paths are open with nothing adjusted (5 min)
- [ ] Explain two paths in words (3 min)
- [ ] ✱ Stretch: Add an arrow you believe is missing and see which paths change

### Session 3: What to adjust for

#### [day1#s3] What to adjust for

*Session 3*

- Apply the backdoor criterion to a candidate adjustment set
- Derive the minimal adjustment sets of a graph
- Justify excluding a collider, a mediator and an instrument

Course map: Day 1 of 4, session 3 of 4

#### [day1#backdoor-criterion] When is a set of variables safe to adjust for?

*The test*

- **1 · It holds no descendant.** Nothing the treatment causes, directly or through others: no mediator, no collider downstream.
- **2 · It blocks every backdoor path.** Remove the arrows out of the treatment; in what is left, the set must d-separate treatment and outcome: block every path between them.

```python
# file: Lab 1.3
def backdoor_ok(g, X, Y, Z):
    if set(Z) & nx.descendants(g, X):
        return False
    g_cut = g.copy()
    g_cut.remove_edges_from(list(g.out_edges(X)))
    return U.d_separated(g_cut, X, Y, Z)
```

This is the backdoor criterion; a set that passes is a valid adjustment set.

#### [day1#five-candidate-sets] Five candidate sets for the training question

*The test, applied*

| Set | Does it pass? |
| --- | --- |
| A · nothing | no: 19 backdoor paths stay open |
| B · age, sex, education, months unemployed, prior wage, region | yes |
| C · B + interviews_6m | no: a descendant of training |
| D · B + survey_responded | no: a descendant, and a collider |
| E · B with region_unemployment for region | yes |

#### [day1#minimal-sets] Each question has its own smallest adjustment sets

*The smallest sets*

| Question | Minimal adjustment sets |
| --- | --- |
| Training → employment | {age, sex, education, months unemployed, prior wage, region} or the same with regional unemployment |
| Wage subsidy → placement | {unemployment before, employer base} |
| Apprenticeship → graduate employment | {university places, industry mix} |

Minimal: no smaller part of the set is valid. Any valid set will do in theory; in practice choose the one you can measure well.

#### [day1#bad-controls] Four kinds of variable stay out of the adjustment set

*What stays out*

- **Mediator: interviews_6m.** Adjusting removes the part of the effect that runs through it.
- **Collider: survey_responded.** Adjusting opens a path that is not causal.
- **Instrument: distance_km, offered.** Valid to add but needless: more noise, and more bias if a confounder is hidden.
- **Collider of covariates: need_score.** Predicts training strongly, but its only road to employment is through the offer.

A bad control is a variable whose adjustment adds bias: the first two are.

#### [day1#other-graphs-traps] Every graph has a mediator and a collider waiting

*The same traps elsewhere*

| Question | Mediator | Collider |
| --- | --- | --- |
| Wage subsidy → placement | subsidised hires | media coverage |
| Apprenticeship → graduate employment | employer sign-ups | graduates staying in the region |

> **What goes wrong.** A report that "controls for subsidised hires" asks what the subsidy did apart from the hires it paid for, which is not the director's question.

#### [day1#not-everything] Adjusting for everything available is not the safe choice

*A common rule of thumb*

- Set D (six covariates plus the survey) adjusts for more, and is biased
- Set C (plus interviews) adjusts for more, and misses part of the effect
- What is measured before treatment is usually safe; what comes after almost never is

- **A working rule.** Adjust for the causes of treatment or outcome measured before treatment, leave out pure instruments, and never adjust for anything the treatment can change.

#### [day1#check-adjustment] Which set should the training analysis use?

*Checkpoint*

**Question:** For the effect of training on employment, which set of variables is valid and leaves nothing harmful in?

- A. Age, sex, education, months unemployed, prior wage, region
- B. The same six plus interviews in the first six months
- C. The need score on its own
- D. Every column in the records file

#### [day1#lab-1-3] Adjustment sets and two traps

Lab 1.3 · 25 min

Write the backdoor test, derive the minimal adjustment sets for three programme questions, and find the seeded collider and bad control with a reason for each exclusion.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D1_3_derive_adjustment_sets.ipynb)

- [ ] Write the backdoor test (7 min)
- [ ] Test five candidate sets for the training question (5 min)
- [ ] Find the minimal sets for the three questions (6 min)
- [ ] Name the collider and the bad control, with reasons (4 min)
- [ ] Check against the reference sets (3 min)
- [ ] ✱ Stretch: Show that adjusting for distance to a centre is valid but needless

### Session 4: Why naive comparisons fail

#### [day1#s4] Why naive comparisons fail

*Session 4*

- Simulate data with a confounder and a known effect
- Compare naive, adjusted and collider-adjusted estimates with the truth
- Explain why the naive training comparison has the wrong sign

Course map: Day 1 of 4, session 4 of 4

#### [day1#randomisation-recap] What would a coin flip do to the training graph?

*The graph with a coin in it*

- The coin alone decides who is treated: every other arrow into treatment is cut
- No arrow into treatment, no backdoor path
- The naive difference then estimates the average effect

- **This course.** No coin was tossed at the agency. Every method this week replaces the coin with an assumption you must state and test.

#### [day1#world-you-wrote] A world you wrote is the only place where the truth is known

*A simulated programme*

```python
# file: Lab 1.4
EFFECT = 1.0
x = g.normal(size=n)                               # the confounder
t = (g.random(n) < 1 / (1 + np.exp(-1.5 * x))).astype(int)
y = 2 + EFFECT * t - 2 * x + g.normal(size=n)
c = t + y + g.normal(size=n)                       # a collider
```

Simulate before you analyse: if a method cannot recover an effect you planted, it will not recover one you do not know.

#### [day1#sim-three-estimates] The true effect is 1.0. What does each estimate say?

*5,000 simulated people*

- **-1.08** naive difference
- **1.04** adjusted for x
- **0.00** adjusted for x and the collider

> **What goes wrong.** Adjusting for x does not protect you: the collider adds its own bias on top of a correct adjustment.

#### [day1#records-four-estimates] The same comparisons on the agency's 60,000 records

*True average effect: 10.2 points*

| Estimate (regression of a yes-or-no outcome) | Effect | Bias |
| --- | --- | --- |
| Naive difference | -4.2 points | -14.4 |
| Adjusted for set B | 11.7 points | 1.5 |
| Set B + interviews | 6.4 points | -3.8 |
| Set B, survey responders only | 4.5 points | -5.7 |

#### [day1#hardest-cases] Who takes the training, and who does not?

*Behind the -4.2 points*

| Item | Value |
| --- | --- |
| Months unemployed, trained | 19.0 |
| Months unemployed, untrained | 10.0 |
| Prior wage, trained (SAR thousand) | 2.8 |
| Prior wage, untrained (SAR thousand) | 5.9 |

The training goes to the hardest cases. Both traits lower the chance of a job with or without training, so the untrained are a flattering comparison.

#### [day1#what-adjustment-cannot] Adjustment fixes only the confounders in the graph and in the file

*The limit*

- A confounder nobody measured (motivation, a family network) stays in the estimate
- No test in the data can prove it is absent
- Two answers: a design that does not need it (Days 3 and 4), or a sensitivity analysis, which asks how strong it would have to be (Day 4)

- **Data rules.** Prior wages sit with another agency. Adding them takes a data-sharing agreement; the data governance officer checks it against the national Data Sharing Policy before anyone joins files.

#### [day1#check-naive] Why is the naive estimate negative?

*Checkpoint*

**Question:** Trained seekers were employed less often than untrained ones (44% against 49%), yet the true effect of training is +10 points. What explains the gap?

- A. The training harmed some seekers and helped others
- B. The sample is too small to see the effect
- C. Employment within 12 months is too short a horizon
- D. Trained seekers had longer unemployment and lower prior wages, which lower employment anyway

#### [day1#lab-1-4] Naive, adjusted and the truth

Lab 1.4 · 25 min

Simulate a confounded programme with a known effect, set naive, adjusted and collider-adjusted estimates against the truth, then make the same three comparisons on the agency's records.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-303/blob/main/labs/D1_4_simulate_confounded_data.ipynb)

- [ ] Simulate a confounded programme with a known effect (6 min)
- [ ] Naive and adjusted estimates against the truth (5 min)
- [ ] Add a collider and adjust for it (5 min)
- [ ] The same comparisons on the agency's records (6 min)
- [ ] One table of biases (3 min)
- [ ] ✱ Stretch: Repeat the simulation 200 times and plot the spread of each estimate

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **Estimand first.** Population, contrast, outcome, time, summary. The kind of effect follows from the population.
- **The graph decides.** Block every backdoor path; adjust for nothing the treatment causes.
- **Naive can flip the sign.** -4.2 points naive, +10.2 true: the training goes to the hardest cases.

#### [day1#next] Day 2: A fair comparison group

*Next*

Tomorrow the six covariates of set B build a comparison group for the trained. Finish any lab at home; each starts from the supplied files.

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

#### [day3#compare-changes] The first adopters place 5.11 points more from 2021. Is that the subsidy?

*The first adopters of the subsidy*

| Mean placement, % | 2018 to 2020 | 2021 to 2026 | Change |
| --- | --- | --- | --- |
| First adopters (R01, R02) | 34.32 | 42.90 | 8.58 |
| Never treated (R11, R12, R13) | 33.42 | 37.78 | 4.36 |
| Difference | 0.90 | 5.11 | 4.21 |

- Both groups rose after 2020: the national recovery
- The first adopters placed more already before 2021
- The difference of the changes is the estimate: 4.21 percentage points

> This is difference-in-differences: subtract each group's before from its after, then subtract the two changes. Fixed gaps and shared shocks cancel.

#### [day3#parallel-trends] Parallel trends: without the subsidy, both groups would have changed alike

*The assumption*

- **What it allows.** Any fixed difference in levels between regions; any shock that hits all regions alike, such as the 2020 dip.
- **What breaks it.** A region chosen because its placement was falling; a boom or a rule change in one group only.

It is about the years after adoption, which nobody observes untreated. The years before give evidence, never proof.

#### [day3#did-regression] The comparison can be written as one regression

*The same estimate in code*

```python
# file: Lab 3.1
fit = smf.ols("placement_rate ~ treated:post + C(region) + C(year)", d) \
         .fit(cov_type="cluster", cov_kwds={"groups": d["region"]})
fit.params["treated:post"]   # 4.21, clustered standard error 0.12
```

Two-way fixed effects: one term per region, one per year. The term treated:post is 1 for a first adopter from 2021 on.

A clustered standard error allows for the years of one region moving together.

> **What goes wrong.** Five regions are five clusters, too few for the usual formula. Report the error with that caveat, or use a wild cluster bootstrap or randomisation inference.

#### [day3#pre-trends-first] How did the gap between the two groups move, year by year?

*First adopters minus never treated, points*

| Item | Value |
| --- | --- |
| 2018 | 0.83 |
| 2019 | 1.32 |
| 2020 | 0.55 |
| 2021 | 2.57 |
| 2023 | 4.68 |
| 2026 | 7.38 |

Slope before adoption: -0.14 a year. The estimate (4.21) is close to the truth for these regions (4.10).

#### [day3#did-by-year-worked] One estimate, rebuilt from six yearly gaps

*The 4.21, worked*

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
3. The mean of the six results is 25.28 / 6 = 4.21, the estimate.

> **In plain words.** One estimate hides an effect that grew almost fourfold, from 1.67 to 6.48; a director needs the path too.

#### [day3#did-by-sex] Report the effect for women and men, not only the total

*Responsible use*

- **4.21** all job seekers, points
- **5.58** women, points
- **3.10** men, points

First adopters against the never treated. A subsidy that helps women more is a finding the programme team needs, and an average hides it.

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

#### [day3#group-time] One effect for each adoption year and each calendar year, against the never-treated regions

*Building blocks*

A cohort is the regions that adopted in the same year. Each cell is a group-time effect, in points.

| Cohort | 2020 | 2021 | 2022 | 2023 | 2024 | 2026 |
| --- | --- | --- | --- | --- | --- | --- |
| 2021 | -0.78 | 2.02 | 3.09 | 4.14 | 5.34 | 6.84 |
| 2022 | -0.46 | -0.04 | 1.71 | 2.47 | 3.70 | 5.43 |
| 2023 | -0.09 | 0.09 | -0.07 | 1.48 | 2.49 | 4.68 |
| 2024 | 0.06 | 0.45 | 0.04 | -1.76 | 2.84 | 4.58 |

Before adoption, a cell compares a year with the one before it: a lead. It should be near zero.

After adoption, it compares a year with the year before adoption: a lag.

#### [day3#event-study-plot] An event study averages the group-time effects by years since adoption

*The whole rollout in one picture*

Figure: Intervals from resampling regions within cohorts. Event time 0 is the adoption year, -1 the year before.

Before adoption: near zero, except -0.54 in the last year. After: from 1.9 up to 6.8.

#### [day3#event-time-by-cohort] Each point averages the cohorts, weighted by their regions

*Two points of the plot, worked*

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

#### [day3#anticipation] Why did placement dip in the 2024 regions a year before the subsidy?

*One lead out of line*

Their lead in 2023 is **-1.76 points**; every other lead is within 0.8 of zero.

- The subsidy was announced a year ahead, and employers waited to hire
- This is anticipation: people react to an expected policy before it starts
- A dip in the base year inflates every later difference
- Fix: allow one year of anticipation, so each cohort's base is two years before adoption

| Anticipation allowed | Overall effect |
| --- | --- |
| None | 3.73 |
| One year | 3.26 |
| Truth | 3.45 |

#### [day3#leads-limits] What do flat leads show, and what can they not show?

*Reading leads*

- **They show.** Before adoption, adopters and never-treated regions moved together, within the precision 13 regions allow.
- **They cannot show.** That the trends stayed parallel after adoption; and wide intervals can hide a drift that matters.

Some methods bound how far the trends may depart after adoption; Roth and colleagues (2023) is the place to start.

#### [day3#twfe-leads-trap] Leads and lags read from one regression can mislead

*A common shortcut*

The shortcut: two-way fixed effects with one indicator for each year since adoption. Here adoption is staggered: regions start in different years, 2021 to 2024.

- Each coefficient mixes effects of other cohorts and other event times
- With effects that grow, the leads can look non-zero, or flat, for the wrong reason
- Build the event study from group-time effects, as in the lab, or from an interacted regression (Sun and Abraham 2021)

#### [day3#check-leads] What should you do about this lead?

*Checkpoint*

**Question:** One cohort's lead in the year before adoption is -1.8 points; its other leads are near zero. The subsidy was announced a year ahead. What should the analysis do?

- A. Allow one year of anticipation, so the cohort's base is two years before adoption
- B. Keep the estimate, since the average of all leads is near zero
- C. Drop difference-in-differences for the whole rollout
- D. Keep the year before adoption as the base and count its dip as effect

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

After adoption, the effect grows by about one point a year.

#### [day3#twfe-vs-staggered] Where does the usual regression land?

*The overall effect of the subsidy, in points*

- **3.45** truth
- **3.26** group-time effects, one year of anticipation
- **2.49** two-way fixed effects

Interval of the 3.26: resample regions within each cohort, so every draw keeps all three never-treated regions: 3.07 to 3.41.

With two or three regions per cohort, that interval is too narrow: the truth sits just outside it.

#### [day3#overall-from-cohorts] The overall effect weights each cohort by its regions and its years since adoption

*The 3.26, worked*

| Cohort | Regions | Years | Cells | Effect |
| --- | --- | --- | --- | --- |
| 2021 | 2 | 6 | 12 | 3.79 |
| 2022 | 3 | 5 | 15 | 3.57 |
| 2023 | 3 | 4 | 12 | 2.98 |
| 2024 | 2 | 3 | 6 | 1.97 |

1. Each region-year after adoption is one cell: 12 + 15 + 12 + 6 = 45.
2. Overall: (12 × 3.79 + 15 × 3.57 + 12 × 2.98 + 6 × 1.97) / 45 = 3.26.
3. The 2021 cohort's larger late effects fill 12 cells; the 2024 cohort fills 6.
4. So a new region's first year brings about 1.4 points, not 3.26 (both allow a year of anticipation).

#### [day3#forbidden-comparisons] The 2023 cohort, compared with two sets of regions

*One cohort, two controls*

| 2023 cohort compared with | Estimate |
| --- | --- |
| Truth for the 2023 cohort | 3.08 |
| Never-treated regions | 2.98 |
| 2021 cohort | 0.00 |

Over the years compared, the 2021 cohort's own effect kept growing by about a point a year. As a control, that growth is subtracted from the 2023 cohort.

> A forbidden comparison uses an already-treated region as the control. Two-way fixed effects averages some of them in.

#### [day3#staggered-tools] Several estimators avoid the forbidden comparisons

*Tools*

- **Group-time effects.** Callaway and Sant'Anna: did for R; the course's U.att_gt in Python.
- **Interacted regression.** Sun and Abraham: one term per cohort and event time, averaged afterwards.
- **Switching estimators.** de Chaisemartin and D'Haultfœuille, for treatments that switch on and off.

Recommended estimators change as the literature settles: check the current guidance before a report.

#### [day3#explain-gap] Three sentences that explain the gap

*For the director*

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

#### [day3#one-treated-region] Region R11 started alone. What can it be compared with?

*The graduate apprenticeship*

1. **1 · Donors** the 12 regions without the apprenticeship
2. **2 · Weights** non-negative, adding to 1, fitted on 20 quarters before 2023
3. **3 · Gap** R11 minus its synthetic after 2023
4. **4 · Placebos** pretend each donor started too, and repeat

The donor pool is the untreated regions the mix may use. It must exclude regions with a similar programme or a shock of their own.

> The weighted mix is R11's synthetic control. It stays inside the range of real regions (Abadie, Diamond and Hainmueller 2010).

#### [day3#synthetic-fit] Does synthetic R11 follow the real region before 2023?

*The real region and its mix*

Figure: Left: region R11's graduate employment and its synthetic control overlap closely until 2023 and then separate, while the plain average of the donors runs about 3 points lower throughout the pre-period. Right: the gap is near zero before 2023 and rises to about 3 points within four quarters.

Pre-period fit: the synthetic stays within about 0.26 points of R11 for five years. A close fit makes the later gap believable.

Mean gap after 2023: 2.89 points. Weights: R07 0.29, R12 0.26, R13 0.19, R10 0.10, others below 0.08.

#### [day3#placebos] Is a gap like R11's unusual?

*The same method on every region*

Each donor is treated as if it had started in 2023 too: an **in-space placebo**. Error ratio: the misfit after 2023 divided by the misfit before. Shown: the three largest donor ratios, the smallest, and R11's.

| Item | Value |
| --- | --- |
| R10 | 2.58 |
| R03 | 2.07 |
| R01 | 1.99 |
| R13 | 0.73 |
| R11 | 11.65 |

> **Recap.** A p-value is how often a result this extreme would arise with no effect. Rank 1 of 13: p = 1/13 = 0.077.

#### [day3#rank-test-worked] The placebo p-value is a count of regions

*The rank test, worked*

1. Before 2023, synthetic R11 misses the real region by 0.26 points.
2. After 2023 the ratio is 11.65, so the misfit is about 11.65 × 0.26 = 3.0 points.
3. The 12 donors get the same test; their ratios run from 0.73 to 2.58.
4. With no effect, R11's ratio is one draw among 13: any rank is equally likely.
5. p = 1 / 13 = 0.077. Had R11 ranked third, p = 3 / 13 = 0.23.
6. Reaching 0.05 needs rank 1 among at least 20 regions.

> **With 13 regions, 0.077 is the strongest result the design allows.**

#### [day3#scm-truth] How far is the gap from the truth, and what does a false start show?

*Two more checks*

- **2.89** mean gap after 2023, points
- **2.72** true mean effect
- **+0.16** gap in 2021 and 2022 with a false start in 2021

The false start, or in-time placebo, fits on 2018 to 2020 only and pretends the programme began in 2021.

A large gap there would mean the method finds effects where none exist.

#### [day3#scm-when] What must be true before you choose synthetic control?

*When to use it*

- Many periods before the change (here 20 quarters)
- Donors free of the programme and of large shocks of their own
- A treated unit inside the range of the donors, not an outlier

- **What goes wrong.** A treated region with the highest graduate employment of all cannot be matched by any mix: the pre-period fit fails and the gap means nothing.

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

Tomorrow the need score line of 60, the checks it must pass, how strong a hidden confounder must be, and the design memo that starts your capstone.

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

#### [day4#the-line] Seekers at 59.9 and 60.1: what differs between them?

*The line of 60*

- A public employment agency (the case organisation) offers the training track at a need score of **60 or more**
- Just either side of the line, seekers are alike on average, measured or not
- So a jump in employment at the line is the effect of the offer, for seekers at the line: a regression discontinuity
- The assumption: nothing else changes at 60, and nobody chose their side

- **Request R3.** "Does offering the training help the seekers who sit right at the line?"

#### [day4#rd-picture] What happens at 60?

*Plot before you estimate*

Figure: One-point bins, 60,000 seekers. Grey below the line, teal above.

Training jumps from about one in ten to two thirds; employment steps up by a few points.

#### [day4#sharp-and-fuzzy] Two effects at one line: of the offer, and of the training

*Points of employment within 12 months*

| Design | Effect of | Estimate | 95% interval | Truth |
| --- | --- | --- | --- | --- |
| Sharp | the offer | 5.3 | 0.9 to 8.9 | 6.2 |
| First stage | the offer on training | 58.1 |  | 56.3 |
| Fuzzy | training, for those whose training followed the offer, the compliers | 9.1 | 1.8 to 14.1 | 11.1 |

Fuzzy divides the first jump by the second: 5.3 / 0.581 = 9.1.

rdrobust fits a line on each side of 60; seekers nearest the line count most (Calonico, Cattaneo and Titiunik 2014).

#### [day4#bandwidths] What changes if we look only half as far from the line?

*How near is near?*

The bandwidth is how far from the line a seeker may be and still count.

| Bandwidth (score points) | Seekers | Sharp | Interval | Fuzzy | Interval |
| --- | --- | --- | --- | --- | --- |
| Chosen, 10.6 | 15,611 | 5.3 | 0.4 to 10.4 | 9.1 | 0.9 to 17.9 |
| Half, 5.3 | 7,324 | 5.3 | -1.3 to 12.8 | 9.3 | -1.9 to 22.5 |

Closer to the line: less bias, more noise. The estimate holds and the interval widens by about 40%.

A stable estimate is the diagnostic. An interval that crosses zero at half the bandwidth is reported, not hidden.

#### [day4#whom-rd-speaks-for] Whom does the estimate at the line speak for?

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

rdrobust exists for Python, R and Stata (rdpackages.github.io). Use fits near the line; one high-order curve through all scores is discouraged.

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

- **Density.** No bunching of seekers just above (or below) the line: nobody chose their side. A density test looks for it.
- **Covariates.** No jump in characteristics the offer cannot change: the two sides are alike.
- **Placebo lines.** No jump in the outcome where no rule applies.

#### [day4#bunching] Was the line of 60 respected?

*The first check*

Figure: Seekers per half point of the score.

- **276 → 448** seekers in the half point below 60, and the one above
- **p = 2 × 10⁻⁹** density test: the density jumps at 60

#### [day4#density-worked] The density test puts a number on the step in the histogram

*The density test, worked*

| Half points from | Seekers |
| --- | --- |
| 58.5, 59.0, 59.5 | 299, 298, 276 |
| 60.0, 60.5, 61.0 | 448, 460, 434 |
| 61.5, 62.0, 62.5 | 316, 292, 276 |

1. rddensity estimates the density at 60 from each side: 0.0098 below, 0.0172 above.
2. As counts: 0.0098 × 60,000 = 588 a score point, about 294 a half point, like the bins below.
3. Above, it is 0.0172 / 0.0098 = 1.76 times as high. If nobody sorted, the two would meet: p = 2 × 10⁻⁹.
4. The stretch of the lab counts about 532 extra seekers just above 60.

> **What the test cannot say:** why the scores moved.

#### [day4#covariate-jumps] Are the seekers on the two sides alike?

*The second check*

| Covariate | Jump at 60 | p-value |
| --- | --- | --- |
| Age (years) | 0.09 | 0.73 |
| Women (share) | -0.03 | 0.11 |
| Prior wage (SAR thousand) | 0.23 | 0.25 |
| Months unemployed | 2.20 | below 0.001 |

Just below the line 58% had 12 or more months of unemployment; just above, 80%. Caseworkers lifted long-unemployed seekers over the line.

#### [day4#placebo-lines] Placebo lines at 50 and at 70

*The third check*

- **-1.5** points at 50, seekers below 60 only (p = 0.36)
- **6.7** points at 70, seekers above 60 only (p = 0.13: few seekers score that high)

Each placebo uses only one side of the real line, so the real jump cannot leak in through the bandwidth.

#### [day4#donut] What if we leave out the seekers nearest the line?

*After a failed check*

| Sample | Sharp estimate | 95% interval |
| --- | --- | --- |
| All seekers | 5.3 | 0.9 to 8.9 |
| Donut: without seekers within 1.5 points of 60 | 7.1 | -2.5 to 16.4 |
| Truth for the offer at the line | 6.2 |  |

The lifted seekers are gone, and their downward pull with them; the price is a far wider interval.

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

*A missing column*

- **The supplied estimate.** An earlier analyst matched 3,315 pairs of the 2025 intake without an education column: the education records sat with another agency and no data-sharing agreement existed.

- No test in the data can rule out an unmeasured confounder
- A sensitivity analysis asks how strong one would have to be to overturn the finding
- A benchmark makes that strength concrete: "as strong as months unemployed"

#### [day4#rosenbaum] How much hidden bias can the matched estimate survive?

*8.3 points from 3,315 matched pairs*

- Discordant pairs are those where only one of the two found work: 916 favour the trained seeker, 641 the control
- Gamma: how many times one seeker of a pair may have the other's odds of training, for a hidden reason
- The Rosenbaum bound is the largest p-value possible at that gamma

| Gamma | Largest p-value |
| --- | --- |
| 1.0 (no hidden bias) | below 0.0001 |
| 1.2 | 0.0004 |
| 1.3 | 0.035 |
| 1.32 | 0.065 |

#### [day4#rosenbaum-worked] Where does the bound at a gamma of 1.32 come from?

*One gamma, worked*

1. Only discordant pairs count: 916 where only the trained seeker found work, 641 where only the control did.
2. With no hidden bias, each is a coin toss: expect 1,557 × 0.5 = 778.5, give or take 19.7.
3. 916 is 7 standard deviations above that: p is below 0.0001.
4. A gamma of 1.32 may tilt each toss to 1.32 / 2.32 = 0.569 for the trained.
5. Then expect up to 1,557 × 0.569 = 886, give or take 19.5.
6. 916 is only 1.5 standard deviations above, and the bound on p is 0.065.

#### [day4#robustness-value] How strong must a confounder be to erase a regression estimate?

*The regression version: 10.3 points (SE 0.9)*

```python
# file: Lab 4.3
f = abs(t) / np.sqrt(dof)          # t = 11.1, dof = 30,044
rv = (np.sqrt(f**4 + 4 * f**2) - f**2) / 2
# rv = 0.062
```

The robustness value: a confounder that explains 6.2% of the remaining variation in both training and employment would erase the estimate (Cinelli and Hazlett 2020).

| Benchmark: months unemployed | Partial R2 |
| --- | --- |
| share of remaining variation in employment | 2.1% |
| share of remaining variation in training | 13.9% |
| could move the estimate | 10.3 → 0.9 |

#### [day4#education-arrives] Education arrives. Was the worry justified?

*The agreement is signed*

- **1.2%** education's partial R2 with employment
- **0.1%** with training (the robustness value is 6.2%)
- **10.3 → 10.0** estimate without and with education

The truth for trained seekers of the 2025 intake is 11.0 points. Education is a confounder, but far too weak to matter; the sensitivity analysis lets you say what it would take before the data arrive.

#### [day4#sensitivity-paragraph] The sensitivity paragraph says what it would take, in plain words

*For the report*

- "The analyst's matched estimate is 8.3 percentage points. It would stop being statistically significant if an unmeasured trait could give one seeker of a pair 1.32 times the other's odds of being trained. In the regression version, a confounder that explains about 6% of the remaining variation in both training and employment would bring the effect to zero; a hidden confounder as strong as months unemployed could move it by at most 9.3 points."

#### [day4#sensitivity-tools] Pick the sensitivity analysis that matches the estimator

*Tools*

| Estimate | Sensitivity | Example tools |
| --- | --- | --- |
| Matched pairs | Rosenbaum bounds (gamma) | course functions; rbounds and sensitivitymw for R |
| Regression | Robustness value, partial R2 bounds | sensemakr for R; the course's U.robustness_value |
| Risk ratio | E-value: the same question as a risk ratio | VanderWeele and Ding (2017) |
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

*The week on one page*

| If the treatment was assigned by | Consider | Key assumption |
| --- | --- | --- |
| Choices driven by measured traits | Matching, weighting, augmented weighting | No unmeasured confounding; overlap |
| A rollout across groups at known times | Difference-in-differences, staggered estimators | Parallel trends; no anticipation |
| One unit changing alone | Synthetic control | A donor mix tracks the past; no donor shock |
| A score and a line | Regression discontinuity, sharp or fuzzy | No sorting at the line |

#### [day4#stipend-question] The stipend: women in three regions from July 2025. What may we use?

*A new question from the director*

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
6. Falsification tests, which should find nothing, with their results
7. Data rules that apply
8. Whom the estimate speaks for

#### [day4#alternatives] Five candidate strategies for the stipend

*Fields 3 and 4 of the memo*

| Strategy | Verdict |
| --- | --- |
| Difference-in-differences, women in three regions against women in ten | chosen: one start date, 30 months before, aggregates suffice |
| Matching or weighting on individuals | rejected: needs person-level data the limits refuse |
| Regression discontinuity | rejected: no score, no line |
| Synthetic control per region | kept as a check |
| Triple difference: subtract the same change among men | kept as a check |

#### [day4#alternatives-worked] Test every alternative against the inventory with the same three questions

*The verdicts, worked*

1. Ask: what does it need, what is granted, and what would change the verdict?
2. Matching needs person-level records, refused until an agreement is signed. Even then, take-up is not the question: every registered woman was eligible.
3. Regression discontinuity needs a score and a line; the eligibility rule has neither.
4. Synthetic control needs a long past and clean donors: 30 months, ten regions. Kept as a check.
5. Triple difference: men in the same regions, if the stipend missed them. Kept as a check.
6. The 2024 household survey ends before the stipend: it cannot measure the outcome.

#### [day4#falsification] Two tests that should find nothing

*Field 6 of the memo*

- **-0.02** points: placebo start in July 2024, pre-stipend months only (SE 0.12)
- **-0.19** points: men in the same regions, real start (SE 0.06)

The placebo date supports parallel trends before the stipend.

Men received nothing, yet the interval excludes zero. The generator planted no shock: with three stipend regions, an error of 0.06 is too small.

#### [day4#capstone-briefs] Choose your capstone brief today

*The capstone*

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

## Capstone: Capstone project presentations

An eight-minute defence of an observational analysis, then four minutes of questions in which the panel breaks one assumption

#### [capstone#title] Capstone project presentations

*SDAIA Academy · Causal Inference from Observational Data*

Capstone: An eight-minute defence of an observational analysis, then four minutes of questions in which the panel breaks one assumption

Data Science Track · 4 teaching days + capstone day · 8 min talk and demo · 4 min Q&A · DS-303

#### [capstone#agenda] How the evaluation panel runs

*Capstone*

- **The briefs and final prep**: the rubric, the panel's questions, a last rerun of each analysis
- **Defences**: eight minutes to present, four for the panel, one participant at a time
- **Review and closing**: peer feedback, the trainer's review, the follow-up task

#### [capstone#the-briefs] One causal question, two strategies, one sensitivity analysis

*The briefs*

| Brief | Data | Strategies expected |
| --- | --- | --- |
| C1 · Wage subsidy and women's placement | panel.csv, 13 regions, 2018 to 2026 | staggered estimator with leads; synthetic control for one early region |
| C2 · Caseworker follow-up calls | followup_calls.csv, 12,000 seekers | two of matching, weighting, augmented weighting |
| C3 · The remote-work stipend | stipend_panel.csv, monthly, by sex | difference-in-differences; triple difference or synthetic control |
| Own public dataset | cleared with the trainer on Day 4 | two designs the data allow |

Every README opens with the design memo of Lab 4.4. Brief and submission rules: `labs/capstone/README.md`.

#### [capstone#rubric] The rubric

*How analyses are scored*

| Item | Value |
| --- | --- |
| Estimand and design | 25% |
| Estimation and diagnostics | 25% |
| Sensitivity | 20% |
| Interpretation | 20% |
| Reproducibility | 10% |

> **Every number reruns.** A number the panel cannot regenerate from the repository scores as a claim, not a result.

#### [capstone#format] Twelve minutes: eight to present, four for the panel

*Format*

- **1 · The question and the estimand.** Who asked, for whom, compared with what. One slide.
- **2 · The design.** The graph or the rollout, the two strategies, the key assumption, the diagnostics.
- **3 · The answer and how wrong it could be.** Both estimates with intervals, the sensitivity bound, the limits.

> **Peer feedback.** After each defence, everyone writes one strength, one question and one suggestion.

#### [capstone#panel-questions] One broken assumption, predicted then shown

*What the panel asks*

- **The live change.** The panel breaks one assumption: drops a covariate, moves the base year, shrinks the donor pool or halves the bandwidth. The participant first predicts the direction and rough size of the change, then reruns and shows it.

- "Which column did you leave out of the adjustment set, and why?"
- "Your leads are not zero in one year. What does that do to your estimate?"
- "How strong would a hidden confounder have to be to erase this?"
- "Whom does your estimate not speak for?"

#### [capstone#running-order] Who defends when

*Running order*

| # | Participant | Brief |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first defence*

Rerun your analysis from a clean clone, rehearse once, open your repository on this screen.

#### [capstone#now-presenting] Present

*Now defending*

##### The panel

#### [capstone#review] What the defences showed

*Trainer review*

- **Strongest patterns.** What several analyses got right.
- **Common gaps.** What most analyses would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **Follow-up task:** write a design memo for one causal question from your own work, with its data rules, and review it with your manager (`labs/followup/README.md`).
- **Your analysis stays yours:** keep it rerunnable and add the strategy you named as the next check.
- **When effects differ by group, spill over or fade:** DS-406 Measuring the Impact of Data and AI Programmes.

#### [capstone#thanks] Thank you

*SDAIA Academy*

Causal Inference from Observational Data
