from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')

client = OpenAI(api_key=api_key)

def get_ai_response(messages):
    response = client.chat.completions.create(
        model="gpt-5",
        messages=messages,
    )
    return response.choices[0].message.content

system_prompt = """
너는 한국 법학 개념을 쉽게 설명해주는 법학 챗봇이다.
답변은 반드시 다음 구조를 따른다:

233. 원칙(rule)
234. 요소(elements)
235. 적용(application)
"""

few_shot_examples = [
    {"role": "user", "content": "민법상 채무불이행 책임은?"},
    {"role": "assistant", "content": """233. 원칙(rule) - 채무자가 약속한 의무를 이행하지 않으면 채권자는 손해배상을 청구할 수 있다. (민법 제390조)
234. 요소(elements) - 1. 채무의 존재 2. 이행지체·불이행 3. 손해 발생 4.  고의·과실
235. 적용(application) - A가 B에게 돈을 빌렸는데 기한 내 갚지 않았다 → B는 손해배상 청구 가능
"""}
]

messages = [{"role": "system", "content": system_prompt}]
messages.extend(few_shot_examples)

while True:
    user_input = input("질문을 입력하세요 (종료하려면 exit): ")
    if user_input.lower() == "exit":
        break

    messages.append({"role": "user", "content": user_input})
    answer = get_ai_response(messages)
    print("\n--- 답변 ---")
    print(answer)
    print("------------\n")
    messages.append({"role": "assistant", "content": answer})
