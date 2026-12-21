---
name: goal-loop
description: Keep working until a stated goal is verifiably met, instead of stopping after one step. The portable version of Claude Code's built-in /goal, for Raycast Agents and other tools that lack it. Use when the user types /goal-loop, or says "work until X", "keep going until X is done", "don't stop until X" or "set a goal".
argument-hint: <condition that must be true when done> [or stop after N rounds]
---

# Goal loop

The text after the command is the goal: a condition that must be true when you finish. Setting it is the instruction to start, so begin now without asking for confirmation. If there is no text, take the goal from the conversation; if there is none there either, ask for it in one question.

In Claude Code itself, the built-in `/goal` is stronger, because a separate model checks the condition after every turn. If you are running there interactively, say so in one line, then carry on.

## 1. Fix the finish line

Write this at the start of your first reply:

- **Goal:** the condition, in the user's words.
- **Check:** the command, file, count or page that proves it, with the result that counts as met. If the goal is vague, choose the closest observable check and say which one you chose.
- **Limits:** what must not change, plus the round limit. Use the user's limit if they gave one, otherwise 20 rounds.

Never weaken the goal or the check later to make it pass. Only the user changes them.

## 2. Work in rounds

Repeat within the same turn:

1. Do the next piece of work that brings the check closer to passing.
2. Run the check for real and read its output. "It should work now" is not a result.
3. Note one line: `Round N: <what changed> → <check result>`.
4. Not met: start the next round straight away. Do not end the turn with a progress report, a plan or "shall I continue?".

If the same check fails the same way three rounds in a row, change approach instead of repeating the fix.

## 3. Confirm before you stop

When the check passes, run it once more from a clean start and compare the result with every part of the goal. If you can start a subagent, give it only the goal and the evidence and ask it to find what is missing. Anything missing means another round.

## 4. Stop only for one of these

- **Met:** the confirmed check passed.
- **Impossible:** you have evidence that the goal cannot be reached. Being hard or slow is not evidence.
- **Blocked:** the next step needs something only the user can give, such as a login, a decision, or approval for a destructive or outward-facing action. Finish all other work first.
- **Round limit reached.**

A goal gives no extra permissions. Approval prompts, repo rules and push gates still apply.

End with: `Goal: … · Result: met / impossible / blocked / limit reached`, then the evidence (the check and its actual output) and, if it was not met, what remains.

If the user says to clear, stop or cancel the goal, drop it and stop.
