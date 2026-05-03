# import random 
# list1 = []
# for i in range(5):
#     list1.append(random.randint(-50,50))
# print(list1)
# print(len(list1))
# print(max(list1))
# print(min(list1))
# print(abs(max(list1)-min(list1)))
# print(sum(list1))

# sum = 0
# for i in range(len(list1)):
#     sum += list1[i]
# print(sum)

# print(sum / len(list1))

#########################################

# from datetime import date, time, datetime

# today = date.today()
# print("Today's date:", today)

# tuday_time = time(18, 42, 0)
# print("Today's time:", tuday_time)

# tuday_all = datetime.now()
# print("Today's date and time:", tuday_all)

######################################################


from datetime import timedelta
from datetime import datetime
now = datetime.now()
input_days = int(input("Enter the number of days: "))
input_hours = int(input("Enter the number of hours: "))
duration = timedelta(days=input_days, hours=input_hours)
print("Duration:", duration)
future_date = now + duration
print("Future date and time:", future_date)