"use strict";

const INDIC_LANGUAGES = new Set([
  "as", "bn", "bo", "brx", "doi", "gu", "hi", "kn", "kok", "ks",
  "mai", "ml", "mni", "mr", "ne", "or", "pa", "sa", "sat", "sd",
  "ta", "te", "ur"
]);

const BUILDER_KIND_LABELS = {
  company: "Company",
  independent: "Independent",
  lab: "Research Lab",
  community: "Community",
  public: "Public Institution"
};

const state = {
  data: null,
  buildersById: new Map(),
  categoryLabels: new Map(),
  softwareById: new Map(),
  collection: "all",
  builderFilter: "",
  listView: false,
  lastFocusedElement: null
};

const el = {
  themeToggle: document.getElementById("theme-toggle"),
  themeLabel: document.getElementById("theme-label"),
  heroBanner: document.getElementById("hero-banner"),
  statActive: document.getElementById("stat-active"),
  statHistorical: document.getElementById("stat-historical"),
  statBuilders: document.getElementById("stat-builders"),
  statCategories: document.getElementById("stat-categories"),
  statReviewed: document.getElementById("stat-reviewed"),
  collectionPills: document.getElementById("collection-pills"),
  filterCategory: document.getElementById("filter-category"),
  filterAccess: document.getElementById("filter-access"),
  filterKind: document.getElementById("filter-kind"),
  filterPlatform: document.getElementById("filter-platform"),
  filterLanguage: document.getElementById("filter-language"),
  filterStatus: document.getElementById("filter-status"),
  searchInput: document.getElementById("search-input"),
  sortSelect: document.getElementById("sort-select"),
  viewToggle: document.getElementById("view-toggle"),
  resetFilters: document.getElementById("reset-filters"),
  activeFilterNote: document.getElementById("active-filter-note"),
  resultsCount: document.getElementById("results-count"),
  resultsContainer: document.getElementById("results-container"),
  buildersContainer: document.getElementById("builders-container"),
  builderKindFilter: document.getElementById("builder-kind-filter"),
  drawerBackdrop: document.getElementById("drawer-backdrop"),
  drawerTitle: document.getElementById("drawer-title"),
  drawerSubtitle: document.getElementById("drawer-subtitle"),
  drawerBody: document.getElementById("drawer-body"),
  drawerClose: document.getElementById("drawer-close"),
  compTabs: document.getElementById("comp-tabs"),
  compBody: document.getElementById("comp-body")
};

const compState = {
  data: null,
  activeMatchupId: "communication",
  sortBy: "total"
};

function initTheme() {
  const saved = localStorage.getItem("isi-theme");
  const prefersDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  const theme = saved || (prefersDark ? "dark" : "light");
  applyTheme(theme);
  el.themeToggle.addEventListener("click", () => {
    const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
    localStorage.setItem("isi-theme", next);
    applyTheme(next);
  });
}

function applyTheme(theme) {
  if (theme === "dark") {
    document.documentElement.setAttribute("data-theme", "dark");
    el.themeLabel.textContent = "Light";
    el.themeToggle.setAttribute("aria-pressed", "true");
  } else {
    document.documentElement.removeAttribute("data-theme");
    el.themeLabel.textContent = "Dark";
    el.themeToggle.setAttribute("aria-pressed", "false");
  }
}

function createNode(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined && text !== null) node.textContent = String(text);
  return node;
}

async function fetchIndexJson() {
  const candidates = ["dist/index.json", "../dist/index.json"];
  for (const url of candidates) {
    try {
      const resp = await fetch(url);
      if (resp.ok) {
        if (url.startsWith("../")) {
          el.heroBanner.src = "../assets/isi-banner.png";
          document.getElementById("link-index-json").href = "../dist/index.json";
          document.getElementById("link-software-csv").href = "../dist/software.csv";
          document.getElementById("link-builders-csv").href = "../dist/builders.csv";
          document.getElementById("link-sources-csv").href = "../dist/sources.csv";
        }
        return await resp.json();
      }
    } catch (_) {
      // Try next path
    }
  }
  throw new Error("Could not load dist/index.json.");
}

