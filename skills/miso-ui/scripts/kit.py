#!/usr/bin/env python3
"""List, copy and check the shared UI components of the miso-workspace spaces.

  kit.py list [space]              components, how many spaces have each, how many versions
  kit.py add <space> <name>...     copy components and what they import; never overwrites
  kit.py check [space]             components off the standard, and design-rule breaks

Run inside the repo (or a worktree of it), or pass --repo <path>.
"""
import argparse, hashlib, json, re, shutil, subprocess, sys
from collections import Counter
from pathlib import Path

# Where no version has a majority, the space whose copy is the standard.
STANDARD = {"card.tsx": "ideas"}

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


def cmd_add(root, kit, space, names):
    need_space(kit, space)
    known = {n.rsplit(".", 1)[0]: n for files in kit.values() for n in files}
    todo, seen, packages, plan = list(names), set(), set(), []
    while todo:
        stem = todo.pop(0)
        if stem in seen:
            continue
        seen.add(stem)
        if stem not in known:
            sys.exit(f"No component '{stem}'. Run: kit.py list")
        name = known[stem]
        have = name in kit[space]
        src = kit[space][name] if have else standard(kit, name)
        if src is None:
            sys.exit(f"'{stem}' has versions with no majority. Pick one and pin it in STANDARD.")
        if not have:
            plan.append((src, name))
        for mod in re.findall(r"""from ['"]([^'"]+)['"]""", src.read_text()):
            if mod.startswith("./"):
                todo.append(mod[2:])
            elif not mod.startswith("."):
                packages.add("/".join(mod.split("/")[: 2 if mod.startswith("@") else 1]))
    dest = root / "workspaces" / space / ".miso"
    (dest / "ui").mkdir(exist_ok=True)
    for src, name in plan:
        shutil.copyfile(src, dest / "ui" / name)
        print(f"added {name}  (from {src.parts[-4]})")
    if not plan:
        print("Nothing to add: the space already has them.")
    pkg = json.loads((dest / "package.json").read_text())
    missing = sorted(packages - set(pkg.get("dependencies", {})) - set(pkg.get("devDependencies", {})))
    if missing:
        print(f"Needs packages: {' '.join(missing)}. Use the version another space has.")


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
    a = ap.parse_args()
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
