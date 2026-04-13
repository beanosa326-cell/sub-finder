import streamlit as st

# 1. 設定 App 標題與風格
st.set_page_config(page_title="SubFinder", page_icon="🍄")
st.title("🍄 Subaeruginosa 預測器")

# 2. 使用者輸入區
st.subheader("請輸入環境參數")
postcode = st.text_input("輸入 Postcode (例如: 2114)", "2000")
rain_3d = st.slider("過去三天降雨量 (mm)", 0, 100, 10)
temp_night = st.slider("昨晚最低溫 (°C)", 0, 25, 10)
veg_type = st.selectbox("植被類型", ["松林 (Pine)", "木屑 (Woodchips)", "一般草地"])

# 3. 邏輯判定 (Vibe 核心)
score = 0
if temp_night <= 12:
    score += 40
if rain_3d >= 20:
    score += 40
elif rain_3d >= 10:
    score += 20

# 植被加成
multiplier = 1.5 if veg_type in ["松林 (Pine)", "木屑 (Woodchips)"] else 1.0
final_score = min(int(score * multiplier), 100)

# 4. 顯示結果
st.divider()
st.metric(label="生長機率", value=f"{final_score}%")

if final_score >= 80:
    st.success("🔥 條件完美！現在就出發！")
elif final_score >= 50:
    st.warning("👍 機率尚可，值得去熱點看看。")
else:
    st.error("❌ 條件不足，建議留在家裡。")
