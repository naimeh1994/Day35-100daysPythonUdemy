#import the necessary packages
import requests
from twilio.rest import Client

#the used variables in codes
OWN_ENDPOINT="https://api.openweathermap.org/data/2.5/forecast"
API_KEY="your_API"
ACCOUNT_SID="your account_sid in twilio"
AUTH_TOKEN="your auth_token in twilio"
weather_params = { # the latitude and longitude of London is used, you chang it by ur prefered ones
    "lat": 51.507351,
    "lon": -0.127758,
    "appid": API_KEY,
    "cnt": 4,
}

response=requests.get(OWN_ENDPOINT,weather_params)
weather_data=response.json()
#print(weather_data["list"][0]["weather"][0]["id"])
will_rain=False
for hour_data in weather_data["list"]:
    condition_code=hour_data["weather"][0]["id"]
    if int(condition_code)<700:
        will_rain=True
if will_rain:
    client = Client(ACCOUNT_SID, AUTH_TOKEN)
    message = client.messages \
        .create(
        body="It's going to rain today. Remember to bring an ☔️",
        from_="the phone number that twilio generate for your account",
        to="the verified phone number that gets the message"
    )
    print(message.status)