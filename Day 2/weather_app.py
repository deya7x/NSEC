"""City Weather Dashboard built with Streamlit and the Open-Meteo API."""

import json
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

import streamlit as st


# A small, editable list of cities and their coordinates.
# Add more entries by following the same structure.
CITIES = {
    "Kolkata": {"latitude": 22.5726, "longitude": 88.3639, "region": "West Bengal"},
    "Delhi": {"latitude": 28.6139, "longitude": 77.2090, "region": "Delhi"},
    "Mumbai": {"latitude": 19.0760, "longitude": 72.8777, "region": "Maharashtra"},
    "Chennai": {"latitude": 13.0827, "longitude": 80.2707, "region": "Tamil Nadu"},
    "Bengaluru": {"latitude": 12.9716, "longitude": 77.5946, "region": "Karnataka"},
    "Hyderabad": {"latitude": 17.3850, "longitude": 78.4867, "region": "Telangana"},
    "Pune": {"latitude": 18.5204, "longitude": 73.8567, "region": "Maharashtra"},
    "Bhubaneswar": {"latitude": 20.2961, "longitude": 85.8245, "region": "Odisha"},
    "Guwahati": {"latitude": 26.1445, "longitude": 91.7362, "region": "Assam"},
    "Jaipur": {"latitude": 26.9124, "longitude": 75.7873, "region": "Rajasthan"},
    "Ahmedabad": {"latitude": 23.0225, "longitude": 72.5714, "region": "Gujarat"},
    "Lucknow": {"latitude": 26.8467, "longitude": 80.9462, "region": "Uttar Pradesh"},
    "Leh": {"latitude": 34.1526,"longitude": 77.5773,"region": "Ladakh"},
    "Srinagar": {"latitude": 34.0837, "longitude": 74.7973, "region": "Jammu and Kashmir"
    },
}


