"""Write the synthetic data of the case organisation, a public employment agency, into labs/data/ (fixed seed, same files on every run).

    uv run python prepare_data.py

The agency is fictional, and so are its 13 regions and every job seeker. Nothing here is
real data. The generator knows every true effect, because it wrote them, and stores them in
data/truth.json so that each lab can set its estimate against the truth.

Files
    data/records.csv            60,000 job seekers registered in 2024 and 2025: covariates, need score,
                                offer, training, interviews, follow-up survey, employed within 12 months
    data/panel.csv              13 regions x 9 years (2018 to 2026): wage subsidy adoption year,
                                placement rate overall and by sex, job seekers
    data/graduates_q.csv        13 regions x 36 quarters: graduate employment rate; one region
                                (Ghadir) alone started the graduate apprenticeship in 2023 Q1
    data/analyst_2025.csv       the 2025 records as an earlier analyst had them (no education column)
    data/analyst_2025_pairs.csv that analyst's 1:1 matched pairs and their outcomes
    data/stipend_panel.csv      the remote-work stipend question of Lab 4.4: monthly, women and men, 13 regions
    data/requests.json          three requests from the director of programme evaluation (Lab 1.1)
    data/dags.json              three causal graphs with candidate variables (Labs 1.2 and 1.3)
    data/truth.json             the true effects
    data/truth_seekers.csv      each job seeker's true effect of training on the chance of employment
    capstone/data/followup_calls.csv   capstone brief C2
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 303
LF = chr(10)                                         # the same bytes on every system
LABS = Path(__file__).resolve().parent
DATA = LABS / "data"
CAP = LABS / "capstone" / "data"

REGIONS = ["Hadba", "Sidr", "Nafal", "Ghurab", "Jurf", "Thamad", "Rawdah",
           "Khabt", "Sahm", "Ufuq", "Ghadir", "Batin", "Zahr"]
ADOPT = {"Hadba": 2021, "Sidr": 2021,
         "Nafal": 2022, "Ghurab": 2022, "Jurf": 2022,
         "Thamad": 2023, "Rawdah": 2023, "Khabt": 2023,
         "Sahm": 2024, "Ufuq": 2024,
         "Ghadir": 0, "Batin": 0, "Zahr": 0}          # 0: never adopted by 2026
YEARS = list(range(2018, 2027))
ANTICIPATION = {2024: -1.2}                          # employers waited for the announced subsidy in 2023
APPRENTICE_REGION = "Ghadir"
CUTOFF = 60.0
OFFER = 3.4                                          # the offer raises the log odds of training by this much
EDU = ["secondary", "diploma", "bachelor", "postgraduate"]


def logistic(z):
    return 1.0 / (1.0 + np.exp(-z))


def r3(x):
    return float(round(float(x), 4))


# ------------------------------------------------------------------ the job seekers

def records(rng):
    n = 60_000
    reg = rng.choice(len(REGIONS), size=n, p=np.array([9, 8, 8, 7, 8, 8, 7, 7, 8, 7, 8, 7, 8]) / 100)
    region = np.array(REGIONS)[reg]
    female = rng.random(n) < 0.45
    age = np.clip(np.round(rng.gamma(4.0, 3.5, n) + 20), 20, 55).astype(int)
    edu_i = rng.choice(4, size=n, p=[0.38, 0.22, 0.33, 0.07])
    months = np.clip(np.round(rng.gamma(1.6, 7.0, n)), 0, 48).astype(int)
    worked = rng.random(n) < 0.75
    wage = np.where(worked, np.round(np.clip(rng.lognormal(np.log(5.5) + 0.12 * edu_i, 0.55, n), 3.0, 35.0), 1), 0.0)
    distance = np.round(rng.gamma(2.0, 9.0, n), 1)
    reg_year = np.where(rng.random(n) < 0.5, 2024, 2025)

    region_u = np.array([0.15, 0.10, -0.05, 0.00, 0.05, -0.20, 0.10, -0.10, 0.20, -0.15, 0.00, -0.25, 0.05])
    region_unemp = np.round(8.0 - 6.0 * region_u, 1)[reg]   # regional unemployment rate, %

    # need score: a formula of the agency plus caseworker judgement (pure noise for the outcome)
    score_true = np.clip(35 + 0.9 * months - 1.5 * wage + 6 * (edu_i == 0) + 4 * female
                         + 0.2 * (age - 30) + rng.normal(0, 9, n), 0, 100)
    score_true = np.round(score_true, 1)
    # planted: caseworkers lifted some long-unemployed seekers from just below the line to just above it
    lift = (score_true >= 57) & (score_true < CUTOFF) & (months >= 12) & (rng.random(n) < 0.30)
    score = np.where(lift, np.round(rng.uniform(CUTOFF, CUTOFF + 1.5, n), 1), score_true)
    offered = (score >= CUTOFF).astype(int)

    edu_t = np.array([0.0, 0.5, 0.8, 1.0])[edu_i]
    lin_t = (-2.3 + OFFER * offered + 0.04 * months - 0.18 * wage + edu_t - 0.02 * (age - 35)
             + 0.2 * female - 0.05 * distance + 0.6 * region_u[reg])
    p_train = logistic(lin_t)
    trained = (rng.random(n) < p_train).astype(int)

    # interviews in six months, with shared noise so that both potential values are known
    g = rng.gamma(4.0, 0.25, n)
    def interviews(t):
        return np.round(g * (1.0 + 1.5 * t + 0.05 * wage)).astype(int)
    iv0, iv1 = interviews(0), interviews(1)

    edu_y = np.array([0.0, 0.2, 0.5, 0.7])[edu_i]
    base = (-0.55 - 0.045 * months + 0.10 * np.minimum(wage, 20) + edu_y - 0.02 * (age - 35)
            - 0.25 * female + 0.9 * region_u[reg])
    tau_direct = 0.15 + 0.008 * months
    def p_emp(t):
        iv = interviews(t)
        return logistic(base + tau_direct * t + 0.15 * iv)
    p0, p1 = p_emp(0), p_emp(1)
    u = rng.random(n)
    y0, y1 = (u < p0).astype(int), (u < p1).astype(int)
    employed = np.where(trained == 1, y1, y0)
    iv_obs = np.where(trained == 1, iv1, iv0)
    survey = (rng.random(n) < logistic(-0.6 + 1.0 * trained + 1.3 * employed)).astype(int)

    df = pd.DataFrame({
        "seeker_id": [f"RS-{i + 1:06d}" for i in range(n)],
        "reg_year": reg_year,
        "region": region,
        "sex": np.where(female, "F", "M"),
        "age": age,
        "education": np.array(EDU)[edu_i],
        "months_unemployed": months,
        "prior_wage_k": wage,
        "distance_km": distance,
        "region_unemployment": region_unemp,
        "need_score": score,
        "offered": offered,
        "trained": trained,
        "interviews_6m": iv_obs,
        "survey_responded": survey,
        "employed_12m": employed,
    })
    hidden = {"p0": p0, "p1": p1, "p_train": p_train, "lift": lift, "score_true": score_true,
              "lin_t": lin_t}
    return df, hidden


def rd_truth(df, hidden):
    """Effects at the cut-off, from the generator's probabilities, among seekers whose true score is within 1 point of 60."""
    st = hidden["score_true"]
    near = np.abs(st - CUTOFF) < 1.0
    lin_no = hidden["lin_t"] - OFFER * df["offered"].to_numpy()       # the training index without the offer
    pt1 = logistic(lin_no + OFFER)[near]
    pt0 = logistic(lin_no)[near]
    gain = (hidden["p1"] - hidden["p0"])[near]
    itt = np.mean((pt1 - pt0) * gain)                               # offer -> employment, at the line
    first = np.mean(pt1 - pt0)                                      # offer -> training, at the line
    return {"itt_at_cutoff": r3(itt), "first_stage_at_cutoff": r3(first), "late_at_cutoff": r3(itt / first),
            "lifted_seekers": int(hidden["lift"].sum()), "cutoff": CUTOFF}


