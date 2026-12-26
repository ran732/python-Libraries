import datetime

dob=datetime.date(2006,7,17)
today=datetime.date.today()

age=today.year-dob.year

if(dob.day,dob.month)>(dob.day,dob.month):
    age-=1

print(age)    