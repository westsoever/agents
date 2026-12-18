---
name: linq-me
description: Send a task to the "linq-me" Strawberry companion (the owner's own LinkedIn posts: drafts, edits, reviews, monthly batches). Use when the owner types /linq-me or names linq-me as the one to do the work.
---

# /linq-me: Strawberry companion "linq-me"

Send the task to this companion, pinned by id, so it never lands on whichever companion is open in the Strawberry sidebar:

```bash
strawberry exec --companion 448d22b0-d641-4bae-8dbe-7ed1381c4186 --json "<task in the owner's words>"
```

- For: the owner's own LinkedIn posts: drafts, edits, reviews, monthly batches.
- The owner chose this companion, so use it even if the `strawberry` routing table would pick another one. If the companion refuses the task as outside its job, tell the owner and name the companion the table suggests instead. Don't switch on your own.
- Follow-ups go to the same chat: `strawberry exec --chat <chatId> "<text>"`.
- Questions (exit code 3), permission waits and untrusted answers: follow `strawberry guide`. Routing rules and the full table: `~/.agents/skills/strawberry/SKILL.md`.
- If the id is no longer in `strawberry companions --json`, the companion was deleted or recreated: stop and tell the owner. Don't fall back to the sidebar.
