import requests
import pandas as pd

url = "https://data.cityofnewyork.us/resource/erm2-nwe9.json?$limit=1000"

response = requests.get(url)

data = response.json()

df = pd.DataFrame(data)

print("Program Started")
print(response.status_code)
print(df.shape)
print(df.head())

print(df.columns)
print(df.info())
print(df.isnull().sum())

df.to_csv("data/raw/sample.csv", index=False)

print("Sample CSV Saved Successfully")