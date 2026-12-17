import pandas as pd
from io import StringIO

# In real life: df = pd.read_csv("rate_data.csv")
csv = StringIO("""T_K,k_per_s
300,0.0012
320,0.0051
340,0.0186
360,0.0590
380,0.1650""")
df = pd.read_csv(csv)

df["T_C"] = df["T_K"] - 273.15        # new column
print(df.head())
print(df.describe().loc[["mean", "max"]])
print(df[df["k_per_s"] > 0.01])       # filter rows