function populateSelectOptions(data) {
  for (const cat of data.taxonomy.categories) {
    state.categoryLabels.set(cat.slug, cat.label);
    const opt = createNode("option", "", cat.label);
    opt.value = cat.slug;
    el.filterCategory.appendChild(opt);
  }

  const kinds = Array.from(new Set(data.software.map((s) => s.kind))).sort();
  for (const k of kinds) {
    const opt = createNode("option", "", k);
    opt.value = k;
    el.filterKind.appendChild(opt);
  }

  const platforms = Object.keys(data.taxonomy.platforms || {}).sort();
  for (const p of platforms) {
    const opt = createNode("option", "", p);
    opt.value = p;
    el.filterPlatform.appendChild(opt);
  }

  const langs = Array.from(new Set(data.software.flatMap((s) => s.languages || []))).sort();
  for (const lang of langs) {
    const opt = createNode("option", "", lang);
    opt.value = lang;
    el.filterLanguage.appendChild(opt);
  }
}

function matchesCollection(item, collection) {
  if (collection === "all") return item.status !== "discontinued";
  if (collection === "archive") return item.status === "discontinued";
  if (item.status === "discontinued") return false;
  if (collection === "open-source") return item.access.code === "open-source";
  if (collection === "open-weights") return item.access.weights === "open";
  if (collection === "indian-languages") {
    return (item.languages || []).some((l) => INDIC_LANGUAGES.has(l.split("-")[0].toLowerCase()));
  }
  if (collection === "self-hostable") return (item.tags || []).includes("self-hostable");
  if (collection === "public-interest") {
    const pubCats = new Set(["public-services", "education", "health", "agriculture"]);
    return pubCats.has(item.category) || item.builder_ids.some((bid) => state.buildersById.get(bid)?.kind === "public");
  }
  if (collection === "independent") {
    return item.builder_ids.some((bid) => state.buildersById.get(bid)?.kind === "independent");
  }
  return true;
}

function getFilteredSoftware() {
  const q = el.searchInput.value.trim().toLowerCase();
  const cat = el.filterCategory.value;
  const access = el.filterAccess.value;
  const kind = el.filterKind.value;
  const platform = el.filterPlatform.value;
  const language = el.filterLanguage.value;
  const statusVal = el.filterStatus.value;
  const sortVal = el.sortSelect.value;

  const filtered = state.data.software.filter((item) => {
    if (!matchesCollection(item, state.collection)) return false;
    if (state.builderFilter && !item.builder_ids.includes(state.builderFilter)) return false;
    if (cat && item.category !== cat) return false;
    if (access && item.access.code !== access) return false;
    if (kind && item.kind !== kind) return false;
    if (platform && !(item.platforms || []).includes(platform)) return false;
    if (language && !(item.languages || []).includes(language)) return false;

    if (state.collection === "all") {
      if (statusVal === "active" && item.status === "discontinued") return false;
      if (statusVal !== "active" && statusVal !== "all" && item.status !== statusVal) return false;
    }

    if (q) {
      const builderNames = item.builder_ids.map((id) => state.buildersById.get(id)?.name || "").join(" ");
      const haystack = [
        item.name,
        ...(item.aliases || []),
        ...(item.previous_names || []),
        item.summary,
        ...(item.tags || []),
        builderNames
      ].join(" ").toLowerCase();
      if (!haystack.includes(q)) return false;
    }
    return true;
  });

  filtered.sort((a, b) => {
    if (sortVal === "za") return b.name.localeCompare(a.name) || b.id.localeCompare(a.id);
    if (sortVal === "reviewed") return (b.reviewed_on || "").localeCompare(a.reviewed_on || "") || a.name.localeCompare(b.name);
    if (sortVal === "year") return (b.release_year || 0) - (a.release_year || 0) || a.name.localeCompare(b.name);
    return a.name.localeCompare(b.name) || a.id.localeCompare(b.id);
  });

  return filtered;
}

