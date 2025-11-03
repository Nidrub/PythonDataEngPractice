import pandas as pd

df = pd.read_csv('data.csv')
print("--top 10 rows")
print(df.head(10))
#top 5 normal

#top 5
print("--top 5 rows normal")
df = pd.read_csv('data.csv')
print(df.head())
#view the last 5
print("--the last 5 rows")
print(df.tail())
print("--the last 10 rows")
print(df.tail(10))