/* Auto-generated from portfolio/data.json — do not edit by hand */
window.PORTFOLIO_DATA = {
  "meta": {
    "canonicalUrl": "https://esstipi-debug.github.io/portfolio/",
    "ogImage": "https://esstipi-debug.github.io/portfolio/og-card.png",
    "email": "marcos.stipicic@gmail.com",
    "githubUrl": "https://github.com/esstipi-debug",
    "linkedinUrl": "https://www.linkedin.com/in/marcos-stipicich"
  },
  "decisionModel": {
    "onHandUsd": 30000,
    "dailyCogsUsd": 2000,
    "grossMarginRatio": 0.27,
    "carryingRate": 0.25,
    "riskWeight": 2,
    "coverTargetMaxDays": 45,
    "defaultLeadDays": 30,
    "leadPresets": [
      20,
      30,
      40,
      null
    ],
    "plays": [
      {
        "id": "a",
        "orderUsd": 24000,
        "en": {
          "name": "Play A: Engine Recommendation",
          "what": "Split order into two deliveries: half now, half staged.",
          "signoffMeasured": "Selected Play A: staggered split (USD {cap}). Signed log records approver, timestamp, and USD {risk} residual risk.",
          "signoffUnmeasured": "Selected Play A: staggered split (USD {cap}) logged with explicit missing-lead-time warning (“not measured” risk)."
        },
        "es": {
          "name": "Jugada A: Recomendación del Motor",
          "what": "Dividir la compra en dos entregas: mitad hoy, mitad escalonada.",
          "signoffMeasured": "Jugada A seleccionada: compra escalonada (USD {cap}). El registro firma responsable, hora y riesgo de USD {risk}.",
          "signoffUnmeasured": "Jugada A seleccionada: división (USD {cap}) guardada con alerta explícita por plazo ausente (riesgo “no medido”)."
        }
      },
      {
        "id": "b",
        "orderUsd": 48000,
        "en": {
          "name": "Play B: Operator Adjustment",
          "what": "Execute full USD 48,000 order requested by buyer.",
          "signoffMeasured": "Selected Play B (Override): written reason required before save justifying USD 48,000 commitment (USD {risk} risk).",
          "signoffUnmeasured": "Selected Play B (Override): written reason saved; system blocks silent clearance under missing lead time."
        },
        "es": {
          "name": "Jugada B: Ajuste del Operador",
          "what": "Ejecutar el pedido completo de USD 48,000 solicitado por compras.",
          "signoffMeasured": "Jugada B seleccionada (Override): exige motivo escrito previo para comprometer USD 48,000 (riesgo USD {risk}).",
          "signoffUnmeasured": "Jugada B seleccionada (Override): guarda motivo escrito y bloquea validación silenciosa por falta de plazo."
        }
      },
      {
        "id": "c",
        "orderUsd": 0,
        "en": {
          "name": "Play C: Do Nothing",
          "what": "Hold cash and place zero purchase order this cycle.",
          "signoffMeasured": "Selected Play C: inaction is signed explicitly too, logging USD {risk} of exposed margin under approver name.",
          "signoffUnmeasured": "Selected Play C: inaction logged explicitly with stockout exposure flagged as “not measured” without lead time."
        },
        "es": {
          "name": "Jugada C: No Comprar",
          "what": "Retener caja y emitir cero órdenes de compra en este ciclo.",
          "signoffMeasured": "Jugada C seleccionada: la inacción también queda firmada, imputando USD {risk} de riesgo bajo nombre del aprobador.",
          "signoffUnmeasured": "Jugada C seleccionada: inacción registrada con exposición marcada como “no medido” por falta de plazo."
        }
      }
    ]
  },
  "ui": {
    "en": {
      "pageTitle": "Marcos Stipicich | Deployment Strategist & Supply Chain AI Systems",
      "pageDescription": "13 years owning physical distribution, USD 30M P&L, and a 50,000+ SKU WMS cutover, plus deterministic AI guardrails, open-source field kits, and reproducible empirical audits.",
      "skipLink": "Skip to main content",
      "brandName": "Marcos Stipicich",
      "navTrack": "Track Record",
      "navMethod": "Control Plane",
      "navProjects": "Systems",
      "navLibrary": "Library",
      "navContact": "Contact",
      "navThesis": "Thesis & Blog",
      "navMenuBtn": "Menu",
      "heroRole": "Deployment Strategist | Supply Chain & Deterministic AI",
      "heroHeadlineMain": "Deterministic guardrails",
      "heroHeadlineAccent": "for live operations.",
      "heroLede": "13 years owning supply chains; now engineering fail-closed AI and ERP systems.",
      "heroDownloadDs": "Download DS CV",
      "heroDownloadOps": "Download Ops CV",
      "heroPublicCode": "Open-Source Code",
      "heroGithub": "GitHub",
      "heroLinkedin": "LinkedIn",
      "heroEmailBtn": "Email",
      "heroPanelTitle": "Verified Baseline",
      "heroPanelK1": "Base & Mobility",
      "heroPanelV1": "Santiago, Chile | US & LATAM overlap | Travel & relocation",
      "heroPanelK2": "Core Stack",
      "heroPanelV2": "Python (pytest, Pydantic, SciPy), SQL, TS, MCP, Odoo, Manhattan Associates WMS",
      "heroPanelK3": "Public Proof",
      "heroPanelV3": "MIT mellon (1,197 passing), fieldproof (17 passing), Olist audit (95,824 orders)",
      "heroPanelK4": "Private & Book 3",
      "heroPanelV4": "ERP engine (11,388 passing, 0 clients) | Free Book 3 PDF (88p / 97p)",
      "m1Val": "50,000+ SKU",
      "m1Lbl": "AGCO Melbourne WMS cutover (3MWorks → Manhattan Associates); ~20% faster processing.",
      "m1Go": "Inspect track record",
      "m2Val": "USD 30M P&L",
      "m2Lbl": "Cross-border e-commerce scaled 300% YoY while releasing ~USD 5M in inventory.",
      "m2Go": "Inspect track record",
      "m3Val": "95,824 orders",
      "m3Lbl": "Public Olist triage: 2,708 “not received” claims audited (56.9% preceded delivery).",
      "m3Go": "Verify on GitHub",
      "m4Val": "11,388 passing",
      "m4Lbl": "Private Python/SQL engine & MCP plane paired with MIT open-source mellon (1,197 passing).",
      "m4Go": "Inspect systems",
      "trackTitle": "Operational Track Record (2013-Present)",
      "trackSub": "Thirteen years across physical warehouse floors, inventory analytics, and multi-site planning in Chile, Argentina, and Australia before building deterministic AI systems.",
      "trackDisclosure": "Confidentiality scope: AGCO Corporation (Melbourne, 2022-2024) is named in full; earlier employers (2013-2022) and consulting clients remain unnamed under confidentiality undertakings.",
      "methodTitle": "Method, Control Plane & Decision Instrument",
      "methodSub": "Enterprise rollouts rarely fail because an algorithm lacked notebook accuracy. They break when shift friction, conflicting incentives, and unverified writes hit live dock throughput.",
      "pillar1Num": "01",
      "pillar1Title": "Sociotechnical Gap",
      "pillar1Desc": "Adding runtime autonomy without modeling shift workflows drives teams to bypass the system. When logging an exception costs shift minutes, clean records decay into end-of-shift batch workarounds.",
      "pillar1Mech": "Causal anchor: measure floor execution before writing application logic.",
      "pillar2Num": "02",
      "pillar2Title": "Cut Shift Inventory Friction",
      "pillar2Desc": "Place validation friction solely where errors are expensive and hard to undo, never on routine line handling. Official execution paths must beat informal spreadsheets on speed.",
      "pillar2Mech": "Causal anchor: decouple fast dock flow from accounting inventory release.",
      "pillar3Num": "03",
      "pillar3Title": "Pre-Cutover Adversarial Stress-Testing",
      "pillar3Desc": "Run Operational Red-Teaming, abuse-case modeling, and incentive stress-testing before cutover so permission edges, negative-stock paths, and gaming loops fail closed prior to launch.",
      "pillar3Mech": "Causal anchor: read-only quarantine, signed draft staging, and undo paths.",
      "cpTitle": "Interactive Control Plane Architecture",
      "cpHint": "Select any stage to inspect invariants, blocked failure modes, and verifiable proof.",
      "cpStep1": "01 Floor & Extract",
      "cpStep1Sub": "Raw CSV / Dock / API",
      "cpStep1Tag": "SHA-256 intake",
      "cpStep2": "02 Integrity Gate",
      "cpStep2Sub": "Taint, Joins & Schema",
      "cpStep2Tag": "IFC / CaMeL + SQL",
      "cpStep3": "03 Deterministic Math",
      "cpStep3Sub": "Zero-LLM Conservation",
      "cpStep3Tag": "3-axis FSM / SciPy",
      "cpStep4": "04 Signed Staging",
      "cpStep4Sub": "Ed25519 / HMAC TTL",
      "cpStep4Tag": "CAS + lease fencing",
      "cpStep5": "05 Rollback & 90d",
      "cpStep5Sub": "Undo & Floor Check",
      "cpStep5Tag": "event-envelope/1",
      "cpRejectLabel": "Stages 02 to 04 Fail-Closed Veto -> Quarantine (no unverified ledger writes)",
      "cpLabelInv": "Enforced Invariant",
      "cpLabelBlk": "Failure Mode Blocked",
      "cpLabelImpl": "Verified Implementation",
      "cpLabelProof": "Primary Source / Code",
      "cardTitle": "Inventory Replenishment Decision Card",
      "cardState": "Draft: awaiting signed approval",
      "cardNote": "Synthetic instrument sample computed live by the deterministic purchase rule. Test 20d / 30d / 40d supplier lead times or remove lead time to inspect fail-closed degradation.",
      "cardStep1Title": "1. Upstream Integrity Gate (Passed)",
      "cardProbe1": "One-to-many join probe: caught delivery schedule duplication that would have triple-counted open PO transit stock.",
      "cardProbe2": "Blocked-stock conservation probe: verified released and returned units balance against physical receipts before math runs.",
      "cardPass": "Gate passed cleanly: 0 unresolved join fanouts or negative inventory states.",
      "cardStep2Title": "2. Live Lead-Time Sensitivity & Composite Ranking",
      "cardScenarioPrefix": "On-hand stock: USD 30,000 | Daily COGS: USD 2,000 (27% margin) | Lead time:",
      "cardScenarioSuffix": "| Plays score post-order cover vs. lead-time demand (risk weighted 2× against 25% capital charge).",
      "cardFormula": "cover = round((onHand + order) / 2,000) | risk = max(0, lead - cover) × USD 739.73/day | score = 0.25×Capital + 2×Risk",
      "cardLeadLabel": "Supplier lead time scenario:",
      "cardLead20": "20d Lead Time",
      "cardLead30": "30d (Baseline)",
      "cardLead40": "40d Stress",
      "cardToggleRemoveLead": "Remove Lead Time",
      "cardGapWarning": "Without supplier lead time, margin at risk cannot be measured. Every play prints “not measured” instead of zero, and capital leaves ranking so zero purchasing is never rewarded out of ignorance.",
      "cardStep3Title": "3. Signed Sign-Off Record",
      "cardKCap": "Committed capital",
      "cardKCover": "Post-order cover",
      "cardKRisk": "Margin at risk",
      "cardKScore": "Composite cost",
      "cardNotMeasured": "not measured",
      "cardRankPrefix": "Rank #",
      "cardRankTied": "Tied (margin unmeasured)",
      "cardRankUnranked": "Unranked (exposure unbounded)",
      "cardDaysSuffix": " days",
      "cardLeadUnit": " days",
      "cardLeadMissing": "MISSING",
      "cardRuleWho": "Who signs: buyer within authority; above server-enforced financial limits, card routes to finance (SoD).",
      "cardRuleWrite": "Before write: Ed25519 / HMAC-SHA256 approval expires (120s/900s TTL) and compare-and-swap blocks stale sheets.",
      "cardRuleBack": "Way back: automatic pre-write backup enables single-step rollback to prior state.",
      "cardRuleWhere": "Target boundary: writes go strictly to staged draft copies or local draft orders, never silent ERP ledger commits.",
      "projectsTitle": "Verified Systems & Visual Artifacts",
      "projectsSub": "2026 software prototypes and public kits built by directing AI coding agents paired with deterministic test suites and adversarial subagent review. Open-source suites verify on public GitHub; private prototypes carry read access on request and zero paying clients.",
      "vizChartEyebrow": "Audited Corpora",
      "vizChartTitle": "Where Unfiltered ERP Tables Break",
      "vizChartDesc": "Measured distortion prior to upstream SQL/Python gating across 5.49M public records.",
      "vizChartCta": "Read Technical Synthesis",
      "vizStudioTitle": "3D Warehouse Sim (Spanish WebGL)",
      "vizStudioDesc": "Interactive Spanish WebGL showcase (legacy Narvi prototype) opening straight into dark mode via #theme=dark.",
      "vizStudioCta": "Launch 3D Sim (ES)",
      "vizWhitepaperTitle": "Deterministic AI Guardrails Architecture",
      "vizWhitepaperDesc": "Three-plane architecture separating physical telemetry (<10ms), semantic triage, and fail-closed ledger gates.",
      "vizWhitepaperCta": "Guardrails Architecture",
      "vizYardTitle": "Night-Shift Dispatch Boundary",
      "vizYardDesc": "Where toll-gate UX meets physical dock handling without workflow bypass.",
      "vizYardCta": "Read Bridge Note",
      "filterAll": "All",
      "filterAiGuardrails": "AI & Guardrails",
      "filterOpenAudits": "Open-Source & Audits",
      "filterFullDemos": "Full-Stack & Demos",
      "projSummaryToggle": "Inspect Architecture, Solves & Scope",
      "projLblArch": "Architecture & Verified Mechanics",
      "projLblSolves": "Operational Failure Solved",
      "projLblLimits": "Scope & Operational Boundaries",
      "libraryTitle": "Curated Technical Library & Free Book 3",
      "librarySub": "Showing 6 flagship entries by default: expand anytime to browse all 33 direct PDFs and standalone dark-mode HTML readers.",
      "bookBadge": "Free Full Edition | 37 Falsifiable Theses",
      "bookTitle": "Book 3: The Deployment Chasm (Theses & Commentary Edition)",
      "bookDesc": "Self-contained monograph on why enterprise software fails between the ERP record and the operational floor (0 paying clients; zero SAP or Oracle production admin). Free full PDF in English and Spanish.",
      "bookBtnEn": "Download EN PDF (88 pp.)",
      "bookBtnEs": "Spanish PDF (97 pp.)",
      "bookBtnThesis": "Thesis & 14-Axis Radar",
      "libSearchLabel": "Search documents",
      "libSearchPlaceholder": "Filter by title, topic, or mechanism (e.g. STPA, Olist, override)…",
      "libCatAll": "All Categories",
      "libCatGuardrails": "Guardrails & Architecture",
      "libCatNotes": "Field Notes (C-Level)",
      "libCatAudits": "Empirical Audits",
      "libCatMonograph": "Monograph",
      "libLangAll": "All Languages",
      "libLangEn": "EN",
      "libLangEs": "ES",
      "libCountCuratedSuffix": "curated of",
      "libCountFilteredSuffix": "documents shown",
      "libToggleExpand": "Show all 33 documents",
      "libToggleCollapse": "Collapse to curated 6",
      "libEmpty": "No documents match the current filter.",
      "libReadHtml": "Read HTML",
      "libDownloadPdf": "PDF",
      "libPagesSuffix": "pp.",
      "collabTitle": "Collaboration, Scope Boundaries & Contact",
      "collabSub": "How I partner with hiring teams across engineering, product, and operations, paired with an explicit verifiability boundary.",
      "collab1Title": "Product & Engineering Discovery",
      "collab1Desc": "Walk shift bottlenecks and raw exports before writing prompts or ERP connectors, converting ambiguous workflows into typed PRDs, state machines, and testable failure modes.",
      "collab2Title": "Guardrails & Evaluation Engineering",
      "collab2Desc": "Separate probabilistic triage from deterministic financial math, enforce read-only intake gates, add signed draft staging with TTL and rollback, and wire property-based suites.",
      "collab3Title": "Operations & Cutover Leadership",
      "collab3Desc": "Align cross-functional scorecards across commercial, planning, and warehouse teams, train operators on the floor, and lead hypercare until informal workarounds stop.",
      "claimsYesTitle": "What I Verifiably Claim",
      "claimsNoTitle": "What I Explicitly Do Not Claim",
      "contactTitle": "Supply Chain & Systems Engineering Contact",
      "contactSub": "Open to Deployment Strategist, AI Product & Systems Architect, and Supply Chain Operations Systems roles (US/LATAM overlap, travel, or relocation).",
      "copyEmailBtn": "Copy Email",
      "copiedFeedback": "Copied to clipboard: marcos.stipicic@gmail.com",
      "copyManualFeedback": "Email: marcos.stipicic@gmail.com",
      "sendEmailBtn": "Send Email",
      "cvStripTitle": "Complete 1-Page CV Editions (PDF)",
      "cvDsAts": "Download DS CV",
      "cvDsDark": "DS CV (Dark Edition)",
      "cvOpsAts": "Download Ops CV",
      "cvOpsDark": "Ops CV (Dark Edition)",
      "footerScope": "Executive & technical portfolio | Built strictly for hiring teams.",
      "footerTop": "Back to top",
      "footerThesis": "Thesis & Blog",
      "footerSynth": "5p Empirical Synthesis",
      "footerDemo": "3D Studio Demo",
      "libDocsWord": "documents",
      "cardRuleToggle": "Inspect signing authority, TTL, compare-and-swap & rollback boundary",
      "empScaleRatio": "Inflation multiplier (0x-8x scale)",
      "empBpiLbl": "BPI-2019 POs (251.7k)",
      "empBpiVal": "7.42x sum",
      "empBpiSub": "7.39B EUR naive GR sum vs. 0.997B EUR PO",
      "empChileLbl": "ChileCompra 2025 (5.14M)",
      "empChileVal": "2.24x repeat",
      "empChileSub": "605,852 multi-line POs repeat header total",
      "empScaleShare": "Share of 2,708 claims (0%-100%)",
      "empOlistLbl": "Olist Marketplace (95.8k)",
      "empOlistVal": "56.9% pre-delivery",
      "empOlistSub": "1,542 written pre-delivery (43.1% post)",
      "ariaPrimaryNav": "Primary navigation",
      "ariaLangSwitch": "Language switcher",
      "ariaProjFilters": "Project category filters",
      "ariaLibLangFilters": "Document language filter",
      "ariaLibCatFilters": "Document category filter",
      "ariaCpDiagram": "Five-stage deterministic control plane diagram",
      "ariaCpStepper": "Control plane stages",
      "ariaLeadControls": "Lead time scenarios",
      "nojsCardNote": "JavaScript disabled: displaying deterministic 30-day baseline math above. Enable JavaScript to switch 20d/40d stress scenarios and inspect missing-lead-time fail-closed behavior.",
      "nojsLibSummary": "Browse all 27 additional PDF & HTML dossiers without JavaScript (33 total)"
    },
    "es": {
      "pageTitle": "Marcos Stipicich | Estratega de Despliegue y Sistemas IA Supply Chain",
      "pageDescription": "Trece años dirigiendo operaciones, inventario y transición WMS, junto a arquitectura de guardarraíles deterministas IA, kits MIT abiertos y auditorías empíricas reproducibles.",
      "skipLink": "Ir al contenido principal",
      "brandName": "Marcos Stipicich",
      "navTrack": "Trayectoria",
      "navMethod": "Plano de Control",
      "navProjects": "Sistemas",
      "navLibrary": "Biblioteca",
      "navContact": "Contacto",
      "navThesis": "Tesis y Blog",
      "navMenuBtn": "Menú",
      "heroRole": "Estratega de Despliegue | Supply Chain e IA Determinista",
      "heroHeadlineMain": "Guardarraíles deterministas",
      "heroHeadlineAccent": "para operación real.",
      "heroLede": "13 años en supply chain; hoy diseño sistemas IA y ERP fail-closed.",
      "heroDownloadDs": "Descargar CV DS",
      "heroDownloadOps": "Descargar CV Ops",
      "heroPublicCode": "Código Abierto",
      "heroGithub": "GitHub",
      "heroLinkedin": "LinkedIn",
      "heroEmailBtn": "Correo",
      "heroPanelTitle": "Línea Base Verificada",
      "heroPanelK1": "Base y Movilidad",
      "heroPanelV1": "Santiago, Chile | Cruce EE. UU. y LATAM | Viajes y reubicación",
      "heroPanelK2": "Stack Principal",
      "heroPanelV2": "Python (pytest, Pydantic, SciPy), SQL, TS, MCP, Odoo, Manhattan Associates WMS",
      "heroPanelK3": "Prueba Pública",
      "heroPanelV3": "MIT mellon (1,197 pasan), fieldproof (17 pasan), auditoría Olist (95,824 pedidos)",
      "heroPanelK4": "Privado y Libro 3",
      "heroPanelV4": "Motor ERP (11,388 en verde, 0 clientes) | Libro 3 gratis (97p / 88p)",
      "m1Val": "50,000+ SKU",
      "m1Lbl": "Transición WMS en AGCO Melbourne (3MWorks → Manhattan Associates); baja ~20% tiempo.",
      "m1Go": "Ver trayectoria",
      "m2Val": "USD 30M P&L",
      "m2Lbl": "Operación e-commerce transfronteriza con +300% anual y ~USD 5M de inventario liberado.",
      "m2Go": "Ver trayectoria",
      "m3Val": "95,824 pedidos",
      "m3Lbl": "Triaje público Olist: 2,708 reclamos “no recibí” auditados (56.9% previos a entrega).",
      "m3Go": "Verificar en GitHub",
      "m4Val": "11,388 en verde",
      "m4Lbl": "Motor privado Python/SQL y plano MCP junto al kit abierto MIT mellon (1,197 pasan).",
      "m4Go": "Ver sistemas",
      "trackTitle": "Trayectoria Operativa (2013-Presente)",
      "trackSub": "Trece años en pisos de bodega, analítica de inventario y planificación multisitio en Chile, Argentina y Australia antes de construir sistemas IA deterministas.",
      "trackDisclosure": "Alcance de confidencialidad: AGCO Corporation (Melbourne, 2022-2024) se nombra completo; empleadores previos (2013-2022) y clientes permanecen innominados por reserva.",
      "methodTitle": "Método, Plano de Control e Instrumento de Decisión",
      "methodSub": "Un despliegue rara vez fracasa por falta de precisión en un modelo de laboratorio. Falla cuando fricción del turno, incentivos y escrituras sin resguardo chocan contra el andén.",
      "pillar1Num": "01",
      "pillar1Title": "Brecha Sociotécnica",
      "pillar1Desc": "Agregar autonomía sin modelar la ejecución real lleva al piso a rodear el sistema. Si registrar una excepción cuesta minutos del turno, el dato limpio degenera en planillas al cierre.",
      "pillar1Mech": "Ancla causal: medir la ejecución física antes de escribir lógica de aplicación.",
      "pillar2Num": "02",
      "pillar2Title": "Reducir Fricción en Turno Operativo",
      "pillar2Desc": "Ubicar fricción de control solo donde el error es costoso y difícil de revertir, nunca sobre el flujo rutinario por línea. El camino oficial debe ganarle en velocidad al atajo.",
      "pillar2Mech": "Ancla causal: desacoplar el flujo físico rápido de la liberación contable.",
      "pillar3Num": "03",
      "pillar3Title": "Pruebas de Estrés Previas al Corte",
      "pillar3Desc": "Aplicar modelado adversarial de atajos y pruebas de estrés sobre permisos, bordes e incentivos antes del corte para que estados negativos fallen cerrados antes de producción.",
      "pillar3Mech": "Ancla causal: cuarentena de lectura, borrador firmado y ruta de reversión.",
      "cpTitle": "Arquitectura Interactiva del Plano de Control",
      "cpHint": "Selecciona cualquier etapa para revisar invariantes, fallas bloqueadas y fuente verificable.",
      "cpStep1": "01 Piso y Extracción",
      "cpStep1Sub": "CSV, Muelle y API",
      "cpStep1Tag": "Hash SHA-256",
      "cpStep2": "02 Compuerta Datos",
      "cpStep2Sub": "Taint, Joins y Esquema",
      "cpStep2Tag": "IFC / CaMeL + SQL",
      "cpStep3": "03 Cálculo Seguro",
      "cpStep3Sub": "Matemática Zero-LLM",
      "cpStep3Tag": "FSM 3 ejes / SciPy",
      "cpStep4": "04 Borrador Firmado",
      "cpStep4Sub": "Ed25519 / HMAC TTL",
      "cpStep4Tag": "CAS + lease fencing",
      "cpStep5": "05 Reversión y 90d",
      "cpStep5Sub": "Deshacer y Chequeo",
      "cpStep5Tag": "event-envelope/1",
      "cpRejectLabel": "Etapas 02 a 04 Veto Fail-Closed -> Cuarentena (sin escrituras ciegas)",
      "cpLabelInv": "Invariante Exigido",
      "cpLabelBlk": "Falla Bloqueada",
      "cpLabelImpl": "Implementación Verificada",
      "cpLabelProof": "Fuente Primaria / Código",
      "cardTitle": "Tarjeta de Decisión de Reposición de Inventario",
      "cardState": "Borrador: esperando firma humana",
      "cardNote": "Muestra sintética calculada en vivo por la regla determinista de compra. Prueba plazos de proveedor de 20, 30 y 40 días o retira el plazo para ver la degradación fail-closed.",
      "cardStep1Title": "1. Compuerta Previa de Integridad (Aprobada)",
      "cardProbe1": "Sonda de cruce uno-a-muchos: detectó repetición en el cronograma de entrega que habría triplicado el stock en tránsito.",
      "cardProbe2": "Sonda de conservación en stock bloqueado: verificó que liberaciones y devoluciones cuadren con recepciones físicas antes de calcular.",
      "cardPass": "Compuerta en verde: cero abanicos de cruce ni inventarios negativos sin resolver.",
      "cardStep2Title": "2. Sensibilidad en Vivo por Plazo y Ranking Compuesto",
      "cardScenarioPrefix": "Stock disponible: USD 30,000 | Costo diario: USD 2,000 (margen 27%) | Plazo:",
      "cardScenarioSuffix": "| Evalúa cobertura posterior al pedido vs. demanda en tránsito (riesgo pesa 2× frente a 25% de costo de capital).",
      "cardFormula": "cobertura = round((stock + pedido) / 2,000) | riesgo = max(0, plazo - cobertura) × USD 739.73/día | puntaje = 0.25×Capital + 2×Riesgo",
      "cardLeadLabel": "Escenario de plazo proveedor:",
      "cardLead20": "Plazo 20d",
      "cardLead30": "30d (Base)",
      "cardLead40": "Estrés 40d",
      "cardToggleRemoveLead": "Quitar Plazo",
      "cardGapWarning": "Sin plazo de entrega, el margen en riesgo no es medible. Cada jugada marca “no medido” en vez de cero y el capital sale del ranking para no premiar inacción por ignorancia.",
      "cardStep3Title": "3. Registro de Firma y Resguardo",
      "cardKCap": "Capital comprometido",
      "cardKCover": "Cobertura posterior",
      "cardKRisk": "Margen en riesgo",
      "cardKScore": "Costo compuesto",
      "cardNotMeasured": "no medido",
      "cardRankPrefix": "Ranking #",
      "cardRankTied": "Empatada (margen no medido)",
      "cardRankUnranked": "Sin ranking (riesgo no acotado)",
      "cardDaysSuffix": " días",
      "cardLeadUnit": " días",
      "cardLeadMissing": "AUSENTE",
      "cardRuleWho": "Quién firma: comprador dentro de límite; sobre el tope del servidor escala a finanzas (SoD).",
      "cardRuleWrite": "Antes de escribir: firma Ed25519 / HMAC-SHA256 vence (TTL 120s/900s) y CAS rechaza planillas obsoletas.",
      "cardRuleBack": "Camino de vuelta: respaldo automático previo permite revertir en un paso al estado anterior.",
      "cardRuleWhere": "Frontera de escritura: solo escribe en gemelos de trabajo o borradores locales, nunca mutaciones silenciosas en el ERP.",
      "projectsTitle": "Sistemas Verificados y Evidencia Visual",
      "projectsSub": "Prototipos 2026 y kits públicos construidos dirigiendo agentes de código IA con suites deterministas y revisión adversarial. Las suites open-source corren en GitHub público; repositorios privados tienen revisión a pedido y cero clientes pagos.",
      "vizChartEyebrow": "Corpora Auditados",
      "vizChartTitle": "Dónde Quiebran Tablas ERP sin Filtros",
      "vizChartDesc": "Distorsión medida antes de compuertas SQL/Python sobre 5.49 millones de filas reales.",
      "vizChartCta": "Leer Síntesis Técnica",
      "vizStudioTitle": "Simulación 3D de Bodega (WebGL)",
      "vizStudioDesc": "Demo WebGL interactiva en español (prototipo histórico Narvi) configurada para abrir directo en tema oscuro vía #theme=dark.",
      "vizStudioCta": "Abrir Sim 3D (ES)",
      "vizWhitepaperTitle": "Arquitectura de Guardarraíles Deterministas",
      "vizWhitepaperDesc": "Arquitectura en tres planos que separa telemetría física (<10ms), triaje semántico y compuertas deterministas.",
      "vizWhitepaperCta": "Arquitectura Guardarraíles",
      "vizYardTitle": "Frontera Física de Despacho Nocturno",
      "vizYardDesc": "Dónde ubicar fricción en UX de andén sin provocar atajos de turno.",
      "vizYardCta": "Leer Nota del Puente",
      "filterAll": "Todos",
      "filterAiGuardrails": "IA y Guardarraíles",
      "filterOpenAudits": "Open-Source y Auditorías",
      "filterFullDemos": "Full-Stack y Demos",
      "projSummaryToggle": "Ver Arquitectura, Qué Resuelve y Alcance",
      "projLblArch": "Arquitectura y Mecanismos Verificados",
      "projLblSolves": "Falla Operativa que Resuelve",
      "projLblLimits": "Alcance y Límites Operativos",
      "libraryTitle": "Biblioteca Técnica Curada y Libro 3 Gratuito",
      "librarySub": "Mostrando 6 documentos clave por defecto: expande en cualquier momento para ver los 33 PDFs y lectores HTML en tema oscuro.",
      "bookBadge": "Edición Completa Gratuita | 37 Tesis Falsables",
      "bookTitle": "Libro 3: El Abismo del Despliegue (Edición de Tesis y Comentario)",
      "bookDesc": "Monografía autocontenida sobre por qué el software quiebra entre el registro ERP y el piso operativo (0 clientes pagos; sin administración real de SAP ni Oracle). Descarga gratuita en español e inglés.",
      "bookBtnEn": "PDF Inglés (88 pp.)",
      "bookBtnEs": "Descargar PDF ES (97 pp.)",
      "bookBtnThesis": "Tesis y Radar 14 Aristas",
      "libSearchLabel": "Buscar documentos",
      "libSearchPlaceholder": "Filtrar por título, tema o mecanismo (ej. STPA, Olist, anular)…",
      "libCatAll": "Todas",
      "libCatGuardrails": "Guardarraíles y Arquitectura",
      "libCatNotes": "Notas de Campo (C-Level)",
      "libCatAudits": "Auditorías Empíricas",
      "libCatMonograph": "Monografía",
      "libLangAll": "Todos",
      "libLangEn": "EN",
      "libLangEs": "ES",
      "libCountCuratedSuffix": "destacados de",
      "libCountFilteredSuffix": "documentos visibles",
      "libToggleExpand": "Mostrar todos los 33 documentos",
      "libToggleCollapse": "Volver a 6 destacados",
      "libEmpty": "Ningún documento coincide con el filtro activo.",
      "libReadHtml": "Leer HTML",
      "libDownloadPdf": "PDF",
      "libPagesSuffix": "pp.",
      "collabTitle": "Colaboración, Frontera de Veracidad y Contacto",
      "collabSub": "Cómo colaboro con equipos de ingeniería, producto y operaciones, junto al borde transparente de lo que sí afirmo y no afirmo.",
      "collab1Title": "Descubrimiento de Producto e Ingeniería",
      "collab1Desc": "Recorro cuellos del turno y exportaciones reales antes de escribir prompts o conectores ERP, traduciendo flujos ambiguos en especificaciones tipadas y máquinas de estado.",
      "collab2Title": "Ingeniería de Guardarraíles y Evaluación",
      "collab2Desc": "Separo triaje probabilístico de matemática financiera determinista, aplico compuertas de lectura, staging firmado con TTL y suites adversariales por propiedades.",
      "collab3Title": "Liderazgo de Operación y Corte",
      "collab3Desc": "Alineo métricas compartidas entre comercial, planificación y bodega, capacito operarios en terreno y sostengo el hypercare hasta extinguir los atajos informales.",
      "claimsYesTitle": "Lo que Sí Afirmo con Evidencia",
      "claimsNoTitle": "Lo que Explícitamente No Afirmo",
      "contactTitle": "Contacto para Sistemas y Supply Chain",
      "contactSub": "Disponible para roles de Deployment Strategist, Arquitectura de Producto IA y Sistemas de Operaciones (remoto EE. UU./LATAM, viajes o reubicación).",
      "copyEmailBtn": "Copiar Correo",
      "copiedFeedback": "Copiado al portapapeles: marcos.stipicic@gmail.com",
      "copyManualFeedback": "Correo: marcos.stipicic@gmail.com",
      "sendEmailBtn": "Enviar Correo",
      "cvStripTitle": "Ediciones Completas de CV (PDF 1 Página)",
      "cvDsAts": "Descargar CV DS",
      "cvDsDark": "CV DS (Edición Oscura)",
      "cvOpsAts": "Descargar CV Ops",
      "cvOpsDark": "CV Ops (Edición Oscura)",
      "footerScope": "Portafolio ejecutivo y técnico | Diseñado exclusivamente para equipos que contratan.",
      "footerTop": "Subir al inicio",
      "footerThesis": "Tesis y Blog",
      "footerSynth": "Síntesis Empírica (5 pp.)",
      "footerDemo": "Estudio 3D Interactivo",
      "libDocsWord": "documentos",
      "cardRuleToggle": "Ver autoridad de firma, vencimiento TTL, compare-and-swap y reversión",
      "empScaleRatio": "Multiplicador inflación (0x-8x)",
      "empBpiLbl": "BPI-2019 OC (251.7k)",
      "empBpiVal": "7.42x bruta",
      "empBpiSub": "7.39B EUR suma GR vs. 0.997B EUR OC",
      "empChileLbl": "ChileCompra 2025 (5.14M)",
      "empChileVal": "2.24x rep.",
      "empChileSub": "605,852 OC repiten total por fila",
      "empScaleShare": "Proporción en 2,708 reclamos (0%-100%)",
      "empOlistLbl": "Olist Marketplace (95.8k)",
      "empOlistVal": "56.9% pre-entrega",
      "empOlistSub": "1,542 previos a entrega (43.1% post)",
      "ariaPrimaryNav": "Navegación principal",
      "ariaLangSwitch": "Selector de idioma",
      "ariaProjFilters": "Filtros por categoría de proyecto",
      "ariaLibLangFilters": "Filtro por idioma del documento",
      "ariaLibCatFilters": "Filtro por categoría del documento",
      "ariaCpDiagram": "Esquema interactivo de cinco etapas del plano de control",
      "ariaCpStepper": "Etapas del plano de control",
      "ariaLeadControls": "Escenarios de tiempo de reposición",
      "nojsCardNote": "Sin JavaScript: se muestra el cálculo determinista base a 30 días. Habilita JavaScript para simular 20d/40d y degradación fail-closed.",
      "nojsLibSummary": "Ver los 27 PDFs y lectores HTML adicionales sin JavaScript (33 en total)"
    }
  },
  "controlPlane": [
    {
      "id": "cp-1",
      "linkHrefEn": "https://github.com/esstipi-debug/fieldproof",
      "linkHrefEs": "https://github.com/esstipi-debug/fieldproof",
      "linkExternal": true,
      "en": {
        "step": "01 Floor & Extract",
        "inv": "Raw exports are strictly immutable; dirty inputs are hashed with SHA-256 and quarantined cleanly before parsing.",
        "blk": "Prevents silent CSV corruption, mixed-currency summing, and unlogged formula injection from reaching downstream calculators.",
        "impl": "fieldproof intake CLI (17 passing stdlib tests) and decoupled Level-0 playbook ingestion.",
        "linkLabel": "Open fieldproof Repo"
      },
      "es": {
        "step": "01 Piso y Extracción",
        "inv": "Las exportaciones crudas son inmutables; entradas sucias reciben hash SHA-256 y cuarentena antes del cálculo.",
        "blk": "Evita corrupción silenciosa de CSV, suma de monedas mezcladas e inyección de fórmulas en planillas gemelas.",
        "impl": "CLI fieldproof intake (17 tests pasan en librería estándar) e ingesta desacoplada Nivel 0.",
        "linkLabel": "Abrir Repo fieldproof"
      }
    },
    {
      "id": "cp-2",
      "linkHrefEn": "papers/operational-record-synthesis-en.html",
      "linkHrefEs": "papers/operational-record-synthesis-en.html",
      "linkExternal": true,
      "en": {
        "step": "02 Integrity Gate",
        "inv": "One-to-many join fanouts, negative baselines, blocked-stock imbalances, and untrusted prompt taint must fail closed.",
        "blk": "Stops 7.42x cumulative snapshot inflation (BPI-2019), 2.24x header duplication (ChileCompra), and 28 prompt-injection vectors.",
        "impl": "nosilo_core taint/quarantine gates, PreToolGate, and SQL metamorphic assertions.",
        "linkLabel": "Read 5p Empirical Synthesis"
      },
      "es": {
        "step": "02 Compuerta Datos",
        "inv": "Cruces uno-a-muchos, bases negativas, desbalances de stock bloqueado y contaminación de prompts fallan cerrados.",
        "blk": "Detiene inflación 7.42x de snapshots (BPI-2019), duplicación 2.24x de cabeceras (ChileCompra) y 28 vectores de inyección.",
        "impl": "Compuertas taint/cuarentena en nosilo_core, PreToolGate y aserciones metamórficas SQL.",
        "linkLabel": "Leer Síntesis Empírica"
      }
    },
    {
      "id": "cp-3",
      "linkHrefEn": "https://github.com/esstipi-debug/mellon",
      "linkHrefEs": "https://github.com/esstipi-debug/mellon",
      "linkExternal": true,
      "en": {
        "step": "03 Deterministic Math",
        "inv": "Probabilistic models propose; deterministic Python/SQL engines compute inventory cost, lead-time risk, and Pacioli conservation.",
        "blk": "Eliminates hallucinated PO quantities, silent zero imputation on missing data, and ungrounded KPI guesses.",
        "impl": "Zero-LLM replenishment math inside the private engine (11,388 passing tests) and 3-axis dock FSM (12 safe states).",
        "linkLabel": "Open mellon Repo"
      },
      "es": {
        "step": "03 Cálculo Seguro",
        "inv": "Los modelos proponen; motores deterministas en Python/SQL calculan costo de inventario, riesgo y cuadratura contable.",
        "blk": "Elimina cantidades alucinadas de compra, imputación silenciosa de ceros y estimaciones sin respaldo.",
        "impl": "Matemática zero-LLM del motor privado (11,388 pruebas en verde) y autómata de muelle 3 ejes (12 estados seguros).",
        "linkLabel": "Abrir Repo mellon"
      }
    },
    {
      "id": "cp-4",
      "linkHrefEn": "papers/deterministic-guardrails-architecture-en.html",
      "linkHrefEs": "papers/guardrails-deterministas-arquitectura-es.html",
      "linkExternal": true,
      "en": {
        "step": "04 Signed Staging",
        "inv": "No mutation fires without an explicit operator reason, Ed25519/HMAC-SHA256 approval within 120s/900s TTL, CAS, and lease fencing.",
        "blk": "Blocks rubber-stamp approvals, stale spreadsheet overwrites, replay attacks, and server-threshold bypasses.",
        "impl": "nosilo_core/writeback.py, anti-rubber-stamp gates, and locally tested Odoo XML-RPC draft PO staging.",
        "linkLabel": "Read Guardrails Architecture"
      },
      "es": {
        "step": "04 Borrador Firmado",
        "inv": "Ninguna mutación corre sin razón explícita, firma Ed25519/HMAC-SHA256 vigente (TTL 120s/900s), CAS y lease fencing.",
        "blk": "Bloquea aprobaciones mecánicas, sobreescritura de planillas obsoletas, ataques de repetición y saltos de umbral.",
        "impl": "nosilo_core/writeback.py, gates anti-rubber-stamp y pruebas locales sobre borradores Odoo XML-RPC.",
        "linkLabel": "Leer Arquitectura Guardarraíles"
      }
    },
    {
      "id": "cp-5",
      "linkHrefEn": "papers/audit-rollback-ledger-en.html",
      "linkHrefEs": "papers/auditoria-rollback-ledger-es.html",
      "linkExternal": true,
      "en": {
        "step": "05 Rollback & 90d Check",
        "inv": "Every write stages an atomic pre-write backup, hash-chained audit envelope, and a scheduled 90-day baseline reconciliation.",
        "blk": "Prevents irreversible ERP drift and silent post-go-live regression once shift shortcuts adapt to the rollout.",
        "impl": "event-envelope/1 contract (25 passing tests), white-label twin workbook undo, and 90-day drift audit protocol.",
        "linkLabel": "Open Audit & Rollback Ledger"
      },
      "es": {
        "step": "05 Reversión y 90d",
        "inv": "Cada escritura guarda respaldo atómico previo, sobre encadenado por hash y verificación contra línea base a 90 días.",
        "blk": "Previene deriva irreversible del ERP y regresión silenciosa cuando los atajos del turno se adaptan al despliegue.",
        "impl": "Contrato event-envelope/1 (25 tests pasando), deshacer en gemelo Excel marca blanca y chequeo a 90 días.",
        "linkLabel": "Abrir Dossier Ledger y Rollback"
      }
    }
  ],
  "projects": [
    {
      "id": "kern",
      "category": "ai-guardrails",
      "statusKind": "private",
      "en": {
        "title": "Deterministic Inventory, Replenishment & ERP/MCP Control Plane",
        "badge": "Private Repo | 0 Clients",
        "summary": "Python and SQL replenishment engine paired with an MCP server and fail-closed writeback governance tested locally against Odoo XML-RPC draft orders.",
        "metrics": [
          "11,388 passing tests @ dca4e31",
          "61 capabilities",
          "39-tool MCP server",
          "28-injection taint suite"
        ],
        "architecture": "Built directing AI coding agents paired with adversarial diff review and deterministic CI: zero-LLM financial math separated strictly from agentic orchestration; IFC/CaMeL taint-tracking and quarantine gates; Ed25519 and HMAC-SHA256 signed approval staging (120s/900s TTL); compare-and-swap + lease fencing; anti-rubber-stamp promotion gates; rollback on local Odoo XML-RPC drafts; Dec 2026 decoupled Level-0 playbooks, white-label Excel twin with formula-injection defusal, and empirical intraday censoring.",
        "solves": "Stops language models from hallucinating inventory numbers, double-counting transit stock, or executing silent live ERP mutations without signed human accountability and undo paths.",
        "limits": "Private repository (read access shared on request for technical review); 0 paying clients in production; Odoo XML-RPC writebacks tested solely against local draft instances."
      },
      "es": {
        "title": "Motor Determinista de Inventario, Reposición y Plano de Control ERP/MCP",
        "badge": "Repo Privado | 0 Clientes",
        "summary": "Motor de reposición en Python y SQL acoplado a servidor MCP y gobernanza de escritura fail-closed probada localmente contra órdenes en borrador en Odoo XML-RPC.",
        "metrics": [
          "11,388 pruebas en verde @ dca4e31",
          "61 capacidades",
          "Servidor MCP 39 tools",
          "Suite 28 inyecciones"
        ],
        "architecture": "Construido dirigiendo agentes de código IA con revisión adversarial y CI determinista: matemática financiera sin LLM separada del orquestador; rastreo taint IFC/CaMeL y compuertas de cuarentena; staging de aprobación firmado con Ed25519 y HMAC-SHA256 (TTL 120s/900s); compare-and-swap + lease fencing; gates anti-rubber-stamp; reversión sobre borradores Odoo XML-RPC; módulos dic-2026: playbooks Nivel 0 desacoplados, gemelo Excel marca blanca con desactivación de fórmulas y censura intradiaria.",
        "solves": "Impide que modelos probabilísticos alucinen cantidades de compra, dupliquen tránsito o ejecuten mutaciones silenciosas en el ERP sin firma humana ni reversión.",
        "limits": "Repositorio privado (acceso de lectura a pedido para revisión técnica); 0 clientes pagos en producción; escrituras Odoo XML-RPC verificadas exclusivamente en borradores locales."
      },
      "links": [
        {
          "hrefEn": "papers/operational-record-synthesis-en.html",
          "hrefEs": "papers/operational-record-synthesis-en.html",
          "labelEn": "Read Technical Synthesis",
          "labelEs": "Leer Síntesis Técnica",
          "external": true
        },
        {
          "hrefEn": "papers/deterministic-guardrails-architecture-en.html",
          "hrefEs": "papers/guardrails-deterministas-arquitectura-es.html",
          "labelEn": "Guardrails Architecture",
          "labelEs": "Arquitectura Guardarraíles",
          "external": true
        }
      ]
    },
    {
      "id": "mellon-fdekit",
      "category": "opensource-audits",
      "statusKind": "open",
      "en": {
        "title": "Open-Source Receiving & Forensic Intake Kits (mellon & fieldproof)",
        "badge": "MIT Open Source | Public",
        "summary": "Public deterministic guardrail suites enforcing 5-column WMS event-log contracts, decoupled 3-axis receiving state machines, and zero-dependency forensic CSV triage.",
        "metrics": [
          "1,197 passing local (mellon)",
          "1,198 passing CI",
          "35 FSM property probes",
          "17 passing (fieldproof)"
        ],
        "architecture": "Built directing AI coding agents alongside deterministic property suites and Hypothesis fuzzing: Receiving Kit (esstipi-debug/mellon) implements a 3-axis (physical, financial, dock) FSM pruning 64 theoretical states to 12 legal states, synthetic SQLite assertions modeled on canonical S/4HANA movement codes, 50,000 adversarial transitions, and hash-chained event-envelope/1 logs; paired with zero-dependency stdlib CLI fieldproof (17 passing tests).",
        "solves": "Catches repeated cumulative snapshots (7.42x in BPI-2019), premature financial release without weighbridge proof, and silent null/negative-baseline math before touching any live warehouse.",
        "limits": "All SQL assertions run exclusively against in-memory synthetic SQLite fixtures; never executed against live SAP or Oracle production databases. Both mellon and fieldproof are MIT-public on GitHub."
      },
      "es": {
        "title": "Kits Open-Source de Recepción y Auditoría Forense (mellon y fieldproof)",
        "badge": "MIT Open Source | Público",
        "summary": "Suites públicas deterministas que exigen contratos de logs WMS de 5 columnas, máquinas de estado de muelle desacopladas y triaje forense sin dependencias externas.",
        "metrics": [
          "1,197 en verde local (mellon)",
          "1,198 en verde CI",
          "35 sondas FSM",
          "17 en verde (fieldproof)"
        ],
        "architecture": "Construido dirigiendo agentes de código IA junto con suites deterministas y fuzzing Hypothesis: Receiving Kit (esstipi-debug/mellon) implementa una FSM de 3 ejes (12 de 64 estados legales), aserciones sintéticas SQLite con semántica de referencia S/4HANA, 50,000 transiciones adversariales y sobres hash-chained event-envelope/1; acompañado del CLI stdlib fieldproof sin dependencias externas (17 tests pasando).",
        "solves": "Detecta snapshots acumulados repetidos (7.42x en BPI-2019), liberación contable sin báscula física y matemática abierta con bases negativas antes de tocar una bodega real.",
        "limits": "Todas las aserciones SQL corren únicamente sobre esquemas sintéticos SQLite en memoria; jamás ejecutadas sobre SAP ni Oracle en producción. Tanto mellon como fieldproof son repositorios públicos MIT en GitHub."
      },
      "links": [
        {
          "hrefEn": "https://github.com/esstipi-debug/mellon",
          "hrefEs": "https://github.com/esstipi-debug/mellon",
          "labelEn": "GitHub: mellon",
          "labelEs": "GitHub: mellon",
          "external": true
        },
        {
          "hrefEn": "https://github.com/esstipi-debug/fieldproof",
          "hrefEs": "https://github.com/esstipi-debug/fieldproof",
          "labelEn": "GitHub: fieldproof",
          "labelEs": "GitHub: fieldproof",
          "external": true
        }
      ]
    },
    {
      "id": "olist-audit",
      "category": "opensource-audits",
      "statusKind": "open",
      "en": {
        "title": "Re-Runnable Forensic Marketplace Audit (which-record-lies)",
        "badge": "MIT Open Source | Audit",
        "summary": "Deterministic triage separating late-delivery timestamp mismatches from post-delivery seller conflicts across 95,824 delivered Olist marketplace orders.",
        "metrics": [
          "68 passing triage tests (110 pre-reg)",
          "95,824 Olist orders",
          "2,708 claims triaged",
          "56.9% preceded delivery"
        ],
        "architecture": "Built directing AI coding agents with pre-registered falsification hypotheses (PRE-N0-01): evaluates 95,824 delivered Olist orders and 2,708 not-received claims across Poisson seller thresholds (8 of 413 sellers above 99% quantile), documenting both passed timing hypotheses (H-N1 96/100) and failed downstream hypotheses (H-N2 42/100; Annex B 0/4).",
        "solves": "Prevents blaming warehouse pickers or scoring customers unfairly when 1,542 of 2,708 claims were recorded before the carrier logged delivery.",
        "limits": "Single public marketplace dataset (Olist Brazil 2016-2018); day-level granularity; Portuguese keyword filter mixes missing with partial or damaged parcels; flagged seller marks statistical excess with legal fault unconfirmed."
      },
      "es": {
        "title": "Auditoría Forense Re-Ejecutable sobre Datos Públicos (which-record-lies)",
        "badge": "MIT Open Source | Auditoría",
        "summary": "Triaje determinista que separa pedidos atrasados de conflictos reales tras la entrega en 95,824 órdenes entregadas del dataset público Olist.",
        "metrics": [
          "68 pruebas en verde (110 con pre-reg)",
          "95,824 pedidos Olist",
          "2,708 reclamos",
          "56.9% previos a entrega"
        ],
        "architecture": "Construido dirigiendo agentes de código IA bajo protocolo pre-registrado de falsación (PRE-N0-01): audita 95,824 órdenes Olist y 2,708 reclamos de no recepción con umbrales de Poisson por vendedor (8 de 413 sobre cuantil 99%), preservando tanto hipótesis aprobadas (H-N1 96/100) como rechazos registrados (H-N2 42/100; Anexo B 0/4).",
        "solves": "Evita culpar a bodega o penalizar clientes cuando 1,542 de 2,708 reclamos “no recibí” fueron escritos el día de la entrega registrada o antes.",
        "limits": "Un único marketplace público (Olist Brasil 2016-2018); granularidad diaria; filtro de texto agrupa faltantes con daños parciales; un vendedor sobre umbral estadístico no implica culpabilidad."
      },
      "links": [
        {
          "hrefEn": "https://github.com/esstipi-debug/esstipi-debug/tree/main/demos/which-record-lies",
          "hrefEs": "https://github.com/esstipi-debug/esstipi-debug/tree/main/demos/which-record-lies",
          "labelEn": "GitHub: which-record-lies",
          "labelEs": "GitHub: which-record-lies",
          "external": true
        },
        {
          "hrefEn": "papers/not-received-but-delivered-en.html",
          "hrefEs": "papers/not-received-but-delivered-en.html",
          "labelEn": "Read Audit Dossier",
          "labelEs": "Leer Dossier Auditoría",
          "external": true
        }
      ]
    },
    {
      "id": "graphs-validators",
      "category": "ai-guardrails",
      "statusKind": "private",
      "en": {
        "title": "Provenance Graphs, DAG Validators & Archived Field Kit (fdekit)",
        "badge": "Private Repo | 0 Clients",
        "summary": "Deterministic verification architecture binding every written claim to line-level source evidence, RDF/SHACL shapes, and Pydantic v2 + NetworkX DAG context slicers.",
        "metrics": [
          "2,329 provenance nodes",
          "3,464 typed edges",
          "R0-R6 DAG + 9 defect tests",
          "1,187 passing (fdekit private)"
        ],
        "architecture": "Built directing AI coding agents with deterministic self-checks: (1) Corpus provenance graph verifying 57/57 domain concepts against on-disk code modules and primary references; (2) Pydantic v2 + NetworkX DAG validator enforcing R0-R6 rules and isolated LLM context slices (9 tests covering invariants, slicing & 6/6 defect checks; 18 total); (3) Private archived predecessor Field Kit (mytra-fde / fdekit, 1,187 passing tests) whose receiving contracts evolved into public MIT mellon (1,197 passing local / 1,198 CI).",
        "solves": "Curbs LLM drift, citation fabrication, stale claim inflation, and broken dependency chains across large multi-file technical specs and agent workflows.",
        "limits": "Private internal tooling and archived prototype suite (read review on request); 0 paying commercial SaaS clients."
      },
      "es": {
        "title": "Grafos de Procedencia, Validadores DAG y Field Kit Archivo (fdekit)",
        "badge": "Privado | 0 Clientes",
        "summary": "Arquitectura de verificación que ancla cada afirmación a su línea exacta en código o fuente primaria mediante RDF/SHACL, Pydantic v2 y NetworkX.",
        "metrics": [
          "2,329 nodos de procedencia",
          "3,464 aristas tipadas",
          "DAG R0-R6 + 9 pruebas defecto",
          "1,187 en verde (fdekit privado)"
        ],
        "architecture": "Construido dirigiendo agentes de código IA con chequeos deterministas: (1) Grafo de procedencia de corpus que contrasta 57/57 conceptos contra código en disco y fuentes primarias; (2) Validador DAG Pydantic v2 + NetworkX con reglas R0-R6 y context slicer aislado (9 pruebas en suite DAG + 6/6 defectos; 18 totales); (3) Predecesor privado archivado Field Kit (mytra-fde / fdekit, 1,187 pruebas en verde) cuyos contratos de recepción evolucionaron al repo público MIT mellon (1,197 pasan local / 1,198 CI).",
        "solves": "Frena deriva documental, citas inventadas, inflación de grados de evidencia y dependencias rotas en flujos con subagentes de texto.",
        "limits": "Infraestructura interna privada y suite prototipo archivada (revisión a pedido); 0 clientes SaaS pagos."
      },
      "links": [
        {
          "hrefEn": "papers/provenance-graphs-dag-validator-en.html",
          "hrefEs": "papers/provenance-graphs-dag-validator-en.html",
          "labelEn": "Read Technical Dossier",
          "labelEs": "Leer Dossier Técnico",
          "external": true
        },
        {
          "hrefEn": "papers/the-deployment-chasm-book3-en.pdf",
          "hrefEs": "papers/el-abismo-del-despliegue-libro3-es.pdf",
          "labelEn": "Download EN PDF (88 pp.)",
          "labelEs": "Descargar PDF ES (97 pp.)",
          "external": true
        }
      ]
    },
    {
      "id": "holy-oly",
      "category": "fullstack-demos",
      "statusKind": "offline",
      "en": {
        "title": "Full-Stack Weightlifting Planning App & UX Adoption Postmortem",
        "badge": "Offline | 0 Clients | No AI",
        "summary": "End-to-end TypeScript/PostgreSQL system built directing AI coding agents alongside a pure-domain engine and adversarial review subagent, leaving a verified expert-adoption postmortem.",
        "metrics": [
          "~44.8k TypeScript LOC",
          "1,332 unit + 31 integration",
          "34 pure I/O-free modules",
          "Adversarial review subagent"
        ],
        "architecture": "Built solo across 567 commits (~44.8k TS LOC, 508 TS files, 27 Prisma migrations, 76 HTTP routes) by directing AI coding agents alongside a read-only adversarial subagent (el-carnicero), strict I/O-free packages/core domain logic (34 modules), NaN->none rank fallback, AES-256-GCM health privacy, and zero runtime AI calls.",
        "solves": "Postmortem insight: even when software preserves editorial control and automates tedious spreadsheets, putting an unvalidated numeric score on what a domain expert judged by eye can trigger replacement anxiety and polite refusal (“my athletes lack smartphones”).",
        "limits": "Currently offline; 0 paying customers; zero runtime AI features inside the application; unvalidated CNS fatigue placeholder formula; solo-built across 567 commits before customer distribution validation; CI integration job red at last main commit."
      },
      "es": {
        "title": "Aplicación Full-Stack de Planificación y Postmortem de Adopción UX",
        "badge": "Offline | 0 Clientes | Sin IA",
        "summary": "Sistema TypeScript/PostgreSQL construido dirigiendo agentes de IA sobre un núcleo puro sin I/O y revisión adversarial de código, documentando una falla real de adopción.",
        "metrics": [
          "~44.8k líneas TypeScript",
          "1,332 unitarios + 31 integración",
          "34 módulos puros sin I/O",
          "Subagente adversarial dev"
        ],
        "architecture": "Monorepo pnpm construido dirigiendo agentes IA de programación (núcleo puro sin I/O, API Fastify 5 + Prisma 6 + PostgreSQL 16, SPA React 18, suscripción MercadoPago con verificación HMAC, cifrado AES-256-GCM, invariante “ausencia de datos jamás es verde” y patrón Repository). Cero llamadas IA en tiempo de ejecución; subagente adversarial en modo lectura revisaba cambios contra reglas de dominio.",
        "solves": "Lección real de adopción: incluso preservando control editorial del experto y quitándole planillas mecánicas, ponerle puntaje numérico a lo que antes evaluaba a ojo activa miedo al reemplazo y excusas pantalla (“no todos tienen teléfono”).",
        "limits": "Actualmente fuera de línea; 0 clientes pagos; sin llamadas LLM en producción; fórmula de fatiga del SNC sin validación; desarrollo individual en 567 commits antes de validar canal; job de integración CI en rojo en el último commit de main."
      },
      "links": [
        {
          "hrefEn": "papers/holy-oly-ux-postmortem-en.html",
          "hrefEs": "papers/holy-oly-ux-postmortem-en.html",
          "labelEn": "Read Full Postmortem",
          "labelEs": "Leer Postmortem Completo",
          "external": true
        }
      ]
    },
    {
      "id": "published-demos",
      "category": "fullstack-demos",
      "statusKind": "live",
      "en": {
        "title": "Interactive 3D Warehouse Simulation (Spanish WebGL)",
        "badge": "Live WebGL | Spanish UI",
        "summary": "Browser-native WebGL walkthrough in Spanish comparing silo bottlenecks against coupled physical flow, paired with the live deterministic Decision Card above.",
        "metrics": [
          "Interactive 3D WebGL (ES)",
          "Opens Dark via #theme=dark",
          "Synthetic Rack & Barrier Sim",
          "Live Deterministic Decision Card"
        ],
        "architecture": "Self-contained HTML/WebGL simulation hosted on this domain under the legacy Narvi prototype name: toggles siloed ordering vs. coupled inventory telemetry inside a 3D rack environment; paired with the client-side deterministic cover calculus card rendered directly on this page.",
        "solves": "Lets engineering, product, and operational executives inspect system mechanisms directly in-browser without provisioning ERP sandboxes.",
        "limits": "Runs on synthetic stock inputs in Spanish (deep link appends #theme=dark to open in dark mode); legacy showcase brand inside viewer differs from personal portfolio name."
      },
      "es": {
        "title": "Simulación 3D Interactiva de Bodega (WebGL)",
        "badge": "En Vivo WebGL | Español",
        "summary": "Recorrido interactivo WebGL en español comparando cuellos de botella por silos frente a flujo físico acoplado, junto con la Tarjeta de Decisión en vivo arriba.",
        "metrics": [
          "Simulación WebGL 3D (ES)",
          "Abre Oscuro vía #theme=dark",
          "Simulador Sintético de Andén",
          "Tarjeta de Decisión Viva"
        ],
        "architecture": "Simulación autónoma HTML/WebGL alojada bajo el nombre heredado del prototipo Narvi: contrasta pedidos por silos frente a telemetría física acoplada en escena 3D; junto con la Tarjeta de Decisión determinista ejecutándose directo en esta página.",
        "solves": "Permite a CTOs, VPs de Producto y COOs inspeccionar cada mecanismo directamente en el navegador sin levantar servidores ni entornos ERP.",
        "limits": "Corre sobre datos sintéticos en español (el enlace usa #theme=dark para abrir directo en tema oscuro); el visor conserva el nombre histórico Narvi en su interfaz interna."
      },
      "links": [
        {
          "hrefEn": "../narvi-demo-3d/index.html#theme=dark",
          "hrefEs": "../narvi-demo-3d/index.html#theme=dark",
          "labelEn": "Launch 3D Sim (ES)",
          "labelEs": "Abrir Sim 3D (ES)",
          "external": true
        }
      ]
    }
  ],
  "timeline": [
    {
      "periodEn": "Mar 2024 - Present",
      "periodEs": "Mar 2024 - Presente",
      "placeEn": "Chile | Independent AI Systems & Supply Chain Consultant",
      "placeEs": "Chile | Consultor Independiente de Sistemas y Supply Chain",
      "titleEn": "Customer Workflow Discovery, Deterministic Guardrails & Open Tooling",
      "titleEs": "Descubrimiento de Flujos en Terreno, Guardarraíles Deterministas y Kits Abiertos",
      "descEn": "One software client: walked undocumented dispatch, yard, and billing shifts at a Santiago recycling operator to map as-is/to-be flows, routing, and SII tax records across Odoo ERP and a custom WMS (engagement ended prior to go-live). Built private inventory & MCP engine (11,388 passing tests), open-source receiving/field kits, and public Olist audit.",
      "descEs": "Un único cliente de software: recorrí turnos sin documentar de despacho, patio y facturación en un operador de reciclaje de Santiago para mapear flujos, rutas y documentos SII en Odoo ERP y WMS a medida (concluyó antes de la puesta en marcha). Construí el motor privado (11,388 pruebas en verde), kits MIT abiertos y auditoría pública Olist."
    },
    {
      "periodEn": "Aug 2022 - Feb 2024",
      "periodEs": "Ago 2022 - Feb 2024",
      "placeEn": "Melbourne, Australia | AGCO Corporation (Named Employer)",
      "placeEs": "Melbourne, Australia | AGCO Corporation (Empleador Nombrado)",
      "titleEn": "Outbound Leader - 50,000+ SKU WMS Cutover & Floor Hypercare",
      "titleEs": "Outbound Leader - Transición WMS 50,000+ SKU e Hypercare en Piso",
      "descEn": "Relocated to Melbourne to take hands-on desk-and-floor ownership across picking, packing, forklift handling, and domestic/international carriers. Closed legacy 3MWorks inventory balances and launched Manhattan Associates WMS across a 50,000+ SKU distribution centre with a 20-person team; trained 23 operators on RF scanning and stayed on shift through hypercare until workarounds stopped, cutting order processing time by ~20%.",
      "descEs": "Me trasladé a Melbourne para asumir ejecución híbrida de escritorio y piso en picking, packing, grúa horquilla y despacho nacional/internacional. Cerré saldos del legado 3MWorks y abrí Manhattan Associates WMS en un centro de distribución de 50,000+ SKU junto a un equipo de 20 personas; capacité a 23 operarios en radiofrecuencia y sostuve el hypercare en turno hasta extinguir atajos, bajando ~20% el tiempo por pedido."
    },
    {
      "periodEn": "May 2020 - Jul 2022",
      "periodEs": "May 2020 - Jul 2022",
      "placeEn": "Chile | Cross-Border DTC & Wholesale E-Commerce (Confidential)",
      "placeEs": "Chile | E-Commerce Transfronterizo DTC y Mayorista (Confidencial)",
      "titleEn": "Strategic Operations Manager - USD 30M P&L & Inventory Recovery",
      "titleEs": "Strategic Operations Manager - P&L de USD 30M y Costo de Inventario",
      "descEn": "Owned a USD 30M P&L across direct-to-consumer and wholesale channels through 300% YoY growth, synchronizing commercial promotions with warehouse SOPs and modeling aggregate statistical demand and lead-time variation to release ~USD 5M in inventory cost.",
      "descEs": "Responsable por P&L de USD 30M en canales directo y mayorista durante crecimiento de 300% anual, acoplando campañas comerciales con procedimientos de bodega y modelando demanda agregada y variabilidad de plazos para liberar ~USD 5M de inventario."
    },
    {
      "periodEn": "Jan 2018 - Apr 2020",
      "periodEs": "Ene 2018 - Abr 2020",
      "placeEn": "Chile & Argentina | Multi-Site Logistics Operator (Confidential)",
      "placeEs": "Chile y Argentina | Operador Logístico Multisitio (Confidencial)",
      "titleEn": "Senior Operations Manager - USD 15M Budget Across 3 Sites (~100 Staff)",
      "titleEs": "Senior Operations Manager - Presupuesto USD 15M, 3 Sitios (~100 Personas)",
      "descEn": "Managed a USD 15M operating budget across three facilities and ~100 staff, replacing lagging weekly management packs with daily cross-site operational control.",
      "descEs": "Gestión de presupuesto de USD 15M en tres instalaciones y ~100 personas, reemplazando reportes semanales rezagados por control operativo diario entre sitios."
    },
    {
      "periodEn": "Mar 2016 - Dec 2017",
      "periodEs": "Mar 2016 - Dic 2017",
      "placeEn": "Chile & Argentina (partly remote from Sydney) | Multi-Site Retailer",
      "placeEs": "Chile y Argentina (parte remoto desde Sídney) | Retailer Multisitio",
      "titleEn": "Supply Chain Planning Manager - 200+ Stores & 15 Planners",
      "titleEs": "Supply Chain Planning Manager - 200+ Locales y 15 Planificadores",
      "descEn": "Led forecasting and replenishment across 200+ retail stores with a team of 15 planners (including remote coordination across a 14-hour time difference from Sydney), automating recurring reports and reducing stockouts.",
      "descEs": "Lideré pronóstico y reposición para más de 200 locales con 15 planificadores (coordinando parcialmente desde Sídney con 14 horas de diferencia), automatizando reportes y bajando quiebres de stock."
    },
    {
      "periodEn": "Jun 2013 - Feb 2016",
      "periodEs": "Jun 2013 - Feb 2016",
      "placeEn": "Chile | Distribution & Logistics Operators (Confidential)",
      "placeEs": "Chile | Distribuidora y Operador Logístico (Confidencial)",
      "titleEn": "Inventory & Financial Analyst (USD 100M Portfolio) / Planning Leader",
      "titleEs": "Analista de Inventario y Finanzas (USD 100M) / Líder de Planificación",
      "descEn": "2014-2016: analysed a USD 100M inventory portfolio, building OPEX cost-allocation models and running network-wide inventory accuracy and cycle-counting programs. 2013-2014: supported a WMS rollout, wrote floor SOPs, and identified ~USD 2M in annual savings.",
      "descEs": "2014-2016: analicé una cartera de inventario de USD 100M con modelos OPEX y programas de exactitud y conteo cíclico en toda la red. 2013-2014: apoyé una implementación WMS, redacté procedimientos de piso e identifiqué ~USD 2M en ahorro anual."
    },
    {
      "periodEn": "2013 - Present (Parallel)",
      "periodEs": "2013 - Presente (En paralelo)",
      "placeEn": "7+ Independent Operational Projects | Warehousing, Retail & Manufacturing",
      "placeEs": "7+ Encargos Independientes | Bodegaje, Retail y Manufactura",
      "titleEn": "Incentive Diagnostics, Process Mapping & Adoption Postmortem",
      "titleEs": "Diagnóstico de Incentivos, Mapas de Proceso y Postmortem de Adopción",
      "descEn": "Across 7+ parallel independent operational projects, walked floors to build process maps, KPI dashboards, and root-cause fixes: in one case tracing mixed, short, and damaged orders to a per-operator output bonus and retiring it for customer-satisfaction metrics (zero complaints and response time). Separate software postmortem (Holy Oly): built ~44.8k LOC TypeScript app directing AI coding agents (0 in-app AI, offline today, 0 paying clients), observing how scoring expert judgment triggers refusal.",
      "descEs": "En más de 7 encargos paralelos recorrí pisos operativos para construir mapas de proceso, tableros KPI y correcciones de causa raíz: en un caso rastreé pedidos mezclados, faltantes y dañados hasta un bono por producción individual y lo reemplacé por satisfacción al cliente (cero reclamos y tiempo de respuesta). En paralelo, Holy Oly (app de halterofilia construida dirigiendo agentes IA, ~44.8k LOC TS, 0 IA embebida, hoy fuera de línea y 0 clientes pagos) dejó la lección de resistencia al cuantificar el juicio experto."
    }
  ],
  "claimsYes": [
    {
      "en": "13 years of direct operational execution across Chile, Argentina, and Australia (AGCO Melbourne 50,000+ SKU cutover, USD 30M P&L, USD 15M budget, 200+ retail stores).",
      "es": "13 años de ejecución operativa directa en Chile, Argentina y Australia (transición WMS 50,000+ SKU en AGCO Melbourne, P&L USD 30M, presupuesto USD 15M, 200+ locales)."
    },
    {
      "en": "Private systems (read review on request; 0 paying clients): deterministic replenishment engine & 39-tool MCP server (kern, 11,388 passing tests @ dca4e31), Odoo XML-RPC local draft rollback, archived Field Kit (fdekit, 1,187 passing tests), and offline Holy Oly (1,332 unit + 31 integration tests).",
      "es": "Repositorios privados (revisión a pedido; 0 clientes pagos): motor de reposición y servidor MCP 39 herramientas (kern, 11,388 pruebas en verde @ dca4e31), rollback local en borradores Odoo XML-RPC, Field Kit archivado (fdekit, 1,187 pruebas en verde) y Holy Oly offline (1,332 unit + 31 integración)."
    },
    {
      "en": "Public MIT open-source kits built directing AI coding agents: Receiving Kit mellon (1,197 passing local / 1,198 CI), zero-dependency fieldproof CLI (17 passing tests), and reproducible Olist audit which-record-lies (68 core triage tests across 95,824 orders).",
      "es": "Kits públicos MIT construidos dirigiendo agentes de código IA: Receiving Kit mellon (1,197 pruebas en verde / 1,198 CI), CLI stdlib fieldproof (17 tests en verde) y auditoría reproducible Olist which-record-lies (68 tests en 95,824 pedidos)."
    },
    {
      "en": "Deterministic YAML/RDF ontology trees, claim-provenance graph (2,329 nodes, 3,464 edges), R0-R6 DAG validator, and 37-thesis monograph published free in EN and ES.",
      "es": "Árboles ontológicos YAML/RDF deterministas, grafo de procedencia de afirmaciones (2,329 nodos, 3,464 aristas), validador DAG R0-R6 y monografía de 37 tesis gratuita en EN y ES."
    }
  ],
  "claimsNo": [
    {
      "en": "Never operated SAP or Oracle in production (verified SQL assertions run strictly on synthetic in-memory SQLite tables).",
      "es": "Nunca operé SAP ni Oracle en producción (las aserciones SQL corren únicamente sobre esquemas sintéticos en SQLite en memoria)."
    },
    {
      "en": "Zero paying production customers for built software (pre-revenue prototypes; one 2024 recycling operator engagement ended prior to go-live).",
      "es": "Cero clientes pagos en producción para el software propio (prototipos pre-revenue; un único cliente en 2024 concluyó antes de la puesta en marcha)."
    },
    {
      "en": "Zero runtime AI shipped inside Holy Oly (built directing AI coding agents; offline today) and zero live plant autonomous deployments (floor autonomy specs hold 0 LOC).",
      "es": "Cero IA embebida en ejecución dentro de Holy Oly (construida dirigiendo agentes IA; hoy fuera de línea) y cero despliegues autónomos en plantas activas (especificaciones móviles de andén tienen 0 líneas de código)."
    },
    {
      "en": "Zero AI attributed to 2013-2024 salaried roles; 2020-2022 demand model aggregated total volume at portfolio level; one full WMS cutover (AGCO) plus 2013 rollout support (archival wording in Book 3 Thesis 28 is superseded by this strict boundary).",
      "es": "Cero IA atribuida a roles de 2013-2024; el pronóstico 2020-2022 fue de demanda agregada; una transición completa de WMS (AGCO) más apoyo en 2013 (la redacción de archivo en la Tesis 28 del Libro 3 queda acotada por esta frontera estricta)."
    }
  ],
  "library": [
    {
      "id": "book3-theses",
      "category": "monograph",
      "audience": "All",
      "date": "2026-12",
      "featured": true,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "Book 3: The Deployment Chasm (37 Theses Edition)",
        "thesis": "Self-contained 37-thesis monograph explaining why enterprise software fails between the system record and real floor shifts.",
        "mechanism": "Covers incentive distortion, shift workarounds, read-only audits, and fail-closed guardrail design.",
        "format": "Free Full PDF"
      },
      "es": {
        "title": "Libro 3: El Abismo del Despliegue (Edición 37 Tesis)",
        "thesis": "Monografía autocontenida de 37 tesis sobre por qué el software empresarial quiebra entre el registro ERP y el piso operativo.",
        "mechanism": "Cubre distorsión de incentivos, atajos de turno, auditorías de solo lectura y guardarraíles fail-closed.",
        "format": "PDF Completo Gratis"
      },
      "files": {
        "en": {
          "href": "papers/the-deployment-chasm-book3-en.pdf",
          "pages": 88,
          "kind": "pdf"
        },
        "es": {
          "href": "papers/el-abismo-del-despliegue-libro3-es.pdf",
          "pages": 97,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "audit-rollback-ledger",
      "category": "guardrails",
      "audience": "CTO / Staff Eng / Security",
      "date": "2026-12",
      "langs": [
        "en",
        "es"
      ],
      "featured": true,
      "en": {
        "title": "Audit, Undo Snapshots & 90-Day Ledger Verification",
        "thesis": "Combines public SHA-256 hash-chained event envelopes (event-envelope/1) with 120s Ed25519 approval staging and Odoo draft undo paths.",
        "mechanism": "Rejects binary floats fail-closed prior to hashing, binds every execution or undo envelope to signature_ref, and enforces CAS + lease fencing.",
        "format": "Dark HTML (EN / ES)"
      },
      "es": {
        "title": "Auditoría, Rollback en Borrador y Verificación a 90 Días",
        "thesis": "Combina sobres encadenados por SHA-256 (event-envelope/1) con ventanas Ed25519 de 120s y rutas undo en borradores Odoo.",
        "mechanism": "Rechaza flotantes antes del hashing, exige signature_ref en ejecuciones o reversiones y aplica compare-and-swap + lease fencing.",
        "format": "HTML Oscuro (EN / ES)"
      },
      "files": {
        "en": {
          "href": "papers/audit-rollback-ledger-en.html",
          "pages": null,
          "kind": "html"
        },
        "es": {
          "href": "papers/auditoria-rollback-ledger-es.html",
          "pages": null,
          "kind": "html"
        }
      }
    },
    {
      "id": "guardrails-arch-reader",
      "category": "guardrails",
      "audience": "CTO / CISO",
      "date": "2026-10",
      "featured": true,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "Deterministic AI Guardrails: Architecture & Governance",
        "thesis": "Why prompt filters fail transactional systems and why probabilistic models must never touch an ACID ledger directly.",
        "mechanism": "Three-Plane Architecture, Pacioli conservation, loud degradation (None vs 0.0), and signed staging.",
        "format": "HTML Reader"
      },
      "es": {
        "title": "Doctrina y Arquitectura de Guardrails Deterministas",
        "thesis": "Por qué los filtros de lenguaje fallan en sistemas transaccionales y ningún modelo probabilístico debe tocar el libro mayor.",
        "mechanism": "Arquitectura de Tres Planos, conservación contable, degradación ruidosa (None vs 0.0) y staging firmado.",
        "format": "Lector HTML"
      },
      "files": {
        "en": {
          "href": "papers/deterministic-guardrails-architecture-en.html",
          "pages": null,
          "kind": "html"
        },
        "es": {
          "href": "papers/guardrails-deterministas-arquitectura-es.html",
          "pages": null,
          "kind": "html"
        }
      }
    },
    {
      "id": "guardrails-manual-reader",
      "category": "guardrails",
      "audience": "Staff / FDE",
      "date": "2026-10",
      "featured": false,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "Technical Manual: Guardrails Implementation & Evaluation",
        "thesis": "Step-by-step engineering pattern from physical law to immutable Pydantic contracts, decoupled 3D FSM, and property fuzzing.",
        "mechanism": "Strict frozen models, anti-replay monotonic clocks, 6 adversarial probes (P1-P6), and 50,000 mutations.",
        "format": "HTML Reader"
      },
      "es": {
        "title": "Manual Técnico de Guardrails: Implementación y Verificación",
        "thesis": "Pipeline de ingeniería desde la ley física hasta contratos inmutables Pydantic, FSM 3D desacoplada y fuzzing.",
        "mechanism": "Modelos congelados, monotonicidad anti-replay, sondas P1-P6 y verificación adversarial con 50,000 mutaciones.",
        "format": "Lector HTML"
      },
      "files": {
        "en": {
          "href": "papers/deterministic-guardrails-manual-en.html",
          "pages": null,
          "kind": "html"
        },
        "es": {
          "href": "papers/guardrails-deterministas-manual-es.html",
          "pages": null,
          "kind": "html"
        }
      }
    },
    {
      "id": "stpa-kern-odoo",
      "category": "guardrails",
      "audience": "Safety / CTO",
      "date": "2026-10",
      "featured": true,
      "langs": [
        "es"
      ],
      "en": {
        "title": "Formal STPA Safety Analysis: AI Write Control into ERP (ES)",
        "thesis": "Systems-Theoretic Process Analysis classifying 11 Unsafe Control Actions across AI orchestration and ERP writebacks.",
        "mechanism": "Binds System Losses (L1-L4) and Hazards (H1-H4) to hard quarantine limits and signed human veto gates.",
        "format": "HTML Reader (ES)"
      },
      "es": {
        "title": "Análisis STPA Formal: Control Seguro de Escritura IA en ERP",
        "thesis": "Análisis formal bajo estándar MIT STAMP/STPA que clasifica 11 Acciones de Control Inseguras entre agente IA y ERP.",
        "mechanism": "Conecta pérdidas (L1-L4) y peligros (H1-H4) con topes físicos en cuarentena y veto humano firmado.",
        "format": "Lector HTML (ES)"
      },
      "files": {
        "es": {
          "href": "papers/analisis-stpa-kern-odoo-es.html",
          "pages": null,
          "kind": "html"
        }
      }
    },
    {
      "id": "operational-record-synthesis",
      "category": "audits",
      "audience": "CTO / Research",
      "date": "2026-11-29",
      "featured": true,
      "langs": [
        "en"
      ],
      "en": {
        "title": "Operational Record Synthesis (BPI-2019, Olist & ChileCompra 2025)",
        "thesis": "Five-page open empirical synthesis showing why dirty tables break multi-step AI coordination prior to upstream SQL/Python gates.",
        "mechanism": "Audits 251,734 BPI-2019 POs (7.42x inflation), 95,824 Olist orders, and 5,141,142 ChileCompra rows (2.24x header duplication).",
        "format": "5-Page Dark Reader"
      },
      "es": {
        "title": "Síntesis Empírica de Registros Operativos (BPI-2019, Olist y ChileCompra)",
        "thesis": "Síntesis empírica abierta de 5 páginas sobre cómo los datos sucios quiebran la coordinación agéntica sin compuertas previas.",
        "mechanism": "Audita 251,734 órdenes BPI-2019 (inflación 7.42x), 95,824 pedidos Olist y 5,141,142 filas ChileCompra (2.24x).",
        "format": "Lector HTML (EN)"
      },
      "files": {
        "en": {
          "href": "papers/operational-record-synthesis-en.html",
          "pages": null,
          "kind": "html"
        }
      }
    },
    {
      "id": "not-received-but-delivered",
      "category": "audits",
      "audience": "CTO / COO",
      "date": "2026-11-14",
      "featured": false,
      "langs": [
        "en"
      ],
      "en": {
        "title": "Public Olist Audit: “Not Received” vs. Recorded Delivery",
        "thesis": "Re-runnable timeline triage proving 56.9% (1,542 of 2,708) of “not received” claims on delivered Olist orders preceded recorded delivery.",
        "mechanism": "Pairs day-level timestamp precedence checks with 99% Poisson seller-excess bounds and explicit failed pre-registered hypotheses (H-N2 42/100).",
        "format": "HTML Audit Dossier"
      },
      "es": {
        "title": "Auditoría Olist: Reclamos “No Recibí” vs. Entrega Registrada",
        "thesis": "Triaje reproducible que demuestra que 56.9% (1,542 de 2,708) de reclamos “no recibí” se escribieron antes o el día de entrega.",
        "mechanism": "Cruza fechas diarias contra cuantil Poisson del 99% en 413 vendedores conservando hipótesis refutadas (H-N2 42/100).",
        "format": "Dossier HTML (EN)"
      },
      "files": {
        "en": {
          "href": "papers/not-received-but-delivered-en.html",
          "pages": null,
          "kind": "html"
        }
      }
    },
    {
      "id": "provenance-graphs-dag-validator",
      "category": "guardrails",
      "audience": "CTO / Research",
      "date": "2026-12",
      "featured": false,
      "langs": [
        "en"
      ],
      "en": {
        "title": "Claim-Provenance Graph & Book 4 YAML DAG Validator (R0-R6)",
        "thesis": "Deterministic verification pipeline preventing LLM drift and citation laundering across 2,329 nodes, 3,464 edges, and Pydantic/NetworkX DAG checks.",
        "mechanism": "Enforces R0-R6 referential, cycle, epistemic-laundering, density, and deprecated-fossil rules plus layer-2 context slicing (9 passing tests).",
        "format": "HTML Technical Dossier"
      },
      "es": {
        "title": "Grafo de Procedencia y Validador DAG YAML/Pydantic (R0-R6)",
        "thesis": "Pipeline determinista que frena deriva documental sobre 2,329 nodos, 3,464 aristas y chequeos estructurales Pydantic v2 + NetworkX.",
        "mechanism": "Aplica reglas R0-R6 de integridad referencial, aciclicidad DAG, piso epistémico y recorte de contexto para LLM (9 pruebas pasan).",
        "format": "Dossier HTML (EN)"
      },
      "files": {
        "en": {
          "href": "papers/provenance-graphs-dag-validator-en.html",
          "pages": null,
          "kind": "html"
        }
      }
    },
    {
      "id": "holy-oly-ux-postmortem",
      "category": "field-notes",
      "audience": "VP Product / CEO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en"
      ],
      "en": {
        "title": "Full-Stack Weightlifting App & UX Adoption Postmortem",
        "thesis": "Architecture and deployment lessons from a ~44.8k LOC TypeScript/PostgreSQL platform built directing AI coding agents (0 in-app AI, 0 paying clients).",
        "mechanism": "Documents pure-domain separation, missing-data invariants, encrypted health redaction, and why quantitative scoring triggered expert refusal.",
        "format": "HTML Postmortem Dossier"
      },
      "es": {
        "title": "App Full-Stack de Halterofilia y Postmortem de Adopción UX",
        "thesis": "Arquitectura y lección de adopción desde ~44.8k líneas TypeScript/PostgreSQL construidas dirigiendo agentes IA (0 IA en app, 0 clientes pagos).",
        "mechanism": "Separa dominio puro sin I/O, invariantes de falta de datos y rechazo del experto frente a puntajes automáticos.",
        "format": "Dossier HTML (EN)"
      },
      "files": {
        "en": {
          "href": "papers/holy-oly-ux-postmortem-en.html",
          "pages": null,
          "kind": "html"
        }
      }
    },
    {
      "id": "one-buyer-not-market",
      "category": "audits",
      "audience": "COO",
      "date": "2026-11-26",
      "featured": true,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "One Buyer Is Not the Market",
        "thesis": "Why restocking what left the shelf and updating next month’s forecast follow two different laws.",
        "mechanism": "Tests one million real invoice lines against fresh disturbance decoupling so bulk wholesale orders stop corrupting forecast baselines.",
        "format": "Field Note PDF"
      },
      "es": {
        "title": "Un Cliente No Es el Mercado",
        "thesis": "Por qué reponer el estante y actualizar el pronóstico del mes siguiente obedecen a leyes distintas.",
        "mechanism": "Contrasta un millón de líneas reales de factura separando perturbaciones puntuales de cambios estructurales de demanda.",
        "format": "Nota de Campo PDF"
      },
      "files": {
        "en": {
          "href": "papers/one-buyer-is-not-the-market-en.pdf",
          "pages": 11,
          "kind": "pdf"
        },
        "es": {
          "href": "papers/un-cliente-no-es-el-mercado-es.pdf",
          "pages": 11,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "think-like-a-thief",
      "category": "guardrails",
      "audience": "CTO / Product",
      "date": "2026-11-21",
      "featured": false,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "Think Like a Thief",
        "thesis": "Pre-launch QA tests whether software crashes; operational failures happen through valid rules nobody guarded.",
        "mechanism": "Abuse-case modeling and pre-cutover adversarial testing across permissions, tolerances, and state transitions.",
        "format": "HTML Reader"
      },
      "es": {
        "title": "Pensar Como Ladrón",
        "thesis": "Las pruebas habituales preguntan si el sistema se cuelga; el despliegue falla por reglas válidas que nadie blindó.",
        "mechanism": "Modelado de abuso y pruebas de estrés previas al corte sobre permisos, tolerancias y transiciones de estado.",
        "format": "Lector HTML"
      },
      "files": {
        "en": {
          "href": "papers/think-like-a-thief-en.html",
          "pages": null,
          "kind": "html"
        },
        "es": {
          "href": "papers/pensar-como-ladron-es.html",
          "pages": null,
          "kind": "html"
        }
      }
    },
    {
      "id": "where-the-record-holds",
      "category": "audits",
      "audience": "CFO / COO",
      "date": "2026-11-26",
      "featured": false,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "Where the Record Holds",
        "thesis": "Companies keep one record nobody fixes afterwards: the fiscal ledger verified externally before posting.",
        "mechanism": "Contrasts SII/tax-enforced transaction rails against unverified internal inventory balances.",
        "format": "Chapter PDF"
      },
      "es": {
        "title": "Donde el Registro Aguanta",
        "thesis": "Las empresas mantienen un único registro que nadie corrige después: el libro tributario verificado externamente antes de emitir.",
        "mechanism": "Contrasta rieles fiscales verificados frente a saldos internos de bodega sin contrapartida física.",
        "format": "Capítulo PDF"
      },
      "files": {
        "en": {
          "href": "papers/where-the-record-holds-en.pdf",
          "pages": 8,
          "kind": "pdf"
        },
        "es": {
          "href": "papers/donde-el-registro-aguanta-es.pdf",
          "pages": 8,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "bot-not-separate",
      "category": "guardrails",
      "audience": "CEO / CTO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "The Bot Is Not a Separate Entity",
        "thesis": "What an AI agent promises a customer legally binds the company, never a detached software persona.",
        "mechanism": "Examines Moffatt v. Air Canada tribunal precedent and outbound tool-gate boundaries for customer-facing agents.",
        "format": "Chapter PDF"
      },
      "es": {
        "title": "El Bot No Es una Entidad Aparte",
        "thesis": "Lo que un agente promete a un cliente compromete a la empresa completa, no a un ente separado.",
        "mechanism": "Analiza precedentes legales de chatbots y compuertas deterministas previas a respuestas externas.",
        "format": "Capítulo PDF"
      },
      "files": {
        "en": {
          "href": "papers/the-bot-is-not-a-separate-entity-en.pdf",
          "pages": 8,
          "kind": "pdf"
        },
        "es": {
          "href": "papers/el-bot-no-es-una-entidad-aparte-es.pdf",
          "pages": 8,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "way-back-untested",
      "category": "guardrails",
      "audience": "CTO / COO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "A Way Back Nobody Has Tested",
        "thesis": "Every cutover plan includes a rollback slide; a rollback nobody rehearsed is a hypothesis.",
        "mechanism": "Defines deterministic undo paths, parallel run gates, and dry-run cutover reversibility checks.",
        "format": "Chapter PDF"
      },
      "es": {
        "title": "Una Vuelta Atrás que Nadie Probó",
        "thesis": "Todo plan de transición incluye una lámina de marcha atrás; una reversión que nadie corrió es una hipótesis.",
        "mechanism": "Define rutas de deshacer deterministas, compuertas de corrida en paralelo y pruebas en seco.",
        "format": "Capítulo PDF"
      },
      "files": {
        "en": {
          "href": "papers/a-way-back-nobody-has-tested-en.pdf",
          "pages": 8,
          "kind": "pdf"
        },
        "es": {
          "href": "papers/una-vuelta-atras-que-nadie-probo-es.pdf",
          "pages": 8,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "forty-years-four-waves",
      "category": "monograph",
      "audience": "All",
      "date": "2026-11-26",
      "featured": false,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "Forty Years, Four Waves, One Workaround",
        "thesis": "ISO 9000, ERP, cloud dashboards, and AI agents each promised floor control while shift workarounds regenerated underneath.",
        "mechanism": "Comparative structural prologue tracing why coercive compliance breeds shadow execution across four technology waves.",
        "format": "Prologue & Plate PDF"
      },
      "es": {
        "title": "Cuarenta Años, Cuatro Olas, un Mismo Atajo",
        "thesis": "ISO 9000, ERP, tableros en la nube y agentes IA prometieron control mientras el piso mantenía su operación paralela.",
        "mechanism": "Prólogo comparativo que traza por qué la formalización coercitiva reproduce atajos en cuatro olas tecnológicas.",
        "format": "Prólogo PDF"
      },
      "files": {
        "en": {
          "href": "papers/forty-years-four-waves-en.pdf",
          "pages": 7,
          "kind": "pdf"
        },
        "es": {
          "href": "papers/cuarenta-anos-cuatro-olas-es.pdf",
          "pages": 7,
          "kind": "pdf"
        },
        "extra": {
          "href": "papers/four-waves-one-workaround-plate-en.pdf",
          "labelEn": "3p Plate PDF",
          "labelEs": "Lámina 3 pp."
        }
      }
    },
    {
      "id": "dashboard-grading-itself",
      "category": "field-notes",
      "audience": "CFO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "The Dashboard Is Grading Itself",
        "thesis": "A report built exclusively from the system it audits can stay 100% internally consistent while hiding stock drift.",
        "mechanism": "Uses independent physical blind counts to give finance an external witness outside ERP screens.",
        "format": "Field Note PDF"
      },
      "es": {
        "title": "El Tablero Se Califica Solo",
        "thesis": "Un reporte generado por el mismo sistema que evalúa puede estar 100% cuadrado y ocultar deriva física.",
        "mechanism": "Conteos ciegos independientes para entregar a finanzas un testigo externo al registro.",
        "format": "Nota de Campo PDF"
      },
      "files": {
        "en": {
          "href": "papers/the-dashboard-is-grading-itself-en.pdf",
          "pages": 8,
          "kind": "pdf"
        },
        "es": {
          "href": "papers/el-tablero-se-califica-solo-es.pdf",
          "pages": 8,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "override-with-reason",
      "category": "field-notes",
      "audience": "CFO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "Override, With a Reason",
        "thesis": "Manual forecast overrides mix real market intelligence with unexamined templates unless reasons precede save.",
        "mechanism": "Free-text justification written before saving, audited 90 days later by an independent reviewer.",
        "format": "Field Note PDF"
      },
      "es": {
        "title": "Anular con una Razón",
        "thesis": "Los ajustes manuales de pronóstico mezclan información real con intuición salvo que el motivo preceda al guardado.",
        "mechanism": "Razón escrita antes de guardar la orden y contraste posterior contra venta efectiva a 90 días.",
        "format": "Nota de Campo PDF"
      },
      "files": {
        "en": {
          "href": "papers/override-with-a-reason-en.pdf",
          "pages": 8,
          "kind": "pdf"
        },
        "es": {
          "href": "papers/anular-con-una-razon-es.pdf",
          "pages": 9,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "every-department-pulls",
      "category": "field-notes",
      "audience": "All",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "Every Department Pulls the Number",
        "thesis": "Nobody in S&OP is lying; each department brings the forecast bias its scorecard pays for.",
        "mechanism": "Maps commercial quota buffers, procurement MOQs, and warehouse overtime incentives onto shared cost-to-serve.",
        "format": "Chapter PDF"
      },
      "es": {
        "title": "Cada Área Tira del Número",
        "thesis": "Nadie miente en la reunión de demanda; cada área trae el número que su bono le paga por traer.",
        "mechanism": "Alinea cuotas comerciales, lotes de compra y horas extra sobre un costo total por pedido compartido.",
        "format": "Capítulo PDF"
      },
      "files": {
        "en": {
          "href": "papers/every-department-pulls-the-number-en.pdf",
          "pages": 8,
          "kind": "pdf"
        },
        "es": {
          "href": "papers/cada-area-tira-del-numero-es.pdf",
          "pages": 8,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "drawn-from-the-record",
      "category": "audits",
      "audience": "CTO / CFO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "Drawn from the Record",
        "thesis": "A model calibrated strictly on internal records reproduces every silent distortion baked into those records.",
        "mechanism": "Identifies censored demand, split-order noise, and phantom stock biases prior to statistical fitting.",
        "format": "Chapter PDF"
      },
      "es": {
        "title": "Dibujado Desde el Registro",
        "thesis": "Un modelo calibrado sobre registros internos reproduce con elegancia las mismas distorsiones del piso.",
        "mechanism": "Detecta demanda censurada, quiebres no registrados y sesgos de inventario fantasma antes de ajustar.",
        "format": "Capítulo PDF"
      },
      "files": {
        "en": {
          "href": "papers/drawn-from-the-record-en.pdf",
          "pages": 8,
          "kind": "pdf"
        },
        "es": {
          "href": "papers/dibujado-desde-el-registro-es.pdf",
          "pages": 8,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "refund-booked-zero",
      "category": "audits",
      "audience": "CFO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "The Refund Booked as Zero",
        "thesis": "A cancelled order appears as zero revenue in aggregate dashboards while burning freight, picking, and payment fees.",
        "mechanism": "Reconstructs hidden reverse-logistics and lost-repeat costs missing from gross top-line reports.",
        "format": "Chapter PDF"
      },
      "es": {
        "title": "El Reembolso que Se Anota en Cero",
        "thesis": "Un pedido cancelado figura en cero en ventas mientras quema picking, transporte y comisiones.",
        "mechanism": "Reconstruye los costos ocultos de logística inversa ausentes de los reportes comerciales agregados.",
        "format": "Capítulo PDF"
      },
      "files": {
        "en": {
          "href": "papers/the-refund-booked-as-zero-en.pdf",
          "pages": 8,
          "kind": "pdf"
        },
        "es": {
          "href": "papers/el-reembolso-que-se-anota-en-cero-es.pdf",
          "pages": 8,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "put-toll-bridge",
      "category": "field-notes",
      "audience": "COO",
      "date": "2026-11-17",
      "featured": false,
      "langs": [
        "en",
        "es"
      ],
      "en": {
        "title": "Put the Toll on the Bridge",
        "thesis": "Asking for validation friction on every routine scan teaches the night shift to bypass the gate.",
        "mechanism": "Four screen-design questions placing hard stops solely on high-consequence exceptions.",
        "format": "Field Note PDF"
      },
      "es": {
        "title": "Poné el Peaje en el Puente",
        "thesis": "Pedir confirmaciones extra en cada escaneo rutinario entrena al turno nocturno a saltar la compuerta.",
        "mechanism": "Cuatro preguntas de diseño para ubicar fricción solo donde el error cuesta caro.",
        "format": "Nota de Campo PDF"
      },
      "files": {
        "en": {
          "href": "papers/put-the-toll-on-the-bridge.pdf",
          "pages": 10,
          "kind": "pdf"
        },
        "es": {
          "href": "papers/pone-el-peaje-en-el-puente.pdf",
          "pages": 10,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "judgment-rare-error",
      "category": "guardrails",
      "audience": "CTO / CFO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en"
      ],
      "en": {
        "title": "Judgment Misses the Rare Error",
        "thesis": "Asking human reviewers to exercise critical judgment over 99%-clean queues degrades detection rate.",
        "mechanism": "Synthetic canary threat injection modeled on aviation baggage screening to verify active reviewer attention.",
        "format": "Article PDF"
      },
      "es": {
        "title": "El Criterio Humano Pierde el Error Raro",
        "thesis": "Pedir criterio crítico frente a colas con 99% de casos válidos degrada inevitablemente la tasa de detección.",
        "mechanism": "Inyección sintética de amenazas canario para medir vigilancia real en colas de aprobación.",
        "format": "Artículo PDF (EN)"
      },
      "files": {
        "en": {
          "href": "papers/judgment-misses-the-rare-error-en.pdf",
          "pages": 5,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "new-motor-old-shaft",
      "category": "field-notes",
      "audience": "CEO / COO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en"
      ],
      "en": {
        "title": "The New Motor on the Old Shaft",
        "thesis": "Swapping an AI model onto legacy silo workflows repeats factory electrification delays until plant layout changes.",
        "mechanism": "Three architectural questions identifying where legacy approvals block automation gains.",
        "format": "Article PDF"
      },
      "es": {
        "title": "El Motor Nuevo sobre el Eje Viejo",
        "thesis": "Montar modelos de IA sobre silos intactos repite el rezago de la electrificación fabril hasta rediseñar el flujo.",
        "mechanism": "Tres preguntas clave antes del próximo piloto para medir si la arquitectura cambió el cuello real.",
        "format": "Artículo PDF (EN)"
      },
      "files": {
        "en": {
          "href": "papers/the-new-motor-on-the-old-shaft-en.pdf",
          "pages": 5,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "filtro-abollado-es",
      "category": "field-notes",
      "audience": "COO / CFO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "es"
      ],
      "en": {
        "title": "Why the Dented Filter Ships (ES)",
        "thesis": "Nobody on the pick line was careless; the per-line throughput metric priced skipping quarantine at positive value.",
        "mechanism": "Connects isolated warehouse speed KPIs and thin procurement cartons to downstream reverse-logistics loss.",
        "format": "Field Note PDF (ES)"
      },
      "es": {
        "title": "Por Qué Sale el Filtro Abollado",
        "thesis": "Nadie en la línea fue descuidado: el sistema pagaba por velocidad de picking y penalizaba detenerse a segregar.",
        "mechanism": "Vincula metas aisladas de velocidad de picking por turno y cartón liviano con devoluciones y pérdida neta.",
        "format": "Nota de Campo PDF (ES)"
      },
      "files": {
        "es": {
          "href": "papers/por-que-sale-el-filtro-abollado-es.pdf",
          "pages": 5,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "smith-and-tailor",
      "category": "field-notes",
      "audience": "CEO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en"
      ],
      "en": {
        "title": "The Smith and the Tailor",
        "thesis": "Deployments cut before measuring floor execution guarantee rework; two kickoff rules prevent prefabricated templates.",
        "mechanism": "Baseline measurement prior to code cut plus mandatory second fitting at shift peak.",
        "format": "Field Note PDF"
      },
      "es": {
        "title": "El Herrero y el Sastre",
        "thesis": "Cortar un sistema antes de medir el piso garantiza retrabajo; dos reglas previas al arranque evitan plantillas rígidas.",
        "mechanism": "Medición de terreno previa al desarrollo y segunda prueba obligatoria en turno real.",
        "format": "Nota de Campo PDF (EN)"
      },
      "files": {
        "en": {
          "href": "papers/the-smith-and-the-tailor.pdf",
          "pages": 10,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "shortcut-not-lapse",
      "category": "field-notes",
      "audience": "COO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en"
      ],
      "en": {
        "title": "The Shortcut Is Not a Lapse",
        "thesis": "Operators ship dented stock when recording damage subtracts 10-15 minutes against personal hourly quotas.",
        "mechanism": "Three diagnostic questions locating where system friction charges workers for honesty.",
        "format": "Field Note PDF"
      },
      "es": {
        "title": "El Atajo No Es un Descuido",
        "thesis": "Los operarios despachan unidades dañadas cuando reportar una excepción les descuenta tiempo contra su cuota.",
        "mechanism": "Tres preguntas de terreno para detectar dónde la pantalla castiga al que registra la verdad.",
        "format": "Nota de Campo PDF (EN)"
      },
      "files": {
        "en": {
          "href": "papers/the-shortcut-is-not-a-lapse.pdf",
          "pages": 8,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "damage-no-name",
      "category": "field-notes",
      "audience": "CFO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en"
      ],
      "en": {
        "title": "The Damage Has No Name",
        "thesis": "Speed bonuses credit named drivers while unattributed rack damage and shrinkage sit anonymously in overhead.",
        "mechanism": "Traces three hidden damage accounts back to shift speed KPIs.",
        "format": "Field Note PDF"
      },
      "es": {
        "title": "El Daño No Tiene Nombre",
        "thesis": "Los bonos de velocidad llevan nombre propio mientras el daño a racks y merma caen anónimos al gasto general.",
        "mechanism": "Rastrea tres cuentas ocultas de deterioro hacia métricas de velocidad por turno.",
        "format": "Nota de Campo PDF (EN)"
      },
      "files": {
        "en": {
          "href": "papers/the-damage-has-no-name.pdf",
          "pages": 8,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "hundred-eyes-one-percent",
      "category": "field-notes",
      "audience": "CFO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en"
      ],
      "en": {
        "title": "A Hundred Eyes, One Percent",
        "thesis": "Human approval gets weaker as upstream system reliability reaches 99% because reviewers learn to click past prompts.",
        "mechanism": "Probes live control gates directly to verify detection beyond timestamped human signatures.",
        "format": "Field Note PDF"
      },
      "es": {
        "title": "Cien Ojos, Uno Por Ciento",
        "thesis": "La revisión humana se debilita cuando el sistema acierta el 99%, entrenando aprobaciones automáticas.",
        "mechanism": "Cómo auditar la eficacia real del filtro y no solo la presencia de una firma.",
        "format": "Nota de Campo PDF (EN)"
      },
      "files": {
        "en": {
          "href": "papers/a-hundred-eyes-one-percent.pdf",
          "pages": 9,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "tow-calls-idle",
      "category": "field-notes",
      "audience": "COO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en"
      ],
      "en": {
        "title": "The Tow the System Calls Idle",
        "thesis": "Minutes spent unsticking cold-chain tires or clearing exceptions without system codes get charged to the worker as idle.",
        "mechanism": "Five-step contestation workflow letting floor teams flag unmodeled delays before AI trains on false idle logs.",
        "format": "Field Note PDF"
      },
      "es": {
        "title": "El Remolque que el Sistema Llama Ocio",
        "thesis": "Minutos resolviendo fallas sin código en el sistema terminan cargados como tiempo ocioso del operario.",
        "mechanism": "Cinco pasos para permitir al piso impugnar registros antes de entrenar modelos sobre tiempos falsos.",
        "format": "Nota de Campo PDF (EN)"
      },
      "files": {
        "en": {
          "href": "papers/the-tow-the-system-calls-idle.pdf",
          "pages": 8,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "use-it-or-lose-it",
      "category": "field-notes",
      "audience": "CEO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en"
      ],
      "en": {
        "title": "Use It or Lose It",
        "thesis": "Fixed-expiry annual budgets systematically fund wasteful end-of-year purchasing surges that bloat warehouse slow stock.",
        "mechanism": "Identifies who bears downstream carrying cost and proposes multi-period budget smoothing.",
        "format": "Field Note PDF"
      },
      "es": {
        "title": "Úsalo o Piérdelo",
        "thesis": "Los presupuestos anuales que vencen a fecha fija financian compras apuradas en diciembre que luego saturan bodega.",
        "mechanism": "Muestra quién paga el sobrestock posterior y qué regla presupuestaria cambiar.",
        "format": "Nota de Campo PDF (EN)"
      },
      "files": {
        "en": {
          "href": "papers/use-it-or-lose-it.pdf",
          "pages": 8,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "exceptions-outrun-desk",
      "category": "field-notes",
      "audience": "COO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en"
      ],
      "en": {
        "title": "When Exceptions Outrun the Desk",
        "thesis": "When exception arrivals outpace supervisor resolution bandwidth, the floor leaves the written procedure.",
        "mechanism": "Four weekly queue-depth ratios warning when clerical bottlenecks force informal bypasses.",
        "format": "Field Note PDF"
      },
      "es": {
        "title": "Cuando las Excepciones Superan al Escritorio",
        "thesis": "Si el flujo de excepciones excede la capacidad de resolución del supervisor, el piso abandona el procedimiento.",
        "mechanism": "Cuatro razones semanales de cola para detectar el punto de quiebre antes de perder trazabilidad.",
        "format": "Nota de Campo PDF (EN)"
      },
      "files": {
        "en": {
          "href": "papers/when-exceptions-outrun-the-desk.pdf",
          "pages": 8,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "who-allowed-right",
      "category": "field-notes",
      "audience": "CEO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en"
      ],
      "en": {
        "title": "Who Is Allowed to Be Right?",
        "thesis": "Measuring the delay between the first floor warning of a broken routing rule and organizational authority to halt it.",
        "mechanism": "Quantifies escalation latency via invoice-to-stop days alongside operational uptime.",
        "format": "Field Note PDF"
      },
      "es": {
        "title": "Quién Tiene Permiso para Tener Razón",
        "thesis": "Mide los días transcurridos entre la primera alerta en piso por una regla rota y la autorización para detenerla.",
        "mechanism": "Cuantifica la latencia de veto desde el muelle hasta finanzas.",
        "format": "Nota de Campo PDF (EN)"
      },
      "files": {
        "en": {
          "href": "papers/who-is-allowed-to-be-right.pdf",
          "pages": 8,
          "kind": "pdf"
        }
      }
    },
    {
      "id": "who-form-for",
      "category": "field-notes",
      "audience": "COO",
      "date": "2026-11",
      "featured": false,
      "langs": [
        "en"
      ],
      "en": {
        "title": "Who the Form Is For",
        "thesis": "Quality checklists built for external compliance officers train shifts to tick boxes and miss physical defects.",
        "mechanism": "Four design questions distinguishing enabling shift forms from defensive paperwork.",
        "format": "Field Note PDF"
      },
      "es": {
        "title": "Para Quién Es el Formulario",
        "thesis": "Los registros diseñados para el revisor externo entrenan al turno para llenar casillas y pasar por alto fallas.",
        "mechanism": "Cuatro preguntas para distinguir formularios habilitantes de burocracia defensiva.",
        "format": "Nota de Campo PDF (EN)"
      },
      "files": {
        "en": {
          "href": "papers/who-the-form-is-for.pdf",
          "pages": 9,
          "kind": "pdf"
        }
      }
    }
  ]
};
