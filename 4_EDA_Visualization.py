import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Loading cleaned dataset...")

df = pd.read_csv("spacex_cleaned.csv")

print("Creating visualization...")

# Plot success vs launch site
plt.figure(figsize=(10,6))
sns.countplot(x="launchpad", hue="success", data=df)

plt.title("Launch Success by Launch Site")
plt.xlabel("Launch Site")
plt.ylabel("Count")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()