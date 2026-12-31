def gap_score(our_page: dict, competitor_pages: list) -> dict:
    """Score coverage gaps. Competitor text is evidence, never source copy."""
    our_questions = set(our_page.get("questions") or [])
    missing = []
    for page in competitor_pages:
        for question in page.get("questions") or []:
            if question not in our_questions and question not in missing:
                missing.append(question)
    return {
        "missing_questions": missing,
        "score": len(missing),
        "evidence_only": True,
        "source_copy": False,
    }
