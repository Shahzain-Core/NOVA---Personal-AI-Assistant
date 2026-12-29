from speech_output import speak
from speech_input import microphone_worker,recognition_worker, command_queue
from commands import execute_command
import threading


threading.Thread(
    target=speak,
    args=("Hello I am NOVA sir",),
    daemon=True
).start()

threading.Thread(
    target=microphone_worker,
    daemon=True
).start()

threading.Thread(
    target=recognition_worker,
    daemon=True
).start()



# speak()
while True:
    user_text = command_queue.get()

    if user_text:
        execute_command(user_text)

