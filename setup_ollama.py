#!/usr/bin/env python3
"""
Ollama Setup Script for Genie AI Assistant
This script helps set up Ollama with Llama 3 for the AI Assistant
"""

import subprocess
import sys
import requests
import time
import os

def run_command(command, description):
    """Run a command and return success status"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description} completed successfully")
            return True
        else:
            print(f"❌ {description} failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ {description} failed: {e}")
        return False

def check_ollama_installed():
    """Check if Ollama is installed"""
    try:
        result = subprocess.run(["ollama", "--version"], capture_output=True, text=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False

def check_ollama_running():
    """Check if Ollama server is running"""
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        return response.status_code == 200
    except:
        return False

def install_ollama():
    """Install Ollama"""
    print("📥 Installing Ollama...")
    
    if sys.platform == "win32":
        # Windows installation
        print("🪟 Detected Windows. Please install Ollama manually:")
        print("1. Go to https://ollama.ai/download")
        print("2. Download and install Ollama for Windows")
        print("3. Run this script again after installation")
        return False
    elif sys.platform == "darwin":
        # macOS installation
        return run_command("curl -fsSL https://ollama.ai/install.sh | sh", "Installing Ollama on macOS")
    else:
        # Linux installation
        return run_command("curl -fsSL https://ollama.ai/install.sh | sh", "Installing Ollama on Linux")

def start_ollama():
    """Start Ollama server"""
    print("🚀 Starting Ollama server...")
    
    if sys.platform == "win32":
        print("🪟 On Windows, please start Ollama manually:")
        print("1. Open Ollama application")
        print("2. Or run 'ollama serve' in command prompt")
        return False
    else:
        # Start Ollama in background
        try:
            subprocess.Popen(["ollama", "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(3)  # Wait for server to start
            return check_ollama_running()
        except Exception as e:
            print(f"❌ Failed to start Ollama: {e}")
            return False

def install_llama3():
    """Install Llama 3 model"""
    print("📦 Installing Llama 3 model...")
    print("⚠️ This may take several minutes and requires significant disk space (~4GB)")
    
    return run_command("ollama pull llama3", "Installing Llama 3 model")

def test_ollama():
    """Test Ollama with a simple query"""
    print("🧪 Testing Ollama integration...")
    
    try:
        import requests
        
        # Test with a simple query using direct API
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "llama3",
                "messages": [
                    {"role": "user", "content": "Hello, say hi back!"}
                ],
                "stream": False
            },
            timeout=30
        )
        
        if response.status_code == 200:
            ai_response = response.json()["message"]["content"]
            print(f"✅ Ollama test successful!")
            print(f"🤖 AI Response: {ai_response}")
            return True
        else:
            print(f"❌ Ollama test failed: HTTP {response.status_code}")
            return False
        
    except Exception as e:
        print(f"❌ Ollama test failed: {e}")
        return False

def main():
    """Main setup function"""
    print("🔮 Genie AI Assistant - Ollama Setup")
    print("=" * 50)
    
    # Check if Ollama is installed
    if not check_ollama_installed():
        print("❌ Ollama is not installed")
        if not install_ollama():
            print("❌ Setup failed. Please install Ollama manually and try again.")
            return False
    else:
        print("✅ Ollama is already installed")
    
    # Check if Ollama is running
    if not check_ollama_running():
        print("❌ Ollama server is not running")
        if not start_ollama():
            print("❌ Failed to start Ollama. Please start it manually and try again.")
            return False
    else:
        print("✅ Ollama server is running")
    
    # Check if Llama 3 is installed
    try:
        import requests
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            models = response.json().get("models", [])
            llama3_installed = any('llama3' in model.get('name', '') for model in models)
            
            if not llama3_installed:
                print("❌ Llama 3 model is not installed")
                if not install_llama3():
                    print("❌ Failed to install Llama 3. Please try manually: ollama pull llama3")
                    return False
            else:
                print("✅ Llama 3 model is already installed")
        else:
            print("❌ Could not check models")
            return False
    except Exception as e:
        print(f"❌ Error checking models: {e}")
        return False
    
    # Test the setup
    if test_ollama():
        print("\n🎉 Setup completed successfully!")
        print("🚀 You can now run your Genie AI Assistant with AI capabilities!")
        print("💡 Run: python app.py")
        return True
    else:
        print("\n❌ Setup completed but testing failed.")
        print("💡 Try running the assistant anyway - it might work!")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
