#Calendar##############################################################################################################
# import calendar
# year=2026
# month=12
# print(calendar.month(year,month))

# import calendar
# year=2027
# print(calendar.calendar(year))

# import calendar
# a=int(input("Enter the year: "))
# b=int(input("Enter the month: "))
# print(calendar.month(a,b))

# #date and time
# from datetime import date 
# a=date.today()
# print(a) 

# import datetime
# a=datetime.datetime.now()
# print(a)

# # important for interview
# # epoch time
# import time
# a=time.time()
# print(a)

# b=time.localtime(a)
# print(b)

# print(f"Today date is {b.tm_mday} - {b.tm_mon} - {b.tm_year}")
# print()

# print(f"Time is {b.tm_hour}:{b.tm_min}:{b.tm_sec}")
# print(f"day is:{b.tm_wday}-{b.tm_yday}-{b.tm_isdst}")


# tasks

import random
import time
for i in range(10):
    a=random.randint(200,400)
    print(a)
    time.sleep(2)