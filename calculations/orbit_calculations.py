
import math

# ADYAR RIVER CUBESAT - ORBIT CALCULATIONS

# Given constants
earth_radius_km = 6371
altitude_km = 500
earth_mu = 3.986e14  # m^3/s^2

# Orbital radius
orbital_radius_km = earth_radius_km + altitude_km
orbital_radius_m = orbital_radius_km * 1000

# Orbital velocity
velocity = math.sqrt(earth_mu / orbital_radius_m)

# Orbital period
period_seconds = (
    2 * math.pi * orbital_radius_m / velocity
)

period_minutes = period_seconds / 60

# Number of orbits per day
orbits_per_day = 86400 / period_seconds

# Eclipse duration
rho = math.asin(earth_radius_km / orbital_radius_km)
eclipse_seconds = (2 * rho / (2 * math.pi)) * period_seconds
eclipse_minutes = eclipse_seconds / 60

# Display results
print("====================================")
print(" ADYAR RIVER CUBESAT ORBIT ANALYSIS")
print("====================================")

print(f"Orbital altitude: {altitude_km} km")
print(f"Orbital radius: {orbital_radius_km} km")
print(f"Orbital velocity: {velocity / 1000:.2f} km/s")
print(f"Orbital period: {period_minutes:.2f} minutes")
print(f"Orbits per day: {orbits_per_day:.2f}")
print(f"Maximum eclipse: {eclipse_minutes:.2f} minutes")

print("====================================")
