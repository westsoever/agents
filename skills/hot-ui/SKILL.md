---
name: hot-ui
description: "Build any UI (a card, object, widget, dashboard, form, screen or whole website) from the owner's hot-ui component library, so it is made of existing components and stays within 3% of their original design. Also covers screens on misobbq.vercel.app (the TechBBQ miso/Tamari workspace) and copying the library into a new project. Use when the user says 'build a card', 'make a landing page', 'build a view', 'make a widget', 'dashboard', 'use my components', 'make it consistent', 'which component do I use', 'start a project with my UI library', or types /hot-ui."
---

# hot-ui

The library and its builder live in `~/git/westsoever/hot-ui`. New UI is composed from it, and a script decides whether it stayed true to it.

First pick where the result belongs:

| Where | Do |
|---|---|
| A space on misobbq.vercel.app (`miso-workspace`) | Follow [references/misobbq.md](references/misobbq.md) instead of the steps below. Those spaces have their own copies of the components, and a push there is a release. |
| A project that has a `hot.config.json` | The steps below, in that project |
| A new or other project, or a new design system for an app | `bun hot copy <folder>` from `~/git/westsoever/hot-ui`, then the steps below in that folder. To start from an earlier project's design, add its name: `bun hot copy <folder> <project>` |
| Nowhere in particular | The steps below in `~/git/westsoever/hot-ui`, result in `screens/` |

## Steps

1. Read the project's `AGENTS.md`. Its rules win over this skill.
2. `bun hot brief "<what the user asked for>"`. It prints the rules, every component with its props, and the closest blueprint. It is generated from the library, so use it instead of memory.
3. Write the file in `screens/`, starting from that blueprint. What the library lacks, compose from smaller components.
4. `bun hot check`. Fix every line and run it again until it says OK.
5. `bun hot preview` and look at the result: light, dark and 400 px wide. A passing check says it is consistent, not that it is good.
6. Report which blueprint and components you used, what you composed yourself, the check result and whether you saw it running.

`bun hot build "<what>" [Name]` does steps 2 to 4 with a separate Claude run. Use it when the user wants one command, or several variants.

## Every project adds to the library

The owner wants each design to grow the library. A project made with `hot copy` does this itself: when its check passes, its components, screens and colours land in `~/git/westsoever/hot-ui/collection/<project>/`. So:

- Always start a new design with `hot copy`, never by copying folders by hand, or it won't be collected.
- When the check passes, read its `Collected in …` line. If it says `Not collected`, fix the reason. `bun hot collect` runs it again.
- Then commit it in the hub: `git -C ~/git/westsoever/hot-ui add collection/<project>` and commit that path only. If the hub's own check blocks the commit, leave the files and tell the owner.
- Before building something, look at "From other projects" in the brief. `bun hot take <project> <Name>` brings a part over.
- Spaces on misobbq.vercel.app aren't collected.

## Hard rules

- Never edit `hot.lock.json`, raise `maxDrift` or change `hot/` to get something through.
- Never run or script `bun hot bless`. It is the owner's approval of a new original design. Say what should change and why, and give them the command.
- Never copy a library component under a new name to change it.
