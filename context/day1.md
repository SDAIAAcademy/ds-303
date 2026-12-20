---
course: "Causal Inference from Observational Data"
code: "DS-303"
version: "2027.5.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-303/slides/day1.html"
---

# Causal Inference from Observational Data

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