@st.cache_data(ttl=600, show_spinner=False)
def get_weather_data(latitude, longitude):
    """Fetch current weather details for the supplied coordinates.

    The API response includes WMO weather_code, which is used to select
    the weather description and emoji shown in the dashboard.
    """
    url = (
        "https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitude}&longitude={longitude}"
        "&current=temperature_2m,relative_humidity_2m,"
        "apparent_temperature,precipitation,weather_code,wind_speed_10m,is_day"
        "&timezone=auto"
    )

    with urlopen(url, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    return data


def describe_weather(weather_code, is_day=True):
    """Return a readable description and matching emoji for a WMO code."""
    descriptions = {
        0: ("Clear sky", "☀️" if is_day else "🌙"),
        1: ("Mainly clear", "🌤️" if is_day else "🌙"),
        2: ("Partly cloudy", "⛅"),
        3: ("Overcast", "☁️"),
        45: ("Fog", "🌫️"),
        48: ("Depositing rime fog", "🌫️"),
        51: ("Light drizzle", "🌦️"),
        53: ("Moderate drizzle", "🌦️"),
        55: ("Dense drizzle", "🌧️"),
        56: ("Light freezing drizzle", "🌧️"),
        57: ("Dense freezing drizzle", "🌧️"),
        61: ("Slight rain", "🌦️"),
        63: ("Moderate rain", "🌧️"),
        65: ("Heavy rain", "🌧️"),
        66: ("Light freezing rain", "🌧️"),
        67: ("Heavy freezing rain", "🌧️"),
        71: ("Slight snowfall", "🌨️"),
        73: ("Moderate snowfall", "🌨️"),
        75: ("Heavy snowfall", "❄️"),
        77: ("Snow grains", "❄️"),
        80: ("Slight rain showers", "🌦️"),
        81: ("Moderate rain showers", "🌧️"),
        82: ("Violent rain showers", "⛈️"),
        85: ("Slight snow showers", "🌨️"),
        86: ("Heavy snow showers", "❄️"),
        95: ("Thunderstorm", "⛈️"),
        96: ("Thunderstorm with slight hail", "⛈️"),
        99: ("Thunderstorm with heavy hail", "⛈️"),
    }

    try:
        code = int(weather_code)
    except (TypeError, ValueError):
        return "Weather conditions unavailable", "🌍"

    return descriptions.get(code, ("Weather conditions unavailable", "🌍"))


def make_weather_advice(temperature, feels_like, humidity, precipitation):
    """Create simple, rule-based advice for an educational demonstration."""
    advice = []

    if precipitation > 0:
        advice.append("☔ Rain is being reported. Consider carrying an umbrella.")

    if feels_like >= 40:
        advice.append("🥵 Extreme heat: limit outdoor activity and stay hydrated.")
    elif feels_like >= 35:
        advice.append("🌡️ It feels hot. Drink water and wear light clothing.")
    elif feels_like <= 15 and feels_like >5:
        advice.append("🧥 It feels cold. Consider carrying a warm layer.")
    elif feels_like <= 5 and feels_like > 0:
        advice.append("🥶 It feels very cold. Dress warmly if going outside.")
    elif feels_like < 0:
        advice.append("🧊 It feels below zero. Dress warmly if going outside.")
    else:
        advice.append("😊 Conditions feel relatively comfortable.")

    if humidity >= 80:
        advice.append("💧 Humidity is high, so it may feel sticky or uncomfortable.")
    elif humidity <= 30:
        advice.append("🌵 Humidity is low. Keep hydrated; the air may feel dry.")

    return advice


# ---------- Streamlit page ----------
st.set_page_config(
    page_title="City Weather Dashboard",
    page_icon="🌦️",
    layout="wide",
)

st.markdown(
    """
    <style>
      .main-title {font-size: 2.25rem; font-weight: 750; margin-bottom: 0.1rem;}
      .sub-title {color: #7b8492; margin-bottom: 1.2rem;}
      .weather-hero {
        padding: 1.25rem 1.4rem; border-radius: 16px;
        background: linear-gradient(120deg, rgba(72,137,190,.16), rgba(86,185,164,.12));
        border: 1px solid rgba(128, 150, 170, .22);
      }
      .weather-emoji {font-size: 4rem; line-height: 1.15;}
      .weather-temp {font-size: 2.7rem; font-weight: 750; line-height: 1.15;}
      .muted {color: #7b8492; font-size: .9rem;}
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="main-title">🌦️ NSEC City Weather APP</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">Live weather conditions powered by the Open-Meteo API. Developed by NSEC EE 2nd Year Students</div>',
    unsafe_allow_html=True,
)

left, right = st.columns([2, 3])
with left:
    selected_city = st.selectbox("Select a city", options=list(CITIES.keys()), index=0)
    city_details = CITIES[selected_city]
    latitude = city_details["latitude"]
    longitude = city_details["longitude"]
    st.caption(
        f"{city_details['region']}, India  ·  "
        f"Latitude: {latitude:.4f}  ·  Longitude: {longitude:.4f}"
    )
with right:
    st.caption("Weather data refreshes automatically every 10 minutes. Use the button to request a fresh update.")
    refresh = st.button("🔄 Refresh weather", type="primary")

if refresh:
    get_weather_data.clear()

try:
    with st.spinner(f"Fetching current weather for {selected_city}..."):
        data = get_weather_data(latitude, longitude)

    current = data.get("current")
    units = data.get("current_units", {})
    if not current:
        st.error("The weather service did not return current-weather data. Please try again.")
        st.stop()

    temperature = current.get("temperature_2m")
    feels_like = current.get("apparent_temperature")
    humidity = current.get("relative_humidity_2m")
    precipitation = current.get("precipitation")
    wind_speed = current.get("wind_speed_10m")
    weather_code = current.get("weather_code")
    is_day = bool(current.get("is_day", 1))
    observation_time = current.get("time", "")

    if temperature is None or feels_like is None or humidity is None:
        st.error("Some expected weather fields were missing from the API response.")
        st.stop()

    condition, emoji = describe_weather(weather_code, is_day)

    st.markdown(
        f"""
        <div class="weather-hero">
          <div class="muted">CURRENT WEATHER · {selected_city.upper()}</div>
          <div style="display:flex; align-items:center; gap:1.2rem; flex-wrap:wrap;">
            <div class="weather-emoji">{emoji}</div>
            <div>
              <div class="weather-temp">{temperature:.1f} °C</div>
              <div style="font-size:1.1rem; font-weight:600;">{condition}</div>
              <div class="muted">Feels like {feels_like:.1f} °C</div>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.subheader("Weather details")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric(
        "🌡️ Temperature",
        f"{temperature:.1f} {units.get('temperature_2m', '°C')}",
    )
    col2.metric(
        "💧 Relative humidity",
        f"{humidity:.0f} {units.get('relative_humidity_2m', '%')}",
    )
    col3.metric(
        "🌧️ Precipitation",
        f"{precipitation if precipitation is not None else 0:.1f} {units.get('precipitation', 'mm')}",
    )
    col4.metric(
        "💨 Wind speed",
        f"{wind_speed:.1f} {units.get('wind_speed_10m', 'km/h')}" if wind_speed is not None else "N/A",
    )

    st.subheader("Weather advisor")
    for item in make_weather_advice(
        float(temperature),
        float(feels_like),
        float(humidity),
        float(precipitation or 0),
    ):
        st.write(f"- {item}")

    if observation_time:
        st.caption(
            f"Observation time: {observation_time} ({data.get('timezone_abbreviation', data.get('timezone', 'local time'))})"
        )

    with st.expander("See the raw API response (useful for learning JSON)"):
        st.json(data)

except HTTPError as exc:
    st.error(f"Weather API returned an HTTP error: {exc.code} {exc.reason}")
except URLError as exc:
    st.error(f"Could not connect to the weather service. Check your internet connection. Details: {exc.reason}")
except TimeoutError:
    st.error("The request timed out. Please try again.")
except json.JSONDecodeError:
    st.error("The weather service returned an unreadable response. Please try again later.")
except (KeyError, TypeError, ValueError) as exc:
    st.error(f"There was a problem reading the weather data: {exc}")

st.divider()
st.caption("Data source: Open-Meteo · Educational demonstration · Weather values may change between refreshes.")
