// Turtleneck UI measurements. Run in the rendered page with the browser tool's JS evaluate
// (Chrome automation, or Playwright `page.evaluate(fileText)`), once per width: 390, 1280, 320.
// Returns a JSON string. Values are CSS px from computed styles.
//   scale:  each spacing, type and radius value with how often it appears. Rare values next to
//           common ones are drift candidates; the common ones are the inferred scale.
//   issues: offscreen (pushed past the viewport, not inside a scroll or clip container),
//           clipped (text cut off, or spilling out of its box), smallTarget (under 44px, label
//           included), smallText (under 12px), smallInput (under 16px on a phone-width page).
// Each list stops at 40 entries. A hit is a lead to inspect, not a finding by itself.
(() => {
  const W = document.documentElement.clientWidth;
  const CAP = 40;
  const name = (el) => {
    let s = el.tagName.toLowerCase();
    if (el.id) s += "#" + el.id;
    else if (el.classList.length) s += "." + [...el.classList].slice(0, 2).join(".");
    const t = (el.getAttribute("aria-label") || el.value || el.textContent || "").trim().replace(/\s+/g, " ").slice(0, 30);
    return t ? `${s} "${t}"` : s;
  };
  const n = (v) => Math.round(parseFloat(v) * 10) / 10;
  const box = (r) => ({ x: n(r.left), y: n(r.top + scrollY), w: n(r.width), h: n(r.height) });
  const ownText = (el) => [...el.childNodes].some((c) => c.nodeType === 3 && c.textContent.trim());
  const contained = (el) => {
    for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
      if (getComputedStyle(p).overflowX !== "visible") return true;
    }
    return false;
  };
  const TARGET = 'a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=link],[role=checkbox],[role=radio],[role=switch],[role=tab],[tabindex]:not([tabindex="-1"])';
  const TEXT_INPUT = 'input:not([type=checkbox]):not([type=radio]):not([type=range]):not([type=color]):not([type=file]):not([type=hidden]),select,textarea';

  const scale = { gap: {}, padding: {}, margin: {}, fontSize: {}, lineHeight: {}, radius: {} };
  const count = (k, v) => {
    if (v && v !== "normal" && parseFloat(v) !== 0) scale[k][v] = (scale[k][v] || 0) + 1;
  };
  const issues = { offscreen: [], clipped: [], smallTarget: [], smallText: [], smallInput: [] };
  const add = (k, o) => issues[k].length < CAP && issues[k].push(o);

  for (const el of document.body.querySelectorAll("*")) {
    if (/^(SCRIPT|STYLE|NOSCRIPT|TEMPLATE|BR|OPTION)$/.test(el.tagName)) continue;
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    if (cs.display === "none" || cs.visibility === "hidden" || +cs.opacity === 0 || r.width < 2 || r.height < 2) continue;
    const text = ownText(el);
    const block = cs.display !== "inline";

    if (/flex|grid/.test(cs.display)) { count("gap", cs.rowGap); count("gap", cs.columnGap); }
    for (const side of ["Top", "Right", "Bottom", "Left"]) { count("padding", cs["padding" + side]); count("margin", cs["margin" + side]); }
    count("radius", cs.borderTopLeftRadius);
    if (text) { count("fontSize", cs.fontSize); count("lineHeight", cs.lineHeight); }

    if ((r.right > W + 1 || r.left < -1) && !contained(el)) add("offscreen", { el: name(el), ...box(r), viewport: W });

    if (text && block && el.scrollWidth > el.clientWidth + 1 && !/auto|scroll/.test(cs.overflowX)) {
      add("clipped", { el: name(el), axis: "x", shown: el.clientWidth, full: el.scrollWidth, how: cs.overflowX === "visible" ? "spills" : cs.textOverflow === "ellipsis" ? "ellipsis" : "cut" });
    } else if (text && block && el.scrollHeight > el.clientHeight + 1 && /hidden|clip/.test(cs.overflowY)) {
      add("clipped", { el: name(el), axis: "y", shown: el.clientHeight, full: el.scrollHeight, how: "cut" });
    }

    // Inline links in running text are exempt, as in WCAG 2.5.8. A label counts toward its control's target.
    if (el.matches(TARGET) && block) {
      let { left, top, right, bottom } = r;
      for (const l of el.labels || []) {
        const lr = l.getBoundingClientRect();
        left = Math.min(left, lr.left); top = Math.min(top, lr.top); right = Math.max(right, lr.right); bottom = Math.max(bottom, lr.bottom);
      }
      const w = right - left, h = bottom - top;
      if (w < 44 || h < 44) add("smallTarget", { el: name(el), w: n(w), h: n(h) });
    }

    if (text && parseFloat(cs.fontSize) < 12) add("smallText", { el: name(el), fontSize: cs.fontSize });
    if (W < 600 && el.matches(TEXT_INPUT) && parseFloat(cs.fontSize) < 16) add("smallInput", { el: name(el), fontSize: cs.fontSize });
  }

  const sorted = (o) => Object.fromEntries(Object.entries(o).sort((a, b) => b[1] - a[1]).slice(0, 15));
  const doc = document.documentElement;
  return JSON.stringify({
    viewport: { w: W, h: doc.clientHeight },
    pageScrollsSideways: doc.scrollWidth > W + 1 ? doc.scrollWidth : false,
    scale: Object.fromEntries(Object.entries(scale).map(([k, v]) => [k, sorted(v)])),
    issues,
  });
})()
