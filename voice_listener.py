import speech_recognition as sr
from assistant import perform_task, speak
import threading
import time

class VoiceListener:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.mic = sr.Microphone()
        self.is_listening = False
        self.wake_word = "okay"
        
    def listen_for_wake_word(self):
        """Continuously listen for wake word"""
        print("🎤 AI Assistant Voice Listener Started")
        print("🔊 Listening for wake word 'Okay'...")
        print("💡 Say 'Okay' followed by your command")
        print("🛑 Press Ctrl+C to stop")
        
        with self.mic as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            
        while self.is_listening:
            try:
                with self.mic as source:
                    # Listen for audio with timeout
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=3)
                    
                try:
                    # Recognize speech
                    command = self.recognizer.recognize_google(audio).lower()
                    print(f"🎯 Heard: {command}")
                    
                    # Check for wake word
                    if self.wake_word in command:
                        print("✅ Wake word detected! Listening for command...")
                        speak("Yes, I am listening")
                        
                        # Listen for the actual command
                        with self.mic as source:
                            audio_command = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                            
                        try:
                            query = self.recognizer.recognize_google(audio_command)
                            print(f"🎤 You said: {query}")
                            
                            # Process the command
                            response = perform_task(query)
                            print(f"🤖 AI: {response}")
                            
                        except sr.UnknownValueError:
                            print("❌ Could not understand the command")
                            speak("Sorry, I couldn't understand that")
                        except sr.RequestError as e:
                            print(f"❌ Speech recognition error: {e}")
                            speak("Sorry, there was an error with speech recognition")
                            
                except sr.UnknownValueError:
                    # No speech detected, continue listening
                    pass
                except sr.RequestError as e:
                    print(f"❌ Network error: {e}")
                    time.sleep(1)
                    
            except sr.WaitTimeoutError:
                # Timeout waiting for speech, continue listening
                pass
            except KeyboardInterrupt:
                print("\n🛑 Stopping voice listener...")
                break
            except Exception as e:
                print(f"❌ Unexpected error: {e}")
                time.sleep(1)
    
    def start_listening(self):
        """Start the voice listener in a separate thread"""
        self.is_listening = True
        listener_thread = threading.Thread(target=self.listen_for_wake_word)
        listener_thread.daemon = True
        listener_thread.start()
        return listener_thread
    
    def stop_listening(self):
        """Stop the voice listener"""
        self.is_listening = False
        print("🛑 Voice listener stopped")

def main():
    """Main function to run the voice listener"""
    print("🚀 Starting AI Assistant Voice Listener")
    print("=" * 50)
    
    # Initialize voice listener
    voice_listener = VoiceListener()
    
    try:
        # Start listening
        listener_thread = voice_listener.start_listening()
        
        # Keep the main thread alive
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n🛑 Shutting down...")
        voice_listener.stop_listening()
    except Exception as e:
        print(f"❌ Error: {e}")
        voice_listener.stop_listening()

if __name__ == "__main__":
    main()
