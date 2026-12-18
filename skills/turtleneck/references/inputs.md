# Inputs

Load this when the review uses ordered screenshots, a Figma file, a running app URL or several inputs at once.

## Ordered screenshots

- Cite the frame where a choice appears and the later frame where its feedback or result is visible. Treat loading, filled forms and validation messages as states within a step when they show the same task.
- Distinguish the last captured state from the user's goal. A success message shows what the interface reports. Check whether a later frame shows the result the user needs.
- Mark missing branches and interaction details under **Not checked** when they affect the task. This includes what triggers an error, whether an optional step can be skipped, what survives going back and what happens after permission is denied. Use visible instructions or controls as evidence of what the interface communicates.

## Figma

- Use the Figma connector's read tools on the linked frame and any related frames. Follow the connector's file-session instructions.
- Get a screenshot for the visual review. Read node metadata when it helps you point at the exact element.
- Describe a transition as tested only if you used it in the prototype. An unlinked frame is a designed state, not shipped behavior.
- If the file is too broad to find the screen, ask for a frame link. If access or tooling blocks you, use an export or screenshot if one is available.

## Running app URL

- Inspect the states the task passes through, including the failure path from the level you chose.
- Use test data for anything that sends messages, spends money or changes records. On a live system, stop before a side effect unless the user authorized it.
- When you start a local preview just for the review, stop it before you report.

## Several inputs

- Use them together, and attribute each observation to its source.
- Keep proposed design apart from shipped behavior. When a frame and the build differ, the difference matters only if it changes what the user can do or understand.
