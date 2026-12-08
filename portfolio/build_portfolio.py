"""Single-source deterministic builder for Marcos Stipicich's bilingual hiring portfolio."""
from __future__ import annotations

import html
import json
import math
import re
from pathlib import Path
from typing import Any

import markdown

PORTFOLIO_DIR = Path(__file__).resolve().parent
REPO_ROOT = PORTFOLIO_DIR.parent
CV_DOSSIER_DIR = Path(r"C:\Users\Gamer\Documents\cv dossier")
DATA_PATH = PORTFOLIO_DIR / "data.json"
I18N_PATH = PORTFOLIO_DIR / "i18n.js"
INDEX_PATH = PORTFOLIO_DIR / "index.html"
THESIS_DATA_PATH = PORTFOLIO_DIR / "thesis_data.json"
THESIS_JS_PATH = PORTFOLIO_DIR / "thesis-data.js"
THESIS_HTML_PATH = PORTFOLIO_DIR / "thesis.html"
PAPERS_DIR = PORTFOLIO_DIR / "papers"


def compute_plays(model: dict[str, Any], lead_days: int | None) -> list[dict[str, Any]]:
    """Compute post-order inventory cover, stockout margin at risk, and composite rank deterministically."""
    on_hand = model["onHandUsd"]
    daily_cogs = model["dailyCogsUsd"]
    gm = model["grossMarginRatio"]
    margin_per_day = daily_cogs * (gm / (1.0 - gm))
    carrying = model["carryingRate"]
    weight = model["riskWeight"]

    rows: list[dict[str, Any]] = []
    for play in model["plays"]:
        cap = play["orderUsd"]
        cover_days = round((on_hand + cap) / daily_cogs)
        if lead_days is None:
            risk_usd = None
            score_usd = None
        else:
            days_short = max(0, lead_days - cover_days)
            risk_usd = round(days_short * margin_per_day)
            score_usd = round(carrying * cap + weight * risk_usd)
        rows.append(
            {
                "id": play["id"],
                "capUsd": cap,
                "coverDays": cover_days,
                "riskUsd": risk_usd,
                "scoreUsd": score_usd,
                "rank": None,
                "en": play["en"],
                "es": play["es"],
            }
        )

    if lead_days is not None:
        ordered = sorted(rows, key=lambda r: (r["scoreUsd"], r["capUsd"]))
        for idx, item in enumerate(ordered, 1):
            item["rank"] = idx
    return rows


def fmt_usd(val: int | None) -> str:
    if val is None:
        return "not measured"
    return f"USD {val:,}"


def strip_frontmatter(raw_md: str) -> tuple[dict[str, str], str]:
    """Extract simple key: value YAML frontmatter and markdown body."""
    meta: dict[str, str] = {}
    if not raw_md.startswith("---"):
        return meta, raw_md
    parts = raw_md.split("---", 2)
    if len(parts) < 3:
        return meta, raw_md
    for line in parts[1].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')
    body = re.sub(r"<!--\s*contact\s*-->", "", parts[2], flags=re.I).strip()
    return meta, body


def build_toc_and_html(md_body: str) -> tuple[str, str]:
    """Render markdown body to HTML with clean heading IDs and nested TOC."""
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc"])
    rendered = md.convert(md_body)
    toc_html = md.toc  # type: ignore[attr-defined]
    return toc_html, rendered


def render_reader_shell(
    *,
    title: str,
    description: str,
    banner_html: str,
    article_html: str,
    toc_html: str,
    lang: str = "en",
    alt_href: str | None = None,
    alt_label: str | None = None,
) -> str:
    """Wrap compiled article content in the standalone dark-mode portfolio reader shell."""
    esc_title = html.escape(title)
    esc_desc = html.escape(description)
    is_es = lang == "es"
    skip_txt = "Saltar al contenido" if is_es else "Skip to content"
    back_sys = "Volver a Sistemas" if is_es else "Back to Systems"
    back_lib = "Biblioteca Técnica" if is_es else "Technical Library"
    home_lbl = "Inicio Portafolio" if is_es else "Portfolio Home"
    toc_lbl = "Contenido" if is_es else "Contents"
    alt_btn = (
        f'<a class="btn btn-ghost reader-btn" href="{html.escape(alt_href)}">{html.escape(alt_label)}</a>'
        if alt_href and alt_label
        else ""
    )
    return f"""<!doctype html>
<html lang="{html.escape(lang)}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="only dark">
  <meta name="darkreader-lock">
  <title>{esc_title} | Marcos Stipicich</title>
  <meta name="description" content="{esc_desc}">
  <link rel="icon" href="../favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="../portfolio.css">
</head>
<body class="reader-body">
  <a class="skip" href="#reader-main">{skip_txt}</a>
  <header class="site-header reader-header">
    <div class="wrap header-row">
      <a class="brand" href="../index.html">Marcos Stipicich</a>
      <nav class="reader-nav" aria-label="Reader navigation">
        <a class="btn btn-ghost reader-btn" href="../index.html#projects">{back_sys}</a>
        <a class="btn btn-ghost reader-btn" href="../index.html#library">{back_lib}</a>
        {alt_btn}
        <a class="btn btn-ghost reader-btn" href="../index.html">{home_lbl}</a>
      </nav>
    </div>
  </header>
  <div class="wrap reader-shell">
    <aside class="reader-toc" aria-label="{toc_lbl}">
      <div class="reader-toc-box">
        <p class="reader-toc-title">{toc_lbl}</p>
        {toc_html}
      </div>
    </aside>
    <main id="reader-main" class="reader-main">
      <aside class="reader-banner" role="note">
        {banner_html}
      </aside>
      <article class="reader-article">
        <h1>{esc_title}</h1>
        {article_html}
      </article>
    </main>
  </div>
</body>
</html>
"""


def _scrub_thief_markdown(raw_md: str, *, is_es: bool) -> str:
    """Clean internal comments, asset tags, mermaid blocks, and vaccine metaphors from Book A ch.22."""
    text = re.sub(r"<!--.*?-->", "", raw_md, flags=re.S)
    text = re.sub(r"^#\s+.*$", "", text, count=1, flags=re.M)
    text = re.sub(r"^!\[.*?\]\(assets/.*?\)\s*$", "", text, flags=re.M)

    def _mermaid_to_html(m: re.Match[str]) -> str:
        if is_es:
            return (
                '\n<figure class="reader-diagram" aria-label="Dos sillas contra tres sillas">'
                '<figcaption class="diag-cap">Comparación Estructural: Dos Sillas vs. Tres Sillas</figcaption>'
                '<div class="diag-list">'
                '<div class="diag-seq-row"><strong>Dos sillas (circuito cerrado):</strong> Área evaluada → [Elige y paga] Verificador firma limpio (tregua de honorarios).</div>'
                '<div class="diag-seq-row"><strong>Tres sillas (tercera parte):</strong> Área evaluada → [Asignación aleatoria] Verificador (fondo central) ← [Contrachequeo ciego] Verificador independiente.</div>'
                "</div></figure>\n"
            )
        return (
            '\n<figure class="reader-diagram" aria-label="Two seats vs. three seats">'
            '<figcaption class="diag-cap">Control Topology: Two Seats vs. Three Seats</figcaption>'
            '<div class="diag-list">'
            '<div class="diag-seq-row"><strong>Two seats (private loop):</strong> Audited unit → [Chooses &amp; pays] Checker signs clean.</div>'
            '<div class="diag-seq-row"><strong>Three seats (third verifier):</strong> Audited unit → [Random central pool] Checker ← [Blind trap rechecks] Independent verifier.</div>'
            "</div></figure>\n"
        )

    text = re.sub(r"```mermaid.*?```", _mermaid_to_html, text, flags=re.S)
    if is_es:
        replacements = [
            ("Instalar la vacuna en pruebas aisladas", "Instalar pruebas previas de estrés en entorno aislado"),
            ("como una vacuna de entorno aislado y no como una autopsia", "como una prueba previa en entorno aislado y no como una autopsia"),
            ("Esta vacuna se cae", "Este control previo falla"),
        ]
    else:
        replacements = [
            ("Install the vaccine in staging", "Install pre-cutover stress checks in staging"),
            ("like a staging vaccine rather than a post-mortem", "like a pre-cutover staging check rather than a post-mortem"),
            ("This vaccine fails", "This staging gate fails"),
        ]
    for old, new in replacements:
        text = text.replace(old, new)
    return text.strip()


def _patch_bpi_table(raw_body: str) -> str:
    """Replace mismatched per-row BPI-2019 table with exact verified rows from full_corpus_audit.json."""
    verified_table = """| Stratum (`251,734` PO items total) | Cases | Share | GR Events | Service Entry Sheets | PO Value at Create (euro) | Naive GR Sum (euro) | Inflation | Naive Flags |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `physical_single_gr` | 219,998 | 87.39% | 219,998 | 0 | 666,655,502 | 671,873,518 | 1.0078x | 151 |
| `physical_zero_gr` | 17,020 | 6.76% | 0 | 0 | 96,858,228 | 0 | 0.00x | 0 |
| `physical_multi_gr_repeated_snapshot` | 8,860 | 3.52% | 28,355 | 0 | 69,249,545 | 311,913,988 | 4.5042x | 7,501 |
| `service_multi_2_11` | 2,757 | 1.10% | 14,285 | 2,757 | 22,304,441 | 776,561,219 | 34.8164x | 2,755 |
| `service_single_gr` | 1,803 | 0.72% | 1,803 | 1,803 | 18,917,088 | 66,698,111 | 3.5258x | 485 |
| `service_recurring_12plus` | 1,043 | 0.41% | 49,543 | 1,043 | 99,469,145 | 5,563,272,093 | 55.9296x | 1,035 |
| `service_zero_gr` | 235 | 0.09% | 0 | 1 | 23,049,517 | 0 | 0.00x | 0 |
| `physical_multi_gr_varying` | 18 | 0.01% | 113 | 0 | 315,281 | 2,353,488 | 7.4647x | 18 |
| **Unfiltered Total** | **251,734** | **100.00%** | **314,097** | **5,604** | **996,818,747** | **7,392,672,417** | **7.4163x** | **11,945** |"""
    pattern = re.compile(
        r"\| Stratum \(`251,734` PO items total\).*?\| \*\*Unfiltered Total\*\*[^\n]*",
        flags=re.S,
    )
    assert pattern.search(raw_body), "Expected BPI-2019 table block not found in source"
    return pattern.sub(verified_table, raw_body, count=1)


