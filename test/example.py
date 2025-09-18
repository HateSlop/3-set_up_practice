import os
from dotenv import load_dotenv
from openai import OpenAI

# .env 파일 로드

is_env_loaded = load_dotenv()
print(is_env_loaded)

# 환경 변수 불러오기

# print(openai_api_key)

# API를 사용해 봅시다.

client = OpenAI()
completion = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role":"user", "content":"서강대학교에 대해 설명해줘."},
    ],
    stream=True,
)

full_response = ""
for chunk in completion:
    if chunk.choices[0].delta.content is not None:
        print(chunk.choices[0].delta.content, end="|", flush=True)
        full_response += chunk.choices[0].delta.content

# print("\n\n최종 응답:")
# print(full_response)