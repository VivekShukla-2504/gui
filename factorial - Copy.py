
num=int(input("enter your number:"))
factorial=1
if num<=0:
    print("the factorial is 1")
else:
    for i in range(1,num+1):
        factorial=factorial*i
    print("the factorial is :",factorial)