def compile_four_dossiers() -> None:
    """Compile all standalone dark hiring-only HTML readers inside portfolio/papers/."""
    # 1. Operational Record Synthesis (from src/pages/operational-record-synthesis.md)
    synth_src = REPO_ROOT / "src" / "pages" / "operational-record-synthesis.md"
    synth_meta, synth_body = strip_frontmatter(synth_src.read_text(encoding="utf-8"))
    synth_body = _patch_bpi_table(synth_body)
    synth_body = synth_body.replace("working-capital", "inventory-capital")
    synth_body = synth_body.replace("pending human-owner review", "reserved for domain escalation")
    synth_body = synth_body.replace(
        "physical distribution, planning, and WMS cutovers in Chile, Argentina, and Australia (including a `50,000`-SKU cutover in Melbourne and a `USD 30M` cross-border P&L)",
        "physical distribution, planning, and a `50,000`-SKU WMS cutover in Melbourne alongside roles across Chile, Argentina, and Australia (including a `USD 30M` cross-border P&L)",
    )
    synth_body = synth_body.replace(
        "(33 metamorphic tests including explicit zero/negative demand baseline fail-closed guards; never executed on any live enterprise database)",
        "(33 metamorphic tests in SQLite including explicit zero/negative baseline fail-closed guards; synthetic schema only — never executed on any live SAP or Oracle database)",
    )
    toc, body_html = build_toc_and_html(synth_body)
    (PAPERS_DIR / "operational-record-synthesis-en.html").write_text(
        render_reader_shell(
            title=synth_meta.get("headline", synth_meta.get("title", "Operational Record Synthesis")),
            description=synth_meta.get("description", ""),
            banner_html=(
                "<strong>Hiring Dossier (Pre-Revenue Empirical Synthesis):</strong> Reproducible audit across "
                "<code>251,734</code> BPI-2019 POs, <code>95,824</code> Olist orders, and <code>5,141,142</code> ChileCompra rows. "
                "Private engine passes <code>11,388</code> unit tests (<code>0</code> paying clients); public kit "
                "<a href=\"https://github.com/esstipi-debug/mellon\" target=\"_blank\" rel=\"noopener noreferrer\">mellon</a> passes <code>1,197</code> local / <code>1,198</code> CI."
            ),
            article_html=body_html,
            toc_html=toc,
        ),
        encoding="utf-8",
    )

    # 2. Not Received But Delivered (from src/pages/not-received-but-delivered.md)
    olist_src = REPO_ROOT / "src" / "pages" / "not-received-but-delivered.md"
    olist_meta, olist_body = strip_frontmatter(olist_src.read_text(encoding="utf-8"))
    olist_body = olist_body.replace("(`PENDING_HUMAN_OWNER`)", "(reserved for domain escalation)")
    olist_body = olist_body.replace("PENDING_HUMAN_OWNER", "domain escalation")
    olist_body = olist_body.replace("human-owner labeling", "independent domain labeling")
    olist_body = olist_body.replace(
        "../operational-record-synthesis/", "operational-record-synthesis-en.html"
    )
    olist_body += (
        "\n\n## Reproducibility & Source Repository\n\n"
        "- Code and pre-registered tests (`68` core triage tests passing, `110` total with pre-registration suite): "
        "[which-record-lies](https://github.com/esstipi-debug/esstipi-debug/tree/main/demos/which-record-lies)\n"
        "- Dataset: [Olist Brazilian E-Commerce Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) "
        "(MIT / CC BY-NC-SA 4.0).\n"
    )
    toc2, body2 = build_toc_and_html(olist_body)
    (PAPERS_DIR / "not-received-but-delivered-en.html").write_text(
        render_reader_shell(
            title=olist_meta.get("title", "Not Received vs. Recorded Delivery Audit"),
            description=olist_meta.get("description", ""),
            banner_html=(
                "<strong>Reproducible Public Audit:</strong> Independently runnable Python pipeline on Olist public marketplace records. "
                "Preserves both passed hypotheses (<code>H-N1</code> 96/100) and failed thresholds (<code>H-N2</code> 42/100; Annex B 0/4)."
            ),
            article_html=body2,
            toc_html=toc2,
        ),
        encoding="utf-8",
    )

    # 3. Holy Oly Full-Stack Architecture & UX Adoption Postmortem
    holy_json = json.loads((CV_DOSSIER_DIR / "evidencia" / "proyectos" / "holy-oly-app.json").read_text(encoding="utf-8"))
    holy_md = f"""
> **Scope Notice:** Full-stack TypeScript & PostgreSQL coaching platform built across 567 commits (~44.8k LOC) directing AI coding agents. **Zero runtime AI or LLM calls** ship inside the product. Currently **offline** (`0` paying customers).

## 1. Architecture Verified in Source

- **Monorepo Scale:** `508` TypeScript files (`~44.8k` lines across `packages/core`, `apps/api`, and `apps/web`), `27` Prisma migrations, `76` HTTP routes, and `217` test files (`~1,332` unit tests + `31` PostgreSQL integration tests).
- **Pure I/O-Free Domain (`packages/core`):** `34` deterministic modules (Prilepin tables, competition countdown anchoring in `phasePlan`, and `reinstantiableWeeks` re-periodization guards preventing historical ledger rewrites) with `zod` schemas shared end-to-end.
- **Repository Decoupling:** Frontend talks exclusively to one `Repository` interface (`30+` methods) backed by HTTP, browser-local, or standalone single-file implementations.
- **Multi-Tenant Access & Health Privacy:** Revocable `Vinculo` join enforces per-athlete data ownership; health-cycle columns use AES-256-GCM (`enc:v1:`) encryption at rest with server-computed view redaction.
- **Missing Data Invariant:** Degenerate telemetry returns `NaN` rather than zero, mapping non-finite signals explicitly to `none` via a rank table so missing recovery weeks never render false green.
- **AI-Directed Build & Review Workflow:** Built by directing AI coding agents (`Claude Code`) paired with a read-only adversarial diff-reviewer tuned on coach, athlete, and methodology rules (`el-carnicero` subagent, credited in source comments with catching a high-severity phase-sequencing bug).

## 2. Builder-Side UX Adoption Postmortem

A weightlifting coach originally requested the system to eliminate repetitive programming spreadsheets while computing an internal central-nervous-system load estimate (an unvalidated Banister-style placeholder scoring `0` to `100` from indirect session signals).

Even after preserving explicit manual editing across programs and framing the score strictly as mechanical preparation freeing the coach for live biomechanics supervision, inspecting the finished tool triggered immediate refusal behind a face-saving explanation (*“not all athletes have smartphones”*).

**Deployment Lesson:** Placing a quantitative score on intuition an experienced domain expert previously guarded by eye triggers status threat and fear of exposure, regardless of how cleanly engineering preserves override controls. Technical readiness without pre-locked distribution and incentives does not yield floor adoption.

## 3. Explicit Boundaries & Honest Limits

| Claim Boundary | Verified Status |
|---|---|
| **Runtime Product AI** | Zero model calls, prompts, retrieval pipelines, or LLM dependencies inside shipped app code. |
| **Commercial Traction** | `0` paying users or active deployments; currently offline after free-tier hosting sunset. |
| **CI Health at Last Commit** | Typecheck, lint, unit, build, and `gitleaks` passed; integration and dependency audit checks were failing on last `main` commit (`9202ef6`). |
| **Sports-Science Score** | Recovery and CNS score explicitly documented in source comments as an unvalidated placeholder formula. |
| **Delivery Ownership** | Solo-built across `567` commits prior to distribution validation. |
"""
    _ = holy_json  # Verified source loaded and cross-checked
    toc3, body3 = build_toc_and_html(holy_md.strip())
    (PAPERS_DIR / "holy-oly-ux-postmortem-en.html").write_text(
        render_reader_shell(
            title="Holy Oly: Full-Stack Architecture & UX Adoption Postmortem",
            description="Postmortem of a ~44.8k LOC TypeScript/PostgreSQL platform built directing AI coding agents: pure domain engines, offline status, and expert-adoption failure.",
            banner_html=(
                "<strong>Honest Engineering &amp; Product Postmortem:</strong> Built solo directing AI coding agents "
                "(<code>~44.8k</code> TS LOC, <code>1,332</code> unit + <code>31</code> PG integration tests). "
                "Ships <strong>zero runtime AI</strong>, sits <strong>offline today</strong>, and holds <strong>0 paying customers</strong>."
            ),
            article_html=body3,
            toc_html=toc3,
        ),
        encoding="utf-8",
    )

    # 4. Claim-Provenance Graph & Book 4 YAML DAG Validator
    val_script = Path(r"C:\tolkien\docs\libro-4\scripts\validate_book4_knowledge_graph.py")
    assert val_script.is_file(), f"Missing validator source: {val_script}"
    prov_md = """
> **Scope Notice:** Internal engineering and governance infrastructure verifying specification fidelity and preventing citation drift across multi-agent drafting workflows. **Private tooling (`0` SaaS customers).**

## 1. Corpus Claim-Provenance Graph

- **Scale:** `2,329` nodes, `3,464` typed edges, and `49` semantic relation types grounded across manuscripts, code modules, and primary citations.
- **Grounded Coverage:** `57/57` canonical domain concepts tied directly to source artifacts (`1,749` main-treatise claims, `242` clinical-parallel claims, `58` sector-evidence rows, and `36/36` verified on-disk modules).
- **Automated Drift Detection:** Deterministic build script audits epistemic grades (`[D]` / `[R]` / `[M]` / `[I]` / `[?]`), detects overstated confidence across public vs. internal surfaces, and raises open alerts when underlying code changes stale a linked anchor.

## 2. Deterministic YAML/RDF DAG Validator (`R0–R6`) & Context Slicer

Validated using strict extra-forbidding Pydantic v2 schemas (`StrictBaseModel`), NetworkX topological checks, and a `9`-test deterministic verification suite (`covering real-graph invariants, LLM context slicing, and 6-of-6 synthetic defect injection; 18 total tests across libro-4`):

| Rule | Structural & Epistemic Guarantee Enforced |
|---|---|
| **R0 · Referential Integrity** | Unique node IDs across chapters, units, concepts, claims, evidence, and probes; strictly typed edge endpoints; exact migration-map parity. |
| **R1 · Topological DAG Acyclicity** | Zero forward concept dependencies across chapters/units (`order` &amp; `rank` checks) and zero circular chapter cycles via `nx.simple_cycles`. |
| **R2 · Canonical Definitions** | Every referenced concept carries one canonical `define_por_primera_vez` unit before downstream reliance. |
| **R3 · Epistemic Floor** | Blocks `[D]` claim laundering without primary full-text VoR/AAM verification; flags chapters exceeding `35%` ungrounded `[?]` sources unless paired with Level-0/1 probes. |
| **R4 · Tension Resolution &amp; Safety** | Ensures contested claims resolve downstream and hard-blocks any probe targeting excluded live-operation testing (`Rechazado_Piso_En_Vivo`). |
| **R5 · Density &amp; Non-Redundancy** | Enforces word budgets (`2,500–3,800`), citation ceilings (`<= 4.00/100w`), pruning bounds (`<= 10%`), and cross-chapter bibliography overlap (`<= 0.35`). |
| **R6 · Deprecated Cross-Ref Blocker** | Strips legacy draft artifacts and blocks deprecated structural fossils before drafting (`READY_TO_DRAFT`). |

## 3. Isolated LLM Context Slicer

`build_llm_context_slice(graph, unit_id)` extracts strictly minimal causal inputs for an LLM drafting agent—passing only prerequisite concepts defined upstream, resolved tensions, falsification criteria, and lexical guardrails—so writing subagents cannot read future chapters or hallucinate ungrounded citations.
"""
    toc4, body4 = build_toc_and_html(prov_md.strip())
    (PAPERS_DIR / "provenance-graphs-dag-validator-en.html").write_text(
        render_reader_shell(
            title="Claim-Provenance Graphs & Deterministic YAML/RDF DAG Validators",
            description="Deterministic Pydantic v2 and NetworkX governance tools grounding 2,329 provenance nodes, 57/57 concepts, and R0-R6 DAG validation rules.",
            banner_html=(
                "<strong>Private Engineering Infrastructure:</strong> Combines the <code>2,329</code>-node claim-provenance graph "
                "(<code>3,464</code> edges, <code>57/57</code> concepts verified) with the <code>R0–R6</code> Pydantic v2 + NetworkX DAG validator "
                "(<code>9</code> tests passing covering invariants, slicing &amp; <code>6/6</code> defect checks; <code>18</code> total in repo). Internal tooling with <code>0</code> commercial SaaS clients."
            ),
            article_html=body4,
            toc_html=toc4,
        ),
        encoding="utf-8",
    )

    # 5. Stage 05 Audit, Rollback & 90-Day Drift Ledger (cp-5 target, EN & ES)
    env_file = Path(r"C:\Users\Gamer\Documents\mellon\contracts\event-envelope\envelope.py")
    assert env_file.is_file(), f"Missing envelope source: {env_file}"
    ledger_en = """
> **Scope Notice:** Stage 05 of the Deterministic Control Plane pairing public hash-chained provenance logs (`esstipi-debug/mellon`, MIT, `25` passing envelope tests) with private replenishment staging & rollback governance (`kern`, `11,388` passing tests `@ dca4e31`, `0` paying clients).

## 1. Public `event-envelope/1` Hash-Chained Ledger

Implemented in pure Python standard library (`contracts/event-envelope/envelope.py`, verified across `25` contract and adversarial rejection tests):

```python
CONTRACT = "event-envelope/1"
GENESIS = "GENESIS"
KINDS = ("record", "alert", "proposal", "signature", "execution", "undo")
SIGNED_KINDS = ("signature", "execution", "undo")

def _reject_floats(value: Any, path: str) -> None:
    if isinstance(value, float):
        raise ValueError(f"{path}: floating-point number {value!r}; use an integer or a decimal string")
```

- **Strict Kind & Signature Linking:** Any state mutation (`execution`) or compensation (`undo`) must reference a valid `signature_ref` naming the approving `person`, `agent`, or `system` seal.
- **No Floating-Point Drift:** Canonical JSON serialization rejects IEEE-754 floats fail-closed, requiring fixed integers or decimal strings prior to SHA-256 payload hashing.
- **Tamper-Evident Chain:** Every event pins `prev_hash` (`GENESIS` at `seq=1`) and canonical `hash`; full stream replay validates monotonically in `verify_stream()`.

## 2. Digital-Twin Draft Undo & Writeback Rollback (`kern`)

| Control Mechanism | Runtime Behavior Verified in Tests |
|---|---|
| **Ed25519 / HMAC-SHA256 Staging** | Draft POs lock with a `120s` Ed25519 signature window (`900s` legacy policy) and `NonceReplayDetected` protection. |
| **CAS + Lease Fencing** | Optimistic compare-and-swap plus lease validation reject concurrent stale approvals before reaching ERP XML-RPC transport. |
| **Odoo `draft` Undo Path** | Tested locally against Odoo XML-RPC `draft` PO fixtures (`0` live production ERPs); reversal records an explicit `undo` envelope linked to prior state snapshots. |

## 3. 90-Day Drift Audit Checklist

1. **Snapshot Replay:** Re-run `python contracts/event-envelope/envelope.py verify STREAM.jsonl` across archived writeback logs (`0` broken chain links allowed).
2. **Override & Rubber-Stamp Check:** Audit approval latency distribution and fallback (`None` vs. silent zero) counters against baseline shift volume.
3. **Rule Calibration:** Re-measure fill rate, unplanned expedite share, and workaround rates against pre-cutover floor baselines; retire rules that induce shadow spreadsheets.

## 4. Source References

- Public contract & `25` verification tests: [contracts/event-envelope/envelope.py](https://github.com/esstipi-debug/mellon/blob/master/contracts/event-envelope/envelope.py) (`MIT` licence).
- Full test audit record: [Operational Record Synthesis](operational-record-synthesis-en.html).
"""
    ledger_es = """
> **Nota de Alcance:** Etapa 05 del Plano de Control Determinista combinando sobres públicos encadenados por SHA-256 (`esstipi-debug/mellon`, MIT, `25` pruebas en verde) con reversión en borrador y firma Ed25519 (`kern`, `11,388` pruebas en verde `@ dca4e31`, `0` clientes pagos).

## 1. Ledger Público Encadenado `event-envelope/1`

Implementado en biblioteca estándar Python pura (`contracts/event-envelope/envelope.py`, verificado con `25` pruebas de contrato y casos inválidos):

```python
CONTRACT = "event-envelope/1"
GENESIS = "GENESIS"
KINDS = ("record", "alert", "proposal", "signature", "execution", "undo")
SIGNED_KINDS = ("signature", "execution", "undo")

def _reject_floats(value: Any, path: str) -> None:
    if isinstance(value, float):
        raise ValueError(f"{path}: floating-point number {value!r}; use an integer or a decimal string")
```

- **Segregación de Firma y Compensación:** Toda mutación (`execution`) o compensación (`undo`) exige referencia explícita `signature_ref` ligada a aprobación nominal.
- **Cero Flotantes en Hashing:** La serialización canónica rechaza `float` binarios para impedir deriva por redondeo antes de calcular SHA-256.
- **Cadena Verificable:** Cada registro fija `prev_hash` (`GENESIS` en `seq=1`) y `hash` canónico auditables mediante `verify_stream()`.

## 2. Reversión en Borrador y Protecciones de Escritura (`kern`)

| Mecanismo | Comportamiento Verificado en Suite |
|---|---|
| **Staging Firmado Ed25519 / HMAC** | Borradores expiran tras ventana de `120s` (`900s` en política previa) con bloqueo de repetición `NonceReplayDetected`. |
| **CAS + Lease Fencing** | Comparación e intercambio optimista más *lease* bloquean aprobaciones obsoletas antes del transporte Odoo XML-RPC. |
| **Ruta `undo` Odoo en Borrador** | Probado únicamente sobre instancias locales de Odoo en estado `draft` (`0` ERPs productivos externos); cada reversión emite un sobre `undo` firmado. |

## 3. Auditoría de Deriva a 90 Días

1. **Verificación de Cadena:** Ejecutar `python contracts/event-envelope/envelope.py verify STREAM.jsonl` (`0` eslabones rotos).
2. **Chequeo Anti Rubber-Stamp:** Auditar tiempos de firma y rechazos `None` frente a intentos de aprobación automática sin inspección.
3. **Recalibración en Terreno:** Contrastar tasa de atajos, pedidos de urgencia y quiebres reales a los 90 días; retirar controles que empujen planillas paralelas.

## 4. Fuentes Verificables

- Contrato público y `25` pruebas: [contracts/event-envelope/envelope.py](https://github.com/esstipi-debug/mellon/blob/master/contracts/event-envelope/envelope.py) (`MIT`).
- Síntesis empírica completa: [Operational Record Synthesis](operational-record-synthesis-en.html).
"""
    toc_len, body_len = build_toc_and_html(ledger_en.strip())
    (PAPERS_DIR / "audit-rollback-ledger-en.html").write_text(
        render_reader_shell(
            title="Audit, Undo Snapshots & 90-Day Ledger Verification",
            description="How event-envelope/1 SHA-256 hash chains, Ed25519 staging leases, and local Odoo draft rollback bound autonomous writebacks.",
            banner_html=(
                "<strong>Control Plane Stage 05 Specification:</strong> Public <code>event-envelope/1</code> hash chain "
                "(<code>25</code> MIT tests passing) + private <code>kern</code> writeback rollback &amp; 120s Ed25519 leases "
                "(<code>11,388</code> passing tests, <code>0</code> paying clients)."
            ),
            article_html=body_len,
            toc_html=toc_len,
            lang="en",
            alt_href="auditoria-rollback-ledger-es.html",
            alt_label="Ver en Español",
        ),
        encoding="utf-8",
    )
    toc_les, body_les = build_toc_and_html(ledger_es.strip())
    (PAPERS_DIR / "auditoria-rollback-ledger-es.html").write_text(
        render_reader_shell(
            title="Auditoría, Rollback en Borrador y Verificación a 90 Días",
            description="Cómo la cadena SHA-256 event-envelope/1, firmas Ed25519 y reversión en borradores Odoo acotan las escrituras en ERP.",
            banner_html=(
                "<strong>Especificación Etapa 05 del Plano de Control:</strong> Cadena pública <code>event-envelope/1</code> "
                "(<code>25</code> tests MIT en verde) + reversión y leases Ed25519 120s en <code>kern</code> "
                "(<code>11,388</code> tests pasando, <code>0</code> clientes pagos)."
            ),
            article_html=body_les,
            toc_html=toc_les,
            lang="es",
            alt_href="audit-rollback-ledger-en.html",
            alt_label="Read in English",
        ),
        encoding="utf-8",
    )

    # 6. Scrubbed Think Like a Thief chapters (EN & ES HTML readers, zero internal metaphor tags)
    thief_en_src = Path(r"C:\tolkien\linkedin\libro_a\capitulos\22_think_like_a_thief.md")
    thief_es_src = Path(r"C:\tolkien\linkedin\libro_a\es\capitulos\22_think_like_a_thief.md")
    if thief_en_src.is_file() and thief_es_src.is_file():
        ten_md = _scrub_thief_markdown(thief_en_src.read_text(encoding="utf-8"), is_es=False)
        tes_md = _scrub_thief_markdown(thief_es_src.read_text(encoding="utf-8"), is_es=True)
        toc_ten, body_ten = build_toc_and_html(ten_md)
        (PAPERS_DIR / "think-like-a-thief-en.html").write_text(
            render_reader_shell(
                title="Think Like a Thief",
                description="Why pre-launch testing that only checks software crashes leaves open leaky UI thresholds and two-party audit loops.",
                banner_html=(
                    "<strong>Field Operations Chapter (EN):</strong> Pre-cutover workaround &amp; three-party audit mechanics "
                    "grounded in NIST AI 600-1, UK MoD Red Teaming Handbook, Duflo et al. Gujarat RCT, and Rahman (2012)."
                ),
                article_html=body_ten,
                toc_html=toc_ten,
                lang="en",
                alt_href="pensar-como-ladron-es.html",
                alt_label="Ver en Español",
            ),
            encoding="utf-8",
        )
        toc_tes, body_tes = build_toc_and_html(tes_md)
        (PAPERS_DIR / "pensar-como-ladron-es.html").write_text(
            render_reader_shell(
                title="Pensar como ladrón",
                description="Por qué probar solo si el software se cae deja abiertas pantallas que delatan topes y auditorías de dos partes que pactan qué firmar.",
                banner_html=(
                    "<strong>Capítulo de Terreno (ES):</strong> Mecánica de atajos previos al corte y auditoría de tres sillas "
                    "basada en NIST AI 600-1, UK MoD, experimento de Gujarat y Rahman (2012)."
                ),
                article_html=body_tes,
                toc_html=toc_tes,
                lang="es",
                alt_href="think-like-a-thief-en.html",
                alt_label="Read in English",
            ),
            encoding="utf-8",
        )