# ------------------------------------------------------------------ the regional panel

def panel(rng):
    rows = []
    a_f = dict(zip(REGIONS, rng.normal(0, 3.5, len(REGIONS))))
    a_m = {r: a_f[r] + rng.normal(4.0, 1.0) for r in REGIONS}
    seekers = dict(zip(REGIONS, rng.integers(3_000, 12_000, len(REGIONS))))
    nat = {y: 0.8 * (y - 2018) for y in YEARS}
    nat[2020] -= 3.0
    nat[2021] -= 1.0
    truth_rt = {}
    for r in REGIONS:
        g = ADOPT[r]
        for y in YEARS:
            tau = 1.5 + 1.0 * (y - g) if g and y >= g else 0.0
            ant = ANTICIPATION.get(g, 0.0) if g and y == g - 1 else 0.0
            yf = 26.0 + a_f[r] + nat[y] + 1.3 * tau + ant + rng.normal(0, 0.4)
            ym = 33.0 + a_m[r] + nat[y] + 0.8 * tau + ant + rng.normal(0, 0.4)
            share_f = 0.45
            rows.append({"region": r, "year": y, "adopt_year": g,
                         "placement_rate": round(share_f * yf + (1 - share_f) * ym, 2),
                         "placement_women": round(yf, 2), "placement_men": round(ym, 2),
                         "job_seekers": int(seekers[r] * (1 + 0.03 * (y - 2018)))})
            if g and y >= g:
                truth_rt[(r, y)] = (share_f * 1.3 + (1 - share_f) * 0.8) * tau
    df = pd.DataFrame(rows)
    # truths: overall ATT (each treated region-year counts once), by cohort, by event time
    att = np.mean(list(truth_rt.values()))
    by_cohort = {}
    for g in sorted({v for v in ADOPT.values() if v}):
        vals = [v for (r, y), v in truth_rt.items() if ADOPT[r] == g]
        by_cohort[str(g)] = r3(np.mean(vals))
    by_e = {}
    for (r, y), v in truth_rt.items():
        by_e.setdefault(y - ADOPT[r], []).append(v)
    by_event = {str(e): r3(np.mean(v)) for e, v in sorted(by_e.items())}
    first = [v for (r, y), v in truth_rt.items() if ADOPT[r] == 2021]
    t = {"att_overall": r3(att), "att_by_cohort": by_cohort, "att_by_event_time": by_event,
         "first_adopters_2021_att": r3(np.mean(first)),
         "effect_rule": "1.5 points in the adoption year, 1.0 more each year after; women 1.3 times, men 0.8 times",
         "anticipation": {"cohort": 2024, "year": 2023, "points": ANTICIPATION[2024]}}
    return df, t


