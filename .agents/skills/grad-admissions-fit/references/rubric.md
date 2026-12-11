# Rubric v1.2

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

`benchmark` records the official cohort comparison (`above`, `comparable`, `below`, `well-below`, or `unknown`), not the full admissions judgment. Keep it `unknown` without suitable official data. A minimum is not a cohort profile. This limits what can be claimed about past admits, not the ability to estimate competitiveness.

For new assessments always write a separate `outlook` for each eligible route:

1. Start from that program's selectivity: same-route applicant and offer data if available; otherwise triangulate stated audience, screening criteria, comparable past profiles, and any meaningful evidence about cohort or recruiting scale. Class size, degree title, school ranking, a single admit, and published minimums cannot determine difficulty by themselves. Related routes can inform an analogy if differences are stated, never supply this program's rate.
2. Compare the applicant with this route: GPA basis (original vs evaluated), key coursework and grades, relevant research and internships, project ownership, and treatment of applicants from other majors. Explain one or more specific strengths and limitations. Do not compare everyone with a generic DS/CS pool. Importance of a gap depends on the route; not every professional program needs a publication or theoretical research.
3. Decide independently: `match` when the applicant is plausibly competitive in this pool, `reach` when a meaningful gap or documented selectivity makes admission an uphill prospect, `high-reach` for a clearly steeper gap or unusually selective route. No required distribution; neither the best nor worst option within a school automatically earns a category. Missing data lowers confidence, not tier. `safety` requires strong readiness, detailed above-cohort evidence, and a supported range with lower bound at least 70%; it is not guaranteed.

For example, two eligible DS programs with the same applicant can yield Match and Reach if one demonstrably recruits applied engineers and the other demands stronger statistical preparation or has a substantially more selective pool. Conversely, two eligible DS programs can both be Match. These are logic checks, not preset ratings for any school.

## Personal admission probability

Give a broad personal range by default for eligible programs with enough known facts to judge the route and applicant. If a same-route official rate is available, explain intake, denominator, and how the applicant differs from the overall pool. Otherwise use the official description/requirements and the documented comparison in `outlook` as the qualitative baseline, noting uncertainty: label it a rough judgment, not a measured rate. Round endpoints to 5 percentage points, and generally use wider ranges when comparisons are sparse or noisy. Don't shift every midpoint downward because fewer statistics are available. Check ranges and tiers tell a coherent story, without a fixed lookup chart or adjustments based on fit score. Omit only if the exact route, a material hard gate, key applicant facts, or any credible basis for a program-specific judgment is missing; name the blocker. An unresolved gate can be discussed as an explicit *if satisfied* scenario in notes, not passed off as unconditional odds. This is not a calibrated predictive model.

## JSON contract

Top-level fields: `university`, `intake`, `as_of` (ISO date), `sources` map, `programs` list. Each source has `kind` (`official-rule`, `official-cohort`, `official-admit-rate`, `applicant`, `community`), `label`, and a direct HTTP(S) `url` except for the applicant record. IDs must be unique and stable. Record distinct routes with distinct IDs. A single page may be cited under two IDs when it contains both cohort comparisons and applicant/offer data.

A program has `id`, `name`, `gates`, `axes`, and `benchmark`. Gates contain `label`, `status`, `reason`, `refs`; known gate decisions require both an official rule and applicant facts. Use the scope audit for personal non-negotiables. Each axis contains `level`, `reason`, `refs`; known ratings require applicant evidence, and known curriculum ratings additionally require program evidence. Ratings cannot cite community evidence. Benchmark fields are `position`, `quality` (`none`, `limited`, `detailed`), `reason`, `refs`. A non-unknown benchmark needs an official cohort reference; `detailed` is reserved for sufficient same-route, recent, relevant evidence to support a comparative judgment. Put the admission cases and coverage notes in the narrative, not in numerical inputs.

For new assessments provide `outlook` with `tier`, `reason` (both route and applicant rationale), and `refs` including `official-rule` and `applicant`. Community references can corroborate, never replace, these sources. Put the personal interval in `admission_estimate` with integer `low` and `high` in percent, `reason`, and `refs` including the applicant plus `official-admit-rate` or, with an outlook, `official-rule`. Endpoints are positive, below 100, multiples of five, and at least 15 points apart. If a range cannot be given, omit or use null and explain why in the report. Older snapshots without `outlook` still load; an eligible legacy row with no benchmark is now `assessment-pending`, not a default reach. A rerun on v1.2 does not recover the original v1.1 decision unless it was saved separately.

The scorer validates structure and evidence categories, not the truth, page content or interpretation of an assertion. Preserve the input privately so the same evidence can be rerun; never commit real dossiers.