function renderSoftware() {
  const items = getFilteredSoftware();
  el.resultsCount.textContent = `Showing ${items.length} of ${state.data.software.length} software entries`;
  el.resultsContainer.className = state.listView ? "cards-grid list-view" : "cards-grid";
  el.resultsContainer.replaceChildren();

  if (state.builderFilter) {
    const bName = state.buildersById.get(state.builderFilter)?.name || state.builderFilter;
    el.activeFilterNote.textContent = `Builder: ${bName} (click Reset to clear)`;
    el.activeFilterNote.hidden = false;
  } else {
    el.activeFilterNote.hidden = true;
  }

  if (!items.length) {
    const empty = createNode("div", "empty-state");
    empty.appendChild(createNode("p", "", "No software entries match the current filters."));
    const resetBtn = createNode("button", "btn", "Reset all filters");
    resetBtn.type = "button";
    resetBtn.addEventListener("click", resetAllFilters);
    empty.appendChild(resetBtn);
    el.resultsContainer.appendChild(empty);
    return;
  }

  const frag = document.createDocumentFragment();
  for (const item of items) {
    const card = createNode("article", "sw-card");
    card.tabIndex = 0;
    card.setAttribute("role", "button");
    card.setAttribute("aria-label", `Inspect details for ${item.name}`);
    card.addEventListener("click", () => openDrawer(item.id));
    card.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        openDrawer(item.id);
      }
    });

    const top = createNode("div", "sw-card-top");
    const titleBox = createNode("div");
    titleBox.appendChild(createNode("h3", "sw-title", item.name));
    const buildersText = item.builder_ids.map((id) => state.buildersById.get(id)?.name || id).join(", ");
    titleBox.appendChild(createNode("div", "sw-builder", buildersText));
    top.appendChild(titleBox);
    top.appendChild(createNode("span", "badge", state.categoryLabels.get(item.category) || item.category));

    const summary = createNode("p", "sw-summary", item.summary);

    const meta = createNode("div", "sw-meta-row");
    meta.appendChild(createNode("span", "badge", item.kind));
    if (item.access.code === "open-source") {
      meta.appendChild(createNode("span", "badge badge-foss", item.access.license || "open-source"));
    } else if (item.access.code !== "unknown") {
      meta.appendChild(createNode("span", "badge", item.access.code));
    }
    if (item.access.weights === "open") {
      meta.appendChild(createNode("span", "badge badge-saffron", "open-weights"));
    }
    if (item.status === "discontinued") {
      meta.appendChild(createNode("span", "badge badge-archive", "archived"));
    } else if (item.status === "beta") {
      meta.appendChild(createNode("span", "badge badge-saffron", "beta / upcoming"));
    }

    card.appendChild(top);
    card.appendChild(summary);
    card.appendChild(meta);
    frag.appendChild(card);
  }
  el.resultsContainer.appendChild(frag);
}

function renderBuilders() {
  const kindFilter = el.builderKindFilter.value;
  const softwareCounts = new Map();
  for (const s of state.data.software) {
    for (const bid of s.builder_ids) {
      softwareCounts.set(bid, (softwareCounts.get(bid) || 0) + 1);
    }
  }

  const builders = state.data.builders.filter((b) => !kindFilter || b.kind === kindFilter);
  el.buildersContainer.replaceChildren();
  const frag = document.createDocumentFragment();

  for (const b of builders) {
    const card = createNode("article", "builder-card");
    const head = createNode("div", "sw-card-top");
    head.appendChild(createNode("h3", "", b.name));
    head.appendChild(createNode("span", "badge", BUILDER_KIND_LABELS[b.kind] || b.kind));
    card.appendChild(head);
    card.appendChild(createNode("p", "", b.summary));

    const footer = createNode("div", "sw-meta-row");
    const count = softwareCounts.get(b.id) || 0;
    const filterBtn = createNode("button", "btn", `${count} software`);
    filterBtn.type = "button";
    filterBtn.addEventListener("click", () => {
      state.builderFilter = b.id;
      syncUrl();
      renderSoftware();
      document.getElementById("directory").scrollIntoView({ behavior: "smooth" });
    });
    const siteLink = createNode("a", "btn", "Website");
    siteLink.href = b.homepage;
    siteLink.target = "_blank";
    siteLink.rel = "noopener noreferrer";
    footer.appendChild(filterBtn);
    footer.appendChild(siteLink);
    card.appendChild(footer);
    frag.appendChild(card);
  }
  el.buildersContainer.appendChild(frag);
}

