n=int(input("Enter the number of n terms:"))
if n <=0:
    print("fibanocci series up to",n,"ia not defined.")
else:
    first=0
    second=1
    print("the first",n,"numbers in the fibanacci series=")
    print("first,","second,end",)
    for i in range(2,n):
             fib=first + second
             first=second
             second=fib
             if fib>n:
                break
             if i==n-1:
                print(fib,end="")
             else:
                print(fib, end=",")
