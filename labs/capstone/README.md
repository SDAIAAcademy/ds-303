# Capstone: an observational analysis, defended

An individual analysis of one causal question where no experiment was run. You choose one of the three briefs below on the synthetic data of the case organisation (a public employment agency), or a public dataset of your own, cleared with the trainer before the end of Day 4. Lab 4.4 is where you choose.

## What you submit

A link to a **public GitHub repository** with:

1. `README.md` that reports, in this order:
   - **the design memo**: the question, the estimand (population, contrast, outcome, time, summary), the strategy chosen against at least two alternatives, the key assumption, the falsification tests, and the data rules that apply (for real administrative data: the conditions of the Personal Data Protection Law, the General Rules for Secondary Use of Data and the Data Sharing Policy);
   - **two identification strategies**, each with its standard diagnostic (balance and overlap; leads and pre-trends; pre-period fit and placebos; density and covariate tests);
   - **a sensitivity analysis** in plain language: how strong an unmeasured confounder, or how large a departure from the key assumption, would have to be to overturn the finding, set against a benchmark;
   - **effects by sex and region** where the data allow, and who the estimate speaks for;
   - **limits**: what the analysis cannot say.
2. A notebook or script that reruns everything from the raw data with a fixed seed.
3. The commit history and a run log (the printed output of the final run).

The rubric: estimand and design 25, estimation and diagnostics 25, sensitivity 20, interpretation 20, reproducibility 10.

## The defence

Eight minutes to present, then four minutes of questions. The panel breaks one assumption (drops a covariate, moves a base year, shrinks the donor pool, narrows a bandwidth) and asks you to **predict** how the estimate will move, then **show** it by rerunning. Commit history and run logs are how the panel checks the work is yours.

AI policy: AI-full in the capstone (an assistant may write code with you), defended live. You must be able to explain and change every line.

## The briefs

### C1 · The wage subsidy and women's placement, by region

Data: `../data/panel.csv` (`placement_women`, `placement_men`, adoption year by region).

The director asks whether the subsidy helped women more than men, and in which cohorts. Estimate the effect on women's and men's placement with a staggered estimator, show the leads, and compare with a synthetic control for at least one early-adopting region. Sensitivity: how large a linear drift in the pre-period gap would erase the effect.

### C2 · Caseworker follow-up calls

Data: `data/followup_calls.csv` (12,000 job seekers: age, sex, months unemployed, online registration, the caseworker's caseload, whether the seeker got a follow-up call in the first month, whether they rated the service, employed within six months).

Did a follow-up call raise employment within six months? Caseworkers with smaller caseloads called more often. Use two of matching, weighting and augmented weighting, with overlap and balance, and a sensitivity analysis. One column is a trap; your memo must say which and why.

### C3 · The remote-work stipend, in full

Data: `../data/stipend_panel.csv` (13 regions, monthly from January 2023 to June 2026, women and men).

Lab 4.4's question, answered: estimate the stipend's effect on women's employment in regions R02, R06 and R12 from July 2025, with difference-in-differences and one alternative (a triple difference with men, or a synthetic control per region), with leads, placebo dates and a sensitivity analysis.

### Your own public dataset

Any public dataset with a causal question, cleared with the trainer. It must be public, contain no personal data that can identify anyone, and allow at least two designs. State its licence and source in the README.

## For the trainer

The true effects of the briefs on the agency's data are in `../data/truth.json` (C1: `subsidy`, C3: `stipend`) and `data/truth_c2.json` (C2). They are in the public repository with the generator (`../prepare_data.py`), so participants can read them: the capstone is assessed on the design, the diagnostics, the sensitivity analysis and the defence, not on recovering the true effect.
