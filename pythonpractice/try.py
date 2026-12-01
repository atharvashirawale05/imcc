try:
    num=int(input("enter a number:"))
    c=100/num
    print(c)
except ZeroDivisionError:
    print("zero cannot divide number")
except:
    print("invalid number")