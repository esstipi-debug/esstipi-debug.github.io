---
type: page
order: 45
slug: operational-record-synthesis
title: Operational Record Synthesis
kicker: Open Technical Synthesis
headline: Why corrupted operational records break multi-step AI coordination.
description: Self-contained five-page synthesis across 251,734 BPI-2019 POs, 95,824 Olist orders, and 5,141,142 ChileCompra rows, with code and failure modes.
subject: Question on the operational record synthesis
cta: Request raw audit reproduction scripts
published: 2026-11-29
updated: 2026-11-29
---
<!-- contact -->

I test one narrow hypothesis before trusting any operational AI agent: before touching model prompts or orchestration graphs, dirty real-world transaction tables silently break financial totals, conflict attribution, and multi-step coordination, while off-the-shelf diagnostic complexity only justifies itself when a deterministic SQL or Python baseline cannot clear the failure mode.

This synthesis is self-contained. No closed manuscript is required to audit any claim, ratio, or guardrail described here. All software cited operates strictly pre-revenue (`0` clients in production, `0` enterprise ERP instances modified, all checks runnable offline on static CSV or SQLite extracts). Implemented code (`IMPL`) is explicitly separated from unimplemented specifications (`MS-SPEC` with `0` lines of code).

## 1. Three Unfiltered Public Corpus Measurements

Instead of extrapolating from toy CSVs or cherry-picked workflow demos, I audited three unfiltered public operational corpora end to end with deterministic Python and DuckDB scripts.

### A. 4TU BPI Challenge 2019: Cumulative Snapshots vs. Recurring Service Schedules (`251,734` PO items, `1,595,923` events)

Summing `Cumulative net worth` across `Record Goods Receipt` events on this European procure-to-pay event log inflates nominal goods-receipt value **`7.4163x`** (`7,392,672,417` euro vs `996,818,747` euro at PO creation, triggering `11,945` naive over-receipt flags). Wait: full-corpus decomposition reveals a critical confounding trap that invalidates simplistic sample analyses.

| Stratum (`251,734` PO items total) | Cases | Share | GR Events | Service Entry Sheets | PO Value at Create (euro) | Naive GR Sum (euro) | Inflation | Naive Flags |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `service_recurring_12plus` | 1,043 | 0.41% | 22,250 | 4,791 | 109,322,300 | 6,114,352,237 | 55.9296x | 970 |
| `service_multi_2_11` | 2,757 | 1.10% | 8,493 | 720 | 8,009,153 | 278,854,284 | 34.8164x | 1,356 |
| `service_single_gr` | 1,803 | 0.72% | 1,803 | 93 | 3,779,157 | 13,324,902 | 3.5258x | 525 |
| `service_zero_gr` | 235 | 0.09% | 0 | 0 | 42,629,581 | 0 | 0.00x | 0 |
| `physical_multi_gr_repeated_snapshot` | 8,860 | 3.52% | 28,355 | 0 | 69,249,545 | 311,913,988 | 4.5042x | 7,501 |
| `physical_multi_gr_varying` | 18 | 0.01% | 113 | 0 | 315,281 | 2,353,488 | 7.4647x | 18 |
| `physical_single_gr` | 219,998 | 87.39% | 253,083 | 0 | 632,590,443 | 671,873,518 | 1.0621x | 1,575 |
| `physical_zero_gr` | 17,020 | 6.76% | 0 | 0 | 130,923,287 | 0 | 0.00x | 0 |
| **Unfiltered Total** | **251,734** | **100.00%** | **314,097** | **5,604** | **996,818,747** | **7,392,672,417** | **7.4163x** | **11,945** |

Two empirical consequences follow directly from scanning all `251,734` cases:

1. **`86.66%` of total naive inflation (`6,406,531,423` vs `163,740,191` euro, or `39.1262x`) concentrates inside `5,838` `Service` PO items (`2.32%` of cases)** paired with `Record Service Entry Sheet`, including `1,043` recurring `12+` service call-offs where framework lines start near zero or nominal commitments and accumulate legitimately across service periods. Physical multi-GR items (`8,878` cases) still inflate **`4.5176x`** (`314,267,476` vs `69,564,826` euro), with **`99.80%`** (`8,860` of `8,878`) carrying identical repeated snapshots.
2. **Sample enrichment bias disclosure:** My small 200-case deterministic regression fixture (`bpi2019_sample.csv`) contains `75.0%` multi-GR cases (`36.44x` inflation), making it **`13.87x`** enriched relative to GR-bearing cases (`12,678` of `234,479`, or `5.41%`) and **`14.89x`** relative to all cases (`5.04%`). Any agent benchmark or operational estimate must cite the unfiltered `251,734`-case baseline rather than extrapolating from the unit-test sample.

