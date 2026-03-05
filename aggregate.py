"""
Aggregator for all re-pricing-* repos.

Reads each repo's data/pricing.csv, reformats Hemnet pricing history if present,
concatenates everything into data/combined_pricing.csv.

Deduplication key: (scrape_date, platform, tier_name, prop_value_min, location_note)
"""

import os
import sys
from pathlib import Path

import pandas as pd

FIELDNAMES = [
    "scrape_date", "platform", "market", "currency", "tier_name",
    "fee_amount", "fee_period", "prop_value_min", "prop_value_max",
    "location_note", "hybrid_note",
]

DEDUP_KEY = ["scrape_date", "platform", "tier_name", "prop_value_min", "location_note"]

REPOS_DIR = Path("repos")
OUTPUT_CSV = Path("data/combined_pricing.csv")

# Individual scraper repos — relative path within REPOS_DIR
INDIVIDUAL_REPOS = [
    ("trade-me",         "re-pricing-trade-me/data/pricing.csv"),
    ("sreality",         "re-pricing-sreality/data/pricing.csv"),
    ("nehnutelnosti",    "re-pricing-nehnutelnosti/data/pricing.csv"),
    ("kv-ee",            "re-pricing-kv-ee/data/pricing.csv"),
    ("domain-au",        "re-pricing-domain-au/data/pricing.csv"),
    ("ingatlan",         "re-pricing-ingatlan/data/pricing.csv"),
]

HEMNET_CSV = REPOS_DIR / "hemnet-tracker" / "data" / "pricing_history.csv"


def reformat_hemnet(df: pd.DataFrame) -> pd.DataFrame:
    """
    Reformat Hemnet pricing_history.csv into the shared schema.

    Hemnet pricing_history.csv columns (from hemnet-tracker):
      date, tier_name, price_sek, ... (exact columns may vary)

    This function maps whatever columns exist to the shared schema.
    Adjust column mapping below if Hemnet CSV schema changes.
    """
    out = pd.DataFrame(columns=FIELDNAMES)

    # Try to map Hemnet columns to shared schema
    col_map = {}
    cols = set(df.columns.str.lower())

    # Date column
    for c in ["date", "scrape_date", "scraped_at", "run_date"]:
        if c in cols:
            col_map["scrape_date"] = c
            break

    # Price column
    for c in ["price_sek", "fee_sek", "fee_amount", "price"]:
        if c in cols:
            col_map["fee_amount"] = c
            break

    # Tier name
    for c in ["tier_name", "tier", "package", "name"]:
        if c in cols:
            col_map["tier_name"] = c
            break

    if not col_map.get("scrape_date") or not col_map.get("fee_amount"):
        print(
            f"WARNING: Could not map Hemnet CSV columns {list(df.columns)} to shared schema. "
            "Skipping Hemnet data."
        )
        return out

    out["scrape_date"] = df[col_map["scrape_date"]].astype(str)
    out["fee_amount"] = pd.to_numeric(df[col_map["fee_amount"]], errors="coerce")
    if col_map.get("tier_name"):
        out["tier_name"] = df[col_map["tier_name"]].astype(str)
    else:
        out["tier_name"] = "unknown"

    out["platform"] = "hemnet"
    out["market"] = "SE"
    out["currency"] = "SEK"
    out["fee_period"] = "per_listing"
    out["prop_value_min"] = ""
    out["prop_value_max"] = ""
    out["location_note"] = "Stockholm"
    out["hybrid_note"] = "Reformatted from hemnet-tracker/data/pricing_history.csv"

    return out[FIELDNAMES]


def load_csv(path: Path, label: str) -> pd.DataFrame | None:
    if not path.exists():
        print(f"  SKIP {label}: {path} not found")
        return None
    df = pd.read_csv(path, dtype=str)
    if df.empty or (len(df) == 1 and df.iloc[0].isna().all()):
        print(f"  SKIP {label}: empty")
        return None
    print(f"  Loaded {len(df)} rows from {label}")
    return df


def main():
    frames = []

    # Individual repos
    for label, rel_path in INDIVIDUAL_REPOS:
        path = REPOS_DIR / rel_path
        df = load_csv(path, label)
        if df is not None:
            # Ensure all expected columns present
            for col in FIELDNAMES:
                if col not in df.columns:
                    df[col] = ""
            frames.append(df[FIELDNAMES])

    # Hemnet
    if HEMNET_CSV.exists():
        df_h = pd.read_csv(HEMNET_CSV, dtype=str)
        df_h = reformat_hemnet(df_h)
        if not df_h.empty:
            frames.append(df_h)
            print(f"  Loaded {len(df_h)} rows from hemnet")
    else:
        print(f"  SKIP hemnet: {HEMNET_CSV} not found")

    if not frames:
        print("No data loaded — nothing to write.")
        sys.exit(0)

    combined = pd.concat(frames, ignore_index=True)
    print(f"\nTotal rows before dedup: {len(combined)}")

    # Deduplicate
    combined = combined.drop_duplicates(subset=DEDUP_KEY, keep="last")
    print(f"Total rows after dedup:  {len(combined)}")

    # Sort for readability
    combined = combined.sort_values(
        ["scrape_date", "platform", "tier_name"],
        na_position="last",
    )

    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    combined.to_csv(OUTPUT_CSV, index=False)
    print(f"\nWrote {len(combined)} rows to {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
