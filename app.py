import streamlit as st
import pandas as pd
import numpy as np
import pydeck as pdk
from datetime import datetime

# 앱 설정
st.set_page_config(page_title="BioDiversity Tracker", layout="wide")

st.title("🌿 생물 다양성 변화 관측 앱")
st.markdown("우리 주변의 생태계 변화를 기록하고 모니터링하세요.")

# --- 사이드바: 데이터 입력 ---
st.sidebar.header("📍 새로운 관찰 기록 추가")
species_name = st.sidebar.text_input("생물 종 이름", placeholder="예: 무당벌레")
category = st.sidebar.selectbox("분류", ["곤충", "포유류", "조류", "식물", "기타"])
date = st.sidebar.date_input("관찰 날짜", datetime.now())

# 위치 정보 (랜덤 생성 또는 사용자 입력)
lat = st.sidebar.number_input("위도 (Latitude)", value=37.5665)
lon = st.sidebar.number_input("경도 (Longitude)", value=126.9780)

if st.sidebar.button("기록 저장"):
    st.sidebar.success(f"{species_name} 기록이 저장되었습니다!")

# --- 메인 화면: 데이터 시각화 ---
# 예시 데이터 생성 (실제 앱에서는 DB나 CSV에서 불러옵니다)
chart_data = pd.DataFrame(
    np.random.randn(20, 2) / [50, 50] + [37.56, 126.97],
    columns=['lat', 'lon']
)

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📍 지역별 종 분포 현황")
    st.pydeck_chart(pdk.Deck(
        map_style='mapbox://styles/mapbox/light-v9',
        initial_view_state=pdk.ViewState(
            latitude=37.5665,
            longitude=126.9780,
            zoom=11,
            pitch=50,
        ),
        layers=[
            pdk.Layer(
                'HexagonLayer',
                data=chart_data,
                get_position='[lon, lat]',
                radius=200,
                elevation_scale=4,
                elevation_range=[0, 1000],
                pickable=True,
                extruded=True,
            ),
        ],
    ))

with col2:
    st.subheader("📊 최근 관찰 트렌드")
    # 간단한 시계열 그래프 예시
    trend_data = pd.DataFrame({
        'Month': ['1월', '2월', '3월', '4월'],
        'Species Count': [12, 15, 30, 45]
    })
    st.line_chart(trend_data.set_index('Month'))
    
    st.info("💡 **Tip**: 기온이 상승함에 따라 특정 곤충의 출현 시기가 빨라지고 있습니다.")

---
### 🧬 앱 고도화를 위한 핵심 기능 제언

단순한 입력을 넘어 실제 '변화'를 알기 위해서는 다음 단계가 필요합니다.

1.  **GBIF API 연동**: [GBIF(세계생물다양성정보기구)](https://www.gbif.org/)의 오픈 API를 연결하면 전 세계 수억 개의 생물 데이터를 실시간으로 불러와 과거 데이터와 비교할 수 있습니다.
2.  **AI 이미지 인식**: 사용자가 찍은 사진을 **TensorFlow**나 **PyTorch** 모델로 분석해 자동으로 종 이름을 맞추는 기능을 넣으면 활용도가 훨씬 높아집니다.
3.  **기후 데이터 매치**: 특정 종의 개체수 변화와 해당 지역의 평균 기온 데이터를 매핑하여 **기후 위기 상관관계**를 분석하는 기능을 추가해 보세요.

---

**실행 방법:**
1. Python을 설치합니다.
2. 터미널에서 `pip install streamlit pydeck pandas`를 입력해 라이브러리를 설치합니다.
3. 위 코드를 `app.py`로 저장한 뒤 `streamlit run app.py`를 실행하세요.

혹시 특정 생물군(예: 멸종위기종, 특정 지역 식물 등)에 특화된 기능을 원하시나요? 알려주시면 그에 맞춰 코드를 수정해 드릴게요!
