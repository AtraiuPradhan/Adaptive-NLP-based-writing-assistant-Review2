import sys
import traceback

def test():
    print("Testing Grammar...")
    try:
        from backend.grammar import correct_text
        print(correct_text("The report shows that revenue was down, so we needs to cut costs."))
    except Exception as e:
        print("Grammar failed:", e)

    print("Testing Context...")
    try:
        from backend.context import analyze_context
        print(analyze_context("hello", "hello world"))
    except Exception as e:
        print("Context failed:", e)

    print("Testing Domain...")
    try:
        from backend.domain import classify_domain
        print(classify_domain("hello world"))
    except Exception as e:
        print("Domain failed:", e)

test()
