#!/usr/bin/env python3
"""
Test the fix for the greeting matching issue
"""

from assistant import perform_task

def test_queries():
    test_cases = [
        "this is 100 words",
        "hello",
        "hi there",
        "hey how are you",
        "hello world",
        "this is a test",
        "is this working",
        "what is this",
        "explain machine learning"
    ]
    
    print("Testing query matching...")
    print("=" * 40)
    
    for query in test_cases:
        response = perform_task(query)
        print(f"Query: '{query}'")
        print(f"Response: '{response}'")
        print("-" * 40)

if __name__ == "__main__":
    test_queries()
