"""Unit tests for people_match (pure, no browser). Names are invented."""

from people_match import name_matches, org_tokens, parse_cards, rank

RESULT = {
    "sections": {
        "search_results": (
            "Jens Ørsted Kalk\n• 2nd\nCTO at Nordvind Robotics\nAarhus, Denmark\nConnect\n\n"
            "Jens Kalk\n• 3rd+\nBaker at Brødhuset\nOdense, Denmark\nMessage\n\n"
            "Mette Holm\n• 2nd\nDesigner\nCopenhagen\nConnect"
        )
    },
    "references": {
        "search_results": [
            {"kind": "person", "url": "/in/jens-kalk-1/", "text": "Jens Ørsted Kalk"},
            {"kind": "company", "url": "/company/x/", "text": "x"},
            {"kind": "person", "url": "/in/jens-kalk-2/", "text": "Jens Kalk"},
            {"kind": "person", "url": "/in/mette-holm/", "text": "Mette Holm"},
        ]
    },
}


def test_parse_cards_pairs_urls_in_order():
    cards = parse_cards(RESULT)
    assert [c["url"] for c in cards] == [
        "https://www.linkedin.com/in/jens-kalk-1/",
        "https://www.linkedin.com/in/jens-kalk-2/",
        "https://www.linkedin.com/in/mette-holm/",
    ]


def test_name_and_org_tokens():
    assert name_matches("Jens Kalk", "Jens Ørsted Kalk")
    assert not name_matches("Jens Kalk", "Jens Holm")
    assert org_tokens("CTO, Nordvind Robotics (Aarhus)") == {"nordvind", "robotics"}


def test_rank_confirms_org_match():
    out = rank("Jens Kalk", "CTO, Nordvind Robotics", parse_cards(RESULT))
    assert out["status"] == "confirmed"
    assert out["candidates"][0]["url"].endswith("/jens-kalk-1/")
    assert len(out["candidates"]) == 2


def test_rank_statuses_without_org():
    cards = parse_cards(RESULT)
    assert rank("Jens Kalk", "", cards)["status"] == "ambiguous"
    assert rank("Mette Holm", "", cards)["status"] == "name_only"
    assert rank("Nobody Here", "", cards)["status"] == "none"
    assert rank("Nobody Here", "", parse_cards({"sections": {"search_results": "No results found"}}))["status"] == "none"
