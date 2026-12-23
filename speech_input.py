import sounddevice as sd
import speech_recognition as sr
from speech_output import speak
import numpy as np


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


def monitor_microphone():
    threshold = 0.015
    print("NOVA: Monitoring microphone...")
    with sd.InputStream(
        samplerate=16000,
        channels=1,
        dtype="float32"
    )as stream:

        while True:
            audio_chunk,over_flowed = stream.read(1024)
            volume = np.sqrt(np.mean(audio_chunk**2))

            if volume > threshold:
                print("Voice Detected!", volume)


if __name__ == "__main__":
    monitor_microphone()

