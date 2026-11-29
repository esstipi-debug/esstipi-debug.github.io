"""Checks on the commercial pages: the home page, the five landing pages and the other pages.

The fixture builds into a temporary folder, not the repository.
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import build  # noqa: E402
import shelf  # noqa: E402

COMMERCIAL_KINDS =("home", "landing", "page")
LANDING_SECTIONS = ("What I check first", "Where I have stood", "What I don't claim", "How we would start")
DOORS_PER_GROUP = {"situation": 3, "floor": 3, "buyer": 2}
# Situation pages carry one more section: the first question of each of the three people who will read it.
ROLE_SECTION = "What each of you will ask first"
ROLES_ASKING = ("Finance", "Operations", "The chief executive")
# The engagements page says who to hire for what: a large firm, an auditor, an integrator, or one operator.
WHO_TO_HIRE = ("Who", "Hire them when", "What they leave")
# The site speaks as one person ("I"), not as a firm ("we"): the owner's decision of 2026-11-12.
COMPANY_VOICE = re.compile(
    r"\b(?:our (?:team|firm|company|clients|consultants|experts|people|services)"
    r"|we (?:are|help|deliver|offer|provide|work with|believe|speciali[sz]e))\b",
    re.I,
)
PRICE_WORDS = re.compile(r"\bper (?:hour|day|month)\b|\bfrom USD\b", re.I)
FOREIGN_MONEY = re.compile(r"[$€£]|\b(?:AUD|CAD|GBP|EUR|CLP|UF)\b")
# No ERP is named as one this work runs on until that has happened on a live system (the owner's choice of
# 2026-11-20): the audit says "exports", whatever the system that produced them.
BANNED = re.compile(
    r"\b(?:SAP|Oracle|NetSuite|Business Central|Dynamics 365|Xero|QuickBooks"
    r"|revolutionary|unprecedented|cutting[- ]edge|state[- ]of[- ]the[- ]art|game[- ]changer"
    r"|unicorns?|paradigm|world[- ]class|best[- ]in[- ]class|seamless(?:ly)?|unparalleled|guarantee[sd]?)\b",
    re.I,
)
SPANISH = re.compile(r"[¿¡ñÑ]|\b(?:que|para|los|las|del|una|por|con|también|más)\b", re.I)
# Stored as the sha256 of the lower-case name, as in linkedin_gate.py, so the rule does not write the name.
EMPLOYER_SHA256 = "317d710efc13fed0f8c4fc2b9a35d0106a560a632af7bdf38ec5a2747b8b4c7e"
WORD = re.compile(r"[^\W\d_]+")
NUMBER = re.compile(r"\d(?:[\d,.:]*\d)?(?:%|M\b)?")
FORM_NAMES = re.compile(r"\b(?:B-1|W-8BEN(?:-E)?|10-K|HMAC-SHA256)\b")  # names with a digit in them, not figures
JSONLD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
CONTACT_BUTTON = re.compile(r'<a class="btn btn-contact" href="([^"]+)"')

# Every figure a commercial page may print, and where it comes from. A new number fails the test
# until it is added here with its source. HECHOS = cv dossier/HECHOS.md; plan = the approved site plan.
FIGURES = {
    "0": "postings that build or answer for the incentive risk: none of the ten (scope plate, counted by "
         "risks.py from src/risks.json)",
    "2": "postings that build or answer for the record risk, and for the write risk: two of the ten (scope plate, "
         "src/risks.json)",
    "4": "postings that build or answer for the floor risk, and for the cash risk: four of the ten (scope plate, "
         "src/risks.json)",
    "7": "postings that build or answer for the ownership risk: seven of the ten (scope plate, src/risks.json)",
    "10": "the ten job postings coded in the scope plate, all of which take on the system risk (src/risks.json; "
          "coding table in C:/tolkien/docs/designs/laminas-c-level/codificacion.csv)",
    "02:30": "the night shift, a time of day used as a scene, not a measurement",
    "12": "best fit: a system change in the last or next 12 months (plan C); 12 months of the returning-client "
          "rate (owner decision 2026-11-13, content plan §3 A)",
    "14": "14 November 2026, date of the receiving-kit count (HECHOS, mellon)",
    "15": "15 planners (HECHOS, Trayectoria 2016-2017); 15 to 20 hours a week (plan B5); 15 November 2026, "
          "end of the job-posting sample of the scope plate "
          "(src/risks.json; coding table in C:/tolkien/docs/designs/laminas-c-level/codificacion.csv)",
    "27": "27 November 2026, date of the public CI count of the receiving kit (HECHOS, mellon)",
    "28": "28 November 2026, date of the clean-install count of the engine (HECHOS, kern)",
    "20": "team of 20 (HECHOS, AGCO row); 15 to 20 hours a week; 20 October 2026 (HECHOS, fdekit)",
    "20%": "order processing time down about 20%, by his estimate (HECHOS, AGCO row; book l.6921); returning "
           "clients pay 20% less (owner decision 2026-11-13, content plan §3 A)",
    "23": "23 operators trained on RF (HECHOS, AGCO row)",
    "30": "30-60-90-day plan; measures that hold 30 days after go-live (plan B5)",
    "30%": "30% at the start and 30% after 30 days (plan B5)",
    "31": "31 integration tests on an embedded PostgreSQL in the weightlifting app (HECHOS, Holy Oly)",
    "40%": "40% at go-live (plan B5)",
    "50%": "50% at the start and 50% on delivery (plan B5); fewer than 50% of tau-bench tasks solved "
           "(Yao et al. 2024, abstract)",
    "57%": "Olist triage, published page not-received-but-delivered",
    "60": "30-60-90-day plan; 60-minute sessions (plan B5)",
    "65%": "DeHoratius and Raman 2008, published page why-inventory-records-do-not-match-the-shelf",
    "90": "the 90-day check, included after every audit and go-live (owner decision 2026-11-13, content plan "
          "§3 B); visa stays of up to 90 days; 30-60-90-day plan",
    "95%": "MIT NANDA 2025, The GenAI Divide (book appendix EV-MIT-01, industry report); at least 95% glue "
           "code (Sculley et al. 2015, NeurIPS, verified in the paper 2026-11-13)",
    "100": "about 100 people (HECHOS, Trayectoria 2018-2020)",
    "200": "more than 200 stores (HECHOS, Trayectoria 2016-2017)",
    "250": "advisory fee in USD per hour (plan C, option A)",
    "370,000": "DeHoratius and Raman 2008, published page why-inventory-records-do-not-match-the-shelf",
    "600": "Australian Visitor visa, subclass 600 (Home Affairs)",
    "1,197": "receiving-kit passing tests, CLM_TESTS_MELLON_ACTUAL: local Python 3.13 at 2c63d29 (docs sync over 58d9651) on 29 November 2026 "
             "(HECHOS, mellon)",
    "1,198": "receiving-kit passing tests in public GitHub Actions CI #46255117496 at 58d9651 on Python 3.12 (HECHOS, mellon)",
    "1,187": "field-kit passing tests (HECHOS, fdekit)",
    "1,200": "on-site day fee in USD (plan C, option A)",
    "1,332": "about 1,332 unit test cases in the weightlifting app (HECHOS, Holy Oly)",
    "2013": "start of the first planning role, June 2013 (HECHOS, Trayectoria)",
    "2016": "end of the analyst role, February 2016, and start of the retail planning role, March 2016 "
            "(HECHOS, Trayectoria)",
    "2017": "end of the retail planning role, December 2017 (HECHOS, Trayectoria)",
    "2020": "end of the three-site role, April 2020, and start of the e-commerce role, May 2020 "
            "(HECHOS, Trayectoria)",
    "2022": "start of the Melbourne role, August 2022, and end of the e-commerce role, July 2022 "
            "(HECHOS, Trayectoria)",
    "2024": "end of the Melbourne role (HECHOS, AGCO row); year of tau-bench (Yao et al., arXiv 2406.12045)",
    "2015": "year of Sculley et al., Hidden Technical Debt in Machine Learning Systems (NeurIPS)",
    "2018": "year of the ERP launch (Revlon, Inc., Form 10-K for 2018, verified 2026-11-13); start of the "
            "three-site logistics role, January 2018 (HECHOS, Trayectoria)",
    "2025": "year of the MIT NANDA report",
    "2026": "year of the test counts (HECHOS, Sistemas construidos); year of the job-posting sample of the "
            "scope plate (src/risks.json)",
    "6,000": "fractional lead fee in USD per month (plan C, option A)",
    "8,500": "field audit fee in USD (plan C, option A)",
    "11,388": "engine passing tests, CLM_TESTS_KERN_ACTUAL: at commit dca4e31 (HEAD 4c79195 docs only), clean install on "
              "29 November 2026 (HECHOS, kern)",
    "15,000": "cutover leadership fee in USD (plan C, option A)",
    "50,000": "50,000-SKU distribution centre (HECHOS, AGCO row)",
    "2M": "about USD 2M a year of savings identified (HECHOS, Trayectoria 2013-2014)",
    "64": "about USD 64 million of net sales not shipped after an ERP launch (Revlon 10-K for 2018)",
    "64M": "the same USD 64 million, on the home page (Revlon 10-K for 2018)",
    "53.6": "USD 53.6 million of incremental charges in 2018 (Revlon 10-K for 2018)",
    "5%": "at most 5% model code in a mature ML system (Sculley et al. 2015, NeurIPS)",
    "73": "claims at flagged sellers (Which Record Lies?, README results table, Olist)",
    "1,093": "claims with no clear cause (Which Record Lies?, README results table, Olist)",
    "1,542": "late orders: claims written on or before the delivery day (Which Record Lies?, Olist)",
    "1,166": "claims written after the recorded delivery day, 73 plus 1,093 (Which Record Lies?, Olist; "
             "published page not-received-but-delivered)",
    "95,824": "delivered orders with a review, the base of the 2,708 claims (Olist; published page "
              "not-received-but-delivered)",
    "2,708": "\"not received\" claims on delivered orders (Which Record Lies?, Olist)",
    "5M": "about USD 5M of inventory freed (HECHOS, Trayectoria 2020-2022)",
    "300%": "300% annual growth on the USD 30M cross-border P&L (HECHOS, Trayectoria 2020-2022)",
    "10M": "best-fit revenue floor (plan C)",
    "15M": "USD 15M budget (HECHOS, Trayectoria 2018-2020)",
    "30M": "USD 30M P&L (HECHOS, Trayectoria 2020-2022)",
    "100M": "USD 100M inventory position (HECHOS, Trayectoria 2014-2016); best-fit revenue ceiling (plan C)",
}

SYNTHESIS_FIGURES = {
    # Subcomponent test counts & tool metadata (mellon, fieldproof, which-record-lies, pilot_harness)
    "0.2.0": "fieldproof v0.2.0 release tag (fieldproof/README.md, pyproject.toml)",
    "1": "Amendment 1 pre-reg log, 1 skipped prior CI, or 1st rank/order ordinal (prereg.py / mellon)",
    "3": "3-axis dock FSM / Assertion 3 baseline guard / 3 corpora (mellon / operational-record-synthesis)",
    "3.12": "Python 3.12 runtime in public GitHub Actions CI for mellon (#46255117496)",
    "3.13": "Python 3.13 runtime used to verify mellon and which-record-lies",
    "5": "5-page open synthesis, 5 ChileCompra OCDS API error payloads, or 5-trial pass^5 horizon",
    "6": "6 gemba provenance invariant regression tests in mellon (test_gemba_invariants.py)",
    "8": "8 flagged sellers exceeding 99% Poisson bound in Olist (which-record-lies)",
    "11": "11 monthly split/field notes count context",
    "17": "17 passing tests in fieldproof v0.2.0 stdlib toolkit (fieldproof/tests)",
    "18": "18 physical multi-GR varying cases in BPI-2019 (pilot_harness/outputs/full_corpus_audit.json)",
    "25": "25 event-envelope verification tests in mellon (contracts/event-envelope)",
    "29": "29 November 2026 clean-install/sync date for kern and mellon (HECHOS); 29 of 30 blind model cross-audit agreements in Olist labels.csv (which-record-lies)",
    "32": "32 valid OCDS JSON envelopes in ChileCompra sample (pilot_harness/outputs/full_corpus_audit.json)",
    "33": "33 SQLite metamorphic tests on Assertion scripts in mellon (tests/test_sql_guardrails_metamorphic.py)",
    "35": "35 property/state-machine tests in mellon probes/ directory",
    "37": "37 ChileCompra OCDS JSON files scanned (pilot_harness/outputs/full_corpus_audit.json)",
    "41": "41/100 alternative conflict count after replacing 30 auditor labels in which-record-lies",
    "42": "42 missing-parcel labels in conflict sample in Olist (which-record-lies PRE-N0-01)",
    "48": "48 partial/wrong/damaged deliveries in Olist conflict sample (which-record-lies PRE-N0-01)",
    "52": "52 EUR-denominated POs in ChileCompra 2025 (pilot_harness/outputs/full_corpus_audit.json)",
    "110": "110 deterministic tests in which-record-lies (68 triage + 39 pre-reg + 3 mutant tests)",
    "170": "170 ChileCompra POs with mixed-currency item rows (pilot_harness/outputs/full_corpus_audit.json)",
    "256": "SHA-256 cryptographic digest identifier",
    "413": "413 assessed sellers with >=50 orders in Olist (which-record-lies)",
    "900": "900-second HMAC-SHA256 draft approval TTL in mellon guardrails",
    "2019": "4TU BPI Challenge 2019 procurement event log year",
    # Pilot batch estimate & kill-switch thresholds (pilot_harness/outputs/cost_estimate.json)
    "0.00": "Zero multiplier / zero GR baseline (full_corpus_audit.json)",
    "4.0": "CC BY-NC-SA 4.0 licence version identifier",
    "4.69": "USD 4.6949 estimated total Batch API cost for 2,400 requests across 2 models (cost_estimate.json)",
    "2,400": "2,400 Batch API requests across 60 tasks x 5 trials x 2 arms x 2 models (cost_estimate.json)",
    "100%": "100% audit-trace reconciliation threshold or full share",
    "99%": "99% Poisson tail threshold in Olist seller triage (which-record-lies)",
    # Unfiltered 4TU BPI Challenge 2019 (pilot_harness/outputs/full_corpus_audit.json: 251,734 cases / 1,595,923 events)
    "0.01%": "BPI-2019 physical_multi_gr_varying case share (18 / 251,734)",
    "0.09%": "BPI-2019 service_zero_gr case share (235 / 251,734)",
    "0.41%": "BPI-2019 service_recurring_12plus case share (1,043 / 251,734)",
    "0.72%": "BPI-2019 service_single_gr case share (1,803 / 251,734)",
    "1.10%": "BPI-2019 service_multi_2_11 case share (2,757 / 251,734)",
    "2.32%": "BPI-2019 Service PO items share (5,838 / 251,734)",
    "3.52%": "BPI-2019 physical_multi_gr_repeated_snapshot case share (8,860 / 251,734)",
    "5.04%": "BPI-2019 multi-GR share across all 251,734 cases (12,678 / 251,734)",
    "5.41%": "BPI-2019 multi-GR share across 234,479 GR-bearing cases",
    "6.76%": "BPI-2019 physical_zero_gr case share (17,020 / 251,734)",
    "75.0%": "Multi-GR share in mellon examples/bpi2019_sample.csv (150 / 200)",
    "86.66%": "Share of total BPI-2019 naive GR inflation attributable to Service items (full_corpus_audit.json)",
    "87.39%": "BPI-2019 physical_single_gr case share (219,998 / 251,734)",
    "99.80%": "Physical multi-GR cases carrying identical repeated snapshots (8,860 / 8,878)",
    "100.00%": "BPI-2019 unfiltered total share (251,734 / 251,734)",
    "1.0621": "BPI-2019 physical_single_gr GR/PO ratio",
    "3.5258": "BPI-2019 service_single_gr GR/PO ratio",
    "4.5042": "BPI-2019 physical_multi_gr_repeated_snapshot GR/PO ratio",
    "4.5176": "BPI-2019 combined physical multi-GR inflation ratio",
    "7.4163": "BPI-2019 unfiltered overall naive GR/PO inflation ratio",
    "7.4647": "BPI-2019 physical_multi_gr_varying GR/PO ratio",
    "13.87": "BPI-2019 fixture multi-GR enrichment vs GR-bearing corpus",
    "14.89": "BPI-2019 fixture multi-GR enrichment vs full corpus",
    "34.8164": "BPI-2019 service_multi_2_11 GR/PO ratio",
    "36.44": "BPI-2019 200-case sample naive GR/PO inflation ratio",
    "39.1262": "BPI-2019 all Service items naive GR/PO inflation ratio",
    "55.9296": "BPI-2019 service_recurring_12plus GR/PO ratio",
    "55.93": "BPI-2019 rounded service_recurring_12plus GR/PO ratio",
    "93": "BPI-2019 service_single_gr Service Entry Sheets count",
    "113": "BPI-2019 physical_multi_gr_varying GR events count",
    "235": "BPI-2019 service_zero_gr cases count",
    "525": "BPI-2019 service_single_gr naive over-receipt flags",
    "720": "BPI-2019 service_multi_2_11 Service Entry Sheets count",
    "970": "BPI-2019 service_recurring_12plus naive flags",
    "1,043": "BPI-2019 service_recurring_12plus cases count",
    "1,356": "BPI-2019 service_multi_2_11 naive flags",
    "1,575": "BPI-2019 physical_single_gr naive flags",
    "1,803": "BPI-2019 service_single_gr cases & GR events count",
    "2,757": "BPI-2019 service_multi_2_11 cases count",
    "4,791": "BPI-2019 service_recurring_12plus Service Entry Sheets count",
    "5,604": "BPI-2019 total Record Service Entry Sheet events",
    "5,838": "BPI-2019 total Service PO items",
    "7,501": "BPI-2019 physical_multi_gr_repeated_snapshot naive flags",
    "8,493": "BPI-2019 service_multi_2_11 GR events count",
    "8,860": "BPI-2019 physical_multi_gr_repeated_snapshot cases count",
    "8,878": "BPI-2019 combined physical multi-GR cases count",
    "11,945": "BPI-2019 total naive over-receipt flags",
    "12,678": "BPI-2019 total multi-GR cases across strata",
    "17,020": "BPI-2019 physical_zero_gr cases count",
    "22,250": "BPI-2019 service_recurring_12plus GR events count",
    "28,355": "BPI-2019 physical_multi_gr_repeated_snapshot GR events count",
    "219,998": "BPI-2019 physical_single_gr cases count",
    "234,479": "BPI-2019 GR-bearing cases count",
    "251,734": "BPI-2019 total PO item cases (full_corpus_audit.json)",
    "253,083": "BPI-2019 physical_single_gr GR events count",
    "314,097": "BPI-2019 total Record Goods Receipt events",
    "1,595,923": "BPI-2019 total event log rows",
    "315,281": "BPI-2019 physical_multi_gr_varying PO value at create (EUR)",
    "2,353,488": "BPI-2019 physical_multi_gr_varying naive GR sum (EUR)",
    "3,779,157": "BPI-2019 service_single_gr PO value at create (EUR)",
    "8,009,153": "BPI-2019 service_multi_2_11 PO value at create (EUR)",
    "13,324,902": "BPI-2019 service_single_gr naive GR sum (EUR)",
    "42,629,581": "BPI-2019 service_zero_gr PO value at create (EUR)",
    "69,249,545": "BPI-2019 physical_multi_gr_repeated_snapshot PO value at create (EUR)",
    "69,564,826": "BPI-2019 combined physical multi-GR PO value at create (EUR)",
    "109,322,300": "BPI-2019 service_recurring_12plus PO value at create (EUR)",
    "130,923,287": "BPI-2019 physical_zero_gr PO value at create (EUR)",
    "163,740,191": "BPI-2019 combined Service PO value at create (EUR)",
    "278,854,284": "BPI-2019 service_multi_2_11 naive GR sum (EUR)",
    "311,913,988": "BPI-2019 physical_multi_gr_repeated_snapshot naive GR sum (EUR)",
    "314,267,476": "BPI-2019 combined physical multi-GR naive GR sum (EUR)",
    "632,590,443": "BPI-2019 physical_single_gr PO value at create (EUR)",
    "671,873,518": "BPI-2019 physical_single_gr naive GR sum (EUR)",
    "996,818,747": "BPI-2019 total PO value at create (EUR)",
    "6,114,352,237": "BPI-2019 service_recurring_12plus naive GR sum (EUR)",
    "6,406,531,423": "BPI-2019 combined Service naive GR sum (EUR)",
    "7,392,672,417": "BPI-2019 total naive GR sum (EUR)",
    # Olist PRE-N0-01 audit (which-record-lies/resultado.json & prereg.py)
    "01": "PRE-N0-01 identifier suffix",
    "0.3280": "Olist PRE-N0-01 H-N2 conflict lower 95% Wilson bound",
    "0.40": "Olist PRE-N0-01 H-N2 pre-registered threshold",
    "0.80": "Olist PRE-N0-01 H-N1 pre-registered threshold",
    "0.9016": "Olist PRE-N0-01 H-N1 late sample lower 95% Wilson bound",
    "0.931": "Olist labels.csv cross-audit Cohen kappa",
    "96": "Olist PRE-N0-01 H-N1 late sample N count",
    "50.81%": "Olist late claims BRL share of total claimed BRL",
    "56.94%": "Olist exact late claims share (1,542 / 2,708)",
    "96.7%": "Olist 29/30 cross-audit agreement percentage",
    "273,480.76": "Olist late claims value in BRL",
    "538,266.79": "Olist total claimed value in BRL",
    # ChileCompra 2025 full corpus (pilot_harness/outputs/full_corpus_audit.json: 12 monthly ZIPs)
    "5,141,142": "ChileCompra 2025 total item rows across 12 monthly archives",
    "1,856,017": "ChileCompra 2025 unique POs by Codigo",
    "605,852": "ChileCompra 2025 multi-line POs count",
    "32.64%": "ChileCompra 2025 multi-line PO share (605,852 / 1,856,017)",
    "2.2368": "ChileCompra 2025 CLP ungrouped header-sum vs deduplicated PO inflation ratio",
    "2.24": "ChileCompra 2025 rounded CLP header inflation ratio",
    "2.5689": "ChileCompra 2025 USD ungrouped header-sum vs deduplicated PO inflation ratio",
    "1.0588": "ChileCompra 2025 CLF ungrouped header inflation ratio",
    "1.1641": "ChileCompra 2025 EUR ungrouped header inflation ratio",
    "1.0015": "ChileCompra 2025 UTM ungrouped header inflation ratio",
    "38,337,653,557,609": "ChileCompra 2025 CLP ungrouped naive MontoTotalOC sum (integer part)",
    "17,139,160,487,888": "ChileCompra 2025 CLP deduplicated PO total (integer part)",
    "1,835,195": "ChileCompra 2025 CLP unique POs count",
    "1,182,734,338": "ChileCompra 2025 USD ungrouped naive MontoTotalOC sum (integer part)",
    "460,401,890": "ChileCompra 2025 USD deduplicated PO total (integer part)",
    "8,805": "ChileCompra 2025 USD unique POs count",
    "11,288": "ChileCompra 2025 CLF unique POs count",
    "677": "ChileCompra 2025 UTM unique POs count",
    "257": "ChileCompra 2025 mixed-currency item rows count",
    "1,390": "ChileCompra 2025 POs with header-vs-line net drift",
    "758,584": "ChileCompra 2025 rows with missing ComunaProveedor",
    "744,240": "ChileCompra 2025 rows with missing RubroN1",
}
FIGURES.update(SYNTHESIS_FIGURES)


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, list[build.Page]]:
    root = tmp_path_factory.mktemp("site")
    pages = build.load_site()
    build.write_site(pages, root, root / "generated.json")
    return root, pages


def read(root: Path, page: build.Page) -> str:
    return (root / page.path / "index.html").read_text(encoding="utf-8")


def commercial(pages: list[build.Page]) -> list[build.Page]:
    return [page for page in pages if page.kind in COMMERCIAL_KINDS]


def landings(pages: list[build.Page], group: str | None = None) -> list[build.Page]:
    return [page for page in pages if page.kind == "landing" and (group is None or page.group == group)]


def main_text(page_html: str) -> str:
    """Visible text of <main>, without scripts and without the home page's list of field notes."""
    body = page_html.split("<main", 1)[1].split("</main>", 1)[0]
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    body = re.sub(r'<section id="library">.*?</section>', " ", body, flags=re.S)
    body = re.sub(r"<[^>]+>", " ", body)
    return re.sub(r"\s+", " ", html.unescape(body)).strip()


