# APQC PCF ↔ GPS Institutional Architecture

Maps the APQC Process Classification Framework's 13 categories onto the GPS Institutional Architecture's 12-entity causal spine:

```
Purpose → Capability → Decision → Resource → Outcome → Learning → Evolution
```

PCF answers *what processes an institution runs*. GPS answers *whether the institution learns from running them*. Neither replaces the other — a process inventory doesn't tell you if the feedback loop closes, and a causal spine doesn't tell you what to actually go inventory. Used together: PCF populates the Institution instance, GPS assesses whether it's wired to learn.

## The mapping

| PCF Category | GPS Entity | Why |
|---|---|---|
| 1.0 Develop Vision & Strategy | **Purpose** | This is where an institution states the reason it exists — GPS's Purpose entity requires exactly this, stated specifically enough to falsify. |
| 13.0 Develop & Manage Business Capabilities | **Capability** | Direct correspondence — both frameworks use "capability" as an institutional ability that reliably creates value, independent of who currently holds it. |
| 7.0 Human Capital · 8.0 Information Technology · 9.0 Financial Resources · 10.0 Assets | **Resource** | GPS's Resource entity is "anything capability consumes to operate — money, time, data, trust, authority." These four PCF categories are exactly that consumed-by-capability inventory, split by resource type. |
| 2.0 Products/Services · 3.0 Market & Sell · 4.0 Deliver Physical · 5.0 Deliver Services · 6.0 Customer Service | **Decision + Outcome** | The PCF operating categories are where actors actually make resourced decisions and produce measured results — this is the spine's Decision→Outcome link in its most granular, day-to-day form. |
| 11.0 Manage Enterprise Risk & Compliance | **Knowledge / Evidence** | Risk and compliance processes exist to validate what's true before it informs a decision — this is GPS's Knowledge (validated information) and Evidence (what makes it trustworthy) layer, not a category of its own. |
| 12.0 Manage External Relationships | **Actor** | Partners, regulators, and vendors are actors participating in institutional activity from outside the org boundary — GPS's Actor entity doesn't restrict itself to internal roles. |

## Where the frameworks don't line up — and why that's the useful part

Two GPS entities have **no PCF category at all**: **Learning** and **Transformation**.

That's not a gap in this mapping — it's a gap in PCF itself, and it's the same failure mode the GPS foundation document calls out directly: *"A hospital collects mortality data for a decade without changing triage protocol... nobody built the loop that would have let the institution notice and correct itself."* PCF is a process taxonomy. It inventories what an institution does across all 13 categories in exhaustive detail — but it has no dedicated category for *the institution changing its own capability because of what it measured*. You can run every PCF process at full maturity and still never close the loop, because PCF doesn't require you to.

Practically, this means: an organization can PCF-benchmark itself into the 90th percentile on every operating category and still sit at GPS maturity level 2 ("Structured — capabilities and decisions are named and owned, but outcomes aren't systematically fed back"). PCF maturity and GPS maturity are measuring different things. High PCF benchmark scores are not evidence of a closed learning loop — that has to be assessed separately, and this is precisely what a GPS assessment adds on top of a PCF-based process inventory.

## Practical use

When running a PCF-based process assessment and a GPS institutional assessment together:

1. Use PCF's L1–L5 taxonomy (see `cat-01-strategy.md` through `cat-09-13-finance-risk-capabilities.md`) to populate the GPS Capability and Resource entities with real institutional detail — PCF is far more granular here than GPS's own schema.
2. Use PCF's `integration-matrix.md` (46 flows) as raw material for GPS's Decision→Outcome edges — most PCF integration flows are literally a Decision-to-Outcome or Outcome-to-Decision handoff at the process level.
3. Don't expect PCF maturity scores to substitute for a GPS Learning/Transformation assessment. Score them separately. An institution can be PCF-mature and GPS-immature at the same time — that combination is in fact the modal case, not an edge case.
