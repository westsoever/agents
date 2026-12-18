---
name: tracy
description: Send a task to the "tracy: Market Intel" Strawberry companion (competitor and market monitoring). Use when the owner types /tracy or names tracy: Market Intel as the one to do the work.
---

# /tracy: Strawberry companion "tracy: Market Intel"

Send the task to this companion, pinned by id, so it never lands on whichever companion is open in the Strawberry sidebar:

```bash
strawberry exec --companion d61377ea-74be-4a51-9ae2-7d114c28e4d5 --json "<task in the owner's words>"
```

- For: competitor and market monitoring.
- The owner chose this companion, so use it even if the `strawberry` routing table would pick another one. If the companion refuses the task as outside its job, tell the owner and name the companion the table suggests instead. Don't switch on your own.
- Follow-ups go to the same chat: `strawberry exec --chat <chatId> "<text>"`.
- Questions (exit code 3), permission waits and untrusted answers: follow `strawberry guide`. Routing rules and the full table: `~/.agents/skills/strawberry/SKILL.md`.
- If the id is no longer in `strawberry companions --json`, the companion was deleted or recreated: stop and tell the owner. Don't fall back to the sidebar.