def employer_mentions(text: str) -> int:
    return sum(hashlib.sha256(word.lower().encode()).hexdigest() == EMPLOYER_SHA256
               for word in WORD.findall(text))


def test_landing_pages_follow_one_skeleton(site):
    root, pages = site
    assert len(landings(pages)) == sum(DOORS_PER_GROUP.values())
    for page in landings(pages):
        text = read(root, page)
        headings = [html.unescape(h).replace("’", "'") for h in re.findall(r"<h2[^>]*>(.*?)</h2>", text)]
        expected = [*LANDING_SECTIONS, ROLE_SECTION] if page.group == "situation" else list(LANDING_SECTIONS)
        assert headings == expected, page.slug
        assert '<p class="scene">' in text, page.slug


def test_situation_pages_answer_each_role(site):
    root, pages = site
    for page in landings(pages, "situation"):
        section = read(root, page).split(f"{ROLE_SECTION}</h2>", 1)[1]
        asked = re.findall(r"<p><strong>([^:<]+):", section)
        assert sorted(asked) == sorted(ROLES_ASKING), page.slug


def test_the_workaround_page_starts_read_only_and_sells_no_second_system(site):
    """The first look at a system the floor works around is read-only, and it is a way of working, not a
    product: the same page still says no second system is sold (the owner's choice of 2026-11-20)."""
    root, pages = site
    text = read(root, build.find(pages, "the-floor-works-around-the-system"))
    start = words_of(text.split("How we would start</h2>", 1)[1].split("<h2", 1)[0])
    assert "read-only" in start, start
    claim = words_of(text.split("claim</h2>", 1)[1].split("<h2", 1)[0])
    assert "I do not sell a second system" in claim, claim


