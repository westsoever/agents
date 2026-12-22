#!/usr/bin/env python3
"""List, copy and check the shared UI components of the miso-workspace spaces.

  kit.py list [space]              components, how many spaces have each, how many versions
  kit.py add <space> <name>...     copy components and what they import; never overwrites
  kit.py docs <name>               usage guide and examples (from the registry)
  kit.py check [space]             components off the standard, and design-rule breaks

A component no space has yet comes from the registry the kit started from: the archived repo
technobbq/miso, read with `gh`.

Run inside the repo (or a worktree of it), or pass --repo <path>.
"""
import argparse, hashlib, json, re, subprocess, sys
from collections import Counter
from pathlib import Path

# Where no version has a majority, the space whose copy is the standard.
STANDARD = {"card.tsx": "ideas"}

REGISTRY = "repos/technobbq/miso/contents/ui-components"
REF = "6228ae7e267bab869b5b63417c4b5c2c6208d7d9"  # its last commit; the repo is archived

RULES = [
    ("icons other than Tabler", None, re.compile(r"""from ['"](lucide-react|react-icons|@heroicons|@phosphor-icons|@radix-ui/react-icons)""")),
    ("widget scrolls", "widgets", re.compile(r"\boverflow-(x-|y-)?(auto|scroll)\b")),
    ("fixed colour, use a theme token", None, re.compile(r"\b(?:text|bg|border|ring|fill|stroke)-(?:red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|blue|indigo|violet|purple|fuchsia|pink|rose|gray|slate|zinc|neutral|stone)-\d{2,3}\b")),
    ("font weight other than medium", None, re.compile(r"\bfont-(?:semibold|bold|extrabold|black)\b")),
    ("HTML control, use the component", None, re.compile(r"<(?:input|select|textarea|table)[\s>]")),
    ("dark: override", None, re.compile(r"\bdark:")),
]


def find_repo(arg):
    if arg:
        root = Path(arg).expanduser()
    else:
        r = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
        root = Path(r.stdout.strip() or ".")
    if not (root / "workspaces").is_dir() or not (root / "spaces.json").is_file():
        sys.exit(f"{root} is not the miso-workspace repo. cd into it or pass --repo.")
    return root


def load(root):
    """{space: {file: path}} for every space with a .miso folder and a package.json."""
    return {
        d.name: {p.name: p for p in sorted((d / ".miso/ui").glob("*.ts*"))}
        for d in sorted((root / "workspaces").iterdir())
        if (d / ".miso/package.json").is_file()
    }


def registry(path=""):
    """A registry file's text, or the folder's file names when no path is given."""
    if path:
        args = [f"{REGISTRY}/{path}?ref={REF}", "-H", "Accept: application/vnd.github.raw"]
    else:
        args = [f"{REGISTRY}?ref={REF}", "--jq", ".[].name"]
    try:
        r = subprocess.run(["gh", "api", *args], capture_output=True, text=True, timeout=30)
    except (FileNotFoundError, subprocess.TimeoutExpired) as e:
        sys.exit(f"Can't read the registry: {e}")
    if r.returncode:
        sys.exit(f"Can't read {path or 'the registry'} from technobbq/miso: {r.stderr.strip()}")
    return r.stdout


def registry_files():
    return {n.rsplit(".", 1)[0]: n for n in registry().split() if re.search(r"(?<!\.test)\.tsx?$", n)}


def digest(p):
    return hashlib.md5(p.read_bytes()).hexdigest()


def standard(kit, name):
    """The standard copy: the pinned space's, else the version most spaces have. None on a tie."""
    copies = [files[name] for files in kit.values() if name in files]
    pinned = kit.get(STANDARD.get(name, ""), {}).get(name)
    if pinned or not copies:
        return pinned
    ranked = Counter(map(digest, copies)).most_common(2)
    if len(ranked) > 1 and ranked[0][1] == ranked[1][1]:
        return None
    return next(p for p in copies if digest(p) == ranked[0][0])


def need_space(kit, space):
    if space not in kit:
        sys.exit(f"No space '{space}'. Folders: {', '.join(kit)}")


