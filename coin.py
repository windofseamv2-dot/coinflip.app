import streamlit as st
import random
import time

# Streamlit 앱 설정
st.set_page_config(
    page_title="동전 던지기 시뮬레이터",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# --- Session State 초기화 ---
# 총 횟수, 앞면/뒷면 횟수를 저장하는 상태 변수
if 'flips' not in st.session_state:
    st.session_state.flips = 0
if 'heads_count' not in st.session_state:
    st.session_state.heads_count = 0
if 'tails_count' not in st.session_state:
    st.session_state.tails_count = 0
if 'last_result' not in st.session_state:
    st.session_state.last_result = "시작" # 초기 상태
if 'is_spinning' not in st.session_state:
    st.session_state.is_spinning = False

# --- 동전 던지기 로직 함수 ---
def flip_coin():
    # 회전 시작 상태 설정 (UI 업데이트를 위해 필요)
    st.session_state.is_spinning = True

    # 동전 던지기 결과 계산
    result = random.choice(['Heads', 'Tails'])

    # 결과에 따라 카운트 업데이트
    st.session_state.flips += 1
    if result == 'Heads':
        st.session_state.heads_count += 1
    else:
        st.session_state.tails_count += 1

    # 최종 결과 저장
    st.session_state.last_result = result
    
    # 회전 종료 상태 설정
    st.session_state.is_spinning = False

# --- 통계 초기화 함수 ---
def reset_stats():
    st.session_state.flips = 0
    st.session_state.heads_count = 0
    st.session_state.tails_count = 0
    st.session_state.last_result = "시작"
    st.session_state.is_spinning = False

# --- UI 구성 (중앙 정렬) ---
# 중앙 정렬을 위해 3개의 컬럼을 사용하고 가운데 컬럼에 내용 배치
col1, col_center, col3 = st.columns([1, 2, 1])

with col_center:
    st.markdown(
        "<h1 style='text-align: center; color: #1f78b4;'>✨ 행운의 동전 던지기 ✨</h1>",
        unsafe_allow_html=True
    )

    # --- 동전 인터페이스 시각화 함수 ---
    def display_coin_visual(result):
        if result == "시작":
            icon = "⚪"
            text = "버튼을 눌러 동전을 던지세요!"
            color = "#6c757d" # 회색
        elif result == "Spinning":
            # 돌아가는 느낌을 위한 애니메이션 텍스트/이모지 시뮬레이션
            icon = "🔄"
            text = "동전이 돌아가는 중..."
            color = "#ffc107" # 노란색
        elif result == "Heads":
            icon = "👑" # 앞면 (왕관)
            text = "앞면! (Heads)"
            color = "#28a745" # 초록색
        else: # Tails
            icon = "🪙" # 뒷면 (동전 아이콘)
            text = "뒷면! (Tails)"
            color = "#dc3545" # 빨간색

        coin_html = f"""
        <div style='
            text-align: center;
            padding: 30px;
            border: 3px solid {color};
            border-radius: 15px;
            margin-bottom: 20px;
            background-color: #f8f9fa;
        '>
            <div style='font-size: 100px;'>{icon}</div>
            <p style='font-size: 24px; font-weight: bold; color: {color};'>{text}</p>
        </div>
        """
        st.markdown(coin_html, unsafe_allow_html=True)
        
    # --- 동전 던지기 버튼 클릭 핸들러 ---
    def handle_flip():
        # 1. 회전 시작 시뮬레이션 상태 설정
        st.session_state.is_spinning = True
        
        # 2. Streamlit이 스크립트를 재실행하도록 유도하여 "Spinning" 상태 UI 표시
        # 이 시점에서는 Rerun이 되지만, 실제 Python 로직은 다음 Rerun에서 실행됩니다.
        st.rerun()

    # --- UI 렌더링 로직 ---
    
    # 1. 동전 던지기 처리
    if st.session_state.is_spinning:
        # '돌아가는 중' 시각화
        display_coin_visual("Spinning")
        
        # 실제 로직 실행을 위한 딜레이 (사용자 경험 개선)
        time.sleep(1.0) 
        
        # 결과 계산 및 상태 업데이트
        flip_coin() 
        
        # 최종 결과를 표시하기 위해 다시 Rerun
        st.rerun()
    else:
        # 최종 결과 또는 초기 상태 표시
        display_coin_visual(st.session_state.last_result)


    st.markdown("---")
    
    # 버튼 영역
    btn_col1, btn_col2, btn_col3 = st.columns([1, 1, 1])
    
    with btn_col1:
        # 동전 돌리기 버튼
        st.button("동전 돌리기", on_click=handle_flip, use_container_width=True, type="primary")

    with btn_col3:
        # 통계 초기화 버튼
        st.button("통계 초기화", on_click=reset_stats, use_container_width=True)

    st.markdown("---")

    # --- 통계 및 확률 계산 ---
    flips = st.session_state.flips
    heads = st.session_state.heads_count
    tails = st.session_state.tails_count
    
    if flips > 0:
        heads_prob = heads / flips
        tails_prob = tails / flips
        
        # HTML/Markdown을 사용하여 통계 정보를 작게 표시
        stats_html = f"""
        <div style='
            text-align: center; 
            padding: 10px; 
            border-radius: 10px; 
            background-color: #e9ecef;
            font-size: 14px;
        '>
            <p style='margin: 0; font-weight: bold;'>총 돌린 횟수: {flips}회</p>
            <p style='margin: 5px 0 0 0;'>
                <span style='color: #28a745;'>👑 앞면 확률: {heads_prob:.2f} ({heads}회)</span> |
                <span style='color: #dc3545;'>🪙 뒷면 확률: {tails_prob:.2f} ({tails}회)</span>
            </p>
        </div>
        """
        st.markdown(stats_html, unsafe_allow_html=True)
    else:
        st.info("동전을 던져 통계를 시작하세요!")

    st.markdown("<br><br>", unsafe_allow_html=True)
    