### B. Olist Marketplace `which-record-lies` Pre-Registered Audit (`95,824` orders, `2,708` claims)

I ran a pre-registered timeline triage (`PRE-N0-01`, `110` deterministic tests) across `95,824` delivered Olist orders with written reviews (`2,708` containing "not received" text):

- **`1,542` claims (`56.94%`)** representing `BRL 273,480.76` of `BRL 538,266.79` (`50.81%`) were written on or before the recorded delivery day: late-delivery timing mismatches, not missing-parcel disputes after delivery.
- **`1,166` post-delivery conflicts** remain (`73` concentrated at `8` of `413` assessed sellers exceeding a `99%` Poisson threshold; `1,093` spread at baseline rates).
- **Costly negative empirical signal (`PRE-N0-01 FAIL`):** While blind hypothesis `H-N1` (late-sample accuracy) passed (`96` of `100`, lower `95%` Wilson bound `0.9016 >= 0.80`), **`H-N2` (conflict sample) failed (`42` of `100`, lower `95%` Wilson bound `0.3280 < 0.40`)** because `48` of `100` post-delivery reviews described partial, wrong, or damaged deliveries rather than missing parcels. Blind Annex B predictions (`gestalt_b.py`) also scored **`0` of `4`** against owner baselines. Note on provenance: `labels.csv` was generated and cross-audited on `30` orders (`29` of `30`, `96.7%`, Cohen kappa `0.931`) by isolated blind models; `prereg.py` preserves frozen thresholds untouched while documenting Amendment `1` and exposing a deterministic `30`-order `owner_audit_draw` pending human-owner review.

### C. ChileCompra 2025 Full Procurement Header & OCDS Scan (`5,141,142` item rows, `37` OCDS files)

Auditing all `12` monthly 2025 CSV archives (`5,141,142` item rows representing `1,856,017` unique purchase orders) plus `37` OCDS JSON snapshots surfaced schema and aggregation failures rarely tested in clean agent sandboxes:

- **`605,852` multi-line POs (`32.64%`) repeat the order header total (`MontoTotalOC`) on every item row.** Summing `MontoTotalOC` ungrouped inflates Peso POs **`2.2368x`** (`38,337,653,557,609` vs `17,139,160,487,888` deduplicated across `1,835,195` POs) and USD POs **`2.5689x`** (`1,182,734,338` vs `460,401,890` across `8,805` POs), alongside CLF (`1.0588x`, `11,288` POs), euro-denominated (`1.1641x`, `52` POs), and UTM (`1.0015x`, `677` POs) distortion.
- **`257` mixed-currency item rows** across `170` distinct purchase orders, **`1,390` POs with header-vs-line net drift**, `758,584` missing supplier districts, and `744,240` missing category tags (`0` malformed column counts or inverted timestamps across `5,141,142` rows).
- **OCDS physical blind spot (`37` files):** `32` valid OCDS records contain `tender` (`32`), `awards` (`30`), and `contracts` (`2`), while **`0` carry `implementation`, physical goods receipts, or electronic dispatch headers**, and `5` files returned API error payloads (`status`/`detail`). Open contracting schemas stop at contract award and leave physical receiving visibility untouched.

## 2. Why Multi-Step Agents Fail Without Upstream Deterministic Gates

In multi-step procurement and logistics troubleshooting, language models fail systematically across four compounding seams even when each single tool call looks plausible:

1. **Multi-currency and unit mixing:** Aggregating across mixed-currency POs without per-currency partitioning silently produces meaningless sums (`0` valid cross-currency totals without FX timestamps).
2. **Repeated header/snapshot summation:** Models read a `Cumulative` or `MontoTotal` numeric column literally and double-count `2.24x` to `55.93x` when ungrouped by PO or item-category semantics (`Service` vs physical goods).
3. **Zero and negative baseline imputation (`fail-open` math):** Replacing null demand rates via permissive `NULLIF(..., 0)` defaults or passing negative demand baselines divides by zero or reports fictitious negative working-capital destruction instead of refusing computation (`NOT_EVALUABLE`).
4. **Prompt injection and split-agent context loss:** Untrusted item descriptions or free-text supplier remarks carry smuggled instructions; meanwhile, passing unverified intermediate numbers from an ingestion agent (`Agent A`) to a calculation agent (`Agent B`) and a reporting agent (`Agent C`) compounds `pass^k` failure (`p^k`) whenever silent schema errors pass downstream unchecked.

## 3. Open-Core Architecture & Honest Scope Separation (`IMPL` vs. `SPEC`)