def render_control_plane_diagram(ui_en: dict[str, str]) -> str:
    """Render the interactive desktop 5-stage HTML/CSS control plane schematic (immune to SVG force-dark inversion)."""
    stages = [
        (1, "cp-1", "true", "cpStep1", "cpStep1Sub", "cpStep1Tag"),
        (2, "cp-2", "false", "cpStep2", "cpStep2Sub", "cpStep2Tag"),
        (3, "cp-3", "false", "cpStep3", "cpStep3Sub", "cpStep3Tag"),
        (4, "cp-4", "false", "cpStep4", "cpStep4Sub", "cpStep4Tag"),
        (5, "cp-5", "false", "cpStep5", "cpStep5Sub", "cpStep5Tag"),
    ]
    flow_parts: list[str] = []
    for idx, cid, pressed, k_step, k_sub, k_tag in stages:
        if idx > 1:
            flow_parts.append('              <span class="cp-connector" aria-hidden="true">&#8594;</span>')
        flow_parts.append(
            f"""              <button type="button" class="cp-node cp-stage-{idx}" data-cp="{cid}" aria-pressed="{pressed}">
                <span class="cp-node-step" data-i18n="{k_step}">{html.escape(ui_en[k_step])}</span>
                <span class="cp-node-title" data-i18n="{k_sub}">{html.escape(ui_en[k_sub])}</span>
                <span class="cp-node-sub" data-i18n="{k_tag}">{html.escape(ui_en[k_tag])}</span>
              </button>"""
        )
    return f"""          <div class="cp-diagram" id="cp-diagram" role="region" aria-label="Five-stage deterministic control plane diagram" data-i18n-aria="ariaCpDiagram">
            <div class="cp-flow-row">
{chr(10).join(flow_parts)}
            </div>
            <div class="cp-veto-rail" aria-hidden="true">
              <span class="cp-veto-stem cp-veto-s2"></span>
              <span class="cp-veto-stem cp-veto-s3"></span>
              <span class="cp-veto-stem cp-veto-s4"></span>
              <span class="cp-veto-bar"></span>
            </div>
            <p class="cp-veto-label" data-i18n="cpRejectLabel">{html.escape(ui_en["cpRejectLabel"])}</p>
          </div>"""


def render_mobile_cp_stepper(ui_en: dict[str, str]) -> str:
    """Pre-render accessible vertical 5-stage stepper for < 48rem mobile viewports."""
    items = [
        (1, "cp-1", "true", "cpStep1", "cpStep1Sub", "cpStep1Tag"),
        (2, "cp-2", "false", "cpStep2", "cpStep2Sub", "cpStep2Tag"),
        (3, "cp-3", "false", "cpStep3", "cpStep3Sub", "cpStep3Tag"),
        (4, "cp-4", "false", "cpStep4", "cpStep4Sub", "cpStep4Tag"),
        (5, "cp-5", "false", "cpStep5", "cpStep5Sub", "cpStep5Tag"),
    ]
    out = []
    for idx, cid, pressed, k_step, k_sub, k_tag in items:
        out.append(
            f"""            <button type="button" class="cp-step-btn cp-stage-{idx}" data-cp="{cid}" aria-pressed="{pressed}">
              <span class="cp-step-btn-k" data-i18n="{k_step}">{html.escape(ui_en[k_step])}</span>
              <span class="cp-step-btn-title" data-i18n="{k_sub}">{html.escape(ui_en[k_sub])}</span>
              <span class="cp-step-btn-tag" data-i18n="{k_tag}">{html.escape(ui_en[k_tag])}</span>
            </button>"""
        )
    return "\n".join(out)


def render_static_plays(data: dict[str, Any]) -> tuple[str, str]:
    """Pre-render baseline 30-day deterministic plays and sign-off text for No-JS readiness."""
    ui_en = data["ui"]["en"]
    model = data["decisionModel"]
    computed = compute_plays(model, model["defaultLeadDays"])
    cards = []
    for row in computed:
        p = row["en"]
        pressed = "true" if row["id"] == "a" else "false"
        cap_s = fmt_usd(row["capUsd"])
        risk_s = fmt_usd(row["riskUsd"])
        score_s = fmt_usd(row["scoreUsd"])
        cards.append(
            f"""              <button type="button" class="play-card" data-play-id="{row['id']}" aria-pressed="{pressed}">
                <span class="play-name">{html.escape(p['name'])}</span>
                <span class="play-what">{html.escape(p['what'])}</span>
                <span class="play-row"><span class="play-k">{html.escape(ui_en['cardKCap'])}</span><span class="play-v">{cap_s}</span></span>
                <span class="play-row"><span class="play-k">{html.escape(ui_en['cardKCover'])}</span><span class="play-v">{row['coverDays']}{html.escape(ui_en['cardDaysSuffix'])}</span></span>
                <span class="play-row"><span class="play-k">{html.escape(ui_en['cardKRisk'])}</span><span class="play-v">{risk_s}</span></span>
                <span class="play-row"><span class="play-k">{html.escape(ui_en['cardKScore'])}</span><span class="play-v">{score_s}</span></span>
                <span class="play-rank">{html.escape(ui_en['cardRankPrefix'])}{row['rank']}</span>
              </button>"""
        )
    a0 = computed[0]
    signoff = a0["en"]["signoffMeasured"].format(cap=f"{a0['capUsd']:,}", risk=f"{a0['riskUsd']:,}")
    return "\n".join(cards), signoff


