import sounddevice as sd
import speech_recognition as sr
from speech_output import speak


recognizer = sr.Recognizer()


def listen():
    print("Nova: listening...")

    try:
        audio_data = sd.rec(
                int(5 * 16000),
                samplerate=16000,
                channels=1,
                dtype="int16"
        )

        sd.wait()

        audio_bytes = audio_data.tobytes()

        audio = sr.AudioData(audio_bytes,16000,2)

        print("NOVA: Processing...")

        text = recognizer.recognize_google(audio,language="en-US").lower()
        print("You:",text)
        return text.lower()

    except sr.UnknownValueError:
        speak("I didn't understand that sir!")


