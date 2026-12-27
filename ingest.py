import tif1 as tf1
tf1.Cache.configure(cache_dir='cache')

session = tf1.get_session(2025, "Monaco Grand Prix", "Race")
print(f"Session: {session.event['EventName']} - {session.name}")

# Get list of drivers
drivers = session.drivers_df

print(drivers[["Driver", "Team", "DriverNumber"]])

# Get all laps
laps = session.laps

# Show fastest laps
fastest = laps.nsmallest(10, "LapTime")
print(fastest[["Driver", "LapNumber", "LapTime", "Compound"]])

# Get specific drivers
ant = session.get_driver("ANT")
rus = session.get_driver("RUS")

# Compare fastest laps
ant_fastest = ant.get_fastest_lap()
rus_fastest = rus.get_fastest_lap()

print(f"ANT: {ant_fastest['LapTime'].iloc[0].total_seconds():.3f}s")
print(f"RUS: {rus_fastest['LapTime'].iloc[0].total_seconds():.3f}s")

# Get telemetry for fastest lap
ant_fastest = ant.get_fastest_lap()
lap_number = ant_fastest["LapNumber"].iloc[0]

lap = ant.get_lap(int(lap_number))
telemetry = lap.telemetry

# Analyze speed
print(f"Top speed: {telemetry['Speed'].max()} km/h")
print(f"Avg speed: {telemetry['Speed'].mean():.1f} km/h")