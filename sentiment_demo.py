from datasets import load_dataset
from transformers import pipeline

def main():
    print("🔹 โหลดข่าวการเงินภาษาไทยจาก Hugging Face ...")
    ds = load_dataset("pythainlp/thai-financial-dataset")  # [web:102]
    sample = ds["train"][0]["text"]
    print("\\nตัวอย่างข่าว:")
    print(sample[:300], "...\n")

    print("🔹 โหลดโมเดล sentiment แบบ multilingual ...")
    clf = pipeline(
        "text-classification",
        model="tabularisai/multilingual-sentiment-analysis",  # รองรับไทย[web:104]
    )

    print("🔹 รันโมเดลกับข่าวตัวอย่าง ...")
    result = clf(sample[:256])  # ตัดให้สั้นหน่อย
    print("\\nผลลัพธ์โมเดล:")
    print(result)

if __name__ == "__main__":
    main()
