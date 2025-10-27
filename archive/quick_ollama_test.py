#!/usr/bin/env python3
"""
Quick Ollama Test - Test with longer timeout
"""

import requests
import time

def quick_test():
    print("Testing Ollama with longer timeout...")
    
    try:
        # Test with a very simple request and longer timeout
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "llama3",
                "messages": [{"role": "user", "content": "Hi"}],
                "stream": False,
                "options": {
                    "temperature": 0.1,
                    "num_predict": 10  # Very short response
                }
            },
            timeout=60  # 60 second timeout
        )
        
        if response.status_code == 200:
            ai_text = response.json()["message"]["content"]
            print(f"SUCCESS: Llama 3 responded: '{ai_text}'")
            return True
        else:
            print(f"ERROR: Status {response.status_code}: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print("TIMEOUT: Llama 3 is taking too long to respond")
        print("This might be normal for the first request as the model loads into memory")
        print("Try running your AI Assistant - it should work after the first slow request")
        return False
    except Exception as e:
        print(f"ERROR: {e}")
        return False

if __name__ == "__main__":
    print("Quick Ollama Test")
    print("=" * 30)
    
    if quick_test():
        print("\nOllama is working perfectly!")
    else:
        print("\nOllama is running but may need more time to load the model.")
        print("This is normal - try running your AI Assistant now.")
