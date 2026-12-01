try:
    num=int(input("enter a number"))
    result=50/num
except ZeroDivivsionError:
    print("cannot divide by zero")
except ValueError:
    print("enter a integer")
else:
    print("result:",result)
finally:
    print("process complete")