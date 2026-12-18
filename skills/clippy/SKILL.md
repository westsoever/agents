---
name: clippy
description: Send a task to the "clippy" Strawberry companion (solo-dev micro-app and product-opportunity evaluation). Use when the owner types /clippy or names clippy as the one to do the work.
---

# /clippy: Strawberry companion "clippy"

Send the task to this companion, pinned by id, so it never lands on whichever companion is open in the Strawberry sidebar:

```bash
strawberry exec --companion cfde924f-e668-43a7-9bde-29bf66de2952 --json "<task in the owner's words>"
```

- For: solo-dev micro-app and product-opportunity evaluation.
- The owner chose this companion, so use it even if the `strawberry` routing table would pick another one. If the companion refuses the task as outside its job, tell the owner and name the companion the table suggests instead. Don't switch on your own.
- Follow-ups go to the same chat: `strawberry exec --chat <chatId> "<text>"`.
- Questions (exit code 3), permission waits and untrusted answers: follow `strawberry guide`. Routing rules and the full table: `~/.agents/skills/strawberry/SKILL.md`.
- If the id is no longer in `strawberry companions --json`, the companion was deleted or recreated: stop and tell the owner. Don't fall back to the sidebar.