def test_home_opens_with_situations_not_job_titles(site):
    """The first choice is what is happening, not who you are: the audience doors come second, right after
    the situations and before the method (the owner's choice of 2026-11-19)."""
    root, pages = site
    text = read(root, build.find(pages, "index"))
    assert text.index('id="situations"') < text.index('id="industries"') < text.index('id="method"')
    first = text.split('id="situations"', 1)[1].split("</section>", 1)[0]
    labels = [html.unescape(label) for label in re.findall(r'<span class="door-t">(.*?)</span>', first)]
    assert len(labels) == DOORS_PER_GROUP["situation"]
    assert not [label for label in labels if label.startswith("I ")], labels


def test_home_has_a_door_to_every_landing_page(site):
    root, pages = site
    text = read(root, build.find(pages, "index"))
    for group, count in DOORS_PER_GROUP.items():
        assert len(landings(pages, group)) == count, group
        for page in landings(pages, group):
            assert f'<a class="door" href="{page.slug}/">' in text, page.slug
    for anchor in ("industries", "questions", "field-notes"):
        assert f'id="{anchor}"' in text, anchor


def test_one_contact_button_per_commercial_page(site):
    root, pages = site
    for page in commercial(pages):
        buttons = CONTACT_BUTTON.findall(read(root, page))
        assert len(buttons) == 1, page.slug
        assert buttons[0].startswith(f"mailto:{build.EMAIL}?subject="), page.slug
        assert unquote(buttons[0].split("subject=", 1)[1]).strip(), page.slug


def test_prices_only_on_the_engagements_page_and_only_in_usd(site):
    root, pages = site
    for page in commercial(pages):
        text = main_text(read(root, page))
        assert not FOREIGN_MONEY.search(text), page.slug
        if page.slug != "engagements":
            assert not PRICE_WORDS.search(text), (page.slug, PRICE_WORDS.search(text).group(0))
    engagements = build.find(pages, "engagements")
    text = main_text(read(root, engagements))
    assert engagements.offers
    for offer in engagements.offers:
        assert f"USD {offer.amount:,}" in text, offer.name


def test_services_carry_usd_prices_in_structured_data(site):
    root, pages = site
    engagements = build.find(pages, "engagements")
    data = json.loads(JSONLD.search(read(root, engagements)).group(1))
    services = data["mainEntity"]
    assert [service["name"] for service in services] == [offer.name for offer in engagements.offers]
    for service, offer in zip(services, engagements.offers):
        assert service["@type"] == "Service"
        assert service["provider"]["name"] == build.AUTHOR
        spec = service["offers"]["priceSpecification"]
        assert spec["priceCurrency"] == "USD"
        assert spec["unitText"] == offer.unit
        # Projects and months are quoted "from"; hours and days are flat rates.
        assert spec["minPrice" if offer.unit in ("project", "month") else "price"] == offer.amount, offer.name


def test_employer_is_named_once_and_only_on_the_proof_page(site):
    root, pages = site
    hits = {}
    for path in root.rglob("*.html"):
        count = employer_mentions(path.read_text(encoding="utf-8"))
        if count:
            hits[path.relative_to(root).as_posix()] = count
    assert hits == {"proof/index.html": 1}
    assert employer_mentions(main_text(read(root, build.find(pages, "proof")))) == 1


def test_commercial_pages_avoid_banned_words_and_spanish(site):
    root, pages = site
    for page in commercial(pages):
        page_html = read(root, page)
        title = re.search(r"<title>(.*?)</title>", page_html).group(1)
        text = " ".join((main_text(page_html), html.unescape(title), page.description))
        assert not BANNED.search(text), (page.slug, BANNED.search(text).group(0))
        assert not SPANISH.search(text), (page.slug, SPANISH.search(text).group(0))


def test_every_figure_has_a_source(site):
    """The sample decision card and the demo are read apart: their figures answer to SAMPLE_FIGURES and to
    DEMO_FIGURES, never to FIGURES."""
    root, pages = site
    for page in commercial(pages):
        figures = set(NUMBER.findall(FORM_NAMES.sub(" ", main_text(DEMO.sub(" ", CARD.sub(" ", read(root, page)))))))
        assert not sorted(figures - FIGURES.keys()), (page.slug, sorted(figures - FIGURES.keys()))


def test_commercial_pages_speak_as_one_person(site):
    root, pages = site
    for page in commercial(pages):
        text = main_text(read(root, page))
        assert not COMPANY_VOICE.search(text), (page.slug, COMPANY_VOICE.search(text).group(0))
        assert re.search(r"\bI\b", text), page.slug


def test_engagements_says_who_to_hire_for_what(site):
    root, pages = site
    text = read(root, build.find(pages, "engagements"))
    table = re.search(r"<table[^>]*>(.*?)</table>", text, re.S)
    assert table, "the comparison table is missing"
    headers = [html.unescape(header) for header in re.findall(r"<th[^>]*>(.*?)</th>", table.group(1))]
    assert headers == list(WHO_TO_HIRE)
    rows = re.findall(r"<tr>\s*<td[^>]*>(.*?)</td>", table.group(1), re.S)
    assert len(rows) == 4 and rows[-1].strip() == "Me", rows
    labels = set(re.findall(r'data-label="([^"]+)"', table.group(1)))
    assert labels == set(WHO_TO_HIRE[1:])  # each cell carries its column name for the stacked phone layout
    assert text.index("<table") < text.index("Best fit</h2>")


def test_contact_subject_is_url_encoded(site):
    _, pages = site
    assert "?subject=What%20we%27re%20seeing" in build.contact_button(build.find(pages, "contact"))


ASKS_FOR_THE_DIAGNOSIS = re.compile(r"\b(?:breaking|broken|wrong|failing|problem|root cause)\b", re.I)


