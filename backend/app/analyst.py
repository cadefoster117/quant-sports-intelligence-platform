def generate_report(match, pred):
    return {
        "summary": f"{match} shows statistical edge",
        "insight": "Market vs model divergence detected",
        "confidence": pred["confidence"]
    }