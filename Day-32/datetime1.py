from datetime import date,time,datetime,timedelta

''''today = date.today()

print(today) #this will print the current date
print(today.day)    #this will print the current day
print(today.month)  #this will print the current month
print(today.year)   #this will print the current year
print(today.weekday())  #this will print the current weekday (0=Monday, 1=Tuesday, 2=Wednesday, 3=Thursday, 4=Friday, 5=Saturday, 6=Sunday)'''

#for validation of date we will use date()
'''year,month,day = tuple(map(int,input("Enter the DOB:").split("-")))
print(date(year,month,day))  #if the date is valid then it will print the date otherwise it will give an error'''

#for validation of time we will use time()
'''hour,minute,second = tuple(map(int,input("Enter the time:").split(":")))
print(time(hour,minute,second)) ''' 


#datetime
'''now = datetime.now()  #this will give the current date and time

print(now)
print(now.day)
print(now.month)
print(now.year)
print(now.weekday())
print(now.hour) 
print(now.minute)
print(now.second)'''

#formatting date and time
'''now = datetime.now()
print(now.strftime("%d/%m/%y"))  #11/06/23
print(now.strftime("%d-%m-%Y"))  #11-06-2023
print(now.strftime("%d-%m-%Y %H:%M:%S"))  #11-06-2023 14:30:45
print(now.strftime("%d-%m-%Y %H:%M:%S %p"))  #11-06-2023 14:30:45 PM
print(now.strftime("%d-%m-%Y %I:%M:%S %p")) #I represents the hour in 12-hour format and %p represents AM or PM
print(now.strftime("%a, %d-%m-%Y %I:%M:%S %p")) #a represents the abbreviated weekday name
print(now.strftime("%A, %d-%m-%Y %I:%M:%S %p")) #A represents the full weekday name
print(now.strftime("%a, %d-%b-%Y %I:%M:%S %p")) #b represents the abbreviated month name
print(now.strftime("%a, %d-%B-%Y %I:%M:%S %p")) #B represents the full month name'''

#timedelta
#timedelta is used to perform arithmetic operations on date and time

now = datetime.now()
today = date.today()

#if i want to add 5 days to the current date 
new_date = today + timedelta(days=5)
print(new_date)

#if want to add 5 hours to the current time
new_time = now + timedelta(hours=5)
print(new_time)

#if i want to add 15 minutes to the current time
new_time = now + timedelta(minutes=15)
print(new_time)

#these timedelta operations are used in instamart,flipkart,amazon etc to show the estimated delivery time of the product.
#we cannot add months or years to the current date because the number of days in a month or year is not fixed so we cannot add months or years to the current date.
#so that we need to convert the months or years to days and then add them to the current date.