def result(x):                             # program to find factorial of any number
    if(x==0 or x==1):
        return 1

    return x*result(x-1)

x=int(input("enter a number"))
print(result(x))