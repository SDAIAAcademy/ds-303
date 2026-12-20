---
course: "Causal Inference from Observational Data"
code: "DS-303"
version: "2027.5.0"
deck: "capstone"
day: 5
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-303/slides/capstone.html"
---

# Causal Inference from Observational Data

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
