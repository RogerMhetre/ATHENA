from google import genai
import os
import time
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("Sending request...")

start = time.time()

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Say hello to ATHENA in one short sentence."
)

end = time.time()

print("Gemini response:")
print(response.text)
print(f"Time taken: {end - start:.2f} seconds")