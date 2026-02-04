import pandas as pd


df = pd.read_excel(r"C:/Users/LP/Desktop/update_database/computers_final .xlsx")

status_map = {
    "مستجد": "1",
    "معاد قيده": "2",
    "إيقاف القيد": "3",
    "محول خارج الكلية": "4",
  "انقطاع": "5",
 "سحب" :"6",
 "عذر" :"7"
}

df["كود الحالة"] = df["القيد"].map(status_map).fillna("Unknown")

df.to_excel("C:/Users/LP/Desktop/update_database/final .xlsx", index=False)

print("done")

