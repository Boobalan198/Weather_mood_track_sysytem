import requests

API_KEY = '73a925947c34afd066fee0e34a982e19'


def get_weather(city):

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}"
        f"&appid={API_KEY}"
        f"&units=metric"
    )
    response = requests.get(url)
    data = response.json()
    # print(data)

    if "main" not in data:
        # raise Exception(f"Weather API Error: {data}")
        # return {"error": data.get("message", "Unable to fetch weather")}
        return {"error": "City not found"}
        # except Exception as e:
        # return {"error": str(e)}
    
    
    
    return {
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "condition": data["weather"][0]["main"],
        "icon": data["weather"][0]["icon"]
    }
if __name__ == "__main__":
    print(get_weather('chennai'))