function openDrawer(softwareId) {
  const item = state.softwareById.get(softwareId);
  if (!item) return;
  state.lastFocusedElement = document.activeElement;

  el.drawerTitle.textContent = item.name;
  const buildersText = item.builder_ids.map((id) => state.buildersById.get(id)?.name || id).join(", ");
  el.drawerSubtitle.textContent = `${buildersText} · ${state.categoryLabels.get(item.category) || item.category}`;

  el.drawerBody.replaceChildren();

  el.drawerBody.appendChild(createNode("p", "", item.summary));

  const actions = createNode("div", "sw-meta-row");
  const homeBtn = createNode("a", "btn btn-primary", "Visit Official Page");
  homeBtn.href = item.homepage;
  homeBtn.target = "_blank";
  homeBtn.rel = "noopener noreferrer";
  actions.appendChild(homeBtn);

  if (item.repository) {
    const repoBtn = createNode("a", "btn", "Repository");
    repoBtn.href = item.repository;
    repoBtn.target = "_blank";
    repoBtn.rel = "noopener noreferrer";
    actions.appendChild(repoBtn);
  }

  const corrBtn = createNode("a", "btn", "Report Correction");
  corrBtn.href = `https://github.com/harvatechs/indic-software-index/issues/new?template=correct.yml`;
  corrBtn.target = "_blank";
  corrBtn.rel = "noopener noreferrer";
  actions.appendChild(corrBtn);
  el.drawerBody.appendChild(actions);

  const dl = createNode("dl", "detail-dl");
  const rows = [
    ["Record ID", item.id],
    ["Kind", item.kind],
    ["Status", item.status_note ? `${item.status} — ${item.status_note}` : item.status],
    ["Origin Basis", item.origin.basis],
    ["Origin Location", item.origin.location || "Not specified"],
    ["Origin Note", item.origin.note],
    ["Code Access", `${item.access.code}${item.access.license ? ` (${item.access.license})` : ""}`],
    ["Model Weights", item.access.weights],
    ["Platforms", (item.platforms || []).join(", ") || "Unspecified"],
    ["Languages", (item.languages || []).join(", ") || "Unspecified"],
    ["Last Reviewed", item.reviewed_on]
  ];
  if (item.aliases?.length) rows.splice(1, 0, ["Aliases", item.aliases.join(", ")]);
  if (item.previous_names?.length) rows.splice(1, 0, ["Previous Names", item.previous_names.join(", ")]);
  if (item.current_owner) rows.push(["Current Owner", item.current_owner]);

  for (const [k, v] of rows) {
    dl.appendChild(createNode("dt", "", k));
    dl.appendChild(createNode("dd", "", v));
  }
  el.drawerBody.appendChild(dl);

  const srcHeading = createNode("h3", "", "Verified Sources");
  el.drawerBody.appendChild(srcHeading);
  const srcList = createNode("ul", "source-list");
  for (const s of item.sources) {
    const li = createNode("li", "source-item");
    const link = createNode("a", "", `${s.publisher} (${s.type})`);
    link.href = s.url;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    li.appendChild(link);
    li.appendChild(createNode("div", "sw-builder", `Checked ${s.checked_on} · Claims: ${s.claims.join(", ")}`));
    li.appendChild(createNode("p", "", s.note));
    srcList.appendChild(li);
  }
  el.drawerBody.appendChild(srcList);

  el.drawerBackdrop.hidden = false;
  el.drawerClose.focus();
  syncUrl(item.id);
}

function closeDrawer() {
  el.drawerBackdrop.hidden = true;
  syncUrl("");
  if (state.lastFocusedElement && typeof state.lastFocusedElement.focus === "function") {
    state.lastFocusedElement.focus();
  }
}

function resetAllFilters() {
  state.collection = "all";
  state.builderFilter = "";
  el.searchInput.value = "";
  el.filterCategory.value = "";
  el.filterAccess.value = "";
  el.filterKind.value = "";
  el.filterPlatform.value = "";
  el.filterLanguage.value = "";
  el.filterStatus.value = "active";
  el.sortSelect.value = "az";
  for (const btn of el.collectionPills.querySelectorAll(".pill")) {
    btn.setAttribute("aria-pressed", btn.dataset.collection === "all" ? "true" : "false");
  }
  syncUrl();
  renderSoftware();
}

function syncUrl(openItemId) {
  const params = new URLSearchParams();
  if (el.searchInput.value.trim()) params.set("q", el.searchInput.value.trim());
  if (el.filterCategory.value) params.set("category", el.filterCategory.value);
  if (el.filterAccess.value) params.set("access", el.filterAccess.value);
  if (el.filterKind.value) params.set("kind", el.filterKind.value);
  if (state.collection !== "all") params.set("collection", state.collection);
  if (state.builderFilter) params.set("builder", state.builderFilter);
  if (openItemId) params.set("item", openItemId);
  const qs = params.toString();
  const newUrl = qs ? `${window.location.pathname}?${qs}` : window.location.pathname;
  window.history.replaceState(null, "", newUrl);
}

function applyUrlParams() {
  const params = new URLSearchParams(window.location.search);
  if (params.get("q")) el.searchInput.value = params.get("q");
  if (params.get("category")) el.filterCategory.value = params.get("category");
  if (params.get("access")) el.filterAccess.value = params.get("access");
  if (params.get("kind")) el.filterKind.value = params.get("kind");
  if (params.get("builder")) state.builderFilter = params.get("builder");
  const coll = params.get("collection");
  if (coll) {
    state.collection = coll;
    for (const btn of el.collectionPills.querySelectorAll(".pill")) {
      btn.setAttribute("aria-pressed", btn.dataset.collection === coll ? "true" : "false");
    }
  }
  return params.get("item");
}

