quantity = int(input("How many hours was the car parked?: "))

one_hour = 5000 
adicional_hours = 3000 

if quantity == 1:
    print ('your was the car parked',quantity,'hour, you must pay ',one_hour)
elif quantity >= 2:
    total =((quantity - 1) * adicional_hours) + one_hour
    print ('your was the car parked',quantity,'hours, you must pay',total)
else:
    print('Invalid option')