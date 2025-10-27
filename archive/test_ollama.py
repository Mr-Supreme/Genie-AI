#!/usr/bin/env python3
"""
Quick Ollama Test Script
Tests if Ollama is running and Llama 3 is available
"""

import requests
import json
import time

def test_ollama_connection():
    """Test if Ollama server is running"""
    print("🔍 Testing Ollama connection...")
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("✅ Ollama server is running!")
            return True
        else:
            print(f"❌ Ollama server returned status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Ollama server")
        print("💡 Make sure Ollama is running: ollama serve")
        return False
    except Exception as e:
        print(f"❌ Error connecting to Ollama: {e}")
        return False

def test_llama3_availability():
    """Test if Llama 3 model is available"""
    print("🔍 Checking for Llama 3 model...")
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            models = response.json().get("models", [])
            print(f"📋 Available models: {[model.get('name', 'unknown') for model in models]}")
            
            llama3_available = any("llama3" in model.get("name", "") for model in models)
            if llama3_available:
                print("✅ Llama 3 model is available!")
                return True
            else:
                print("❌ Llama 3 model not found")
                print("💡 Install it with: ollama pull llama3")
                return False
        else:
            print(f"❌ Failed to get models: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error checking models: {e}")
        return False

def test_llama3_response():
    """Test if Llama 3 can generate responses"""
    print("🧪 Testing Llama 3 response generation...")
    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "llama3",
                "messages": [
                    {"role": "user", "content": "Say 'Hello from Llama 3!' in exactly those words."}
                ],
                "stream": False,
                "options": {
                    "temperature": 0.1,
                    "num_predict": 50
                }
            },
            timeout=30
        )
        
        if response.status_code == 200:
            ai_response = response.json()["message"]["content"].strip()
            print(f"✅ Llama 3 responded: '{ai_response}'")
            return True
        else:
            print(f"❌ Llama 3 request failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print("❌ Llama 3 request timed out (this might be normal for first request)")
        return False
    except Exception as e:
        print(f"❌ Error testing Llama 3: {e}")
        return False

def main():
    """Run all Ollama tests"""
    print("🔮 Genie AI Assistant - Ollama Test")
    print("=" * 50)
    
    # Test 1: Connection
    connection_ok = test_ollama_connection()
    if not connection_ok:
        print("\n❌ Ollama is not working. Please start it first:")
        print("   ollama serve")
        return False
    
    print()
    
    # Test 2: Model availability
    model_ok = test_llama3_availability()
    if not model_ok:
        print("\n❌ Llama 3 is not available. Please install it:")
        print("   ollama pull llama3")
        return False
    
    print()
    
    # Test 3: Response generation
    response_ok = test_llama3_response()
    if not response_ok:
        print("\n⚠️ Llama 3 is installed but not responding properly")
        print("💡 Try restarting Ollama: ollama serve")
        return False
    
    print("\n🎉 All tests passed! Ollama is working perfectly!")
    print("🚀 Your Genie AI Assistant should work with AI responses now!")
    return True

if __name__ == "__main__":
    success = main()
    if success:
        print("\n✅ Ollama is working! You can now run: python app.py")
    else:
        print("\n❌ Ollama needs to be set up. Check the messages above for instructions.")
