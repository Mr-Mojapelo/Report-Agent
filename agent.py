import pandas as pd
import smtplib
import os
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()
 
MY_EMAIL = os.getenv("my_email")
MY_APP_PASSWORD = os.getenv("my_passcode")


data = pd.read_csv("student.csv")

for index, student in data.iterrows():
  name = student["name"]
  grade_average = (student["math"] + student["english"] + student["science"])/3

  message = f"Hello, This is the report for {name}: Maths: {student["math"]}, English: {student["english"]}, Science: {student["science"]}.Grade Average: {grade_average:.1f}%"
  print(message)
  print(f"-> Would send to: {student["parent_email"]} and Whatsapp:{student["parent_phone"]}")
  print("---")

  msg = MIMEText(message)
  msg["Subject"] = f"Report for {name}"
  msg["From"] = MY_EMAIL
  msg["To"] = student["parent_email"]

  with smtplib.SMTP("smtp.gmail.com", 587) as server:
    server.starttls()
    server.login(MY_EMAIL, MY_APP_PASSWORD)
    server.send_message(msg)

  print(f"Sent to {student["parent_email"]} ")  



print("Done! All reports ready.")
