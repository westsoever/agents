---
name: your-assistant
description: Send a task to the "Your Assistant" Strawberry companion (general browsing, screenshots, downloads, site QA, sign-ins). Use when the owner types /your-assistant or names Your Assistant as the one to do the work.
---

# /your-assistant: Strawberry companion "Your Assistant"

Send the task to this companion, pinned by id, so it never lands on whichever companion is open in the Strawberry sidebar:

```bash
strawberry exec --companion f8a050cc-4faa-48ee-8daa-66438eb6eb19 --json "<task in the owner's words>"
```

- For: general browsing, screenshots, downloads, site QA, sign-ins.
- The owner chose this companion, so use it even if the `strawberry` routing table would pick another one. If the companion refuses the task as outside its job, tell the owner and name the companion the table suggests instead. Don't switch on your own.
- Follow-ups go to the same chat: `strawberry exec --chat <chatId> "<text>"`.
- Questions (exit code 3), permission waits and untrusted answers: follow `strawberry guide`. Routing rules and the full table: `~/.agents/skills/strawberry/SKILL.md`.
- If the id is no longer in `strawberry companions --json`, the companion was deleted or recreated: stop and tell the owner. Don't fall back to the sidebar.
