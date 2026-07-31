import json
from typing import Any

REQUIRED_FIELDS = {"summary", "risk_level", "recommended_action"}
ALLOWED_RISK_LEVELS = {"low", "medium", "high"}
ALLOWED_ACTIONS = {"request_more_information", "route_to_human", "continue"}

def validate_response(payload: dict[str, Any]) -> list[str]:
    errors: list[str] = []

    missing = REQUIRED_FIELDS - payload.keys()
    if missing:
        errors.append(f"Missing fields: {sorted(missing)}")

    if payload.get("risk_level") not in ALLOWED_RISK_LEVELS:
        errors.append("Invalid risk_level")

    if payload.get("recommended_action") not in ALLOWED_ACTIONS:
        errors.append("Invalid recommended_action")

    if not isinstance(payload.get("summary"), str) or not payload.get("summary", "").strip():
        errors.append("summary must be a non-empty string")

    return errors

def main() -> None:
    raw_response = """
    {
      "summary": "The request lacks enough evidence for an automated decision.",
      "risk_level": "medium",
      "recommended_action": "route_to_human"
    }
    """

    try:
        payload = json.loads(raw_response)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON: {exc}") from exc

    errors = validate_response(payload)
    if errors:
        print("Rejected")
        for error in errors:
            print(f"- {error}")
    else:
        print("Accepted")
        print(json.dumps(payload, indent=2))

if __name__ == "__main__":
    main()