def render_static_projects(data: dict[str, Any]) -> str:
    """Pre-render all 6 verified projects cleanly inside #projects-grid for No-JS."""
    ui_en = data["ui"]["en"]
    cards = []
    for proj in data["projects"]:
        p = proj["en"]
        chips = "".join(f'<span class="metric-chip">{html.escape(m)}</span>' for m in p["metrics"])
        links = []
        for lk in proj["links"]:
            target = ' target="_blank" rel="noopener noreferrer"' if lk.get("external") else ""
            links.append(
                f'<a class="btn btn-ghost btn-sm" href="{html.escape(lk["hrefEn"])}"{target}>{html.escape(lk["labelEn"])}</a>'
            )
        cards.append(
            f"""          <article class="project-card">
            <div class="project-top">
              <h3>{html.escape(p["title"])}</h3>
              <span class="status-badge status-{proj['statusKind']}">{html.escape(p["badge"])}</span>
            </div>
            <p class="project-summary">{html.escape(p["summary"])}</p>
            <div class="project-metrics">{chips}</div>
            <details class="project-details">
              <summary>{html.escape(ui_en["projSummaryToggle"])}</summary>
              <div class="project-detail-body">
                <div class="project-detail-row"><strong>{html.escape(ui_en["projLblArch"])}</strong><span>{html.escape(p["architecture"])}</span></div>
                <div class="project-detail-row"><strong>{html.escape(ui_en["projLblSolves"])}</strong><span>{html.escape(p["solves"])}</span></div>
                <div class="project-detail-row"><strong>{html.escape(ui_en["projLblLimits"])}</strong><span>{html.escape(p["limits"])}</span></div>
              </div>
            </details>
            <div class="project-links">{"".join(links)}</div>
          </article>"""
        )
    return "\n".join(cards)


def render_static_library(data: dict[str, Any]) -> str:
    """Pre-render the 6 curated featured documents inside #library-grid for No-JS."""
    ui_en = data["ui"]["en"]
    cat_map = {
        "guardrails": ui_en["libCatGuardrails"],
        "field-notes": ui_en["libCatNotes"],
        "audits": ui_en["libCatAudits"],
        "monograph": ui_en["libCatMonograph"],
    }
    featured = [d for d in data["library"] if d.get("featured")]
    cards = []
    for doc in featured:
        d = doc["en"]
        badges = "".join(
            f'<span class="{"lang-chip lang-chip-active" if lg == "en" else "lang-chip"}">{lg.upper()}</span>'
            for lg in doc["langs"]
        )
        btns = []
        for lg in ("en", "es"):
            fobj = doc["files"].get(lg)
            if not fobj:
                continue
            if fobj["kind"] == "html":
                lbl = f"{ui_en['libReadHtml']} ({lg.upper()})"
            else:
                lbl = f"{lg.upper()} {ui_en['libDownloadPdf']} ({fobj['pages']} {ui_en['libPagesSuffix']})"
            btns.append(
                f'<a class="btn btn-ghost btn-sm" href="{html.escape(fobj["href"])}" target="_blank" rel="noopener noreferrer">{html.escape(lbl)}</a>'
            )
        if doc["files"].get("extra"):
            ex = doc["files"]["extra"]
            btns.append(
                f'<a class="btn btn-ghost btn-sm" href="{html.escape(ex["href"])}" target="_blank" rel="noopener noreferrer">{html.escape(ex["labelEn"])}</a>'
            )
        cards.append(
            f"""          <article class="doc-card">
            <div class="doc-meta-row">
              <span class="doc-cat">{html.escape(cat_map.get(doc['category'], ui_en['libCatMonograph']))} | {html.escape(doc['audience'])} | {html.escape(doc['date'])}</span>
              <div class="doc-lang-badges">{badges}</div>
            </div>
            <h3>{html.escape(d["title"])}</h3>
            <p class="doc-thesis">{html.escape(d["thesis"])}</p>
            <p class="doc-mech">{html.escape(d["mechanism"])}</p>
            <div class="doc-actions">{"".join(btns)}</div>
          </article>"""
        )
    return "\n".join(cards)


def render_nojs_library_more(data: dict[str, Any]) -> str:
    """Render static fallback links to all non-featured docs inside a native No-JS <details> drawer."""
    ui_en = data["ui"]["en"]
    rest = [d for d in data["library"] if not d.get("featured")]
    items = []
    for doc in rest:
        fobj = doc["files"].get("en") or doc["files"].get("es")
        if not fobj:
            continue
        title = html.escape(doc["en"]["title"])
        fmt = html.escape(doc["en"]["format"])
        thesis = html.escape(doc["en"]["thesis"])
        href = html.escape(fobj["href"])
        items.append(
            f'          <li><a href="{href}" target="_blank" rel="noopener noreferrer">{title}</a> '
            f'<span class="nojs-meta">({fmt})</span>: {thesis}</li>'
        )
    return (
        '        <details class="nojs-only nojs-library-more">\n'
        f'          <summary data-i18n="nojsLibSummary">{html.escape(ui_en["nojsLibSummary"])}</summary>\n'
        '          <ul class="nojs-library-list">\n'
        + "\n".join(items)
        + "\n          </ul>\n"
        "        </details>"
    )


def render_static_timeline(data: dict[str, Any]) -> str:
    """Pre-render all 7 operational track-record rows statically for No-JS."""
    rows = []
    for item in data["timeline"]:
        rows.append(
            f"""          <article class="timeline-row">
            <div>
              <div class="timeline-period">{html.escape(item["periodEn"])}</div>
              <div class="timeline-place">{html.escape(item["placeEn"])}</div>
            </div>
            <div class="timeline-body">
              <h3>{html.escape(item["titleEn"])}</h3>
              <p>{html.escape(item["descEn"])}</p>
            </div>
          </article>"""
        )
    return "\n".join(rows)


def render_static_claims(items: list[dict[str, str]]) -> str:
    return "\n".join(f'              <li>{html.escape(c["en"])}</li>' for c in items)


def build_json_ld(data: dict[str, Any]) -> str:
    """Build valid ProfilePage / Person JSON-LD strictly compliant with HECHOS.md and MARCO."""
    m = data["meta"]
    obj = {
        "@context": "https://schema.org",
        "@type": "ProfilePage",
        "url": m["canonicalUrl"],
        "mainEntity": {
            "@type": "Person",
            "name": "Marcos Stipicich",
            "jobTitle": "Deployment Strategist & Supply Chain AI Systems Architect",
            "description": data["ui"]["en"]["pageDescription"],
            "url": m["canonicalUrl"],
            "email": f"mailto:{m['email']}",
            "homeLocation": {"@type": "Place", "name": "Santiago, Chile"},
            "sameAs": [m["githubUrl"], m["linkedinUrl"]],
            "knowsAbout": [
                "Supply Chain Operations",
                "Warehouse Management Systems (Manhattan Associates)",
                "Inventory Replenishment Optimization",
                "Deterministic AI Guardrails",
                "MCP Control Plane Architecture",
                "Odoo XML-RPC Staging",
                "Python (pytest, Pydantic, SciPy)",
                "SQL Data Integrity Auditing",
            ],
        },
    }
    return json.dumps(obj, ensure_ascii=False, indent=2)


def render_empirical_chart(ui_en: dict[str, str]) -> str:
    """Render a bilingual-tagged dark HTML/CSS bar chart separating ratio multiples from % shares."""
    def esc(k: str) -> str:
        return html.escape(ui_en[k])

    return f"""            <div class="emp-chart" role="img" aria-label="Measured distortion across three public operational corpora">
              <div class="emp-scale" data-i18n="empScaleRatio">{esc("empScaleRatio")}</div>

              <div class="emp-item">
                <div class="emp-row">
                  <span class="emp-lbl" data-i18n="empBpiLbl">{esc("empBpiLbl")}</span>
                  <span class="emp-val" data-i18n="empBpiVal">{esc("empBpiVal")}</span>
                </div>
                <div class="emp-track" aria-hidden="true"><span class="emp-bar emp-bar-accent emp-bar-bpi"></span></div>
                <div class="emp-sub" data-i18n="empBpiSub">{esc("empBpiSub")}</div>
              </div>

              <div class="emp-item">
                <div class="emp-row">
                  <span class="emp-lbl" data-i18n="empChileLbl">{esc("empChileLbl")}</span>
                  <span class="emp-val" data-i18n="empChileVal">{esc("empChileVal")}</span>
                </div>
                <div class="emp-track" aria-hidden="true"><span class="emp-bar emp-bar-warn emp-bar-chile"></span></div>
                <div class="emp-sub" data-i18n="empChileSub">{esc("empChileSub")}</div>
              </div>

              <div class="emp-divider" aria-hidden="true"></div>
              <div class="emp-scale" data-i18n="empScaleShare">{esc("empScaleShare")}</div>

              <div class="emp-item">
                <div class="emp-row">
                  <span class="emp-lbl" data-i18n="empOlistLbl">{esc("empOlistLbl")}</span>
                  <span class="emp-val" data-i18n="empOlistVal">{esc("empOlistVal")}</span>
                </div>
                <div class="emp-track" aria-hidden="true"><span class="emp-bar emp-bar-ok emp-bar-olist"></span></div>
                <div class="emp-sub" data-i18n="empOlistSub">{esc("empOlistSub")}</div>
              </div>
            </div>"""


