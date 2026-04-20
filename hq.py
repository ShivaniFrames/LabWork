import pandas as pd

df = pd.read_csv("dmvdataset.csv")
df = df.head(30)

df.columns = df.columns.str.strip().str.lower()

top_hq = df[['name', 'hq']].head(10)

print("Top 10 Company HQ:\n")
print(top_hq)