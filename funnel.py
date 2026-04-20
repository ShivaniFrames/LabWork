import pandas as pd
import plotly.express as px

df = pd.read_csv("dmvdataset.csv")
df = df.head(30)

df.columns = df.columns.str.strip().str.lower()

# Extract numeric review count
df['review_count'] = df['review_co'].str.extract(r'(\d+\.?\d*)').astype(float)

funnel_data = df.sort_values(by='review_count', ascending=False)

fig = px.funnel(funnel_data, x='review_count', y='name',
                title="Reviews Funnel (30 Companies)")
fig.show()