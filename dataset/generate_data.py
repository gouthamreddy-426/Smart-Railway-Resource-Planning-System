import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

routes = [
    ("Hyderabad","Vijayawada"),
    ("Hyderabad","Chennai"),
    ("Hyderabad","Bangalore"),
    ("Hyderabad","Mumbai"),
    ("Hyderabad","Delhi"),
    ("Chennai","Bangalore"),
    ("Delhi","Mumbai")
]

records = []
start_date = datetime(2025,1,1)

for i in range(10000):

    train_id = "T" + str(random.randint(100,200))

    source,destination = random.choice(routes)

    date = start_date + timedelta(days=random.randint(0,365))

    hour = random.randint(0,23)

    # simulate peak hours
    if hour in [7,8,9,17,18,19]:
        passenger_count = random.randint(500,950)
    else:
        passenger_count = random.randint(150,600)

    coaches = random.randint(8,16)

    platform = random.randint(1,8)

    delay = random.randint(0,30)

    holiday = random.choice([0,1])

    records.append([
        train_id,
        source,
        destination,
        date.strftime("%Y-%m-%d"),
        hour,
        passenger_count,
        coaches,
        platform,
        delay,
        holiday
    ])

columns = [
"Train_ID",
"Source",
"Destination",
"Date",
"Hour",
"Passenger_Count",
"Coaches",
"Platform",
"Delay",
"Holiday"
]

df = pd.DataFrame(records,columns=columns)

df.to_csv("railway_data.csv",index=False)

print("Dataset generated successfully")