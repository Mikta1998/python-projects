import requests
import smtplib
import os

my_email = os.environ["GMAIL"]
password = os.environ["GMAILPASS"]

STOCK = "TSLA"
STOCK_API = os.environ["STOCK_API_KEY"]

STOCK_ENDPOINT = "https://www.alphavantage.co/query"

params = {
    "function":"TIME_SERIES_DAILY",
    "symbol":STOCK,
    "apikey": STOCK_API,
}

request = requests.get(STOCK_ENDPOINT, params=params)
request.raise_for_status()
data = request.json()

dates = []
for date in data["Time Series (Daily)"]:
    dates.append(date)

yesterday = dates[0]
day_before_yesterday = dates[1]

new_value = float(data["Time Series (Daily)"][yesterday]["4. close"])
old_value = float(data["Time Series (Daily)"][day_before_yesterday]["4. close"])

percentage = ((new_value - old_value) / old_value) * 100

if percentage > 5.0:
    with smtplib.SMTP('smtp.gmail.com') as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(from_addr=my_email,
                            to_addrs=my_email,
                            msg=f"Subject:CURRENT STOCK PRICE ALERT\n\nStock prices rose above 5%. The current value is: {new_value}")
elif percentage < -5.0:
    with smtplib.SMTP('smtp.gmail.com') as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(from_addr=my_email,
                            to_addrs=my_email,
                            msg=f"Subject:CURRENT STOCK PRICE ALERT\n\nStock prices dropped below 5%. The current value is : {new_value}")