function bindEvents() {
  const onFilterChange = () => {
    syncUrl();
    renderSoftware();
  };

  el.searchInput.addEventListener("input", onFilterChange);
  el.filterCategory.addEventListener("change", onFilterChange);
  el.filterAccess.addEventListener("change", onFilterChange);
  el.filterKind.addEventListener("change", onFilterChange);
  el.filterPlatform.addEventListener("change", onFilterChange);
  el.filterLanguage.addEventListener("change", onFilterChange);
  el.filterStatus.addEventListener("change", onFilterChange);
  el.sortSelect.addEventListener("change", renderSoftware);
  el.builderKindFilter.addEventListener("change", renderBuilders);
  el.resetFilters.addEventListener("click", resetAllFilters);

  el.viewToggle.addEventListener("click", () => {
    state.listView = !state.listView;
    el.viewToggle.setAttribute("aria-pressed", String(state.listView));
    el.viewToggle.textContent = state.listView ? "Grid View" : "List View";
    renderSoftware();
  });

  el.collectionPills.addEventListener("click", (e) => {
    const btn = e.target.closest(".pill");
    if (!btn) return;
    state.collection = btn.dataset.collection;
    for (const p of el.collectionPills.querySelectorAll(".pill")) {
      p.setAttribute("aria-pressed", p === btn ? "true" : "false");
    }
    syncUrl();
    renderSoftware();
  });

  el.drawerClose.addEventListener("click", closeDrawer);
  el.drawerBackdrop.addEventListener("click", (e) => {
    if (e.target === el.drawerBackdrop) closeDrawer();
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !el.drawerBackdrop.hidden) closeDrawer();
  });
}

async function loadCompetitionIndex() {
  try {
    const resp = await fetch("competition-index.json");
    if (!resp.ok) throw new Error("Failed to load competition-index.json");
    compState.data = await resp.json();
    renderCompetitionIndex();
  } catch (err) {
    el.compBody.replaceChildren(createNode("p", "results-meta", err.message));
  }
}

function calcTotalScore(entry, dimensions) {
  const sum = dimensions.reduce((acc, d) => acc + (entry.scores[d.key] || 0), 0);
  return Math.round((sum / (dimensions.length * 10)) * 100);
}

