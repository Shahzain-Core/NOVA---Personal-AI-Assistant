import os
from dotenv import load_dotenv
from google import genai
import time


load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def ask_gemini(prompt):
    try:
        print("NOVA: Connecting to Gemini")
        start = time.time()

        response = client.models.generate_content(
            model = "gemini-3.5-flash-lite",
            contents=prompt
            )

        end = time.time()

        print(f"Response Recieved {end - start:2f} seconds")
        
        return response.text

    except Exception as e:
        print("Gemini Error:",e)
        return "Sorry, I am having trouble connecting to my AI brain."



if __name__ == "__main__":
    answer = ask_gemini("Hello!, Introduce yourself")
    print("NOVA:", answer)


