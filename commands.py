import webbrowser
import datetime
import subprocess
import psutil


from speech_output import speak
from ai_brain import ask_gemini


def execute_command(command):
    if "hello" in command:
        speak("Hello! Nice to hear from you sir")

    elif any(word in command for word in[
        "your name",
        "who are you",
    ]):
        speak("My name is NOVA your personal Assistant")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The current time is "+ current_time)

    elif "date" in command:
        current_date = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + current_date)

    elif "google" in command:
        speak("Opening Google sir!")
        webbrowser.open("https://www.google.com")

    elif any(word in command for word in[
            "launch notepad",
            "open notepad",
            "start notepad"
        ]):
        speak("Opening Notepad sir!")
        subprocess.Popen("notepad.exe")

    elif any(word in command for word in[
        "open calculator",
        "launch calculator",
        "start calculator",
        "use calculator"
    ]):
        speak("Opening calculator sir!")
        subprocess.Popen("calc.exe")

    elif any(word in command for word in[
                "launch file explorer",
                "launch explorer"
                "open file explorer",
                "open explorer"
            ]):
        speak("Opening file Explorer sir!")
        subprocess.Popen("explorer.exe")

    elif "open vs code".lower() in command or "open visual studio code".lower() in command:
        speak("Opening Visual Studio Code sir!")
        subprocess.Popen("code", shell=True)

    elif "cpu status" in command:
        stats = psutil.cpu_stats()
        cpu_stats = (f"Since startup, the CPU has done {stats.ctx_switches:,} context switches, "
        f"{stats.interrupts:,} hardware interrupts, and {stats.soft_interrupts:,} software interrupts.")
        speak(cpu_stats)

    elif "c drive" in command:
         disk_usage = get_disk_stats_speech("C:\\")
         speak(disk_usage)

    elif "d drive" in command:
             disk_usage = get_disk_stats_speech("D:\\")
             speak(disk_usage)

    elif "e drive" in command:
             disk_usage = get_disk_stats_speech("E:\\")
             speak(disk_usage)

    elif "ram usage" in command or "memory usage" in command:
         ram_usage = psutil.virtual_memory()
         speak(f"Your ram usage is {ram_usage.percent} percent. ")
        
        

    else:
        speak("let me think about that sir!")
        response = ask_gemini(command)
        speak(response)


def get_disk_stats_speech(path="/"):
            usage = psutil.disk_usage(path)
            gb = 10**9
            total_gb = usage.total / gb
            free_gb = usage.free / gb
            used_gb = usage.used / gb
            return(
                 f"your drive is {usage.percent:.0f} percent full: "
                 f"{used_gb:.1f} gigabytes is used,"
                 f"{free_gb:.1f} gigabytes free out {total_gb:.1f} gigabytes."

                 )


