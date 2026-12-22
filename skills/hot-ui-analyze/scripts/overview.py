#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Collects the UI pictures of a website (or a folder of screenshots) into numbered contact sheets.

  overview.py site <url> [--out DIR] [--pages 40]   crawl, download, sheets, measured style
  overview.py images <file-or-folder>... [--out DIR] sheets from pictures you already have
  overview.py zoom <DIR> <number>...                 those pictures large, with their colours
"""
import argparse, collections, hashlib, html, io, json, pathlib, re, subprocess, sys, tempfile, urllib.parse as up, urllib.request, urllib.robotparser
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont

UA = "Mozilla/5.0 (compatible; ui-overview/1.0)"
PICTURE = r"\.(?:png|jpe?g|webp|avif|gif|svg)"
# Parts of a file name that say it isn't a picture of UI.
SKIP = re.compile(r"favicon|sprite|emoji|avatar|badge|apple-touch|og-image|thumb(?:nail)?[-_.]|logo", re.I)
MAX_BYTES = 25_000_000


def get(url, limit=MAX_BYTES):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=20) as r:
            return r.read(limit), r.geturl()
    except Exception:
        return b"", url


def text(url):
    body, final = get(url)
    return body.decode("utf8", "ignore"), final


def quoted(url):
    p = up.urlsplit(url)
    return up.urlunsplit((p.scheme, p.netloc, up.quote(p.path, safe="/%@:+,~()"), up.quote(p.query, safe="=&%/:,+@"), ""))


def pages_of(start, home, robots, most):
    host = up.urlsplit(home).netloc
    same = lambda u: up.urlsplit(u).netloc == host and not re.search(r"\.(?:xml|pdf|zip|json|css|js|ico|txt)$|" + PICTURE + "$", up.urlsplit(u).path, re.I)
    links = [up.urljoin(home, html.unescape(h)).split("#")[0] for h in re.findall(r'href=["\']([^"\']+)', start)]
    maps, seen = list(robots.site_maps() or [up.urljoin(home, "/sitemap.xml")]), set()
    while maps and len(seen) < 12:
        m = maps.pop(0)
        if m in seen:
            continue
        seen.add(m)
        found = [html.unescape(u.strip()) for u in re.findall(r"<loc>\s*(?:<!\[CDATA\[)?([^<\]]+)", text(quoted(m))[0])]
        maps += [u for u in found if ".xml" in u]
        links += [u for u in found if ".xml" not in u]
    ok = [u for u in dict.fromkeys(links) if u.startswith("http") and same(u) and robots.can_fetch("*", u) and u.rstrip("/") != home.rstrip("/")]
    return ok[:most], len(ok)


def pictures_in(page, base):
    raw = [u.strip().split()[0] for s in re.findall(r'srcset=["\']([^"\']+)', page, re.I) for u in re.split(r",\s+", html.unescape(s)) if u.strip()]
    raw += [html.unescape(u) for u in re.findall(r'(?:src|data-src|data-lazy-src|poster|href)=["\']([^"\']+)', page, re.I)]
    raw += [html.unescape(u) for u in re.findall(r'url\(["\']?([^"\')]+)', page)]
    raw += re.findall(r'https?:[^"\'\s<>\\]+?' + PICTURE, page.replace("\\/", "/"), re.I)
    out = set()
    for u in raw:
        full = up.urljoin(base, u)
        inner = up.parse_qs(up.urlsplit(full).query).get("url", [""])[0]  # /_next/image?url=…
        if inner and re.search(PICTURE, inner, re.I):
            full = up.urljoin(base, inner)
        if full.startswith("http") and re.search(PICTURE + r"$", up.urlsplit(full).path, re.I):
            out.add(full)
    return out


def bare(url):
    """The same picture in another size or format gives the same key."""
    p = re.sub(r"\.webp$", "", up.urlsplit(url).path) if re.search(r"\.(?:png|jpe?g)\.webp$", url) else up.urlsplit(url).path
    return re.sub(r"-\d{2,4}x\d{2,4}(?=\.\w+$)", "", p).rsplit("/uploads/", 1)[-1]


def opened(path):
    if path.suffix.lower() == ".svg":
        with tempfile.TemporaryDirectory() as d:
            png = pathlib.Path(d) / "a.png"
            for tool in (["rsvg-convert", "-w", "1200", "-o", str(png), str(path)], ["sips", "-s", "format", "png", str(path), "--out", str(png)]):
                try:
                    subprocess.run(tool, capture_output=True, timeout=20)
                    if png.exists():
                        return Image.open(io.BytesIO(png.read_bytes())).convert("RGBA")
                except (OSError, subprocess.TimeoutExpired):
                    continue
        return None
    try:
        return Image.open(path).convert("RGBA")
    except Exception:
        return None


def trimmed(im):
    box = im.getchannel("A").getbbox()
    return im.crop(box) if box else im


def sheets(out, files, across=5, down=5, w=390, h=330):
    index = []
    for path in files:
        im = opened(path)
        if im is None:
            print(f"  can't open {path.name}")
            continue
        im = trimmed(im)
        if im.width < 90 or im.height < 60:
            continue
        index.append((path, im.size))
    font = ImageFont.load_default(14)
    for old in out.glob("sheet-*.png"):
        old.unlink()
    for s in range(0, len(index), across * down):
        part = index[s : s + across * down]
        sheet = Image.new("RGB", (w * across, h * -(-len(part) // across)), "#c8ccd4")
        d = ImageDraw.Draw(sheet)
        for i, (path, _) in enumerate(part):
            im = trimmed(opened(path))
            im.thumbnail((w - 12, h - 32))
            x, y = i % across * w + 6, i // across * h + 6
            sheet.paste(im, (x, y), im)
            d.text((x, y + h - 26), f"{s + i + 1}  {path.stem.removeprefix("wp-content_uploads_")[-44:]}", fill="black", font=font)
        sheet.save(out / f"sheet-{s // (across * down) + 1:02}.png")
    (out / "index.json").write_text(json.dumps([{"n": i + 1, "file": str(p), "size": size} for i, (p, size) in enumerate(index)], indent=1, ensure_ascii=False))
    print(f"{len(index)} pictures on {-(-len(index) // (across * down))} sheets: {out}/sheet-*.png")


def style(css, out):
    def top(rx, n, f=lambda s: re.sub(r"\s+", " ", s.strip().lower())):
        return collections.Counter(f(m) for m in re.findall(rx, css, re.I)).most_common(n)

    report = {
        "colours": top(r"#[0-9a-f]{6}\b|(?:oklch|hsla?|rgba?)\([^)]+\)", 24),
        "fonts": top(r"font-family:\s*([^;}]+)", 8),
        "corners": top(r"border-radius:\s*([^;}]+)", 10),
        "shadows": top(r"box-shadow:\s*([^;}]+)", 8),
        "variables": top(r"(--[\w-]*(?:color|radius|shadow|font|bg|text|primary|accent)[\w-]*:\s*[^;}]+)", 40),
    }
    (out / "style.json").write_text(json.dumps(report, indent=1, ensure_ascii=False))
    for name in ("colours", "fonts", "corners", "shadows"):
        print(f"{name}: " + ", ".join(f"{v} ×{n}" for v, n in report[name][:12]))


def site(a):
    url = a.target if "://" in a.target else f"https://{a.target}"
    start, home = text(url)
    if not start:
        sys.exit(f"{url} didn't answer or refuses scripts. Take screenshots in a browser and use: overview.py images <folder>")
    out = a.out or pathlib.Path(tempfile.gettempdir()) / "ui-overview" / up.urlsplit(home).netloc
    raw = out / "pictures"
    raw.mkdir(parents=True, exist_ok=True)
    for old in raw.iterdir():
        old.unlink()
    robots = urllib.robotparser.RobotFileParser()
    robots.parse(text(up.urljoin(home, "/robots.txt"))[0].splitlines())
    if not robots.can_fetch("*", home):
        sys.exit("robots.txt doesn't allow this page. Ask the user for screenshots.")
    links, total = pages_of(start, home, robots, a.pages - 1)
    with ThreadPoolExecutor(8) as pool:
        pages = [(start, home), *pool.map(lambda u: text(quoted(u)), links)]
    css, where = "", collections.defaultdict(set)
    sheets_css = {up.urljoin(b, html.unescape(h)) for p, b in pages for h in re.findall(r'<link[^>]+href=["\']([^"\']+\.css[^"\']*)', p)}
    with ThreadPoolExecutor(8) as pool:
        for body, base in pool.map(lambda u: text(quoted(u)), sorted(sheets_css)[:30]):
            css += body
            for u in pictures_in(body, base):
                where[u].add("css")
    css += " ".join({s for p, _ in pages for s in re.findall(r"<style[^>]*>(.*?)</style>", p, re.S)})
    for p, base in pages:
        for u in pictures_in(p, base):
            where[u].add(up.urlsplit(base).path)
    best = {}
    for u in sorted(where, key=lambda u: (bool(re.search(r"-\d{2,4}x\d{2,4}\.", u)), u.endswith(".webp"), u)):
        if not SKIP.search(up.urlsplit(u).path.rsplit("/", 1)[-1]) and robots.can_fetch("*", u):
            best.setdefault(bare(u), u)

    def save(pair):
        body, _ = get(quoted(pair[1]))
        if len(body) > (6000 if pair[1].lower().endswith(".svg") else 1500):
            name = re.sub(r"[^\w.@-]+", "_", up.unquote(up.urlsplit(pair[1]).path)).strip("_")[-110:]
            return hashlib.sha1(body).hexdigest(), name, body, pair[1]

    urls, seen = {}, set()
    with ThreadPoolExecutor(12) as pool:
        for got in pool.map(save, best.items()):
            if got and got[0] not in seen:
                seen.add(got[0])
                (raw / got[1]).write_bytes(got[2])
                urls[got[1]] = {"url": got[3], "pages": sorted(where[got[3]])[:6]}
    (out / "sources.json").write_text(json.dumps(urls, indent=1, ensure_ascii=False))
    print(f"{home}: read {len(pages)} of {total + 1} pages, {len(urls)} pictures")
    style(css, out)
    sheets(out, sorted(raw.iterdir()))


def images(a):
    files = [f for t in a.targets for f in (sorted(t.iterdir()) if t.is_dir() else [t]) if re.search(PICTURE + "$", f.name, re.I)]
    if not files:
        sys.exit("No pictures there.")
    out = a.out or pathlib.Path(tempfile.gettempdir()) / "ui-overview" / "screenshots"
    out.mkdir(parents=True, exist_ok=True)
    sheets(out, [f.resolve() for f in files], across=3, down=3, w=640, h=520)


def zoom(a):
    index = {e["n"]: pathlib.Path(e["file"]) for e in json.loads((a.dir / "index.json").read_text())}
    x = y = row = 0
    placed = []
    for n in a.numbers:
        if n not in index:
            sys.exit(f"There is no picture {n}; the sheets go to {max(index)}.")
        im = trimmed(opened(index[n]))
        small = im.resize((min(im.width, 700), max(1, im.height * min(im.width, 700) // im.width)), Image.NEAREST)
        count = collections.Counter("#%02x%02x%02x" % (r, g, b) for n_, (r, g, b, al) in small.getcolors(small.width * small.height) for _ in range(n_) if al > 250)
        print(f"{n} {index[n].name} {im.width}×{im.height}: " + " ".join(c for c, _ in count.most_common(12)))
        im.thumbnail((930, 1100))
        if x + im.width > 1900:
            x, y, row = 0, y + row + 14, 0
        placed.append((im, x, y))
        x, row = x + im.width + 14, max(row, im.height)
    sheet = Image.new("RGB", (1900, y + row), "#dfe2e8")
    for im, px, py in placed:
        sheet.paste(im, (px, py), im)
    to = a.dir / f"zoom-{'-'.join(map(str, a.numbers))[:60]}.png"
    sheet.save(to)
    print(to)


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = p.add_subparsers(required=True)
s = sub.add_parser("site"); s.add_argument("target"); s.add_argument("--out", type=pathlib.Path); s.add_argument("--pages", type=int, default=40); s.set_defaults(run=site)
s = sub.add_parser("images"); s.add_argument("targets", nargs="+", type=pathlib.Path); s.add_argument("--out", type=pathlib.Path); s.set_defaults(run=images)
s = sub.add_parser("zoom"); s.add_argument("dir", type=pathlib.Path); s.add_argument("numbers", nargs="+", type=int); s.set_defaults(run=zoom)
a = p.parse_args()
a.run(a)
