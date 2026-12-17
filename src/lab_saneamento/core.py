"""Core of ARA 1094 Sanitation Lab: estimated sanitation scenarios.

Transparent, deliberately simple model (all assumptions named constants):
- expanding water service costs WATER_COST_PER_PERSON per newly served person;
- expanding sewage collection costs SEWAGE_COST_PER_PERSON per person;
- each percentage point of loss reduction costs LOSS_COST_PER_POINT_PER_10K
  per 10,000 inhabitants (metering, pressure control, leak repair);
- funding ratio = planned investment / required investment; the achieved
  share of every target gap is progress = 1 - (1 - min(1, ratio))**1.5
  (early money goes further), applied linearly over the horizon;
- per-capita consumption 150 L/day; production = consumption/(1-losses);
- sewage flow = 80% of water consumption of the collected population;
- BOD load 54 g/person/day, removed in proportion to collected x treated.
Estimates for exploring scenarios only — not an engineering study.
"""

WATER_COST_PER_PERSON = 2400.0
SEWAGE_COST_PER_PERSON = 3200.0
LOSS_COST_PER_POINT_PER_10K = 120000.0
PER_CAPITA_L_DAY = 150.0
RETURN_COEFFICIENT = 0.80
BOD_G_PER_PERSON_DAY = 54.0

FIELDS = ("population", "water_coverage_pct", "sewage_coverage_pct",
          "losses_pct", "treatment_pct", "investment_million_per_year",
          "years", "target_coverage_pct", "target_losses_pct")


def validate(s):
    for f in FIELDS:
        if f not in s:
            raise ValueError(f"missing field: {f}")
        float(s[f])  # raises on non-numeric
    if float(s["population"]) <= 0:
        raise ValueError("population must be positive")
    for f in ("water_coverage_pct", "sewage_coverage_pct", "losses_pct",
              "treatment_pct", "target_coverage_pct", "target_losses_pct"):
        if not 0 <= float(s[f]) <= 100:
            raise ValueError(f"{f} must be between 0 and 100")
    if float(s["losses_pct"]) >= 95 or float(s["target_losses_pct"]) >= 95:
        raise ValueError("losses below 95% required")
    if float(s["investment_million_per_year"]) < 0:
        raise ValueError("investment cannot be negative")
    if not 1 <= int(s["years"]) <= 40:
        raise ValueError("years must be between 1 and 40")


def _clamp(v, lo=0.0, hi=100.0):
    return max(lo, min(hi, v))


def simulate(s):
    validate(s)
    pop = float(s["population"])
    years = int(s["years"])
    water0, sewage0 = float(s["water_coverage_pct"]), float(s["sewage_coverage_pct"])
    losses0, treat = float(s["losses_pct"]), float(s["treatment_pct"])
    target_cov = float(s["target_coverage_pct"])
    target_loss = float(s["target_losses_pct"])
    invest_year = float(s["investment_million_per_year"]) * 1e6
    total_invest = invest_year * years

    new_water_people = pop * max(0.0, target_cov - water0) / 100
    new_sewage_people = pop * max(0.0, target_cov - sewage0) / 100
    loss_points = max(0.0, losses0 - target_loss)
    required = (new_water_people * WATER_COST_PER_PERSON
                + new_sewage_people * SEWAGE_COST_PER_PERSON
                + loss_points * LOSS_COST_PER_POINT_PER_10K * pop / 10000)
    ratio = total_invest / required if required > 0 else 1.0
    progress = 1 - (1 - min(1.0, ratio)) ** 1.5

    water1 = water0 + (target_cov - water0) * progress if target_cov > water0 else water0
    sewage1 = sewage0 + (target_cov - sewage0) * progress if target_cov > sewage0 else sewage0
    losses1 = losses0 - loss_points * progress

    def flows(water_cov, sewage_cov, losses):
        consumption_ml = pop * water_cov / 100 * PER_CAPITA_L_DAY / 1e6
        production_ml = consumption_ml / (1 - losses / 100)
        sewage_ml = pop * sewage_cov / 100 * PER_CAPITA_L_DAY * RETURN_COEFFICIENT / 1e6
        bod_removed_kg = pop * sewage_cov / 100 * treat / 100 * BOD_G_PER_PERSON_DAY / 1000
        return consumption_ml, production_ml, sewage_ml, bod_removed_kg

    cons0, prod0, sew0, bod0 = flows(water0, sewage0, losses0)
    cons1, prod1, sew1, bod1 = flows(water1, sewage1, losses1)
    # water no longer produced thanks to lower losses, at final consumption
    saved_ml = cons1 / (1 - losses0 / 100) - prod1 if losses0 > losses1 else 0.0
    served_gain = pop * ((water1 - water0) + (sewage1 - sewage0)) / 100
    score = round(0.4 * water1 + 0.4 * sewage1 + 0.2 * (100 - losses1), 1)

    projection = []
    for t in range(years + 1):
        f = progress * t / years
        w = water0 + max(0.0, target_cov - water0) * f
        g = sewage0 + max(0.0, target_cov - sewage0) * f
        lo = losses0 - loss_points * f
        projection.append({"year": t, "water_coverage_pct": round(w, 2),
                           "sewage_coverage_pct": round(g, 2),
                           "losses_pct": round(lo, 2)})

    return {
        "agent": "ara1094", "date": "2026-12-17",
        "name": s.get("name", "scenario"),
        "population": int(pop), "years": years,
        "investment_total_million": round(total_invest / 1e6, 2),
        "required_million": round(required / 1e6, 2),
        "funding_gap_million": round(max(0.0, required - total_invest) / 1e6, 2),
        "funding_ratio": round(ratio, 3), "progress_pct": round(progress * 100, 1),
        "water_coverage_pct": round(water1, 2),
        "sewage_coverage_pct": round(sewage1, 2),
        "losses_pct": round(losses1, 2),
        "unserved_water_people": int(round(pop * (100 - water1) / 100)),
        "unserved_sewage_people": int(round(pop * (100 - sewage1) / 100)),
        "newly_served_people": int(round(served_gain)),
        "production_ml_day": round(prod1, 3),
        "water_saved_ml_day": round(saved_ml, 3),
        "sewage_collected_ml_day": round(sew1, 3),
        "bod_removed_kg_day": round(bod1, 1),
        "bod_removed_gain_kg_day": round(bod1 - bod0, 1),
        "cost_per_newly_served": round(total_invest / served_gain) if served_gain else None,
        "score": score,
        "projection": projection,
        "assumptions": {
            "water_cost_per_person": WATER_COST_PER_PERSON,
            "sewage_cost_per_person": SEWAGE_COST_PER_PERSON,
            "per_capita_l_day": PER_CAPITA_L_DAY,
            "return_coefficient": RETURN_COEFFICIENT,
        },
    }


