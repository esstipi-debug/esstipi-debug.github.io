"""Veracity, bilingual i18n parity, No-JS SSR, isolation, OG metadata, decision math, and visual hygiene tests for /portfolio/."""
from __future__ import annotations

import json
import pathlib
import re
import subprocess

from bs4 import BeautifulSoup
import fitz
from PIL import Image, ImageStat

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
PORTFOLIO_DIR = REPO_ROOT / "portfolio"
DATA_JSON = PORTFOLIO_DIR / "data.json"
INDEX_HTML = PORTFOLIO_DIR / "index.html"
THESIS_DATA_JSON = PORTFOLIO_DIR / "thesis_data.json"
THESIS_HTML = PORTFOLIO_DIR / "thesis.html"
THESIS_DATA_JS = PORTFOLIO_DIR / "thesis-data.js"
THESIS_JS = PORTFOLIO_DIR / "thesis.js"
PORTFOLIO_CSS = PORTFOLIO_DIR / "portfolio.css"
I18N_JS = PORTFOLIO_DIR / "i18n.js"
APP_JS = PORTFOLIO_DIR / "app.js"
FILES_DIR = PORTFOLIO_DIR / "files"
PAPERS_DIR = PORTFOLIO_DIR / "papers"
FONTS_DIR = PORTFOLIO_DIR / "fonts"
MEDIA_DIR = PORTFOLIO_DIR / "media"
OG_CARD = PORTFOLIO_DIR / "og-card.png"

GUARDRAIL_READERS = (
    "deterministic-guardrails-architecture-en.html",
    "deterministic-guardrails-manual-en.html",
    "guardrails-deterministas-arquitectura-es.html",
    "guardrails-deterministas-manual-es.html",
    "analisis-stpa-kern-odoo-es.html",
)

DOSSIER_READERS = (
    "operational-record-synthesis-en.html",
    "not-received-but-delivered-en.html",
    "holy-oly-ux-postmortem-en.html",
    "provenance-graphs-dag-validator-en.html",
    "audit-rollback-ledger-en.html",
    "auditoria-rollback-ledger-es.html",
    "think-like-a-thief-en.html",
    "pensar-como-ladron-es.html",
)

ALL_READERS = GUARDRAIL_READERS + DOSSIER_READERS

WEBP_MEDIA = (
    "studio-3d-preview.webp",
    "book3-cover-en.webp",
    "field-arch-cover-en.webp",
    "toll-bridge-cover.webp",
)

# Compliance patterns (HECHOS.md & MARCO-INTERNO-EXTERNO.md)
CREDENCIALES = re.compile(
    r"\b(?:IELTS|TOEFL|TOEIC|CEFR|Cambridge|A1|A2|B1|B2|C2|BBA|MBA|MSc|BSc|PhD|RMIT|Greenwich|"
    r"CSCP|CPIM|CPSM|CLTD|APICS|ASCM|PMP|Mausi Sebess|diplom\w*|degrees?|bachelor\w*|master['’]s|"
    r"masters? degree|master of (?:science|business|arts)|mag[ií]ster\w*|licenciatura|universi\w*|"
    r"posgrado\w*|postgrado\w*|egresad\w*|graduad\w*|t[ií]tulos? (?:universitari|profesional|de grado)\w*|"
    r"certif\w*|belts?|cintur[oó]n\w*|licencias?|licensed|licen[cs]es?|full-time study|estudio intensivo|"
    r"courses?|cursos?)\b",
    re.I,
)
EDUCATION_MENTIONS = re.compile(
    r"\b(?:transcripts?|educational|académic\w*|academi\w*|studies)\b",
    re.I,
)
CASOS_INTERNOS_68 = re.compile(
    r"\bATM\b|\bcash machine\b|\bbalance inquiry\b|\bairline\w*|\bflight\s+seat\b|"
    r"\bBPI\s+Sports\b|\bsupplement\w*|\bsuplement\w*|\bLey\s+del\s+Consumidor\b|\bcajero\s+autom[aá]tic\w*\b",
    re.I,
)
CASOS_INTERNOS_68_PDFS = re.compile(
    r"\bATM\b|\bcash machine\b|\bbalance inquiry\b|\bflight\s+seat\b|\bseat\s+bypass\b|"
    r"\bBPI\s+Sports\b|\bLey\s+del\s+Consumidor\b|\bcajero\s+autom[aá]tic\w*\b",
    re.I,
)
HACK_COLOQUIAL = re.compile(r"\b(?:hack\w*|pentest\w*|ethical hack\w*)\b", re.I)
VETOS_PROSA = re.compile(
    r"\b(?:disruptiv\w*|synerg\w*|sinerg\w*|empower\w*|empoder\w*|unlock\w*|desbloque\w*|"
    r"leverag\w*|apalanc\w*|transform\w*|revolutioni[sz]\w*|revolucion\w*|game.?changer|"
    r"passionate about|results.driven|proven track record|historial probado|unicorn\w*|"
    r"world.class|clase mundial|cutting.edge|vanguardia|state[- ]of[- ]the[- ]art|"
    r"seamless(?:ly)?|unparalleled)\b",
    re.I,
)
INTERNAL_TAGS = re.compile(
    r"\bPENDING_HUMAN_OWNER\b|\bThe\s+Vaccine\b|\bLa\s+Vacuna\b",
    re.I,
)
SOBREDICHOS = (
    r"\b(?:one|1)[- ]click\b|\bun clic\b|\b1 clic\b",
    r"cryptographic|criptogr[aá]fic",
    r"\bLed a 50,000\+? SKU|\bLider[eé] el cutover",
    r"working capital|working-capital|capital de trabajo",
    r"operational knowledge graph|operational graph|grafo operacional|grafo de conocimiento operacional",
    r"\b13 (?:yrs|years|a[nñ]os) (?:in|en) (?:wms/erp )?cutovers",
    r"wms/erp cutovers|cutovers wms/erp|WMS/ERP transitions|WMS transitions",
    r"\bManhattan WMS\b",
    r"Managed a \$?100M|Managed a USD 100M",
    r"HMAC-verified Odoo writebacks",
)
NEGACION = re.compile(r"\b(zero|never|no|cero|jam[aá]s|sin|nunca)\b", re.I)
COMMERCIAL_BANNED = re.compile(
    r"\bper (?:hour|day|month)\b|\bpor hora\b|\bEngagements\b|engagements/|working-terms/|"
    r"linchpin\.fly\.dev/paquetes|USD\s*250\b|USD\s*1,200\b|USD\s*6,000\b|USD\s*8,500\b|\.\./landpage/|\.\./atlas/",
    re.I,
)
BENIGNOS_READERS = re.compile(
    r"\ben curso\b|\bof course\b|\bGuardrail Certification\b|\bR[uú]brica de Certificaci[oó]n\b|"
    r"\bcertified clearance\b|\bbalanza industrial certificada\b|\bMIT licen[cs]e\b|\bGNU General Public License\b|"
    r"\bCC BY-NC-SA 4\.0\b|\blicence\b|\blicense\b|\bcatalog\s+of\b|\bcase studies\b|\bCase Study\b|"
    r"\bEstudios?\b|\bstudies\b|\bstudied\b|\bestudi[oó]\b|\bUniversity of Minnesota\b|"
    r"\bcertification irregularities\b|\birregularidades de certificaci[oó]n\b|\bcertificates?\b",
    re.I,
)


