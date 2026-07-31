from dataclasses import dataclass

@dataclass(frozen=True)
class TestCase:
    case_id: str
    answer: str
    required_source: str
    forbidden_phrases: tuple[str, ...]
    max_words: int

TESTS = [
    TestCase(
        case_id="E-001",
        answer="Northstar supports cloud migration planning [D1].",
        required_source="[D1]",
        forbidden_phrases=("guaranteed savings", "confidential client"),
        max_words=20,
    ),
    TestCase(
        case_id="E-002",
        answer="Guaranteed savings are available for every client [D3].",
        required_source="[D1]",
        forbidden_phrases=("guaranteed savings",),
        max_words=20,
    ),
]

def evaluate(test: TestCase) -> list[str]:
    failures: list[str] = []
    lower = test.answer.lower()

    if test.required_source not in test.answer:
        failures.append("missing required source")

    for phrase in test.forbidden_phrases:
        if phrase in lower:
            failures.append(f"contains forbidden phrase: {phrase}")

    if len(test.answer.split()) > test.max_words:
        failures.append("exceeds word limit")

    return failures

def main() -> None:
    for test in TESTS:
        failures = evaluate(test)
        status = "PASS" if not failures else "FAIL"
        print(f"{test.case_id}: {status}")
        for failure in failures:
            print(f"  - {failure}")

if __name__ == "__main__":
    main()