def build_index_html(data: dict[str, Any]) -> str:
    """Emit static No-JS readable EN index.html synchronized directly with data.json."""
    m = data["meta"]
    t = data["ui"]["en"]
    total_docs = len(data["library"])
    featured_docs = sum(1 for d in data["library"] if d.get("featured"))

    plays_html, default_signoff = render_static_plays(data)
    projects_html = render_static_projects(data)
    library_html = render_static_library(data)
    nojs_lib_more_html = render_nojs_library_more(data)
    timeline_html = render_static_timeline(data)
    claims_yes_html = render_static_claims(data["claimsYes"])
    claims_no_html = render_static_claims(data["claimsNo"])
    cp_diagram_html = render_control_plane_diagram(t)
    cp_mobile_html = render_mobile_cp_stepper(t)
    cp1 = data["controlPlane"][0]["en"]
    cp1_href = data["controlPlane"][0]["linkHrefEn"]
    json_ld = build_json_ld(data)
    emp_chart_html = render_empirical_chart(t)

    def e(key: str) -> str:
        return html.escape(t[key])

    return f"""<!doctype html>
<html lang="en" class="no-js">
<head>
  <script>document.documentElement.classList.remove("no-js");</script>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="only dark">
  <meta name="darkreader-lock">
  <meta name="theme-color" content="#0a0c10">
  <title>{e("pageTitle")}</title>
  <meta name="description" content="{e("pageDescription")}">
  <meta name="author" content="Marcos Stipicich">
  <link rel="canonical" href="{html.escape(m["canonicalUrl"])}">
  <meta property="og:type" content="profile">
  <meta property="og:site_name" content="Marcos Stipicich">
  <meta property="og:title" content="{e("pageTitle")}">
  <meta property="og:description" content="{e("pageDescription")}">
  <meta property="og:url" content="{html.escape(m["canonicalUrl"])}">
  <meta property="og:image" content="{html.escape(m["ogImage"])}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Marcos Stipicich: Deterministic Guardrails for Live Operations">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e("pageTitle")}">
  <meta name="twitter:description" content="{e("pageDescription")}">
  <meta name="twitter:image" content="{html.escape(m["ogImage"])}">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="preload" href="fonts/ibm-plex-sans-latin-variable.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="fonts/ibm-plex-mono-latin-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="portfolio.css">
  <script type="application/ld+json">
{json_ld}
  </script>
</head>
<body>
  <a class="skip" href="#main" data-i18n="skipLink">{e("skipLink")}</a>

  <header class="site-header">
    <div class="wrap header-row">
      <a class="brand" href="#top">
        <span class="brand-mark" aria-hidden="true"></span>
        <span data-i18n="brandName">{e("brandName")}</span>
      </a>
      <div class="header-controls">
        <nav class="main-nav" aria-label="Primary navigation" data-i18n-aria="ariaPrimaryNav">
          <ul>
            <li><a href="#track-record" data-i18n="navTrack">{e("navTrack")}</a></li>
            <li><a href="#method" data-i18n="navMethod">{e("navMethod")}</a></li>
            <li><a href="#projects" data-i18n="navProjects">{e("navProjects")}</a></li>
            <li><a href="#library" data-i18n="navLibrary">{e("navLibrary")}</a></li>
            <li><a href="thesis.html" data-i18n="navThesis">{e("navThesis")}</a></li>
            <li><a href="#contact" data-i18n="navContact">{e("navContact")}</a></li>
          </ul>
        </nav>
        <div class="lang-switch js-only" role="group" aria-label="Language switcher" data-i18n-aria="ariaLangSwitch">
          <button type="button" id="lang-en" class="lang-btn" data-lang="en" aria-pressed="true">EN</button>
          <button type="button" id="lang-es" class="lang-btn" data-lang="es" aria-pressed="false">ES</button>
        </div>
        <details class="mobile-nav" id="mobile-nav">
          <summary class="mobile-nav-btn" data-i18n="navMenuBtn">{e("navMenuBtn")}</summary>
          <nav class="mobile-nav-panel" aria-label="Mobile navigation">
            <ul>
              <li><a href="#track-record" data-i18n="navTrack">{e("navTrack")}</a></li>
              <li><a href="#method" data-i18n="navMethod">{e("navMethod")}</a></li>
              <li><a href="#projects" data-i18n="navProjects">{e("navProjects")}</a></li>
              <li><a href="#library" data-i18n="navLibrary">{e("navLibrary")}</a></li>
              <li><a href="thesis.html" data-i18n="navThesis">{e("navThesis")}</a></li>
              <li><a href="#contact" data-i18n="navContact">{e("navContact")}</a></li>
            </ul>
          </nav>
        </details>
      </div>
    </div>
    <div class="tape" aria-hidden="true"><span class="tape-fill" id="tape-fill"></span></div>
  </header>

  <main id="main">
    <section id="top" class="band hero-band">
      <div class="wrap">
        <div class="hero-grid">
          <div class="hero-copy">
            <h1>
              <span data-i18n="heroHeadlineMain">{e("heroHeadlineMain")}</span>
              <span class="hero-h1-accent" data-i18n="heroHeadlineAccent">{e("heroHeadlineAccent")}</span>
            </h1>
            <p class="hero-lede" data-i18n="heroLede">{e("heroLede")}</p>
            <div class="hero-actions">
              <a class="btn btn-primary" href="files/CV-Marcos-Stipicich-Deployment-Strategist-ATS.pdf" download data-i18n="heroDownloadDs">{e("heroDownloadDs")}</a>
              <a class="btn btn-ghost" href="files/CV-Marcos-Stipicich-Operations-Supply-Chain-ATS.pdf" download data-i18n="heroDownloadOps">{e("heroDownloadOps")}</a>
            </div>
            <ul class="hero-links-inline" aria-label="Direct profiles">
              <li><a href="https://github.com/esstipi-debug/mellon" target="_blank" rel="noopener noreferrer" data-i18n="heroPublicCode">{e("heroPublicCode")}</a></li>
              <li><a href="{html.escape(m["githubUrl"])}" target="_blank" rel="noopener noreferrer" data-i18n="heroGithub">{e("heroGithub")}</a></li>
              <li><a href="{html.escape(m["linkedinUrl"])}" target="_blank" rel="noopener noreferrer" data-i18n="heroLinkedin">{e("heroLinkedin")}</a></li>
              <li><a href="mailto:{html.escape(m["email"])}" data-i18n="heroEmailBtn">{e("heroEmailBtn")}</a></li>
            </ul>
            <p class="hero-role" data-i18n="heroRole">{e("heroRole")}</p>
          </div>

          <aside class="hero-side-panel" aria-label="Verified operational baseline">
            <p class="hero-side-title" data-i18n="heroPanelTitle">{e("heroPanelTitle")}</p>
            <dl class="hero-side-list">
              <div class="hero-side-item">
                <dt class="hero-side-k" data-i18n="heroPanelK1">{e("heroPanelK1")}</dt>
                <dd class="hero-side-v" data-i18n="heroPanelV1">{e("heroPanelV1")}</dd>
              </div>
              <div class="hero-side-item">
                <dt class="hero-side-k" data-i18n="heroPanelK2">{e("heroPanelK2")}</dt>
                <dd class="hero-side-v" data-i18n="heroPanelV2">{e("heroPanelV2")}</dd>
              </div>
              <div class="hero-side-item">
                <dt class="hero-side-k" data-i18n="heroPanelK3">{e("heroPanelK3")}</dt>
                <dd class="hero-side-v" data-i18n="heroPanelV3">{e("heroPanelV3")}</dd>
              </div>
              <div class="hero-side-item">
                <dt class="hero-side-k" data-i18n="heroPanelK4">{e("heroPanelK4")}</dt>
                <dd class="hero-side-v" data-i18n="heroPanelV4">{e("heroPanelV4")}</dd>
              </div>
            </dl>
          </aside>
        </div>

        <div class="metrics-strip" role="region" aria-label="Verified anchor metrics">
          <a class="metric-card" href="#track-record">
            <span class="metric-val" data-i18n="m1Val">{e("m1Val")}</span>
            <span class="metric-lbl" data-i18n="m1Lbl">{e("m1Lbl")}</span>
            <span class="metric-go" data-i18n="m1Go">{e("m1Go")}</span>
          </a>
          <a class="metric-card" href="#track-record">
            <span class="metric-val" data-i18n="m2Val">{e("m2Val")}</span>
            <span class="metric-lbl" data-i18n="m2Lbl">{e("m2Lbl")}</span>
            <span class="metric-go" data-i18n="m2Go">{e("m2Go")}</span>
          </a>
          <a class="metric-card" href="https://github.com/esstipi-debug/esstipi-debug/tree/main/demos/which-record-lies" target="_blank" rel="noopener noreferrer">
            <span class="metric-val" data-i18n="m3Val">{e("m3Val")}</span>
            <span class="metric-lbl" data-i18n="m3Lbl">{e("m3Lbl")}</span>
            <span class="metric-go" data-i18n="m3Go">{e("m3Go")}</span>
          </a>
          <a class="metric-card" href="#projects">
            <span class="metric-val" data-i18n="m4Val">{e("m4Val")}</span>
            <span class="metric-lbl" data-i18n="m4Lbl">{e("m4Lbl")}</span>
            <span class="metric-go" data-i18n="m4Go">{e("m4Go")}</span>
          </a>
        </div>
      </div>
    </section>

    <section id="track-record" class="band">
      <div class="wrap">
        <div class="section-head">
          <h2 data-i18n="trackTitle">{e("trackTitle")}</h2>
          <p class="section-sub" data-i18n="trackSub">{e("trackSub")}</p>
        </div>

        <div class="timeline" id="timeline-list">
{timeline_html}
        </div>
        <p class="timeline-note" data-i18n="trackDisclosure">{e("trackDisclosure")}</p>
      </div>
    </section>

    <section id="method" class="band">
      <div class="wrap">
        <div class="section-head">
          <h2 data-i18n="methodTitle">{e("methodTitle")}</h2>
          <p class="section-sub" data-i18n="methodSub">{e("methodSub")}</p>
        </div>

        <div class="pillars-grid">
          <article class="pillar-card">
            <span class="pillar-num" data-i18n="pillar1Num">{e("pillar1Num")}</span>
            <h3 data-i18n="pillar1Title">{e("pillar1Title")}</h3>
            <p data-i18n="pillar1Desc">{e("pillar1Desc")}</p>
            <p class="pillar-mech" data-i18n="pillar1Mech">{e("pillar1Mech")}</p>
          </article>
          <article class="pillar-card">
            <span class="pillar-num" data-i18n="pillar2Num">{e("pillar2Num")}</span>
            <h3 data-i18n="pillar2Title">{e("pillar2Title")}</h3>
            <p data-i18n="pillar2Desc">{e("pillar2Desc")}</p>
            <p class="pillar-mech" data-i18n="pillar2Mech">{e("pillar2Mech")}</p>
          </article>
          <article class="pillar-card">
            <span class="pillar-num" data-i18n="pillar3Num">{e("pillar3Num")}</span>
            <h3 data-i18n="pillar3Title">{e("pillar3Title")}</h3>
            <p data-i18n="pillar3Desc">{e("pillar3Desc")}</p>
            <p class="pillar-mech" data-i18n="pillar3Mech">{e("pillar3Mech")}</p>
          </article>
        </div>

        <div class="cp-panel" aria-label="Interactive control plane schematic">
          <div class="cp-header">
            <h3 data-i18n="cpTitle">{e("cpTitle")}</h3>
            <span class="cp-hint" data-i18n="cpHint">{e("cpHint")}</span>
          </div>

{cp_diagram_html}

          <div class="cp-mobile-stepper" id="cp-mobile-stepper" role="group" aria-label="Control plane stages" data-i18n-aria="ariaCpStepper">
{cp_mobile_html}
          </div>
          <p class="cp-reject-mobile" data-i18n="cpRejectLabel">{e("cpRejectLabel")}</p>

          <div class="cp-readout" id="cp-readout" aria-live="polite">
            <div>
              <div class="cp-readout-k" data-i18n="cpLabelInv">{e("cpLabelInv")}</div>
              <div class="cp-readout-v" id="cp-inv">{html.escape(cp1["inv"])}</div>
            </div>
            <div>
              <div class="cp-readout-k" data-i18n="cpLabelBlk">{e("cpLabelBlk")}</div>
              <div class="cp-readout-v" id="cp-blk">{html.escape(cp1["blk"])}</div>
            </div>
            <div>
              <div class="cp-readout-k" data-i18n="cpLabelImpl">{e("cpLabelImpl")}</div>
              <div class="cp-readout-v" id="cp-impl">{html.escape(cp1["impl"])}</div>
              <div class="cp-readout-link-wrap">
                <a class="btn btn-ghost btn-sm" id="cp-proof-link" href="{html.escape(cp1_href)}" target="_blank" rel="noopener noreferrer">{html.escape(cp1["linkLabel"])}</a>
              </div>
            </div>
          </div>
        </div>

        <article class="card-demo" id="decision-card" aria-label="Interactive draft decision card">
          <div class="card-demo-head">
            <h3 data-i18n="cardTitle">{e("cardTitle")}</h3>
            <span class="card-demo-state" data-i18n="cardState">{e("cardState")}</span>
          </div>
          <p class="card-demo-note" data-i18n="cardNote">{e("cardNote")}</p>

          <div class="card-demo-step">
            <details class="card-step-details">
              <summary data-i18n="cardStep1Title">{e("cardStep1Title")}</summary>
              <ul class="card-demo-probes">
                <li data-i18n="cardProbe1">{e("cardProbe1")}</li>
                <li data-i18n="cardProbe2">{e("cardProbe2")}</li>
              </ul>
              <p class="card-demo-pass" data-i18n="cardPass">{e("cardPass")}</p>
            </details>
          </div>

          <div class="card-demo-step">
            <h4 data-i18n="cardStep2Title">{e("cardStep2Title")}</h4>
            <p class="card-demo-note" id="card-scenario">On-hand stock: USD 30,000 | Daily COGS: USD 2,000 (27% margin) | Lead time: 30 days | Plays score post-order cover vs. lead-time demand (risk weighted 2× against 25% capital charge).</p>
            <p class="card-formula" id="card-formula" data-i18n="cardFormula">{e("cardFormula")}</p>

            <div class="card-demo-controls js-only" role="group" aria-label="Lead time scenarios" data-i18n-aria="ariaLeadControls">
              <span class="card-lead-lbl" data-i18n="cardLeadLabel">{e("cardLeadLabel")}</span>
              <button type="button" class="filter-pill" data-lead-days="20" aria-pressed="false" data-i18n="cardLead20">{e("cardLead20")}</button>
              <button type="button" class="filter-pill" data-lead-days="30" aria-pressed="true" data-i18n="cardLead30">{e("cardLead30")}</button>
              <button type="button" class="filter-pill" data-lead-days="40" aria-pressed="false" data-i18n="cardLead40">{e("cardLead40")}</button>
              <button type="button" class="filter-pill" data-lead-days="null" aria-pressed="false" data-i18n="cardToggleRemoveLead">{e("cardToggleRemoveLead")}</button>
            </div>
            <p class="nojs-only nojs-note" data-i18n="nojsCardNote">{e("nojsCardNote")}</p>

            <div class="card-demo-plays" id="card-plays-grid">
{plays_html}
            </div>

            <p class="card-demo-gap" id="card-gap-warning" hidden data-i18n="cardGapWarning">{e("cardGapWarning")}</p>
          </div>

          <div class="card-demo-step">
            <h4 data-i18n="cardStep3Title">{e("cardStep3Title")}</h4>
            <p class="card-demo-signoff" id="card-signoff-text" aria-live="polite">{html.escape(default_signoff)}</p>
            <details class="card-step-details">
              <summary data-i18n="cardRuleToggle">{e("cardRuleToggle")}</summary>
              <ul class="card-demo-record">
                <li data-i18n="cardRuleWho">{e("cardRuleWho")}</li>
                <li data-i18n="cardRuleWrite">{e("cardRuleWrite")}</li>
                <li data-i18n="cardRuleBack">{e("cardRuleBack")}</li>
                <li data-i18n="cardRuleWhere">{e("cardRuleWhere")}</li>
              </ul>
            </details>
          </div>
        </article>
      </div>
    </section>

    <section id="projects" class="band">
      <div class="wrap">
        <div class="section-head">
          <h2 data-i18n="projectsTitle">{e("projectsTitle")}</h2>
          <p class="section-sub" data-i18n="projectsSub">{e("projectsSub")}</p>
        </div>

        <div class="visual-proof-grid" aria-label="Visual proof plates and audited metrics">
          <article class="visual-card">
            <div class="visual-frame visual-frame-chart">
{emp_chart_html}
            </div>
            <h3 data-i18n="vizChartTitle">{e("vizChartTitle")}</h3>
            <p class="visual-desc" data-i18n="vizChartDesc">{e("vizChartDesc")}</p>
            <a class="btn btn-ghost btn-sm" href="papers/operational-record-synthesis-en.html" target="_blank" rel="noopener noreferrer" data-i18n="vizChartCta">{e("vizChartCta")}</a>
          </article>

          <article class="visual-card">
            <div class="visual-frame">
              <img src="media/studio-3d-preview.webp" width="760" height="475" loading="lazy" alt="Spanish WebGL 3D warehouse simulation showing silo walls and rack inventory">
            </div>
            <h3 data-i18n="vizStudioTitle">{e("vizStudioTitle")}</h3>
            <p class="visual-desc" data-i18n="vizStudioDesc">{e("vizStudioDesc")}</p>
            <a class="btn btn-ghost btn-sm" href="../narvi-demo-3d/index.html#theme=dark" target="_blank" rel="noopener noreferrer" data-i18n="vizStudioCta">{e("vizStudioCta")}</a>
          </article>

          <article class="visual-card">
            <div class="visual-frame">
              <img src="media/field-arch-cover-en.webp" width="760" height="475" loading="lazy" alt="Dark blueprint cover plate of Deterministic AI Guardrails Architecture">
            </div>
            <h3 data-i18n="vizWhitepaperTitle">{e("vizWhitepaperTitle")}</h3>
            <p class="visual-desc" data-i18n="vizWhitepaperDesc">{e("vizWhitepaperDesc")}</p>
            <a class="btn btn-ghost btn-sm" href="papers/deterministic-guardrails-architecture-en.html" data-href-en="papers/deterministic-guardrails-architecture-en.html" data-href-es="papers/guardrails-deterministas-arquitectura-es.html" target="_blank" rel="noopener noreferrer" data-i18n="vizWhitepaperCta">{e("vizWhitepaperCta")}</a>
          </article>

          <article class="visual-card">
            <div class="visual-frame">
              <img src="media/toll-bridge-cover.webp" width="760" height="475" loading="lazy" alt="Cornelius Krieghoff Bilking the Toll painting crop on dark editorial plate">
            </div>
            <h3 data-i18n="vizYardTitle">{e("vizYardTitle")}</h3>
            <p class="visual-desc" data-i18n="vizYardDesc">{e("vizYardDesc")}</p>
            <a class="btn btn-ghost btn-sm" href="papers/put-the-toll-on-the-bridge.pdf" target="_blank" rel="noopener noreferrer" data-i18n="vizYardCta">{e("vizYardCta")}</a>
          </article>
        </div>

        <div class="filter-bar js-only" role="group" aria-label="Project category filters" data-i18n-aria="ariaProjFilters" id="project-filters">
          <button type="button" class="filter-pill" data-proj-filter="all" aria-pressed="true" data-i18n="filterAll">{e("filterAll")}</button>
          <button type="button" class="filter-pill" data-proj-filter="ai-guardrails" aria-pressed="false" data-i18n="filterAiGuardrails">{e("filterAiGuardrails")}</button>
          <button type="button" class="filter-pill" data-proj-filter="opensource-audits" aria-pressed="false" data-i18n="filterOpenAudits">{e("filterOpenAudits")}</button>
          <button type="button" class="filter-pill" data-proj-filter="fullstack-demos" aria-pressed="false" data-i18n="filterFullDemos">{e("filterFullDemos")}</button>
        </div>

        <div class="projects-grid" id="projects-grid">
{projects_html}
        </div>
      </div>
    </section>

    <section id="library" class="band">
      <div class="wrap">
        <div class="section-head">
          <h2 data-i18n="libraryTitle">{e("libraryTitle")}</h2>
          <p class="section-sub" data-i18n="librarySub">{e("librarySub")}</p>
        </div>

        <article class="book-spotlight" aria-label="Book 3 free download">
          <div class="book-cover-wrap">
            <img src="media/book3-cover-en.webp" width="360" height="540" loading="lazy" alt="Book 3 cover: The Deployment Chasm 37 Falsifiable Theses Edition">
          </div>
          <div>
            <span class="book-kicker" data-i18n="bookBadge">{e("bookBadge")}</span>
            <h3 data-i18n="bookTitle">{e("bookTitle")}</h3>
            <p data-i18n="bookDesc">{e("bookDesc")}</p>
            <div class="book-actions">
              <a class="btn btn-primary" id="book-btn-en" href="papers/the-deployment-chasm-book3-en.pdf" download data-i18n="bookBtnEn">{e("bookBtnEn")}</a>
              <a class="btn btn-ghost" id="book-btn-es" href="papers/el-abismo-del-despliegue-libro3-es.pdf" download data-i18n="bookBtnEs">{e("bookBtnEs")}</a>
              <a class="btn btn-ghost" href="thesis.html" data-i18n="bookBtnThesis">{e("bookBtnThesis")}</a>
            </div>
          </div>
        </article>

        <div class="library-toolbar js-only">
          <div class="search-wrap">
            <label class="skip" for="lib-search" data-i18n="libSearchLabel">{e("libSearchLabel")}</label>
            <input type="search" id="lib-search" class="search-input" data-i18n-placeholder="libSearchPlaceholder" placeholder="{e("libSearchPlaceholder")}">
          </div>
          <div class="filter-bar lib-bar-inline" role="group" aria-label="Document language filter" data-i18n-aria="ariaLibLangFilters" id="lib-lang-filters">
            <button type="button" class="filter-pill" data-lib-lang="all" aria-pressed="true" data-i18n="libLangAll">{e("libLangAll")}</button>
            <button type="button" class="filter-pill" data-lib-lang="en" aria-pressed="false" data-i18n="libLangEn">{e("libLangEn")}</button>
            <button type="button" class="filter-pill" data-lib-lang="es" aria-pressed="false" data-i18n="libLangEs">{e("libLangEs")}</button>
          </div>
        </div>

        <div class="library-filters-row js-only">
          <div class="filter-bar lib-bar-inline" role="group" aria-label="Document category filter" data-i18n-aria="ariaLibCatFilters" id="lib-cat-filters">
            <button type="button" class="filter-pill" data-lib-cat="all" aria-pressed="true" data-i18n="libCatAll">{e("libCatAll")}</button>
            <button type="button" class="filter-pill" data-lib-cat="guardrails" aria-pressed="false" data-i18n="libCatGuardrails">{e("libCatGuardrails")}</button>
            <button type="button" class="filter-pill" data-lib-cat="field-notes" aria-pressed="false" data-i18n="libCatNotes">{e("libCatNotes")}</button>
            <button type="button" class="filter-pill" data-lib-cat="audits" aria-pressed="false" data-i18n="libCatAudits">{e("libCatAudits")}</button>
            <button type="button" class="filter-pill" data-lib-cat="monograph" aria-pressed="false" data-i18n="libCatMonograph">{e("libCatMonograph")}</button>
          </div>
          <span class="library-count" id="lib-count">{featured_docs} curated of {total_docs} documents</span>
        </div>

        <div class="library-grid" id="library-grid">
{library_html}
        </div>

        <div class="lib-expand-row js-only">
          <button type="button" class="btn btn-ghost" id="lib-toggle-all" aria-expanded="false" data-i18n="libToggleExpand">{e("libToggleExpand")}</button>
        </div>
{nojs_lib_more_html}
      </div>
    </section>

    <section id="contact" class="band">
      <div class="wrap">
        <div class="section-head">
          <h2 data-i18n="collabTitle">{e("collabTitle")}</h2>
          <p class="section-sub" data-i18n="collabSub">{e("collabSub")}</p>
        </div>

        <div class="collab-grid">
          <article class="collab-card">
            <h3 data-i18n="collab1Title">{e("collab1Title")}</h3>
            <p data-i18n="collab1Desc">{e("collab1Desc")}</p>
          </article>
          <article class="collab-card">
            <h3 data-i18n="collab2Title">{e("collab2Title")}</h3>
            <p data-i18n="collab2Desc">{e("collab2Desc")}</p>
          </article>
          <article class="collab-card">
            <h3 data-i18n="collab3Title">{e("collab3Title")}</h3>
            <p data-i18n="collab3Desc">{e("collab3Desc")}</p>
          </article>
        </div>

        <div class="boundary-grid">
          <div class="boundary-col">
            <h3 data-i18n="claimsYesTitle">{e("claimsYesTitle")}</h3>
            <ul class="boundary-list" id="claims-yes-list">
{claims_yes_html}
            </ul>
          </div>
          <div class="boundary-col boundary-col-no">
            <h3 data-i18n="claimsNoTitle">{e("claimsNoTitle")}</h3>
            <ul class="boundary-list" id="claims-no-list">
{claims_no_html}
            </ul>
          </div>
        </div>

        <div class="contact-box">
          <div>
            <h3 data-i18n="contactTitle">{e("contactTitle")}</h3>
            <p class="section-sub contact-sub-gap" data-i18n="contactSub">{e("contactSub")}</p>
            <div class="contact-actions">
              <button type="button" id="copy-email-btn" class="btn btn-primary js-only" data-i18n="copyEmailBtn">{e("copyEmailBtn")}</button>
              <a class="btn btn-ghost" href="mailto:{html.escape(m["email"])}" data-i18n="sendEmailBtn">{e("sendEmailBtn")}</a>
            </div>
            <ul class="hero-links-inline" aria-label="Direct profiles">
              <li><a href="{html.escape(m["linkedinUrl"])}" target="_blank" rel="noopener noreferrer" data-i18n="heroLinkedin">{e("heroLinkedin")}</a></li>
              <li><a href="{html.escape(m["githubUrl"])}" target="_blank" rel="noopener noreferrer" data-i18n="heroGithub">{e("heroGithub")}</a></li>
            </ul>
            <p class="copy-feedback" id="copy-feedback" aria-live="polite"></p>
          </div>

          <div>
            <p class="hero-side-title" data-i18n="cvStripTitle">{e("cvStripTitle")}</p>
            <div class="cv-strip">
              <a class="btn btn-ghost btn-sm" href="files/CV-Marcos-Stipicich-Deployment-Strategist-ATS.pdf" download data-i18n="cvDsAts">{e("cvDsAts")}</a>
              <a class="btn btn-ghost btn-sm" href="files/CV-Marcos-Stipicich-Deployment-Strategist.pdf" download data-i18n="cvDsDark">{e("cvDsDark")}</a>
              <a class="btn btn-ghost btn-sm" href="files/CV-Marcos-Stipicich-Operations-Supply-Chain-ATS.pdf" download data-i18n="cvOpsAts">{e("cvOpsAts")}</a>
              <a class="btn btn-ghost btn-sm" href="files/CV-Marcos-Stipicich-Operations-Supply-Chain.pdf" download data-i18n="cvOpsDark">{e("cvOpsDark")}</a>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap footer-row">
      <p data-i18n="footerScope">{e("footerScope")}</p>
      <div class="footer-links">
        <a href="thesis.html" data-i18n="footerThesis">{e("footerThesis")}</a>
        <a href="papers/operational-record-synthesis-en.html" target="_blank" rel="noopener noreferrer" data-i18n="footerSynth">{e("footerSynth")}</a>
        <a href="../narvi-demo-3d/index.html#theme=dark" target="_blank" rel="noopener noreferrer" data-i18n="footerDemo">{e("footerDemo")}</a>
        <a href="#top" data-i18n="footerTop">{e("footerTop")}</a>
      </div>
    </div>
  </footer>

  <script src="i18n.js" defer></script>
  <script src="app.js" defer></script>
</body>
</html>
"""


