import os
from dotenv import load_dotenv
import datetime

from utils import add, subtract, multiply, divide

load_dotenv()

print("My name is Abdullah Nazmus-Sakib")
print("My API key is : ", os.getenv("YOUR_API_KEYS"))
print("Today's date is:", datetime.date.today())

print("Addition of 5 and 3 is:", add(5, 3))
print("Subtraction of 5 and 3 is:", subtract(5, 3))
print("Multiplication of 5 and 3 is:", multiply(5, 3))
print("Division of 5 and 3 is:", divide(5, 0))