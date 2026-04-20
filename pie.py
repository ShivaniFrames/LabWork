import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dmvdataset.csv")
df = df.head(30)

df.columns = df.columns.str.strip().str.lower()

emp_counts = df['employees'].value_counts()

plt.figure()
emp_counts.plot(kind='pie', autopct='%1.1f%%')
plt.title("Employees Distribution (30 Companies)")
plt.ylabel("")
plt.show()