# ------------------------------------------------------------------ graduate employment, quarterly

def graduates(rng):
    q = [(y, k) for y in YEARS for k in (1, 2, 3, 4)]
    T = len(q)
    t = np.arange(T)
    f1 = 0.10 * t + 0.6 * np.sin(t / 5.0)                    # a slow common trend
    f2 = np.cos(t / 3.0)                                     # a cycle that regions load on differently
    season = np.array([0.0, 0.4, -1.2, 0.8] * len(YEARS))   # graduation in the third quarter
    donors = [r for r in REGIONS if r != APPRENTICE_REGION]
    mu = dict(zip(donors, rng.normal(42, 5, len(donors))))
    l1 = dict(zip(donors, rng.uniform(0.3, 1.8, len(donors))))
    l2 = dict(zip(donors, rng.uniform(-1.0, 1.5, len(donors))))
    mix = {"Sahm": 0.45, "Batin": 0.35, "Jurf": 0.20}
    mu[APPRENTICE_REGION] = sum(w * mu[d] for d, w in mix.items()) + 0.2
    l1[APPRENTICE_REGION] = sum(w * l1[d] for d, w in mix.items())
    l2[APPRENTICE_REGION] = sum(w * l2[d] for d, w in mix.items())
    start = q.index((2023, 1))
    effect = np.array([0.0 if i < start else min(0.75 * (i - start + 1), 3.0) for i in range(T)])
    rows = []
    for r in REGIONS:
        y = mu[r] + l1[r] * f1 + l2[r] * f2 + season + rng.normal(0, 0.3, T)
        if r == APPRENTICE_REGION:
            y = y + effect
        for i, (yy, k) in enumerate(q):
            rows.append({"region": r, "year": yy, "quarter": k, "period": f"{yy}Q{k}", "t": i,
                         "grad_employment": round(float(y[i]), 2)})
    post = effect[start:]
    return pd.DataFrame(rows), {"region": APPRENTICE_REGION, "start": "2023Q1",
                                "effect_by_quarter": [r3(e) for e in post], "mean_post_effect": r3(post.mean()),
                                "true_donor_mix": mix}


