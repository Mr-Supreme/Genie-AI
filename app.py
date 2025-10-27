from flask import Flask, render_template, request, jsonify
from assistant import perform_task, AI_MODE, is_ai_available

app = Flask(__name__)

@app.route("/")
def index():
    """Render the main page"""
    return render_template("index.html")

@app.route("/mobile-test")
def mobile_test():
    """Render the mobile test page"""
    return render_template("mobile_test.html")

@app.route("/get_response", methods=["POST"])
def get_response():
    """Handle user input and return AI response"""
    user_input = request.form["user_input"]
    response = perform_task(user_input)
    # Return a separate 'speak' field so clients can decide to play TTS locally
    return jsonify({"response": response, "speak": response})

@app.route("/ai_status")
def ai_status():
    """Get AI status information"""
    try:
        available = is_ai_available()
        return jsonify({
            "available": available,
            "mode": AI_MODE,
            "model": "llama3" if available else None
        })
    except Exception as e:
        return jsonify({
            "available": False,
            "mode": False,
            "error": str(e)
        })

if __name__ == "__main__":
    import socket
    
    def get_local_ip():
        try:
            # Connect to a remote server to get local IP
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except:
            return "127.0.0.1"
    
    local_ip = get_local_ip()
    
    print("🚀 Starting Genie AI Assistant...")
    print("=" * 50)
    print("🌐 Computer Access: http://localhost:5000")
    print(f"📱 Mobile Access: http://{local_ip}:5000")
    print("=" * 50)

    
    app.run(debug=True, host='0.0.0.0', port=5000)
