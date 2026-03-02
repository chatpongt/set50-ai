import streamlit as st
from datasets import load_dataset
from transformers import pipeline

@st.cache_resource
def load_nlp():
    ds = load_dataset("pythainlp/thai-financial-dataset")  # [web:102]
    clf = pipeline(
        "text-classification",
        model="tabularisai/multilingual-sentiment-analysis",
    )  # [web:104]
    return ds, clf

st.title("SET50 Thai Financial Sentiment - Demo")
st.write("ลองยิงข่าวการเงินภาษาไทยเข้ามาดู sentiment แบบง่ายๆ")

ds, clf = load_nlp()

sample_text = ds["train"][0]["text"]

text = st.text_area("ใส่ข่าว/ข้อความเกี่ยวกับหุ้น", value=sample_text[:400], height=200)

if st.button("วิเคราะห์ sentiment"):
    with st.spinner("กำลังรันโมเดล..."):
        result = clf(text[:512])
    st.write("ผลลัพธ์โมเดล:")
    st.json(result)
