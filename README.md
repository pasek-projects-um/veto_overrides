# Historical U.S. Congressional Veto Overrides — audit dataset

**Status: preliminary research release (v0.1.0, December 17, 2026).** This is a working, publicly inspectable historical audit. It is **not** a fully adjudicated or independently certified census of presidential veto overrides.

## Research provenance and AI assistance

**This is a human-directed, substantially AI-assisted research project.** Josh Pasek initiated the research, supplied Voteview data, directed the historical comparisons and methodological decisions, and authorized this preliminary release. OpenAI's ChatGPT assisted with data processing and linkage, historical source discovery and candidate transcriptions, audit annotations, timing calculations, analysis code, documentation, and repository preparation.

AI-generated historical transcriptions, source locators, and verification notes may contain errors, including incorrect citations or assertions of verification that are not supported by direct inspection. They have not all been independently checked by a human against the original congressional records. The automated integrity checks establish internal consistency, not historical accuracy or completeness. Readers should treat this release as a research aid and independently verify observations supporting substantive historical claims. Corrections with primary-source references are welcome.

## Data

**Canonical dataset:** [`data/veto_master_audit.csv`](data/veto_master_audit.csv)

One record per putative veto override or explicitly flagged exclusion, with historical dates, chamber vote totals, Voteview roll-call linkages, alternative transcriptions, source locators, chronological information, and a cumulative audit history. The initial file has **113 rows and 117 columns**:

- **110** candidate bicameral veto overrides (`status` starts with `baseline_` or `added_`).
- **2** rows labeled `judicial_disposition`, excluded from the principal bicameral comparison pending legal/historical reconciliation.
- **1** row labeled `excluded_apparent_false_positive`, excluded because the linked votes appear to be ordinary legislative action rather than a veto override.

The U.S. Senate's official historical summary reports **112** overrides before the December 2026 events. **Our 110-row candidate population has not yet been fully reconciled to that official total.** The two judicial-disposition cases and other classification questions must be investigated; do not present the 110 rows as an exhaustive verified universe.

**Release scope:** the master audit CSV is the sole published data table. Internal derived roll-call, timing, discrepancy, and simulation CSVs are not necessary to use this release.

## Sources and provenance

The working audit joins historical **Voteview** congressional roll-call information to presidential-veto inventories and candidate archival transcriptions. Useful external documentation:

- [U.S. Senate: Vetoes, 1789 to Present](https://www.senate.gov/legislative/vetoes/vetoCounts.htm)
- [Voteview: roll-call data documentation](https://voteview.com/articles/data_help_rollcalls)
- [Voteview: individual vote data documentation](https://voteview.com/articles/data_help_votes)
- [Voteview data downloads](https://voteview.com/data)

Individual `source_url` and archival-item fields are inherited research locators. **They do not, by themselves, indicate that the linked source was independently inspected or that its transcription has been verified.** Some historical roll calls have inconsistent bill identifiers, counts, or dates across resources. Those conflicts are retained for auditability.

Despite the naming, **`official_yea_house`, `official_nay_house`, `official_yea_senate`, `official_nay_senate` and `official_date_*` are current *working preferred transcriptions***, not a guarantee of official authentication. The original `yea_count_*` and `nay_count_*` fields reflect the underlying Voteview-linked values. `v8_linked_*` fields retain additional diagnostics from a later linkage check.

## Suggested analysis

To analyze candidate completed bicameral overrides, use the following filter, rather than treating every row as a completed override:

```python
import pandas as pd

df = pd.read_csv("data/veto_master_audit.csv")
cases = df[df["status"].str.startswith(("baseline_", "added_"), na=False)].copy()
cases["combined_yeas"] = cases["official_yea_house"] + cases["official_yea_senate"]
cases["combined_nays"] = cases["official_nay_house"] + cases["official_nay_senate"]
cases["pooled_yea_share"] = (
    cases["combined_yeas"] / (cases["combined_yeas"] + cases["combined_nays"])
)
```

This sample uses working preferred counts and **does not resolve outstanding primary-source disputes**. Rankings, especially claims about an all-time record, should be checked against discrepant cases and the Senate's historical inventory.

### Consensus measures

- **Pooled yea share:** `(House yea + Senate yea) / (House yea + House nay + Senate yea + Senate nay)`; weights chambers by the number voting.
- **Equal-chamber yea share:** arithmetic mean of the two chamber affirmative shares.
- **Weakest-chamber yea share:** minimum of the House and Senate affirmative shares.
- **Dissent count:** sum of both chambers' recorded nays.

Paired/announced positions and abstentions are **not** automatically added to the yea/nay denominator. Historical vote-count conventions require separate verification.

### Timing and legislative opportunity

Dates are more complete than clock times. Calendar-day intervals are **not precise elapsed-hour durations**. Unknown veto times prevent tight hour rankings. Date-based timing intervals are bounds, not exact measurements. A day with no Voteview roll call is **not** proof that Congress was not in session; legislative-opportunity columns are screening indicators only, not validated session-hour histories.

## Audit and limitations

- Original Voteview roll-call metadata, selected working archival counts, and later comparison fields are retained separately instead of overwriting conflicting evidence.
- Many `status` values deliberately include `unverified` or `archival_candidate`; these are not publication-grade verification labels.
- Some `verification_v*` notes were inherited from earlier research passes. Treat them as **research notes**, not as certifications of direct inspection.
- Voteview roll numbers, official chamber roll numbers, and archival inventory item numbers refer to different numbering systems.
- The full input Voteview files are not checked into this repository. Obtain those from Voteview for independent linkage replication; the CSV itself provides the audit results.
- Coverage ends with the cases represented in this snapshot. **The pending December 2026 Senate vote is not entered as a completed override.**

See [CODEBOOK.md](CODEBOOK.md) for the 117 variables, [CHANGELOG.md](CHANGELOG.md) for release history, and [scripts/validate_master.py](scripts/validate_master.py) for repeatable integrity diagnostics.

## Citation and reuse

Suggested citation: *Historical U.S. Congressional Veto Overrides: Working Audit Dataset*, preliminary release v0.1.0 (December 17, 2026), repository: https://github.com/pasek-projects-um/veto_overrides .

No reuse license has yet been selected for the newly assembled dataset and documentation. Third-party source data remain subject to their own terms. Please raise corrections with a source citation using a GitHub issue.

## Versioning

The public CSV is intended to have a stable path. Subsequent corrections should preserve prior releases through commits/tags and explain substantive changes in [CHANGELOG.md](CHANGELOG.md). This initial publication is not a final historical adjudication.
