import requests
import pandas as pd

print("Fetching SpaceX launch data...")

url = "https://api.spacexdata.com/v4/launches/past"

response = requests.get(url)

data = response.json()

df = pd.json_normalize(data)

# Select important columns
df = df[['name','date_utc','success','rocket','payloads','launchpad']]

# Save dataset
df.to_csv("spacex_api_data.csv", index=False)

print("Data saved as spacex_api_data.csv")