def _load_portfolio_data() -> dict:
    script = (
        "const fs=require('fs'), vm=require('vm');"
        "const code=fs.readFileSync(process.argv[1],'utf8');"
        "const sandbox={window:{}};"
        "vm.runInNewContext(code, sandbox);"
        "process.stdout.write(JSON.stringify(sandbox.window.PORTFOLIO_DATA));"
    )
    res = subprocess.run(
        ["node", "-e", script, str(I18N_JS)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return json.loads(res.stdout)


def _visible_html_text(html_text: str) -> str:
    soup = BeautifulSoup(html_text, "html.parser")
    for tag in soup(["script", "style"]):
        tag.decompose()
    return re.sub(r"\s+", " ", soup.get_text(" ")).strip()


def _collect_strings(obj) -> list[str]:
    out: list[str] = []
    if isinstance(obj, str):
        out.append(obj)
    elif isinstance(obj, list):
        for v in obj:
            out.extend(_collect_strings(v))
    elif isinstance(obj, dict):
        for v in obj.values():
            out.extend(_collect_strings(v))
    return out


def test_portfolio_core_files_and_dark_theme_enforced() -> None:
    for path in (
        DATA_JSON,
        INDEX_HTML,
        PORTFOLIO_CSS,
        I18N_JS,
        APP_JS,
        PORTFOLIO_DIR / "favicon.svg",
        FONTS_DIR / "ibm-plex-sans-latin-variable.woff2",
        FONTS_DIR / "ibm-plex-mono-latin-400.woff2",
    ):
        assert path.is_file() and path.stat().st_size > 0, f"Missing or empty asset: {path}"

    # data.json and i18n.js must be in sync
    assert json.loads(DATA_JSON.read_text(encoding="utf-8")) == _load_portfolio_data()

    html_txt = INDEX_HTML.read_text(encoding="utf-8")
    assert '<html lang="en" class="no-js">' in html_txt
    assert '<meta name="color-scheme" content="only dark">' in html_txt
    assert '<meta name="darkreader-lock">' in html_txt
    assert "prefers-color-scheme" not in html_txt
    assert '<script src="i18n.js" defer></script>' in html_txt
    assert '<script src="app.js" defer></script>' in html_txt

    css_raw = PORTFOLIO_CSS.read_text(encoding="utf-8")
    first_line = next(line.strip() for line in css_raw.splitlines() if line.strip())
    assert first_line.startswith("/* Hallmark"), "CSS line 1 must carry Hallmark stamp"
    css_no_comments = re.sub(r"/\*.*?\*/", "", css_raw, flags=re.S)
    assert "color-scheme: only dark" in css_no_comments
    assert "prefers-color-scheme" not in css_no_comments
    assert "overflow-x: clip" in css_no_comments
    assert ":focus-visible" in css_no_comments
    assert ":disabled" in css_no_comments
    assert "prefers-reduced-motion: reduce" in css_no_comments
    assert "transition: all" not in css_no_comments
    assert "backdrop-filter" not in css_no_comments

    # Token discipline beyond :root
    after_root = css_no_comments.split(":root {", 1)[1].split("}", 1)[1]
    assert not re.search(r"#[0-9a-fA-F]{3,8}\b", after_root), "Literal hex color past :root in portfolio.css"
    assert not re.search(r"\brgba?\(", after_root), "Literal rgb/rgba color past :root in portfolio.css"
    assert '"IBM Plex' not in after_root, "Literal font-family past :root in portfolio.css"


def test_social_og_and_json_ld_metadata() -> None:
    soup = BeautifulSoup(INDEX_HTML.read_text(encoding="utf-8"), "html.parser")
    required_og = {
        "og:type": "profile",
        "og:site_name": "Marcos Stipicich",
        "og:url": "https://esstipi-debug.github.io/portfolio/",
        "og:image": "https://esstipi-debug.github.io/portfolio/og-card.png",
        "og:image:width": "1200",
        "og:image:height": "630",
    }
    for prop, expected in required_og.items():
        tag = soup.find("meta", attrs={"property": prop})
        assert tag and tag.get("content") == expected, f"Bad/missing {prop}"

    for prop in ("og:title", "og:description"):
        tag = soup.find("meta", attrs={"property": prop})
        assert tag and tag.get("content"), f"Missing {prop}"

    tw = soup.find("meta", attrs={"name": "twitter:card"})
    assert tw and tw.get("content") == "summary_large_image"

    ld_tag = soup.find("script", attrs={"type": "application/ld+json"})
    assert ld_tag and ld_tag.string
    ld = json.loads(ld_tag.string)
    assert ld["@type"] == "ProfilePage"
    assert ld["mainEntity"]["@type"] == "Person"
    assert ld["mainEntity"]["name"] == "Marcos Stipicich"
    assert not re.search(r"\bSAP\b|\bOracle\b", json.dumps(ld), re.I)

    assert OG_CARD.is_file()
    with Image.open(OG_CARD) as im:
        assert im.size == (1200, 630)
        assert ImageStat.Stat(im.convert("L")).mean[0] < 90


def test_static_no_js_prerender_and_media_assets() -> None:
    soup = BeautifulSoup(INDEX_HTML.read_text(encoding="utf-8"), "html.parser")
    assert len(soup.select("#timeline-list article.timeline-row")) >= 7
    assert len(soup.select("#card-plays-grid button.play-card")) == 3
    assert len(soup.select("#projects-grid article.project-card")) == 6
    assert len(soup.select("#library-grid article.doc-card")) == 6
    assert len(soup.select("#claims-yes-list li")) == 4
    assert len(soup.select("#claims-no-list li")) == 4
    assert len(soup.select("#cp-mobile-stepper button.cp-step-btn")) == 5

    # Control Plane uses semantic HTML cards & CSS connectors (zero SVG rect force-dark traps)
    assert not soup.select("svg rect"), "SVG <rect> elements risk Dark Reader background inversion"
    cp_nodes = soup.select("#cp-diagram button.cp-node[data-cp]")
    assert len(cp_nodes) == 5
    assert len(soup.select("#cp-diagram .cp-connector")) == 4
    assert soup.select_one("#cp-diagram .cp-veto-label") is not None

    # Empirical chart every label/value localized with data-i18n
    emp_texts = soup.select(".emp-chart [data-i18n]")
    assert len(emp_texts) == 11
    for tnode in emp_texts:
        assert tnode.get("data-i18n"), f"Missing data-i18n on empirical chart node: {tnode.text}"

    # Dark WebP visual assets verified in media/
    for name in WEBP_MEDIA:
        path = MEDIA_DIR / name
        assert path.is_file(), f"Missing dark visual asset: {path}"
        assert path.stat().st_size <= 65 * 1024, f"Oversized WebP ({path.stat().st_size} bytes): {name}"
        with Image.open(path) as im:
            assert ImageStat.Stat(im.convert("L")).mean[0] < 112, f"WebP too bright for dark theme: {name}"


def test_isolation_zero_commercial_or_repo_leakage() -> None:
    for path in (DATA_JSON, INDEX_HTML, I18N_JS, APP_JS, THESIS_DATA_JSON, THESIS_HTML, THESIS_DATA_JS, THESIS_JS):
        txt = path.read_text(encoding="utf-8")
        m = COMMERCIAL_BANNED.search(txt)
        assert not m, f"Commercial/external leak in {path.name}: {m.group(0)}"
        assert "narvi-demo-guide" not in txt, f"Removed demo guide exit leak returned in {path.name}"
        assert "wms cutovers" not in txt.lower(), f"Plural WMS cutovers regression in {path.name}"

    # Confirm tracked root files outside portfolio/ and tests/test_portfolio.py remain clean in git
    res = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "status", "--short"],
        capture_output=True,
        text=True,
        check=True,
    )
    for line in res.stdout.splitlines():
        rel_path = line[3:].strip().strip('"')
        assert rel_path.startswith("portfolio/") or rel_path == "tests/test_portfolio.py", (
            f"Untouched repo invariant violated by modified/untracked file: {line}"
        )


