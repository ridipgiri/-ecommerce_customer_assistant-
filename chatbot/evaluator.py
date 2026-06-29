def evaluate_response(response: str) -> dict:

    result = {
        "length_ok": len(response) > 20,
        "not_empty": response is not None and response.strip() != "",
        "no_hallucination_flag": "sorry" not in response.lower()
    }

    result["score"] = sum(result.values())
    return result