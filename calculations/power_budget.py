
# ADYAR RIVER CUBESAT - POWER BUDGET ANALYSIS

# Solar panel specifications
solar_power = 20
solar_efficiency_factor = 0.70
solar_power_average = solar_power * solar_efficiency_factor

# Orbit details
orbit_period_minutes = 94.47
eclipse_minutes = 35.69
orbits_per_day = 15.24

# Daily sunlight and eclipse duration
eclipse_hours = (eclipse_minutes * orbits_per_day) / 60
sunlight_hours = 24 - eclipse_hours

# Solar energy generated per day
solar_energy = solar_power_average * sunlight_hours

# Spacecraft power consumption
computer = 0.4
power_system = 0.2
attitude_control = 1.2
uhf_receiver = 0.3

continuous_power = (
    computer + power_system +
    attitude_control + uhf_receiver
)

# Daily continuous energy consumption
daily_base_energy = continuous_power * 24

# Camera operation: one minute per orbit
camera_power = 3
camera_minutes_per_day = orbits_per_day
camera_energy = camera_power * camera_minutes_per_day / 60

# S-band transmission energy
data_per_day_mb = 10 * orbits_per_day
transmission_rate_mbps = 2
transmission_time_seconds = (
    data_per_day_mb * 8 / transmission_rate_mbps
)

transmission_energy = (
    8 * transmission_time_seconds / 3600
)

# Total daily energy
total_energy = (
    daily_base_energy +
    camera_energy +
    transmission_energy
)

# Add 20% design margin
energy_with_margin = total_energy * 1.20

# Battery eclipse check
battery_capacity = 40
maximum_allowed_discharge = battery_capacity * 0.20
eclipse_energy = continuous_power * eclipse_minutes / 60

print("====================================")
print(" ADYAR RIVER CUBESAT POWER ANALYSIS")
print("====================================")

print(f"Average solar power: {solar_power_average:.2f} W")
print(f"Daily sunlight: {sunlight_hours:.2f} hours")
print(f"Daily solar energy: {solar_energy:.2f} Wh")
print(f"Continuous power consumption: {continuous_power:.2f} W")
print(f"Daily base energy: {daily_base_energy:.2f} Wh")
print(f"Camera energy: {camera_energy:.2f} Wh")
print(f"S-band transmission energy: {transmission_energy:.2f} Wh")
print(f"Total daily energy: {total_energy:.2f} Wh")
print(f"Energy with 20% margin: {energy_with_margin:.2f} Wh")
print(f"Eclipse energy required: {eclipse_energy:.2f} Wh")
print(f"Maximum permitted battery discharge: {maximum_allowed_discharge:.2f} Wh")

print("------------------------------------")

if eclipse_energy <= maximum_allowed_discharge:
    print("ECLIPSE BATTERY CHECK: PASS")
else:
    print("ECLIPSE BATTERY CHECK: FAIL")

if solar_energy >= energy_with_margin:
    print("DAILY ENERGY CHECK: PASS")
else:
    print("DAILY ENERGY CHECK: FAIL")

print("====================================")
