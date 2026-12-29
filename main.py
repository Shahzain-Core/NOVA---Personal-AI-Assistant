from speech_output import speak
from speech_input import listen
from commands import execute_command
import threading


threading.Thread(
    target=speak,
    args=("Hello I am NOVA sir",),
    daemon=True
).start()



# speak()
while True:

    user_text = listen()
    if user_text:
        execute_command(user_text)


