import numpy as np
import matplotlib.pyplot as plt

# Locations selected to test Latitude vs Longitude and Polar extremes
locations = {
    "London": 51.5,
    "Budapest": 47.5,
    "Portland (USA)": 45.5, # Same lat as Budapest, different long
    "Dammam": 26.4,
    "Accra (Ghana)": 5.6,   # Low lat, similar long to London
    "Equator (Quito)": 0.0,
    "North (Tromsø)": 69.6,
    "Antarctica (Vostok)": -78.4
}

def d_l_c(phi, n):
    delta = 23.45 * np.sin(np.radians((360/365.25) * (n + 284)))
    arg = -np.tan(np.radians(phi)) * np.tan(np.radians(delta))
    
    if arg <= -1: return 24.0
    elif arg >= 1: return 0.0
    else:
        H0 = np.degrees(np.arccos(arg))
        return (2 * H0) / 15.0

days = np.arange(1, 366)
plt.figure(figsize=(12, 7))

for city, lat in locations.items():
    lengths = [d_l_c(lat, n) for n in days]
    plt.plot(days, lengths, label=f"{city} ({lat}°)")

plt.title("Comparison of Annual Day Length: Latitude vs. Longitude Effects")
plt.xlabel("Day of the Year")
plt.ylabel("Hours of Daylight")
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("daylight_comparison.png")
plt.show()
