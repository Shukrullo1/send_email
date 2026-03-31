import smtplib

email = input("Email: ")
app_password = input("Enter the email's app password: ")
receiver_email = input("Receiver Email: ")

subject = input("Subject: ").upper()
message = input("Message: ")

text = f"Subject: {subject}\n\n{message}"

server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()

server.login(email, app_password)
server.sendmail(email, receiver_email, text)

server.quit()

print("Email has been sent to " + receiver_email)