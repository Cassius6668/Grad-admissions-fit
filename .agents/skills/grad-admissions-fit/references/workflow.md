# Research and reporting

## Inventory and scope

- Default to the requested graduate level, upcoming intake, and on-campus route unless the user says otherwise. Explicitly record assumptions and the search date. Ask about an ambiguous institution or degree level if it changes coverage.
- Start with the official university-wide degree catalog and admissions site. Check relevant departments and joint programs, with name variants across the user's target and adjacent fields. Inspect officially listed programs even if their titles are unfamiliar. Record which catalogs/departments were inspected and where access limited coverage; never claim exhaustive coverage if gaps remain.
- Identify programs by degree + program + campus + mode + home unit where admissions requirements differ. Keep genuine tracks distinct only when they change eligibility, curriculum or application routing. Separate online, branch campuses, certificates, PhDs and other out-of-scope pathways rather than conflating them.
- Check the official program and application pages for application status, intake, exact deadlines, requirements, and curriculum. Verify rules for multiple applications before suggesting a package; flag source conflicts or closed deadlines. A merely preferred course or major is not a hard prerequisite.

## Evidence

- Normalize the applicant's original grade scales separately from third-party evaluations; do not infer percentiles or convert grades ad hoc. Use coursework grades, relevant prerequisites, project ownership, functional achievements and stated career constraints, not just employers and headline GPA.
- Official same-program, same-route cohort evidence anchors competitiveness, not marketing copy or minimum eligibility. Label the intake, denominator, and whether a number is for applicants, offers, or enrollees. Nationality is not undergraduate location; counts of enrolled students cannot establish an admit rate on their own.
- Use public original posts on Xiaohongshu, Zhihu (official search MCP if authorized), 1Point3Acres, GTER, Reddit, or GradCafe as low-weight context only. Graduate and official alumni bios can corroborate transitions but do not prove admission grades. Seek admissions and rejections, deduplicate, and record the exact degree, cycle, campus, undergraduate major and GPA basis. Treat agency ads, recycled screenshots, AI summaries and missing key fields as unverified leads. A confirmed outlier is still not a cutoff or a representative case. Never bypass a login or paywall.
- Screen authenticity and comparability separately. First-person accounts with a consistent application-to-enrollment timeline or independent corroboration are more traceable. A screenshot can corroborate a decision but not the claimed GPA. Promotional funnels, copy-pasted descriptions or claims like "low GPA, Ivy admit" require exact track, study mode, decision type and GPA basis before the underlying outcome can inform even a qualitative comparison. Anonymity alone is not evidence of fabrication.
- If delegation is available and authorized, separate official research, Chinese-language cases, and other cases; otherwise run the passes sequentially. Give researchers only public program identifiers and broad comparison categories. Do not increase social weight because official evidence is missing.

## Final report

Use one row per viable or unresolved route. For each row, explain the strongest evidence and largest gap; cite the official requirements and relevant cohort evidence near the claim. Preserve exact fit scores or intervals, tier status, and confidence from the scorer. Include relevant case limitations, the scoped exclusions with reasons, and the top actions (e.g. confirm a course prerequisite, prioritize a specific track, or verify a deadline).

For a reassessment with saved inputs, run `python3 <skill-dir>/scripts/compare.py <previous.json> <current.json>`. It shows added/removed programs, changed judgments and citations, and before/after decisions using today's scorer for both snapshots. Inspect the cited records locally before attributing any difference to new evidence, changed preferences, or corrected input. Changed page content at the same URL is only detectable if it is captured in the source record or judgment; the tool does not re-fetch pages. If the previous snapshot is missing, say the change cannot be mechanically verified.
