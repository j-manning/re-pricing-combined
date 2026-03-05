# Research Notes: Opaque Platform Pricing

Platforms where listing fees are not publicly disclosed.
Sources cited for any estimates.

---

## REA Group (realestate.com.au) — Australia

**Status:** Pricing not publicly available. Negotiated per-agency.

**Estimates:**
- AUD $2,500–$5,000+ per listing in premium Sydney/Melbourne suburbs (est. 2024)
- Source: Australian Competition & Consumer Commission (ACCC) Digital Platform Services
  Inquiry, 2024. Submissions referenced REA Group's "Premiere" and "Premiere All" packages.
  See: https://www.accc.gov.au/by-industry/digital-services-and-technology/digital-platform-services-inquiry-2020-25

**Context:** REA Group holds ~90% of Australian online real estate advertising revenue.
The ACCC inquiry flagged concerns about price opacity and market power.

---

## Finn.no — Norway

**Status:** Pricing not publicly available as of early 2025. Value-based pricing introduced Jan 2025.

**Background:**
- Finn.no switched from flat-fee to value-based pricing for property listings in January 2025.
- New rates are not published; require agency account to view.
- Norway's Competition Authority (Konkurransetilsynet) opened an investigation into
  Finn.no pricing practices in H1 2025.
- Source: Eiendom Norge market report Q1 2025; Norwegian media coverage Jan 2025.

---

## Aruodas.lt — Lithuania

**Status:** Base listing fee not published. Boost/prominence fees partially disclosed.

**Known:**
- €0.99 per star per day for listing prominence boosts (5 stars max = €4.95/day)
- BCG Group platform (same parent as KV.ee)
- BCG H1 2025 investor report implies ~€82 average revenue per listing in Lithuania

**Source:** BCG investor relations H1 2025 report; Aruodas.lt website boost pricing page.

---

## Subscription-Only Platforms (branch-fee model)

These platforms charge agencies a branch/office subscription rather than per-listing fees.
Per-listing data is not meaningful for cross-platform comparison.

| Platform | Market | Model |
|----------|--------|-------|
| Rightmove | UK | Branch subscription (~£1,200+/mo) |
| Zoopla | UK | Branch subscription |
| Funda | Netherlands | Agency subscription |
| SeLoger / Logic-Immo | France | Agency subscription |
| ImmoScout24 | Germany | Agency subscription |
| Immowelt | Germany | Agency subscription |
| Idealista | Spain/Italy/Portugal | Agency subscription |
| Fotocasa | Spain | Agency subscription |

*Note: Some of these have per-listing top-up or exposure products in addition to base subscription.*

---

## Hemnet (Sweden)

Pricing data is collected in the `hemnet-tracker` repo (`data/pricing_history.csv`).
It is reformatted and included in `combined_pricing.csv` by the aggregator.

Hemnet uses a per-listing fee model with tiers based on property value (SEK) and
listing duration. See hemnet-tracker README for details.
