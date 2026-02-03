import requests
import pandas as pd

# ------------------------------------------------------------------
# [1] 설정값 입력
# ------------------------------------------------------------------
# 디코딩값
api_key = "tFnaZ3qdJh6vVvhQ9yAzjSOwCEiO/c7csc3XBp4dT1MNfLlOgZ2wpXEvGqN3ES08rWNXjHzoQC73Kly5IJ0ovg=="   # ⚠️ 실제 수업에서는 직접 입력하게 하세요
sido_name = "충남"

# ------------------------------------------------------------------
# URL 설정
# ------------------------------------------------------------------

url = "https://apis.data.go.kr/B552584/ArpltnInforInqireSvc/getCtprvnRltmMesureDnsty"

params = {
    "serviceKey": api_key,
    "returnType": "json",
    "numOfRows": "100",
    "pageNo": "1",
    "sidoName": sido_name,
    "ver": "1.0",
}

try:
    response = requests.get(url, params=params, timeout=10)

    if response.status_code == 200:
        print("데이터 요청 성공!")

        data = response.json()
        items = data["response"]["body"]["items"]

        df = pd.DataFrame(items)

        select_cols = {
            "stationName": "측정소명",
            "pm10Value": "미세먼지(PM10)",
            "pm25Value": "초미세먼지(PM25)",
            "o3Value": "오존",
            "khaiGrade": "통합대기등급",
        }

        available_cols = [c for c in select_cols if c in df.columns]
        result_df = df[available_cols].rename(columns=select_cols)

        print(f"\n[{sido_name}] 지역 대기오염 정보 (상위 5개)")
        print(result_df.head())   # ✅ VS Code용 출력

    else:
        print(f"오류 발생: {response.status_code}")
        print("인증키가 올바른지 확인해주세요.")

except Exception as e:
    print("에러 발생:", e)
