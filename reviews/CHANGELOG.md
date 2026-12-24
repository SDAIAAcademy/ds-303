# Changes

## 2027.5.1 (2026-12-24)

No slide, lab, data, outcome or question changed.

- The audience line now opens with "Practitioners", the word the Academy uses for people who do, or are training to do, the hands-on work of a field. It said "Specialists". Who the course is for has not changed.

## 2027.5.0 (2026-12-20)

The course now promises only what it holds. Text only: no lab code, data, outcome, checkpoint key or practice question changed.

- Assessment: the supervised entry and exit checks are no longer promised, because the course holds no items for them. Their 20% is shared between the other two parts: the capstone counts for 75% and the panel defence for 25%. Passing is 70% overall and at least 60% on the capstone rubric. Changed in the README, the labs' README, the tutor instruction and the notes of Day 4, which no longer schedule an exit check.
- Pre-work: the notebook and its entry quiz of six questions stay. The quiz is a self-check, without marks, and the notes of Day 1 no longer ask for the scores.
- AI policy: the README, the labs' README and the tutor instruction now name the same labs as done without an assistant: the causal graphs and the adjustment sets (Labs 1.2 and 1.3), and the choice of design and the design memo (Lab 4.4), as the notebooks say.

## 2027.4.1 (2026-12-20)

Source: a check of every figure and statement against full-mode runs of the labs and the documentation of the tools.

- Day 1, `open-backdoors`: the need score is a collider on 46 paths and the only block on 39 of them; adjusting for it alone opens those 39 (the slide said all 46).
- Day 2, `check-overlap`: 23,113 untrained seekers score below 0.05 (the question said 23,727, which counts the trained too). The note of `trimming` gives the rule of thumb of Crump and colleagues, 0.1 to 0.9, beside the course's own band.
- Day 3, `check-leads`: the last wrong option is reworded so that only the key can be defended.
- Day 4, `robustness-value` and `sensitivity-paragraph`, Lab 4.3 and questions `q-sens-04`, `q-sens-21` and `q-sens-23`: a confounder that explains the robustness value's share of both training and employment would erase the estimate. The text said it must explain that share of both, but an unequal confounder can erase it too. Months unemployed is the strongest measured driver of training, not of employment.
- Day 4, `rd-in-code`: rddensity shares some authors with rdrobust, not all.
- Lab 2.1: prior wage has no square term in the propensity model; regions with higher unemployment, not higher prior wages, tend to lose more seekers outside the band.
- No data, computation, figure in a lab result, checkpoint key or outcome tag changed.

## 2027.4.0 (2026-12-20)

Source: the 15 Dec 2026 teaching standard (pace, terms, reveals).

