import tkinter as tk
from tkinter import ttk, messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO
from datetime import datetime

# =====================================
# API KEY
# =====================================
API_KEY = "c1c067a264f002b1c6862b619a1f05fd"

# =====================================
# MAHARASHTRA CITIES
# =====================================
maharashtra_cities = [
    "Mumbai", "Pune", "Nagpur", "Nashik",
    "Aurangabad", "Amravati", "Solapur",
    "Kolhapur", "Sangli", "Jalgaon",
    "Akola", "Latur", "Dhule",
    "Ahmednagar", "Chandrapur",
    "Wardha", "Bhandara",
    "Gondia", "Yavatmal",
    "Nanded", "Parbhani",
    "Beed", "Osmanabad",
    "Ratnagiri", "Satara",
    "Thane", "Palghar",
    "Raigad", "Sindhudurg",
    "Navi Mumbai"
]

# =====================================
# CLOCK
# =====================================
def update_clock():
    current_time = datetime.now().strftime(
        "%d-%m-%Y  %H:%M:%S"
    )
    clock_label.config(text=current_time)
    root.after(1000, update_clock)

# =====================================
# CLEAR HISTORY
# =====================================
def clear_history():
    history_box.delete(1.0, tk.END)

# =====================================
# WEATHER FUNCTION
# =====================================
def get_weather():

    city = city_combo.get().strip()

    if not city:
        messagebox.showerror(
            "Error",
            "Select a city."
        )
        return

    url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"q={city},IN&appid={API_KEY}&units=metric"
    )

    try:

        response = requests.get(
            url,
            timeout=10
        )

        data = response.json()

        if str(data.get("cod")) != "200":
            messagebox.showerror(
                "Error",
                data.get(
                    "message",
                    "City not found"
                )
            )
            return

        temp = data["main"]["temp"]
        temp_min = data["main"]["temp_min"]
        temp_max = data["main"]["temp_max"]

        feels = data["main"]["feels_like"]

        humidity = data["main"]["humidity"]

        pressure = data["main"]["pressure"]

        visibility = (
            data.get("visibility", 0)
            / 1000
        )

        wind = data["wind"]["speed"]

        country = data["sys"]["country"]

        lat = data["coord"]["lat"]
        lon = data["coord"]["lon"]

        sunrise = datetime.fromtimestamp(
            data["sys"]["sunrise"]
        ).strftime("%H:%M:%S")

        sunset = datetime.fromtimestamp(
            data["sys"]["sunset"]
        ).strftime("%H:%M:%S")

        condition = (
            data["weather"][0]["description"]
            .title()
        )

        clouds = data["clouds"]["all"]

        # Dynamic Theme
        if temp >= 35:
            result_label.config(
                fg="red"
            )

        elif temp >= 25:
            result_label.config(
                fg="orange"
            )

        else:
            result_label.config(
                fg="cyan"
            )

        result_label.config(
            text=f"""
🌍 Country : {country}

📍 Latitude : {lat}
📍 Longitude : {lon}

🌡 Temperature : {temp} °C

🔻 Min Temp : {temp_min} °C

🔺 Max Temp : {temp_max} °C

🤒 Feels Like : {feels} °C

💧 Humidity : {humidity} %

📊 Pressure : {pressure} hPa

🌀 Wind Speed : {wind} m/s

☁ Cloud Cover : {clouds} %

👁 Visibility : {visibility} km

🌅 Sunrise : {sunrise}

🌇 Sunset : {sunset}

🌤 Condition : {condition}
"""
        )

        # Weather Icon
        icon_code = (
            data["weather"][0]["icon"]
        )

        icon_url = (
            f"https://openweathermap.org/img/wn/"
            f"{icon_code}@2x.png"
        )

        icon_response = requests.get(
            icon_url
        )

        image = Image.open(
            BytesIO(
                icon_response.content
            )
        )

        image = image.resize(
            (120, 120)
        )

        photo = ImageTk.PhotoImage(
            image
        )

        icon_label.config(
            image=photo
        )

        icon_label.image = photo

        # History
        current_time = (
            datetime.now()
            .strftime("%H:%M:%S")
        )

        history_box.insert(
            tk.END,
            f"[{current_time}] "
            f"{city} | "
            f"{temp}°C | "
            f"{condition}\n"
        )

    except requests.exceptions.Timeout:

        result_label.config(
            text="⌛ Request Timeout",
            fg="yellow"
        )

    except requests.exceptions.ConnectionError:

        result_label.config(
            text="🌐 No Internet Connection",
            fg="red"
        )

    except Exception as e:

        result_label.config(
            text=f"❌ {str(e)}",
            fg="red"
        )

# =====================================
# MAIN WINDOW
# =====================================
root = tk.Tk()

root.title(
    "Maharashtra Weather Dashboard"
)

root.geometry("850x900")

root.configure(bg="#1E1E2F")

# =====================================
# HEADER
# =====================================
header = tk.Label(
    root,
    text="🌦 Maharashtra Weather Dashboard",
    font=("Arial", 22, "bold"),
    fg="cyan",
    bg="#1E1E2F"
)

header.pack(pady=10)

# =====================================
# CLOCK
# =====================================
clock_label = tk.Label(
    root,
    font=("Arial", 12, "bold"),
    fg="yellow",
    bg="#1E1E2F"
)

clock_label.pack()

update_clock()

# =====================================
# CITY DROPDOWN
# =====================================
city_combo = ttk.Combobox(
    root,
    values=maharashtra_cities,
    width=35,
    font=("Arial", 12)
)

city_combo.pack(pady=10)

city_combo.set("Select Maharashtra City")

# =====================================
# BUTTON
# =====================================
search_btn = tk.Button(
    root,
    text="Get Weather",
    command=get_weather,
    bg="#00C853",
    fg="white",
    font=("Arial", 12, "bold")
)

search_btn.pack(pady=5)

# =====================================
# ICON
# =====================================
icon_label = tk.Label(
    root,
    bg="#1E1E2F"
)

icon_label.pack()

# =====================================
# RESULT
# =====================================
result_label = tk.Label(
    root,
    text="Select a city and click Get Weather",
    font=("Arial", 12),
    justify="left",
    bg="#1E1E2F",
    fg="white"
)

result_label.pack(pady=10)

# =====================================
# HISTORY TITLE
# =====================================
history_title = tk.Label(
    root,
    text="📜 Search History",
    font=("Arial", 14, "bold"),
    fg="orange",
    bg="#1E1E2F"
)

history_title.pack(pady=10)

# =====================================
# HISTORY BOX
# =====================================
history_box = tk.Text(
    root,
    width=60,
    height=10,
    bg="black",
    fg="lime",
    font=("Consolas", 10)
)

history_box.pack()

# =====================================
# CLEAR BUTTON
# =====================================
clear_btn = tk.Button(
    root,
    text="Clear History",
    command=clear_history,
    bg="red",
    fg="white",
    font=("Arial", 10, "bold")
)

clear_btn.pack(pady=10)

# =====================================
# FOOTER
# =====================================
footer = tk.Label(
    root,
    text="Powered by OpenWeatherMap API",
    fg="gray",
    bg="#1E1E2F"
)

footer.pack(side="bottom", pady=10)

root.mainloop()