function renderCompetitionIndex() {
  if (!compState.data) return;
  const matchups = compState.data.matchups || [];
  const active = matchups.find((m) => m.id === compState.activeMatchupId) || matchups[0];
  if (!active) return;

  el.compTabs.replaceChildren();
  for (const m of matchups) {
    const btn = createNode("button", "pill", m.label);
    btn.type = "button";
    btn.setAttribute("role", "tab");
    btn.setAttribute("aria-selected", m.id === active.id ? "true" : "false");
    btn.setAttribute("aria-pressed", m.id === active.id ? "true" : "false");
    btn.addEventListener("click", () => {
      compState.activeMatchupId = m.id;
      compState.sortBy = "total";
      renderCompetitionIndex();
    });
    el.compTabs.appendChild(btn);
  }

  el.compBody.replaceChildren();

  // Summary + Opportunity bar
  const summaryBar = createNode("div", "comp-summary-bar");
  const summaryText = createNode("div");
  summaryText.appendChild(createNode("strong", "", active.summary));
  summaryText.appendChild(createNode("p", "comp-subtitle", active.opportunity));
  summaryBar.appendChild(summaryText);

  const gapLink = createNode("a", "btn btn-primary", "Contribute via Gap Issue");
  gapLink.href = active.gap_issue;
  gapLink.target = "_blank";
  gapLink.rel = "noopener noreferrer";
  summaryBar.appendChild(gapLink);
  el.compBody.appendChild(summaryBar);

  // Leaderboard & Matrix Table
  const tableWrap = createNode("div", "comp-table-wrap");
  const table = createNode("table", "comp-table");

  const thead = createNode("thead");
  const headRow = createNode("tr");
  headRow.appendChild(createNode("th", "", "Rank"));
  headRow.appendChild(createNode("th", "", "Product"));

  const totalTh = createNode("th");
  const totalBtn = createNode("button", "comp-sort-btn", "Index Score (/100)");
  totalBtn.type = "button";
  totalBtn.addEventListener("click", () => {
    compState.sortBy = "total";
    renderCompetitionIndex();
  });
  totalTh.appendChild(totalBtn);
  headRow.appendChild(totalTh);

  for (const dim of active.dimensions) {
    const th = createNode("th");
    const sBtn = createNode("button", "comp-sort-btn", dim.label);
    sBtn.type = "button";
    sBtn.addEventListener("click", () => {
      compState.sortBy = dim.key;
      renderCompetitionIndex();
    });
    th.appendChild(sBtn);
    headRow.appendChild(th);
  }
  thead.appendChild(headRow);
  table.appendChild(thead);

  const sortedEntries = [...active.entries].sort((a, b) => {
    if (compState.sortBy === "total") {
      return calcTotalScore(b, active.dimensions) - calcTotalScore(a, active.dimensions);
    }
    return (b.scores[compState.sortBy] || 0) - (a.scores[compState.sortBy] || 0);
  });

  const tbody = createNode("tbody");
  sortedEntries.forEach((entry, idx) => {
    const tr = createNode("tr");
    tr.appendChild(createNode("td", "score-num", `#${idx + 1}`));

    const nameTd = createNode("td");
    if (entry.software_id && state.softwareById.has(entry.software_id)) {
      const linkBtn = createNode("button", "comp-sort-btn", entry.name);
      linkBtn.type = "button";
      linkBtn.style.fontWeight = "700";
      linkBtn.style.textDecoration = "underline";
      linkBtn.addEventListener("click", () => openDrawer(entry.software_id));
      nameTd.appendChild(linkBtn);
    } else {
      const strong = createNode("strong", "", entry.name);
      nameTd.appendChild(strong);
    }
    const originRow = createNode("div", "sw-meta-row");
    originRow.style.marginTop = "4px";
    originRow.appendChild(createNode("span", entry.indigenous ? "badge badge-foss" : "badge", entry.origin));
    nameTd.appendChild(originRow);
    tr.appendChild(nameTd);

    const totalScore = calcTotalScore(entry, active.dimensions);
    tr.appendChild(createNode("td", "comp-total", `${totalScore}/100`));

    for (const dim of active.dimensions) {
      const val = entry.scores[dim.key] || 0;
      const td = createNode("td");
      const cell = createNode("div", "score-cell");
      cell.appendChild(createNode("span", "score-num", `${val}/10`));
      const track = createNode("div", "score-bar-track");
      const fill = createNode("div", entry.indigenous ? "score-bar-fill indigenous" : "score-bar-fill");
      fill.style.width = `${val * 10}%`;
      track.appendChild(fill);
      cell.appendChild(track);
      td.appendChild(cell);
      tr.appendChild(td);
    }
    tbody.appendChild(tr);
  });
  table.appendChild(tbody);
  tableWrap.appendChild(table);
  el.compBody.appendChild(tableWrap);

  // Constructive Strengths & Growth Areas
  const notesGrid = createNode("div", "comp-cards");
  for (const entry of sortedEntries) {
    const card = createNode("article", "comp-note-card");
    card.appendChild(createNode("h4", "", `${entry.name} — ${entry.origin}`));
    card.appendChild(createNode("p", "", `Strength: ${entry.strength}`));
    card.appendChild(createNode("p", "", `Scale opportunity: ${entry.growth_area}`));
    notesGrid.appendChild(card);
  }
  el.compBody.appendChild(notesGrid);
  el.compBody.appendChild(createNode("p", "results-meta", compState.data.note));
}

async function init() {
  initTheme();
  bindEvents();
  loadCompetitionIndex();

  try {
    const data = await fetchIndexJson();
    state.data = data;
    for (const b of data.builders) state.buildersById.set(b.id, b);
    for (const s of data.software) state.softwareById.set(s.id, s);

    el.statActive.textContent = String(data.counts.active_software);
    el.statHistorical.textContent = String(data.counts.historical_software);
    el.statBuilders.textContent = String(data.counts.builders);
    el.statCategories.textContent = String(data.taxonomy.categories.length);
    el.statReviewed.textContent = data.latest_reviewed_on;

    populateSelectOptions(data);
    const initialItem = applyUrlParams();
    renderSoftware();
    renderBuilders();
    if (initialItem) openDrawer(initialItem);
  } catch (err) {
    el.resultsCount.textContent = "Failed to load directory data.";
    const box = createNode("div", "empty-state");
    box.appendChild(createNode("p", "", err.message));
    el.resultsContainer.replaceChildren(box);
  }
}

init();