Every mechanism described above is separated strictly between verified deterministic software (`IMPL`), isolated test fixtures, and unimplemented specifications (`SPEC`):

- **Inbound dock FSM & SQLite synthetic assertion kit (`IMPL`, MIT licence):** Enforces a `3`-axis receiving automaton (`12` of `64` reachable safe states), physical hold separation before accounting release, `900`-second signed `HMAC-SHA256` draft staging with rollback, and ANSI SQL assertions (`examples/sqlite_synthetic/audit_assertions_sap.sql`) verified solely against an in-memory synthetic SQLite database (`33` metamorphic tests including explicit zero/negative demand baseline fail-closed guards; never executed on any live enterprise database). Total suite passes `1,197` main tests locally on Python `3.13` (`2` skipped after adding the Assertion `3` guard; `1,198` passed and `1` skipped in public CI on Python `3.12`), `35` finite-state property tests, `25` hash-chained event-envelope tests, and `6` provenance invariant tests over `50,000` deterministic adversarial transitions.
- **Zero-dependency forensic intake and ablation kit ([`fieldproof`](https://github.com/esstipi-debug/fieldproof), `v0.2.0`, `IMPL`, MIT licence, `17` passing tests):** Pure Python stdlib CLI providing atomic SHA-256 `intake` / `verify-pack` (`|raw| = |clean| + |quarantine|` and exact per-currency conservation), `preflight` column-semantics detection, pre-commitment `seal` / `verify-seal`, blind `canary` fatigue injection, `audit-trace` prose-vs-tool-effect verification, and statistical `ablate` gating (`min-delta`) before shipping agent complexity.
- **Deterministic replenishment engine (`IMPL`, private repository):** `11,388` passing unit tests staging draft purchase orders side by side with operator overrides (`0` production deployments).
- **Unimplemented autonomous specs (`MS-SPEC`, `0` lines of code):** Floor mobile/Andon autonomy protocols remain written design notes with zero production deployment or client runtime.
- **Operational track record boundary:** Thirteen years leading physical distribution, planning, and WMS cutovers in Chile, Argentina, and Australia (including a `50,000`-SKU cutover in Melbourne and a `USD 30M` cross-border P&L), paired with `0` paying software customers (`PRE-REVENUE`), `0` prior enterprise software administration claims, and one 2024 unpaid ERP/WMS floor discovery engagement that ended before measured outcomes.

## 4. Falsifiable Research Benchmark & Near-Term Falsification Plan

The open-source benchmark extends these three audited corpora into a `60`-task multi-step dirty-record evaluation across `>= 2` frontier language models under a strict `pass^5` metric (all `5` independent trials per task must preserve per-currency numerical invariants, correct PO deduplication, service-vs-physical isolation, missing/null fail-closed behavior, and control-field rejection):

1. **Ablation thesis:** Compare single-agent zero-gate prompting, deterministic upstream Python/SQL gating (`fieldproof` + DuckDB), and `3`-agent handoff (`ingestion -> math -> prose`) on cost (`< USD 100` pre-built Batch API matrix estimated at `USD 4.69` for `2,400` total requests across two models) and silent error amplification (`trial error amplification ratio`), with an explicit kill switch (`> 95%` baseline `pass^5` without deterministic gating falsifies the defect-fragility hypothesis).
2. **Trace integrity (`audit-trace`):** Require `100%` structural reconciliation between claimed numbers in final narrative output and actual tool execution transcripts, catching upward deception and suppressed errors deterministically.
3. **14-day public-only fallback:** Any external mid-market CSV cross-validation is strictly bounded to read-only historical extracts (`1`-page SHA-256 cued-recall LOIs, zero shop-floor video); if fewer than `2` external partners sign within `14` days, publication and open-source benchmark delivery proceed strictly on audited public procurement and marketplace datasets.

## 5. Sources & Reproducibility

All deterministic audit counts, scripts, and test suites can be inspected and reproduced on commodity hardware without API credentials or closed enterprise access (`code` on [GitHub](https://github.com/esstipi-debug)):

- Public timeline triage code and pre-registration log (`110` tests): [which-record-lies](https://github.com/esstipi-debug/esstipi-debug/tree/main/demos/which-record-lies) on the Olist Brazilian E-Commerce Dataset (Kaggle, `CC BY-NC-SA 4.0`).
- Zero-dependency forensic intake and ablation CLI (`17` tests): [`fieldproof`](https://github.com/esstipi-debug/fieldproof) (`MIT` licence).
- Open `4TU BPI Challenge 2019` dataset (`4TU.ResearchData`) and `ChileCompra 2025` open procurement archives + OCDS API snapshots (audited across all `12` 2025 monthly releases and `37` OCDS samples).