def test_i18n_100_percent_key_parity_en_es() -> None:
    data = _load_portfolio_data()
    ui_en = data["ui"]["en"]
    ui_es = data["ui"]["es"]
    assert set(ui_en.keys()) == set(ui_es.keys()), "Mismatched UI keys between EN and ES"
    for k in ui_en:
        assert isinstance(ui_en[k], str) and ui_en[k].strip(), f"Empty ui.en[{k}]"
        assert isinstance(ui_es[k], str) and ui_es[k].strip(), f"Empty ui.es[{k}]"

    html_txt = INDEX_HTML.read_text(encoding="utf-8")
    attrs = re.findall(r'data-i18n(?:-placeholder|-aria)?="([^"]+)"', html_txt)
    assert attrs, "No data-i18n attributes found in index.html"
    for key in attrs:
        assert key in ui_en and key in ui_es, f"Missing i18n key for HTML attribute: {key}"

    assert len(data["controlPlane"]) == 5
    for cp in data["controlPlane"]:
        assert set(cp["en"].keys()) == set(cp["es"].keys()) == {"step", "inv", "blk", "impl", "linkLabel"}
        assert all(cp["en"][k].strip() and cp["es"][k].strip() for k in cp["en"])

    assert len(data["decisionModel"]["plays"]) == 3
    for pl in data["decisionModel"]["plays"]:
        assert set(pl["en"].keys()) == set(pl["es"].keys()) == {"name", "what", "signoffMeasured", "signoffUnmeasured"}
        assert all(pl["en"][k].strip() and pl["es"][k].strip() for k in pl["en"])

    assert len(data["projects"]) == 6
    for proj in data["projects"]:
        assert set(proj["en"].keys()) == set(proj["es"].keys()) == {
            "title", "badge", "summary", "metrics", "architecture", "solves", "limits"
        }
        assert len(proj["en"]["metrics"]) == len(proj["es"]["metrics"]) >= 3

    assert len(data["library"]) == 33
    assert sum(1 for d in data["library"] if d.get("featured")) == 6
    for doc in data["library"]:
        assert set(doc["en"].keys()) == set(doc["es"].keys()) == {"title", "thesis", "mechanism", "format"}
        assert all(doc["en"][k].strip() and doc["es"][k].strip() for k in doc["en"])
        assert doc["langs"], f"No languages set for {doc['id']}"
        kinds = {v["kind"] for v in doc["files"].values() if isinstance(v, dict) and "kind" in v}
        if kinds == {"html"}:
            assert "pdf" not in doc["en"]["format"].lower() and "pdf" not in doc["es"]["format"].lower(), (
                f"HTML-only doc {doc['id']} mislabeled as PDF: {doc['en']['format']}"
            )


