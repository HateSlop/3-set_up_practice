# python 기준

import os
from dotenv import load_dotenv
from openai import OpenAI

# .env 파일 로드

load_dotenv()

# 환경 변수 불러오기

openai_api_key = os.getenv("OPENAI_API_KEY")

print(openai_api_key)

# API를 사용해 봅시다.

client = OpenAI()
completion = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role":"user", "content":"서강대학교에 대해 설명해줘."}
    ]
)

response = completion.choices[0].message.content
print(response)