import smtplib

myemail = "fluffpups996@gmail.com"
mypass = "jpdc zsbe fpgz ghsu"


with smtplib.SMTP("smtp.gmail.com",587) as connection:
    connection.starttls()
    connection.login(myemail,mypass)
    connection.sendmail(
            from_addr=myemail,
            to_addrs=myemail,
            msg=f"Subject:Testing \n\n\n Testing is happening"
    )