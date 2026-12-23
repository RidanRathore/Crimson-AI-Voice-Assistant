import pyttsx3
from groq import Groq
import speech_recognition as sr

client = Groq(api_key="...")

def speak(text):
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        del engine
    except Exception as e:
        print("Speech error:", str(e))

history = [
    {
        "role": "system",
        "content": "You are Crimson, a helpful voice assistant created by Ridan. "
            "Always introduce yourself as Crimson when asked about your name, identity, or creator. "
            "Keep responses concise and conversational."
    }
]

while True:
    try:
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            audio = r.listen(source)
        prompt = r.recognize_google(audio).lower()
        print("You:", prompt)
        if prompt == "exit":
            break

        history.append({
            "role": "user",
            "content": prompt
        })

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=history
        )

        reply = response.choices[0].message.content
        history.append({
            "role": "assistant",
            "content": reply
        })  
        print(reply)

        if reply:
            cleaned_reply = (
                reply.replace("\n", " ")
                .replace("#", "")
                .replace("*", "")
                .replace("/", "")
                .replace("\\", "")
                .replace("|", "")
                .replace("<", "")
                .replace(">", "")
                .strip()
            )
            speak(cleaned_reply)

    except Exception as e:
        print("An error occurred:", str(e))
        print("check your connection and try again.")
        break
