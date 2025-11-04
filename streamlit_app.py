import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Korea Museum API Explorer", layout="wide")

st.title("🏛️ 한국 박물관 Open API Explorer")
st.caption("Data Source: 공공데이터포털 (https://www.data.go.kr)")

API_KEY = "YOUR_SERVICE_KEY"  # ← 这里填你在 data.go.kr 申请的 key
BASE_URL = "http://api.data.go.kr/openapi/tn_pubr_public_museum_artgr_info_api"

def get_museum_data(city):
    params = {
        "serviceKey": API_KEY,
        "pageNo": 1,
        "numOfRows": 100,
        "type": "json",
        "signguNm": city
    }
    r = requests.get(BASE_URL, params=params)
    data = r.json()
    items = data.get("response", {}).get("body", {}).get("items", [])
    if not items:
        return pd.DataFrame()
    df = pd.DataFrame(items)
    cols = ["museumNm", "signguNm", "rdnmadr", "museumType", "operPhoneNumber"]
    df = df[cols]
    df.columns = ["博物馆名称", "城市", "地址", "类型", "电话"]
    return df

city = st.text_input("请输入城市名 (예: 서울, 부산)", "서울")

if st.button("🔍 查询博物馆信息"):
    if "YOUR_SERVICE_KEY" in API_KEY:
        st.warning("⚠️ 请先在代码中填写有效的 API 密钥！")
    else:
        df = get_museum_data(city)
        if df.empty:
            st.info("未找到相关博物馆。")
        else:
            st.success(f"共找到 {len(df)} 个博物馆：")
            st.dataframe(df)
