#!/usr/bin/env python3
"""Check the published veto override audit without changing any historical values.

Usage:
    python -m pip install pandas
    python scripts/validate_master.py
    python scripts/validate_master.py data/veto_master_audit.csv

All conclusions are conditional on the inherited source transcriptions.
This utility does NOT independently verify congressional source materials.
"""
import argparse
from pathlib import Path
import pandas as pd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "csv", nargs="?",
        default=str(Path(__file__).resolve().parents[1] / "data" / "veto_master_audit.csv"),
    )
    args = parser.parse_args()
    df = pd.read_csv(args.csv, low_memory=False)
    errors = []
    warnings = []

    def flag(bad, message, severity="warning"):
        if bad:
            (errors if severity == "error" else warnings).append(message)

    required = [
        "override_id", "congress", "bill_number", "president", "status",
        "veto_date", "official_date_house", "official_date_senate",
        "official_yea_house", "official_nay_house",
        "official_yea_senate", "official_nay_senate",
    ]
    flag(any(c not in df.columns for c in required), "Required columns missing", "error")
    if errors:
        print("ERRORS:", errors)
        raise SystemExit(2)

    flag(df["override_id"].duplicated().any(), "Duplicate override_id", "error")
    included = df["status"].fillna("").str.startswith(("baseline_", "added_"))
    active = df.loc[included].copy()

    for c in ["official_yea_house", "official_nay_house", "official_yea_senate", "official_nay_senate"]:
        flag(active[c].isna().any(), f"Included records missing {c}", "error")
        flag((active[c].dropna() < 0).any(), f"Negative count in {c}", "error")

    for c in ["veto_date", "official_date_house", "official_date_senate"]:
        active[c + "_dt"] = pd.to_datetime(active[c], errors="coerce")
        flag(active[c + "_dt"].isna().any(), f"Included records missing/invalid {c}", "error")

    if not errors:
        for chamber in ("house", "senate"):
            yes = active[f"official_yea_{chamber}"]
            no = active[f"official_nay_{chamber}"]
            bad = active[yes < 2 * no]
            flag(len(bad), f"Below two-thirds in {chamber}: " + ", ".join(bad["override_id"]), "error")
            bad_dates = active[active[f"official_date_{chamber}_dt"] < active["veto_date_dt"]]
            flag(len(bad_dates), f"{chamber} vote predates veto: " + ", ".join(bad_dates["override_id"]), "error")

        final_date = active[["official_date_house_dt", "official_date_senate_dt"]].max(axis=1)
        days = (final_date - active["veto_date_dt"]).dt.days
        if "calendar_days" in active.columns:
            different = active[active["calendar_days"].notna() & (active["calendar_days"] != days)]
            flag(len(different), f"Calendar-day mismatch ({len(different)} rows)")

        # Bill prefixes identify likely originating chamber, but are only a heuristic.
        house_origin = active["bill_number"].fillna("").str.upper().str.startswith("H")
        senate_origin = active["bill_number"].fillna("").str.upper().str.startswith("S")
        out_order = (house_origin & (active["official_date_house_dt"] > active["official_date_senate_dt"])) | (
            senate_origin & (active["official_date_senate_dt"] > active["official_date_house_dt"])
        )
        flag(out_order.any(), "Inferred originating chamber acts after other chamber: " +
             ", ".join(active.loc[out_order, "override_id"]))

        for chamber in ("house", "senate"):
            voteview_yea = f"v8_linked_yea_count_{chamber}"
            voteview_nay = f"v8_linked_nay_count_{chamber}"
            if voteview_yea in active and voteview_nay in active:
                mismatch = (
                    active[voteview_yea].notna()
                    & ((active[voteview_yea] != active[f"official_yea_{chamber}"])
                       | (active[voteview_nay] != active[f"official_nay_{chamber}"]))
                )
                flag(mismatch.any(), f"Working counts differ from linked Voteview {chamber} totals: {int(mismatch.sum())} cases")

        combined_yeas = active["official_yea_house"] + active["official_yea_senate"]
        combined_nays = active["official_nay_house"] + active["official_nay_senate"]
        assert ((combined_yeas + combined_nays) > 0).all()
        print("Example pooled affirmative-share calculation (working values only):")
        sample = active[["override_id", "president"]].copy()
        sample["pooled_share"] = combined_yeas / (combined_yeas + combined_nays)
        print(sample.nlargest(6, "pooled_share").to_string(index=False))

    print(f"\nRows: {len(df)}; columns: {len(df.columns)}; candidate bicameral rows: {len(active)}")
    print("Statuses:")
    print(df["status"].value_counts(dropna=False).to_string())
    print(f"ERRORS: {len(errors)}; WARNINGS: {len(warnings)}")
    for item in errors:
        print("ERROR:", item)
    for item in warnings:
        print("WARNING:", item)
    print("NOTE: No primary source records were independently inspected by this validator.")
    print("NOTE: U.S. Senate historical override inventory must still be reconciled.")
    raise SystemExit(2 if errors else 0)


if __name__ == "__main__":
    main()
