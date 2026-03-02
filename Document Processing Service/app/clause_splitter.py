import re

def split_into_clauses(text: str) -> list[str]:
    """
    Robust clause splitter based on legal numbering patterns.
    Handles cases where clauses are NOT separated by newlines.
    """

    # Split BEFORE numbers like "1. ", "2. ", "10. "
    pattern = r"(?=\b\d+\.\s)"

    raw_clauses = re.split(pattern, text)
    clauses = [
        clause.strip()
        for clause in raw_clauses
        if len(clause.strip()) > 30
    ]

    return clauses