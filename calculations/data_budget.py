
# ADYAR RIVER CUBESAT - DATA TRANSMISSION BUDGET

# Payload data generation
image_size_mb = 10
images_per_orbit = 1
orbits_per_day = 15.24

daily_images = images_per_orbit * orbits_per_day
daily_data_mb = image_size_mb * daily_images

# Ground station availability
passes_per_day = 4
pass_duration_minutes = 8
usable_fraction = 0.75

usable_minutes_per_day = (
    passes_per_day * pass_duration_minutes * usable_fraction
)

# S-band communication
s_band_rate_mbps = 2

available_seconds = usable_minutes_per_day * 60
available_capacity_mbit = s_band_rate_mbps * available_seconds
available_capacity_mb = available_capacity_mbit / 8

# Required transmission time
daily_data_mbit = daily_data_mb * 8
required_seconds = daily_data_mbit / s_band_rate_mbps
required_minutes = required_seconds / 60

print("====================================")
print(" ADYAR RIVER CUBESAT DATA ANALYSIS")
print("====================================")

print(f"Images generated per day: {daily_images:.2f}")
print(f"Daily data generated: {daily_data_mb:.2f} MB")
print(f"Usable ground station time: {usable_minutes_per_day:.2f} minutes")
print(f"S-band data rate: {s_band_rate_mbps:.2f} Mbps")
print(f"Daily transmission capacity: {available_capacity_mb:.2f} MB")
print(f"Required transmission time: {required_minutes:.2f} minutes")

print("------------------------------------")

if daily_data_mb <= available_capacity_mb:
    print("DATA TRANSMISSION CHECK: PASS")
else:
    print("DATA TRANSMISSION CHECK: FAIL")

print("====================================")
