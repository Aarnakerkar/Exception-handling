try:

    
    n1,n2=eval(input("Enter 2 numbers seprated by comma"))
    result=n1/n2
    print("result is ",result)
except ZeroDivisionError:
    print("divison br zero is error")
except SyntaxError:
    print("comma is missing")
except:
    print("wrong input")
else:
    print("no exception")
finally:
    print("this while run")