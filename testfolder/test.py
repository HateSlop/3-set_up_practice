# python 기준

import os
from dotenv import load_dotenv

# .env 파일 로드

load_dotenv(dotenv_path="C:/Users/yunji/Desktop/my_project/3-set_up_practice/.env")

# 환경 변수 불러오기

api_key = os.getenv("API_KEY")
print("My API Key is:",api_key)