#!/usr/bin/env python3
"""
Simple Ollama Test - No emojis for Windows compatibility
"""

import requests
import json

def test_ollama():
    print("Testing Ollama connection...")
    
    # Test 1: Check if Ollama server is running
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("SUCCESS: Ollama server is running!")
            
            # Test 2: Check available models
            models = response.json().get("models", [])
            model_names = [model.get("name", "unknown") for model in models]
            print(f"Available models: {model_names}")
            
            # Test 3: Check if Llama 3 is available
            llama3_available = any("llama3" in name for name in model_names)
            if llama3_available:
                print("SUCCESS: Llama 3 model is available!")
                
                # Test 4: Try a simple request
                try:
                    test_response = requests.post(
                        "http://localhost:11434/api/chat",
                        json={
                            "model": "llama3",
                            "messages": [{"role": "user", "content": "Say hello"}],
                            "stream": False
                        },
                        timeout=30
                    )
                    
                    if test_response.status_code == 200:
                        ai_text = test_response.json()["message"]["content"]
                        print(f"SUCCESS: Llama 3 responded: {ai_text}")
                        print("\nOllama is working perfectly!")
                        return True
                    else:
                        print(f"ERROR: Llama 3 request failed with status {test_response.status_code}")
                        return False
                        
                except Exception as e:
                    print(f"ERROR: Failed to get response from Llama 3: {e}")
                    return False
            else:
                print("ERROR: Llama 3 model not found!")
                print("Install it with: ollama pull llama3")
                return False
        else:
            print(f"ERROR: Ollama server returned status {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to Ollama server")
        print("Start Ollama with: ollama serve")
        return False
    except Exception as e:
        print(f"ERROR: {e}")
        return False

if __name__ == "__main__":
    print("Ollama Test Starting...")
    print("=" * 40)
    
    if test_ollama():
        print("\nRESULT: Ollama is working! You can run your AI Assistant.")
    else:
        print("\nRESULT: Ollama needs to be set up. Check the errors above.")
