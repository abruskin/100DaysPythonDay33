import requests
import smtplib
import datetime as dt






#if iss is within 5• of my location and it is dark out, then send email

#is iss close to me?
#iss viewable within 5 of either
MY_LAT=44.833522
MY_LONG=-92.953802

def is_iss_overhead():
    response=requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    iss_latitude=response.json()["iss_position"]["latitude"]
    iss_longitude=response.json()["iss_position"]["longitude"]
    iss_location=(iss_latitude, iss_longitude)


    if MY_LONG-5 < float(iss_longitude) < MY_LONG+5 and MY_LAT-5 < float(iss_latitude) < MY_LAT+5:
        return True
    else:
        return False

print(is_iss_overhead())

#is it dark?
def is_it_dark():
    parameters={
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }
    sunset_response=requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    sunset_response.raise_for_status()
    data=sunset_response.json()
    sunrise=data["results"]["sunrise"].split("T")[1].split(":")[0]
    sunset=data["results"]["sunset"].split("T")[1].split(":")[0]

    time_now=dt.datetime.now()
    hour_now=time_now.hour

    if int(sunset) < hour_now < int(sunrise):
        return True
    else:
        return False


def send_email():
    sender_email=""
    gmail_password=""
    password=""
    recipient_email=""

    if is_iss_overhead() and is_it_dark():
        with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
            connection.starttls()
            connection.login(user=sender_email, password=gmail_password)
            print("...sending mail...")
            connection.sendmail(
                from_addr=sender_email, to_addrs=recipient_email,
                msg="Subject: ISS is viewable! \n\n Look up!")
            print("message sent")

send_email()