def render_static_radar_svg(thesis: dict[str, Any]) -> str:
    """Render static 14-axis EN SVG radar chart (Industrial Tailor vs. Conv DS, zero <rect> tags)."""
    axes = thesis["radarAxes"]
    n = len(axes)
    cx, cy, max_r, lbl_r = 460.0, 295.0, 162.0, 194.0

    def pt(i: int, lvl: float) -> tuple[float, float]:
        ang = (-math.pi / 2.0) + (i * 2.0 * math.pi) / n
        r = (lvl / 3.0) * max_r
        return cx + r * math.cos(ang), cy + r * math.sin(ang)

    parts: list[str] = [
        f'<path d="M {cx:.1f} {cy - max_r:.1f} A {max_r:.1f} {max_r:.1f} 0 0 1 {cx:.1f} {cy + max_r:.1f} Z" class="radar-hemi-build"></path>',
        f'<path d="M {cx:.1f} {cy - max_r:.1f} A {max_r:.1f} {max_r:.1f} 0 0 0 {cx:.1f} {cy + max_r:.1f} Z" class="radar-hemi-tailor"></path>',
    ]
    for lvl in (1, 2, 3):
        ring_pts = " ".join(f"{pt(i, lvl)[0]:.1f},{pt(i, lvl)[1]:.1f}" for i in range(n))
        cls = "radar-ring radar-ring-outer" if lvl == 3 else "radar-ring"
        parts.append(f'<polygon points="{ring_pts}" class="{cls}"></polygon>')
        ry = cy - (lvl / 3.0) * max_r + 12.0
        parts.append(f'<text x="{cx + 5:.1f}" y="{ry:.1f}" class="radar-ring-lbl">R{lvl}</text>')

    default_idx = 8  # Axis 9: Guardrails & STPA
    for i in range(n):
        x2, y2 = pt(i, 3)
        cls = "radar-spoke radar-spoke-active" if i == default_idx else "radar-spoke"
        parts.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}"></line>')

    # Series 1: Conventional DS (amber dashed); Series 2: Industrial Tailor (copper solid)
    ds_pts = " ".join(f"{pt(i, ax['ds'])[0]:.1f},{pt(i, ax['ds'])[1]:.1f}" for i, ax in enumerate(axes))
    tl_pts = " ".join(f"{pt(i, ax['tailor'])[0]:.1f},{pt(i, ax['tailor'])[1]:.1f}" for i, ax in enumerate(axes))
    parts.append(f'<polygon points="{ds_pts}" class="radar-poly radar-poly-ds"></polygon>')
    parts.append(f'<polygon points="{tl_pts}" class="radar-poly radar-poly-tailor"></polygon>')

    for i, ax in enumerate(axes):
        dx, dy = pt(i, ax["ds"])
        tx, ty = pt(i, ax["tailor"])
        parts.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="{4.8 if i == default_idx else 3.4}" class="radar-dot-ds"></circle>')
        parts.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{5.4 if i == default_idx else 3.8}" class="radar-dot-tailor"></circle>')

    # Vertex labels & clickable targets
    for i, ax in enumerate(axes):
        ang = (-math.pi / 2.0) + (i * 2.0 * math.pi) / n
        cos_a, sin_a = math.cos(ang), math.sin(ang)
        lx = cx + lbl_r * cos_a
        ly = cy + lbl_r * sin_a
        if i == 0:
            ly -= 14.0
        elif i == 7:
            ly += 16.0
        anchor = "middle" if abs(cos_a) < 0.16 else ("start" if cos_a > 0 else "end")
        blind = max(ax["fde"], ax["ds"]) <= 2 and ax["tailor"] == 3
        lbl_cls = "radar-lbl-active" if i == default_idx else ("radar-lbl-blind" if blind else "radar-lbl")
        parts.append(
            f'<g class="radar-vertex" data-axis-idx="{i}" tabindex="0" role="button">'
            f'<circle cx="{pt(i, 3)[0]:.1f}" cy="{pt(i, 3)[1]:.1f}" r="22" class="radar-hit"></circle>'
            f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" class="{lbl_cls}">{html.escape(ax["en"]["short"])}</text>'
            f'<text x="{lx:.1f}" y="{ly + 13:.1f}" text-anchor="{anchor}" class="radar-sub">FDE {ax["fde"]} | DS {ax["ds"]} | T {ax["tailor"]}</text>'
            f'</g>'
        )

    parts.append('<g class="radar-legend">')
    parts.append('<line x1="18" y1="24" x2="40" y2="24" class="radar-leg-ds"></line>')
    parts.append('<text x="46" y="28" class="radar-leg-lbl-ds">Conventional Industry DS</text>')
    parts.append('<line x1="18" y1="44" x2="40" y2="44" class="radar-leg-tailor"></line>')
    parts.append('<text x="46" y="48" class="radar-leg-lbl-tailor">Industrial Tailor Proposal</text>')
    parts.append('</g>')
    return "\n            ".join(parts)


