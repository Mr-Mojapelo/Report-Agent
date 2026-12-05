import pandas as pd

data = pd.read("student.csv")

for index, student in df.iterrows():
  name = student["name"]
  grade_average = (student["math"] + student["english"] + student["science"])/3

message = f"Hello, This is the report for {name}: Maths: {student["math"]}, English: {student["english"]}, Science: {student["science"]}.Grade Average: {grade_average:.1f}%"

print(message)
print(f"-> Would send to: {student["parent_email"]} and Whatsapp:{student["parent_phone"]}")
print("---")

print("Done! All reports ready.")
