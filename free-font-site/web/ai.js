function siteBase() {
  const tag = document.querySelector('script[src$="ai.js"]');
  if (!tag) return "";
  return new URL(tag.getAttribute("src"), location.href).pathname.replace(/\/[^/]+$/, "");
}

function sitePath(path) {
  const base = siteBase();
  if (!path.startsWith("/")) path = `/${path}`;
  if (base && (path === base || path.startsWith(`${base}/`))) return path;
  return `${base}${path}`;
}

const CATALOG_URL = sitePath("/catalog-lite.json");
const ALPHABET = "Aa Bb Cc";

const INTENT_RULES = [
  { tags: ["old-english"], words: ["old english", "blackletter", "fraktur", "medieval", "gothic", "metal", "tattoo"] },
  { tags: ["y2k-web"], words: ["y2k", "web 2.0", "futuristic", "cyber", "techno", "racing", "sci-fi"] },
  { tags: ["pixel-retro"], words: ["pixel", "8-bit", "8bit", "arcade", "retro game", "nes"] },
  { tags: ["web-modern"], words: ["saas", "dashboard", "ui", "app", "startup", "modern", "web 3", "web3", "clean"] },
  { tags: ["handwritten-script"], words: ["wedding", "script", "handwriting", "invitation", "signature", "brush"] },
  { tags: ["monospace-dev"], words: ["code", "developer", "terminal", "mono", "programming", "api docs"] },
  { tags: ["brand-display"], words: ["poster", "headline", "display", "banner", "logo", "magazine"] },
  { tags: ["experimental"], words: ["avant", "art", "experimental", "brutalist", "weird"] },
  { tags: ["slab-workhorse"], words: ["newspaper", "editorial", "body text", "readable", "slab"] },
];

const CATEGORY_HINTS = [
  { category: "handwriting", words: ["hand", "cursive", "invitation"] },
  { category: "script", words: ["script", "elegant", "formal"] },
  { category: "display", words: ["poster", "headline", "impact"] },
  { category: "monospace", words: ["code", "mono"] },
  { category: "serif", words: ["book", "novel", "editorial serif"] },
  { category: "sans-serif", words: ["ui", "interface", "clean sans"] },
];

const state = {
  fonts: [],
  picks: [],
  selected: null,
  loaded: new Set(),
};

function tokenize(text) {
  return text.toLowerCase().replace(/[^a-z0-9\s-]/g, " ").split(/\s+/).filter(Boolean);
}

function scoreFont(font, briefTokens, styleTagsWanted, categoryWanted) {
  let score = 0;
  const blob = [
    font.family_name,
    font.category,
    font.source,
    font.license_type,
    ...(font.tags || []),
    ...(font.style_tags || []),
    ...(font.designers || []),
  ]
    .join(" ")
    .toLowerCase();

  for (const t of briefTokens) {
    if (t.length < 3) continue;
    if (blob.includes(t)) score += 4;
    if (font.family_name.toLowerCase().includes(t)) score += 6;
  }

  for (const tag of styleTagsWanted) {
    if ((font.style_tags || []).includes(tag)) score += 14;
  }

  if (categoryWanted && font.category === categoryWanted) score += 10;
  if (font.featured) score += 3;
  if (font.preview_woff2) score += 5;
  if (font.variable) score += 1;

  return score;
}

function parseBrief(brief) {
  const lower = brief.toLowerCase();
  const tokens = tokenize(brief);
  const styleTags = new Set();
  for (const rule of INTENT_RULES) {
    if (rule.words.some((w) => lower.includes(w))) {
      rule.tags.forEach((t) => styleTags.add(t));
    }
  }
  let category = "";
  for (const hint of CATEGORY_HINTS) {
    if (hint.words.some((w) => lower.includes(w))) {
      category = hint.category;
      break;
    }
  }
  return { tokens, styleTags: [...styleTags], category };
}

function findFonts(brief, limit) {
  const { tokens, styleTags, category } = parseBrief(brief);
  const ranked = state.fonts
    .map((f) => ({ font: f, score: scoreFont(f, tokens, styleTags, category) }))
    .filter((r) => r.score > 0)
    .sort((a, b) => b.score - a.score);

  const pool = ranked.length ? ranked : state.fonts.map((f) => ({ font: f, score: f.featured ? 2 : 1 }));
  pool.sort((a, b) => b.score - a.score);
  return {
    picks: pool.slice(0, limit),
    styleTags,
    category,
  };
}

function proxiedFontUrl(url) {
  return `/proxy-font?url=${encodeURIComponent(url)}`;
}

function resolveFontUrl(url) {
  const local = location.hostname === "localhost" || location.hostname === "127.0.0.1";
  return local ? proxiedFontUrl(url) : url;
}

async function loadFont(font) {
  if (state.loaded.has(font.id)) return `ff-${font.id}`;
  if (!font.preview_woff2) return null;
  const family = `ff-${font.id}`;
  const face = new FontFace(family, `url('${resolveFontUrl(font.preview_woff2)}') format('woff2')`, {
    weight: String(font.variants?.[0]?.weight || 400),
    style: font.variants?.[0]?.style || "normal",
    display: "swap",
  });
  await face.load();
  document.fonts.add(face);
  state.loaded.add(font.id);
  return family;
}

function setStatus(msg, show = true) {
  const el = document.getElementById("ai-status");
  el.hidden = !show;
  el.textContent = msg || "";
}

