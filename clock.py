from datetime import date , time , datetime

today = date.today()
now = datetime.now()
print('today is ',today)
print('current date and time is ',now)

print('datr components ', today.year, today.month , today.day)