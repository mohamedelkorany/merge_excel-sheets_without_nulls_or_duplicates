import pandas as pd
from pathlib import Path

# المسارات (اكتبهم يدوي بدون Copy/Paste)
df1_path = Path(r"‪C:\Users\LP\Desktop\update database\eloom_ensanya.xls")
df2_path = Path(r"‪C:\Users\LP\Desktop\update database\students_data.xls")

# قراءة الملفات

df1 = pd.read_excel(r"‪C:/Users/LP/Desktop/update database/eloom_ensanya.xlsx")


df1 = pd.read_excel(df1_path , engine="xlrd")
df2 = pd.read_excel(df2_path , engine="xlrd")

df1 = pd.read_html(df1_path)[0]  # ياخد أول جدول موجود
df2 = pd.read_html(df2_path)[0]

print(df1.columns)
print(df2.columns)

df1.columns = df1.columns.map(lambda x: x.strip() if isinstance(x, str) else x)
df2.columns = df2.columns.map(lambda x: x.strip() if isinstance(x, str) else x)
# اعمل الدمج
result = df1.merge(
    df2[["رقم البطاقة", "الساعات المسجلة"]],
    on="رقم البطاقة",
    how="left"
)


# حفظ النتيجة
result.to_excel("لعلوم_الانسانيه.xlsx", index=False)

print("✅ values added successfully")


##########################################################################################

import pandas as pd


df1 = pd.read_excel("students.xlsx")
df2 = pd.read_excel("status.xlsx")


result = df1.merge(
    df2[["code", "status"]],    
    on="code",
    how="left"
)


result.to_excel("students_with_status.xlsx", index=False)

print("values added")

############################################################################################

df = pd.read_excel("data.xlsx")

status_map = {
    "مستجد": "1",
    "معاد قيده": "2",
    "إيقاف القيد": "3",
    "محول خارج الكلية": "4",
  "انقطاع": "5",
 "سحب" :"6",
 "عذر" :"7" ,
}

df["status"] = df["score"].map(status_map).fillna("Unknown")

df.to_excel("output.xlsx", index=False)

print("done")

###########################################################################################

import pandas as pd
from pathlib import Path

# استخدم Path للتأكد من أن المسار صحيح
df1_path = Path("C:/Users/LP/Desktop/update database/eloom_ensanya.xlsx")
df2_path = Path("C:/Users/LP/Desktop/update database/students_data.xlsx")

# قراءة الملفات
df1 = pd.read_excel(df1_path)
df2 = pd.read_excel(df2_path)

# اطبع الأعمدة لتتأكد من تسميات الأعمدة
print(df1.columns)
print(df2.columns)




