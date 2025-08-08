import streamlit as st
from datetime import datetime

# 干支・五行データ
tenkan = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
chishi = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
tenkan_gogyo = {
    "甲": "木", "乙": "木", "丙": "火", "丁": "火",
    "戊": "土", "己": "土", "庚": "金", "辛": "金",
    "壬": "水", "癸": "水"
}
chishi_gogyo = {
    "子": "水", "丑": "土", "寅": "木", "卯": "木",
    "辰": "土", "巳": "火", "午": "火", "未": "土",
    "申": "金", "酉": "金", "戌": "土", "亥": "水"
}

def get_eto(year):
    return tenkan[(year - 4) % 10], chishi[(year - 4) % 12]

def diagnose(birthdate):
    year = birthdate.year
    ten, chi = get_eto(year)
    gogyo_main = tenkan_gogyo[ten]
    gogyo_sub = chishi_gogyo[chi]
    return ten + chi, gogyo_main, gogyo_sub

# Streamlit UI
st.set_page_config(page_title="命式診断AI", page_icon="🧭")
st.title("🧭 命式診断AIアプリ")
st.markdown("誕生日から、あなたの干支と五行を導き出す占いAIです。")

name = st.text_input("名前を入力してください（任意）")

# ✅ 1940年から選べるように修正
bdate = st.date_input(
    "生年月日を入力してください",
    value=datetime(2025, 1, 1),
    min_value=datetime(1940, 1, 1),
    max_value=datetime.today()
)

if st.button("診断する"):
    eto, main, sub = diagnose(bdate)
    st.subheader(f"{name or 'あなた'}の命式診断結果")
    st.write(f"・干支：{eto}")
    st.write(f"・五行（天干）：{main} ／ 地支：{sub}")

    st.markdown("### 🧠 性格傾向")
    if main == "木":
        st.write("成長志向で柔軟な性格。自分のペースを大切にします。")
    elif main == "火":
        st.write("情熱的で表現力豊か。熱しやすく冷めやすい面も。")
    elif main == "土":
        st.write("安定志向で堅実。人を支える役割が得意。")
    elif main == "金":
        st.write("理知的で分析力があり、正義感が強い。")
    elif main == "水":
        st.write("感受性豊かで思索的。深い人間関係を好みます。")

    st.markdown("### 💡 相性ヒント")
    st.write(f"・相性が良い五行：{'火' if main=='木' else '土' if main=='火' else '金' if main=='土' else '水' if main=='金' else '木'}")
    st.write(f"・相性が悪い五行：{'金' if main=='木' else '水' if main=='火' else '木' if main=='土' else '火' if main=='金' else '土'}")
