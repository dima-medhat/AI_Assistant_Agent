from langchain.tools import tool
import requests


@tool
def get_weather(location: str) -> str:
    """
    Get the current weather for a city using wttr.in (no API key needed).
    
    Use this when the user asks about temperature, weather conditions,
    rain, wind, humidity, or forecast in a specific location.
    
    Input should be a city name like 'Cairo', 'London', 'Tokyo', or 'New York'.
    """
    
    try:
        url = f"https://wttr.in/{location}?format=j1"
        response = requests.get(url, timeout=15)
        
        if response.status_code != 200:
            return f"Error: Could not fetch weather for '{location}'. Status code: {response.status_code}"
        
        data = response.json()
        current = data.get("current_condition", [{}])[0]
        area = data.get("nearest_area", [{}])[0]
        
        city = area.get("areaName", [{}])[0].get("value", location)
        country = area.get("country", [{}])[0].get("value", "Unknown")
        
        temp_c = current.get("temp_C", "N/A")
        temp_f = current.get("temp_F", "N/A")
        feels_like_c = current.get("FeelsLikeC", "N/A")
        condition = current.get("weatherDesc", [{}])[0].get("value", "Unknown").strip()
        humidity = current.get("humidity", "N/A")
        wind_kmph = current.get("windspeedKmph", "N/A")
        wind_dir = current.get("winddir16Point", "N/A")
        cloudcover = current.get("cloudcover", "N/A")
        
        return (
            f"🌍 {city}, {country}\n\n"
            f"🌡️ Temperature: {temp_c}°C / {temp_f}°F\n"
            f"🤔 Feels Like: {feels_like_c}°C\n"
            f"☁️ Condition: {condition}\n"
            f"💧 Humidity: {humidity}%\n"
            f"💨 Wind: {wind_kmph} km/h ({wind_dir})\n"
            f"🌥️ Cloud Cover: {cloudcover}%"
        )
        
    except requests.exceptions.Timeout:
        return f"Error: Request timed out while fetching weather for '{location}'. Please try again."
    except requests.exceptions.ConnectionError:
        return f"Error: Could not connect to weather service. Check your internet connection."
    except Exception as e:
        return f"Error fetching weather for '{location}': {str(e)}"