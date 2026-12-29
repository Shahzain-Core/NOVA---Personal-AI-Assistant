import queue
import sounddevice as sd
import speech_recognition as sr
from speech_output import stop_speaking
import numpy as np

recognizer = sr.Recognizer()
audio_queue = queue.Queue()
command_queue = queue.Queue()


SAMPLE_RATE = 16000
CHUNK_SIZE = 1024
THRESHOLD = 0.015
SILENCE_LIMIT = 0.8



def recognize_speech(audio_data):
    try:
       audio = sr.AudioData(audio_data,SAMPLE_RATE,2)

       text = recognizer.recognize_google(audio,language="en-US").lower()
       print("You:",text)
       return text.lower()
       
    except sr.UnknownValueError:
        print("I didn't understand that sir!")
        return None
    except sr.RequestError as e:
        print(f"Speech Recognition error {e}")
        return None




def microphone_worker():
    print("NOVA: Background Microphone Started!")

    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16",
        blocksize=CHUNK_SIZE
    )as stream:

        audio_buffer = []
        silence_count = 0
        voice_detected = False

        while True:
            audio_chunk, overflowed = stream.read(CHUNK_SIZE)
            volume = np.sqrt(np.mean(audio_chunk.astype(np.float32) ** 2)) / 32768

            if volume > THRESHOLD:

                if not voice_detected:
                    print("NOVA: Voice Detected!")

                    stop_speaking()

                    voice_detected = True

                silence_count = 0
            elif voice_detected:
                silence_count += 1

            if voice_detected:
                audio_buffer.append(audio_chunk.copy())

            if silence_count >= int(SILENCE_LIMIT * SAMPLE_RATE / CHUNK_SIZE):

                if audio_buffer:

                    audio_data = np.concatenate(audio_buffer).tobytes()

                    audio_queue.put(audio_data)

                audio_buffer = []
                silence_count = 0
                voice_detected = False

def recognition_worker():
    print("NOVA: Speech Recognition Work Started!")

    while True:
        audio_data = audio_queue.get()

        text = recognize_speech(audio_data)

        if text:
            print("NOVA: Understood!", text)
            command_queue.put(text)


    
















# def monitor_microphone():
#     threshold = 0.015
#     print("NOVA: Monitoring microphone...")
#     with sd.InputStream(
#         samplerate=16000,
#         channels=1,
#         dtype="float32"
#     )as stream:

#         voice_count = 0

#         while True:
#             audio_chunk, overflowed = stream.read(1024)

#             volume = np.sqrt(np.mean(audio_chunk ** 2))

#             if volume > threshold:
#                 voice_count += 1
#             else:
#                 voice_count = 0

#             if voice_count >= 3:
#                 print("Human Voice Detected!")
#                 stop_speaking()
#                 voice_count = 0

