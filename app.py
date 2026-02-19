import streamlit as st
import pandas as pd
import numpy as np
import pydeck as pdk
from datetime import datetime

# 1. 앱 설정 (웹 페이지 제목 및 레이아웃)
st.set_page_config(page_title="BioDiversity Tracker", layout="wide")

st.title("🌿 생물 다양성 변화 관측 앱")
st.markdown("우리 주변의 생태계 변화를 기록하고 모니터링하세요.")

# 2. 사이드바: 데이터 입력 기능
st.sidebar.header("📍 새로운 관찰 기록 추가")
species_name = st.sidebar.text_input("생물 종 이름", placeholder="예: 무당벌레")
category = st.sidebar.selectbox("분류", ["곤충", "포유류", "조류", "식물", "기타"])
date = st.sidebar.date_input("관찰 날짜", datetime.now())

# 위치 정보 설정
lat_input = st.sidebar.number_input("위도 (Latitude)", value=37.5665, format="%.4f")
lon_input = st.sidebar.number_input("경도 (Longitude)", value=126.9780, format="%.4f")

if st.sidebar.button("기록 저장"):
    st.sidebar.success(f"'{species_name}' 기록이 성공적으로 저장되었습니다!")

# 3. 데이터 시각화용 샘플 데이터 생성
chart_data = pd.DataFrame(
    np.random.randn(50, 2) / [100, 100] + [37.56, 126.97],
    columns=['lat', 'lon']
)

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📍 지역별 종 분포 현황")
    # 지도 시각화 (Pydeck 사용)
    st.pydeck_chart(pdk.Deck(
        map_style='mapbox://styles/mapbox/light-v9',
        initial_view_state=pdk.ViewState(
            latitude=37.5665,
            longitude=126.9780,
            zoom=11,
            pitch=45,
        ),
        layers=[
            pdk.Layer(
                'ScatterplotLayer',
                data=chart_data,
                get_position='[lon, lat]',
                get_color='[34, 139, 34, 160]', # 숲의 색깔(초록)
                get_radius=200,
            ),
        ],
    ))

with col2:
    st.subheader("📊 최근 관찰 트렌드")
    # 간단한 시계열 그래프
    trend_data = pd.DataFrame({
        'Month': ['1월', '2월', '3월', '4월', '5월'],
        'Species Count': [5, 12, 25, 40, 55]
    })
    st.line_chart(trend_data.set_index('Month'))
    
    st.info("💡 **알림**: 데이터는 현재 샘플 데이터입니다. 실제 조사를 통해 데이터를 채워보세요.")
