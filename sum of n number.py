num= int(input("enter a number:"))
factorial=1
if num<0:
    print("enter positive numbers")
else:
    sum=0
    while(num>0):
        sum+=num
        num-=1
    print("the num is",sum)

        