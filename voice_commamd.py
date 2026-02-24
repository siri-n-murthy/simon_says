import speech_recognition as sr

def recognize_speech():
    # Initialize the recognizer
    recognizer = sr.Recognizer()
    
    # List of valid commands
    valid_commands = ["start", "stop", "left", "right", "exit"]
    
    # Use the default microphone as the audio source
    with sr.Microphone() as source:
        print("Adjusting for ambient noise... (please wait)")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Listening for commands...")
        print(f"Valid commands are: {', '.join(valid_commands)}")
        print("Say 'exit' to quit the program.")
        
        while True:
            try:
                # Listen for audio input
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=2)
                
                # Recognize speech using Google Speech Recognition
                text = recognizer.recognize_google(audio).lower()
                print(f"You said: {text}")
                
                # Check if the recognized text is a valid command
                if text in valid_commands:
                    if text == "exit":
                        print("Exiting program...")
                        break
                    execute_command(text)
                else:
                    print("Command not recognized. Please try again.")
                    
            except sr.WaitTimeoutError:
                print("Listening timed out. Please speak again.")
            except sr.UnknownValueError:
                print("Could not understand audio. Please try again.")
            except sr.RequestError as e:
                print(f"Could not request results from Google Speech Recognition service; {e}")
            except KeyboardInterrupt:
                print("\nExiting program...")
                break

def execute_command(command):
    """Execute the appropriate action based on the command"""
    print(f"Executing command: {command.upper()}")
    
    # Add your actual command execution logic here
    if command == "start":
        # Code to handle start command
        pass
    elif command == "stop":
        # Code to handle stop command
        pass
    elif command == "left":
        # Code to handle left command
        pass
    elif command == "right":
        # Code to handle right command
        pass

if __name__ == "__main__":
    recognize_speech()