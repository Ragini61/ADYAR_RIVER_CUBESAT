
import csv
from pathlib import Path
import matplotlib.pyplot as plt

# ADYAR RIVER - WATER AREA ANALYSIS

project_folder = Path(__file__).resolve().parent.parent
results_folder = project_folder / "simulation_results"
graphs_folder = project_folder / "graphs"

csv_file = results_folder / "river_water_extent_simulated.csv"

dates = []
areas = []

# Read the simulated CSV dataset
with open(csv_file, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        dates.append(row["Observation"])
        areas.append(float(row["Water_Area_km2"]))

# Calculate statistics
average_area = sum(areas) / len(areas)
minimum_area = min(areas)
maximum_area = max(areas)

change_percentage = (
    (areas[-1] - areas[0]) / areas[0]
) * 100

# Create water area graph
plt.figure(figsize=(10, 5))

plt.plot(
    dates,
    areas,
    marker="o",
    linewidth=2
)

plt.title("Simulated Adyar River Water Surface Area")
plt.xlabel("Observation Period")
plt.ylabel("Estimated Water Area (km²)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

graph_file = graphs_folder / "water_area_trend.png"
plt.savefig(graph_file, dpi=300)

plt.show()

print("====================================")
print(" WATER AREA ANALYSIS")
print("====================================")
print(f"Average water area: {average_area:.4f} km²")
print(f"Minimum water area: {minimum_area:.4f} km²")
print(f"Maximum water area: {maximum_area:.4f} km²")
print(f"Change from first to last: {change_percentage:.2f}%")
print("Graph saved:", graph_file)
print("====================================")
