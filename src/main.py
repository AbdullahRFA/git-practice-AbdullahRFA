import os
from dotenv import load_dotenv
import datetime

load_dotenv()

print("My name is Abdullah Nazmus-Sakib")
print("My API key is : ", os.getenv("YOUR_API_KEYS"))
print("Today's date is:", datetime.date.today())