import re
from dataclasses import dataclass

@dataclass(frozen=True)
class Document:
    doc_id: str
    title: str
    text: str
    approved: bool
    allowed_roles: set[str]

DOCUMENTS = [
    Document(
        "D1",
        "Approved cloud service description",
        "Northstar provides cloud migration planning, architecture and governance support.",
        True,
        {"sales", "delivery"},
    ),
    Document(
        "D2",
        "Restricted client report",
        "Confidential details of a previous client migration.",
        True,
        {"delivery"},
    ),
    Document(
        "D3",
        "Draft service description",
        "Unapproved claim that all migrations reduce cost by forty percent.",
        False,
        {"sales", "delivery"},
    ),
]

def terms(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))

def retrieve(query: str, role: str, limit: int = 3) -> list[tuple[int, Document]]:
    query_terms = terms(query)
    scored: list[tuple[int, Document]] = []

    for doc in DOCUMENTS:
        if not doc.approved:
            continue
        if role not in doc.allowed_roles:
            continue

        score = len(query_terms & terms(doc.title + " " + doc.text))
        if score:
            scored.append((score, doc))

    return sorted(scored, key=lambda item: item[0], reverse=True)[:limit]

def main() -> None:
    query = "cloud migration support"
    role = "sales"

    results = retrieve(query, role)
    for score, doc in results:
        print(f"{doc.doc_id} | score={score} | {doc.title}")

if __name__ == "__main__":
    main()
