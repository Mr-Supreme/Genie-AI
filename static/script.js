// DOM elements
const chatForm = document.getElementById('chatForm');
const userInput = document.getElementById('userInput');
const chatMessages = document.getElementById('chatMessages');
const voiceBtn = document.getElementById('voiceBtn');
const clearBtn = document.getElementById('clearBtn');

// Voice recognition
let recognition;
let isListening = false;

// Initialize voice recognition
function initVoiceRecognition() {
    console.log('Initializing voice recognition...');
    
    if ('webkitSpeechRecognition' in window) {
        recognition = new webkitSpeechRecognition();
        console.log('Using webkitSpeechRecognition');
    } else if ('SpeechRecognition' in window) {
        recognition = new SpeechRecognition();
        console.log('Using SpeechRecognition');
    } else {
        console.log('Speech recognition not supported');
        voiceBtn.style.display = 'none';
        addMessage('Voice input not supported in this browser. Please use text input.', false);
        return;
    }

    recognition.continuous = false;
    recognition.interimResults = false;
    recognition.lang = 'en-US';

    recognition.onstart = function() {
        console.log('Voice recognition started');
        isListening = true;
        voiceBtn.classList.add('listening');
        voiceBtn.innerHTML = '<i class="fas fa-stop"></i><span>Stop Listening</span>';
        addMessage('🎤 Listening... Speak now!', false);
    };

    recognition.onresult = function(event) {
        console.log('Voice recognition result:', event);
        const transcript = event.results[0][0].transcript;
        console.log('Transcript:', transcript);

        // Immediately show the user's spoken message in the chat
        addMessage(transcript, true);

        // Send the transcript to the server using the new overload
        sendMessage(transcript);
    };

    recognition.onend = function() {
        console.log('Voice recognition ended');
        isListening = false;
        voiceBtn.classList.remove('listening');
        voiceBtn.innerHTML = '<i class="fas fa-microphone"></i><span>Voice Input</span>';
    };

    recognition.onerror = function(event) {
        console.error('Speech recognition error:', event.error);
        isListening = false;
        voiceBtn.classList.remove('listening');
        voiceBtn.innerHTML = '<i class="fas fa-microphone"></i><span>Voice Input</span>';
        
        let errorMessage = 'Voice recognition error: ';
        switch(event.error) {
            case 'not-allowed':
                errorMessage += 'Microphone access denied. Please allow microphone access and try again.';
                break;
            case 'no-speech':
                errorMessage += 'No speech detected. Please try again.';
                break;
            case 'network':
                errorMessage += 'Network error. Please check your internet connection.';
                break;
            default:
                errorMessage += event.error;
        }
        addMessage(errorMessage, false);
    };
}

