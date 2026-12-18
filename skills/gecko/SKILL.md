---
name: gecko
description: Send a task to the "GECKO" Strawberry companion (TechBBQ Life Science & Deeptech exhibitor and sponsor prospecting). Use when the owner types /gecko or names GECKO as the one to do the work.
---

# /gecko: Strawberry companion "GECKO"

Send the task to this companion, pinned by id, so it never lands on whichever companion is open in the Strawberry sidebar:

```bash
strawberry exec --companion 44d5be7c-4346-42b7-b793-09093aea8fa5 --json "<task in the owner's words>"
```

- For: TechBBQ Life Science & Deeptech exhibitor and sponsor prospecting.
- The owner chose this companion, so use it even if the `strawberry` routing table would pick another one. If the companion refuses the task as outside its job, tell the owner and name the companion the table suggests instead. Don't switch on your own.
- Follow-ups go to the same chat: `strawberry exec --chat <chatId> "<text>"`.
- Questions (exit code 3), permission waits and untrusted answers: follow `strawberry guide`. Routing rules and the full table: `~/.agents/skills/strawberry/SKILL.md`.
- If the id is no longer in `strawberry companions --json`, the companion was deleted or recreated: stop and tell the owner. Don't fall back to the sidebar.
