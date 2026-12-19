# Related notes for a new vault note

Every note you file in the vault's Library gets a `Related:` line with 2–3 `[[links]]` to existing notes, so it joins what the vault already knows and not only its Map. It goes on its own line directly after `Map:`. Used by `/cos-unbox`, `/research` and the clutch runner (2026-12-19; 999 of 1,996 notes had no incoming link, and 205 of 407 Library notes linked only their Map).

1. **Pick 2–4 search terms** from the note: its specific subject, names of people, orgs and tools. Not generic words ("AI", "posts", "research").
2. **Find candidates**, by title first (titles here are descriptive), then by content. Skip the note itself.

   ```bash
   find 02-Projects 03-Areas 04-Resources 05-Knowledge 06-Wiki -type f -name '*.md' \( -iname '*<term1>*' -o -iname '*<term2>*' \) -not -path '*/Tasks/*' -not -path '*/learned/*' -not -path '*/day_logs/*'
   for t in "<term1>" "<term2>" "<term3>"; do grep -rilwF --include='*.md' --exclude-dir={Tasks,day_logs,week_logs,daily_report,handoffs,learned} "$t" 02-Projects 03-Areas 04-Resources 05-Knowledge 06-Wiki; done | sort | uniq -c | sort -rn | head -15
   ```

   No Bash grep (clutch runner)? Read `07-Maps/Areas and Resources.md` and the project notes you already read, and take candidates from them.
3. **Keep a candidate only if it is clearly relevant**: it covers the same person, project, tool or question, or it answers, contradicts or extends this note's claim. Read its `title:` and `description:` first (`grep -m2 -E '^(title|description):' "<file>"`). Drop notes that only share a broad topic, hubs and Maps (`07-Maps/`, `Areas and Resources`), logs and the note itself.
4. **Check each link resolves.** The link is the file name without `.md`: `[[LinkedIn posting strategy]]`. If `find . -name "<name>.md" -not -path './08-Archive/*' -not -path './.claude/*'` returns more than one file, use the path form `[[folder/name|name]]`. Never link to an archived note, and never create a note so a link resolves.
5. **Write** `Related: [[A]], [[B]], [[C]]`. Aim for 2–3. If only one note is clearly relevant, write one; if none, leave the line out and say so in your report. Never pad with a link you are unsure of.
