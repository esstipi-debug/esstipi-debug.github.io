/* Bilingual controller for deployment thesis, 14-axis polygonal radar, handoff, and blog tracks */
(function () {
  "use strict";

  var DATA = window.THESIS_DATA;
  if (!DATA) return;

  var state = {
    lang: "en",
    mode: "tailor_vs_ds",
    lens: "all",
    view: "radar",
    axisIdx: 8,
    track: "all"
  };

  var maxScrollHeight = 0;
  var scrollTicking = false;

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined && text !== null) node.textContent = text;
    return node;
  }

  function sv(tag, attrs) {
    var node = document.createElementNS("http://www.w3.org/2000/svg", tag);
    if (attrs) {
      Object.keys(attrs).forEach(function (k) {
        node.setAttribute(k, String(attrs[k]));
      });
    }
    return node;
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

  function isBlindSpot(ax) {
    return Math.max(ax.fde, ax.ds) <= 2 && ax.tailor === 3;
  }

  function isTradeoff(ax) {
    return ax.ds === 3 && Math.max(ax.fde, ax.tailor) < 3;
  }

  function isAxisVisible(ax) {
    if (state.lens === "build") return ax.hemi === "build";
    if (state.lens === "tailor") return ax.hemi === "tailor";
    if (state.lens === "blind") return isBlindSpot(ax);
    return true;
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
        /* ignore storage/history errors */
      }
    }

    renderStaticText();
    renderAxiomsAndCases();
    renderControls();
    renderRadarSvg();
    renderInspector();
    renderMatrix();
    renderHandoff();
    renderBookActions();
    renderBlogTracks();
    refreshScrollCache();
  }

  function renderStaticText() {
    var t = DATA.ui[state.lang];
    document.querySelectorAll("[data-ti18n]").forEach(function (node) {
      var key = node.getAttribute("data-ti18n");
      if (Object.prototype.hasOwnProperty.call(t, key)) {
        node.textContent = t[key];
      }
    });
    document.querySelectorAll("[data-ti18n-aria]").forEach(function (node) {
      var key = node.getAttribute("data-ti18n-aria");
      if (Object.prototype.hasOwnProperty.call(t, key)) {
        node.setAttribute("aria-label", t[key]);
      }
    });
  }

  function renderAxiomsAndCases() {
    var axGrid = document.getElementById("axioms-grid");
    axGrid.innerHTML = "";
    DATA.axioms.forEach(function (ax) {
      var copy = ax[state.lang];
      var card = el("article", "pillar-card");
      card.appendChild(el("span", "pillar-num", ax.num));
      card.appendChild(el("h3", null, copy.title));
      card.appendChild(el("p", null, copy.claim));
      card.appendChild(el("p", "pillar-mech", copy.external));
      card.appendChild(el("p", "pillar-mech", copy.proof));
      axGrid.appendChild(card);
    });

    var tbody = document.getElementById("cases-tbody");
    tbody.innerHTML = "";
    DATA.cases.forEach(function (c) {
      var copy = c[state.lang];
      var tr = document.createElement("tr");
      var tdName = document.createElement("td");
      tdName.appendChild(el("strong", null, copy.name));
      tr.appendChild(tdName);
      tr.appendChild(el("td", "num", c.year));
      tr.appendChild(el("td", null, copy.mechanism));
      tr.appendChild(el("td", null, copy.boundary));
      tbody.appendChild(tr);
    });
  }

  function renderControls() {
    document.querySelectorAll("[data-radar-mode]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", String(btn.getAttribute("data-radar-mode") === state.mode));
    });
    document.querySelectorAll("[data-radar-lens]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", String(btn.getAttribute("data-radar-lens") === state.lens));
    });
    document.querySelectorAll("[data-radar-view]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", String(btn.getAttribute("data-radar-view") === state.view));
    });

    var stageGrid = document.getElementById("radar-stage-grid");
    var matrixWrap = document.getElementById("radar-matrix-wrap");
    if (state.view === "matrix") {
      stageGrid.classList.add("is-hidden");
      matrixWrap.classList.add("is-open");
    } else {
      stageGrid.classList.remove("is-hidden");
      matrixWrap.classList.remove("is-open");
    }
  }

  function getSeries() {
    var isEs = state.lang === "es";
    var axes = DATA.radarAxes;
    if (state.mode === "duo_vs_duo") {
      return [
        {
          label: isEs ? "Dupla Estándar (DS Conv + FDE)" : "Standard Duo (Conv DS + FDE)",
          values: axes.map(function (a) { return Math.max(a.fde, a.ds); }),
          polyClass: "radar-poly radar-poly-ds",
          dotClass: "radar-dot-ds",
          legLineClass: "radar-leg-ds",
          legTextClass: "radar-leg-lbl-ds"
        },
        {
          label: isEs ? "Dupla Propuesta (Tailor + FDE)" : "Proposed Duo (Tailor + FDE)",
          values: axes.map(function (a) { return Math.max(a.fde, a.tailor); }),
          polyClass: "radar-poly radar-poly-tailor",
          dotClass: "radar-dot-tailor",
          legLineClass: "radar-leg-tailor",
          legTextClass: "radar-leg-lbl-tailor"
        }
      ];
    }
    if (state.mode === "all_three") {
      return [
        {
          label: isEs ? "FDE (Construcción y Cloud)" : "FDE (Build & Cloud)",
          values: axes.map(function (a) { return a.fde; }),
          polyClass: "radar-poly radar-poly-fde",
          dotClass: "radar-dot-fde",
          legLineClass: "radar-leg-fde",
          legTextClass: "radar-leg-lbl-fde"
        },
        {
          label: isEs ? "DS Convencional de Industria" : "Conventional Industry DS",
          values: axes.map(function (a) { return a.ds; }),
          polyClass: "radar-poly radar-poly-ds",
          dotClass: "radar-dot-ds",
          legLineClass: "radar-leg-ds",
          legTextClass: "radar-leg-lbl-ds"
        },
        {
          label: isEs ? "Propuesta Industrial Tailor" : "Industrial Tailor Proposal",
          values: axes.map(function (a) { return a.tailor; }),
          polyClass: "radar-poly radar-poly-tailor",
          dotClass: "radar-dot-tailor",
          legLineClass: "radar-leg-tailor",
          legTextClass: "radar-leg-lbl-tailor"
        }
      ];
    }
    return [
      {
        label: isEs ? "DS Convencional de Industria" : "Conventional Industry DS",
        values: axes.map(function (a) { return a.ds; }),
        polyClass: "radar-poly radar-poly-ds",
        dotClass: "radar-dot-ds",
        legLineClass: "radar-leg-ds",
        legTextClass: "radar-leg-lbl-ds"
      },
      {
        label: isEs ? "Propuesta Industrial Tailor" : "Industrial Tailor Proposal",
        values: axes.map(function (a) { return a.tailor; }),
        polyClass: "radar-poly radar-poly-tailor",
        dotClass: "radar-dot-tailor",
        legLineClass: "radar-leg-tailor",
        legTextClass: "radar-leg-lbl-tailor"
      }
    ];
  }

  function renderRadarSvg() {
    var svg = document.getElementById("radar-svg");
    if (!svg) return;
    svg.innerHTML = "";
    var axes = DATA.radarAxes;
    var n = axes.length;
    var cx = 460;
    var cy = 295;
    var maxR = 162;
    var lblR = 194;
    var prefix = state.lang === "es" ? "A" : "R";

    function pt(i, lvl) {
      var ang = (-Math.PI / 2) + (i * 2 * Math.PI) / n;
      var r = (lvl / 3) * maxR;
      return [cx + r * Math.cos(ang), cy + r * Math.sin(ang)];
    }

    svg.appendChild(sv("path", {
      d: "M " + cx + " " + (cy - maxR) + " A " + maxR + " " + maxR + " 0 0 1 " + cx + " " + (cy + maxR) + " Z",
      class: "radar-hemi-build"
    }));
    svg.appendChild(sv("path", {
      d: "M " + cx + " " + (cy - maxR) + " A " + maxR + " " + maxR + " 0 0 0 " + cx + " " + (cy + maxR) + " Z",
      class: "radar-hemi-tailor"
    }));

    [1, 2, 3].forEach(function (lvl) {
      var ringPts = axes.map(function (_, i) {
        var p = pt(i, lvl);
        return p[0].toFixed(1) + "," + p[1].toFixed(1);
      }).join(" ");
      svg.appendChild(sv("polygon", {
        points: ringPts,
        class: lvl === 3 ? "radar-ring radar-ring-outer" : "radar-ring"
      }));
      var rt = sv("text", {
        x: cx + 5,
        y: (cy - (lvl / 3) * maxR + 12).toFixed(1),
        class: "radar-ring-lbl"
      });
      rt.textContent = prefix + String(lvl);
      svg.appendChild(rt);
    });

    axes.forEach(function (ax, i) {
      var p2 = pt(i, 3);
      var visible = isAxisVisible(ax);
      svg.appendChild(sv("line", {
        x1: cx,
        y1: cy,
        x2: p2[0].toFixed(1),
        y2: p2[1].toFixed(1),
        class: i === state.axisIdx ? "radar-spoke radar-spoke-active" : "radar-spoke",
        opacity: visible ? "1" : "0.24"
      }));
    });

    var series = getSeries();
    series.forEach(function (s) {
      var polyPts = axes.map(function (_, i) {
        var p = pt(i, s.values[i]);
        return p[0].toFixed(1) + "," + p[1].toFixed(1);
      }).join(" ");
      svg.appendChild(sv("polygon", {
        points: polyPts,
        class: s.polyClass
      }));
      axes.forEach(function (ax, i) {
        var p = pt(i, s.values[i]);
        svg.appendChild(sv("circle", {
          cx: p[0].toFixed(1),
          cy: p[1].toFixed(1),
          r: i === state.axisIdx ? "5.2" : "3.6",
          class: s.dotClass,
          opacity: isAxisVisible(ax) ? "1" : "0.24"
        }));
      });
    });

    axes.forEach(function (ax, i) {
      var ang = (-Math.PI / 2) + (i * 2 * Math.PI) / n;
      var cosA = Math.cos(ang);
      var sinA = Math.sin(ang);
      var lx = cx + lblR * cosA;
      var ly = cy + lblR * sinA;
      if (i === 0) ly -= 14;
      else if (i === 7) ly += 16;
      var anchor = Math.abs(cosA) < 0.16 ? "middle" : (cosA > 0 ? "start" : "end");
      var visible = isAxisVisible(ax);
      var blind = isBlindSpot(ax);
      var active = i === state.axisIdx;
      var pEdge = pt(i, 3);

      var g = sv("g", {
        class: "radar-vertex",
        "data-axis-idx": i,
        tabindex: "0",
        role: "button",
        opacity: visible ? "1" : "0.28"
      });
      g.appendChild(sv("circle", {
        cx: pEdge[0].toFixed(1),
        cy: pEdge[1].toFixed(1),
        r: "22",
        class: "radar-hit"
      }));
      var lbl = sv("text", {
        x: lx.toFixed(1),
        y: ly.toFixed(1),
        "text-anchor": anchor,
        class: active ? "radar-lbl-active" : (blind ? "radar-lbl-blind" : "radar-lbl")
      });
      lbl.textContent = ax[state.lang].short;
      var sub = sv("text", {
        x: lx.toFixed(1),
        y: (ly + 13).toFixed(1),
        "text-anchor": anchor,
        class: "radar-sub"
      });
      sub.textContent = "FDE " + ax.fde + " | DS " + ax.ds + " | T " + ax.tailor;
      g.appendChild(lbl);
      g.appendChild(sub);

      function pick() {
        state.axisIdx = i;
        renderRadarSvg();
        renderInspector();
      }
      g.addEventListener("click", pick);
      g.addEventListener("keydown", function (ev) {
        if (ev.key === "Enter" || ev.key === " ") {
          ev.preventDefault();
          pick();
        }
      });
      svg.appendChild(g);
    });

    var leg = sv("g", { class: "radar-legend" });
    series.forEach(function (s, idx) {
      var y = 24 + idx * 20;
      leg.appendChild(sv("line", { x1: 18, y1: y, x2: 40, y2: y, class: s.legLineClass }));
      var tNode = sv("text", { x: 46, y: y + 4, class: s.legTextClass });
      tNode.textContent = s.label;
      leg.appendChild(tNode);
    });
    svg.appendChild(leg);
  }

  function renderInspector() {
    var t = DATA.ui[state.lang];
    var ax = DATA.radarAxes[state.axisIdx] || DATA.radarAxes[0];
    var copy = ax[state.lang];
    var blind = isBlindSpot(ax);
    var trade = isTradeoff(ax);

    var badge = document.getElementById("radar-insp-badge");
    badge.textContent = blind ? t.inspBadgeBlind : (trade ? t.inspBadgeTradeoff : t.inspBadgePaired);
    badge.className = "radar-insp-badge " + (blind ? "is-blind" : (trade ? "is-tradeoff" : "is-paired"));

    document.getElementById("radar-insp-scores").textContent = "FDE " + ax.fde + " | DS " + ax.ds + " | Tailor " + ax.tailor;
    document.getElementById("radar-insp-title").textContent = copy.title;
    document.getElementById("radar-insp-risk").textContent = copy.risk;
    document.getElementById("radar-insp-ds").textContent = copy.ds;
    document.getElementById("radar-insp-tailor").textContent = copy.tailor;
    document.getElementById("radar-insp-limit").textContent = copy.limit;

    var pillsWrap = document.getElementById("radar-axis-pills");
    pillsWrap.innerHTML = "";
    DATA.radarAxes.forEach(function (item, idx) {
      var cls = "radar-axis-pill" + (isBlindSpot(item) ? " is-blind" : "");
      var btn = el("button", cls);
      btn.type = "button";
      btn.setAttribute("data-axis-pill", String(idx));
      btn.setAttribute("aria-pressed", String(idx === state.axisIdx));
      btn.appendChild(el("span", null, item[state.lang].short));
      btn.addEventListener("click", function () {
        state.axisIdx = idx;
        renderRadarSvg();
        renderInspector();
      });
      pillsWrap.appendChild(btn);
    });
  }

  function renderMatrix() {
    var tbody = document.getElementById("radar-matrix-tbody");
    tbody.innerHTML = "";
    DATA.radarAxes.forEach(function (ax, idx) {
      if (!isAxisVisible(ax)) return;
      var duo1 = Math.max(ax.fde, ax.ds);
      var duo2 = Math.max(ax.fde, ax.tailor);
      var blind = isBlindSpot(ax);
      var tr = document.createElement("tr");
      tr.setAttribute("data-matrix-idx", String(idx));

      var tdAxis = document.createElement("td");
      var jump = el("button", "matrix-jump");
      jump.type = "button";
      jump.setAttribute("data-matrix-jump", String(idx));
      jump.appendChild(el("span", null, ax[state.lang].short));
      jump.addEventListener("click", function () {
        state.axisIdx = idx;
        state.view = "radar";
        renderControls();
        renderRadarSvg();
        renderInspector();
        refreshScrollCache();
      });
      tdAxis.appendChild(jump);
      tr.appendChild(tdAxis);

      tr.appendChild(el("td", "num", String(ax.fde)));
      tr.appendChild(el("td", "num", String(ax.ds)));

      var tdDuo1 = document.createElement("td");
      tdDuo1.className = "num";
      tdDuo1.appendChild(el("span", "matrix-score " + (blind ? "matrix-score-warn" : "matrix-score-ok"), String(duo1)));
      tr.appendChild(tdDuo1);

      tr.appendChild(el("td", "num matrix-tailor", String(ax.tailor)));

      var tdDuo2 = document.createElement("td");
      tdDuo2.className = "num";
      tdDuo2.appendChild(el("span", "matrix-score " + (duo2 === 3 ? "matrix-score-ok" : ""), String(duo2)));
      tr.appendChild(tdDuo2);

      tr.appendChild(el("td", null, ax[state.lang].tailor));
      tbody.appendChild(tr);
    });
  }

  function renderHandoff() {
    var isEs = state.lang === "es";
    var grid = document.getElementById("handoff-grid");
    grid.innerHTML = "";
    DATA.handoff.forEach(function (h) {
      var card = el("article", "handoff-card");
      card.appendChild(el("span", "handoff-step", isEs ? h.stepEs : h.stepEn));
      card.appendChild(el("p", "handoff-owner", isEs ? h.ownerEs : h.ownerEn));
      card.appendChild(el("h3", null, isEs ? h.titleEs : h.titleEn));
      card.appendChild(el("p", "handoff-body", isEs ? h.bodyEs : h.bodyEn));
      card.appendChild(el("p", "handoff-out", isEs ? h.outEs : h.outEn));
      grid.appendChild(card);
    });
  }

  function renderBookActions() {
    var btnEn = document.getElementById("thesis-book-en");
    var btnEs = document.getElementById("thesis-book-es");
    if (!btnEn || !btnEs) return;
    if (state.lang === "es") {
      btnEs.className = "btn btn-primary";
      btnEn.className = "btn btn-ghost";
    } else {
      btnEn.className = "btn btn-primary";
      btnEs.className = "btn btn-ghost";
    }
  }

  function renderBlogTracks() {
    var t = DATA.ui[state.lang];
    document.querySelectorAll("[data-track-filter]").forEach(function (btn) {
      var tid = btn.getAttribute("data-track-filter");
      btn.setAttribute("aria-pressed", String(tid === state.track));
      if (tid !== "all") {
        var found = DATA.blogTracks.find(function (tr) { return tr.id === tid; });
        if (found) {
          var sp = btn.querySelector("span") || btn;
          sp.textContent = found[state.lang].label;
        }
      }
    });

    var byId = {};
    DATA.library.forEach(function (doc) { byId[doc.id] = doc; });

    var container = document.getElementById("blog-tracks-container");
    container.innerHTML = "";
    DATA.blogTracks.forEach(function (tr) {
      if (state.track !== "all" && state.track !== tr.id) return;
      var trCopy = tr[state.lang];
      var trackEl = el("div", "blog-track");
      trackEl.setAttribute("data-track-id", tr.id);

      var head = el("div", "blog-track-head");
      head.appendChild(el("h3", null, trCopy.title));
      head.appendChild(el("p", null, trCopy.desc));
      trackEl.appendChild(head);

      var grid = el("div", "blog-track-grid");
      tr.docIds.forEach(function (did) {
        var doc = byId[did];
        if (!doc) return;
        var dCopy = doc[state.lang];
        var card = el("article", "doc-card");

        var metaRow = el("div", "doc-meta-row");
        metaRow.appendChild(el("span", "doc-cat", doc.date + " | " + doc.audience));
        var badges = el("div", "doc-lang-badges");
        doc.langs.forEach(function (lg) {
          var chip = el("span", lg === state.lang ? "lang-chip lang-chip-active" : "lang-chip", lg.toUpperCase());
          badges.appendChild(chip);
        });
        metaRow.appendChild(badges);
        card.appendChild(metaRow);

        card.appendChild(el("h4", null, dCopy.title));
        card.appendChild(el("p", "doc-thesis", dCopy.thesis));
        card.appendChild(el("p", "doc-mech", dCopy.mechanism));

        var actions = el("div", "doc-actions");
        ["en", "es"].forEach(function (lg) {
          var fobj = doc.files[lg];
          if (!fobj) return;
          var lbl = fobj.kind === "html"
            ? t.libReadHtml + " (" + lg.toUpperCase() + ")"
            : lg.toUpperCase() + " " + t.libDownloadPdf + " (" + fobj.pages + " " + t.libPagesSuffix + ")";
          var a = el("a", "btn btn-ghost btn-sm", lbl);
          a.href = fobj.href;
          a.target = "_blank";
          a.rel = "noopener noreferrer";
          actions.appendChild(a);
        });
        card.appendChild(actions);
        grid.appendChild(card);
      });

      trackEl.appendChild(grid);
      container.appendChild(trackEl);
    });
  }

  function bindEvents() {
    document.getElementById("lang-en").addEventListener("click", function () { setLang("en", true); });
    document.getElementById("lang-es").addEventListener("click", function () { setLang("es", true); });

    var mobileNav = document.getElementById("mobile-nav");
    if (mobileNav) {
      mobileNav.querySelectorAll("a").forEach(function (link) {
        link.addEventListener("click", function () { mobileNav.open = false; });
      });
      document.addEventListener("keydown", function (ev) {
        if (ev.key === "Escape" && mobileNav.open) mobileNav.open = false;
      });
    }

    document.querySelectorAll("[data-radar-mode]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.mode = btn.getAttribute("data-radar-mode");
        renderControls();
        renderRadarSvg();
      });
    });

    document.querySelectorAll("[data-radar-lens]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.lens = btn.getAttribute("data-radar-lens");
        if (!isAxisVisible(DATA.radarAxes[state.axisIdx])) {
          var firstVis = DATA.radarAxes.findIndex(isAxisVisible);
          if (firstVis >= 0) state.axisIdx = firstVis;
        }
        renderControls();
        renderRadarSvg();
        renderInspector();
        renderMatrix();
        refreshScrollCache();
      });
    });

    document.querySelectorAll("[data-radar-view]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.view = btn.getAttribute("data-radar-view");
        renderControls();
        refreshScrollCache();
      });
    });

    document.querySelectorAll("[data-track-filter]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.track = btn.getAttribute("data-track-filter");
        renderBlogTracks();
        refreshScrollCache();
      });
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

  document.addEventListener("DOMContentLoaded", function () {
    bindEvents();
    setLang(resolveInitialLang(), false);
  });
})();