def test_no_contact_button_asks_the_reader_for_the_diagnosis(site):
    """The reader reports what they see. Naming what is broken is the work, so no button asks for it."""
    root, pages = site
    label = re.compile(r'<a class="btn btn-contact" href="[^"]+">(.*?)</a>', re.S)
    assert not ASKS_FOR_THE_DIAGNOSIS.search(build.DEFAULT_CTA)
    seen = 0
    for path in root.rglob("*.html"):
        for text in label.findall(path.read_text(encoding="utf-8")):
            seen += 1
            assert not ASKS_FOR_THE_DIAGNOSIS.search(html.unescape(text)), (path.name, text)
    assert seen, "no contact button was found on the built site"


def test_home_says_the_cause_sits_outside_the_department_that_shows_it(site):
    """The line under the headline reads the operation as one chain, not department by department."""
    _, pages = site
    lede = build.find(pages, "index").lede or ""
    assert "one department" in lede and "whole chain" in lede


def test_removed_files_are_not_kept(tmp_path):
    stale = tmp_path / "files" / "old-plan.pdf"
    stale.parent.mkdir()
    stale.write_bytes(b"old")
    build.write_site(build.load_site(), tmp_path, tmp_path / "generated.json")
    assert not stale.exists()
    assert (tmp_path / "files" / "client-onboarding-plan.pdf").is_file()


# ---------------------------------------------------------------- the plates of the method section

# ---------------------------------------------------------------- the home page, from top to bottom

HOME_FIGURE = re.compile(r'<a class="fig[^"]*" href="([^"]+)">\s*<span class="fig-g">(.*?)</span>\s*'
                         r'<span class="fig-n">(.*?)</span>\s*<span class="fig-t">(.*?)</span>.*?'
                         r'<span class="fig-go">(.*?)</span>', re.S)
MAKERS = re.compile(r"\b(?:Stanley|FatMax|Insta360|DJI|Ironclad)\b", re.I)  # who made the real objects
SCRIPT = re.compile(r'<script(?! type="application/ld\+json")')
HERO_WORDS = 20  # the line under the headline is read in one breath


def section_of(text: str, anchor: str) -> str:
    """The markup of the section that carries this id, up to where it closes."""
    return text.split(f'id="{anchor}"', 1)[1].split("</section>", 1)[0]


def test_the_hero_fits_a_first_screen(site):
    """One headline, a short line under it, the contact button and one more link. Nothing else."""
    root, pages = site
    home = build.find(pages, "index")
    hero = section_of(read(root, home), "hero")
    assert hero.count("<h1") == 1
    lede = re.sub(r"<[^>]+>", " ", re.search(r'<p class="lede">(.*?)</p>', hero, re.S).group(1))
    assert 0 < len(lede.split()) <= HERO_WORDS, lede
    assert len(CONTACT_BUTTON.findall(hero)) == 1
    assert hero.count('class="btn btn-ghost"') == 1
    assert home.base_line and home.base_line[:24] not in html.unescape(hero)   # where I work goes at the foot


def test_home_names_the_symptoms_before_asking_which_one(site):
    root, pages = site
    home = build.find(pages, "index")
    block = section_of(read(root, home), "situations")
    statement = block.split('<p class="statement">', 1)[1].split("</p>", 1)[0]
    lines = [html.unescape(line) for line in re.findall(r"<span>(.*?)</span>", statement)]
    assert lines == list(home.symptoms) and len(lines) == 3
    assert all(line.endswith(".") for line in lines)
    assert block.index('class="statement"') < block.index('class="doors-q"')


def test_home_shows_four_figures_each_with_its_source_and_page(site):
    root, pages = site
    figures = HOME_FIGURE.findall(section_of(read(root, build.find(pages, "index")), "proof"))
    assert [number for _, _, number, _, _ in figures] == [figure.number for figure in build.HOME_FIGURES]
    assert len(figures) == 4
    assert [grade for _, grade, _, _, _ in figures] == list(build.FIGURE_GRADES)   # one of each, in order
    for link, grade, number, caption, label in figures:
        assert set(NUMBER.findall(number)) <= FIGURES.keys(), number
        assert (root / link / "index.html").is_file(), link
        assert caption.strip() and label.strip(), number


def test_a_public_dataset_is_not_called_my_data(site):
    """The 57% is read from a public marketplace dataset: the analysis is mine, the data is not, and the
    page says which of the two it is."""
    root, pages = site
    borrowed = [figure for figure in build.HOME_FIGURES if "public" in figure.caption]
    assert borrowed
    for figure in borrowed:
        assert "data" not in figure.grade.lower(), figure.grade
    section = html.unescape(section_of(read(root, build.find(pages, "index")), "proof")).lower()
    assert "my data" not in section and "my own data" not in section


def test_the_method_is_three_steps_each_drawn_as_one_line(site):
    """The steps read without their drawings, and each drawing says in words what it shows. The drawings are
    line work, the same line in three states: no photograph and no picture of a tool. The owner's choice of
    2026-11-19 replaces the earlier rule that the method takes no picture at all."""
    root, pages = site
    method = section_of(read(root, build.find(pages, "index")), "method")
    steps = re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", method, re.S)
    assert steps == [(build.esc(title), build.esc(text)) for title, text in build.METHOD_STEPS]
    assert len(steps) == 3
    drawings = re.findall(r"<svg\b([^>]*)>", method)
    assert len(drawings) == len(steps)
    for attributes in drawings:
        assert 'role="img"' in attributes and re.search(r'aria-label="[^"]{30,}"', attributes), attributes
    assert "<img" not in method and "<text" not in method   # no raster picture, and no words inside a drawing


def test_short_answers_open_in_place(site):
    root, pages = site
    text = read(root, build.find(pages, "index"))
    library = text.split('<section id="library">', 1)[1].split("</section>", 1)[0]
    questions = [page for page in pages if page.kind == "question"]
    assert library.count("<details>") == len(questions) > 0
    for page in questions:
        assert f'href="{page.slug}/"' in library, page.slug
    for note in (page for page in pages if page.kind == "note"):
        assert f'href="{note.slug}/"' in library, note.slug


COUNT_WORDS = {4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven",
               12: "twelve", 13: "thirteen", 14: "fourteen"}


def test_proof_counts_the_short_answers(site):
    """The proof page says how many short answers there are; a new question page changes the word."""
    root, pages = site
    questions = [page for page in pages if page.kind == "question"]
    text = main_text(read(root, build.find(pages, "proof")))
    assert f"{COUNT_WORDS[len(questions)]} short answers" in text, len(questions)


def test_proof_counts_the_field_notes(site):
    """The proof page says how many field notes there are; a new field note page changes the word."""
    root, pages = site
    notes = [page for page in pages if page.kind == "note"]
    text = main_text(read(root, build.find(pages, "proof")))
    assert f"{COUNT_WORDS[len(notes)].capitalize()} field notes" in text, len(notes)


def test_vendors_say_what_the_engineer_builds_and_what_i_hand_over(site):
    """The forward deployed engineer builds the connectors; I hand over what the engineer can test, and the
    pairing is called a proposal, not a track record (tolkien, REPORTE_IDENTIDAD_DS_2030 §9.4 and §9.8 a)."""
    root, pages = site
    text = main_text(read(root, build.find(pages, "for-technology-vendors"))).replace("’", "'")
    claims = text.split("What I don't claim", 1)[1].split("How we would start", 1)[0]
    assert "your forward deployed engineer does" in claims
    assert "my proposal, not yet my track record" in claims
    # holds under every reading of the coding: incentive at level 2 or more in 0 of 18 postings
    assert "none asks the role to work on the incentive" in claims


def test_how_i_work_puts_the_screen_on_shift_and_says_what_was_not_tested(site):
    """The shift screen is a design rule, and the page says no usability study was run (§9.5 and §9.8 b)."""
    root, pages = site
    text = main_text(read(root, build.find(pages, "how-i-work")))
    assert "A screen has to work on shift" in text
    assert "I have not run a measured usability study." in text   # no study at all, inside or outside (§9.5)
    # the rule as the site's own sourced page states it (override-reason-before-or-after, Tetlock and colleagues)
    assert "for a reviewer whose view the operator does not know" in text


def test_erp_answer_states_the_premise_of_its_audit_rule(site):
    """The rule only reads right with its premise: the floor knows something the system does not."""
    root, pages = site
    text = main_text(read(root, build.find(pages, "should-you-replace-your-erp-with-ai-all-at-once")))
    assert "knows something the system does not" in text
    assert "I audit the deployer before I trust the system" in text


def test_home_ends_on_the_same_call_as_it_opens(site):
    root, pages = site
    home = build.find(pages, "index")
    text = read(root, home)
    closing = section_of(text, "contact")
    address = CONTACT_BUTTON.findall(text)[0]
    assert f'href="{address}"' in closing                        # the same address and subject
    assert build.esc(home.cta or build.DEFAULT_CTA) in closing   # and the same words
    assert home.base_line[:24] in html.unescape(closing)


def test_home_has_its_own_style_sheet_and_no_other_page_does(site):
    root, pages = site
    for page in pages:
        assert ('href="home.css"' in read(root, page)) == page.is_home, page.slug
    css = (root / "home.css").read_text(encoding="utf-8")
    assert "prefers-color-scheme" not in css      # dark only, like the rest of the site
    assert "prefers-reduced-motion" in css        # what moves stops for whoever asks


def test_fonts_are_served_by_the_site_itself(site):
    root, pages = site
    for page in pages:
        text = read(root, page)
        assert "fonts.googleapis.com" not in text and "fonts.gstatic.com" not in text, page.slug
    css = (root / "style.css").read_text(encoding="utf-8")
    assert len(build.FONT_FILES) == 2
    for name in build.FONT_FILES:
        assert (root / "files" / "fonts" / name).is_file(), name
        assert f'url("files/fonts/{name}")' in css, name
    assert css.count("font-display: swap") == len(build.FONT_FILES)


def test_no_page_runs_a_script(site):
    root, pages = site
    for page in pages:
        assert not SCRIPT.search(read(root, page)), page.slug


UNSTYLED = ("landing", "page")  # they name the kind of article; nothing is drawn differently for them yet


def test_every_class_a_page_carries_has_a_rule(site):
    """The markup and the two style sheets are written apart: a class one of them forgot shows up here."""
    root, pages = site
    css = (root / "style.css").read_text(encoding="utf-8") + (root / "home.css").read_text(encoding="utf-8")
    for page in pages:
        tokens = {token for value in re.findall(r'class="([^"]+)"', read(root, page)) for token in value.split()}
        orphans = sorted(token for token in tokens
                         if not token.startswith("kind-") and token not in UNSTYLED
                         and not re.search(rf"\.{re.escape(token)}(?![\w-])", css))
        assert not orphans, (page.slug, orphans)


# ---------------------------------------------------------------- the desk