def compare(scenarios):
    if not scenarios:
        raise ValueError("no scenarios")
    results = [simulate(s) for s in scenarios]
    ranked = sorted(results, key=lambda r: (-r["score"],
                                             r["cost_per_newly_served"] or 10 ** 12))
    return {"agent": "ara1094", "date": "2026-12-17",
            "best": ranked[0]["name"], "scenarios": ranked}


def demo_scenario():
    return {"name": "Balanced", "population": 120000, "water_coverage_pct": 88,
            "sewage_coverage_pct": 64, "losses_pct": 38, "treatment_pct": 75,
            "investment_million_per_year": 18, "years": 10,
            "target_coverage_pct": 98, "target_losses_pct": 25}


def demo_scenarios():
    base = demo_scenario()
    return [dict(base, name="Conservative", investment_million_per_year=8,
                 target_coverage_pct=94, target_losses_pct=32),
            dict(base),
            dict(base, name="Accelerated", investment_million_per_year=32,
                 target_coverage_pct=100, target_losses_pct=18)]


def chart_svg(scenarios=None):
    data = compare(scenarios or demo_scenarios())["scenarios"]
    # keep the demo order for a stable, readable chart
    order = {s["name"]: i for i, s in enumerate(scenarios or demo_scenarios())}
    data = sorted(data, key=lambda r: order[r["name"]])
    metrics = [("water_coverage_pct", "#2dd4bf", "Water %"),
               ("sewage_coverage_pct", "#38bdf8", "Sewage %"),
               ("score", "#a3e635", "Score")]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="Sanitation scenario indicators">',
           '<rect width="880" height="460" fill="#04141a"/>',
           '<text x="40" y="46" font-family="monospace" font-size="23" font-weight="700" fill="#e6fff8">ARA 1094 — Estimated indicators by scenario</text>']
    for gi, r in enumerate(data):
        gx = 90 + gi * 260
        for mi, (key, color, label) in enumerate(metrics):
            v = float(r[key]); h = v / 100 * 280
            x = gx + mi * 62
            out.append(f'<rect x="{x}" y="{390 - h:.1f}" width="46" height="{h:.1f}" rx="8" fill="{color}"/>')
            out.append(f'<text x="{x + 23}" y="{378 - h:.1f}" text-anchor="middle" font-family="monospace" font-size="13" fill="#ccfbf1">{v:.0f}</text>')
            if gi == 0:
                out.append(f'<text x="{x + 23}" y="438" text-anchor="middle" font-family="monospace" font-size="12" fill="{color}">{label}</text>')
        out.append(f'<text x="{gx + 85}" y="416" text-anchor="middle" font-family="monospace" font-size="15" font-weight="700" fill="#f0fdfa">{r["name"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
