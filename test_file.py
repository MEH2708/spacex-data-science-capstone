import pandas as pd

data = {"test":[1,2,3]}
df = pd.DataFrame(data)

df.to_csv("spacex_wiki_data.csv", index=False)

print("File created")