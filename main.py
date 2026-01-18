import requests
from datetime import datetime
import smtplib

MY_LAT = 51.507351 # Your latitude
MY_LONG = -0.127758 # Your longitude
MY_EMAIL = "email@gmail.com" # Your email
MY_PASSWORD = "abcd1234" # Your app password

def is_iss_close():
    if MY_LAT >= iss_latitude-5 and MY_LAT <= iss_latitude+5:
        if MY_LONG >= iss_longitude-5 and MY_LONG <= iss_longitude+5:
            return True
    return False

response = requests.get(url="http://api.open-notify.org/iss-now.json")
response.raise_for_status()
data = response.json()

iss_latitude = float(data["iss_position"]["latitude"])
iss_longitude = float(data["iss_position"]["longitude"])

parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0,
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

time_now = datetime.now().hour

if is_iss_close():
    if time_now >= sunset or time_now <= sunrise:
        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls()
            connection.login(user=MY_EMAIL, password=MY_PASSWORD)
            connection.sendmail(from_addr=MY_EMAIL, 
                                to_addrs=MY_EMAIL, 
                                msg="Subject:Look Up!\n\nThe International Space Station "
                                "is above you right now!")