- Day 1 opens with a course map (`course-map`) and the five ideas the course assumes (`course-assumes`).
- Terms: 76 technical terms are each defined once with `<dfn>` on the slide that first needs them; one-line recaps bring back assumed statistics (logistic regression, log odds, standard deviation, confidence interval and bootstrap, standard error, p-value). `course.json` lists the terms.
- Reveals: content slides show their points step by step, with the answer last. Headings, kickers and labels no longer give an answer before the room is asked; kickers name the idea, not the lab step. Speaker notes follow the presses.
- Wording is tightened so that each teaching day stays within 1,900 to 2,600 words. Slide ids, checkpoint keys, measured numbers and practice questions are unchanged.
- Lab 2.1: one comment line reworded (the responsible-use rule is the course's own); no code changed.
- Accuracy: `training-graph` defines an instrument in full (it changes training, shares no cause with employment and reaches it only through training) and says when the offer is one; `ps-model-choices` no longer lists the need score as an instrument. `placebos` names the in-space placebo and says which donors are shown.

## 2027.3.1 (2026-12-15)

Source: a cold solve of the new sensitivity practice questions.

- Questions: `q-sens-23` rewritten to the exam-style standard. The key says the estimate stays at or above 3.8 points if job-search effort is as strong as prior wage (it said a confounder would "leave at least 3.8 points of effect"). The two wrong options that gave themselves away with absolute words ("say nothing", "no hidden confounder of any kind") now state the real mistakes plainly: leaving the estimate out, and taking the strongest measured covariate as a bound on the missing one. The stem names the robustness value as the one for bringing the estimate to zero; four options of 90 to 101 characters, the key not the longest and still in position A. Two cold solvers chose the key.

## 2027.3.0 (2026-12-15)

Source: the follow-up to the review of the Data Science experiments courses (pace and LO6 practice).

- Pace: twelve worked-example slides, each built from a printed output of the lab solutions (all rerun in full mode). Day 1: `paths-by-hand` (four paths sorted by the first arrow and by colliders). Day 2: `score-tails-worked` (counterparts in each tail of the score), `reused-controls-worked` (the most used controls and reuse without replacement), `weight-spread-worked` (quartiles, largest weight and totals of the weights), `aipw-worked` (the correction and the interval of AIPW). Day 3: `did-by-year-worked` (the 4.21 as six yearly gaps), `event-time-by-cohort` (each event-study point as a weighted average of cohorts), `overall-from-cohorts` (the 3.26 weighted by regions and years), `rank-test-worked` (the placebo p-value and its floor). Day 4: `density-worked` (the density test against the histogram), `rosenbaum-worked` (one gamma by hand), `alternatives-worked` (each alternative against the inventory). Words a day with tables and code not counted: 1,833, 1,606, 1,876 and 1,732 before; 1,950, 1,974, 2,245 and 2,043 after.
- Accuracy: the matched estimate's bootstrap interval is 10.1 to 13.4, as the solution run of Lab 2.2 prints (slide `matched-estimate` and the answer key said 10.4 to 12.9).
- Questions: two exam-style practice questions on sensitivity (LO6): `q-sens-22` (a Rosenbaum bound worked from discordant pairs) and `q-sens-23` (reading a benchmark bound). LO6 now has five practice questions; practice pool: 36.

## 2027.2.1 (2026-12-15)

Source: the independent review of the Data Science experiments courses.

- Regions: the 13 invented region names, some of which echoed real places, are now coded labels R01 to R13, in the generator (same seed), the data, the labs, the slides, the questions and the READMEs. The synthetic-control figure is redrawn and renamed `assets/synthetic_control.png`. The order of the labels changes the analyst's matched pairs in Lab 4.3: 8.3 points from 3,315 pairs (916 against 641 discordant), significant up to a Rosenbaum gamma of 1.32. All other figures are unchanged.
- Lab 3.3 failed in full mode when a bootstrap draw held none of the three never-treated regions. Regions are now resampled within each adoption cohort (`U.cluster_draw` with strata, `U.bootstrap(..., strata=...)`), and the `twfe-vs-staggered` slide teaches why in one line: the interval is 3.07 to 3.41, too narrow with two or three regions per cohort, and the slide now says so. Lab 3.2's event-study band uses the same draw (lead -1: -0.80 to -0.28), and `assets/event_study.png` is redrawn.
- Lab 1.2: the student run printed two failed checks because its safety nets stored results by position and the path order of networkx had changed. The safety nets are now stored by path, and `U.paths` returns paths in a fixed order.
- Questions: the 27 earlier short questions are back in the practice pool. Thirteen are retired because they repeat a deck checkpoint or a new exam-style question (`q-estimand-02`, `q-adjust-01`, `q-adjust-02`, `q-overlap-01`, `q-did-01`, `q-event-01`, `q-staggered-01`, `q-rd-01`, `q-rd-02`, `q-rd-03`, `q-sens-02`, `q-sens-03`, `q-design-03`); ten are rewritten as exam-style items with figures and parallel options (`q-propensity-01`, `q-matching-01`, `q-aipw-01`, `q-did-02`, `q-scm-01`, `q-scm-02`, `q-sens-01`, `q-sens-04`, `q-design-01`, `q-design-02`); four stay as they were. Practice pool: 34 questions.
- Accuracy: the `falsification` slide no longer reads the men's -0.19 (SE 0.06) as a regional shock. The generator planted none; with three stipend regions the clustered error understates the noise (about 0.11). The answer key says the same.
- References to DS-402, which is not on the learning path, are gone: the capstone's next step for effects that differ by group now names DS-406, and two notes and Lab 2.4 name double machine learning instead.

## 2027.2.0 (2026-12-15)

Source: the alignment of the Data Science learning path (one owner per concept, exam-style practice, a common pace).

- Ownership checked against DS-406: this course owns estimands, difference-in-differences, event studies and staggered adoption; DS-406 now recalls them and applies them to programme rollouts. No session changed here.
- Pace: on-slide explanation added on day 3 (terms defined at first use, methods in plain words), drawn from the speaker notes.
- Questions: 20 exam-style practice questions added (`q-*-21` and `q-*-22`); the earlier short questions moved to the checkpoint pool.
