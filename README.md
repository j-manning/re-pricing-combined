# re-pricing-combined

Aggregates pricing data from all `re-pricing-*` scrapers into a single CSV.

Runs every Monday at 09:00 UTC — after individual scrapers (07:00–08:15 UTC).

## Included Sources

| Platform | Market | Repo |
|----------|--------|------|
| Trade Me Property | NZ | re-pricing-trade-me |
| Sreality.cz | CZ | re-pricing-sreality |
| Nehnutelnosti.sk | SK | re-pricing-nehnutelnosti |
| KV.ee | EE | re-pricing-kv-ee |
| Domain.com.au | AU | re-pricing-domain-au |
| Ingatlan.com | HU | re-pricing-ingatlan |
| Hemnet | SE | hemnet-tracker (reformatted) |

## Output

`data/combined_pricing.csv` — all platforms, deduplicated on
`(scrape_date, platform, tier_name, prop_value_min, location_note)`.

## Schema

```
scrape_date, platform, market, currency, tier_name, fee_amount, fee_period,
prop_value_min, prop_value_max, location_note, hybrid_note
```

- `fee_period`: `per_listing` | `per_day` | `per_month`
- `prop_value_min/max`: property value threshold (blank = all prices)
- `location_note`: region/location qualifier (blank if national)
- `hybrid_note`: caveats (agency subscriptions, unverified data, etc.)

## Research Notes

See [`data/notes.md`](data/notes.md) for platforms with opaque pricing:
REA Group, Finn.no, Aruodas.lt, and subscription-only platforms.

## Running Locally

Requires individual repo checkouts in `repos/`:

```
repos/
  re-pricing-trade-me/
  re-pricing-sreality/
  re-pricing-nehnutelnosti/
  re-pricing-kv-ee/
  re-pricing-domain-au/
  re-pricing-ingatlan/
  hemnet-tracker/
```

```bash
pip install -r requirements.txt
python aggregate.py
```