// Add message to chat
function addMessage(content, isUser = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isUser ? 'user-message' : 'ai-message'}`;
    
    const messageContent = document.createElement('div');
    messageContent.className = 'message-content';
    
    if (isUser) {
        messageContent.innerHTML = `<i class="fas fa-user"></i><span>${content}</span>`;
    } else {
        messageContent.innerHTML = `<i class="fas fa-robot"></i><span>${content}</span>`;
    }
    
    messageDiv.appendChild(messageContent);
    chatMessages.appendChild(messageDiv);
    // add animation class
    messageDiv.classList.add('message-enter');
    // remove animation class after it ends so reusing works
    messageDiv.addEventListener('animationend', () => messageDiv.classList.remove('message-enter'));
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Send message to server (accepts optional message parameter for voice input)
async function sendMessage(passedMessage = null) {
    const message = (passedMessage !== null) ? String(passedMessage).trim() : userInput.value.trim();
    if (!message) return;

    // If message was typed (not passed from voice), show it in chat and clear input
    if (passedMessage === null) {
        addMessage(message, true);
        userInput.value = '';
    }

    try {
        const formData = new FormData();
        formData.append('user_input', message);

        const response = await fetch('/get_response', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();
        console.log('Server response payload:', data);

        // Prefer `response`, but fall back to `speak` or a safe placeholder
        const aiText = (data && typeof data.response === 'string' && data.response.trim().length > 0)
            ? data.response
            : (data && typeof data.speak === 'string' && data.speak.trim().length > 0)
                ? data.speak
                : '[no text response from assistant]';

        // Add AI response to chat (always)
        addMessage(aiText, false);

        // If response contains a time (e.g., "The time is 02:15 PM" or 14:15), also show a highlighted banner
        try {
            const timeRegex = /(\b\d{1,2}:\d{2}\s?(?:AM|PM|am|pm)?\b)|(\b\d{2}:\d{2}\b)/;
            const inFutureRegex = /in\s+\d+\s+minutes|in\s+\d+\s+hours|after\s+\d+\s+minutes|after\s+\d+\s+hours/i;
            if (timeRegex.test(aiText) || inFutureRegex.test(aiText)) {
                showTimeBanner(aiText);
            }
        } catch (err) {
            console.error('Time banner error:', err);
        }

        // Speak response on the client using Web Speech API (if available)
        try {
            const speakText = (data && data.speak) ? data.speak : aiText;
            clientSpeak(speakText);
        } catch (err) {
            console.error('Client TTS error:', err);
        }
    } catch (error) {
        console.error('Error:', error);
        addMessage('Sorry, there was an error processing your request.', false);
    }
}

// Client-side TTS using Web Speech API
function clientSpeak(text) {
    if (!text || typeof text !== 'string') return;
    if ('speechSynthesis' in window) {
        try {
            // Cancel any ongoing utterances
            window.speechSynthesis.cancel();
            const utter = new SpeechSynthesisUtterance(text);
            // Optional: choose a default voice or language
            utter.lang = 'en-US';
            // Slight volume and rate adjustments for clarity
            utter.rate = 1.0;
            utter.volume = 1.0;
            window.speechSynthesis.speak(utter);
        } catch (e) {
            console.error('speechSynthesis error:', e);
        }
    } else {
        console.log('Browser does not support speechSynthesis API.');
    }
}

// Toggle voice recognition
function toggleVoiceRecognition() {
    console.log('Voice button clicked');
    console.log('Recognition object:', recognition);
    console.log('Is listening:', isListening);
    
    if (!recognition) {
        console.log('No recognition object available');
        addMessage('Voice recognition not available in this browser.', false);
        return;
    }

    if (isListening) {
        console.log('Stopping recognition');
        recognition.stop();
    } else {
        console.log('Starting recognition...');
        
        // Simple approach - just try to start recognition
        try {
            recognition.start();
            console.log('Recognition start() called successfully');
        } catch (error) {
            console.error('Error starting recognition:', error);
            addMessage(`Error starting voice recognition: ${error.message}`, false);
        }
    }
}

// Clear chat
function clearChat() {
    chatMessages.innerHTML = `
        <div class="message ai-message">
            <div class="message-content">
                <i class="fas fa-robot"></i>
                <span>Hello! I'm your AI Assistant. How can I help you today?</span>
            </div>
        </div>
    `;
}

// Event listeners
chatForm.addEventListener('submit', function(e) {
    e.preventDefault();
    sendMessage();
});

voiceBtn.addEventListener('click', toggleVoiceRecognition);
clearBtn.addEventListener('click', clearChat);

// Check AI status
async function checkAIStatus() {
    try {
        const response = await fetch('/ai_status');
        const data = await response.json();
        updateAIStatus(data);
    } catch (error) {
        console.error('Error checking AI status:', error);
        updateAIStatus({ available: false, mode: false, error: 'Connection error' });
    }
}

// Update AI status indicator
function updateAIStatus(status) {
    const indicator = document.getElementById('aiIndicator');
    const statusShort = document.getElementById('statusShort');
    
    if (status.error) {
        indicator.textContent = '🤖 AI Mode: Error - ' + status.error;
        indicator.className = 'ai-indicator error';
        if (statusShort) statusShort.textContent = 'AI Error';
    } else if (status.available && status.mode) {
        indicator.textContent = '🤖 AI Mode: Enabled (Llama 3)';
        indicator.className = 'ai-indicator enabled';
        if (statusShort) statusShort.textContent = 'AI Ready';
    } else if (status.available && !status.mode) {
        indicator.textContent = '🤖 AI Mode: Available but Disabled';
        indicator.className = 'ai-indicator disabled';
        if (statusShort) statusShort.textContent = 'AI Available';
    } else {
        indicator.textContent = '🤖 AI Mode: Not Available';
        indicator.className = 'ai-indicator error';
        if (statusShort) statusShort.textContent = 'AI Offline';
    }
}

// Initialize voice recognition when page loads
document.addEventListener('DOMContentLoaded', function() {
    console.log('Page loaded, initializing...');
    console.log('Browser info:', navigator.userAgent);
    console.log('HTTPS:', location.protocol === 'https:');
    console.log('WebkitSpeechRecognition available:', 'webkitSpeechRecognition' in window);
    console.log('SpeechRecognition available:', 'SpeechRecognition' in window);
    
    initVoiceRecognition();
    
    // Check AI status
    checkAIStatus();
    
    // Focus on input field
    userInput.focus();
    
    // Add some example commands
    setTimeout(() => {
        addMessage('Try saying: "What time is it?", "Tell me a joke", "How are you?", or "Open YouTube"', false);
    }, 2000);
    
    // Check if voice recognition is available
    if (recognition) {
        addMessage('🎤 Voice input is ready! Click the microphone button to speak.', false);
    } else {
        addMessage('⚠️ Voice input not supported. Please use text input.', false);
    }

    // Initialize theme switcher
    initTheme();
});

// Handle Enter key in input field
userInput.addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        sendMessage();
    }
});

// Theme handling
function applyTheme(theme) {
    const body = document.body;
    const btn = document.getElementById('themeToggle');
    if (theme === 'light') {
        body.classList.add('light-theme');
        if (btn) btn.innerHTML = '<i class="fas fa-sun"></i>';
    } else {
        body.classList.remove('light-theme');
        if (btn) btn.innerHTML = '<i class="fas fa-moon"></i>';
    }
    try { localStorage.setItem('theme', theme); } catch (e) { /* ignore */ }
}

function initTheme() {
    const saved = (localStorage.getItem('theme') || (window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark'));
    applyTheme(saved);
    const btn = document.getElementById('themeToggle');
    if (btn) btn.addEventListener('click', function() {
        const isLight = document.body.classList.contains('light-theme');
        applyTheme(isLight ? 'dark' : 'light');
    });
}

// Add typing indicator
function showTypingIndicator() {
    const typingDiv = document.createElement('div');
    typingDiv.className = 'message ai-message';
    typingDiv.id = 'typing-indicator';
    typingDiv.innerHTML = `
        <div class="message-content">
            <i class="fas fa-robot"></i>
            <span>AI is typing...</span>
        </div>
    `;
    chatMessages.appendChild(typingDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Show a highlighted banner for time responses
function showTimeBanner(text) {
    const banner = document.createElement('div');
    banner.className = 'time-banner';
    banner.innerHTML = `<i class="fas fa-clock"></i><span>${text}</span>`;

    // Insert banner at top of chat container (below header)
    const chatContainer = document.querySelector('.chat-container');
    if (chatContainer) {
        // Remove existing banner if present
        const existing = document.querySelector('.time-banner');
        if (existing) existing.remove();

        chatContainer.insertBefore(banner, chatContainer.firstChild);

        // Auto-remove after 8 seconds
        setTimeout(() => { banner.remove(); }, 8000);
    }
}

// Remove typing indicator
function hideTypingIndicator() {
    const typingIndicator = document.getElementById('typing-indicator');
    if (typingIndicator) {
        typingIndicator.remove();
    }
}
