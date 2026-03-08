import pandas as pd
import folium

print("Loading cleaned dataset...")

df = pd.read_csv("spacex_cleaned.csv")

print("Creating launch site map...")

# Approximate coordinates for SpaceX launch sites
launch_sites = {
    "5e9e4502f5090995de566f86": (28.5618571, -80.577366),   # KSC LC-39A
    "5e9e4501f509094ba4566f84": (28.563197, -80.576820),    # CCAFS SLC-40
    "5e9e4502f509092b78566f87": (28.5618571, -80.577366),   # KSC area
    "5e9e4502f509094188566f88": (34.6328344, -120.6107455)  # Vandenberg SLC-4E
}

# Create base map centered on USA
m = folium.Map(location=[30, -95], zoom_start=4)

# Add markers
for site, coord in launch_sites.items():
    folium.Marker(
        location=coord,
        popup=f"Launch Site: {site}",
        icon=folium.Icon(color="blue", icon="rocket")
    ).add_to(m)

# Save map
m.save("spacex_launch_map.html")

print("Map saved as spacex_launch_map.html")