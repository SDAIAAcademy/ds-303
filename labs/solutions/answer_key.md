# Answer key for trainers

What each lab plants, what a correct run shows, and the numbers to expect. `DS303_QUICK=1` uses fewer bootstrap samples, so only bootstrap intervals differ slightly from the numbers below. The complete solutions are the notebooks in this folder; the generator's true effects are in `../data/truth.json` (and `../capstone/data/truth_c2.json` for brief C2). Participants can read this folder: it is public with the rest of the repository.

Effects on employment are in percentage points of the probability of employment within 12 months. Placement and employment rates of regions are in points of a rate in %.

## Pre-work

| Notebook | What a correct run shows |
|---|---|
| P0 Potential outcomes | Ten seekers: ATE 0.4, ATT 0.6, ATU 0.2; naive −0.2 = ATT 0.6 + selection bias −0.8. Population of 20,000: true effect 9.0 points, naive with choice −14.6, with a coin 8.3. Agency records: naive −4.2 against a true ATT of 11.0 |

## Day 1 · Questions, graphs and what to adjust for

| Lab | Planted | What a correct run shows |
|---|---|---|
| 1.1 Three requests | Three requests (`data/requests.json`) | R1 is an ATT, R2 an ATU (the three regions never subsidised), R3 an ITT at the cut-off. A table of six seekers: ATE 0.33, ATT 0.67, ATU 0.00, naive 0.00 |
| 1.2 The training graph | 14 variables, 28 arrows (`data/dags.json`), described in words in the lab's task 1 | The participant's draft matches the 28 arrows (easy to miss: `prior_wage → interviews_6m`). 70 paths: 2 causal (direct, and through `interviews_6m`), 58 backdoor (19 open), 10 other (blocked at `interviews_6m` or `survey_responded`). Collider `need_score` blocks 46 paths |
| 1.3 Adjustment sets | Three graphs; in each a mediator and a collider | Sets B (six covariates) and E (region swapped for regional unemployment) valid; nothing, B + interviews and B + survey invalid. Minimal sets: subsidy {employer_base, unemployment_before}; apprenticeship {industry_mix, university_places} |
| 1.4 Simulated confounding | x confounds t and y; a collider | Simulation: truth 1.00, naive −1.08, adjusted 1.04, with the collider 0.00. Agency: naive −4.2, set B 11.7, + interviews 6.4, responders only 4.5; true ATE 10.2 |

## Day 2 · Selection on observables

| Lab | Planted | What a correct run shows |
|---|---|---|
| 2.1 Propensity model | Overlap failure above a prior wage of 15,000 riyals | 7,567 trained (12.6%); 39.6% of seekers outside [0.05, 0.95], almost all below 0.05 and with a higher prior wage (9.3k against 3.1k); men 45% outside, women 33%. Adding distance (an instrument) raises it to 42.3% |
| 2.2 Matching | Same | Caliper 0.2 SD: all 7,567 matched, largest SMD 0.92 → 0.028; ATT 11.7 (10.4 to 12.9) against a truth of 11.0; the most used control serves 22 trained seekers. Without replacement: 6,285 pairs, 11.1 |
| 2.3 Weighting | Same | Untrimmed IPW 15.1 (truth 10.2), largest weight 1,993, ESS of the trained 370, prior wage SMD 0.50. Trimmed to [0.05, 0.95]: 60.4% kept, 11.0 against 11.1 for the kept; women 37% of the dropped and 50% of the kept |
| 2.4 Augmented weighting | A weak propensity model and a weak outcome model | g-computation 9.9, AIPW 9.4 (6.3 to 12.5); weak propensity model: IPW −3.8, AIPW 9.9; weak outcome model: outcome model −3.8, AIPW 18.2 |

## Day 3 · Panels and rollouts

| Lab | Planted | What a correct run shows |
|---|---|---|
| 3.1 First difference-in-differences | 2021 cohort against the never-treated | 4.21 points (clustered SE 0.12) against a truth of 4.10; women 5.58, men 3.10 (true multipliers 1.3 and 0.8) |
| 3.2 Event study | Anticipation of −1.2 in the 2024 cohort in 2023 | Lead −1 is −0.54 (−0.80 to −0.28; regions resampled within cohorts); cohort 2024 in 2023: −1.76. Without anticipation 3.73, with anticipation 1: 3.26; truth 3.45 |
| 3.3 Staggered rollout | Effect growing 1 point a year | TWFE 2.49, staggered 3.26 (3.07 to 3.41, regions resampled within cohorts; too narrow with two or three regions per cohort), truth 3.45; 2023 cohort against the 2021 cohort 0.00 against 2.98 clean (truth 3.08); not-yet-treated 3.23 |
| 3.4 Synthetic control | Region R11 from 2023Q1, ramp to 3 points; true donors R09, R12, R05 | Pre-period RMSPE 0.26; mean post gap 2.89 against 2.72; RMSPE ratio 11.65, next 2.58, p = 1/13 = 0.077; false start +0.16. The fitted weights differ from the true mix, which is a teaching point |

## Day 4 · Thresholds, sensitivity and design

| Lab | Planted | What a correct run shows |
|---|---|---|
| 4.1 Sharp and fuzzy | Offer at a need score of 60; truth ITT 6.2, first stage 56.3, LATE 11.1 | Sharp 5.3 (0.9 to 8.9), bandwidth 10.6; first stage 58.1; fuzzy 9.1 (1.8 to 14.1). Half bandwidth: 5.3 (−1.3 to 12.8) and 9.3 (−1.9 to 22.5). Window: 52% women, 15.9 months unemployed |
| 4.2 Density and covariates | 445 long-unemployed seekers lifted from [57, 60) to [60, 61.5) | Density 0.0098 left, 0.0172 right, p = 1.7e-9; months unemployed jumps 2.20 (p < 0.001); placebo lines 50: −1.5 (p 0.36), 70: 6.7 (p 0.13); donut 7.1 (−2.5 to 16.4); excess about 532 |
| 4.3 Sensitivity | The analyst's file has no education column | 3,315 pairs, 8.3 points, discordant 916 against 641, gamma* 1.32 (p bound 0.035 at 1.30); regression 10.3 (SE 0.9), t 11.1, RV 6.2%; months unemployed: 2.1% and 13.9%, bound 9.3 (10.3 → 0.9). Education: 1.2% and 0.1%, estimate 10.0; truth 11.0 |
| 4.4 Design memo | Stipend of 2 points for women in regions R02, R06 and R12 from July 2025 | Difference-in-differences chosen; matching and RD rejected with reasons. Placebo July 2024: −0.02 (SE 0.12); men: −0.19 (SE 0.06; no shock planted: with three stipend regions the clustered error understates the noise, about 0.11) |

## Capstone briefs

| Brief | True effect | Trap |
|---|---|---|
| C1 Subsidy by sex | Overall 3.45; women 1.3 times and men 0.8 times the effect; the 2024 cohort anticipates by −1.2 in 2023 | Two-way fixed effects on the staggered rollout; ignoring the 2024 lead |
| C2 Follow-up calls | ATE 6.6, ATT 6.5 points | `rated_service` is a collider (both the call and employment raise it) |
| C3 Stipend | 2 points for women from July 2025 | Men move −0.19 by noise alone (no shock planted); a triple difference would absorb a real regional shock |

In the defence, credit a participant who finds the trap with a diagnostic and repairs it, and also one who misses it but reports a diagnostic that would have found it. The capstone is assessed on the design and the defence, not on recovering the true effect.
