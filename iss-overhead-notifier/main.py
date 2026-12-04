import requests
import datetime as dt
import smtplib
import time

my_email = ""
password = ""

MY_LAT = 41.437538
MY_LONG = 22.643049

parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
}

MY_LAT_POSITIVE_RANGE = MY_LAT + 5
MY_LAT_NEGATIVE_RANGE = MY_LAT - 5

MY_LONG_POSITIVE_RANGE = MY_LONG + 5
MY_LONG_NEGATIVE_RANGE = MY_LONG - 5

while True:
    time_response = requests.get("https://api.sunrise-sunset.org/v2", params=parameters)
    time_response.raise_for_status()
    time_data = time_response.json()

    sunrise = int(time_data["sunrise"].split("T")[1].split(":")[0])
    sunset = int(time_data["sunset"].split("T")[1].split(":")[0])

    current_time = dt.datetime.now()
    current_hour = current_time.hour
    print(current_hour)

    iss_response = requests.get(url="http://api.open-notify.org/iss-now.json")
    iss_response.raise_for_status()
    iss_data = iss_response.json()

    iss_latitude = float(iss_data["iss_position"]["latitude"])
    iss_longitude = float(iss_data["iss_position"]["longitude"])

    if (current_hour > sunset) or (current_hour < sunrise):
        if ((iss_latitude <= MY_LAT_POSITIVE_RANGE) and (iss_latitude >= MY_LAT_NEGATIVE_RANGE)) and ((iss_longitude <= MY_LONG_POSITIVE_RANGE) and (iss_longitude >= MY_LONG_NEGATIVE_RANGE)):
            with smtplib.SMTP('smtp.gmail.com') as connection:
                connection.starttls()
                connection.login(user=my_email, password=password)
                connection.sendmail(from_addr=my_email,
                                    to_addrs=my_email,
                                    msg=f"Subject:ISS NOTIFIER\n\nLook up! The ISS should be visible in the sky!")
    time.sleep(60)