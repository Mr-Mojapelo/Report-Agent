import pandas as pd
import smtplib
import os
import mysql.connector
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()
 
MY_EMAIL = os.getenv("my_email")
MY_APP_PASSWORD = os.getenv("my_passcode")

#Connecting to XAMPP

def connects_database():
  return mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="report_agent"
  )

# Ensuring that Tables exist
def missing_tables():
  conn = connects_database()
  cursor = conn.cursor()
  cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    parent_email VARCHAR(150),
    parent_number VARCHAR(30)
    )
    """)

  cursor.execute("""
      CREATE TABLE IF NOT EXISTS marks (
        id INT  AUTO_INCREMENT PRIMARY KEY,
        student_id INT NOT NULL UNIQUE,
        math INT,
        english INT,
        science INT,
        FOREIGN KEY(student_id) REFERENCES students(id)
        )
  """)

  conn.commit()
  cursor.close()
  conn.close()
  print("Tables Ready") 

def import_csv_to_database():
  data = pd.read_csv("student.csv", dtype={"parent_phone": str})
  conn = connects_database()
  cursor = conn.cursor()     


  for index, student in data.iterrows():

    cursor.execute("""
        INSERT INTO students (student_name, parent_email, parent_number)
        VALUES (%s,%s,%s)
        ON DUPLICATE KEY UPDATE
            parent_email = VALUES(parent_email),
            parent_number = VALUES(parent_number)
    """, (student["name"], student["parent_email"], student["parent_phone"]))

    cursor.execute(
        "SELECT id FROM students WHERE student_name = %s",
        (student["name"],) 
    )
    student_id = cursor.fetchone()[0]

    cursor.execute("""
        INSERT INTO marks (student_id, math, english, science)
        VALUES (%s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
          math = VALUES(math),
          english = VALUES(english),
          science = VALUES(science)

    """, (student_id, int(student["math"]), int(student["english"]), int(student["science"])))

  conn.commit()
  cursor.close()
  conn.close()
  print("CSV saved into database!")

def send_reports():
    data = pd.read_csv("student.csv", dtype={"parent_phone": str})

    for index, student in data.iterrows():
        name = student["name"]
        grade_average = (student["math"] + student["english"] + student["science"]) / 3

        message = f"Hello, This report belongs to {name}: Maths: {student}"
        print(message)
        print(f"_> Would send to: {student["parent_email"]} and Whatsapp: {student["parent_phone"]}")
        print("---")

        msg = MIMEText(message)
        msg["Subject"] = f"Report for {name}"
        msg["From"] = MY_EMAIL
        msg["To"] = student["parent_email"]

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(MY_EMAIL, MY_APP_PASSWORD)
            server.send_message(msg)

        print(f"Sent to {student['parent_email']}")

    print("Complete! All reports are ready.") 

if __name__ == "__main__":
    missing_tables()
    import_csv_to_database()
    send_reports()





    