---
name: twinton
description: Send a task to the "twinton" Strawberry companion (Twinton sales: prospect research, pilot outreach drafts, call prep, the Revenue OS / RevOps GenTab). Use when the owner types /twinton or names twinton as the one to do the work.
---

# /twinton: Strawberry companion "twinton"

Send the task to this companion, pinned by id, so it never lands on whichever companion is open in the Strawberry sidebar:

```bash
strawberry exec --companion 10691142-1230-4e1b-8e61-ab6e22da598a --json "<task in the owner's words>"
```

- For: Twinton sales: prospect research, pilot outreach drafts, call prep, the Revenue OS / RevOps GenTab.
- The owner chose this companion, so use it even if the `strawberry` routing table would pick another one. If the companion refuses the task as outside its job, tell the owner and name the companion the table suggests instead. Don't switch on your own.
- Follow-ups go to the same chat: `strawberry exec --chat <chatId> "<text>"`.
- Questions (exit code 3), permission waits and untrusted answers: follow `strawberry guide`. Routing rules and the full table: `~/.agents/skills/strawberry/SKILL.md`.
- If the id is no longer in `strawberry companions --json`, the companion was deleted or recreated: stop and tell the owner. Don't fall back to the sidebar.
