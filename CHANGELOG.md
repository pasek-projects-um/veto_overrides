# Changelog

All changes to the **public canonical master audit dataset** should be recorded here. Commit history preserves the public version; a version tag may be added once classification and source validation are further stabilized.

## v0.1.0 — 2026-12-17 (preliminary public audit)

- Published the inherited working master as `data/veto_master_audit.csv` (113 records; 117 variables).
- Retained 110 candidate bicameral overrides, two `judicial_disposition` rows, and one `excluded_apparent_false_positive` row. These are working classifications, not final census determinations.
- Preserved original Voteview-linked vote totals and dates alongside working preferred archival transcriptions, source URLs, alternate roll-call identifiers, unresolved discrepancy flags, and stage-by-stage audit annotations.
- Preserved date-based speed ranges, limited chamber clock-time observations, weekend dates and roll-call-based legislative-opportunity screens.
- Added README, codebook and a standalone validation utility.
- Known limitations: independent source inspection is incomplete; the 110 candidate overrides are not yet reconciled to the U.S. Senate's official 112 historical override total; individual-vote cast-code diagnostics require adjudication; timing and session-activity measures are provisional.
- The veto override under consideration on December 17, 2026 is **not** entered as completed in this version. This file is a historical baseline.

### Outstanding adjudication tasks

1. Reconcile the Senate's historical override total and excluded/judicial cases to the case universe.
2. Validate close-consensus comparators using primary House and Senate roll calls.
3. Resolve count, date and identifier mismatches between Voteview, veto inventories, and congressional journals/records.
4. Establish presidential veto and chamber vote timestamps for plausible rapid historical comparators.
5. Replace stage-specific provisional `verification_*` notes with source-level verification when supported by inspected evidence.
6. Decide dataset/documentation reuse licensing and archive an immutable versioned release.

No historical vote totals were newly adjudicated during the initial GitHub publication.
