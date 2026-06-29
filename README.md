# ⚠️ Deprecated — ใช้ dashboard-set50 แทน

Repo นี้ **ไม่ได้ maintain แล้ว** (last update: 2026-03-02)

## ใช้ตัวนี้แทน

👉 **[dashboard-set50](https://github.com/chatpongt/dashboard-set50)**  
https://chatpongt-dashboard-set50.streamlit.app/

| ฟีเจอร์ | set50-ai (เก่า) | dashboard-set50 (ใหม่) |
|---------|-----------------|------------------------|
| Sentiment | HuggingFace local (ช้า, ต้อง torch) | Google Gemini (เร็ว, API) |
| Valuation | ❌ | ✅ 100+ หุ้น 22 sectors |
| Deploy | ❌ | ✅ Streamlit Cloud |
| Cost | ฟรี (local GPU) | Gemini API quota |

## ถ้ายังอยากรัน local demo

```bash
pip install -r requirements.txt
streamlit run app.py
```

> โมเดล `tabularisai/multilingual-sentiment-analysis` + dataset `pythainlp/thai-financial-dataset`  
> ใช้เวลาโหลดครั้งแรกนาน (torch + transformers)

## RSI Cluster

ส่วนหนึ่งของ Jon's RSI Cluster — sentiment ย้ายไป `dashboard-set50` แล้ว