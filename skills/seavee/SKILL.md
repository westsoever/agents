---
name: seavee
description: Send a task to the "seavee" Strawberry companion (job fit against the owner's profile and skills bank, application material). Use when the owner types /seavee or names seavee as the one to do the work.
---

# /seavee: Strawberry companion "seavee"

Send the task to this companion, pinned by id, so it never lands on whichever companion is open in the Strawberry sidebar:

```bash
strawberry exec --companion 08a26963-6114-4f11-8439-f2fa2930311f --json "<task in the owner's words>"
```

- For: job fit against the owner's profile and skills bank, application material.
- The owner chose this companion, so use it even if the `strawberry` routing table would pick another one. If the companion refuses the task as outside its job, tell the owner and name the companion the table suggests instead. Don't switch on your own.
- Follow-ups go to the same chat: `strawberry exec --chat <chatId> "<text>"`.
- Questions (exit code 3), permission waits and untrusted answers: follow `strawberry guide`. Routing rules and the full table: `~/.agents/skills/strawberry/SKILL.md`.
- If the id is no longer in `strawberry companions --json`, the companion was deleted or recreated: stop and tell the owner. Don't fall back to the sidebar.