# ------------------------------------------------------------------ the earlier analyst's file and pairs (Lab 4.3)

def analyst(df, rng):
    a = df[df["reg_year"] == 2025].drop(columns=["education"]).copy()
    a["age_band"] = pd.cut(a["age"], [19, 29, 39, 55], labels=["20-29", "30-39", "40-55"]).astype(str)
    a["months_band"] = pd.cut(a["months_unemployed"], [-1, 5, 11, 23, 48], labels=["0-5", "6-11", "12-23", "24+"]).astype(str)
    a["wage_band"] = pd.cut(a["prior_wage_k"], [-1, 0, 5, 9, 99], labels=["none", "3-5", "5-9", "9+"]).astype(str)
    keys = ["region", "sex", "age_band", "months_band", "wage_band"]
    pairs = []
    for _, cell in a.groupby(keys, sort=True):
        tr = cell[cell["trained"] == 1]
        co = cell[cell["trained"] == 0]
        k = min(len(tr), len(co))
        if k == 0:
            continue
        tr = tr.sample(k, random_state=int(rng.integers(1e9)))
        co = co.sample(k, random_state=int(rng.integers(1e9)))
        for (_, t), (_, c) in zip(tr.iterrows(), co.iterrows()):
            pairs.append({"pair": len(pairs) + 1, "treated_id": t["seeker_id"], "control_id": c["seeker_id"],
                          "treated_employed": int(t["employed_12m"]), "control_employed": int(c["employed_12m"])})
    a = a.drop(columns=["age_band", "months_band", "wage_band"])
    return a, pd.DataFrame(pairs)


# ------------------------------------------------------------------ the remote-work stipend (Lab 4.4) and capstone C2

def stipend(rng):
    """Monthly women's and men's employment of registered seekers, 13 regions, 2023-01 to 2026-06.
    The stipend reached women in Sidr, Thamad and Batin from 2025-07."""
    months = pd.period_range("2023-01", "2026-06", freq="M")
    reached = {"Sidr", "Thamad", "Batin"}
    rows = []
    for r in REGIONS:
        a = rng.normal(0, 3)
        for i, m in enumerate(months):
            post = r in reached and m >= pd.Period("2025-07", "M")
            eff = 2.0 if post else 0.0
            common = 0.05 * i + 0.8 * np.sin(i / 2.0)
            rows.append({"region": r, "month": str(m), "group": "women", "stipend": int(post),
                         "employment_rate": round(30 + a + common + eff + rng.normal(0, 0.5), 2)})
            rows.append({"region": r, "month": str(m), "group": "men", "stipend": 0,
                         "employment_rate": round(38 + a + common + rng.normal(0, 0.5), 2)})
    return pd.DataFrame(rows), {"regions": sorted(reached), "start": "2025-07", "effect_women_points": 2.0}


