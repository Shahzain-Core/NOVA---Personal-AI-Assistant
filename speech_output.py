import pyttsx3

is_speaking = False
current_engine = None


def speak(text):
    global is_speaking,current_engine

    engine = pyttsx3.init()
    current_engine = engine

    engine.setProperty("rate",170)
    engine.setProperty("volume",1.0)

    voices = engine.getProperty("voices")


    engine.setProperty("voice",voices[0].id)
    is_speaking = True

    try:
        print("NOVA speaking:",text)
        engine.say(text)
        engine.runAndWait()
    finally:
        is_speaking = False
        current_engine = None

def stop_speaking():
    global current_engine
    if current_engine is not None:
        current_engine.stop()


if __name__ == "__main__":
    import threading
    import time

    speech_thread = threading.Thread(
        target=speak,
        args=("Hello sir! I am NOVA. I am testing my interruption system. I will keep speaking until you stop me.",)
    )

    speech_thread.start()

    time.sleep(2)

    stop_speaking()

    speech_thread.join()

    print("Speech test finished!")