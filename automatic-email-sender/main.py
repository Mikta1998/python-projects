import smtplib
import datetime as dt
import pandas as pd

filepath = "birthday_letter.txt"

my_email = ""
password = ""

df = pd.read_csv('birthdays.csv')

for index, row in df.iterrows():

    current_date = dt.datetime.now()
    month = current_date.month
    day = current_date.day

    if month == row["month"] and day == row["day"]:
        birthday_person_email = row["email"]
        birthday_person = row['name']
        with open(filepath) as file:
            file = file.read()

        updated_file = file.replace("[NAME]", birthday_person)
        with smtplib.SMTP('smtp.gmail.com') as connection:
            connection.starttls()
            connection.login(user=my_email, password=password)
            connection.sendmail(from_addr=my_email,
                                to_addrs=birthday_person_email,
                                msg=f"Subject:Happy Birthday\n\n{updated_file}")