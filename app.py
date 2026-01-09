import streamlit as st
import pandas as pd

st.markdown(
    """
    <meta charset="UTF-8">
    <meta name="google" content="notranslate">
    <html lang="ko">
    """,
    unsafe_allow_html=True
)

st.set_page_config(
    page_title="도시 인구 대시보드",  # 브라우저 탭 제목
    layout="wide",                   
    page_icon="🏙️"  
)

# 화면 상단 제목
st.title("🏙️ 대한민국 도시 인구 대시보드")
st.write("Streamlit으로 만드는 나만의 첫 웹 대시보드입니다.")

df = pd.read_csv("data/population.csv")
df["연도"] = pd.to_numeric(df["연도"], errors="coerce").astype("Int64")
df["인구수"] = pd.to_numeric(df["인구수"], errors="coerce")

st.subheader("📑 원본 데이터")
st.dataframe(df, use_container_width=True)
st.write("이 화면은 파이썬 코드로 만들어진 웹 페이지입니다.")

st.sidebar.header("🔎 필터")     #왼쪽 슬라이더 생성
years = sorted(df["연도"].unique())   
cities = sorted(df["도시"].unique())
selected_year = st.sidebar.selectbox(     #셀렉트박스 선택
    "연도 선택", years
)
selected_cities = st.sidebar.multiselect(  #멀티셀렉트
    "도시 선택", cities, default=cities
)
filtered = df[
    (df["연도"] == selected_year) &
    (df["도시"].isin(selected_cities))
]
st.subheader("🎯 필터 결과")
st.caption(
    f"현재 선택: 연도={selected_year}, 도시={len(selected_cities)}개"
)

with st.expander("📑 원본 데이터 보기(참고용)", expanded=False):
    st.dataframe(df, use_container_width=True)

st.subheader("🎯 필터 결과 데이터")
if filtered.empty:
    st.warning("선택한 조건에 해당하는 데이터가 없습니다. 사이드바 조건을 바꿔보세요.")
else:
    st.dataframe(filtered, use_container_width=True)

# st.dataframe(filtered, use_container_width=True)


tab1, tab2 = st.tabs(["📑 필터 데이터", "📈 차트(다음 단계)"])
with tab1:
    st.subheader("📑 데이터 탭")
    st.dataframe(filtered, use_container_width=True)
with tab2:
    st.subheader("📈 차트 탭")
    st.info("Step 5에서 차트/지표를 붙일 예정입니다.")

