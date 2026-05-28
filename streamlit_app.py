import streamlit as st

# 앱 제목 설정
st.title("🏆 점수 분석기: 3등을 찾아라!")

# 프로그램 설명
st.write("학생들의 이름과 점수를 입력하면 3등이 누구인지 알려드립니다.")

# 1. 입력부 (Input): 사용자로부터 데이터 입력 받기
# 예: 김철수:85, 이영희:92, 박민수:77
data_input = st.text_area("이름과 점수를 양식에 맞춰 입력하세요 (예: 이름:점수, 이름:점수)", 
                         value="아이언맨:95, 헐크:88, 스파이더맨:92, 토르:85, 캡틴:70")

if st.button("결과 확인하기"):
    # 데이터 정제 (문자열 분리)
    items = data_input.split(",")
    score_list = []

    # 2. 반복문 (Loop): 입력된 데이터를 하나씩 처리
    for item in items:
        if ":" in item:
            name, score = item.split(":")
            # 공백 제거 및 점수를 숫자로 변환
            score_list.append({"name": name.strip(), "score": int(score.strip())})

    # 3. 조건문 (Condition): 데이터가 충분한지 확인
    if len(score_list) < 3:
        st.error("⚠️ 최소 3명 이상의 데이터를 입력해야 3등을 찾을 수 있습니다!")
    else:
        # 점수를 기준으로 내림차순 정렬
        # lambda를 사용하여 score 값을 기준으로 정렬합니다.
        sorted_list = sorted(score_list, key=lambda x: x['score'], reverse=True)

        # 4. 출력부 (Output): 결과 보여주기
        st.subheader("📊 전체 순위")
        
        for i, player in enumerate(sorted_list):
            rank = i + 1
            # 3등인 경우 강조하기 위해 조건문 사용
            if rank == 3:
                st.success(f"🥉 {rank}등: {player['name']} ({player['score']}점) - 축하합니다!")
                third_place = player
            else:
                st.write(f"{rank}등: {player['name']} ({player['score']}점)")

        st.divider()
        st.balloons() # 축하 효과
        st.info(f"오늘의 주인공은 3등인 **{third_place['name']}**님입니다!")