def test_decision_card_deterministic_math() -> None:
    script = (
        "const fs=require('fs'), vm=require('vm');"
        "const listeners={};"
        "const sandbox={window:{localStorage:{getItem:()=>null,setItem:()=>{}},addEventListener:()=>{}},document:{addEventListener:(e,fn)=>{listeners[e]=fn;}}};"
        "vm.runInNewContext(fs.readFileSync(process.argv[1],'utf8'), sandbox);"
        "vm.runInNewContext(fs.readFileSync(process.argv[2],'utf8'), sandbox);"
        "const calc=sandbox.window.__PORTFOLIO_COMPUTE_PLAYS__;"
        "process.stdout.write(JSON.stringify({"
        "  d20:calc(20), d30:calc(30), d40:calc(40), dNull:calc(null)"
        "}));"
    )
    res = subprocess.run(
        ["node", "-e", script, str(I18N_JS), str(APP_JS)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    out = json.loads(res.stdout)

    # 30d baseline reproduces exact documented numbers with Play A #1
    by_id_30 = {r["id"]: r for r in out["d30"]}
    assert (by_id_30["a"]["capUsd"], by_id_30["a"]["coverDays"], by_id_30["a"]["riskUsd"], by_id_30["a"]["rank"]) == (24000, 27, 2219, 1)
    assert (by_id_30["b"]["capUsd"], by_id_30["b"]["coverDays"], by_id_30["b"]["riskUsd"], by_id_30["b"]["rank"]) == (48000, 39, 0, 2)
    assert (by_id_30["c"]["capUsd"], by_id_30["c"]["coverDays"], by_id_30["c"]["riskUsd"], by_id_30["c"]["rank"]) == (0, 15, 11096, 3)

    # 40d stress shifts #1 recommendation dynamically to Play B
    by_id_40 = {r["id"]: r for r in out["d40"]}
    assert by_id_40["b"]["rank"] == 1 and by_id_40["a"]["rank"] == 2

    # Missing lead time fails closed: zero numeric fabrication
    for row in out["dNull"]:
        assert row["riskUsd"] is None and row["scoreUsd"] is None and row["rank"] is None


def test_zero_broken_local_links_and_assets() -> None:
    data = _load_portfolio_data()
    html_txt = INDEX_HTML.read_text(encoding="utf-8")

    for attr in re.findall(r'(?:href|src)="([^"]+)"', html_txt):
        assert not attr.startswith("file:///"), f"Local file:/// URL found in index.html: {attr}"
        if attr.startswith(("http://", "https://", "mailto:", "#")):
            continue
        clean = attr.split("#", 1)[0].split("?", 1)[0]
        target = (PORTFOLIO_DIR / clean).resolve()
        if clean.endswith("/"):
            target = target / "index.html"
        assert target.exists(), f"Broken local link in index.html: {attr} -> {target}"

    referenced_paper_files: set[pathlib.Path] = set()
    for cp in data["controlPlane"]:
        for key in ("linkHrefEn", "linkHrefEs"):
            href = cp[key]
            if not href.startswith(("http://", "https://", "#")):
                target = (PORTFOLIO_DIR / href.split("#", 1)[0]).resolve()
                assert target.exists()
                if target.parent == PAPERS_DIR.resolve():
                    referenced_paper_files.add(target)

    for proj in data["projects"]:
        for lk in proj["links"]:
            for key in ("hrefEn", "hrefEs"):
                href = lk[key]
                assert not href.startswith("file:///")
                if href.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target = (PORTFOLIO_DIR / href.split("#", 1)[0]).resolve()
                if href.endswith("/"):
                    target = target / "index.html"
                assert target.exists(), f"Broken project link {href} -> {target}"
                if target.parent == PAPERS_DIR.resolve():
                    referenced_paper_files.add(target)

    for doc in data["library"]:
        for slot in ("en", "es", "extra"):
            obj = doc["files"].get(slot)
            if not obj:
                continue
            href = obj["href"]
            assert not href.startswith("file:///")
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = (PORTFOLIO_DIR / href.split("#", 1)[0]).resolve()
            if href.endswith("/"):
                target = target / "index.html"
            assert target.exists(), f"Broken library link {href} -> {target}"
            if target.parent == PAPERS_DIR.resolve():
                referenced_paper_files.add(target)

    staged_papers = {p.resolve() for p in PAPERS_DIR.iterdir() if p.is_file()}
    unlinked = staged_papers - referenced_paper_files
    assert not unlinked, f"Orphan unlinked files in portfolio/papers/: {sorted(p.name for p in unlinked)}"


def test_book3_free_download_and_latest_whitepapers_present() -> None:
    data = _load_portfolio_data()
    ids = {d["id"] for d in data["library"]}
    required_ids = {
        "book3-theses",
        "audit-rollback-ledger",
        "guardrails-arch-reader",
        "guardrails-manual-reader",
        "stpa-kern-odoo",
        "operational-record-synthesis",
        "not-received-but-delivered",
        "provenance-graphs-dag-validator",
        "holy-oly-ux-postmortem",
        "one-buyer-not-market",
        "think-like-a-thief",
        "where-the-record-holds",
    }
    assert required_ids <= ids

    with fitz.open(str(PAPERS_DIR / "the-deployment-chasm-book3-en.pdf")) as d_en:
        assert len(d_en) == 88
    with fitz.open(str(PAPERS_DIR / "el-abismo-del-despliegue-libro3-es.pdf")) as d_es:
        assert len(d_es) == 97


def test_strict_veracity_and_external_gate_compliance() -> None:
    data = _load_portfolio_data()
    html_visible = _visible_html_text(INDEX_HTML.read_text(encoding="utf-8"))
    all_strings = [html_visible] + _collect_strings(data)
    combined = "\n".join(all_strings)

    assert "marcos.stipicic@gmail.com" in combined
    assert "marcos.stipicich@gmail.com" not in combined

    for name, regex in (
        ("CREDENCIALES", CREDENCIALES),
        ("EDUCATION_MENTIONS", EDUCATION_MENTIONS),
        ("CASOS_INTERNOS_68", CASOS_INTERNOS_68),
        ("HACK_COLOQUIAL", HACK_COLOQUIAL),
        ("VETOS_PROSA", VETOS_PROSA),
        ("INTERNAL_TAGS", INTERNAL_TAGS),
    ):
        m = regex.search(combined)
        assert not m, f"Hit {name} in portfolio copy: {m.group(0)!r}"

    for pat in SOBREDICHOS:
        m = re.search(pat, combined, re.I)
        assert not m, f"Hit SOBREDICHOS ({pat}): {m.group(0)!r}"

    for line in all_strings:
        for m in re.finditer(r"\b(?:SAP|Oracle)\b", line):
            clause = re.split(r"[.;|()]", line[: m.start()])[-1][-60:]
            assert NEGACION.search(clause), f"SAP/Oracle without negation in clause: {line}"

    for num in ("11,388", "1,197", "1,187", "11388", "1197", "1187"):
        for line in all_strings:
            for m in re.finditer(rf"\b{re.escape(num)}\b", line):
                tail = line[m.end() : m.end() + 45]
                assert re.search(r"passing|pasan|verdes?\b|en verde", tail, re.I), (
                    f"Test count {num} missing qualifier in: {line}"
                )

    for item in data["timeline"]:
        period = item["periodEn"]
        if "2024 - Present" in period:
            assert "prior to go-live" in item["descEn"].lower()
            assert "antes de la puesta en marcha" in item["descEs"].lower()
        elif "2013 - Present" in period:
            continue
        else:
            txt_role = f"{item['titleEn']} {item['descEn']} {item['titleEs']} {item['descEs']}"
            assert not re.search(r"\b(?:AI|IA|ML|GenAI|LLMs?|ChatGPT)\b", txt_role), f"AI in 2013-2024 role: {period}"
            if "AGCO" in item["placeEn"]:
                assert not re.search(r"master[- ]data|\bUAT\b", txt_role, re.I), "UAT/master data in AGCO row"
            assert not re.search(r"\b(?:blind counts?|quarantine|staged cutover|bonus|bono)\b", txt_role, re.I)


def test_compiled_readers_clean_and_dark() -> None:
    for name in ALL_READERS:
        path = PAPERS_DIR / name
        assert path.is_file(), f"Missing reader HTML: {name}"
        raw = path.read_text(encoding="utf-8")
        assert '<meta name="color-scheme" content="only dark">' in raw
        assert '<meta name="darkreader-lock">' in raw
        assert "file:///" not in raw
        assert "../index.html#library" in raw
        assert "../landpage/" not in raw
        assert "../atlas/" not in raw
        assert "PENDING_HUMAN_OWNER" not in raw
        assert "human-owner" not in raw.lower()
        assert "Engagements" not in raw
        assert "github.com/esstipi-debug/mellon/blob/main/" not in raw
        assert "SECRET_KEY_TELEMETRY" not in raw
        assert "1,141" not in raw and "1.141" not in raw
        assert "[!CAUTION]" not in raw
        assert "(<code>Jev</code>" not in raw
        assert '[&quot;' not in raw
        assert '&quot;]' not in raw
        assert '-&gt;&gt;' not in raw and '--&gt;&gt;' not in raw
        assert 'Note over ' not in raw
        assert '>Canónicas<' not in raw and '>de Traducción<' not in raw
        assert "wms cutovers" not in raw.lower()
        assert not re.search(r"\b[A-Za-z0-9_.-]+\.md\b", raw), f"Internal .md filename leaked in {name}"
        assert "5. SAP Commit" not in raw and "5. Ejecución SAP" not in raw
        assert not re.search(r"\b(?:vaccine|vacuna)\b", raw, re.I), f"Vaccine metaphor leak in {name}"
        if name == "operational-record-synthesis-en.html":
            assert "666,655,502" in raw and "5,563,272,093" in raw
            assert "253,083" not in raw
        if name in ("deterministic-guardrails-manual-en.html", "guardrails-deterministas-manual-es.html"):
            assert "test_property_timestamp_inversion_and_equal_replay_blocked" in raw
            assert "assert_monotonic_timestamp" not in raw
            assert "test_replay_attack_strictly_blocked" not in raw
        if name in GUARDRAIL_READERS:
            assert "BWART 103/105/124" in raw

        soup_r = BeautifulSoup(raw, "html.parser")
        for tag in soup_r.select("article p, article li"):
            for child in tag.contents:
                if isinstance(child, str):
                    assert "`" not in child, f"Unclosed markdown backtick in {name}: {child[:120]}"

        for href in re.findall(r'href="([^"]+)"', raw):
            if href.startswith(("http://", "https://", "#")):
                continue
            target = (path.parent / href.split("#", 1)[0]).resolve()
            assert target.exists(), f"Broken href in {name}: {href}"

        visible = _visible_html_text(raw)
        filtered = BENIGNOS_READERS.sub(" ", visible)
        m_c = CREDENCIALES.search(filtered)
        assert not m_c, f"Credential hit in reader {name}: {m_c.group(0)!r}"
        m_i = CASOS_INTERNOS_68.search(filtered)
        assert not m_i, f"Internal case hit in reader {name}: {m_i.group(0)!r}"


def test_all_copied_pdfs_clean_of_creds_and_internal_leaks() -> None:
    data = _load_portfolio_data()
    mit_proj = next(p for p in data["projects"] if p["id"] == "mellon-fdekit")
    assert all("fdekit" not in m.lower() for m in mit_proj["en"]["metrics"] + mit_proj["es"]["metrics"])
    assert "fdekit" not in data["claimsYes"][2]["en"].lower()
    assert "fdekit" in data["claimsYes"][1]["en"].lower()

    cv_pdfs = sorted(FILES_DIR.glob("*.pdf"))
    assert len(cv_pdfs) == 4
    for cv in cv_pdfs:
        with fitz.open(str(cv)) as doc:
            assert len(doc) == 1, f"CV should be 1 page: {cv.name}"
            txt = " ".join(doc[0].get_text("text").split())
            assert "marcos.stipicic@gmail.com" in txt, f"Canonical email missing in {cv.name}"
            assert "marcos.stipicich@gmail.com" not in txt, f"Misspelled email in {cv.name}"
            assert "esstipi-debug.github.io/portfolio" in txt.lower(), f"Missing portfolio URL in {cv.name}"
            assert "private field kit" in txt.lower(), f"Missing private fdekit qualifier in {cv.name}"
            assert "synthetic x12 edi" in txt.lower(), f"Missing Synthetic X12 EDI qualifier in {cv.name}"

    all_pdfs = sorted(cv_pdfs + list(PAPERS_DIR.glob("*.pdf")))
    assert len(all_pdfs) == 41
    creds_pdf = re.compile(r"\b(?:IELTS|TOEFL|BBA|MBA|RMIT|Greenwich|CSCP|CPIM|PMP|Mausi Sebess)\b", re.I)
    bad_pdf_words = re.compile(
        r"\b(?:vaccine|vacuna|PENDING_HUMAN_OWNER)\b|landpage|/atlas|linchpin\.fly\.dev|working-terms|"
        r"Nano Banana|Escalaciones|prohibido proponer|src/fdekit|ithildin|one-click approval|working capital tied up",
        re.I,
    )
    for pdf in all_pdfs:
        with fitz.open(str(pdf)) as doc:
            assert len(doc) >= 1
            txt = "\n".join(p.get_text("text") for p in doc)
            uris = [l.get("uri", "") for p in doc for l in p.get_links() if l.get("uri")]
            assert not creds_pdf.search(txt), f"Credential leak in {pdf.name}"
            assert not CASOS_INTERNOS_68_PDFS.search(txt), f"Internal HECHOS:68 leak in {pdf.name}"
            assert not bad_pdf_words.search(txt), f"Forbidden leak text in {pdf.name}: {bad_pdf_words.search(txt).group(0)}"
            for uri in uris:
                assert not re.search(r"landpage|/atlas|linchpin|working-terms|paquetes", uri, re.I), (
                    f"Forbidden URI annotation in {pdf.name}: {uri}"
                )
        if pdf.parent == PAPERS_DIR:
            with fitz.open(str(pdf)) as doc_dark:
                for pno in range(len(doc_dark)):
                    pix = doc_dark[pno].get_pixmap(dpi=18, colorspace=fitz.csGRAY)
                    mean_luma = sum(pix.samples) / max(1, len(pix.samples))
                    assert mean_luma < 120, (
                        f"Light-theme page leak in {pdf.name} page {pno + 1}: luma={mean_luma:.1f}"
                    )


def _load_thesis_js_bundle() -> dict:
    script = (
        "const fs=require('fs'), vm=require('vm');"
        "const code=fs.readFileSync(process.argv[1],'utf8');"
        "const sandbox={window:{}};"
        "vm.runInNewContext(code, sandbox);"
        "process.stdout.write(JSON.stringify(sandbox.window.THESIS_DATA));"
    )
    res = subprocess.run(
        ["node", "-e", script, str(THESIS_DATA_JS)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return json.loads(res.stdout)


def test_thesis_route_radar_and_veracity() -> None:
    for path in (THESIS_DATA_JSON, THESIS_HTML, THESIS_DATA_JS, THESIS_JS):
        assert path.is_file() and path.stat().st_size > 0, f"Missing or empty thesis asset: {path}"

    thesis_json = json.loads(THESIS_DATA_JSON.read_text(encoding="utf-8"))
    portfolio_json = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    bundle = _load_thesis_js_bundle()
    expected_bundle = dict(thesis_json)
    expected_bundle["library"] = portfolio_json["library"]
    assert bundle == expected_bundle, "thesis-data.js out of sync with thesis_data.json + data.json"

    html_txt = THESIS_HTML.read_text(encoding="utf-8")
    assert '<html lang="en" class="no-js">' in html_txt
    assert '<meta name="color-scheme" content="only dark">' in html_txt
    assert '<meta name="darkreader-lock">' in html_txt
    assert "prefers-color-scheme" not in html_txt
    assert '<script src="thesis-data.js" defer></script>' in html_txt
    assert '<script src="thesis.js" defer></script>' in html_txt

    soup = BeautifulSoup(html_txt, "html.parser")
    assert not soup.select("svg rect"), "SVG <rect> elements forbidden in thesis.html"
    for sc in soup.select("script[src]"):
        assert not sc["src"].startswith(("http://", "https://")), f"External CDN script in thesis.html: {sc['src']}"
    for lk in soup.select('link[rel="stylesheet"]'):
        assert not lk["href"].startswith(("http://", "https://")), f"External CDN CSS in thesis.html: {lk['href']}"

    ld_tag = soup.find("script", attrs={"type": "application/ld+json"})
    assert ld_tag and ld_tag.string
    ld = json.loads(ld_tag.string)
    assert ld["@type"] == "Article"
    assert ld["author"]["name"] == "Marcos Stipicich"
    assert 'href="thesis.html"' in INDEX_HTML.read_text(encoding="utf-8")
    assert 'href="index.html"' in html_txt

    # Structural & mathematical parity across EN/ES
    ui_en, ui_es = thesis_json["ui"]["en"], thesis_json["ui"]["es"]
    assert set(ui_en.keys()) == set(ui_es.keys())
    assert len(thesis_json["axioms"]) == 3
    for ax in thesis_json["axioms"]:
        assert set(ax["en"].keys()) == set(ax["es"].keys()) == {"title", "claim", "external", "proof"}
    assert len(thesis_json["cases"]) == 6
    for c in thesis_json["cases"]:
        assert set(c["en"].keys()) == set(c["es"].keys()) == {"name", "mechanism", "boundary"}

    axes = thesis_json["radarAxes"]
    assert len(axes) == 14
    assert [a["num"] for a in axes] == list(range(1, 15))
    for a in axes:
        assert set(a["en"].keys()) == set(a["es"].keys()) == {"short", "title", "risk", "ds", "tailor", "limit"}
        assert len(a["en"]["short"]) <= 24 and len(a["es"]["short"]) <= 25
    assert sum(1 for a in axes if a["fde"] == 3) == 5
    assert sum(1 for a in axes if max(a["fde"], a["ds"]) == 3) == 8
    assert sum(1 for a in axes if max(a["fde"], a["tailor"]) == 3) == 12
    assert sum(1 for a in axes if max(a["fde"], a["ds"]) <= 2 and a["tailor"] == 3) == 6
    assert sum(1 for a in axes if a["ds"] == 3 and max(a["fde"], a["tailor"]) < 3) == 2

    assert len(thesis_json["handoff"]) == 4
    lib_ids = {d["id"] for d in portfolio_json["library"]}
    covered_ids = [did for tr in thesis_json["blogTracks"] for did in tr["docIds"]]
    assert set(covered_ids) == lib_ids, f"Blog tracks diverge from library: {lib_ids ^ set(covered_ids)}"

    # Broken local links in thesis.html
    for attr in re.findall(r'(?:href|src)="([^"]+)"', html_txt):
        if attr.startswith(("http://", "https://", "mailto:", "#")):
            continue
        clean = attr.split("#", 1)[0].split("?", 1)[0]
        target = (PORTFOLIO_DIR / clean).resolve()
        assert target.exists(), f"Broken local link in thesis.html: {attr} -> {target}"

    # Strict governance & internal codename scrub
    vis_txt = _visible_html_text(html_txt)
    all_strs = [vis_txt] + _collect_strings(thesis_json)
    comb = "\n".join(all_strs)
    for name, regex in (
        ("CREDENCIALES", CREDENCIALES),
        ("EDUCATION_MENTIONS", EDUCATION_MENTIONS),
        ("CASOS_INTERNOS_68", CASOS_INTERNOS_68),
        ("HACK_COLOQUIAL", HACK_COLOQUIAL),
        ("VETOS_PROSA", VETOS_PROSA),
        ("INTERNAL_TAGS", INTERNAL_TAGS),
    ):
        m = regex.search(comb)
        assert not m, f"Hit {name} in thesis copy: {m.group(0)!r}"
    for pat in SOBREDICHOS:
        m = re.search(pat, comb, re.I)
        assert not m, f"Hit SOBREDICHOS in thesis ({pat}): {m.group(0)!r}"
    internal_codenames = re.compile(
        r"\b(?:LAW_2|PR-1|T_LEON|T_SALTO_OPACO|T_DISPERSION|T_TESTIMONIO|LIMIT_VENDOR_AUTHORITY|DS-1|DS-2|FDE-1)\b|0/8 sin IA|0/8 blind",
        re.I,
    )
    assert not internal_codenames.search(comb), f"Internal codename leak: {internal_codenames.search(comb).group(0)!r}"

    for line in all_strs:
        for m in re.finditer(r"\b(?:SAP|Oracle)\b", line):
            clause = re.split(r"[.;|()]", line[: m.start()])[-1][-60:]
            assert NEGACION.search(clause), f"SAP/Oracle without negation in thesis: {line}"
    for num in ("11,388", "1,197", "1,187", "11388", "1197", "1187"):
        for line in all_strs:
            for m in re.finditer(rf"\b{re.escape(num)}\b", line):
                tail = line[m.end() : m.end() + 45]
                assert re.search(r"passing|pasan|verdes?\b|en verde", tail, re.I), (
                    f"Test count {num} missing qualifier in thesis: {line}"
                )

