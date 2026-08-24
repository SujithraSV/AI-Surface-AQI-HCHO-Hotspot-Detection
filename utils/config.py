PROJECT_NAME = "AI-Based Surface AQI Prediction and HCHO Hotspot Detection"

START_YEAR = 2019
END_YEAR = 2024

SATELLITE_FEATURES = [
    "NO2",
    "SO2",
    "CO",
    "O3",
    "HCHO",
    "Aerosol_Index"
]

METEOROLOGICAL_FEATURES = [
    "temperature",
    "relative_humidity",
    "wind_speed",
    "rainfall",
    "pressure"
]

GROUND_TARGETS = [
    "PM2.5",
    "PM10",
    "NO2",
    "SO2",
    "CO",
    "O3"
]

FIRE_FEATURES = [
    "fire_count",
    "fire_radiative_power"
]