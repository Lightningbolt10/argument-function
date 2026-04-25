def fact(num):
    if num == 1:
        return 1 
    else:
        return(num*fact(num -1))

num = int(input("enter your number"))
if num <0 :
    print("negetive numbers don't have factorial")
elif num ==0 :
    print("the factorial of 0 is one")
else:
    print("the factorial of ", num,"is",fact(num)) 