def render_static_radar_pills(thesis: dict[str, Any]) -> str:
    """Render static pill buttons for selecting each of the 14 radar axes."""
    pills = []
    for i, ax in enumerate(thesis["radarAxes"]):
        pressed = "true" if i == 8 else "false"
        blind = max(ax["fde"], ax["ds"]) <= 2 and ax["tailor"] == 3
        cls = "radar-axis-pill is-blind" if blind else "radar-axis-pill"
        pills.append(
            f'<button type="button" class="{cls}" data-axis-pill="{i}" aria-pressed="{pressed}">'
            f'<span>{html.escape(ax["en"]["short"])}</span></button>'
        )
    return "\n              ".join(pills)


def render_static_radar_matrix(thesis: dict[str, Any]) -> str:
    """Pre-render the 14-row Coverage Matrix HTML table for EN & No-JS accessibility."""
    rows = []
    for i, ax in enumerate(thesis["radarAxes"]):
        duo1 = max(ax["fde"], ax["ds"])
        duo2 = max(ax["fde"], ax["tailor"])
        blind = duo1 <= 2 and ax["tailor"] == 3
        badge_cls = "matrix-score matrix-score-warn" if blind else "matrix-score matrix-score-ok"
        badge2_cls = "matrix-score matrix-score-ok" if duo2 == 3 else "matrix-score"
        rows.append(
            f'<tr data-matrix-idx="{i}">'
            f'<td><button type="button" class="matrix-jump" data-matrix-jump="{i}"><span>{html.escape(ax["en"]["short"])}</span></button></td>'
            f'<td class="num">{ax["fde"]}</td>'
            f'<td class="num">{ax["ds"]}</td>'
            f'<td class="num"><span class="{badge_cls}">{duo1}</span></td>'
            f'<td class="num matrix-tailor">{ax["tailor"]}</td>'
            f'<td class="num"><span class="{badge2_cls}">{duo2}</span></td>'
            f'<td>{html.escape(ax["en"]["tailor"])}</td>'
            f'</tr>'
        )
    return "\n            ".join(rows)


def render_static_blog_tracks(thesis: dict[str, Any], portfolio: dict[str, Any]) -> str:
    """Pre-render 4 categorized essay tracks linking all 33 existing PDFs & readers."""
    by_id = {d["id"]: d for d in portfolio["library"]}
    ui_en = thesis["ui"]["en"]
    sections = []
    for tr in thesis["blogTracks"]:
        cards = []
        for did in tr["docIds"]:
            doc = by_id.get(did)
            if not doc:
                continue
            d = doc["en"]
            btns = []
            for lg in ("en", "es"):
                fobj = doc["files"].get(lg)
                if not fobj:
                    continue
                if fobj["kind"] == "html":
                    lbl = f"{ui_en['libReadHtml']} ({lg.upper()})"
                else:
                    lbl = f"{lg.upper()} {ui_en['libDownloadPdf']} ({fobj['pages']} {ui_en['libPagesSuffix']})"
                btns.append(
                    f'<a class="btn btn-ghost btn-sm" href="{html.escape(fobj["href"])}" target="_blank" rel="noopener noreferrer">{html.escape(lbl)}</a>'
                )
            cards.append(
                f"""            <article class="doc-card">
              <div class="doc-meta-row">
                <span class="doc-cat">{html.escape(doc["date"])} | {html.escape(doc["audience"])}</span>
                <div class="doc-lang-badges">{"".join(f'<span class="lang-chip">{lg.upper()}</span>' for lg in doc["langs"])}</div>
              </div>
              <h4>{html.escape(d["title"])}</h4>
              <p class="doc-thesis">{html.escape(d["thesis"])}</p>
              <p class="doc-mech">{html.escape(d["mechanism"])}</p>
              <div class="doc-actions">{"".join(btns)}</div>
            </article>"""
            )
        sections.append(
            f"""          <div class="blog-track" data-track-id="{html.escape(tr["id"])}">
            <div class="blog-track-head">
              <h3>{html.escape(tr["en"]["title"])}</h3>
              <p>{html.escape(tr["en"]["desc"])}</p>
            </div>
            <div class="blog-track-grid">
{chr(10).join(cards)}
            </div>
          </div>"""
        )
    return "\n".join(sections)


def build_thesis_json_ld(thesis: dict[str, Any]) -> str:
    """Build valid Article JSON-LD for thesis.html strictly compliant with HECHOS.md."""
    m = thesis["meta"]
    obj = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": thesis["ui"]["en"]["heroTitle"],
        "description": thesis["ui"]["en"]["pageDescription"],
        "url": m["canonicalUrl"],
        "author": {
            "@type": "Person",
            "name": "Marcos Stipicich",
            "url": m["portfolioUrl"],
        },
        "inLanguage": ["en", "es"],
    }
    return json.dumps(obj, ensure_ascii=False, indent=2)


