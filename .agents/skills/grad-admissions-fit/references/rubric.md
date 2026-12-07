# Rubric v1.1

## Fit score: not an admission probability

| Axis | Weight | What to assess |
| --- | ---: | --- |
| academic | 35 | Preparation in relevant math/technical courses, grades on original scale, and coverage of expected foundations |
| technical | 30 | Direct relevance, personal ownership and outcome evidence across research, projects and work |
| curriculum | 25 | Whether required/elective pathways directly support the stated career and learning goals |
| preferences | 10 | Compatibility with constraints e.g. cost, geography, duration, research/thesis or internship |

Use the same anchors everywhere: **0** confirmed non-alignment; **1** major gap; **2** partial alignment; **3** solid alignment; **4** strong direct alignment. Use `null` for insufficient information, not 0 or 2. Award 4 only from direct, specific evidence, not prestige. Keep the same preference baseline across programs. Where there are no optional preferences, use 3 consistently with the reason "No additional preference constraints" and cite the applicant summary. A non-negotiable constraint is a scope exclusion, not a small score penalty.

Unrated axes produce a lower/upper score range; do not reorder ambiguous ranges as though their midpoints were measured. The shortlist is sorted by eligibility, then conservative fit (lower bound first, narrower range first for equal lower bounds), then stable program ID. This is not a ranking of admissions odds.

## Eligibility, competitiveness and confidence

Mark each checked hard requirement `met`, `unmet`, or `unknown`. Mark `unmet` only with an explicit applicable rule and known applicant facts. Check published gates such as intake availability, degree, language, required testing, mandatory prerequisites and application timing. An unmet gate overrides fit; an unresolved gate prevents a tier from being treated as confirmed.

Academic competitiveness is a separate comparison: `above`, `comparable`, `below`, `well-below`, or `unknown`. Use official directly applicable cohort/admissions information for any non-unknown comparison, considering GPA scale, relevant courses, and program type. If official data do not support that comparison, keep it unknown even with social posts. An official minimum alone never qualifies as a cohort benchmark. Give each decision a reason. A known comparison without visible official support is rejected by the scorer.

With a known comparison and eligible status: `well-below` yields high reach (彩票); `below` yields reach (冲刺); `comparable`/`above` yields match (匹配) only if both academic and technical axes are at least 3 and the official comparison is detailed, otherwise reach. Sector-wide or selected alumni profiles never confer a match. A program with no sufficiently comparable official data gets a provisional reach, or provisional high reach for a supported major academic/technical gap. Safety (保底) requires match-level preparation, an above-cohort comparison, and an evidence-supported range with a lower bound of at least 70%. It is never a guarantee.

## Personal admission probability

Include a range only for verified eligibility, a detailed applicant comparison, and an official quantitative anchor for the same route (such as recent applicant/offer counts or an official admit rate). Explain the intake, denominator, and how the documented applicant's strengths and gaps move the estimate relative to the baseline. Keep ranges broad and round endpoints to 5 percentage points; omit the estimate if it would be speculative. Class size alone, published minimums, internal fit, tier, social posts, and aggregate school rates are not quantitative anchors. Do not use fixed probability bands keyed solely to tier or convert a fit score to a probability. This is a reproducible record of a judgment, not a calibrated predictive model. The program-level admit rate, when known, is not the applicant's probability.

## JSON contract

Top-level fields: `university`, `intake`, `as_of` (ISO date), `sources` map, `programs` list. Each source has `kind` (`official-rule`, `official-cohort`, `official-admit-rate`, `applicant`, `community`), `label`, and a direct HTTP(S) `url` except for the applicant record. IDs must be unique and stable. Record distinct routes with distinct IDs. A single page may be cited under two IDs when it contains both cohort comparisons and applicant/offer data.

A program has `id`, `name`, `gates`, `axes`, and `benchmark`. Gates contain `label`, `status`, `reason`, `refs`; known gate decisions require both an official rule and applicant facts. Use the scope audit for personal non-negotiables. Each axis contains `level`, `reason`, `refs`; known ratings require applicant evidence, and known curriculum ratings additionally require program evidence. Ratings cannot cite community evidence. Benchmark fields are `position`, `quality` (`none`, `limited`, `detailed`), `reason`, `refs`. A non-unknown benchmark needs an official cohort reference; `detailed` is reserved for sufficient same-route, recent, relevant evidence to support a comparative judgment. Put the admission cases and coverage notes in the narrative, not in numerical inputs.

Optionally provide `admission_estimate` with integer `low` and `high` in percent, a `reason`, and `refs` to both the applicant record and an `official-admit-rate` anchor. The endpoints must be positive, below 100, multiples of five, and at least 15 points apart. Omit the field or pass null if a range is not defensible. The output field `admission_probability_percent` is null in that case.

The scorer validates structure and evidence categories, not the truth, page content or interpretation of an assertion. Preserve the input privately so the same evidence can be rerun; never commit real dossiers.