def home_with_desk(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    files_present: tuple[str, ...] | None = None,
) -> tuple[Path, str]:
    """Builds the site with the requested desk assets present in a temporary src/files/desk/."""
    files = tmp_path / "files-src"
    (files / "desk").mkdir(parents=True)
    if files_present is None:
        files_present = build.hero_desk_files() + build.detail_files()
    for name in files_present:
        (files / "desk" / name).write_bytes(b"RIFF")
    monkeypatch.setattr(build, "FILES_DIR", files)
    root = tmp_path / "out"
    build.write_site(build.load_site(), root, root / "generated.json")
    return root, (root / "index.html").read_text(encoding="utf-8")


def test_hero_desk_and_yard_detail_gate_independently(tmp_path, monkeypatch):
    _, empty = home_with_desk(tmp_path / "none", monkeypatch, files_present=())
    assert 'class="hero-figure"' not in empty
    assert "hero-with-figure" not in empty
    assert "has-yard" not in empty
    assert "files/desk/" not in empty
    assert 'id="kit"' not in empty
    assert "kit-" not in empty
    assert len(CONTACT_BUTTON.findall(empty)) == 1   # the page still stands without any image

    _, partial_hero = home_with_desk(tmp_path / "half-hero", monkeypatch, files_present=(build.desk_name(),))
    assert 'class="hero-figure"' not in partial_hero
    assert "hero-with-figure" not in partial_hero

    _, hero_only = home_with_desk(tmp_path / "hero-only", monkeypatch, files_present=build.hero_desk_files())
    assert 'class="hero-figure"' in hero_only
    assert "hero-with-figure" in hero_only
    assert "has-yard" not in hero_only
    assert 'id="kit"' not in hero_only

    _, yard_only = home_with_desk(tmp_path / "yard-only", monkeypatch, files_present=build.detail_files())
    assert 'class="hero-figure"' not in yard_only
    assert "hero-with-figure" not in yard_only
    assert 'class="kind-home has-yard"' in yard_only
    assert 'id="kit"' not in yard_only


def test_the_desk_stands_beside_the_headline(tmp_path, monkeypatch):
    root, text = home_with_desk(tmp_path, monkeypatch)
    assert text.index("<h1") < text.index('class="hero-figure"') < text.index('id="situations"')
    assert 'class="hero-body hero-with-figure"' in text
    figure = text.split('class="hero-figure"', 1)[1].split("</figure>", 1)[0]
    width, height = build.DESK_SIZE
    picture = re.search(r'<img src="files/desk/desk\.webp"[^>]*>', figure).group(0)
    assert f'files/desk/desk-{build.DESK_SMALL}.webp {build.DESK_SMALL}w' in picture
    assert f'width="{width}" height="{height}"' in picture
    assert re.search(r'alt="[^"]{60,}"', picture)   # the picture is described for whoever cannot see it
    assert 'loading="lazy"' not in picture           # it is in the first screen
    assert "<figcaption>Illustration</figcaption>" in figure   # it is not a photograph, and the page says so
    assert (root / "files" / "desk" / "desk.webp").is_file()
    assert 'class="kind-home has-yard"' in text


def test_home_preserves_floor_boundaries_without_kit(tmp_path, monkeypatch):
    _, text = home_with_desk(tmp_path, monkeypatch, files_present=build.detail_files())
    visible = main_text(text)
    assert 'id="kit"' not in text
    assert "kit-" not in text
    for phrase in (
        "recorded only if they say yes",
        "never faces",
        "blade you issue",
        "do not operate your machinery or fill a post",
    ):
        assert phrase in visible


def test_the_desk_follows_the_rules_of_the_commercial_pages(tmp_path, monkeypatch):
    _, text = home_with_desk(tmp_path, monkeypatch)
    visible = main_text(text)
    hero_html = section_of(text, "hero").lower()
    assert not BANNED.search(visible)
    assert not SPANISH.search(visible)
    assert not COMPANY_VOICE.search(visible)
    assert not MAKERS.search(text)   # no maker is named: not in the text, not in a file name
    assert not any(banned_item in hero_html for banned_item in ("notebook", "laptop", "boots"))
    assert not set(NUMBER.findall(FORM_NAMES.sub(" ", visible))) - FIGURES.keys()
    assert not SCRIPT.search(text)
    assert len(CONTACT_BUTTON.findall(text)) == 1


def test_no_marks_file_means_no_details(tmp_path):
    assert build.load_details(tmp_path / "desk.json") == {}


def test_valid_details_are_loaded(tmp_path):
    path = tmp_path / "desk.json"
    path.write_text(json.dumps({"details": {"yard": [27.5, 1.5, 21.0, 27.5]}}), encoding="utf-8")
    assert build.load_details(path) == {"yard": (27.5, 1.5, 21.0, 27.5)}


@pytest.mark.parametrize("content, fault", [
    ("{not json", "is not valid JSON"),
    ("[]", "needs a JSON object"),
    ('{"details": []}', '"details" must be an object'),
    ('{"details": {"window": [1, 1, 5, 5]}}', "unknown detail 'window'"),
    ('{"details": {"yard": 5}}', "yard needs four numbers: left, top, width and height"),
    ('{"details": {"yard": [1, 2, 3]}}', "yard needs four numbers: left, top, width and height"),
    ('{"details": {"yard": [1, 2, "3", 4]}}', "yard needs four numbers: left, top, width and height"),
    ('{"details": {"yard": [true, 2, 3, 4]}}', "yard needs four numbers: left, top, width and height"),
    ('{"details": {"yard": [NaN, 2, 3, 4]}}', "yard needs four numbers: left, top, width and height"),
    ('{"details": {"yard": [10, 20, 0, 5]}}', "yard has no width or no height"),
    ('{"details": {"yard": [10, 20, 5, -5]}}', "yard has no width or no height"),
    ('{"details": {"yard": [90, 1, 20, 5]}}', "yard lies outside the picture"),
    ('{"details": {"yard": [10, 90, 5, 20]}}', "yard lies outside the picture"),
    ('{"details": {"yard": [-1, 20, 5, 5]}}', "yard lies outside the picture"),
])
def test_detail_marks_that_cannot_be_used_name_the_file_and_the_fault(tmp_path, content, fault):
    path = tmp_path / "desk.json"
    path.write_text(content, encoding="utf-8")
    with pytest.raises(ValueError, match=re.escape(f"desk.json: {fault}")):
        build.load_details(path)


# ---------------------------------------------------------------- front matter errors

LANDING_FRONT = {"type": "landing", "slug": "bad", "title": "Bad", "group": "floor",
                 "door": "Bad", "door_text": "A door."}


def write_page(folder: Path, name: str, **front: str) -> Path:
    keys = {"order": "1", "published": "2026-11-09", "updated": "2026-11-09",
            "description": "A test page with enough words in its description.", **front}
    path = folder / f"{name}.md"
    lines = "\n".join(f"{key}: {value}" for key, value in keys.items())
    path.write_text(f"---\n{lines}\n---\nBody.\n", encoding="utf-8")
    return path


def test_offers_need_a_known_unit():
    with pytest.raises(ValueError, match="unit"):
        build.parse_offer("Audit | 8500 | fortnight")


def test_offer_amounts_are_whole_usd():
    with pytest.raises(ValueError, match="whole number"):
        build.parse_offer("Audit | 8,500 | project")


def test_parse_errors_name_the_file(tmp_path):
    path = write_page(tmp_path, "engagements", type="page", slug="engagements", title="Engagements",
                      offer="Audit | 8500 | fortnight")
    with pytest.raises(ValueError, match="engagements.md: offer"):
        build.load_page(path)


def test_landing_pages_need_a_door(tmp_path):
    front = {key: value for key, value in LANDING_FRONT.items() if key != "door"}
    with pytest.raises(ValueError, match="missing door$"):
        build.load_page(write_page(tmp_path, "bad", **front))


def test_landing_pages_need_a_known_group(tmp_path):
    with pytest.raises(ValueError, match="unknown group"):
        build.load_page(write_page(tmp_path, "bad", **{**LANDING_FRONT, "group": "sky"}))


def test_home_needs_a_headline(tmp_path):
    with pytest.raises(ValueError, match="missing headline"):
        build.load_page(write_page(tmp_path, "index", type="home", slug="index", title="Home", lede="Lede."))


def test_reserved_slugs_are_rejected(tmp_path):
    with pytest.raises(ValueError, match="reserved"):
        build.load_page(write_page(tmp_path, "files", **{**LANDING_FRONT, "slug": "files"}))


def test_links_must_point_to_an_existing_page(tmp_path):
    write_page(tmp_path, "index", type="home", slug="index", title="Home", headline="Headline.",
               lede="Lede.", secondary="See it | missing-page")
    with pytest.raises(ValueError, match="unknown page"):
        build.load_site(tmp_path)


# ---------------------------------------------------------------- the content of 2026-11-13
# The owner's decisions of 2026-11-13: show the deployment work, take more from the manuscript, and
# promise a 90-day check and a returning-client rate (content plan, C:/tolkien/docs/designs/).
DEPLOYMENT_STEPS = ("Discover on the floor.", "Tune.", "Orchestrate.", "Value case.", "Let go.")
SOURCE_LINE = re.compile(r'<p class="src">(.*?)</p>', re.S)


def test_the_home_bar_draws_the_published_triage(site):
    root, pages = site
    figures = section_of(read(root, build.find(pages, "index")), "proof")
    counts = [count for _, _, count in build.CLAIMS_TRIAGE]
    assert sum(counts) == 2708 and round(100 * counts[0] / sum(counts)) == 57   # the 57% it sits under
    assert figures.count("<rect ") == len(counts)
    for _, words, count in build.CLAIMS_TRIAGE:
        assert f"{count:,} {words}" in figures, words
    assert 'role="img"' in figures and "2,708 claims" in figures
    assert "How a deployment runs" in section_of(read(root, build.find(pages, "index")), "method")


def test_engagements_promise_what_happens_after_the_work(site):
    root, pages = site
    engagements = main_text(read(root, build.find(pages, "engagements")))
    assert "After the work" in engagements
    assert "The 90-day check is included." in engagements
    assert "putting it back is on me" in engagements
    assert "For 12 months after an engagement ends, advisory hours and on-site days cost 20% less." in engagements
    terms = main_text(read(root, build.find(pages, "working-terms")))
    assert "After the work." in terms and "This assumes the three things I ask for above" in terms


def test_the_vendors_page_runs_a_deployment_in_five_steps(site):
    root, pages = site
    text = read(root, build.find(pages, "for-technology-vendors"))
    start = text.split('id="how-we-would-start"', 1)[1].split("<h2", 1)[0]
    steps = re.findall(r"<li><strong>(.*?)</strong>", start)
    assert steps == list(DEPLOYMENT_STEPS)
    assert start.count("<em>Out:") == len(DEPLOYMENT_STEPS)
    assert "data contract" in start and "files/client-onboarding-plan.pdf" in start