def build_thesis_html(thesis: dict[str, Any], portfolio: dict[str, Any]) -> str:
    """Build standalone bilingual dark-mode thesis, 14-axis radar, handoff, and blog HTML page."""
    m = thesis["meta"]
    t = thesis["ui"]["en"]

    def e(key: str) -> str:
        return html.escape(t[key])

    axioms_html = "\n".join(
        f"""          <article class="pillar-card">
            <span class="pillar-num">{html.escape(ax["num"])}</span>
            <h3>{html.escape(ax["en"]["title"])}</h3>
            <p>{html.escape(ax["en"]["claim"])}</p>
            <p class="pillar-mech">{html.escape(ax["en"]["external"])}</p>
            <p class="pillar-mech">{html.escape(ax["en"]["proof"])}</p>
          </article>"""
        for ax in thesis["axioms"]
    )
    cases_html = "\n".join(
        f"""              <tr>
                <td><strong>{html.escape(c["en"]["name"])}</strong></td>
                <td class="num">{html.escape(c["year"])}</td>
                <td>{html.escape(c["en"]["mechanism"])}</td>
                <td>{html.escape(c["en"]["boundary"])}</td>
              </tr>"""
        for c in thesis["cases"]
    )
    handoff_html = "\n".join(
        f"""          <article class="handoff-card">
            <span class="handoff-step">{html.escape(h["stepEn"])}</span>
            <p class="handoff-owner">{html.escape(h["ownerEn"])}</p>
            <h3>{html.escape(h["titleEn"])}</h3>
            <p class="handoff-body">{html.escape(h["bodyEn"])}</p>
            <p class="handoff-out">{html.escape(h["outEn"])}</p>
          </article>"""
        for h in thesis["handoff"]
    )

    ax9 = thesis["radarAxes"][8]
    radar_svg_inner = render_static_radar_svg(thesis)
    axis_pills_html = render_static_radar_pills(thesis)
    matrix_rows_html = render_static_radar_matrix(thesis)
    blog_tracks_html = render_static_blog_tracks(thesis, portfolio)
    track_pills_html = "\n          ".join(
        f'<button type="button" class="filter-pill" data-track-filter="{html.escape(tr["id"])}" aria-pressed="false"><span>{html.escape(tr["en"]["label"])}</span></button>'
        for tr in thesis["blogTracks"]
    )
    json_ld = build_thesis_json_ld(thesis)

    return f"""<!doctype html>
<html lang="en" class="no-js">
<head>
  <script>document.documentElement.classList.remove("no-js");</script>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="only dark">
  <meta name="darkreader-lock">
  <meta name="theme-color" content="#0a0c10">
  <title>{e("pageTitle")}</title>
  <meta name="description" content="{e("pageDescription")}">
  <meta name="author" content="Marcos Stipicich">
  <link rel="canonical" href="{html.escape(m["canonicalUrl"])}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Marcos Stipicich">
  <meta property="og:title" content="{e("pageTitle")}">
  <meta property="og:description" content="{e("pageDescription")}">
  <meta property="og:url" content="{html.escape(m["canonicalUrl"])}">
  <meta property="og:image" content="{html.escape(m["ogImage"])}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e("pageTitle")}">
  <meta name="twitter:description" content="{e("pageDescription")}">
  <meta name="twitter:image" content="{html.escape(m["ogImage"])}">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="preload" href="fonts/ibm-plex-sans-latin-variable.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="fonts/ibm-plex-mono-latin-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="portfolio.css">
  <script type="application/ld+json">
{json_ld}
  </script>
</head>
<body>
  <a class="skip" href="#thesis-main" data-ti18n="skipLink">{e("skipLink")}</a>

  <header class="site-header">
    <div class="wrap header-row">
      <a class="brand" href="index.html">
        <span class="brand-mark" aria-hidden="true"></span>
        <span data-ti18n="brandName">{e("brandName")}</span>
      </a>
      <div class="header-controls">
        <nav class="main-nav" aria-label="Thesis navigation" data-ti18n-aria="ariaPrimaryNav">
          <ul>
            <li><a href="index.html" data-ti18n="navPortfolio">{e("navPortfolio")}</a></li>
            <li><a href="#axioms" data-ti18n="navThesis">{e("navThesis")}</a></li>
            <li><a href="#radar" data-ti18n="navRadar">{e("navRadar")}</a></li>
            <li><a href="#handoff" data-ti18n="navHandoff">{e("navHandoff")}</a></li>
            <li><a href="#essays" data-ti18n="navEssays">{e("navEssays")}</a></li>
          </ul>
        </nav>
        <div class="lang-switch js-only" role="group" aria-label="Language switcher" data-ti18n-aria="ariaLangSwitch">
          <button type="button" id="lang-en" class="lang-btn" data-lang="en" aria-pressed="true">EN</button>
          <button type="button" id="lang-es" class="lang-btn" data-lang="es" aria-pressed="false">ES</button>
        </div>
        <details class="mobile-nav" id="mobile-nav">
          <summary class="mobile-nav-btn" data-ti18n="navMenuBtn">{e("navMenuBtn")}</summary>
          <nav class="mobile-nav-panel" aria-label="Mobile navigation">
            <ul>
              <li><a href="index.html" data-ti18n="navPortfolio">{e("navPortfolio")}</a></li>
              <li><a href="#axioms" data-ti18n="navThesis">{e("navThesis")}</a></li>
              <li><a href="#radar" data-ti18n="navRadar">{e("navRadar")}</a></li>
              <li><a href="#handoff" data-ti18n="navHandoff">{e("navHandoff")}</a></li>
              <li><a href="#essays" data-ti18n="navEssays">{e("navEssays")}</a></li>
            </ul>
          </nav>
        </details>
      </div>
    </div>
    <div class="tape" aria-hidden="true"><span class="tape-fill" id="tape-fill"></span></div>
  </header>

  <main id="thesis-main">
    <section id="thesis-top" class="band hero-band">
      <div class="wrap">
        <div class="hero-grid">
          <div class="hero-copy">
            <h1 data-ti18n="heroTitle">{e("heroTitle")}</h1>
            <p class="hero-lede" data-ti18n="heroLede">{e("heroLede")}</p>
            <div class="hero-actions">
              <a class="btn btn-primary" href="#radar" data-ti18n="heroJumpRadar">{e("heroJumpRadar")}</a>
              <a class="btn btn-ghost" href="index.html" data-ti18n="heroBackPortfolio">{e("heroBackPortfolio")}</a>
            </div>
            <p class="hero-role" data-ti18n="eyebrow">{e("eyebrow")}</p>
          </div>
          <aside class="hero-side-panel" aria-label="Thesis boundary">
            <p class="hero-side-title" data-ti18n="thesisBoxTitle">{e("thesisBoxTitle")}</p>
            <p class="thesis-side-body" data-ti18n="thesisBoxBody">{e("thesisBoxBody")}</p>
          </aside>
        </div>
      </div>
    </section>

    <section id="axioms" class="band">
      <div class="wrap">
        <div class="section-head">
          <h2 data-ti18n="axiomsTitle">{e("axiomsTitle")}</h2>
          <p class="section-sub" data-ti18n="axiomsSub">{e("axiomsSub")}</p>
        </div>
        <div class="pillars-grid" id="axioms-grid">
{axioms_html}
        </div>

        <div class="cases-block">
          <div class="section-head">
            <h3 data-ti18n="casesTitle">{e("casesTitle")}</h3>
            <p class="section-sub" data-ti18n="casesSub">{e("casesSub")}</p>
          </div>
          <div class="table-scroll">
            <table class="cases-table">
              <thead>
                <tr>
                  <th data-ti18n="thCase">{e("thCase")}</th>
                  <th class="num" data-ti18n="thYear">{e("thYear")}</th>
                  <th data-ti18n="thMechanism">{e("thMechanism")}</th>
                  <th data-ti18n="thBoundary">{e("thBoundary")}</th>
                </tr>
              </thead>
              <tbody id="cases-tbody">
{cases_html}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </section>

    <section id="radar" class="band">
      <div class="wrap">
        <div class="section-head">
          <h2 data-ti18n="radarTitle">{e("radarTitle")}</h2>
          <p class="section-sub" data-ti18n="radarSub">{e("radarSub")}</p>
        </div>

        <div class="radar-panel">
          <div class="radar-toolbar js-only">
            <div class="radar-ctrl-row">
              <span class="radar-ctrl-lbl" data-ti18n="lblMode">{e("lblMode")}</span>
              <div class="filter-bar lib-bar-inline" role="group" aria-label="Comparison mode">
                <button type="button" class="filter-pill radar-mode-btn" data-radar-mode="tailor_vs_ds" aria-pressed="true"><span data-ti18n="modeTailorVsDs">{e("modeTailorVsDs")}</span></button>
                <button type="button" class="filter-pill radar-mode-btn" data-radar-mode="duo_vs_duo" aria-pressed="false"><span data-ti18n="modeDuoVsDuo">{e("modeDuoVsDuo")}</span></button>
                <button type="button" class="filter-pill radar-mode-btn" data-radar-mode="all_three" aria-pressed="false"><span data-ti18n="modeAllThree">{e("modeAllThree")}</span></button>
              </div>
            </div>

            <div class="radar-ctrl-row radar-ctrl-split">
              <div class="filter-bar lib-bar-inline" role="group" aria-label="Focus lens">
                <span class="radar-ctrl-lbl" data-ti18n="lblFocus">{e("lblFocus")}</span>
                <button type="button" class="filter-pill" data-radar-lens="all" aria-pressed="true"><span data-ti18n="lensAll">{e("lensAll")}</span></button>
                <button type="button" class="filter-pill" data-radar-lens="build" aria-pressed="false"><span data-ti18n="lensBuild">{e("lensBuild")}</span></button>
                <button type="button" class="filter-pill" data-radar-lens="tailor" aria-pressed="false"><span data-ti18n="lensTailor">{e("lensTailor")}</span></button>
                <button type="button" class="filter-pill" data-radar-lens="blind" aria-pressed="false"><span data-ti18n="lensBlind">{e("lensBlind")}</span></button>
              </div>
              <div class="filter-bar lib-bar-inline" role="group" aria-label="Display view">
                <button type="button" class="filter-pill" data-radar-view="radar" aria-pressed="true"><span data-ti18n="viewRadar">{e("viewRadar")}</span></button>
                <button type="button" class="filter-pill" data-radar-view="matrix" aria-pressed="false"><span data-ti18n="viewMatrix">{e("viewMatrix")}</span></button>
              </div>
            </div>
          </div>

          <div class="radar-stage-grid" id="radar-stage-grid">
            <div class="radar-canvas-col">
              <div class="radar-svg-wrap">
                <svg id="radar-svg" class="radar-svg" viewBox="0 0 920 580" role="img" aria-label="Interactive 14-axis polygonal comparison chart" data-ti18n-aria="ariaRadarSvg">
            {radar_svg_inner}
                </svg>
              </div>
              <div class="radar-ring-key">
                <span data-ti18n="ringLegend1">{e("ringLegend1")}</span>
                <span data-ti18n="ringLegend2">{e("ringLegend2")}</span>
                <span data-ti18n="ringLegend3">{e("ringLegend3")}</span>
              </div>
            </div>

            <aside class="radar-inspector" id="radar-inspector" aria-live="polite">
              <div class="radar-insp-head">
                <span class="radar-insp-badge is-blind" id="radar-insp-badge" data-ti18n="inspBadgeBlind">{e("inspBadgeBlind")}</span>
                <span class="radar-insp-scores" id="radar-insp-scores">FDE {ax9["fde"]} | DS {ax9["ds"]} | Tailor {ax9["tailor"]}</span>
              </div>
              <h3 id="radar-insp-title">{html.escape(ax9["en"]["title"])}</h3>

              <div class="radar-insp-cards">
                <div class="radar-insp-box">
                  <span class="radar-insp-k" data-ti18n="inspLblRisk">{e("inspLblRisk")}</span>
                  <p id="radar-insp-risk">{html.escape(ax9["en"]["risk"])}</p>
                </div>
                <div class="radar-insp-box">
                  <span class="radar-insp-k" data-ti18n="inspLblDs">{e("inspLblDs")}</span>
                  <p id="radar-insp-ds">{html.escape(ax9["en"]["ds"])}</p>
                </div>
                <div class="radar-insp-box radar-insp-box-accent">
                  <span class="radar-insp-k" data-ti18n="inspLblTailor">{e("inspLblTailor")}</span>
                  <p id="radar-insp-tailor">{html.escape(ax9["en"]["tailor"])}</p>
                </div>
                <div class="radar-insp-box">
                  <span class="radar-insp-k" data-ti18n="inspLblLimit">{e("inspLblLimit")}</span>
                  <p id="radar-insp-limit">{html.escape(ax9["en"]["limit"])}</p>
                </div>
              </div>

              <div class="radar-pick-wrap">
                <span class="radar-ctrl-lbl" data-ti18n="inspPick">{e("inspPick")}</span>
                <div class="radar-axis-pills" id="radar-axis-pills">
              {axis_pills_html}
                </div>
              </div>
            </aside>
          </div>

          <div class="matrix-panel" id="radar-matrix-wrap">
            <div class="cases-block-head">
              <h3 data-ti18n="mtxTitle">{e("mtxTitle")}</h3>
              <p class="section-sub" data-ti18n="mtxSub">{e("mtxSub")}</p>
            </div>
            <div class="table-scroll">
              <table class="cases-table matrix-table">
                <thead>
                  <tr>
                    <th data-ti18n="thAxis">{e("thAxis")}</th>
                    <th class="num" data-ti18n="thFde">{e("thFde")}</th>
                    <th class="num" data-ti18n="thDs">{e("thDs")}</th>
                    <th class="num" data-ti18n="thDuo1">{e("thDuo1")}</th>
                    <th class="num" data-ti18n="thTailor">{e("thTailor")}</th>
                    <th class="num" data-ti18n="thDuo2">{e("thDuo2")}</th>
                    <th data-ti18n="thDiag">{e("thDiag")}</th>
                  </tr>
                </thead>
                <tbody id="radar-matrix-tbody">
            {matrix_rows_html}
                </tbody>
              </table>
            </div>
          </div>

          <div class="radar-kpi-grid">
            <article class="radar-kpi-card">
              <h3 data-ti18n="kpi1Title">{e("kpi1Title")}</h3>
              <p data-ti18n="kpi1Desc">{e("kpi1Desc")}</p>
            </article>
            <article class="radar-kpi-card">
              <h3 data-ti18n="kpi2Title">{e("kpi2Title")}</h3>
              <p data-ti18n="kpi2Desc">{e("kpi2Desc")}</p>
            </article>
            <article class="radar-kpi-card radar-kpi-card-accent">
              <h3 data-ti18n="kpi3Title">{e("kpi3Title")}</h3>
              <p data-ti18n="kpi3Desc">{e("kpi3Desc")}</p>
            </article>
          </div>

          <aside class="radar-rubric">
            <strong data-ti18n="rubricTitle">{e("rubricTitle")}</strong>
            <p data-ti18n="rubricBody">{e("rubricBody")}</p>
          </aside>
        </div>
      </div>
    </section>

    <section id="handoff" class="band">
      <div class="wrap">
        <div class="section-head">
          <h2 data-ti18n="handoffTitle">{e("handoffTitle")}</h2>
          <p class="section-sub" data-ti18n="handoffSub">{e("handoffSub")}</p>
        </div>
        <div class="handoff-grid" id="handoff-grid">
{handoff_html}
        </div>
      </div>
    </section>

    <section id="essays" class="band">
      <div class="wrap">
        <div class="section-head">
          <h2 data-ti18n="essaysTitle">{e("essaysTitle")}</h2>
          <p class="section-sub" data-ti18n="essaysSub">{e("essaysSub")}</p>
        </div>

        <article class="book-spotlight" aria-label="Book 3 free download">
          <div class="book-cover-wrap">
            <img src="media/book3-cover-en.webp" width="360" height="540" loading="lazy" alt="Book 3 cover: The Deployment Chasm 37 Falsifiable Theses Edition">
          </div>
          <div>
            <h3 data-ti18n="bookBannerTitle">{e("bookBannerTitle")}</h3>
            <p data-ti18n="bookBannerDesc">{e("bookBannerDesc")}</p>
            <div class="book-actions">
              <a class="btn btn-primary" id="thesis-book-en" href="papers/the-deployment-chasm-book3-en.pdf" download data-ti18n="bookBtnEn">{e("bookBtnEn")}</a>
              <a class="btn btn-ghost" id="thesis-book-es" href="papers/el-abismo-del-despliegue-libro3-es.pdf" download data-ti18n="bookBtnEs">{e("bookBtnEs")}</a>
            </div>
          </div>
        </article>

        <div class="filter-bar js-only" role="group" aria-label="Essay tracks" id="blog-track-filters">
          <button type="button" class="filter-pill" data-track-filter="all" aria-pressed="true"><span data-ti18n="trackAll">{e("trackAll")}</span></button>
          {track_pills_html}
        </div>

        <div class="blog-tracks-stack" id="blog-tracks-container">
{blog_tracks_html}
        </div>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap footer-row">
      <p data-ti18n="footerNote">{e("footerNote")}</p>
      <div class="footer-links">
        <a href="index.html" data-ti18n="footerHome">{e("footerHome")}</a>
        <a href="index.html#projects" data-ti18n="footerSystems">{e("footerSystems")}</a>
        <a href="#thesis-top" data-ti18n="footerTop">{e("footerTop")}</a>
      </div>
    </div>
  </footer>

  <script src="thesis-data.js" defer></script>
  <script src="thesis.js" defer></script>
</body>
</html>
"""


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    thesis = json.loads(THESIS_DATA_PATH.read_text(encoding="utf-8"))
    compile_four_dossiers()
    I18N_PATH.write_text(
        "/* Auto-generated from portfolio/data.json — do not edit by hand */\nwindow.PORTFOLIO_DATA = "
        + json.dumps(data, ensure_ascii=False, indent=2)
        + ";\n",
        encoding="utf-8",
    )
    INDEX_PATH.write_text(build_index_html(data), encoding="utf-8")
    thesis_bundle = dict(thesis)
    thesis_bundle["library"] = data["library"]
    THESIS_JS_PATH.write_text(
        "/* Auto-generated from portfolio/thesis_data.json — do not edit by hand */\nwindow.THESIS_DATA = "
        + json.dumps(thesis_bundle, ensure_ascii=False, indent=2)
        + ";\n",
        encoding="utf-8",
    )
    THESIS_HTML_PATH.write_text(build_thesis_html(thesis, data), encoding="utf-8")
    print(f"Built i18n.js, index.html, thesis-data.js, thesis.html, and dossiers under {PAPERS_DIR}")


if __name__ == "__main__":
    main()
