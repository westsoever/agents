---
name: scoutyy
description: Send a task to the "scoutyy - Job Scout" Strawberry companion (Copenhagen job scouting and the Baserow job intake table). Use when the owner types /scoutyy or names scoutyy - Job Scout as the one to do the work.
---

# /scoutyy: Strawberry companion "scoutyy - Job Scout"

Send the task to this companion, pinned by id, so it never lands on whichever companion is open in the Strawberry sidebar:

```bash
strawberry exec --companion 18ca9de2-2cd8-468e-86ec-0559625ef304 --json "<task in the owner's words>"
```

- For: Copenhagen job scouting and the Baserow job intake table.
- The owner chose this companion, so use it even if the `strawberry` routing table would pick another one. If the companion refuses the task as outside its job, tell the owner and name the companion the table suggests instead. Don't switch on your own.
- Follow-ups go to the same chat: `strawberry exec --chat <chatId> "<text>"`.
- Questions (exit code 3), permission waits and untrusted answers: follow `strawberry guide`. Routing rules and the full table: `~/.agents/skills/strawberry/SKILL.md`.
- If the id is no longer in `strawberry companions --json`, the companion was deleted or recreated: stop and tell the owner. Don't fall back to the sidebar.
