import requests
from twilio.rest import Client
from dotenv import load_dotenv
import os

load_dotenv()

OWM_url = "https://api.openweathermap.org/data/2.5/forecast"
api_key = os.environ.get("OWM_API_KEY") # Open Weather Map API, add your own from the site
account_sid = os.environ.get("TWILIO_SID") # Twilio SID, can be generated from Twilio
auth_token = os.environ.get("TWILIO_AUTH_TOKEN") #Twilio Auth token, use your own

weather_parameters = {
    "lat": 32.243,
    "lon": 77.189,
    "appid": api_key,
    "cnt": 4
}

response = requests.get(OWM_url, params=weather_parameters)
response.raise_for_status()
weather_data = response.json()

will_rain = False
for hour_data in weather_data["list"]:
    weather_id = int(hour_data["weather"][0]["id"])
    if weather_id < 700:
        will_rain = True

if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body="It's going to rain today. Remember to bring an umbrella ☔️",
        from_="+12185041XXX", #add your twilio number
        to="+91XXXXXXXX", #add your own number
    )
    print(message.status)


