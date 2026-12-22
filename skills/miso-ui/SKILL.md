---
name: miso-ui
description: "Build or change a screen on misobbq.vercel.app (the TechBBQ miso/Tamari workspace) so it looks and behaves like the rest, by reusing the components and patterns already in the miso-workspace repo. Finds the right component, copies it into the space with what it needs, gives the page, list, drawer, KPI tile and widget patterns to follow, and checks a space for drift and design-rule breaks. Use when the user says 'build a view', 'add a tab', 'make a widget', 'new space', 'dashboard for miso', 'make it consistent', 'reuse my components', 'which component do I use', 'does this match the other spaces', or types /miso-ui."
---

# miso-ui

Every screen on misobbq.vercel.app is assembled from pieces that already exist. Your job is to find them, reuse them, and write new UI only for what is left.

Hard rules:
- `AGENTS.md` and `docs/space-design.md` in the repo win over this skill. Read `docs/space-design.md` before writing UI.
- Never edit a copied component in one space to get a different look: pass `className` or a variant at the call site. A real change to a component goes to every copy in the same commit.
- Never invent a second version of a pattern in [references/patterns.md](references/patterns.md).
- A push to `main` is a release to the live app. Follow the push rules in `AGENTS.md`.
- A new view that writes data is the owner's decision. Ask first.

## Where things live

| Layer | Place | Change it here? |
|---|---|---|
| Components (Button, Table, Drawer, ...) | `workspaces/<space>/.miso/ui/`, one copy per space | Yes, in every copy |
| Patterns made of components (KPI tile, date range, pagination, load errors) | `workspaces/<space>/.miso/views/_*.tsx` | Yes |
| Widget fitting | `workspaces/<space>/.miso/widgets/_fit.tsx` | Yes, in every copy |
| Formatting and shared rules (money, dates, labels, CSV, KPI pace) | `packages/@miso/dto-core/` | Yes; no React in `packages/` |
| Design rules | `docs/space-design.md` | No, mirrored from the shell |
| Colours, radii, shadows, fonts, side rail, tabs, widget grid | The Tamari shell, pinned in `.tamari/tamari.yaml`, plus `.tamari/patches/` | No, raise it with the owner |

A space can't import from another space or from the shell, which is why components are copied. The folder name can differ from the name in the app: `spaces.json` maps them (`management` is KPIs, `dto` is Data, `cvr-funds` is Funding, `ibtikar` is Finances).

## 1. Look before you build

Run from the repo root (the script is in this skill's folder):

```bash
git fetch && git status -sb        # behind origin/main? You would copy old components
python3 <skill>/scripts/kit.py list
python3 <skill>/scripts/kit.py list <space>     # what this space has and lacks
```

Then open the closest existing screen in [references/patterns.md](references/patterns.md) and read its code. Say in one line which screen you are following and which pieces you reuse.

## 2. Bring in the pieces

```bash
python3 <skill>/scripts/kit.py add <space> table select skeleton
```

It copies the standard version plus the components those import, never overwrites a file, and names any npm package the space still needs. Install those with `bun add` inside `workspaces/<space>/.miso`. For a pattern file (`_tile.tsx`, `_range.tsx`, `_fit.tsx`), copy the file and keep its name, so the copies stay easy to find and compare.

## 3. Assemble

- Take the page shape, states and wording from [references/patterns.md](references/patterns.md).
- Use a component before an HTML element: `Button`, `Input`, `Select`, `Table`, not `<button>`, `<input>`, `<select>`, `<table>`. A bare `<button>` is right only when a whole row, tile or calendar cell is the click target; give it `focus-visible:ring-2 focus-visible:ring-ring`.
- Theme tokens only (`text-muted-foreground`, `text-success`, `var(--chart-1)`), never `text-green-600`.
- Format through `@miso/dto-core` (`format`, `relative-time`, `labels`, `csv`, `list-count`, `kpi`), so a number reads the same in every space.
- Design loading, empty and error, not only the filled screen.

If nothing fits, build the new piece from existing components in `_<name>.tsx`, and tell the user it is new. When a second space needs it, copy it unchanged and add it to patterns.md.

## 4. Check

```bash
python3 <skill>/scripts/kit.py check <space>
bun scripts/test-spaces.ts          # the space's own tests, from the repo root
```

`check` lists components that differ from the standard and the rule breaks a script can see. Fix the ones you caused; report older ones without fixing them unasked. It can't judge layout: look at the screen in a pull-request preview (it uses the live data), at a narrow width, and for a widget at 2×2. If you couldn't look at it, say so.

## 5. Report

Which screen you followed, what you reused, anything new and why, the check result, and whether you saw it running.
