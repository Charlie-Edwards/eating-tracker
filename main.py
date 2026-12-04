import os, datetime

try:
    os.mkdir("logs")
    with open("logs/format.md", 'w') as f:
        f.write("Placeholder text")
except FileExistsError:
    pass

logs = os.listdir("logs")

date = f"{datetime.date.today()}"

for log in logs:
    if log.startswith(date):
        with open(f"logs/{log}", 'r') as f:
            currentLogContent = f.read()
            print("Log already written today as:")
            print(currentLogContent)
            break

else:
    print("No log found for today, create a log by typing below...")
    currentLogContent = input("")
    with open(f"logs/{date}.md", 'w') as f:
        f.write(currentLogContent)