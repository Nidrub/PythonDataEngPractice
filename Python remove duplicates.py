import pandas as pd
df = pd.read_csv('Final_data.csv')

print(df.duplicated().sum())
print(df.corr())