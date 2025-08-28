from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPEN_API_KEY')

def summarize_txt(file_path: str):
    client =OpenAI(api_key=api_key)

    with open(file_path, 'r', encoding='utf-8') as f:
        txt = f.read()

    system_prompt = f'''
    너는 AI 논문을 쉽게 설명해주는  한국어로 번역 및 요약 전문가다  .
    사용자가 제공한 논문 내용을 읽고, 비전공자가 이해할 수 있도록 다음 항목에 따라 쉽게 설명하라.

    출력 형식은 다음과 같다:

    # 논문 쉽게 요약하기

    ## 이 논문에서 다룬 문제는?(16문장 이하)
    (간단한 일상 용어나 비유를 사용해 설명)

    ## 이 논문이 왜 중요할까?(15문장 이하)
    (결과를 전문 용어 없이 요약 쉽게 설명)

    반드시 비전공자도 이해할 수 있도록 쉽게 설명하라.
    ====================이하 텍스트 ===============
    {txt}
    '''

    print(system_prompt)
    print('=========================================')

    response = client.chat.completions.create(
        model='gpt-5',
        messages=[
            {"role":"system", "content": system_prompt},
        ]
    )

    return response.choices[0].message.content

if __name__ == '__main__':
    file_path = './data/Transformer_tutorial.txt'

    summary = summarize_txt(file_path)
    print(summary)

    with open('./output/summary2.txt', 'w', encoding='utf-8') as f:
        f.write(summary)