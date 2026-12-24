import streamlit as st

st.title("プロフィール一覧")

# 辞書のリストを定義
profiles = [
    {
        "名前": "Tsukimi",
        "所属": "九州大学大学院",
        "研究室": "コンテンツ環境デザイン研究室"
    },
    {
        "名前": "Taro",
        "所属": "東京大学大学院",
        "研究室": "情報科学研究室"
    },
    {
        "名前": "Hanako",
        "所属": "京都大学大学院",
        "研究室": "デザイン研究室"
    }
]

# for文を使ってリストを表示
st.header("リスト表示")

for profile in profiles:
    st.write(f"**{profile['名前']}**")
    st.write(f"所属：{profile['所属']}")
    st.write(f"研究室：{profile['研究室']}")
    st.divider()

# 辞書のリストを表形式で表示
st.header("表形式での表示")

st.dataframe(
    profiles,
    use_container_width=True,
    hide_index=True
)