def test_the_hiring_door_and_the_engineering_handoff(site):
    root, pages = site
    author = read(root, build.find(pages, "marcos-stipicich"))
    assert "If you are hiring</h2>" in author and "for-technology-vendors/#how-we-would-start" in author
    assert "data contract" in main_text(read(root, build.find(pages, "how-i-work")))


def test_the_proof_page_draws_the_rule_as_a_flow(site):
    root, pages = site
    flow = read(root, build.find(pages, "proof")).split('<ol class="flow">', 1)[1].split("</ol>", 1)[0]
    assert flow.count("<li>") == 4
    assert '<span class="flow-stop">If a number fails, nothing is written' in flow


def test_figures_from_the_manuscript_name_their_source(site):
    root, pages = site
    golive = read(root, build.find(pages, "a-new-system-goes-live"))
    assert "USD 64 million" in golive and "USD 53.6 million" in golive
    assert "sec.gov/Archives/edgar/data/887921/" in SOURCE_LINE.search(golive).group(1)
    assert "Revlon" not in golive.split('<p class="src">', 1)[0]   # the company is named in the source only
    vendors = SOURCE_LINE.search(read(root, build.find(pages, "for-technology-vendors"))).group(1)
    assert "arxiv.org/abs/2406.12045" in vendors and "papers.nips.cc" in vendors
    for slug in ("a-new-system-goes-live", "proof", "marcos-stipicich"):
        assert "about 20%" in main_text(read(root, build.find(pages, slug))), slug   # as the manuscript states it


# ---------------------------------------------------------------- the look, as rules the build keeps
# From the polish of 2026-11-14 (Hallmark, sloplint): what the linter named on the home page and the two
# style sheets, kept here so that a later edit cannot bring it back unnoticed.

STYLE_SHEETS = ("style.css", "home.css")
CSS_COMMENT = re.compile(r"/\*.*?\*/", re.S)
TOKEN_BLOCK = re.compile(r":root\s*\{[^{}]*\}")
DECLARATIONS = re.compile(r"\{([^{}]*)\}")
RULE = re.compile(r"([^{}]+)\{([^{}]*)\}")   # a selector list and its declarations, inside @media or not
COLOUR_LITERAL = re.compile(r"#[0-9a-fA-F]{3,8}\b|\b(?:rgb|hsl|hwb|lab|lch|oklab|oklch)a?\(")
LETTER_SPACING = re.compile(r"letter-spacing:\s*([^;}]+)")
CSS_URL = re.compile(r"""url\(\s*["']?([^"')\s]+)""")
MAIL_LINK = re.compile(r'href="mailto:([^"?]+)')
LINK_LABEL = re.compile(r"<a\b[^>]*>(.*?)</a>", re.S)
ARROWS = frozenset("→↗↘›»")
MAX_TRACKING = 0.03   # in em: past this a small label reads as set by a template


def style_sheets(root: Path) -> dict[str, str]:
    """The two style sheets as built, without their comments."""
    return {name: CSS_COMMENT.sub("", (root / name).read_text(encoding="utf-8")) for name in STYLE_SHEETS}


def test_every_colour_is_a_token(site):
    """A colour is written once, in :root, and used by name: nothing below the token block spells one out."""
    root, _ = site
    for name, css in style_sheets(root).items():
        rules = TOKEN_BLOCK.sub("", css)
        for block in DECLARATIONS.findall(rules):
            literal = COLOUR_LITERAL.search(block)
            assert not literal, (name, literal.group(0), block.strip()[:80])
    assert TOKEN_BLOCK.search(style_sheets(root)["style.css"])


def test_no_label_is_set_in_tracked_capitals(site):
    """Labels are the body face in sentence case: no rule turns text to capitals or spreads its letters."""
    root, _ = site
    for name, css in style_sheets(root).items():
        assert "uppercase" not in css and "small-caps" not in css, name
        for value in (found.strip() for found in LETTER_SPACING.findall(css)):
            if value in ("normal", "0"):
                continue
            # Written in em, so that it can be read against the limit whatever the size of the type.
            assert re.fullmatch(r"-?\d*\.?\d+em", value), (name, value)
            assert float(value[:-2]) <= MAX_TRACKING, (name, value)


def test_the_page_clips_sideways_overflow_without_a_scroll_box(site):
    """On html and on body: clip, never hidden. Hidden makes a scroll box, and the sticky parts stop sticking."""
    root, _ = site
    set_on = {"html": "", "body": ""}
    for selector, block in RULE.findall(style_sheets(root)["style.css"]):
        for name in (part.strip() for part in selector.split(",")):
            if name in set_on:
                set_on[name] += block
    for element, declarations in set_on.items():
        assert "overflow-x: clip" in declarations, element
        assert "overflow-x: hidden" not in declarations and "overflow: hidden" not in declarations, element


def test_a_source_line_is_set_in_the_body_face(site):
    """The mono face is kept for figures and dimensions: a source line is a sentence, so it takes the body face."""
    root, _ = site
    rule = re.search(r"(?<![\w-])\.src\s*\{([^}]*)\}", style_sheets(root)["style.css"])
    assert rule and "var(--mono)" not in rule.group(1), rule and rule.group(1)


def test_every_file_a_style_sheet_points_to_exists(site):
    root, _ = site
    seen = 0
    for name, css in style_sheets(root).items():
        for target in CSS_URL.findall(css):
            if target.startswith("data:"):
                continue
            seen += 1
            assert (root / target).is_file(), (name, target)
    assert seen >= len(build.FONT_FILES)


def test_every_engagement_card_reads_unless_another_is_picked(site):
    """The cards open and close with radio buttons and CSS alone. The text of a card is never hidden at
    rest: the only rule that hides it names the pick of another card, and every card has its rules."""
    root, pages = site
    page_html = read(root, build.find(pages, "engagements"))
    cards = re.findall(r'<article class="eng-card" data-card="(\d+)">', page_html)
    picks = re.findall(r'<input class="eng-pick" type="radio" name="eng-deck" id="eng-(\d+)"', page_html)
    assert cards == picks and len(cards) >= 2
    assert len(re.findall(r'<input class="eng-pick"[^>]*\schecked>', page_html)) == 1   # one card opens the page
    css = style_sheets(root)["style.css"]
    for number in cards:
        opens = f':where(#eng-{number}:checked) ~ .eng-cards .eng-card[data-card="{number}"] .eng-body'
        gives_way = f':where(#eng-{number}:checked) ~ .eng-cards .eng-card:not([data-card="{number}"]) .eng-body'
        assert opens in css, number        # narrow screens: the picked card shows its text
        assert gives_way in css, number    # wide screens: the other cards give way to it
    at_rest = [block for selector, block in RULE.findall(css)
               if ".eng-body" in (part.strip() for part in selector.split(","))]
    assert at_rest
    for block in at_rest:
        assert "opacity: 0" not in block and "visibility: hidden" not in block, block.strip()


def test_every_mail_link_goes_to_the_site_address(site):
    """One address, the one in build.py. A card written by hand in a page must not carry another."""
    root, _ = site
    seen = 0
    for path in root.rglob("*.html"):
        for address in MAIL_LINK.findall(path.read_text(encoding="utf-8")):
            seen += 1
            assert address == build.EMAIL, (path.relative_to(root).as_posix(), address)
    assert seen


def test_no_link_carries_an_arrow(site):
    """A link says where it goes in words. An arrow glued to the label adds nothing a link does not say."""
    root, pages = site
    for page in pages:
        for label in LINK_LABEL.findall(read(root, page)):
            text = html.unescape(re.sub(r"<[^>]+>", "", label))
            assert not ARROWS & set(text), (page.slug, " ".join(text.split()))


def test_the_hero_opens_with_the_headline_and_signs_with_the_role(site):
    """Nothing small announces the headline. The role is said once in the hero, under the two actions."""
    root, pages = site
    home = build.find(pages, "index")
    hero = section_of(read(root, home), "hero")
    assert 'class="kicker"' not in hero
    assert "<p" not in hero.split("<h1", 1)[0]
    role = re.search(r'<p class="hero-role">(.*?)</p>', hero, re.S)
    assert role and html.unescape(role.group(1)) == (home.kicker or build.AUTHOR_ROLE)
    assert hero.index('class="actions"') < hero.index('class="hero-role"')
    assert hero.index('class="hero-role"') < hero.index("</div>", hero.index('class="actions"'))   # in the same block


def test_no_page_says_its_headline_twice(site):
    """The small line under a headline names the section. Where it would only repeat the headline, it is left out."""
    root, pages = site
    under_headline = re.compile(r'<h1[^>]*>(.*?)</h1>\s*<p class="kicker">(.*?)</p>', re.S)
    seen = 0
    for page in pages:
        match = under_headline.search(read(root, page))
        if match:
            seen += 1
            headline, line = (html.unescape(re.sub(r"<[^>]+>", "", part)).strip().lower() for part in match.groups())
            assert line != headline, page.slug
    assert seen   # the pages that name their section still do


def test_the_home_page_prints_typographic_quotes(site):
    """Front matter is plain text and is printed as typed: an apostrophe typed straight shows straight.
    On the home page, where a door or a description is set large, every quote is a typographic one."""
    root, pages = site
    body = read(root, build.find(pages, "index")).split("<main", 1)[1].split("</main>", 1)[0]
    text = html.unescape(re.sub(r"<[^>]+>", " ", body.split(">", 1)[1]))   # after the opening tag of <main>
    straight = [" ".join(text[max(0, found.start() - 24): found.start() + 12].split())
                for found in re.finditer(r"['\"]", text)]
    assert not straight, straight


# ---------------------------------------------------------------- every page, as the linter reads it
# Plan Maestro v2.0 of 2026-11-14: what the home page already keeps, now kept on every page the build writes.

TEXT_ELEMENT = re.compile(r"<(p|li|span|a|h[1-6]|td|th|figcaption|div)\b[^>]*>(.*?)</\1>", re.S)
BLOCK_INSIDE = re.compile(r"<(?:p|div|ul|ol|li|h[1-6]|table|section|article|hgroup)\b")
DASHES = re.compile("[–—]")   # an en dash or an em dash


