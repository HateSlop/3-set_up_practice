import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")

if api_key:
    print(f"My API Key is: {api_key}")
else:
    print("환경 변수 못찾음")