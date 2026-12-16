
import csv
from pathlib import Path
import matplotlib.pyplot as plt

# ADYAR RIVER CUBESAT - RIVER MONITORING SIMULATION

# Project folders
project_folder = Path(__file__).resolve().parent.parent
results_folder = project_folder / "simulation_results"
graphs_folder = project_folder / "graphs"

results_folder.mkdir(exist_ok=True)
graphs_folder.mkdir(exist_ok=True)

# Assumed monitored river segment
segment_length_m = 5000

# Illustrative simulated observations
dates = [
    "Week 1", "Week 2", "Week 3", "Week 4",
    "Week 5", "Week 6", "Week 7", "Week 8",
    "Week 9", "Week 10", "Week 11", "Week 12"
]

river_width_m = [
    42, 40, 38, 35, 33, 31,
    34, 37, 39, 43, 46, 48
]

# Calculate approximate surface-water area
water_area_m2 = [
    width * segment_length_m
    for width in river_width_m
]

water_area_km2 = [
    area / 1_000_000
    for area in water_area_m2
]

# Save CSV results
csv_file = results_folder / "river_water_extent_simulated.csv"

with open(csv_file, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Observation",
        "River_Width_m",
        "Water_Area_m2",
        "Water_Area_km2"
    ])

    for i in range(len(dates)):
        writer.writerow([
            dates[i],
            river_width_m[i],
            water_area_m2[i],
            water_area_km2[i]
        ])

# Create graph
plt.figure(figsize=(10, 5))

plt.plot(
    dates,
    river_width_m,
    marker="o",
    linewidth=2
)

plt.title("Simulated Adyar River Width Monitoring")
plt.xlabel("Observation Period")
plt.ylabel("Estimated River Width (m)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

graph_file = graphs_folder / "river_width_trend.png"
plt.savefig(graph_file, dpi=300)

plt.show()

print("====================================")
print(" ADYAR RIVER MONITORING SIMULATION")
print("====================================")
print("Observations generated:", len(dates))
print("Monitored segment:", segment_length_m, "m")
print("CSV saved:", csv_file)
print("Graph saved:", graph_file)
print("====================================")
