import os, datetime

try:
    os.mkdir("logs")
except FileExistsError:
    pass

logs = os.listdir("logs")

date = f"{datetime.date.today()}"

for log in logs:
    if log.startswith(date):
        print("yes")
    else:
        print("no")