def followup_calls(rng):
    """Capstone C2: did a caseworker's follow-up call in the first month raise employment within 6 months?"""
    n = 12_000
    months = np.clip(np.round(rng.gamma(1.6, 7.0, n)), 0, 48)
    age = np.clip(np.round(rng.normal(33, 8, n)), 20, 55)
    female = rng.random(n) < 0.45
    load = rng.integers(40, 140, n)                       # the caseworker's caseload
    online = rng.random(n) < 0.5                          # registered online
    p_call = logistic(0.4 - 0.015 * (load - 90) + 0.03 * months - 0.5 * online)
    called = (rng.random(n) < p_call).astype(int)
    p0 = logistic(-0.3 - 0.05 * months - 0.02 * (age - 33) - 0.2 * female + 0.3 * online)
    p1 = logistic(-0.3 - 0.05 * months - 0.02 * (age - 33) - 0.2 * female + 0.3 * online + 0.30)
    u = rng.random(n)
    emp = np.where(called == 1, u < p1, u < p0).astype(int)
    rated = (rng.random(n) < logistic(-1 + 0.8 * called + 1.0 * emp)).astype(int)   # a collider
    df = pd.DataFrame({"seeker_id": [f"FC-{i + 1:05d}" for i in range(n)], "age": age.astype(int),
                       "sex": np.where(female, "F", "M"), "months_unemployed": months.astype(int),
                       "registered_online": online.astype(int), "caseworker_load": load,
                       "called": called, "rated_service": rated, "employed_6m": emp})
    return df, {"ate": r3(np.mean(p1 - p0)), "att": r3(np.mean((p1 - p0)[called == 1])),
                "collider": "rated_service"}


# ------------------------------------------------------------------ texts: requests and graphs

REQUESTS = [
    {"id": "R1", "from": "Director of programme evaluation",
     "text": "The minister's office asks whether our training track worked. Did it raise employment for the job seekers who took it, in the 2024 and 2025 intakes?"},
    {"id": "R2", "from": "Director of programme evaluation",
     "text": "Ghadir, Batin and Zahr still have no wage subsidy. If we extend it to them next year, how much would placement rise there?"},
    {"id": "R3", "from": "Director of programme evaluation",
     "text": "Caseworkers say the need score line of 60 is too strict. Does offering the training help the job seekers who sit right at the line?"},
]

DAGS = {
    "training": {
        "question": "Did the training track raise employment within 12 months?",
        "treatment": "trained", "outcome": "employed_12m",
        "edges": [
            ["age", "trained"], ["age", "employed_12m"], ["age", "need_score"],
            ["sex", "trained"], ["sex", "employed_12m"], ["sex", "need_score"],
            ["education", "trained"], ["education", "employed_12m"], ["education", "need_score"],
            ["education", "prior_wage"],
            ["months_unemployed", "trained"], ["months_unemployed", "employed_12m"], ["months_unemployed", "need_score"],
            ["prior_wage", "trained"], ["prior_wage", "employed_12m"], ["prior_wage", "need_score"],
            ["prior_wage", "interviews_6m"],
            ["region", "trained"], ["region", "region_unemployment"], ["region_unemployment", "employed_12m"],
            ["distance_km", "trained"],
            ["need_score", "offered"], ["offered", "trained"],
            ["trained", "interviews_6m"], ["interviews_6m", "employed_12m"], ["trained", "employed_12m"],
            ["trained", "survey_responded"], ["employed_12m", "survey_responded"],
        ],
        "candidates": ["age", "sex", "education", "months_unemployed", "prior_wage", "region",
                       "region_unemployment", "distance_km", "need_score", "offered",
                       "interviews_6m", "survey_responded"],
    },
    "subsidy": {
        "question": "Did the wage subsidy raise a region's placement rate?",
        "treatment": "subsidy", "outcome": "placement",
        "edges": [
            ["unemployment_before", "subsidy"], ["unemployment_before", "placement"],
            ["employer_base", "subsidy"], ["employer_base", "placement"],
            ["national_shock", "placement"], ["national_shock", "oil_prices"], ["oil_prices", "employer_base"],
            ["subsidy", "subsidised_hires"], ["subsidised_hires", "placement"], ["subsidy", "placement"],
            ["subsidy", "media_coverage"], ["placement", "media_coverage"],
            ["region_budget", "subsidy"],
        ],
        "candidates": ["unemployment_before", "employer_base", "national_shock", "oil_prices",
                       "subsidised_hires", "media_coverage", "region_budget"],
    },
    "apprenticeship": {
        "question": "Did the graduate apprenticeship raise graduate employment in Ghadir?",
        "treatment": "apprenticeship", "outcome": "grad_employment",
        "edges": [
            ["university_places", "apprenticeship"], ["university_places", "grad_employment"],
            ["industry_mix", "apprenticeship"], ["industry_mix", "grad_employment"],
            ["industry_mix", "employer_demand"], ["employer_demand", "grad_employment"],
            ["apprenticeship", "employer_signups"], ["employer_signups", "grad_employment"],
            ["apprenticeship", "grad_employment"],
            ["apprenticeship", "graduates_staying"], ["grad_employment", "graduates_staying"],
            ["governor_priority", "apprenticeship"],
        ],
        "candidates": ["university_places", "industry_mix", "employer_demand", "employer_signups",
                       "graduates_staying", "governor_priority"],
    },
}


