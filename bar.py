import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("dmvdataset.csv")
df = df.head(30)

df.columns = df.columns.str.strip().str.lower()

sns.set(style="whitegrid")

plt.figure(figsize=(10,5))
sns.barplot(x='name', y='ratings', data=df)

plt.xticks(rotation=45)
plt.title("Company Ratings (30 Companies)")
plt.show()