function renderPicks(picks) {
  const list = document.getElementById("ai-result-list");
  const section = document.getElementById("ai-results");
  list.innerHTML = "";
  section.hidden = !picks.length;

  for (const { font, score } of picks) {
    const row = document.createElement("article");
    row.className = "ai-pick";
    row.dataset.id = font.id;
    row.innerHTML = `
      <div class="ai-pick-meta">
        <h3>${escapeHtml(font.family_name)}</h3>
        <p>${escapeHtml(font.category)} · ${escapeHtml(font.license_type)} · ${(font.style_tags || []).slice(0, 2).join(", ") || "general"}</p>
      </div>
      <h1 class="ai-pick-preview" data-preview>${escapeHtml(font.family_name)}</h1>
      <span class="ai-pick-score">match ${score}</span>
    `;
    row.addEventListener("click", () => selectFont(font, row));
    list.appendChild(row);
    if (font.preview_woff2) {
      loadFont(font).then((fam) => {
        if (!fam) return;
        row.classList.add("font-loaded");
        row.querySelector("[data-preview]").style.fontFamily = `'${fam}', Georgia, serif`;
      });
    }
  }
}

function escapeHtml(text) {
  return String(text).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
}

function selectFont(font, rowEl) {
  state.selected = font;
  document.querySelectorAll(".ai-pick").forEach((el) => el.classList.remove("selected"));
  rowEl?.classList.add("selected");

  const studio = document.getElementById("ai-studio");
  studio.hidden = false;
  document.getElementById("studio-font-name").textContent = font.family_name;
  document.getElementById("studio-specimen").href = sitePath(`/fonts/${font.id}/`);
  document.getElementById("preview-text").value = font.preview_text || "The quick brown fox jumps over the lazy dog";
  renderCanvas();
}

async function renderCanvas() {
  const font = state.selected;
  if (!font) return;
  const canvas = document.getElementById("preview-canvas");
  const ctx = canvas.getContext("2d");
  const text = document.getElementById("preview-text").value || font.family_name;
  const size = Number(document.getElementById("preview-size").value) || 64;

  ctx.fillStyle = "#f4f6fa";
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  let family = "Georgia, serif";
  if (font.preview_woff2) {
    const loaded = await loadFont(font);
    if (loaded) family = `'${loaded}', Georgia, serif`;
  }

  ctx.fillStyle = "#141820";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.font = `${size}px ${family}`;
  wrapCanvasText(ctx, text, canvas.width / 2, canvas.height / 2 - 20, canvas.width - 80, size * 1.25);

  ctx.font = `${Math.round(size * 0.45)}px ${family}`;
  ctx.fillStyle = "#4b5563";
  ctx.fillText(ALPHABET, canvas.width / 2, canvas.height - 50);

  ctx.font = "14px system-ui, sans-serif";
  ctx.fillStyle = "#6b7280";
  ctx.fillText(`${font.family_name} · ${font.license_type} · Free Font Catalog`, canvas.width / 2, canvas.height - 20);
}

function wrapCanvasText(ctx, text, x, y, maxWidth, lineHeight) {
  const words = text.split(/\s+/);
  let line = "";
  const lines = [];
  for (const w of words) {
    const test = line ? `${line} ${w}` : w;
    if (ctx.measureText(test).width > maxWidth && line) {
      lines.push(line);
      line = w;
    } else {
      line = test;
    }
  }
  if (line) lines.push(line);
  const startY = y - ((lines.length - 1) * lineHeight) / 2;
  lines.forEach((ln, i) => ctx.fillText(ln, x, startY + i * lineHeight));
}

async function init() {
  setStatus("Loading catalog…");
  const res = await fetch(CATALOG_URL);
  if (!res.ok) throw new Error("Catalog unavailable");
  const data = await res.json();
  state.fonts = data.fonts;
  setStatus("", false);

  document.getElementById("find-btn").addEventListener("click", () => {
    const brief = document.getElementById("brief").value.trim();
    if (!brief) {
      setStatus("Describe your project first.", true);
      return;
    }
    const limit = Number(document.getElementById("result-limit").value) || 12;
    const { picks, styleTags, category } = findFonts(brief, limit);
    state.picks = picks;
    renderPicks(picks);
    const hint =
      styleTags.length || category
        ? `Matched intent: ${[...styleTags, category].filter(Boolean).join(", ")}`
        : "General suggestions (add more detail for sharper matches)";
    setStatus(hint, true);
    if (picks[0]) {
      const first = document.querySelector(`.ai-pick[data-id="${picks[0].font.id}"]`);
      selectFont(picks[0].font, first);
    }
  });

  document.getElementById("render-btn").addEventListener("click", () => renderCanvas());
  document.getElementById("preview-text").addEventListener("input", () => {
    if (state.selected) renderCanvas();
  });
  document.getElementById("preview-size").addEventListener("input", () => {
    if (state.selected) renderCanvas();
  });
  document.getElementById("download-png").addEventListener("click", () => {
    const canvas = document.getElementById("preview-canvas");
    const a = document.createElement("a");
    a.download = `${state.selected?.id || "font"}-preview.png`;
    a.href = canvas.toDataURL("image/png");
    a.click();
  });
}

init().catch((err) => {
  console.error(err);
  setStatus(err.message, true);
});