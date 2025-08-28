from glob import glob
import json
from openai import OpenAI
from dotenv import load_dotenv
import os
import base64

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")  # 환경 변수에서 API 키 가져오기
client = OpenAI(api_key=api_key)  # OpenAI 클라이언트의 인스턴스 생성

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")
    

def image_report(image_path, n_trial=0, max_trial=3):
    if n_trial >= max_trial: # 최대 시도 회수에 도달하면 포기
        raise Exception("Failed to generate a quiz.")   # 인위적으로 오류를 만든다.
    
    base64_image = encode_image(image_path) # 이미지를 base64로 인코딩

    quiz_prompt = """
    제공된 이미지를 바탕으로, 다음과 같은 양식으로 보고서를 만들어주세요. .
    아래는 예시입니다. 
    ----- 예시 -----
    1. [이미지 설명 및 요약]
    이 이미지는 어린이들이 야구를 하고 있는 장면을 담고 있다.
    배경은 맑은 하늘과 낮은 주택들이 보이는 전형적인 일본 주택가의 놀이터 또는 공원이다.
    왼쪽에는 초록색 모자를 쓴 투수가 공을 들고 있으며, 중심에는 파란색 헬멧을 쓴 타자가 방망이를 들고 있다.
    타자는 바지를 내린 채 엉덩이를 드러내고 있어 장난스러운 분위기를 연출한다.
    그 뒤에는 포수가 놀란 표정으로 서 있고, 오른쪽 벤치에는 응원도구를 든 두 명의 아이가 앉아 응원하고 있다.
    2. [캐릭터 중심 분석]
    - 투수: 초록색 야구 모자와 파란 셔츠를 입고 있으며, 진지한 표정으로 공을 잡고 있다. 긴장하거나 당황한 듯한 표정.
    - 타자: 파란 헬멧(KB)과 빨간 셔츠를 입고 있으며, 바지가 내려가 엉덩이가 드러난 채 서 있다. 익살스럽고 장난꾸러기 같은 태도.
    - 포수: 노란 셔츠를 입고 있으며 입을 크게 벌리고 놀란 표정을 짓고 있다.
    - 벤치의 응원 아이들:
    - 왼쪽 아이: 초록 셔츠를 입고 두 손을 모으고 있다.
    - 오른쪽 아이: 분홍색 옷과 양갈래 머리를 하고 응원 막대기를 들고 있다.
    ======
    """

    messages = [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": quiz_prompt},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{base64_image}",
                    },
                },
            ],
        }
    ]

    try: 
        response = client.chat.completions.create(
            model="gpt-5",  # 응답 생성에 사용할 모델 지정
            messages=messages # 대화 기록을 입력으로 전달
        )
    except Exception as e:
        print("failed\n" + e)
        return image_report(image_path, n_trial+1)
    
    content = response.choices[0].message.content

    return content, True


# q = image_quiz("./chap06/data/images/busan_dive.jpg")
# print(q)



txt = '' # 문제들을 계속 붙여 나가기 위해 빈 문자열 선언
eng_dict = []
no = 1 # 문제 번호를 위해 선언
for g in glob('./data/imagess/*.png'):  # ②
    q, is_suceed = image_report(g)

    if not is_suceed:
        continue


    divider = f'## 문제 {no}\n\n'
    print(divider)
    
    txt += divider
    # 파일명 추출해 이미지 링크 만들기
    filename = os.path.basename(g) # 마크다운에 표시할 이미지 파일 경로 설정   
    txt += f'![image]({filename})\n\n' 

    # 문제 추가
    print(q)
    txt += q + '\n\n---------------------\n\n'
    # 마크다운 파일로 저장
    with open('./data/imagess/image3_report_eng.md', 'w', encoding='utf-8') as f:
        f.write(txt)

    # 영어 문제만 추출
    # eng = q.split('Listening: ')[1].split('정답:')[0].strip()


    # json 파일로 저장
    with open('./data/imagess/image3_report_eng.json', 'w', encoding='utf-8') as f:
        json.dump(eng_dict, f, ensure_ascii=False, indent=4)
    
    
    no += 1 # 문제 번호 증가

