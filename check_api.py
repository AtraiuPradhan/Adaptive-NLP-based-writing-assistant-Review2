import asyncio
from backend.main import analyze, AnalyzeRequest

def test():
    req = AnalyzeRequest(user_id="user_001", text="The experiment results was very interesting.")
    res = analyze(req)
    print("API Response Keys:")
    print(res.dict().keys())
    print("Corrections Applied:", res.corrections_applied)
    print("Domain:", res.domain)
    print("Style Avg Length:", res.style_profile.get("avg_sentence_length"))

if __name__ == "__main__":
    test()
