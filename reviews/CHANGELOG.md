# Changes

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
