import datetime

today=datetime.date.today()

future=today+datetime.timedelta(days=10)

yesterday=today-datetime.timedelta(days=10)

print("Today : ",today)
print("Future(After 10 days) : ",future)
print("Yesterday(before 10 days) : ",yesterday)