def cmd_list(kit, space):
    if space:
        need_space(kit, space)
    for name in sorted({n for files in kit.values() for n in files}):
        copies = [files[name] for files in kit.values() if name in files]
        versions = len(set(map(digest, copies)))
        mark = ("has  " if name in kit[space] else "lacks") + " " if space else ""
        print(f"{mark}{name.rsplit('.', 1)[0]:<15} {len(copies):>2} spaces" + (f"  {versions} versions" if versions > 1 else ""))
    used = {n.rsplit(".", 1)[0] for files in kit.values() for n in files}
    print("In the registry, not used yet: " + ", ".join(sorted(set(registry_files()) - used)))


def cmd_add(root, kit, space, names):
    need_space(kit, space)
    known = {n.rsplit(".", 1)[0]: n for files in kit.values() for n in files}
    todo, seen, packages, plan, extra = list(names), set(), set(), [], None
    while todo:
        stem = todo.pop(0)
        if stem in seen:
            continue
        seen.add(stem)
        if stem in known:
            name = known[stem]
            have = name in kit[space]
            src = kit[space][name] if have else standard(kit, name)
            if src is None:
                sys.exit(f"'{stem}' has versions with no majority. Pick one and pin it in STANDARD.")
            text, origin = src.read_text(), src.parts[-4]
        else:
            extra = extra if extra is not None else registry_files()
            if stem not in extra:
                sys.exit(f"No component '{stem}'. Run: kit.py list")
            name, have = extra[stem], False
            text, origin = registry(name), "the registry; new to the spaces"
        if not have:
            plan.append((name, text, origin))
        for mod in re.findall(r"""from ['"]([^'"]+)['"]""", text):
            if mod.startswith("./"):
                todo.append(mod[2:])
            elif not mod.startswith("."):
                packages.add("/".join(mod.split("/")[: 2 if mod.startswith("@") else 1]))
    dest = root / "workspaces" / space / ".miso"
    (dest / "ui").mkdir(exist_ok=True)
    for name, text, origin in plan:
        (dest / "ui" / name).write_text(text)
        print(f"added {name}  (from {origin})")
    if not plan:
        print("Nothing to add: the space already has them.")
    pkg = json.loads((dest / "package.json").read_text())
    missing = sorted(packages - set(pkg.get("dependencies", {})) - set(pkg.get("devDependencies", {})))
    if missing:
        print(f"Needs packages: {' '.join(missing)}. Use the version another space has, or the latest if none does.")


def cmd_check(root, kit, space):
    if space:
        need_space(kit, space)
    found = 0
    for s in [space] if space else kit:
        lines = []
        for name, path in kit[s].items():
            std = standard(kit, name)
            if std is None:
                lines.append(f"ui/{name}: versions differ and none is the standard")
            elif digest(std) != digest(path):
                lines.append(f"ui/{name}: differs from the standard (see {std.parts[-4]})")
        base = root / "workspaces" / s / ".miso"
        for part in ("views", "widgets"):
            for f in sorted((base / part).rglob("*.tsx")):
                if ".test." in f.name or "node_modules" in f.parts:
                    continue
                for no, text in enumerate(f.read_text().splitlines(), 1):
                    if text.lstrip().startswith(("//", "*", "/*")):
                        continue
                    for label, only, rx in RULES:
                        if only in (None, part) and rx.search(text):
                            lines.append(f"{f.relative_to(base)}:{no}: {label}")
        found += len(lines)
        print(f"{s}: " + ("ok" if not lines else f"{len(lines)} to look at"))
        for line in lines if space else lines[:5]:
            print(f"  {line}")
        if not space and len(lines) > 5:
            print(f"  +{len(lines) - 5} more: kit.py check {s}")
    return 1 if found else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("list", "check"):
        sub.add_parser(c).add_argument("space", nargs="?")
    add = sub.add_parser("add")
    add.add_argument("space")
    add.add_argument("names", nargs="+")
    sub.add_parser("docs").add_argument("name")
    a = ap.parse_args()
    if a.cmd == "docs":
        return print(registry(f"docs/{a.name}.md"))
    root = find_repo(a.repo)
    kit = load(root)
    if a.cmd == "list":
        cmd_list(kit, a.space)
    elif a.cmd == "add":
        cmd_add(root, kit, a.space, a.names)
    else:
        sys.exit(cmd_check(root, kit, a.space))


if __name__ == "__main__":
    main()