def main():
    rng = np.random.default_rng(SEED)
    DATA.mkdir(exist_ok=True)
    CAP.mkdir(parents=True, exist_ok=True)

    rec, hidden = records(rng)
    rec.to_csv(DATA / "records.csv", index=False, lineterminator=LF)
    pd.DataFrame({"seeker_id": rec["seeker_id"], "true_effect": np.round(hidden["p1"] - hidden["p0"], 4)}).to_csv(
        DATA / "truth_seekers.csv", index=False, lineterminator=LF)
    p0, p1, tr = hidden["p0"], hidden["p1"], rec["trained"].to_numpy() == 1
    sexes = rec["sex"].to_numpy()
    training = {
        "ate": r3(np.mean(p1 - p0)), "att": r3(np.mean((p1 - p0)[tr])), "atu": r3(np.mean((p1 - p0)[~tr])),
        "att_women": r3(np.mean((p1 - p0)[tr & (sexes == "F")])),
        "att_men": r3(np.mean((p1 - p0)[tr & (sexes == "M")])),
        "att_2025": r3(np.mean((p1 - p0)[tr & (rec["reg_year"].to_numpy() == 2025)])),
        "direct_ate_holding_interviews": None,
        "share_trained": r3(tr.mean()),
        "units": "difference in the probability of employment within 12 months (0.05 is 5 points)",
    }
    rd = rd_truth(rec, hidden)

    pan, pan_t = panel(rng)
    pan.to_csv(DATA / "panel.csv", index=False, lineterminator=LF)
    gq, gq_t = graduates(rng)
    gq.to_csv(DATA / "graduates_q.csv", index=False, lineterminator=LF)
    an, pairs = analyst(rec, rng)
    an.to_csv(DATA / "analyst_2025.csv", index=False, lineterminator=LF)
    pairs.to_csv(DATA / "analyst_2025_pairs.csv", index=False, lineterminator=LF)
    st, st_t = stipend(rng)
    st.to_csv(DATA / "stipend_panel.csv", index=False, lineterminator=LF)
    fc, fc_t = followup_calls(rng)
    fc.to_csv(CAP / "followup_calls.csv", index=False, lineterminator=LF)

    training.pop("direct_ate_holding_interviews")
    truth = {"seed": SEED, "training": training, "rd": rd, "subsidy": pan_t, "apprenticeship": gq_t,
             "stipend": st_t}
    (DATA / "truth.json").write_text(json.dumps(truth, indent=1) + "\n", encoding="utf-8", newline="\n")
    (CAP / "truth_c2.json").write_text(json.dumps(fc_t, indent=1) + "\n", encoding="utf-8", newline="\n")
    (DATA / "requests.json").write_text(json.dumps(REQUESTS, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    (DATA / "dags.json").write_text(json.dumps(DAGS, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(truth, indent=1))
    print("pairs:", len(pairs), "analyst rows:", len(an))


if __name__ == "__main__":
    main()
