#!/usr/bin/env node
// WCAG 2.x contrast ratio between two colours, unrounded.
// Usage: node contrast.mjs <foreground> <background>
//   Colours: #rgb, #rrggbb, #rrggbbaa, rgb(r g b), rgba(r, g, b, a). No named colours;
//   computed styles already give rgb().
//   A translucent foreground is composited over the background first.
//   The background must be opaque: composite it over its own parent yourself.
// Self-check: node contrast.mjs --test

function parse(input) {
  const s = input.trim().toLowerCase();
  let m = s.match(/^#([0-9a-f]{3}|[0-9a-f]{6}|[0-9a-f]{8})$/);
  if (m) {
    let h = m[1];
    if (h.length === 3) h = [...h].map((c) => c + c).join("");
    const n = (i) => parseInt(h.slice(i, i + 2), 16);
    return [n(0), n(2), n(4), h.length === 8 ? n(6) / 255 : 1];
  }
  m = s.match(/^rgba?\(([^)]+)\)$/);
  if (m) {
    const parts = m[1].split(/[\s,/]+/).filter(Boolean);
    if (parts.length === 3 || parts.length === 4) {
      const [r, g, b] = parts.slice(0, 3).map(Number);
      const a = parts[3] === undefined ? 1 : parts[3].endsWith("%") ? parseFloat(parts[3]) / 100 : Number(parts[3]);
      if ([r, g, b, a].every((v) => Number.isFinite(v))) return [r, g, b, a];
    }
  }
  throw new Error(`Can't read colour: ${input}`);
}

function luminance([r, g, b]) {
  const lin = (c) => {
    c /= 255;
    return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
  };
  return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b);
}

export function contrast(fg, bg) {
  const f = parse(fg);
  const b = parse(bg);
  if (b[3] < 1) throw new Error("Background must be opaque; composite it over its parent first.");
  const mixed = f.slice(0, 3).map((c, i) => c * f[3] + b[i] * (1 - f[3]));
  const [hi, lo] = [luminance(mixed), luminance(b)].sort((x, y) => y - x);
  return (hi + 0.05) / (lo + 0.05);
}

function selfTest() {
  const near = (a, b) => Math.abs(a - b) < 0.01;
  const cases = [
    ["#000", "#fff", 21],
    ["#fff", "#fff", 1],
    ["#767676", "#ffffff", 4.54],
    ["#777", "#fff", 4.48],
    ["rgb(0 0 0 / 0.5)", "#fff", 3.98],
    ["rgba(0, 0, 0, 0.5)", "#fff", 3.98],
  ];
  for (const [f, b, want] of cases) {
    const got = contrast(f, b);
    if (!near(got, want)) throw new Error(`${f} on ${b}: got ${got}, want ${want}`);
  }
  console.log("ok");
}

const [a, b] = process.argv.slice(2);
if (a === "--test") selfTest();
else if (a && b) {
  let r;
  try {
    r = contrast(a, b);
  } catch (e) {
    console.error(e.message);
    process.exit(1);
  }
  const pass = (t) => (r >= t ? "pass" : "fail");
  console.log(`${r.toFixed(3)}:1  text ${pass(4.5)} (4.5)  large text ${pass(3)} (3)  control boundary ${pass(3)} (3)`);
} else {
  console.error("Usage: node contrast.mjs <foreground> <background>   |   --test");
  process.exit(1);
}
