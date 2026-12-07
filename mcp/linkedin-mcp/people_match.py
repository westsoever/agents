"""Pure helpers for find_profiles: parse people-search cards, score them against a name and org hint."""

from __future__ import annotations

import re
import unicodedata
from typing import Any

# Words in a role/org line that say nothing about which organisation it is.
_STOP = set(
    """ceo cto cfo coo founder cofounder co-founder chairman board member head professor associate assistant senior
advisor adviser director department manager partner president vice chief officer lead leader the and of for at in og
university universitet research centre center section deputy investment investor tech engineer engineering expert
denmark danish copenhagen odense aarhus aalborg program programme institute group company with from who works
ex new""".split()
)
_DEGREE = r"• (?:1st|2nd|3rd\+)"


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.casefold())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.replace("ø", "o").replace("æ", "ae").replace("å", "a").replace("ß", "ss")


def _toks(s: str) -> list[str]:
    return re.findall(r"[a-z0-9\-]+", _norm(s))


def name_matches(wanted: str, card_name: str) -> bool:
    """First and last name token of *wanted* both appear in the card name."""
    a = [t for t in _toks(wanted) if len(t) > 1]
    b = set(_toks(card_name))
    return bool(a) and a[0] in b and a[-1] in b


def org_tokens(org_hint: str) -> set[str]:
    return {t for t in _toks(org_hint or "") if len(t) >= 4 and t not in _STOP}


def parse_cards(result: dict[str, Any]) -> list[dict[str, Any]]:
    """Pair each people-search result card with its profile URL, in page order."""
    text = (result.get("sections") or {}).get("search_results", "")
    refs = [
        r
        for r in (result.get("references") or {}).get("search_results", [])
        if r.get("kind") == "person"
    ]
    blocks = re.split(rf"\n\n(?=[^\n]+?\s*\n?\s*{_DEGREE}\n)", text)
    cards, ri = [], 0
    for block in blocks:
        m = re.match(rf"\s*(.+?)\s*\n?\s*{_DEGREE}", block)
        if not m:
            continue
        name = m.group(1).strip()
        url = None
        for j in range(ri, len(refs)):
            rt = refs[j].get("text", "").strip()
            if rt.startswith(name[:20]) or name.startswith(rt[:20]):
                url = refs[j]["url"]
                ri = j + 1
                break
        if url and url.startswith("/"):
            url = "https://www.linkedin.com" + url
        cards.append({"name": name, "url": url, "text": re.sub(r"\s+", " ", block).strip()})
    return cards


def rank(name: str, org_hint: str, cards: list[dict[str, Any]], top: int = 3) -> dict[str, Any]:
    """Keep cards whose name matches, rank by org-token hits, and label the outcome.

    status: confirmed (best has >=1 org hit and beats the runner-up), name_only (one name
    match, no org hit), ambiguous (several, no clear winner), none (no name match).
    """
    wanted = org_tokens(org_hint)
    seen: dict[str, dict[str, Any]] = {}
    for c in cards:
        if c.get("url") and c["url"] not in seen and name_matches(name, c["name"]):
            hits = sorted(wanted & set(_toks(c["text"])))
            seen[c["url"]] = {
                "name": c["name"],
                "url": c["url"],
                "card": c["text"][:200],
                "org_hits": hits,
            }
    ranked = sorted(seen.values(), key=lambda c: -len(c["org_hits"]))
    if not ranked:
        status = "none"
    elif ranked[0]["org_hits"] and (len(ranked) == 1 or len(ranked[0]["org_hits"]) > len(ranked[1]["org_hits"])):
        status = "confirmed"
    elif len(ranked) == 1:
        status = "name_only"
    else:
        status = "ambiguous"
    return {"name": name, "status": status, "candidates": ranked[:top]}
