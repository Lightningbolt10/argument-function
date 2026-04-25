def cal_tip(amount,percentage):
    tip = amount * percentage/100
    return tip 
amount = int(input("enter your amount"))
percentage = int(input("enter the amount of percent you want to tip"))
print("the tip amount to be given to waiter is ",cal_tip(amount,percentage))
