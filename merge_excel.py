import pandas as pd
import glob

files = glob.glob("*.xlsx")   

df = pd.concat(pd.read_excel(f) for f in files)

df = pd.read_excel("final.xlsx")

df = df.dropna(how="all")

df = df.drop_duplicates()

df.to_excel("final.xlsx", index=False)