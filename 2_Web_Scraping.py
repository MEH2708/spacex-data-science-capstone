import requests
import pandas as pd

print("Connecting to Wikipedia...")

url = "https://en.wikipedia.org/wiki/List_of_Falcon_9_and_Falcon_Heavy_launches"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

print("Status code:", response.status_code)

tables = pd.read_html(response.text)

print("Tables found:", len(tables))

df = tables[0]

df.to_csv("spacex_wiki_data.csv", index=False)

print("File saved successfully: spacex_wiki_data.csv")