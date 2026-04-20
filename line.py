import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dmvdataset.csv")
df = df.head(30)

df.columns = df.columns.str.strip().str.lower()

# Extract numeric years
df['years_num'] = df['years'].str.extract(r'(\d+)').astype(int)

plt.figure()
plt.plot(df['name'], df['years_num'], marker='o')

plt.xticks(rotation=90)
plt.title("Company Age (30 Companies)")
plt.xlabel("Company")
plt.ylabel("Years")
plt.show()