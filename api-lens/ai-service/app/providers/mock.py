"""
A fake "LLM". No network, no cost, same answer every time.
It reads the facts from the prompt and writes an answer from them, so Java's checker can be built
and tested before any real AI is connected.
hallucinate=True deliberately invents a parameter and a 418 response so you can test that Java catches them.
"""
import json

FACTS_MARKER = "FACTS_JSON:\n"


class MockProvider:
    def __init__(self, hallucinate: bool = False) -> None:
        self.hallucinate = hallucinate

    def complete(self, system: str, user: str, max_tokens: int) -> str:
        facts = json.loads(user.split(FACTS_MARKER, 1)[1].split("\n\n", 1)[0])
        name = facts.get("summary") or f'{facts["method"]} {facts["path"]}'

        params = [
            {
                "name": p["name"],
                "location": p["in"],
                "explanation": f'The {p["in"]} parameter "{p["name"]}".',
                "sourcePointer": p["sourcePointer"],
            }
            for p in facts.get("parameters", [])
        ]
        responses = [
            {
                "statusCode": r["statusCode"],
                "explanation": r.get("description") or "Not specified in the OpenAPI document.",
                "sourcePointer": r["sourcePointer"],
            }
            for r in facts.get("responses", [])
        ]
        if self.hallucinate:
            params.append({"name": "debugMode", "location": "query", "explanation": "Invented.", "sourcePointer": None})
            responses.append({"statusCode": "418", "explanation": "Invented.", "sourcePointer": None})

        result = {
            "summary": name,
            "purposeExplanation": f'Documents the operation {facts["method"]} {facts["path"]}.',
            "parameterExplanations": params,
            "requestBodyExplanation": None,
            "responseExplanations": responses,
            "curlExplanation": f'Sends a {facts["method"]} request to {facts["path"]}.',
            "testSuggestions": [
                {
                    "title": "Call with valid input",
                    "rationale": "Basic happy-path check.",
                    "expectedOutcome": "A successful response as documented.",
                    "basis": "inferred",
                }
            ],
            "missingInformation": [],
            "unverifiedSuggestions": [],
        }
        return json.dumps(result)
