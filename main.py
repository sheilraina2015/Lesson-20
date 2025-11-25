import random
import time

def getrandomdate(startdate,enddate):
    print('printing random date between ',startdate,' and ',enddate)
    randomgen = random.random()
    dateformat = "%d/%m/%Y"
    
    starttime = time.mktime(time.strptime(startdate, dateformat))
    endtime = time.mktime(time.strptime(enddate, dateformat))
    
    randomtime = starttime + randomgen * (endtime - starttime)
    randomdate = time.strftime(dateformat, time.localtime(randomtime))
    
    return randomdate

print('random date =', getrandomdate('1/1/2024','12/12/2025'))