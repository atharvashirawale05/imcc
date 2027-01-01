try:
    print("processing transaction")
    num=int(input(""))
    if num > 1000:
        print("transaction complete")
except:
    print("transaction failed")
finally:
    print("process complete")

