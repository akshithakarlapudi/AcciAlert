import tkinter as tk
from tkinter import ttk, messagebox

import requests
import folium
import webbrowser

# =====================================
# API KEYS
# =====================================


WEATHER_API_KEY = "YOUR_OPENWEATHER_API_KEY"

# =====================================
# CITY COORDINATES
# =====================================

city_coords = {
    "Hyderabad": [78.4867, 17.3850],
    "Secunderabad": [78.4983, 17.4399],
    "Kukatpally": [78.4011, 17.4948],
    "Miyapur": [78.3520, 17.4967],
    "Ameerpet": [78.4483, 17.4375],
    "Madhapur": [78.3908, 17.4486],
    "Hitech City": [78.3818, 17.4483],
    "Gachibowli": [78.3489, 17.4401],
    "Uppal": [78.5591, 17.4058],
    "LB Nagar": [78.5576, 17.3457],
    "Jntu": [78.3915, 17.4931],
    "Begumpet": [78.4664, 17.4440],
    "Dilsukhnagar": [78.5247, 17.3688],
    "Kompally": [78.4830, 17.5428],
    "Nagole": [78.5676, 17.3715],
    "Raidurg": [78.3852, 17.4239],
    "Shamshabad": [78.4011, 17.2403]
}

# =====================================
# ANALYZE FUNCTION
# =====================================

def analyze_route():

    try:

        source = source_entry.get()
        destination = destination_entry.get()

        if source == "" or destination == "":
            messagebox.showerror(
                "Error",
                "Please select Source and Destination"
            )
            return

        source_coord = city_coords[source]
        destination_coord = city_coords[destination]

        # =====================================
        # ROUTE ANALYSIS USING OSRM
        # =====================================

        lon1 = source_coord[0]
        lat1 = source_coord[1]

        lon2 = destination_coord[0]
        lat2 = destination_coord[1]

        route_url = (
            f"https://router.project-osrm.org/route/v1/driving/"
            f"{lon1},{lat1};{lon2},{lat2}"
            f"?overview=full&geometries=geojson"
        )

        response = requests.get(route_url)
        route = response.json()

        distance = (
            route["routes"][0]["distance"] / 1000
        )

        duration = (
            route["routes"][0]["duration"] / 60
        )

        # =====================================
        # CREATE ROUTE MAP
        # =====================================

        route_map = folium.Map(
            location=[lat1, lon1],
            zoom_start=11
        )

        coordinates = route["routes"][0]["geometry"]["coordinates"]

        points = []

        for coordinate in coordinates:

            points.append(
                [
                    coordinate[1],
                    coordinate[0]
                ]
            )

        folium.PolyLine(
            points,
            color="blue",
            weight=5
        ).add_to(route_map)

        folium.Marker(
            [lat1, lon1],
            tooltip="Source"
        ).add_to(route_map)

        folium.Marker(
            [lat2, lon2],
            tooltip="Destination"
        ).add_to(route_map)

        route_map.save("route_map.html")

        # =====================================
        # WEATHER ANALYSIS
        # =====================================

        weather_url = (
            f"https://api.openweathermap.org/data/2.5/weather?"
            f"lat={lat1}&lon={lon1}"
            f"&appid={WEATHER_API_KEY}"
            f"&units=metric"
        )

        response = requests.get(weather_url)
        data = response.json()

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        visibility = data.get("visibility", 10000) / 1000

        # =====================================
        # RISK ENGINE
        # =====================================

        weather_risk = 0
        road_risk = 0

        if visibility < 2:
            weather_risk += 30

        elif visibility < 5:
            weather_risk += 15

        if humidity > 90:
            weather_risk += 10

        if wind_speed > 15:
            weather_risk += 10

        if distance > 100:
            road_risk += 10

        elif distance > 50:
            road_risk += 5

        risk_score = weather_risk + road_risk

        # =====================================
        # SEVERITY
        # =====================================

        if risk_score >= 60:

            severity = "HIGH"
            color = "red"

        elif risk_score >= 30:

            severity = "MODERATE"
            color = "orange"

        else:

            severity = "LOW"
            color = "green"

        # =====================================
        # DISPLAY RESULT
        # =====================================

        result_label.config(
            text=(
                f"📍 {source} ➜ {destination}\n\n"
                f"🛣 Distance : {round(distance,2)} km\n"
                f"⏱ Travel Time : {round(duration,2)} min\n"
                f"🌡 Temperature : {temperature} °C\n\n"
                f"🎯 Risk Score : {risk_score}\n"
                f"⚠ Severity : {severity}"
            ),
            fg=color
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )
def view_map():

    try:

        webbrowser.open("route_map.html")

    except Exception:

        messagebox.showerror(
            "Error",
            "Please click Analyze Route first."
        )
# =====================================
# UI
# =====================================

root = tk.Tk()

root.title("🚦 AcciAlert")
root.state("zoomed")
root.configure(bg="#121212")

title = tk.Label(
    root,
    text="🚦 ACCIALERT",
    font=("Segoe UI", 24, "bold"),
    bg="#121212",
    fg="#C5A8EB"
)

title.pack(pady=10)

subtitle = tk.Label(
    root,
    text="AI Powered Road Risk Assessment System",
    font=("Segoe UI", 12),
    bg="#121212",
    fg="white"
)

subtitle.pack()

frame = tk.Frame(
    root,
    bg="#1E1E1E"
)

frame.pack(
    padx=20,
    pady=20,
    fill="both",
    expand=True
)

areas = list(city_coords.keys())

# SOURCE

tk.Label(
    frame,
    text="Source Area",
    bg="#1E1E1E",
    fg="white"
).pack(pady=5)

source_entry = ttk.Combobox(
    frame,
    values=areas,
    width=35
)

source_entry.current(0)
source_entry.pack()

# DESTINATION

tk.Label(
    frame,
    text="Destination Area",
    bg="#1E1E1E",
    fg="white"
).pack(pady=5)

destination_entry = ttk.Combobox(
    frame,
    values=areas,
    width=35
)

destination_entry.current(1)
destination_entry.pack()

# BUTTON

tk.Button(
    frame,
    text="🚀 Analyze Route",
    command=analyze_route,
    bg="green",
    fg="white",
    font=("Arial",12,"bold"),
    width=20
).pack(pady=20)
tk.Button(
    frame,
    text="🗺 View Route Map",
    command=view_map,
    bg="blue",
    fg="white",
    font=("Arial",12,"bold"),
    width=20
).pack(pady=10)

# RESULT

result_frame = tk.Frame(
    frame,
    bg="#2D2D2D",
    bd=2,
    relief="ridge"
)

result_frame.pack(
    pady=10,
    fill="both",
    expand=True
)

result_label = tk.Label(
    result_frame,
    text="Select Source and Destination",
    bg="#2D2D2D",
    fg="white",
    font=("Segoe UI",14,"bold"),
    justify="left",
    padx=20,
    pady=20
)

result_label.pack()

root.mainloop()