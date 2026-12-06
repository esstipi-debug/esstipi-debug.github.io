/* Bilingual controller, deterministic decision math, and curated library toggle */
(function () {
  "use strict";

  var DATA = window.PORTFOLIO_DATA;
  if (!DATA) return;

  var state = {
    lang: "en",
    cpStage: "cp-1",
    playId: "a",
    leadDays: DATA.decisionModel.defaultLeadDays,
    projFilter: "all",
    libCat: "all",
    libLang: "all",
    libQuery: "",
    libExpanded: false
  };

  var maxScrollHeight = 0;
  var scrollTicking = false;

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined && text !== null) node.textContent = text;
    return node;
  }

  function formatUsd(val, missingText) {
    if (val === null || val === undefined) return missingText;
    return "USD " + Number(val).toLocaleString("en-US");
  }

  function computeDecisionPlays(leadDays) {
    var m = DATA.decisionModel;
    var marginPerDay = m.dailyCogsUsd * (m.grossMarginRatio / (1 - m.grossMarginRatio));
    var rows = m.plays.map(function (play) {
      var cap = play.orderUsd;
      var coverDays = Math.round((m.onHandUsd + cap) / m.dailyCogsUsd);
      var riskUsd = null;
      var scoreUsd = null;
      if (leadDays !== null) {
        var daysShort = Math.max(0, leadDays - coverDays);
        riskUsd = Math.round(daysShort * marginPerDay);
        scoreUsd = Math.round(m.carryingRate * cap + m.riskWeight * riskUsd);
      }
      return {
        id: play.id,
        capUsd: cap,
        coverDays: coverDays,
        riskUsd: riskUsd,
        scoreUsd: scoreUsd,
        rank: null,
        en: play.en,
        es: play.es
      };
    });

    if (leadDays !== null) {
      var ordered = rows.slice().sort(function (a, b) {
        return a.scoreUsd !== b.scoreUsd ? a.scoreUsd - b.scoreUsd : a.capUsd - b.capUsd;
      });
      ordered.forEach(function (item, idx) {
        item.rank = idx + 1;
      });
    }
    return rows;
  }

  function resolveInitialLang() {
    try {
      var params = new URLSearchParams(window.location.search);
      var q = (params.get("lang") || "").toLowerCase();
      if (q === "en" || q === "es") return q;
      var saved = window.localStorage.getItem("portfolio_lang");
      if (saved === "en" || saved === "es") return saved;
    } catch (_) {
      /* ignore storage errors */
    }
    return "en";
  }

  function refreshScrollCache() {
    maxScrollHeight = Math.max(0, document.documentElement.scrollHeight - window.innerHeight);
  }

  function setLang(lang, pushUrl) {
    state.lang = lang === "es" ? "es" : "en";
    document.documentElement.lang = state.lang;

    var t = DATA.ui[state.lang];
    document.title = t.pageTitle;
    var metaDesc = document.querySelector('meta[name="description"]');
    if (metaDesc) metaDesc.setAttribute("content", t.pageDescription);

    document.querySelectorAll(".lang-btn").forEach(function (btn) {
      btn.setAttribute("aria-pressed", String(btn.getAttribute("data-lang") === state.lang));
    });

    if (pushUrl) {
      try {
        window.localStorage.setItem("portfolio_lang", state.lang);
        var url = new URL(window.location.href);
        url.searchParams.set("lang", state.lang);
        window.history.replaceState(null, "", url.toString());
      } catch (_) {
        /* ignore history/storage errors */
      }
    }

    renderStaticText();
    renderBookActions();
    renderControlPlane();
    renderDecisionCard();
    renderProjects();
    renderLibrary();
    renderTimeline();
    renderClaims();
    refreshScrollCache();
  }

  function renderStaticText() {
    var t = DATA.ui[state.lang];
    document.querySelectorAll("[data-i18n]").forEach(function (node) {
      var key = node.getAttribute("data-i18n");
      if (Object.prototype.hasOwnProperty.call(t, key)) {
        node.textContent = t[key];
      }
    });
    document.querySelectorAll("[data-i18n-placeholder]").forEach(function (node) {
      var key = node.getAttribute("data-i18n-placeholder");
      if (Object.prototype.hasOwnProperty.call(t, key)) {
        node.setAttribute("placeholder", t[key]);
      }
    });
    document.querySelectorAll("[data-i18n-aria]").forEach(function (node) {
      var key = node.getAttribute("data-i18n-aria");
      if (Object.prototype.hasOwnProperty.call(t, key)) {
        node.setAttribute("aria-label", t[key]);
      }
    });
    document.querySelectorAll("[data-href-en][data-href-es]").forEach(function (node) {
      node.href = state.lang === "es" ? node.getAttribute("data-href-es") : node.getAttribute("data-href-en");
    });
  }

  function renderBookActions() {
    var btnEn = document.getElementById("book-btn-en");
    var btnEs = document.getElementById("book-btn-es");
    if (!btnEn || !btnEs) return;
    if (state.lang === "es") {
      btnEs.className = "btn btn-primary";
      btnEn.className = "btn btn-ghost";
    } else {
      btnEn.className = "btn btn-primary";
      btnEs.className = "btn btn-ghost";
    }
  }

  function renderControlPlane() {
    var stage = DATA.controlPlane.find(function (s) { return s.id === state.cpStage; }) || DATA.controlPlane[0];
    var copy = stage[state.lang];
    document.querySelectorAll("[data-cp]").forEach(function (node) {
      node.setAttribute("aria-pressed", String(node.getAttribute("data-cp") === stage.id));
    });
    document.getElementById("cp-inv").textContent = copy.inv;
    document.getElementById("cp-blk").textContent = copy.blk;
    document.getElementById("cp-impl").textContent = copy.impl;

    var proofLink = document.getElementById("cp-proof-link");
    if (proofLink) {
      proofLink.textContent = copy.linkLabel;
      proofLink.href = state.lang === "es" ? stage.linkHrefEs : stage.linkHrefEn;
    }
  }

  function renderDecisionCard() {
    var t = DATA.ui[state.lang];
    var grid = document.getElementById("card-plays-grid");
    var scenarioEl = document.getElementById("card-scenario");
    var gapWarn = document.getElementById("card-gap-warning");
    var signoffEl = document.getElementById("card-signoff-text");

    var noLead = state.leadDays === null;
    var leadDisplay = noLead ? t.cardLeadMissing : String(state.leadDays) + t.cardLeadUnit;
    scenarioEl.textContent = t.cardScenarioPrefix + " " + leadDisplay + " " + t.cardScenarioSuffix;
    gapWarn.hidden = !noLead;

    document.querySelectorAll("[data-lead-days]").forEach(function (btn) {
      var raw = btn.getAttribute("data-lead-days");
      var parsed = raw === "null" ? null : parseInt(raw, 10);
      btn.setAttribute("aria-pressed", String(parsed === state.leadDays));
    });

    var focusedPlayId = null;
    if (
      document.activeElement &&
      document.activeElement.closest &&
      document.activeElement.closest("#card-plays-grid") === grid
    ) {
      focusedPlayId = document.activeElement.getAttribute("data-play-id");
    }

    var computed = computeDecisionPlays(state.leadDays);
    grid.innerHTML = "";
    computed.forEach(function (row) {
      var p = row[state.lang];
      var btn = el("button", "play-card");
      btn.type = "button";
      btn.setAttribute("data-play-id", row.id);
      btn.setAttribute("aria-pressed", String(row.id === state.playId));
      btn.addEventListener("click", function () {
        state.playId = row.id;
        renderDecisionCard();
      });

      btn.appendChild(el("span", "play-name", p.name));
      btn.appendChild(el("span", "play-what", p.what));

      var r1 = el("span", "play-row");
      r1.appendChild(el("span", "play-k", t.cardKCap));
      r1.appendChild(el("span", "play-v", formatUsd(row.capUsd, t.cardNotMeasured)));
      btn.appendChild(r1);

      var r2 = el("span", "play-row");
      r2.appendChild(el("span", "play-k", t.cardKCover));
      r2.appendChild(el("span", "play-v", String(row.coverDays) + t.cardDaysSuffix));
      btn.appendChild(r2);

      var r3 = el("span", "play-row");
      r3.appendChild(el("span", "play-k", t.cardKRisk));
      r3.appendChild(el("span", "play-v", formatUsd(row.riskUsd, t.cardNotMeasured)));
      btn.appendChild(r3);

      var r4 = el("span", "play-row");
      r4.appendChild(el("span", "play-k", t.cardKScore));
      r4.appendChild(el("span", "play-v", formatUsd(row.scoreUsd, t.cardNotMeasured)));
      btn.appendChild(r4);

      var rankText;
      if (noLead) {
        rankText = row.capUsd > 0 ? t.cardRankTied : t.cardRankUnranked;
      } else {
        rankText = t.cardRankPrefix + String(row.rank);
      }
      btn.appendChild(el("span", "play-rank", rankText));
      grid.appendChild(btn);
    });

    if (focusedPlayId) {
      var restored = grid.querySelector('[data-play-id="' + focusedPlayId + '"]');
      if (restored) {
        restored.focus({ preventScroll: true });
      }
    }

    var activeRow = computed.find(function (r) { return r.id === state.playId; }) || computed[0];
    var activeCopy = activeRow[state.lang];
    var template = noLead ? activeCopy.signoffUnmeasured : activeCopy.signoffMeasured;
    var renderedSignoff = template
      .replace("{cap}", Number(activeRow.capUsd).toLocaleString("en-US"))
      .replace("{risk}", activeRow.riskUsd === null ? t.cardNotMeasured : Number(activeRow.riskUsd).toLocaleString("en-US"));
    signoffEl.textContent = renderedSignoff;
  }

  function renderProjects() {
    var t = DATA.ui[state.lang];
    var grid = document.getElementById("projects-grid");
    grid.innerHTML = "";

    document.querySelectorAll("[data-proj-filter]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", String(btn.getAttribute("data-proj-filter") === state.projFilter));
    });

    var list = DATA.projects.filter(function (proj) {
      return state.projFilter === "all" || proj.category === state.projFilter;
    });

    list.forEach(function (proj) {
      var p = proj[state.lang];
      var card = el("article", "project-card");

      var top = el("div", "project-top");
      top.appendChild(el("h3", null, p.title));
      top.appendChild(el("span", "status-badge status-" + proj.statusKind, p.badge));
      card.appendChild(top);

      card.appendChild(el("p", "project-summary", p.summary));

      var chips = el("div", "project-metrics");
      p.metrics.forEach(function (m) {
        chips.appendChild(el("span", "metric-chip", m));
      });
      card.appendChild(chips);

      var details = el("details", "project-details");
      details.appendChild(el("summary", null, t.projSummaryToggle));

      var body = el("div", "project-detail-body");
      [
        [t.projLblArch, p.architecture],
        [t.projLblSolves, p.solves],
        [t.projLblLimits, p.limits]
      ].forEach(function (pair) {
        var row = el("div", "project-detail-row");
        row.appendChild(el("strong", null, pair[0]));
        row.appendChild(el("span", null, pair[1]));
        body.appendChild(row);
      });
      details.appendChild(body);
      card.appendChild(details);

      var links = el("div", "project-links");
      proj.links.forEach(function (lk) {
        var a = el("a", "btn btn-ghost btn-sm", state.lang === "es" ? lk.labelEs : lk.labelEn);
        a.href = state.lang === "es" ? (lk.hrefEs || lk.href) : (lk.hrefEn || lk.href);
        if (lk.external !== false) {
          a.target = "_blank";
          a.rel = "noopener noreferrer";
        }
        links.appendChild(a);
      });
      card.appendChild(links);

      grid.appendChild(card);
    });
  }

  function categoryLabel(cat) {
    var t = DATA.ui[state.lang];
    if (cat === "guardrails") return t.libCatGuardrails;
    if (cat === "field-notes") return t.libCatNotes;
    if (cat === "audits") return t.libCatAudits;
    return t.libCatMonograph;
  }

  function renderLibrary() {
    var t = DATA.ui[state.lang];
    var grid = document.getElementById("library-grid");
    var countEl = document.getElementById("lib-count");
    var toggleBtn = document.getElementById("lib-toggle-all");
    grid.innerHTML = "";

    document.querySelectorAll("[data-lib-cat]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", String(btn.getAttribute("data-lib-cat") === state.libCat));
    });
    document.querySelectorAll("[data-lib-lang]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", String(btn.getAttribute("data-lib-lang") === state.libLang));
    });

    var q = state.libQuery.trim().toLowerCase();
    var hasActiveFilter = state.libCat !== "all" || state.libLang !== "all" || q.length > 0;
    grid.classList.toggle("is-expanded", state.libExpanded || hasActiveFilter);

    var filtered = DATA.library.filter(function (doc) {
      if (state.libCat !== "all" && doc.category !== state.libCat) return false;
      if (state.libLang !== "all" && doc.langs.indexOf(state.libLang) === -1) return false;
      if (q) {
        var hay = [
          doc.en.title, doc.en.thesis, doc.en.mechanism,
          doc.es.title, doc.es.thesis, doc.es.mechanism,
          doc.audience, doc.category
        ].join(" ").toLowerCase();
        if (hay.indexOf(q) === -1) return false;
      }
      if (!hasActiveFilter && !state.libExpanded && !doc.featured) return false;
      return true;
    });

    if (state.lang === "es") {
      filtered = filtered.slice().sort(function (a, b) {
        var aHasEs = a.langs.indexOf("es") !== -1 ? 1 : 0;
        var bHasEs = b.langs.indexOf("es") !== -1 ? 1 : 0;
        return bHasEs - aHasEs;
      });
    }

    if (!hasActiveFilter && !state.libExpanded) {
      countEl.textContent = filtered.length + " " + t.libCountCuratedSuffix + " " + DATA.library.length + " " + t.libDocsWord;
    } else {
      countEl.textContent = filtered.length + " " + t.libCountFilteredSuffix;
    }

    if (toggleBtn) {
      toggleBtn.hidden = hasActiveFilter;
      toggleBtn.setAttribute("aria-expanded", String(state.libExpanded));
      toggleBtn.textContent = state.libExpanded ? t.libToggleCollapse : t.libToggleExpand;
    }

    if (!filtered.length) {
      grid.appendChild(el("p", "section-sub", t.libEmpty));
      return;
    }

    filtered.forEach(function (doc) {
      var d = doc[state.lang];
      var hasEs = doc.langs.indexOf("es") !== -1;
      var priority = state.lang === "es" && hasEs;
      var card = el("article", priority ? "doc-card doc-card-priority" : "doc-card");

      var meta = el("div", "doc-meta-row");
      meta.appendChild(el("span", "doc-cat", categoryLabel(doc.category) + " | " + doc.audience + " | " + doc.date));

      var badges = el("div", "doc-lang-badges");
      doc.langs.forEach(function (lg) {
        var isActiveLang = lg === state.lang;
        badges.appendChild(el("span", isActiveLang ? "lang-chip lang-chip-active" : "lang-chip", lg.toUpperCase()));
      });
      meta.appendChild(badges);
      card.appendChild(meta);

      card.appendChild(el("h3", null, d.title));
      card.appendChild(el("p", "doc-thesis", d.thesis));
      card.appendChild(el("p", "doc-mech", d.mechanism));

      var actions = el("div", "doc-actions");

      function addFileBtn(fileObj, langCode) {
        if (!fileObj) return;
        var label = fileObj.kind === "html"
          ? t.libReadHtml + " (" + langCode.toUpperCase() + ")"
          : langCode.toUpperCase() + " " + t.libDownloadPdf + " (" + fileObj.pages + " " + t.libPagesSuffix + ")";
        var a = el("a", "btn btn-ghost btn-sm", label);
        a.href = fileObj.href;
        a.target = "_blank";
        a.rel = "noopener noreferrer";
        actions.appendChild(a);
      }

      if (state.lang === "es" && doc.files.es) {
        addFileBtn(doc.files.es, "es");
        addFileBtn(doc.files.en, "en");
      } else {
        addFileBtn(doc.files.en, "en");
        addFileBtn(doc.files.es, "es");
      }

      if (doc.files.extra) {
        var ex = el("a", "btn btn-ghost btn-sm", state.lang === "es" ? doc.files.extra.labelEs : doc.files.extra.labelEn);
        ex.href = doc.files.extra.href;
        ex.target = "_blank";
        ex.rel = "noopener noreferrer";
        actions.appendChild(ex);
      }

      card.appendChild(actions);
      grid.appendChild(card);
    });
  }

  function renderTimeline() {
    var list = document.getElementById("timeline-list");
    list.innerHTML = "";
    DATA.timeline.forEach(function (item) {
      var row = el("article", "timeline-row");
      var left = el("div");
      left.appendChild(el("div", "timeline-period", state.lang === "es" ? item.periodEs : item.periodEn));
      left.appendChild(el("div", "timeline-place", state.lang === "es" ? item.placeEs : item.placeEn));
      row.appendChild(left);

      var right = el("div", "timeline-body");
      right.appendChild(el("h3", null, state.lang === "es" ? item.titleEs : item.titleEn));
      right.appendChild(el("p", null, state.lang === "es" ? item.descEs : item.descEn));
      row.appendChild(right);

      list.appendChild(row);
    });
  }

  function renderClaims() {
    var yesList = document.getElementById("claims-yes-list");
    var noList = document.getElementById("claims-no-list");
    yesList.innerHTML = "";
    noList.innerHTML = "";

    DATA.claimsYes.forEach(function (c) {
      yesList.appendChild(el("li", null, c[state.lang]));
    });
    DATA.claimsNo.forEach(function (c) {
      noList.appendChild(el("li", null, c[state.lang]));
    });
  }

  function bindEvents() {
    document.querySelectorAll(".lang-btn").forEach(function (btn) {
      btn.addEventListener("click", function () {
        setLang(btn.getAttribute("data-lang"), true);
      });
    });

    var mobileNav = document.getElementById("mobile-nav");
    if (mobileNav) {
      mobileNav.querySelectorAll("a").forEach(function (link) {
        link.addEventListener("click", function () {
          mobileNav.open = false;
        });
      });
      document.addEventListener("keydown", function (ev) {
        if (ev.key === "Escape" && mobileNav.open) mobileNav.open = false;
      });
    }

    document.querySelectorAll("[data-cp]").forEach(function (node) {
      function select() {
        state.cpStage = node.getAttribute("data-cp");
        renderControlPlane();
      }
      node.addEventListener("click", select);
      node.addEventListener("keydown", function (ev) {
        if (ev.key === "Enter" || ev.key === " ") {
          ev.preventDefault();
          select();
        }
      });
    });

    document.querySelectorAll("[data-lead-days]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var raw = btn.getAttribute("data-lead-days");
        state.leadDays = raw === "null" ? null : parseInt(raw, 10);
        renderDecisionCard();
        refreshScrollCache();
      });
    });

    document.querySelectorAll("[data-proj-filter]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.projFilter = btn.getAttribute("data-proj-filter");
        renderProjects();
        refreshScrollCache();
      });
    });

    document.querySelectorAll("[data-lib-cat]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.libCat = btn.getAttribute("data-lib-cat");
        renderLibrary();
        refreshScrollCache();
      });
    });

    document.querySelectorAll("[data-lib-lang]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.libLang = btn.getAttribute("data-lib-lang");
        renderLibrary();
        refreshScrollCache();
      });
    });

    document.getElementById("lib-search").addEventListener("input", function (ev) {
      state.libQuery = ev.target.value || "";
      renderLibrary();
      refreshScrollCache();
    });

    var toggleAllBtn = document.getElementById("lib-toggle-all");
    if (toggleAllBtn) {
      toggleAllBtn.addEventListener("click", function () {
        state.libExpanded = !state.libExpanded;
        renderLibrary();
        refreshScrollCache();
      });
    }

    document.getElementById("copy-email-btn").addEventListener("click", function () {
      var feedback = document.getElementById("copy-feedback");
      var t = DATA.ui[state.lang];
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText("marcos.stipicic@gmail.com").then(function () {
          feedback.textContent = t.copiedFeedback;
        }).catch(function () {
          feedback.textContent = t.copyManualFeedback;
        });
      } else {
        feedback.textContent = t.copyManualFeedback;
      }
    });

    var tapeFill = document.getElementById("tape-fill");
    function paintTape() {
      scrollTicking = false;
      var pct = maxScrollHeight > 0 ? Math.min(1, Math.max(0, window.scrollY / maxScrollHeight)) : 0;
      tapeFill.style.transform = "scaleX(" + pct.toFixed(4) + ")";
    }
    window.addEventListener("scroll", function () {
      if (!scrollTicking) {
        scrollTicking = true;
        window.requestAnimationFrame(paintTape);
      }
    }, { passive: true });
    window.addEventListener("resize", function () {
      refreshScrollCache();
      paintTape();
    }, { passive: true });
    refreshScrollCache();
    paintTape();
  }

  window.__PORTFOLIO_COMPUTE_PLAYS__ = computeDecisionPlays;

  document.addEventListener("DOMContentLoaded", function () {
    bindEvents();
    setLang(resolveInitialLang(), false);
  });
})();
