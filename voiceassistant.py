import webbrowser

def run_assistant():
    print("Type a command (e.g., open google, open youtube, open spotify, open chatgpt):")
    command = input(">>> ").lower()

    if "google" in command:
        webbrowser.open("https://www.google.com")
    elif "youtube" in command:
        webbrowser.open("https://www.youtube.com")
    elif "spotify" in command:
        webbrowser.open("https://open.spotify.com")
    elif "chatgpt" in command:
        webbrowser.open("https://chat.openai.com")
    else:
        print("Unknown command.")

run_assistant()