def visible_text(page_html: str) -> str:
    """Every word a reader can see, the head's title included; scripts and styles left out."""
    without_code = re.sub(r"<(script|style)\b.*?</\1>", " ", page_html, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", without_code))


def test_no_page_opens_its_headline_with_a_small_line(site):
    """Nothing small stands above a headline to announce it: the line that names the section goes under it."""
    root, pages = site
    for page in pages:
        text = read(root, page)
        if "<h1" in text:
            assert 'class="kicker"' not in text.split("<h1", 1)[0], page.slug


def test_no_headline_sets_part_of_itself_in_italics(site):
    root, pages = site
    for page in pages:
        for headline in re.findall(r"<h1[^>]*>(.*?)</h1>", read(root, page), re.S):
            assert not re.search(r"<(?:em|i)\b", headline), (page.slug, headline)


def test_no_line_joins_three_items_with_middle_dots(site):
    """One middle dot can join two things, a name and a date. Three things in a row of dots read as a template."""
    root, pages = site
    for page in pages:
        for _, inner in TEXT_ELEMENT.findall(read(root, page)):
            if BLOCK_INSIDE.search(inner):
                continue
            text = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", inner)).split())
            assert text.count("·") < 2, (page.slug, text[:90])


def test_no_page_prints_a_dash(site):
    """A comma, a colon, a full stop or parentheses do a dash's work; a page range takes a hyphen."""
    root, pages = site
    for page in pages:
        found = DASHES.search(visible_text(read(root, page)))
        assert not found, (page.slug, visible_text(read(root, page))[max(0, found.start() - 40): found.start() + 20])


def test_disabled_controls_have_a_style(site):
    """The engagements page has radio buttons: a control that can be disabled shows it, and not by fading alone."""
    root, _ = site
    rule = re.search(r"([^{}]*:disabled[^{}]*)\{([^{}]*)\}", style_sheets(root)["style.css"])
    assert rule and "cursor: not-allowed" in rule.group(2)



# ---------------------------------------------------------------- the sample decision card on the proof page
# The owner's decision of 2026-11-14 (option A): the card's figures are invented, so they live in a register of
# their own that is valid inside the card and nowhere else. The register of sourced figures never takes one.
# The outputs were measured by the engine's own purchase rule (decision_paths.compra_paths, 14 November 2026)
# on invented inputs: order 48,000; stock 30,000 at cost; cost of goods 730,000 and sales 1,000,000 a year;
# cover target 45 days; lead time 30 days, or none.

CARD = re.compile(r'<section class="card-demo"[^>]*>.*?</section>', re.S)
CARD_PLAYS = ("a", "b", "c")
SAMPLE_FIGURES = {
    "30,000": "stock on hand, at cost (invented input)",
    "30": "supplier lead time, in days (invented input)",
    "45": "cover target, at most, in days (invented input)",
    "48,000": "the buyer's order (invented input), which is the capital play B commits",
    "24,000": "capital play A commits, half the order; also what play B adds to it",
    "27": "days of cover after play A (engine output)",
    "39": "days of cover after play B (engine output)",
    "15": "days of cover if nothing is ordered (engine output)",
    "0": "capital play C commits; margin at risk of play B, measured and found to be none (engine output)",
    "2,219": "margin at risk of play A over the lead time (engine output)",
    "11,096": "margin at risk of play C over the lead time (engine output)",
}


def proof_card(root: Path, pages: list[build.Page]) -> str:
    return CARD.search(read(root, build.find(pages, "proof"))).group(0)


def card_words(card: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", card)).split())


def test_the_sample_card_stands_under_the_rule_on_the_proof_page_only(site):
    root, pages = site
    for page in pages:
        assert len(CARD.findall(read(root, page))) == (page.slug == "proof"), page.slug
    text = read(root, build.find(pages, "proof"))
    assert text.index('<ol class="flow">') < text.index('<section class="card-demo"') < text.index("Writing</h2>")


def test_the_sample_card_says_it_is_a_sample_and_never_prints_zero_for_what_it_cannot_measure(site):
    root, pages = site
    card = proof_card(root, pages)
    words = card_words(card)
    assert "A synthetic sample of the instrument, not a client’s data." in words
    assert "Draft: waiting for sign-off" in words
    for name in ("Play A: engine recommendation", "Play B: operator’s adjustment", "Play C: do nothing"):
        assert name in words, name
    # Without the lead time, each play's margin at risk reads "not measured", in place of the measured figure.
    swaps = re.findall(r'<span class="card-demo-v"><span class="card-demo-measured">([^<]*)</span>'
                       r'<span class="card-demo-unmeasured">'
                       r'([^<]*)</span>', card)
    assert len(swaps) == len(CARD_PLAYS)
    assert [unmeasured for _, unmeasured in swaps] == ["not measured"] * len(CARD_PLAYS)
    assert all(measured.startswith("USD ") for measured, _ in swaps)
    figures = set(NUMBER.findall(words))
    assert not sorted(figures - SAMPLE_FIGURES.keys()), sorted(figures - SAMPLE_FIGURES.keys())


def test_the_sample_card_works_with_css_alone(site):
    """Three radio buttons pick a play and a checkbox takes the lead time away. The style sheet does the rest."""
    root, pages = site
    card = proof_card(root, pages)
    assert not SCRIPT.search(card)
    picks = re.findall(r'<input class="card-demo-pick" type="radio" name="card-play" id="card-play-([a-z])"', card)
    assert tuple(picks) == CARD_PLAYS
    assert len(re.findall(r'<input class="card-demo-pick" type="radio"[^>]*\schecked>', card)) == 1
    assert '<input class="card-demo-pick" type="checkbox" id="card-no-lead">' in card
    assert '<label class="card-demo-lead" for="card-no-lead">' in card
    css = style_sheets(root)["style.css"]
    for play in CARD_PLAYS:
        assert f'<label class="card-demo-play" for="card-play-{play}" data-play="{play}">' in card, play
        assert f'<p class="card-demo-if" data-play="{play}">' in card, play
        assert f'#card-play-{play}:checked ~ .card-demo-step .card-demo-play[data-play="{play}"]' in css, play
        assert f'#card-play-{play}:checked ~ .card-demo-step .card-demo-if[data-play="{play}"]' in css, play
    assert "#card-no-lead:checked ~ .card-demo-step .card-demo-measured" in css
    assert "#card-no-lead:checked ~ .card-demo-step .card-demo-unmeasured" in css
    classes = {token for value in re.findall(r'class="([^"]+)"', card) for token in value.split()}
    assert classes and all(token.startswith("card-demo") for token in classes), sorted(classes)
    missing = sorted(token for token in classes if not re.search(rf"\.{re.escape(token)}(?![\w-])", css))
    assert not missing, missing


# ---------------------------------------------------------------- the home page as a working drawing
# The owner's choice of 2026-11-19 (version C, "plan against floor"): the white line is the record and the
# red one is the floor as measured. The situations are picked beside the headline and each one shows its
# drawing, its figure and its door; who the reader is comes next; the thesis and the pillars fold on a phone.
# No script: radio buttons, <details> and the style sheets.

SITUATION_FIGURES = {"a-new-system-goes-live": "USD 64M", "the-inventory-number-is-wrong": "65%",
                     "the-floor-works-around-the-system": "50,000"}
AUDIT_BASE = re.compile(r"Of [\d,]+ delivered orders with a review, [\d,]+ had a review saying the order had "
                        r"not arrived\.")


def home_page(site) -> str:
    root, pages = site
    return read(root, build.find(pages, "index"))


def library_of(text: str) -> str:
    return text.split('<section id="library">', 1)[1].split("</section>", 1)[0]


def states_of(text: str) -> dict[str, str]:
    """The panels of the situations sheet by number: "0" is the one that shows before anything is picked."""
    chunks = section_of(text, "situations").split('<div class="state state-')[1:]
    return {chunk[0]: chunk for chunk in chunks}


def words_of(markup: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", markup)).split())


def test_the_site_is_set_in_plex(site):
    """One sans and one mono, both IBM Plex (SIL Open Font License). The two earlier files stay on disk for
    the radar page, which loads them itself; no style sheet of the site names them."""
    root, _ = site
    assert build.FONT_FILES == ("ibm-plex-sans-latin-variable.woff2", "ibm-plex-mono-latin-400.woff2")
    sheets = style_sheets(root)
    for name, css in sheets.items():
        assert "Archivo" not in css and "JetBrains" not in css, name
        assert "font-stretch" not in css, name   # Plex has no width axis: a width asked of it is dead code
    assert '"IBM Plex Sans"' in sheets["style.css"] and '"IBM Plex Mono"' in sheets["style.css"]


def test_the_browser_bar_and_the_404_page_take_the_page_colour(site):
    root, pages = site
    ground = re.search(r"--ground:\s*(#[0-9a-f]{6})", style_sheets(root)["style.css"]).group(1)
    assert ground == "#0a1626"   # the blueprint ground
    for page in pages:
        assert f'<meta name="theme-color" content="{ground}">' in read(root, page), page.slug
    assert f"background:{ground}" in build.not_found_html()


def test_the_hero_stands_alone_and_the_situations_sheet_follows_it(site):
    text = home_page(site)
    hero = section_of(text, "hero")
    assert 'id="situations"' not in hero and "<svg" not in hero and "<input" not in hero
    assert text.index('id="hero"') < text.index('id="situations"') < text.index('id="industries"')


def test_the_situations_are_picked_with_radio_buttons_and_css(site):
    """Three radio buttons, none picked when the page opens, each named by the door it stands for. The style
    sheet shows the panel of the picked one and, until then, the drawing of the gap."""
    root, pages = site
    text = home_page(site)
    sheet = section_of(text, "situations")
    picks = re.findall(r'<input class="pick" type="radio" name="situation" id="pick-(\d)"([^>]*)>', sheet)
    assert [number for number, _ in picks] == ["1", "2", "3"]
    assert not [rest for _, rest in picks if "checked" in rest]
    for number, rest in picks:
        assert f'aria-labelledby="pick-l{number}"' in rest, number
    labels = re.findall(r'<label id="pick-l(\d)" for="pick-(\d)">(.*?)</label>', sheet)
    assert [(own, target) for own, target, _ in labels] == [("1", "1"), ("2", "2"), ("3", "3")]
    assert [html.unescape(words) for _, _, words in labels] == [page.door for page in landings(pages, "situation")]
    assert sorted(states_of(text)) == ["0", "1", "2", "3"]
    css = style_sheets(root)["home.css"]
    assert ".pick:checked ~ .states .state-0" in css          # the drawing of the gap gives way to a pick
    for number in "123":
        assert f"#pick-{number}:checked ~ .states .state-{number}" in css, number
        assert f'#pick-{number}:checked ~ .picks label[for="pick-{number}"]' in css, number
        assert f'#pick-{number}:focus-visible ~ .picks label[for="pick-{number}"]' in css, number


def test_each_situation_shows_its_drawing_its_figure_and_its_door(site):
    root, pages = site
    states = states_of(home_page(site))
    figures = {figure.number: figure for figure in build.HOME_FIGURES}
    assert states["0"].count("<svg") == 1 and 'class="door"' not in states["0"]
    for number, page in enumerate(landings(pages, "situation"), 1):
        state, figure = states[str(number)], figures[SITUATION_FIGURES[page.slug]]
        assert state.count("<svg") == 1 and 'role="img"' in state, page.slug
        assert f'<a class="door" href="{page.slug}/">' in state, page.slug
        for piece in (figure.grade, figure.number, figure.caption, figure.label):
            assert build.esc(piece) in state, (page.slug, piece)
        assert f'href="{build.find(pages, figure.slug).path}"' in state, page.slug


def test_a_drawing_that_is_not_to_scale_says_so(site):
    """Three drawings are schematic and say so; the one cut at the 65% of the study says its lengths are to scale."""
    states = states_of(home_page(site))
    notes = {number: re.findall(r'<text class="note"[^>]*>(.*?)</text>', state) for number, state in states.items()}
    assert notes == {"0": ["not to scale"], "1": ["not to scale"], "2": ["lengths to scale"], "3": ["not to scale"]}


def test_the_inventory_drawing_is_cut_at_the_share_the_study_found():
    import drawings
    left, right = drawings.RECORD_SPAN
    cut = drawings.leaves_the_record_at(0.65)
    assert cut == left + round(0.35 * (right - left))        # 35% of the line matches the record, 65% does not
    assert f"M{left} 90H{cut}V" in drawings.inventory(0.65)


def test_who_you_are_comes_with_the_hiring_door_and_the_best_fit(site):
    """The doors by kind of reader and by floor, the door for whoever is hiring, and who the work fits best:
    the last two in the words of the pages they come from, so that the home page cannot drift from them."""
    root, pages = site
    readers = section_of(home_page(site), "industries")
    for group in ("buyer", "floor"):
        for page in landings(pages, group):
            assert f'<a class="door" href="{page.slug}/">' in readers, page.slug
    author = read(root, build.find(pages, build.AUTHOR_SLUG))
    title, line = re.search(r'<h2 id="if-you-are-hiring">(.*?)</h2>\s*<p>(.*?)</p>', author, re.S).groups()
    door = re.search(rf'<a class="door" href="{build.AUTHOR_SLUG}/#if-you-are-hiring">'
                     r'<span class="door-t">(.*?)</span><span class="door-d">(.*?)</span></a>', readers)
    assert door, "the hiring door is missing"
    assert door.group(1) == title and door.group(2) == line.rstrip(":") + "."
    engagements = read(root, build.find(pages, "engagements"))
    best_fit = re.search(r"Best fit</h2>\s*<p>(.*?)</p>", engagements, re.S).group(1)
    assert f'<p class="fit"><span class="tag">Best fit</span> {best_fit}</p>' in readers


def test_the_claims_are_drawn_on_both_sides_of_the_delivery_day(site):
    root, pages = site
    proof = section_of(home_page(site), "proof")
    late, flag, rest = (count for _, _, count in build.CLAIMS_TRIAGE)
    rects = re.findall(r'<rect class="seg-(\w+)" x="(\d+)" y="0" width="(\d+)"', proof)
    assert [key for key, _, _ in rects] == [key for key, _, _ in build.CLAIMS_TRIAGE]
    assert [int(width) for _, _, width in rects] == [late, flag, rest]     # one unit of width for each claim
    assert [int(x) for _, x, _ in rects] == [0, late, late + flag]
    words = words_of(proof)
    assert f"{late:,} written on or before the delivery day" in words
    assert f"{flag + rest:,} written after it" in words
    assert "Lengths to scale." in words
    base = AUDIT_BASE.search(main_text(read(root, build.find(pages, "not-received-but-delivered"))))
    assert base and base.group(0) in words   # the base of the 57%, in the audit's own sentence


def test_the_thesis_and_the_pillars_fold_on_a_phone_and_stand_open_on_a_wide_screen(site):
    root, _ = site
    text = home_page(site)
    assert text.count('<details class="fold home-thesis">') == 1
    assert text.count('<details class="fold pillar">') == 4
    css = style_sheets(root)["home.css"]
    forced = css.index(".fold::details-content { content-visibility: visible; }")
    assert css[:forced].rsplit("@media", 1)[1].split("{", 1)[0].strip() == "(min-width: 48rem)"
    assert "@supports selector(::details-content)" in css[:forced]
    visible = main_text(text)
    for phrase in ("The record was already wrong.", "Nobody owns it after go-live.", "How I work", "Working terms"):
        assert phrase in visible, phrase


def test_the_field_notes_are_the_shelf_of_the_author_page(site):
    """The home page shows the field notes as the author page does: the same shelf, with the cover of each note,
    what it is about, the groups by reader and the filter (the owner's choice of 2026-11-19, after seeing both
    this and a plain table). One layout of the notes, and no second one beside it."""
    root, pages = site
    library = library_of(home_page(site))
    assert shelf.shelf(pages, 0) in library
    assert "<table" not in library and 'class="index"' not in library
    for note in build.notes_of(pages):
        assert f'<a class="shelf-name" href="{note.slug}/"><em>{build.esc(note.title)}</em></a>' in library, note.slug
        assert f'>{build.esc(note.about)}</label>' in library, note.slug


def test_half_the_short_answers_fold_on_a_phone(site):
    root, pages = site
    library = library_of(home_page(site))
    questions = build.questions_of(pages)
    folded = library.split('<details class="fold fold-quiet">', 1)[1]
    assert folded.count("<details>") == len(questions) // 2
    summary = re.search(r"<summary>(.*?)</summary>", folded).group(1)
    assert summary == f"{COUNT_WORDS[len(questions) // 2].capitalize()} more short answers"


# ---------------------------------------------------------------- the demo, linked from the top of every page
# The owner's decision of 2026-11-23 (option A, the rehearsal only): the platform's rehearsal goes on the site, in
# English, as the page "Narvi Demo". Two requests from other desks, a promotion and a purchase ahead, are answered
# by the engine before anyone commits, and a switch assumes each supplier runs late the way it already has. The
# figures come from the platform's frozen run on a simulated world (demand drawn, not a client's), answered by the
# engine's available-to-promise rule (atp_allocation.quote_atp_order) and purchase rule (decision_paths.compra_paths).
# They live in a register of their own, valid inside the demo and nowhere else. Units and days of cover only: the
# demo prints no money.

DEMO = re.compile(r'<section class="demo"[^>]*>.*?</section>', re.S)
DEMO_FIGURES = {
    "1": "Supplier 1, an invented name in the simulated world",
    "2": "Supplier 2, an invented name; the promotion lasts 2 weeks and starts in 2 weeks (inputs of the scene); "
         "2 weeks late each time, the average delay of a late delivery in the simulated history",
    "3": "late deliveries of Supplier 2 in the simulated history",
    "4": "the promotion starting in 4 weeks, the later start that fits with the delay (engine output)",
    "13": "weeks of sales the buyer wants to buy at once (input of the scene)",
    "15": "late deliveries of Supplier 1 in the simulated history",
    "19.8": "units the promotion asks for on top of normal sales: the 60% lift on the simulated sales of its "
            "2 weeks; with the delay, also what is short (engine output)",
    "21": "lead time of Supplier 1 in days, on the promised date (simulated world)",
    "35": "the same lead time counting the delay: 21 days and 2 weeks",
    "42": "days a new order of the promotion item takes counting the delay (engine output); deliveries of "
          "Supplier 2 in the simulated history",
    "47.4": "units of the promotion item on the shelf today (simulated world)",
    "5.2": "units that take the purchase item up to the healthy ceiling (engine output)",
    "55.2": "units of the path that splits the order into two deliveries (engine output)",
    "60%": "the promotion's lift on sales (input of the scene)",
    "66": "units of normal sales held first, until the promotion ends (engine output)",
    "67": "deliveries of Supplier 1 in the simulated history",
    "86": "days of cover of the purchase item today, counting what is on its way (engine output)",
    "90": "the healthy ceiling in days, the excess threshold of the monitors; cover after buying up to it "
          "(engine output)",
    "100.5": "units of the promotion item on their way that arrive before the start, on the promised date "
             "(simulated world)",
    "110.5": "units of the buyer's play: 13 weeks of simulated sales",
    "131": "days of cover after the path that splits the order (engine output)",
    "177": "days of cover after the buyer's play (engine output)",
    "1006": "code of the purchase item, an invented name in the simulated world",
    "1011": "code of the promotion item, an invented name in the simulated world",
}
DEMO_RULES = ("#demo-delay:checked ~ * .demo-off", "#demo-delay:checked ~ * .demo-on",
              "#demo-delay:checked ~ .demo-scenes .demo-later")


def demo_of(site) -> str:
    root, pages = site
    return DEMO.search(read(root, build.find(pages, "narvi-demo"))).group(0)


def test_the_demo_stands_on_its_own_page_only(site):
    root, pages = site
    for page in pages:
        assert len(DEMO.findall(read(root, page))) == (page.slug == "narvi-demo"), page.slug


def test_the_demo_says_its_world_is_simulated_and_prints_no_money(site):
    words = card_words(demo_of(site))
    for line in ("A simulated world, not any company’s operation.", "A person signs.",
                 "Marketing asks for a promotion", "A buyer wants to buy ahead"):
        assert line in words, line
    assert not FOREIGN_MONEY.search(words) and "USD" not in words
    figures = set(NUMBER.findall(words))
    assert figures == DEMO_FIGURES.keys(), (sorted(figures - DEMO_FIGURES.keys()),
                                            sorted(DEMO_FIGURES.keys() - figures))


def test_the_demo_works_with_css_alone(site):
    """One checkbox switches the supplier's delay on; the style sheet shows the answer the engine gave for it."""
    root, _ = site
    demo = demo_of(site)
    assert not SCRIPT.search(demo)
    assert '<input class="demo-pick" type="checkbox" id="demo-delay">' in demo
    assert '<label class="demo-switch" for="demo-delay">' in demo
    css = style_sheets(root)["style.css"]
    for rule in DEMO_RULES:
        assert rule in css, rule
    classes = {token for value in re.findall(r'class="([^"]+)"', demo) for token in value.split()}
    assert classes and all(token == "demo" or token.startswith("demo-") for token in classes), sorted(classes)


def test_the_delay_turns_the_promotion_and_the_purchase_is_braked_either_way(site):
    """Without the delay the promotion fits; with it, it does not, and a later start does. The purchase is braked
    both ways: the delay moves its lead time, not its answer."""
    promotion, purchase = demo_of(site).split('<div class="demo-scene">')[1:3]
    assert '<span class="demo-off"><span class="demo-mark demo-fits">It fits</span>' in promotion
    assert '<span class="demo-on"><span class="demo-mark demo-short">It does not fit</span>' in promotion
    assert '<li class="demo-path demo-later">' in promotion
    verdict = re.search(r'<p class="demo-verdict">(.*?)</p>', purchase, re.S).group(1)
    assert verdict.startswith('<span class="demo-mark demo-short">Brake</span>')
    assert "demo-off" not in verdict and "demo-on" not in verdict
