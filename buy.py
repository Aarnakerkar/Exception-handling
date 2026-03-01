x=False
while not x:
    try:
        n=int(input("enter a number"))
        while n%2==0:
            print("bye")
        x=True
    except:
        print("invalid")