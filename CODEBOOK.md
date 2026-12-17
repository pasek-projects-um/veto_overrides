# Codebook — master veto override audit

This codebook describes the **working** December 17, 2026 master CSV. Each record is a candidate override or flagged exclusion. Empty CSV fields represent missing/unknown or inapplicable values; **do not treat blanks as zero**. Boolean fields may be blank when no classification was made. Stage numbers (`v3`, `v8`, etc.) are research pass labels, not independent verification standards.

**Critical naming caution:** `official_*` variables record *working preferred* archival transcriptions and are **not necessarily verified**. Voteview, Senate inventory numbers, and House/Senate chamber roll-call numbers are different identifier systems.

| Column | Description |
|---|---|
| `override_id` | Working unique identifier, generally congress number plus bill identifier; not an official bill identifier. |
| `congress` | Congress number. |
| `bill_number` | Working bill or resolution identifier. May need archival normalization. |
| `president` | President who vetoed the measure. |
| `date_house` | Original linked Voteview House date (not necessarily preferred). |
| `date_senate` | Original linked Voteview Senate date (not necessarily preferred). |
| `rollnumber_house` | Original linked Voteview House roll-call number. |
| `rollnumber_senate` | Original linked Voteview Senate roll-call number. |
| `yea_count_house` | Voteview-linked House affirmative count; preserves original source value. |
| `yea_count_senate` | Voteview-linked Senate affirmative count; preserves original source value. |
| `nay_count_house` | Voteview-linked House negative count; preserves original source value. |
| `nay_count_senate` | Voteview-linked Senate negative count; preserves original source value. |
| `yea_share_house` | Affirmative fraction from original Voteview House-linked totals. |
| `yea_share_senate` | Affirmative fraction from original Voteview Senate-linked totals. |
| `individual_records_house` | Number of filtered individual-vote observations joined to House roll call; may be missing. |
| `individual_records_senate` | Number of filtered individual-vote observations joined to Senate roll call; may be missing. |
| `president_archive` | Inherited presidential veto inventory identifier or archival label. |
| `veto_date` | Working date the presidential veto was issued; date-only unless timestamp also present. |
| `official_date_house` | Working preferred House override date; NOT independently certified as official. |
| `official_date_senate` | Working preferred Senate override date; NOT independently certified as official. |
| `official_yea_house` | Working preferred House yea total; despite 'official' naming, not uniformly verified. |
| `official_nay_house` | Working preferred House nay total; despite 'official' naming, not uniformly verified. |
| `official_yea_senate` | Working preferred Senate yea total; despite 'official' naming, not uniformly verified. |
| `official_nay_senate` | Working preferred Senate nay total; despite 'official' naming, not uniformly verified. |
| `source_url` | Inherited locator for presidential veto reference or archival source; not a guaranteed verified citation. |
| `audit_origin` | Provenance label indicating how record entered the audit. |
| `mechanism` | Inherited classification of veto/override mechanism, where supplied. |
| `voteview_rollnumber_house` | Linkage-candidate House Voteview roll number. |
| `voteview_rollnumber_senate` | Linkage-candidate Senate Voteview roll number. |
| `_merge` | Inherited merge-indicator field from an earlier construction pass. |
| `status` | Record population/adjudication status. Included: baseline_unverified, baseline_with_archival_candidate, added_archival_candidate. Excluded: judicial_disposition, excluded_apparent_false_positive. |
| `actual_voteview_bill_house` | Bill identifier actually recorded on linked House Voteview roll. |
| `voteview_description_house` | Linked House Voteview roll-call description. |
| `delta_yea_house` | Working preferred minus Voteview-linked House yea count (inherited computation). |
| `delta_nay_house` | Working preferred minus Voteview-linked House nay count (inherited computation). |
| `official_yea_share_house` | House affirmative fraction using working preferred counts. |
| `days_veto_to_house` | Calendar days from working veto date to working House override date. |
| `actual_voteview_bill_senate` | Bill identifier actually recorded on linked Senate Voteview roll. |
| `voteview_description_senate` | Linked Senate Voteview roll-call description. |
| `delta_yea_senate` | Working preferred minus Voteview-linked Senate yea count (inherited computation). |
| `delta_nay_senate` | Working preferred minus Voteview-linked Senate nay count (inherited computation). |
| `official_yea_share_senate` | Senate affirmative fraction using working preferred counts. |
| `days_veto_to_senate` | Calendar days from working veto date to working Senate override date. |
| `days_veto_to_final` | Calendar days from veto to final chamber override vote. |
| `days_veto_to_first` | Calendar days from veto to first chamber override vote. |
| `days_between_chambers` | Calendar days between House and Senate override votes. |
| `verification_this_pass` | Inherited verification assessment from an early audit pass; not a current attestation. |
| `verification_note` | Free-text inherited audit note. |
| `verification_v3` | Inherited stage-3 verification assessment. |
| `official_roll_house` | Inferred/working House official chamber roll number; distinct from Voteview ID. |
| `official_roll_senate` | Inferred/working Senate official chamber roll number; distinct from Voteview ID. |
| `override_subtype` | Inherited override classification (regular/pocket-veto or other historical subtype). |
| `verification_v4` | Inherited stage-4 verification label. |
| `verification_v4_note` | Inherited stage-4 verification note. |
| `verification_v5` | Inherited stage-5 verification label. |
| `verification_v5_date_match_house` | Flag for whether working House dates agreed at stage 5. |
| `verification_v5_date_match_senate` | Flag for whether working Senate dates agreed at stage 5. |
| `verification_v5_note` | Inherited stage-5 note. |
| `archive_item_v6` | Inherited archival veto item number from stage 6. |
| `verification_v6` | Inherited stage-6 verification label. |
| `verification_v6_note` | Inherited stage-6 verification note. |
| `archive_item_v7` | Inherited archival veto item number from stage 7. |
| `verification_v7` | Inherited stage-7 verification label. |
| `v7_link_house` | Stage-7 House roll-call linkage annotation. |
| `v7_link_senate` | Stage-7 Senate roll-call linkage annotation. |
| `v8_source_check` | Stage-8 inherited audit source-check status. |
| `v8_note` | Stage-8 discrepancy or reconciliation note. |
| `v8_actual_roll_house` | Stage-8 diagnostic: linked Voteview roll number for house. |
| `v8_linked_bill_number_house` | Stage-8 diagnostic: bill identifier on linked Voteview roll for house. |
| `v8_linked_date_house` | Stage-8 diagnostic: date on linked Voteview roll for house. |
| `v8_linked_yea_count_house` | Stage-8 diagnostic: yea total on linked Voteview roll for house. |
| `v8_linked_nay_count_house` | Stage-8 diagnostic: nay total on linked Voteview roll for house. |
| `v8_actual_roll_senate` | Stage-8 diagnostic: linked Voteview roll number for senate. |
| `v8_linked_bill_number_senate` | Stage-8 diagnostic: bill identifier on linked Voteview roll for senate. |
| `v8_linked_date_senate` | Stage-8 diagnostic: date on linked Voteview roll for senate. |
| `v8_linked_yea_count_senate` | Stage-8 diagnostic: yea total on linked Voteview roll for senate. |
| `v8_linked_nay_count_senate` | Stage-8 diagnostic: nay total on linked Voteview roll for senate. |
| `v9_note` | Stage-9 discrepancy or reconciliation note. |
| `v10_note` | Stage-10 discrepancy or reconciliation note. |
| `v11_note` | Stage-11 discrepancy or reconciliation note. |
| `calendar_days_to_final_recomputed` | Recomputed date-only days from veto to final House/Senate override. |
| `hours_lower_bound_date_only` | Loose lower bound on elapsed veto-to-final-override hours based on dates alone; not exact. |
| `hours_upper_bound_date_only` | Loose upper bound on elapsed veto-to-final-override hours based on dates alone; not exact. |
| `under_48h_date_class` | Date-based category for potential sub-48-hour overrides. |
| `house_vote_time_local` | Working time of day assigned to House override vote, when recovered; timezone and timestamp meaning require verification. |
| `senate_vote_time_local` | Working time of day assigned to Senate override vote, when recovered; timezone and timestamp meaning require verification. |
| `veto_time_local` | Working time of day assigned to presidential veto, when recovered. |
| `house_time_source` | Working source locator for House timestamp. |
| `senate_time_source` | Working source locator for Senate timestamp. |
| `veto_time_source` | Working source locator for veto timestamp. |
| `v12_primary_check` | Inherited stage-12 primary-source check note. |
| `hours_between_recorded_votes` | Absolute hours between available chamber timestamps; not veto-to-final elapsed time. |
| `hours_veto_to_final` | Elapsed hours from veto to final override, if both requisite timestamps independently known. |
| `v13_journal_locator` | Inherited Congressional Globe/Journal/Record locator. |
| `v13_inventory_item` | Inherited veto inventory item reference from stage 13. |
| `v13_inventory_check` | Stage-13 status of matching a veto inventory. |
| `v13_inventory_source` | Stage-13 source locator for inventory matching. |
| `v14_clock_verification` | Inherited stage-14 clock-time verification statement; not independently reassessed here. |
| `hours_veto_to_recorded_final_lower` | Working lower bound on veto-to-final hours using final chamber clock time and unknown veto clock time. |
| `hours_veto_to_recorded_final_upper` | Working upper bound on veto-to-final hours using final chamber clock time and unknown veto clock time. |
| `house_date` | Convenience House date derived during legislative-opportunity screening; usually duplicates preferred date. |
| `senate_date` | Convenience Senate date derived during legislative-opportunity screening; usually duplicates preferred date. |
| `veto_weekday` | Weekday derived from working veto date. |
| `final_weekday` | Weekday of later chamber override. |
| `calendar_days` | Calendar-day difference between veto and final override. |
| `interior_weekend_days` | Number of Saturday/Sunday dates strictly between veto and final override. |
| `veto_on_weekend` | Whether veto date falls on Saturday or Sunday. |
| `origin_inferred` | Likely originating chamber inferred from bill prefix (H or S); heuristic, not independently verified. |
| `chronology_conflict` | Flag for inferred originating-chamber override chronology inconsistent with veto/other chamber dates. |
| `origin_interior_rollcall_days` | Number of intervening dates with recorded Voteview roll calls in inferred originating chamber. |
| `origin_interior_dates_without_rollcall` | Number of intervening dates lacking Voteview roll call in inferred originating chamber; does NOT imply adjournment. |
| `origin_override_date_has_rollcall` | Whether inferred originating chamber has Voteview roll calls on its override date. |
| `second_interior_rollcall_days` | Number of intervening dates with recorded Voteview roll calls in second chamber. |
| `second_interior_dates_without_rollcall` | Number of intervening dates lacking Voteview roll call in second chamber; does NOT imply adjournment. |
| `second_override_date_has_rollcall` | Whether second chamber has Voteview roll calls on its override date. |
| `interior_rollcall_days_total` | Sum of intervening chamber-specific roll-call days in both procedural stages. |
| `opportunity_screen` | True when inferred chamber chronology is consistent and no intervening roll-call days were found; NOT proof of first legislative opportunity. |

## Population selection

Include candidate bicameral overrides by retaining statuses starting with `baseline_` or `added_`; keep `judicial_disposition` and `excluded_apparent_false_positive` only for the audit trail. Candidate status does not mean independently verified.

## Recommended derived variables

```python
pool = (official_yea_house + official_yea_senate) / (official_yea_house + official_nay_house + official_yea_senate + official_nay_senate)
mean_chamber = 0.5 * (official_yea_house / (official_yea_house + official_nay_house) + official_yea_senate / (official_yea_senate + official_nay_senate))
```

A same-day or next-day override is not guaranteed to have a shorter elapsed duration than another case without presidential veto timestamps. The `opportunity_screen` field is an index of **recorded roll-call activity**, not a congressional adjournment calendar.
